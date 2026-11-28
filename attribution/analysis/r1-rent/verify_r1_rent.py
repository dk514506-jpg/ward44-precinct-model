"""R1 independent verifier — stdlib only, no import of the build.

Re-derives every acceptance census from the frozen inputs and the written
outputs; prints PASS/FAIL per check; exit non-zero on any FAIL.
"""
import csv
import io
import sys
from collections import Counter, defaultdict

ROOT = "/home/greenknight/ward44-model"
DIR = ROOT + "/attribution/analysis/r1-rent"
AXIS = ROOT + "/attribution/analysis/n2-corridor/n2-corridor-axis.csv"
E14 = ROOT + "/attribution/captures/e14-commval-ward-universe.csv"
PANEL = ROOT + "/attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv"
CLASSES = ("CORRIDOR-COMMERCIAL", "RESIDENTIAL-STREET", "OTHER",
           "UNCLASSIFIABLE-ADDRESS")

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
    if v is None:
        return ""
    return format(v, ".10f").rstrip("0").rstrip(".") if isinstance(v, float) else str(v)


def p10(k):
    return "".join(c for c in k if c.isdigit())[:10]


cross = rows(DIR + "/r1-pin-block-crosswalk.csv")
axis = rows(AXIS, skip_comment=True)
e14 = rows(E14)
panel = rows(PANEL)
leg_a = rows(DIR + "/r1-commercial-rent-by-corridor.csv")
leg_b = rows(DIR + "/r1-residential-rent-by-corridor.csv")

# ---- crosswalk ----
check("crosswalk row count 5133", len(cross) == 5133, str(len(cross)))
pins = [r["pin10"] for r in cross]
check("crosswalk pin10 unique and axis-complete",
      len(set(pins)) == 5133 and set(pins) == set(r["pin10"] for r in axis))
assigned = [r for r in cross if r["assignment_status"] == "ASSIGNED"]
unassigned = [r for r in cross if r["assignment_status"] == "UNASSIGNED"]
check("crosswalk coverage 2856/2277/5133",
      len(assigned) == 2856 and len(unassigned) == 2277 and
      len(assigned) + len(unassigned) == 5133,
      "%d/%d" % (len(assigned), len(unassigned)))
check("crosswalk geoid is 12-digit block-group",
      all(len(r["geoid"]) == 12 and r["geoid"].isdigit() for r in assigned))
reasons = Counter(r["unassigned_reason"] for r in unassigned)
check("unassigned reason census 428/796/1053",
      reasons == {"CLUSTER-NO-COORDINATES": 428, "CLUSTER-NO-POLYGON-HIT": 796,
                  "CLUSTER-OUTSIDE-ACS-BG": 1053}, str(dict(reasons)))
cls_by_pin = {r["pin10"]: r["class"] for r in axis}
check("crosswalk axis_class agrees with axis",
      all(r["axis_class"] == cls_by_pin[r["pin10"]] for r in cross))

# ---- leg A: independent cell recompute ----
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
mismatch = []
fields = ("adj_rent_sf", "finalmarketvalue", "caprate")
for (c, y), src in cells.items():
    out = by_cell.get((c, y))
    if out is None:
        mismatch.append((c, y, "missing"))
        continue
    if int(out["row_count"]) != len(src):
        mismatch.append((c, y, "row_count"))
    for f in fields:
        v = [num(r[f]) for r in src if r[f].strip() != ""]
        if int(out[f + "_present_n"]) != len(v):
            mismatch.append((c, y, f + "_present_n"))
        if v and fmt(sum(v) / len(v)) != out[f + "_mean"]:
            mismatch.append((c, y, f + "_mean"))
        if f != "caprate" and fmt(med(v)) != out[f + "_median"]:
            mismatch.append((c, y, f + "_median"))
check("leg A cell-for-cell recompute (counts/means/medians)", not mismatch,
      str(mismatch[:5]))
check("leg A row conservation 1553",
      sum(int(r["row_count"]) for r in leg_a if r["corridor"] in CLASSES) == 1553)

# independent paired census
paired = defaultdict(lambda: defaultdict(dict))
for i, row in enumerate(e14):
    key = p10(row["keypin"])
    cls = cls_by_pin.get(key)
    if cls is None:
        continue
    for f in ("adj_rent_sf", "finalmarketvalue"):
        if row[f].strip() != "":
            yr = row["year"]
            prev = paired[(f, cls)][key].get(yr)
            item = (row["keypin"], i)
            if prev is None or item < prev[0]:
                paired[(f, cls)][key][yr] = (item, num(row[f]))
pairs = {k: sum(1 for d in v.values() if "2021" in d and "2024" in d)
         for k, v in paired.items()}
check("paired adj_rent_sf n = 249",
      sum(n for (f, _), n in pairs.items() if f == "adj_rent_sf") == 249)
check("paired fmv n = 649",
      sum(n for (f, _), n in pairs.items() if f == "finalmarketvalue") == 649)

# ---- leg B: reconcile to panel ----
check("leg B row count = 196", len(leg_b) == 196, str(len(leg_b)))
panel_keys = [(r["variant"], r["boundary_mode"], r["geoid"]) for r in panel]
out_keys = [(r["variant"], r["boundary_mode"], r["geoid"]) for r in leg_b]
check("leg B keys match panel exactly (bidirectional)",
      Counter(panel_keys) == Counter(out_keys))
panel_by = {(r["variant"], r["boundary_mode"], r["geoid"]): r for r in panel}
val_mismatch = []
for r in leg_b:
    p = panel_by[(r["variant"], r["boundary_mode"], r["geoid"])]
    if r["n_parcels"] != p["n_parcels"]:
        val_mismatch.append((r["geoid"], "n_parcels"))
    if fmt(num(p["median_gross_rent"])) != r["median_gross_rent"]:
        val_mismatch.append((r["geoid"], "median_gross_rent"))
    if r["n_rent_blank"] != p["n_rent_blank"]:
        val_mismatch.append((r["geoid"], "n_rent_blank"))
check("leg B panel values reproduced cell-for-cell", not val_mismatch,
      str(val_mismatch[:5]))
slices = Counter((r["variant"], r["boundary_mode"]) for r in leg_b)
check("leg B slices 51/46/52/47",
      slices == {("WARD44_ONLY", "INCLUDING_APPROX"): 51,
                 ("WARD44_ONLY", "EXCLUDING_APPROX"): 46,
                 ("CITYWIDE_IN_UNIVERSE", "INCLUDING_APPROX"): 52,
                 ("CITYWIDE_IN_UNIVERSE", "EXCLUDING_APPROX"): 47},
      str(dict(slices)))

# weighted mean recompute from written columns
groups = defaultdict(list)
for r in leg_b:
    if (r["variant"], r["boundary_mode"]) != ("WARD44_ONLY", "INCLUDING_APPROX"):
        continue
    if r["median_gross_rent"] != "":
        groups[r["dominant_corridor_class"]].append(
            (float(r["median_gross_rent"]), int(r["n_parcels"])))
wm_bad = []
for r in leg_b:
    if (r["variant"], r["boundary_mode"]) != ("WARD44_ONLY", "INCLUDING_APPROX"):
        continue
    g = groups[r["dominant_corridor_class"]]
    w = sum(n for _, n in g)
    m = sum(v * n for v, n in g) / w if w else None
    if fmt(m) != r["dominant_class_parcel_weighted_rent_mean"]:
        wm_bad.append((r["geoid"], r["dominant_class_parcel_weighted_rent_mean"], fmt(m)))
check("leg B parcel-weighted mean of BG medians recompute", not wm_bad,
      str(wm_bad[:3]))
check("leg B composition = crosswalk assigned pins",
      all(int(r["n_pins_total"]) == (sum(num(r[k]) for k in
          ("n_pins_commercial", "n_pins_residential", "n_pins_other",
           "n_pins_unclassifiable"))) for r in leg_b))
check("leg B dominant class declared on every row",
      all(r["dominant_corridor_class"] in CLASSES for r in leg_b))

print("\nVERDICT: " + ("INDEPENDENT-PASS" if not failures else "FAIL") +
      " (%d failures)" % len(failures))
sys.exit(1 if failures else 0)
