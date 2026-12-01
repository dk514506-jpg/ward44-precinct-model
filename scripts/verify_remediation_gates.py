#!/usr/bin/env python3
"""Public Ledger remediation verification gate suite.

Deterministic, standalone, zero network. Verifies F-TOK-1, F-REL-1/3,
F-CART-1/2/3, F-INT-4b (a-f), F-PII-1, and A4 glyph byte reporting.

Exit 0 iff every gate passes. Prints one PASS/FAIL line per gate.
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

import mapbox_vector_tile
from pmtiles.reader import Reader, MmapSource, all_tiles
from shapely.geometry import Point, Polygon, shape
from shapely.ops import unary_union

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
DATA = os.path.join(SITE, "data")
DOCS = os.path.join(ROOT, "docs")
SRC = os.path.join(SITE, "src")
DIST = os.path.join(SITE, "dist")
TOKENS = os.path.join(ROOT, "tokens", "public-ledger.tokens.json")
VALIDATOR = os.path.join(ROOT, "scripts", "validate_tokens.py")
BASE_HEAD = "5bab64870ad066f1ea17f5a1b6c9a1b9a40b86dd"

PY = sys.executable
results = []


def gate(name, ok, detail=""):
    results.append((name, ok, detail))
    print(f"{'PASS' if ok else 'FAIL'} {name}{(' :: ' + detail) if detail else ''}")


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def walk_hex(obj, out):
    if isinstance(obj, str):
        if re.match(r"^#[0-9a-fA-F]{6}$", obj):
            out.add(obj.lower())
    elif isinstance(obj, dict):
        for v in obj.values():
            walk_hex(v, out)
    elif isinstance(obj, list):
        for v in obj:
            walk_hex(v, out)


# ── F-TOK-1 ────────────────────────────────────────────────────────────
def f_tok_1():
    r = subprocess.run([PY, "-B", VALIDATOR, TOKENS], capture_output=True, text=True)
    gate("F-TOK-1.base", r.returncode == 0,
         "validate_tokens exit 0" if r.returncode == 0 else r.stdout[-400:])

    # Two-sided non-vacuity on /tmp copies.
    orig = load_json(TOKENS)
    tmpd = tempfile.mkdtemp(prefix="w44-tok-")

    # (a) inject signal-red into politicalRamps -> MUST exit 1
    bad1 = json.loads(json.dumps(orig))
    bad1["politicalRamps"]["P1_diverging"]["sideA"][0] = "#c62828"
    p1 = os.path.join(tmpd, "bad1.json")
    with open(p1, "w", encoding="utf-8") as f:
        json.dump(bad1, f)
    ra = subprocess.run([PY, "-B", VALIDATOR, p1], capture_output=True, text=True)
    gate("F-TOK-1.nonvacuous-ramp-leak", ra.returncode == 1,
         f"exit={ra.returncode} (expect 1)")

    # (b) remove navy from chrome.activeFill -> MUST exit 1
    bad2 = json.loads(json.dumps(orig))
    bad2["chrome"]["activeFill"] = "#ffffff"
    p2 = os.path.join(tmpd, "bad2.json")
    with open(p2, "w", encoding="utf-8") as f:
        json.dump(bad2, f)
    rb = subprocess.run([PY, "-B", VALIDATOR, p2], capture_output=True, text=True)
    gate("F-TOK-1.nonvacuous-chrome-missing", rb.returncode == 1,
         f"exit={rb.returncode} (expect 1)")

    # (c) D2 immutability vs HEAD (0 hex diff in politicalRamps/contextLenses)
    head = subprocess.run(
        ["git", "-C", ROOT, "show", f"{BASE_HEAD}:tokens/public-ledger.tokens.json"],
        capture_output=True, text=True)
    head_ok = head.returncode == 0
    if head_ok:
        hd = json.loads(head.stdout)
        a, b = set(), set()
        walk_hex(hd.get("politicalRamps", {}), a)
        walk_hex(orig.get("politicalRamps", {}), b)
        c, d = set(), set()
        walk_hex(hd.get("contextLenses", {}), c)
        walk_hex(orig.get("contextLenses", {}), d)
        gate("F-TOK-1.D2-immutability",
             hd.get("politicalRamps") == orig.get("politicalRamps")
             and hd.get("contextLenses") == orig.get("contextLenses"),
             f"ramps_equal={hd.get('politicalRamps') == orig.get('politicalRamps')} "
             f"lenses_equal={hd.get('contextLenses') == orig.get('contextLenses')}")
    else:
        gate("F-TOK-1.D2-immutability", False, "git show HEAD failed")

    shutil.rmtree(tmpd, ignore_errors=True)


# ── F-REL-1 / F-REL-3 ──────────────────────────────────────────────────
def f_rel():
    contests = load_json(os.path.join(DATA, "contests.json"))["contests"]
    precincts = load_json(os.path.join(DATA, "precincts.geojson"))
    props_keys = set(precincts["features"][0]["properties"].keys())
    wp_to_props = {f["properties"]["ward_precinct"]: f["properties"]
                   for f in precincts["features"]}

    col_ok = True
    max_dev = 0.0
    for c in contests:
        col = c["column"]
        if col not in props_keys:
            col_ok = False
            gate(f"F-REL-1.column[{c['id']}]", False, f"{col} not in precinct props")
        for r in c["rug"]:
            pv = wp_to_props.get(r["wardPrecinct"], {}).get(col)
            if pv is None:
                continue
            max_dev = max(max_dev, abs(float(pv) - r["value"]))
    gate("F-REL-1.column-presence", col_ok, "all c.column in precinct props")
    gate("F-REL-1.rug-agreement", max_dev < 1e-6, f"max_dev={max_dev:.2e}")

    sb = next(c for c in contests if c["id"] == "schoolboard_4a")
    gate("F-REL-1.schoolboard-key",
         sb["column"] == "schoolboard_4a_gap_pp"
         and sb.get("marginColumn") == "schoolboard_4a_gap_pp"
         and sb.get("sourceColumn") == "gap_pp",
         f"col={sb['column']} margin={sb.get('marginColumn')} src={sb.get('sourceColumn')}")

    # F-REL-3 caveat partition
    def caveat_sets(c):
        recut = {x["wardPrecinct"] for x in c.get("caveatPrecincts", [])
                 if x["flag"] == "recut_2025"}
        other = {(x["wardPrecinct"], x["flag"]) for x in c.get("caveatPrecincts", [])
                 if x["flag"] != "recut_2025"}
        return recut, other

    recut_ok = True
    for c in contests:
        recut, _ = caveat_sets(c)
        if recut != {44004, 44008}:
            recut_ok = False
            gate(f"F-REL-3.recut[{c['id']}]", False, str(sorted(recut)))
    gate("F-REL-3.recut-all-12", recut_ok, "{44004,44008} on all 12 contests")

    to = next(c for c in contests if c["id"] == "turnout_2026")
    _, to_other = caveat_sets(to)
    geo_flags = {wp for (wp, fl) in to_other if fl == "reg_ballots_anomaly"}
    gate("F-REL-3.turnout-44008-anomaly", geo_flags == {44008},
         f"turnout_2026 reg_anomaly={sorted(geo_flags)}")

    # ‡ on NO other contest (reg_ballots_anomaly only on turnout_2026)
    stray = []
    for c in contests:
        if c["id"] == "turnout_2026":
            continue
        _, other = caveat_sets(c)
        if any(fl == "reg_ballots_anomaly" for (_, fl) in other):
            stray.append(c["id"])
    gate("F-REL-3.reg-anomaly-turnout-only", not stray, f"stray={stray}")

    ge_targets = {}
    for cid in ("ge_harris_2024", "m203_yes_2024"):
        c = next(x for x in contests if x["id"] == cid)
        _, other = caveat_sets(c)
        ge_targets[cid] = {wp for (wp, fl) in other if fl == "ballots_gt_registered_2024ge"}
    target = {44006, 44014, 44020, 44021}
    gate("F-REL-3.2024ge-caveats",
         all(s == target for s in ge_targets.values()),
         f"ge/m203={ {k: sorted(v) for k, v in ge_targets.items()} }")


# ── Cartography ────────────────────────────────────────────────────────
def tile_bounds(z, x, y):
    n = 2 ** z
    lon1 = x / n * 360.0 - 180.0
    lon2 = (x + 1) / n * 360.0 - 180.0
    lat1 = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n))))
    lat2 = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (y + 1) / n))))
    return (lon1, lat2, lon2, lat1)


def load_z(path, z):
    out = {}
    with open(path, "rb") as fh:
        rd = Reader(MmapSource(fh))
        for zxy, raw in all_tiles(rd.get_bytes):
            if zxy[0] != z:
                continue
            out[zxy] = raw
    return out


def all_coords(geom):
    t = geom.get("type")
    c = geom.get("coordinates")
    pts = []
    if t == "LineString":
        pts += c
    elif t == "MultiLineString":
        for ln in c:
            pts += ln
    elif t == "Polygon":
        for r in c:
            pts += r
    elif t == "MultiPolygon":
        for poly in c:
            for r in poly:
                pts += r
    return pts


def polygons_of(geom):
    t = geom.get("type")
    c = geom.get("coordinates")
    if t == "Polygon":
        return [c]
    if t == "MultiPolygon":
        return c
    return []


def f_cart():
    precincts = load_json(os.path.join(DATA, "precincts.geojson"))
    by_wp = {int(f["properties"]["ward_precinct"]): shape(f["geometry"])
             for f in precincts["features"]}
    # era-specific geometries for point-in-precinct (use M2 for 2026-era reference)
    by_wp_geom = {}
    for f in precincts["features"]:
        wp = int(f["properties"]["ward_precinct"])
        g26 = f["properties"].get("geom_2026")
        by_wp_geom[wp] = shape(g26) if g26 else shape(f["geometry"])

    # F-CART-1: z14 parcels in-precinct >= 97.0%, seam
    zs = load_z(os.path.join(SITE, "tiles", "w44-parcels.pmtiles"), 14)
    total = inside = buffered = 0
    info = {}
    for (z, x, y), raw in zs.items():
        d = mapbox_vector_tile.decode(raw, default_options={"y_coord_down": True})
        tb = tile_bounds(z, x, y)
        minx, miny, maxx, maxy = tb
        for lname, layer in d.items():
            if lname != "parcels":
                continue
            for feat in layer.get("features", []):
                geom = feat.get("geometry") or {}
                pts = all_coords(geom)
                for (px, py) in pts:
                    if px < 0 or px > 4096 or py < 0 or py > 4096:
                        buffered += 1
                if not pts:
                    continue
                cx = sum(p[0] for p in pts) / len(pts)
                cy = sum(p[1] for p in pts) / len(pts)
                lon = minx + (cx / 4096.0) * (maxx - minx)
                lat = maxy - (cy / 4096.0) * (maxy - miny)
                wp = int(feat["properties"].get("ward_precinct", 0))
                total += 1
                poly = by_wp_geom.get(wp)
                if poly is not None and poly.contains(Point(lon, lat)):
                    inside += 1
                pid = feat["properties"].get("poly_id")
                if pid is not None:
                    polys = []
                    for ring in polygons_of(geom):
                        shell = [(minx + (qx / 4096.0) * (maxx - minx),
                                  maxy - (qy / 4096.0) * (maxy - miny)) for qx, qy in ring[0]]
                        if len(shell) >= 3:
                            try:
                                polys.append(Polygon(shell))
                            except Exception:
                                pass
                    if polys:
                        info.setdefault(pid, {}).setdefault((x, y), []).append(unary_union(polys))

    frac = inside / total if total else 0.0
    gate("F-CART-1.in-precinct", frac >= 0.97, f"{inside}/{total} = {100*frac:.2f}% (>=97.0%)")

    # Seam: same parcel pieces in vertically adjacent tiles must join ~0 m
    worst = 0.0
    pairs = 0
    for pid, tiles in info.items():
        for (x, y), ga in tiles.items():
            if (x, y + 1) not in tiles:
                continue
            A = unary_union(ga)
            B = unary_union(tiles[(x, y + 1)])
            worst = max(worst, A.distance(B) * 111320.0)
            pairs += 1
    gate("F-CART-1.seam", pairs > 0 and worst <= 1.0,
         f"pairs={pairs} worst={worst:.4f} m (<=1.0)")

    # F-CART-2: streets dissolve <=100 groups; buffered verts in [-64,4160]\[0,4096] > 0
    zss = load_z(os.path.join(SITE, "tiles", "w44-streets.pmtiles"), 14)
    groups = set()
    sbuffered = 0
    sbuf_extent_ok = True
    for (z, x, y), raw in zss.items():
        d = mapbox_vector_tile.decode(raw, default_options={"y_coord_down": True})
        for lname, layer in d.items():
            if lname != "streets":
                continue
            for feat in layer.get("features", []):
                pr = feat["properties"]
                groups.add((str(pr.get("streetname")), str(pr.get("class"))))
                for (px, py) in all_coords(feat.get("geometry") or {}):
                    if px < 0 or px > 4096 or py < 0 or py > 4096:
                        sbuffered += 1
                        if px < -64 or px > 4160 or py < -64 or py > 4160:
                            sbuf_extent_ok = False
    gate("F-CART-2.street-groups", len(groups) <= 100, f"{len(groups)} groups (<=100)")
    gate("F-CART-2.buffered-verts", sbuffered > 0 and sbuf_extent_ok,
         f"buffered={sbuffered} in_extent={sbuf_extent_ok}")

    # F-CART-3 shoreline: water valid CCW, 0.000 m sliver on eastern band
    geo = load_json(os.path.join(SRC, "generated-geo.json"))
    water = shape(geo["water"]["geometry"])
    union_geoms = []
    for wp in (44012, 44003, 44008):
        g = by_wp_geom[wp]
        union_geoms.append(g)
    union_geoms.append(shape(next(f for f in precincts["features"]
                                 if int(f["properties"]["ward_precinct"]) == 44004)["properties"]["geom_2023_24"]))
    u = unary_union(union_geoms)
    band = [p for p in water.exterior.coords if 41.9327 <= p[1] <= 41.9483]
    max_dist = max((u.boundary.distance(Point(p)) for p in band), default=999.0) * 111320.0
    gate("F-CART-3.water-shape", water.is_valid and water.exterior.is_ccw,
         f"valid={water.is_valid} ccw={water.exterior.is_ccw} verts={len(water.exterior.coords)}")
    gate("F-CART-3.shoreline-sliver", len(band) > 0 and max_dist < 0.001,
         f"band_verts={len(band)} max={max_dist:.6f} m (~0.000)")

    # F-CART-3 layers wiring: no source-layer on water, Z4.5 ordering, glyphs self-hosted
    layers_src = open(os.path.join(SRC, "layers.ts"), encoding="utf-8").read()
    map_src = open(os.path.join(SRC, "MapView.tsx"), encoding="utf-8").read()
    gate("F-CART-3.no-source-layer-water",
         re.search(r"id:\s*'water-lake-michigan'", layers_src) is not None
         and "'source-layer': 'water'" not in layers_src,
         "water layer has no source-layer")
    # order: out-of-ward-mask before water-lake-michigan before precinct-political-fill
    i_mask = layers_src.find("id: 'out-of-ward-mask'")
    i_water = layers_src.find("id: 'water-lake-michigan'")
    i_fill = layers_src.find("id: 'precinct-political-fill'")
    gate("F-CART-3.z4.5-ordering", 0 <= i_mask < i_water < i_fill,
         f"mask@{i_mask} water@{i_water} fill@{i_fill}")
    gate("F-CART-3.shoreline-stroke",
         "'line-color': '#9fb7c7'" in layers_src and "0.75" in layers_src,
         "0.75px #9fb7c7 stroke present")
    gate("F-CART-3.lake-label",
         "Lake Michigan" in (layers_src + map_src) and "[-87.626, 41.940]" in map_src,
         "Lake Michigan label at [-87.626,41.940]")
    gate("F-CART-3.hardcoded-mask-deleted",
         "buildOutOfWard" not in map_src and "outOfWardMask" in map_src,
         "hardcoded mask deleted; generated mask used")

    # F-CART-3 glyphs: 6 PBFs + license, zero CDN refs, self-hosted path
    glyph_dir = os.path.join(SITE, "glyphs")
    stacks = ["Inter Regular", "Inter SemiBold", "JetBrains Mono Regular"]
    present = all(
        os.path.exists(os.path.join(glyph_dir, s, f))
        for s in stacks for f in ("0-255.pbf", "8192-8447.pbf")
    )
    lic = os.path.exists(os.path.join(ROOT, "fonts", "LICENSE-source.txt"))
    gate("F-CART-3.glyph-assets", present and lic, f"6 PBFs={present} license={lic}")
    gate("F-CART-3.glyph-selfhost",
         "./glyphs/{fontstack}/{range}.pbf" in map_src,
         "MapView glyphs path local")
    gate("F-CART-3.fontstack-names",
         "'Inter SemiBold'" in layers_src and "'Inter Regular'" in layers_src
         and "Open Sans Regular" not in layers_src,
         "fontstack names match dirs; no Open Sans")
    cdn = []
    for root, _dirs, files in os.walk(SRC):
        for fn in files:
            if fn.endswith((".ts", ".tsx", ".css", ".html")):
                if "fonts.openmaptiles.org" in open(os.path.join(root, fn), encoding="utf-8").read():
                    cdn.append(fn)
    gate("F-CART-3.zero-cdn-src", not cdn, f"cdn_refs={cdn}")

    # A4 per-stack glyph bytes
    report = {}
    for s in stacks:
        b = sum(os.path.getsize(os.path.join(glyph_dir, s, f))
                for f in ("0-255.pbf", "8192-8447.pbf"))
        report[s] = b
    gate("A4.per-stack-bytes", sum(report.values()) == 362718,
         f"{report} total={sum(report.values())} B")


# ── F-INT-4b (a-f) post-copy dist gates ────────────────────────────────
def f_int_4b():
    if not os.path.isdir(DIST):
        gate("F-INT-4b.present", False, "site/dist missing — run fresh build")
        return
    # (a) du -sb dist <= 12 MB
    total = 0
    for root, _dirs, files in os.walk(DIST):
        for fn in files:
            fp = os.path.join(root, fn)
            if not os.path.islink(fp):
                total += os.path.getsize(fp)
    gate("F-INT-4b.a-dist-size", total <= 12_000_000, f"{total} B (<=12,000,000)")

    # fallback tier report (A4 ladder)
    if total > 11_500_000:
        tier = "FAIL>11.5MB (ladder: drop Inter SemiBold, then JetBrains Mono)"
    else:
        tier = "Tier 0 (all 3 stacks retained)"

    # (b) dist/assets/*.js <= 6 MB
    assets = os.path.join(DIST, "assets")
    js_max = 0
    if os.path.isdir(assets):
        for fn in os.listdir(assets):
            if fn.endswith(".js"):
                js_max = max(js_max, os.path.getsize(os.path.join(assets, fn)))
    gate("F-INT-4b.b-js-size", js_max <= 6_000_000, f"max_js={js_max} B (<=6,000,000)")

    # (c) twins: site/data == docs/data for 3 canonical
    twin_ok = True
    twin_detail = []
    import hashlib
    for twin in ("contests.json", "precincts.geojson", "provenance-manifest.json"):
        a = os.path.join(DATA, twin)
        b = os.path.join(DOCS, "data", twin)
        ha = hashlib.sha256(open(a, "rb").read()).hexdigest() if os.path.exists(a) else None
        hb = hashlib.sha256(open(b, "rb").read()).hexdigest() if os.path.exists(b) else None
        if ha != hb or ha is None:
            twin_ok = False
        twin_detail.append(f"{twin}:{'OK' if ha == hb and ha else 'DIFF'}")
    gate("F-INT-4b.c-twins", twin_ok, " ".join(twin_detail))

    # (d) scoped Inv-6 validate_tokens exit 0
    r = subprocess.run([PY, "-B", VALIDATOR, TOKENS], capture_output=True, text=True)
    gate("F-INT-4b.d-tokens", r.returncode == 0, f"exit={r.returncode}")

    # (e) z14 MVT >= 97% in-precinct
    precincts = load_json(os.path.join(DATA, "precincts.geojson"))
    by_wp_geom = {}
    for f in precincts["features"]:
        wp = int(f["properties"]["ward_precinct"])
        g26 = f["properties"].get("geom_2026")
        by_wp_geom[wp] = shape(g26) if g26 else shape(f["geometry"])
    zs = load_z(os.path.join(SITE, "tiles", "w44-parcels.pmtiles"), 14)
    total_f = inside = 0
    for (z, x, y), raw in zs.items():
        d = mapbox_vector_tile.decode(raw, default_options={"y_coord_down": True})
        tb = tile_bounds(z, x, y)
        minx, miny, maxx, maxy = tb
        for lname, layer in d.items():
            if lname != "parcels":
                continue
            for feat in layer.get("features", []):
                pts = all_coords(feat.get("geometry") or {})
                if not pts:
                    continue
                cx = sum(p[0] for p in pts) / len(pts)
                cy = sum(p[1] for p in pts) / len(pts)
                lon = minx + (cx / 4096.0) * (maxx - minx)
                lat = maxy - (cy / 4096.0) * (maxy - miny)
                wp = int(feat["properties"].get("ward_precinct", 0))
                total_f += 1
                poly = by_wp_geom.get(wp)
                if poly is not None and poly.contains(Point(lon, lat)):
                    inside += 1
    frac = inside / total_f if total_f else 0.0
    gate("F-INT-4b.e-mvt-decode", frac >= 0.97,
         f"{inside}/{total_f} = {100*frac:.2f}% (>=97.0%)")

    # (f) tsc --noEmit clean
    tsc = os.path.join(SITE, "node_modules", ".bin", "tsc")
    if os.path.exists(tsc):
        tr = subprocess.run([tsc, "--noEmit"], cwd=SITE, capture_output=True, text=True)
        gate("F-INT-4b.f-tsc", tr.returncode == 0, f"exit={tr.returncode}")
    else:
        gate("F-INT-4b.f-tsc", False, "tsc not installed")

    # (g) no CDN refs in dist
    cdn = []
    for root, _dirs, files in os.walk(DIST):
        for fn in files:
            if fn.endswith((".js", ".html", ".css")):
                if "fonts.openmaptiles.org" in open(os.path.join(root, fn), encoding="utf-8", errors="ignore").read():
                    cdn.append(os.path.join(root, fn))
    gate("F-INT-4b.g-no-cdn-dist", not cdn, f"cdn_files={len(cdn)}")

    # glyph copy present in dist
    dist_glyphs = os.path.join(DIST, "glyphs")
    dg_ok = os.path.isdir(dist_glyphs) and all(
        os.path.exists(os.path.join(dist_glyphs, s, f))
        for s in ("Inter Regular", "Inter SemiBold", "JetBrains Mono Regular")
        for f in ("0-255.pbf", "8192-8447.pbf")
    )
    gate("F-INT-4b.dist-glyphs", dg_ok, "dist/glyphs 6 PBFs")
    print(f"INFO F-INT-4b.size={total} B tier={tier}")


# ── F-PII-1 ────────────────────────────────────────────────────────────
PII_RE = re.compile(r"contact_|owner|donor|contributor|email|phone", re.IGNORECASE)
ALLOW = re.compile(r"schoolboard_4a_leader|schoolboard_4a_runner_up|legacy_2019_mayor_leader")
NARRATIVE_ATTR = re.compile(r"ward44-narrative/attribution", re.IGNORECASE)


def scan_pii_obj(obj, path, hits):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(k, str):
                if NARRATIVE_ATTR.search(k):
                    hits.append(f"{path}.{k}=narrative_attr")
                elif PII_RE.search(k) and not ALLOW.search(k):
                    hits.append(f"{path}.{k}")
            scan_pii_obj(v, f"{path}.{k}", hits)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            scan_pii_obj(v, f"{path}[{i}]", hits)


def f_pii():
    targets = []
    for fn in os.listdir(DATA):
        if fn.endswith((".geojson", ".json")):
            targets.append(os.path.join(DATA, fn))
    dist_data = os.path.join(DIST, "data")
    if os.path.isdir(dist_data):
        for fn in os.listdir(dist_data):
            if fn.endswith((".geojson", ".json")):
                targets.append(os.path.join(dist_data, fn))
    hits = []
    for t in targets:
        try:
            obj = load_json(t)
        except Exception as e:
            hits.append(f"{os.path.basename(t)}:PARSE:{e}")
            continue
        scan_pii_obj(obj, os.path.basename(t), hits)
    gate("F-PII-1.zero-pii", not hits, f"hits={hits[:5]} (n={len(hits)})")

    # two-sided non-vacuity: inject PII into a /tmp copy and confirm detection
    tmpd = tempfile.mkdtemp(prefix="w44-pii-")
    probe = {"features": [{"properties": {"contact_email": "x@y.z", "owner_name": "someone"}}]}
    hits2 = []
    scan_pii_obj(probe, "injected", hits2)
    gate("F-PII-1.nonvacuous", len(hits2) >= 2, f"injected_hits={len(hits2)}")
    shutil.rmtree(tmpd, ignore_errors=True)


def main():
    print(f"ROOT={ROOT}")
    print(f"BASE_HEAD={BASE_HEAD}")
    f_tok_1()
    f_rel()
    f_cart()
    f_int_4b()
    f_pii()
    n_fail = sum(1 for _n, ok, _d in results if not ok)
    print(f"\nGATES: {len(results)} total, {len(results)-n_fail} pass, {n_fail} fail")
    if n_fail:
        print("RESULT: FAIL")
        return 1
    print("RESULT: PASS (all remediation gates green)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
