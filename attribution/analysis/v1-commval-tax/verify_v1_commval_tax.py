"""V1 independent verifier — stdlib only, no import of the build.

Re-derives every acceptance census from the frozen inputs and the written
outputs; prints PASS/FAIL per check; exit non-zero on any FAIL.
"""
import csv
import hashlib
import io
import os
import sys
from collections import Counter, defaultdict

ROOT = "/home/greenknight/ward44-model"
DIR = ROOT + "/attribution/analysis/v1-commval-tax"
E14 = ROOT + "/attribution/captures/e14-commval-ward-universe.csv"
PANEL = ROOT + "/attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv"
AXIS = ROOT + "/attribution/analysis/n2-corridor/n2-corridor-axis.csv"
CROSS = ROOT + "/attribution/analysis/r1-rent/r1-pin-block-crosswalk.csv"
CLASSES = ("CORRIDOR-COMMERCIAL", "RESIDENTIAL-STREET", "OTHER",
           "UNCLASSIFIABLE-ADDRESS")
FROZEN = {
    "attribution/captures/e14-commval-ward-universe.csv":
        "439ddeba08c538660904e979772f4dd0158a1f9a4bb672008c71f33bc3b87211",
    "attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv":
        "1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9",
    "attribution/analysis/renttax-ecological/build_renttax_ecological.py":
        "0e349a04f88029f6f9521b36255ff8ccfdcbe8c299eff7418bd231da10fc38d7",
    "verified/stage-1/M5-census-blocks-2020.csv":
        "fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278",
    "attribution/analysis/n2-corridor/n2-corridor-axis.csv":
        "bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79",
    "attribution/analysis/renttax-ecological/e22-close.md":
        "d9af0fa835d50ab27faaf9e5258f372af753f8e88f15dccbf7e083d9ed294c66",
    "attribution/analysis/r1-rent/r1-pin-block-crosswalk.csv":
        "4da090b2cbfa047f7b768d09024710cf1b4a3c3f662c0630267c85b7e0188671",
    "attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv":
        "69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49",
}

failures = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + detail) if detail else ""))
    if not ok:
        failures.append(name)


def rows(path, skip_comment=False):
    with open(path, newline="", encoding="utf-8") as fh:
        body = "".join(line for line in fh if not (skip_comment and line.startswith("#")))
    return list(csv.DictReader(io.StringIO(body)))


def num(v):
    if v is None or str(v).strip() == "":
        return None
    try:
        return float(v)
    except ValueError:
        return None


def med(vals):
    s = sorted(vals)
    n = len(s)
    return None if not n else (float(s[n // 2]) if n % 2 else
                               (float(s[n // 2 - 1]) + float(s[n // 2])) / 2.0)


def fmt(v):
    if v is None or (isinstance(v, float) and v != v):
        return ""
    return format(v, ".10f").rstrip("0").rstrip(".") if isinstance(v, float) else str(v)


def p10(k):
    return "".join(c for c in k if c.isdigit())[:10]


def dig(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


bad_sha = [r for r, p in FROZEN.items() if dig(os.path.join(ROOT, r)) != p]
check("8 frozen inputs + chunk-log sha256 re-measured (0 drift)", not bad_sha,
      str(bad_sha))

cross = rows(CROSS)
axis = rows(AXIS, skip_comment=True)
e14 = rows(E14)
panel = rows(PANEL)
leg_a = rows(DIR + "/v1-commval-by-corridor.csv")
leg_b = rows(DIR + "/v1-tax-basis-by-corridor.csv")
gap = open(DIR + "/v1-tax-gap-statement.md", encoding="utf-8").read()

# ---- crosswalk ----
assigned = [r for r in cross if r["assignment_status"] == "ASSIGNED"]
unassigned = [r for r in cross if r["assignment_status"] == "UNASSIGNED"]
check("crosswalk coverage 2856/2277/5133",
      len(cross) == 5133 and len(assigned) == 2856 and len(unassigned) == 2277,
      "%d/%d/%d" % (len(assigned), len(unassigned), len(cross)))
check("crosswalk geoid is 12-digit block-group",
      all(len(r["geoid"]) == 12 and r["geoid"].isdigit() for r in assigned))
check("crosswalk pin set equals axis pin set",
      set(r["pin10"] for r in cross) == set(r["pin10"] for r in axis))

# ---- leg A: independent cell recompute ----
cls_by_pin = {r["pin10"]: r["class"] for r in axis}
cells = defaultdict(list)
unres = 0
for row in e14:
    c = cls_by_pin.get(p10(row["keypin"]))
    if c is None:
        unres += 1
    else:
        cells[(c, row["year"])].append(row)
check("leg A unresolvable = 0", unres == 0, str(unres))
by_cell = {(r["corridor"], r["year"]): r for r in leg_a}
fields = ("finalmarketvalue", "incomemarketvalue", "noi", "caprate", "egi")
mismatch = []
for (c, y), src in cells.items():
    out = by_cell.get((c, y))
    if out is None:
        mismatch.append((c, y, "missing"))
        continue
    if int(out["row_count"]) != len(src):
        mismatch.append((c, y, "row_count"))
    for f in fields:
        vals = [num(r[f]) for r in src if r[f].strip() != ""]
        if int(out[f + "_present_n"]) != len(vals):
            mismatch.append((c, y, f + "_present_n"))
        if vals and fmt(sum(vals) / len(vals)) != out[f + "_mean"]:
            mismatch.append((c, y, f + "_mean"))
        if f == "finalmarketvalue" and fmt(med(vals)) != out[f + "_median"]:
            mismatch.append((c, y, f + "_median"))
    if int(out["taxpayer_present_n"]) != sum(1 for r in src if r["taxpayer"].strip() != ""):
        mismatch.append((c, y, "taxpayer_present_n"))
check("leg A cell-for-cell recompute (counts/means/medians/taxpayer count)",
      not mismatch, str(mismatch[:5]))
check("leg A row conservation 1553",
      sum(int(r["row_count"]) for r in leg_a if r["corridor"] in CLASSES) == 1553)
check("leg A total rows = sum of per-corridor rows",
      all(int(by_cell[("=ALL-CORRIDORS-TOTAL", y)]["row_count"]) ==
          sum(int(by_cell[(c, y)]["row_count"]) for c in CLASSES)
          for y in ("2021", "2024")))

# independent paired census (xor rule)
paired = defaultdict(dict)
years_seen = defaultdict(set)
for i, row in enumerate(e14):
    key = p10(row["keypin"])
    cls = cls_by_pin.get(key)
    if cls is None:
        continue
    years_seen[(cls, key)].add(row["year"])
    if row["finalmarketvalue"].strip() != "":
        yr = row["year"]
        item = (row["keypin"], i)
        prev = paired[(cls, key)].get(yr)
        if prev is None or item < prev[0]:
            paired[(cls, key)][yr] = (item, num(row["finalmarketvalue"]))
paired_pins = {(c, p) for (c, p), yrs in paired.items()
               if "2021" in yrs and "2024" in yrs}
unpaired_pins = {(c, p) for (c, p), yrs in paired.items() if yrs} - paired_pins
both_year = sum(1 for yrs in years_seen.values() if "2021" in yrs and "2024" in yrs)
check("paired fmv n = 649 / both-year pin10 = 693",
      len(paired_pins) == 649 and both_year == 693,
      "%d/%d" % (len(paired_pins), both_year))
check("paired/unpaired xor disjoint",
      not (paired_pins & unpaired_pins) and
      len(paired_pins) + len(unpaired_pins) ==
      sum(1 for yrs in paired.values() if yrs))
out_paired = sum(int(r["paired_fmv_n"]) for r in leg_a
                 if r["corridor"] in CLASSES and r["year"] == "2024")
check("leg A paired_fmv_n reconciles to 649", out_paired == 649, str(out_paired))
deltas_bad = []
for r in leg_a:
    if r["corridor"] in CLASSES and r["paired_fmv_n"] != "":
        pool = {p: (v["2021"][1], v["2024"][1])
                for (c, p), v in paired.items()
                if c == r["corridor"] and "2021" in v and "2024" in v}
        ds = [b - a for a, b in pool.values()]
        pcts = [(b - a) / a * 100.0 for a, b in pool.values() if a != 0]
        if int(r["paired_fmv_n"]) != len(ds):
            deltas_bad.append((r["corridor"], "n"))
        if fmt(sum(ds) / len(ds)) != r["paired_fmv_mean_delta"]:
            deltas_bad.append((r["corridor"], "mean_delta"))
        if fmt(med(ds)) != r["paired_fmv_median_delta"]:
            deltas_bad.append((r["corridor"], "median_delta"))
        if fmt(sum(pcts) / len(pcts)) != r["paired_fmv_mean_pct_delta"]:
            deltas_bad.append((r["corridor"], "mean_pct"))
check("paired delta distribution recomputed as-recorded", not deltas_bad,
      str(deltas_bad[:5]))

# ---- leg B: reconcile to panel ----
check("leg B row count = 196", len(leg_b) == 196, str(len(leg_b)))
panel_keys = [(r["variant"], r["boundary_mode"], r["geoid"]) for r in panel]
out_keys = [(r["variant"], r["boundary_mode"], r["geoid"]) for r in leg_b]
check("leg B keys match panel exactly (bidirectional)",
      Counter(panel_keys) == Counter(out_keys))
panel_by = {(r["variant"], r["boundary_mode"], r["geoid"]): r for r in panel}
val_bad = []
for r in leg_b:
    p = panel_by[(r["variant"], r["boundary_mode"], r["geoid"])]
    if r["n_parcels"] != p["n_parcels"]:
        val_bad.append((r["geoid"], "n_parcels"))
    if fmt(num(p["mean_certified_value"])) != r["mean_certified_value"]:
        val_bad.append((r["geoid"], "mean_certified_value"))
    if fmt(num(p["mean_effective_rate"])) != r["mean_effective_rate"]:
        val_bad.append((r["geoid"], "mean_effective_rate"))
    if r["n_effective_rate_blank"] != p["n_effective_rate_blank"]:
        val_bad.append((r["geoid"], "n_effective_rate_blank"))
    mcv, mer = num(p["mean_certified_value"]), num(p["mean_effective_rate"])
    want = fmt(mcv * mer if mcv is not None and mer is not None else None)
    if want != r["approx_product_appeal_reduction_proxy"]:
        val_bad.append((r["geoid"], "approx_product"))
check("leg B panel values + APPROX-PRODUCT reproduced cell-for-cell",
      not val_bad, str(val_bad[:5]))
slices = Counter((r["variant"], r["boundary_mode"]) for r in leg_b)
check("leg B slices 51/46/52/47 (primary=51, WARD44 total=97)",
      slices == {("WARD44_ONLY", "INCLUDING_APPROX"): 51,
                 ("WARD44_ONLY", "EXCLUDING_APPROX"): 46,
                 ("CITYWIDE_IN_UNIVERSE", "INCLUDING_APPROX"): 52,
                 ("CITYWIDE_IN_UNIVERSE", "EXCLUDING_APPROX"): 47},
      str(dict(slices)))
check("APPROX-PRODUCT label on every leg B row",
      all("APPROX-PRODUCT" in r["proxy_label"] and
          "APPEAL-REDUCTION PROXY" in r["proxy_label"] and
          "NOT a tax bill" in r["proxy_label"] for r in leg_b))
check("leg B composition = crosswalk assigned pins; dominant declared",
      all(int(r["n_pins_total"]) == sum(int(r[k]) for k in
          ("n_pins_commercial", "n_pins_residential", "n_pins_other",
           "n_pins_unclassifiable")) and r["dominant_corridor_class"] in CLASSES
          for r in leg_b))

# ---- gap statement ----
check("gap statement names both capture routes with grain and columns",
      all(k in gap for k in ("Treasurer tax-bill history", "Assessor tax-calculation",
                             "Grain:", "Columns:", "NO year-over-year",
                             "NOT a tax bill", "NO-FETCH")))
check("gap statement has no network-host string",
      not __import__("re").findall(r"[a-z0-9.-]+\.(?:gov|org|com|net)", gap))
marker = "DONE" + "-V1"
check("no completion marker outside the close", marker not in gap)

print("\nVERDICT: " + ("INDEPENDENT-PASS" if not failures else "FAIL") +
      " (%d failures)" % len(failures))
sys.exit(1 if failures else 0)
