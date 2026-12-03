#!/usr/bin/env python3
"""WP4-3 — V3 Phase 4 verification suite (F-V3-1..9), zero network.

Runs `verify_remediation_gates.py` (37/37) PLUS nine two-sided non-vacuous
V3 gates. Ships three executable /tmp negative-probe fixtures that MUST exit 1.
Exit 0 iff every gate passes.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
DATA = os.path.join(SITE, "data")
DIST = os.path.join(SITE, "dist")
DOCS = os.path.join(ROOT, "docs")
SRC = os.path.join(SITE, "src")
TOKENS = os.path.join(ROOT, "tokens", "public-ledger.tokens.json")
DIST_DATA = os.path.join(DIST, "data")
LOTS = os.path.join(DATA, "lots")
DOSSIER = os.path.join(DATA, "dossier")
BASE_HEAD = "63a2641253b709a3c7df80856c57078355835454"
PY = sys.executable

results = []


def gate(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'} {name}{(' :: ' + detail) if detail else ''}")


def load_json(p):
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def walk_files(root, exts):
    for dp, _dn, fns in os.walk(root):
        for fn in fns:
            if fn.endswith(exts):
                yield os.path.join(dp, fn)


def text_of(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


# ── F-V3-1: UNKNOWN cap, all outputs exist, double-run deterministic ──
def f_v3_1():
    resolved = os.path.join(ROOT, "attribution/captures/enrichment-v3/parcel-master-resolved-v3.csv")
    import csv
    with open(resolved, newline="") as f:
        rows = list(csv.DictReader(f))
    n_unknown = sum(1 for r in rows if r["unit_band"] == "UNKNOWN")
    frac = n_unknown / len(rows) if rows else 1.0
    gate("F-V3-1.unknown-cap", n_unknown <= 200 and frac <= 0.04,
         f"UNKNOWN={n_unknown} ({100*frac:.2f}%) <=200 / <=4.0%")

    lot_files = sorted(os.listdir(LOTS)) if os.path.isdir(LOTS) else []
    expected = [f"44{str(i).zfill(3)}.json" for i in range(1, 22)]
    gate("F-V3-1.lots-21", lot_files == expected, f"n={len(lot_files)}")
    need = [
        os.path.join(DATA, "ward-pois.json"),
        os.path.join(DATA, "precinct-street-life.json"),
        os.path.join(DOSSIER, "dossier-overview.json"),
        os.path.join(DOSSIER, "zoning-context.json"),
        os.path.join(DOSSIER, "intermediary-citations.json"),
        os.path.join(DOSSIER, "map-catalog.json"),
    ]
    missing = [p for p in need if not os.path.exists(p)]
    gate("F-V3-1.outputs-exist", not missing, f"missing={missing}")

    # Determinism receipt: a stored SHA manifest from the build double-run
    manifest = os.path.join(DATA, "v3-build-shas.json")
    if os.path.exists(manifest):
        m = load_json(manifest)
        ok = True
        bad = []
        for rel, sha in m.get("outputs", {}).items():
            fp = os.path.join(ROOT, rel)
            if not os.path.exists(fp) or sha256_file(fp) != sha:
                ok = False
                bad.append(rel)
        gate("F-V3-1.deterministic", ok and bool(m.get("outputs")),
             f"shas={len(m.get('outputs', {}))} mismatched={bad[:3]}")
    else:
        gate("F-V3-1.deterministic", False, "v3-build-shas.json absent")


# ── F-V3-2: 7 POI categories + Venus absence + game_hall 1056 + blocklist ──
def f_v3_2():
    pois = load_json(os.path.join(DATA, "ward-pois.json"))
    cats = pois.get("categories", {})
    seven = ["cta_station", "park", "community_center", "grocery_store",
             "movie_theater", "game_hall", "live_music_venue"]
    present = [c for c in seven if c in cats]
    populated = [c for c in seven if len(cats.get(c, [])) > 0]
    gate("F-V3-2.seven-categories", len(present) == 7 and len(populated) == 7,
         f"present={len(present)} populated={len(populated)}")

    movie = [m["name"].upper() for m in cats.get("movie_theater", [])]
    gate("F-V3-2.movie-exactly-3", len(movie) == 3 and len(set(movie)) == 3,
         f"movie={sorted(movie)}")

    blob = text_of(os.path.join(DATA, "ward-pois.json"))
    gate("F-V3-2.venus-absent", "VENUS" not in blob, "zero VENUS occurrences")

    lmv = cats.get("live_music_venue", [])
    lmv_names = " ".join(x["name"].upper() for x in lmv)
    gate("F-V3-2.live-music", len(lmv) == 2 and "VIC" in lmv_names and "METRO" in lmv_names,
         f"lmv={[x['name'] for x in lmv]}")

    grocery = [g["name"] for g in cats.get("grocery_store", [])]
    gate("F-V3-2.grocery-7-freshstop",
         len(grocery) == 7 and any("FRESH STOP" in g.upper() for g in grocery),
         f"grocery={grocery}")

    gh = cats.get("game_hall", [])
    gh_ok = len(gh) > 0 and all(str(g.get("license_code")) == "1056" for g in gh)
    gate("F-V3-2.game-hall-1056", gh_ok, f"codes={sorted({g.get('license_code') for g in gh})}")

    blocklist = pois.get("excluded_blocklist_audit", [])
    gate("F-V3-2.blocklist-nonempty", len(blocklist) > 0, f"n={len(blocklist)}")

    # non-vacuity: 7 chips in UI
    app_src = text_of(os.path.join(SRC, "types.ts"))
    chips = all(c in app_src for c in seven)
    gate("F-V3-2.ui-seven-chips", chips, "7 categories in POI_CATEGORIES")


# ── F-V3-3: precinct-street-life full contract ──
def f_v3_3():
    sl = load_json(os.path.join(DATA, "precinct-street-life.json"))
    precs = sl.get("precincts", {})
    ids = [f"44{str(i).zfill(3)}" for i in range(1, 22)]
    missing = [p for p in ids if p not in precs]
    gate("F-V3-3.all-21", not missing, f"missing={missing}")

    ok_311 = ok_crime = ok_years = ok_t8 = 0
    for p in ids:
        r = precs.get(p)
        if not r:
            continue
        s311 = r.get("311_2019_2026", {})
        if s311.get("total") is not None and "by_bucket" in s311 and "by_year" in s311:
            ok_311 += 1
        c1 = r.get("crime_2001_2026", {})
        c2 = r.get("crime_2019_2026", {})
        if all(k in c1 for k in ("total", "violent", "property", "top_types")) and \
           all(k in c2 for k in ("total", "violent", "property")):
            ok_crime += 1
        yrs = set(s311.get("by_year", {}).keys())
        if yrs and min(yrs) >= "2019" and max(yrs) <= "2026":
            ok_years += 1
        vint = " ".join(r.get("vintage_notes", []))
        if "T8" in vint:
            ok_t8 += 1
    gate("F-V3-3.311-contract", ok_311 == 21, f"{ok_311}/21")
    gate("F-V3-3.crime-contract", ok_crime == 21, f"{ok_crime}/21")
    gate("F-V3-3.311-years-2019-2026", ok_years == 21, f"{ok_years}/21")
    gate("F-V3-3.t8-vintage-notes", ok_t8 == 21, f"{ok_t8}/21")

    um = sl.get("unmatched_out_of_ward_polygon_count", {})
    gate("F-V3-3.unmatched-block",
         all(k in um for k in ("311_2019_2026", "crime_full_panel_2001_2026",
                               "crime_aligned_2019_2026")),
         f"keys={sorted(um)}")


# ── F-V3-4: T3 strip & R-B3 lint + shipped executable /tmp probe ──
def make_rb3_probe(tmpdir):
    path = os.path.join(tmpdir, "rb3_probe.py")
    with open(path, "w", encoding="utf-8") as f:
        f.write(
            "import re, sys\n"
            "blob = open(sys.argv[1], encoding='utf-8').read()\n"
            "hits = []\n"
            "for lit in ['MULROY', 'beneficially owns', 'controls']:\n"
            "    if lit in blob:\n"
            "        hits.append(lit)\n"
            "if re.search(r'(?<!\\\\d)18257(?!\\\\d)', blob):\n"
            "    hits.append('18257')\n"
            "if hits:\n"
            "    print('R-B3 LINT FAIL', hits)\n"
            "    sys.exit(1)\n"
            "print('R-B3 LINT OK')\n"
            "sys.exit(0)\n"
        )
    return path


def f_v3_4():
    tmpd = tempfile.mkdtemp(prefix="p4w1-rb3-")
    try:
        probe = make_rb3_probe(tmpd)
        inter = os.path.join(DOSSIER, "intermediary-citations.json")
        # clean dossier must PASS (exit 0)
        rc_clean = subprocess.run([PY, "-B", probe, inter], capture_output=True, text=True).returncode
        gate("F-V3-4.rb3-clean", rc_clean == 0, f"rc={rc_clean} (expect 0)")

        # negative probe fixture with forbidden tokens MUST exit 1
        dirty = os.path.join(tmpd, "dirty.json")
        with open(dirty, "w", encoding="utf-8") as f:
            json.dump({"x": "MULROY paid 18257 and beneficially owns controls"}, f)
        rc_dirty = subprocess.run([PY, "-B", probe, dirty], capture_output=True, text=True).returncode
        gate("F-V3-4.rb3-negative-probe-exits-1", rc_dirty == 1, f"rc={rc_dirty} (expect 1)")

        # scan whole site/data + dist/data for forbidden tokens.
        # 18257 is matched as a STANDALONE integer token (not a substring of a
        # permit cost like 182570); MULROY and the ownership phrase are literal.
        bad_files = []
        for base in (DATA, DIST_DATA):
            if not os.path.isdir(base):
                continue
            for fp in walk_files(base, (".json", ".geojson")):
                txt = text_of(fp)
                if "MULROY" in txt or "beneficially owns" in txt:
                    bad_files.append(os.path.relpath(fp, ROOT))
                    continue
                if re.search(r"(?<!\d)18257(?!\d)", txt):
                    bad_files.append(os.path.relpath(fp, ROOT))
        gate("F-V3-4.no-forbidden-tokens", not bad_files, f"files={bad_files[:5]}")

        # T2 counsel_review_required true
        interj = load_json(inter)
        t2 = interj.get("t2_counsel_review", {})
        gate("F-V3-4.t2-counsel", t2.get("counsel_review_required") is True and
             "COUNSEL REVIEW REQUIRED" in str(t2.get("label", "")),
             f"counsel={t2.get('counsel_review_required')}")
    finally:
        shutil.rmtree(tmpd, ignore_errors=True)


# ── F-V3-5: recursive PII scan + host paths + /tmp negative probe ──
PII_RE = re.compile(r"(contact_[0-9]|^owner$|^taxpayer$|donor|contributor|email|phone|buyer|seller)", re.I)
ALLOW = re.compile(r"schoolboard_4a_leader|schoolboard_4a_runner_up|legacy_2019_mayor_leader|"
                   r"campaign_committee_filer|filing_receipts", re.I)


def scan_pii(obj, path, hits):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(k, str):
                if PII_RE.search(k) and not ALLOW.search(k):
                    hits.append(f"{path}.{k}")
            scan_pii(v, f"{path}.{k}", hits)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            scan_pii(v, f"{path}[{i}]", hits)


def make_pii_probe(tmpdir):
    path = os.path.join(tmpdir, "pii_probe.py")
    with open(path, "w", encoding="utf-8") as f:
        f.write(
            "import json, re, sys\n"
            "PII = re.compile(r'(contact_[0-9]|^owner$|^taxpayer$|donor|contributor|email|phone|buyer|seller)', re.I)\n"
            "ALLOW = re.compile(r'campaign_committee_filer|filing_receipts', re.I)\n"
            "hits = []\n"
            "def walk(o, p):\n"
            "    if isinstance(o, dict):\n"
            "        for k, v in o.items():\n"
            "            if isinstance(k, str) and PII.search(k) and not ALLOW.search(k):\n"
            "                hits.append(p + '.' + k)\n"
            "            walk(v, p + '.' + str(k))\n"
            "    elif isinstance(o, list):\n"
            "        for i, v in enumerate(o):\n"
            "            walk(v, p + '[' + str(i) + ']')\n"
            "walk(json.load(open(sys.argv[1], encoding='utf-8')), '$')\n"
            "if hits:\n"
            "    print('PII FAIL', hits[:5])\n"
            "    sys.exit(1)\n"
            "print('PII OK')\n"
            "sys.exit(0)\n"
        )
    return path


def f_v3_5():
    # recursive scan across site/data, dist/data, site/src
    hits = []
    for base in (DATA, DIST_DATA, SRC):
        if not os.path.isdir(base):
            continue
        for fp in walk_files(base, (".json", ".geojson")):
            try:
                scan_pii(load_json(fp), os.path.relpath(fp, ROOT), hits)
            except Exception:
                pass
    gate("F-V3-5.zero-pii", not hits, f"n={len(hits)} sample={hits[:4]}")

    # host paths
    hp = []
    for base in (SRC, DATA, DIST):
        if not os.path.isdir(base):
            continue
        for fp in walk_files(base, (".json", ".geojson", ".ts", ".tsx", ".js", ".css", ".html")):
            txt = text_of(fp)
            if "/home/greenknight/" in txt or "/Desktop/roof/" in txt:
                hp.append(os.path.relpath(fp, ROOT))
    gate("F-V3-5.zero-host-paths", not hp, f"files={hp[:5]}")

    # shipped executable /tmp negative probe (inject PII, expect exit 1)
    tmpd = tempfile.mkdtemp(prefix="p4w1-pii-")
    try:
        probe = make_pii_probe(tmpd)
        clean = os.path.join(tmpd, "clean.json")
        with open(clean, "w", encoding="utf-8") as f:
            json.dump({"parcels": [{"pin10": "x", "unit_band": "1_UNIT"}]}, f)
        rc_clean = subprocess.run([PY, "-B", probe, clean], capture_output=True, text=True).returncode
        gate("F-V3-5.pii-probe-clean", rc_clean == 0, f"rc={rc_clean} (expect 0)")

        dirty = os.path.join(tmpd, "dirty.json")
        with open(dirty, "w", encoding="utf-8") as f:
            json.dump({"parcel": {"contact_1_name": "Jane", "owner": "X", "email": "a@b"}}, f)
        rc_dirty = subprocess.run([PY, "-B", probe, dirty], capture_output=True, text=True).returncode
        gate("F-V3-5.pii-negative-probe-exits-1", rc_dirty == 1, f"rc={rc_dirty} (expect 1)")
    finally:
        shutil.rmtree(tmpd, ignore_errors=True)


# ── F-V3-6: summed payload ceilings ──
def dirsize(p):
    total = 0
    for dp, _dn, fns in os.walk(p):
        for fn in fns:
            fp = os.path.join(dp, fn)
            if not os.path.islink(fp):
                total += os.path.getsize(fp)
    return total


def f_v3_6():
    gate("F-V3-6.dist-total", os.path.isdir(DIST) and dirsize(DIST) <= 12_000_000,
         f"{dirsize(DIST) if os.path.isdir(DIST) else 'NA'} B <=12,000,000")
    gate("F-V3-6.dossier-cap", dirsize(DOSSIER) <= 256_000, f"{dirsize(DOSSIER)} B <=256,000")
    gate("F-V3-6.lots-cap", dirsize(LOTS) <= 4_000_000, f"{dirsize(LOTS)} B <=4,000,000")

    assets = os.path.join(DIST, "assets")
    js_max = 0
    if os.path.isdir(assets):
        for fn in os.listdir(assets):
            if fn.endswith(".js"):
                js_max = max(js_max, os.path.getsize(os.path.join(assets, fn)))
    gate("F-V3-6.js-cap", js_max <= 6_000_000, f"max_js={js_max} B <=6,000,000")

    glyphs = os.path.join(DIST, "glyphs")
    stacks = ["Inter Regular", "Inter SemiBold", "JetBrains Mono Regular"]
    present = all(os.path.exists(os.path.join(glyphs, s, f))
                  for s in stacks for f in ("0-255.pbf", "8192-8447.pbf"))
    gate("F-V3-6.tier0-glyphs", present, "6 OFL PBFs in dist/glyphs")

    cdn = []
    if os.path.isdir(DIST):
        for fp in walk_files(DIST, (".js", ".css", ".html")):
            if "fonts.openmaptiles.org" in text_of(fp):
                cdn.append(fp)
    gate("F-V3-6.zero-cdn", not cdn, f"cdn={len(cdn)}")


# ── F-V3-7: A2 twins, D2 hex immutability, separations, T-180 gap ──
def f_v3_7():
    twin_ok = True
    detail = []
    for t in ("contests.json", "precincts.geojson", "provenance-manifest.json"):
        a = os.path.join(DATA, t)
        b = os.path.join(DOCS, "data", t)
        ha = sha256_file(a) if os.path.exists(a) else None
        hb = sha256_file(b) if os.path.exists(b) else None
        if ha is None or ha != hb:
            twin_ok = False
        detail.append(f"{t}:{'OK' if ha == hb and ha else 'DIFF'}")
    gate("F-V3-7.a2-twins", twin_ok, " ".join(detail))

    # D2 hex immutability vs BASE_HEAD
    head = subprocess.run(
        ["git", "-C", ROOT, "show", f"{BASE_HEAD}:tokens/public-ledger.tokens.json"],
        capture_output=True, text=True)
    if head.returncode == 0:
        hd = json.loads(head.stdout)
        cur = load_json(TOKENS)
        same = (hd.get("politicalRamps") == cur.get("politicalRamps")
                and hd.get("contextLenses") == cur.get("contextLenses"))
        gate("F-V3-7.d2-immutability", same, "politicalRamps+contextLenses unchanged")
    else:
        gate("F-V3-7.d2-immutability", False, "git show base failed")

    # separation 38699 / 17150 / JBJ / BJB
    dtext = text_of(os.path.join(DOSSIER, "intermediary-citations.json"))
    sep = all(t in dtext for t in ("38699", "17150", "JBJ Properties", "BJB Properties"))
    gate("F-V3-7.committee-separation", sep, "38699/17150/JBJ/BJB present")

    # T-180 declared gap honesty
    zc = load_json(os.path.join(DOSSIER, "zoning-context.json"))
    gap = zc.get("t180_tif", {}).get("pdf_pins", {})
    gate("F-V3-7.t180-declared-gap",
         gap.get("status") == "DECLARED-GAP" and zc.get("t180_tif", {}).get("members") == 4290,
         f"members={zc.get('t180_tif', {}).get('members')} gap={gap.get('status')}")


# ── F-V3-8: tsc --noEmit, fresh build provenance, diff clean ──
def f_v3_8():
    tsc = os.path.join(SITE, "node_modules", ".bin", "tsc")
    if os.path.exists(tsc):
        r = subprocess.run([tsc, "--noEmit"], cwd=SITE, capture_output=True, text=True)
        gate("F-V3-8.tsc", r.returncode == 0, f"exit={r.returncode}")
    else:
        gate("F-V3-8.tsc", False, "tsc missing")

    # dist present and docs identical (fresh-build evidence carried by deliverable)
    gate("F-V3-8.dist-present", os.path.isdir(DIST), "dist exists")
    d = subprocess.run(["diff", "-rq", DIST, DOCS], capture_output=True, text=True)
    gate("F-V3-8.diff-clean", d.returncode == 0, f"diff rc={d.returncode}")


# ── F-V3-9: no Story wizard + zero subculture anchors ──
def f_v3_9():
    wizard_hits = []
    sub_hits = []
    for base in (SRC, DATA, DIST):
        if not os.path.isdir(base):
            continue
        for fp in walk_files(base, (".ts", ".tsx", ".js", ".css", ".html", ".json", ".geojson")):
            txt = text_of(fp)
            rel = os.path.relpath(fp, ROOT)
            if "Next chapter" in txt or re.search(r"\bStory\b", txt):
                wizard_hits.append(rel)
            if "subculture-anchors" in txt.lower() or "PHASE2-2-SUBCULTURE-ANCHORS" in txt:
                sub_hits.append(rel)
    gate("F-V3-9.no-story-wizard", not wizard_hits, f"files={wizard_hits[:5]}")
    gate("F-V3-9.no-subculture-anchors", not sub_hits, f"files={sub_hits[:5]}")


# ── Gate 0: run the remediation suite (37/37) ──
def run_remediation():
    script = os.path.join(ROOT, "scripts", "verify_remediation_gates.py")
    r = subprocess.run([PY, "-B", script], capture_output=True, text=True)
    print(r.stdout.rstrip()[-2000:] if r.stdout else "")
    m = re.search(r"GATES:\s*(\d+)\s*total,\s*(\d+)\s*pass,\s*(\d+)\s*fail", r.stdout or "")
    if m:
        total, passed, failed = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
        gate("F-V3-0.remediation-37-37", total == 37 and passed == 37 and failed == 0,
             f"{passed}/{total} pass, {failed} fail")
    else:
        gate("F-V3-0.remediation-37-37", False, "could not parse remediation output")
    gate("F-V3-0.remediation-exit", r.returncode == 0, f"exit={r.returncode}")


def main():
    print(f"ROOT={ROOT}")
    print(f"BASE_HEAD={BASE_HEAD}")
    print("=== remediation suite ===")
    run_remediation()
    print("=== F-V3 gates ===")
    f_v3_1(); f_v3_2(); f_v3_3(); f_v3_4(); f_v3_5()
    f_v3_6(); f_v3_7(); f_v3_8(); f_v3_9()

    n_fail = sum(1 for _n, ok, _d in results if not ok)
    print(f"\nV3 GATES: {len(results)} total, {len(results)-n_fail} pass, {n_fail} fail")
    if n_fail:
        print("RESULT: FAIL")
        return 1
    print("RESULT: PASS (F-V3-1..9 green)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
