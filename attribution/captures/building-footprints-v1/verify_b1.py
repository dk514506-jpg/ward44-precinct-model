"""Independent B1 verifier — re-derives acceptance facts without importing build_b1."""
import csv
import hashlib
import json
import os
import sys
from collections import Counter, defaultdict

import pandas as pd
from pyproj import Transformer
from shapely.geometry import shape, Point
from shapely.prepared import prep
from shapely.ops import unary_union

ROOT = "/home/greenknight/ward44-model"
STAGE = os.path.dirname(os.path.abspath(__file__))
fails = []


def check(name, ok, detail=""):
    print(("PASS" if ok else "FAIL"), name, detail)
    if not ok:
        fails.append(name)


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


# 1. probe byte-stable + chunk-log discipline
check("probe-sha", sha(os.path.join(STAGE, "b1-source-probe.md")) ==
      "f4a1bf05c368e25ed56111d8bcecdb624639af1486e5870b72d9c2a3483f6628")
rows = list(csv.DictReader(open(os.path.join(STAGE, "chunk-log.csv"))))
check("chunklog-10-fetch-rows", len(rows) == 10, "rows=%d" % len(rows))
check("chunklog-single-host", all(r["host"] == "data.cityofchicago.org" for r in rows))
check("chunklog-zero-retries", all(int(r["retry_count"]) == 0 for r in rows))
check("chunklog-all-captured", all(r["status"] == "CAPTURED" for r in rows))

# 2. source census re-derived independently
src = json.load(open(os.path.join(STAGE, "bulk/footprints-ward44-source.json")))
check("source-9675", len(src) == 9675, "n=%d" % len(src))
check("source-distinct-bldg-id", len({str(r["bldg_id"]) for r in src}) == 9675)

m4 = unary_union([shape(f["geometry"]) for f in json.load(
    open(os.path.join(ROOT, "verified/stage-1/M4-ward44-boundary.geojson")))["features"]])
m4p = prep(m4)
intersecting = [r for r in src if m4p.intersects(shape(r["the_geom"]))]
check("intersecting-6917", len(intersecting) == 6917, "n=%d" % len(intersecting))

# 3. geojson feature census: every intersecting feature exactly once
geo = json.load(open(os.path.join(STAGE, "b1-footprints-ward44.geojson")))
feats = geo["features"]
check("geojson-count", len(feats) == 6917, "n=%d" % len(feats))
check("geojson-unique-bldg-id",
      len({f["properties"]["bldg_id"] for f in feats}) == len(feats))
check("geojson-id-set-equals-source-intersecting",
      {f["properties"]["bldg_id"] for f in feats} ==
      {str(r["bldg_id"]) for r in intersecting})
check("geojson-height-absence-declared",
      geo["b1_metadata"]["height_column"].startswith("ABSENT") and
      all(f["properties"]["height_m"] is None for f in feats))

# 4. join re-derived with a reverse (polygon -> centroid) method
TX = Transformer.from_crs("EPSG:4326", "EPSG:6454", always_xy=True)
pts = [(shape(r["the_geom"]).centroid, str(r["bldg_id"])) for r in intersecting]
n4 = json.load(open(os.path.join(
    ROOT, "attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson")))
centroid_pin = {}
for f in n4["features"]:
    g = shape(f["geometry"])
    p = str(f["properties"]["pin10"])
    for c, bid in pts:
        if g.covers(c):
            centroid_pin.setdefault(bid, []).append(p)
check("unjoined-3", sum(1 for r in intersecting
                        if str(r["bldg_id"]) not in centroid_pin) == 3)
amb = sum(1 for v in centroid_pin.values() if len(set(v)) > 1)
check("ambiguous-56", amb == 56, "n=%d" % amb)

# 5. by-pin census + assessor arithmetic
bp = list(csv.DictReader(open(os.path.join(STAGE, "b1-footprint-by-pin.csv"))))
check("bypin-rows", len(bp) == 5135, "n=%d" % len(bp))
uni = Counter(r["universe"] for r in bp)
check("universe-2925-2208-2",
      uni["RESIDENTIAL-E13"] == 2925 and uni["OUT-OF-UNIVERSE-NON-E13"] == 2208
      and uni["NON-AXIS-FOOTPRINT-PIN"] == 2, str(dict(uni)))
e13rows = [r for r in bp if r["universe"] == "RESIDENTIAL-E13"]
present = sum(r["status"] == "FOOTPRINT-PRESENT" for r in e13rows)
absent = sum(r["status"] == "FOOTPRINT-ABSENT" for r in e13rows)
check("e13-present-absent-conserves", present + absent == 2925,
      "%d+%d" % (present, absent))
check("out-of-universe-status",
      all(r["status"] == "NO-FOOTPRINT-OUT-OF-UNIVERSE" or r["footprint_n"] != "0"
          for r in bp if r["universe"] == "OUT-OF-UNIVERSE-NON-E13"))
# delta arithmetic + tolerance class
bad_delta = 0
bad_class = 0
within_hi = within_lo = out_hi = out_lo = zero = nofp = 0
for r in bp:
    if r["delta_ft2"] and r["assessor_char_bldg_sf_ft2"]:
        d = float(r["delta_ft2"])
        fp = float(r["footprint_area_ft2_sum"])
        ass = float(r["assessor_char_bldg_sf_ft2"])
        if abs(d - (fp - ass)) > 0.001:
            bad_delta += 1
        pct = float(r["delta_pct"])
        want = ("WITHIN-TOL-HIGH" if pct > 0 else "WITHIN-TOL-LOW") if abs(pct) <= 0.20 \
            else ("OUT-OF-TOL-HIGH" if pct > 0 else "OUT-OF-TOL-LOW")
        if r["delta_class"] != want:
            bad_class += 1
        if r["delta_class"] == "WITHIN-TOL-HIGH":
            within_hi += 1
        elif r["delta_class"] == "WITHIN-TOL-LOW":
            within_lo += 1
        elif r["delta_class"] == "OUT-OF-TOL-HIGH":
            out_hi += 1
        elif r["delta_class"] == "OUT-OF-TOL-LOW":
            out_lo += 1
    if r["delta_class"] == "ZERO-ASSESSOR-AREA":
        zero += 1
    if r["delta_class"] == "NO-FOOTPRINT-RESIDENTIAL":
        nofp += 1
check("delta-arithmetic", bad_delta == 0, "bad=%d" % bad_delta)
check("delta-tolerance-classes", bad_class == 0, "bad=%d" % bad_class)
check("deltas-both-ways", out_hi > 0 and out_lo > 0,
      "hi=%d lo=%d within_hi=%d within_lo=%d zero=%d nofp=%d" %
      (out_hi, out_lo, within_hi, within_lo, zero, nofp))

# example per-card sum (per-PIN latest year) = 3,619 + 960
ex = next(r for r in bp if r["pin10"] == "1420108011")
check("example-4579", abs(float(ex["assessor_char_bldg_sf_ft2"]) - 4579.0) < 0.001
      and int(ex["assessor_n_cards"]) == 2)

# 6. density ground-coverage ratio re-derived
den = list(csv.DictReader(open(os.path.join(STAGE, "b1-density-by-corridor.csv"))))
check("density-5-rows", len(den) == 5)
bad_ratio = 0
for r in den:
    ratio = float(r["ground_coverage_ratio"])
    want = float(r["footprint_projection_m2"]) / float(r["n4_parcel_m2"])
    if abs(ratio - want) > 2e-9:
        bad_ratio += 1
check("density-ratio-m2-over-m2", bad_ratio == 0, "bad=%d" % bad_ratio)
check("density-ground-coverage-label",
      all("GROUND-COVERAGE, NOT GFA/parcel" in r["ratio_basis"] for r in den))
classes = [r for r in den if r["corridor_class"] != "WARD-TOTAL"]
check("density-pin-conservation",
      sum(int(r["pin_n"]) for r in classes) == 5133)
check("density-footprint-conservation",
      sum(int(r["footprint_n"]) for r in classes) ==
      int(next(r for r in den if r["corridor_class"] == "WARD-TOTAL")["footprint_n"]))

if fails:
    print("INDEPENDENT-PASS FAIL —", len(fails), "failures:", fails)
    sys.exit(1)
print("INDEPENDENT-PASS CLEAN — 0 failures")
