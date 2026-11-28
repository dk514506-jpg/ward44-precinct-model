"""Deterministic B1 build: ward-clipped footprints -> census, by-PIN, by-corridor.

No network in this script. Reads frozen bulk source + frozen inputs only.
Writes all three derived artifacts with fixed column order, sorted rows and
fixed rounding so re-runs are byte-identical.
"""
import csv
import json
import os
from collections import defaultdict

import pandas as pd
from pyproj import Transformer
from shapely.geometry import shape
from shapely.ops import unary_union
from shapely.strtree import STRtree

ROOT = "/home/greenknight/ward44-model"
STAGE = os.path.dirname(os.path.abspath(__file__))
FT2_PER_M2 = 10.7639  # charge-pinned conversion, used verbatim

M4 = unary_union([shape(f["geometry"]) for f in json.load(
    open(os.path.join(ROOT, "verified/stage-1/M4-ward44-boundary.geojson")))["features"]])

N4 = json.load(open(os.path.join(
    ROOT, "attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson")))
n4_geoms = [shape(f["geometry"]) for f in N4["features"]]
n4_pin = [str(f["properties"]["pin10"]) for f in N4["features"]]
n4_area = [float(f["properties"]["area_m2"]) for f in N4["features"]]
n4_tree = STRtree(n4_geoms)

n4_area_by_pin = defaultdict(float)
for p, a in zip(n4_pin, n4_area):
    n4_area_by_pin[p] += a

axis = pd.read_csv(os.path.join(ROOT, "attribution/analysis/n2-corridor/n2-corridor-axis.csv"),
                   dtype=str, comment="#")
axis_class = dict(zip(axis.pin10, axis["class"]))
AXIS = set(axis.pin10)

e13 = pd.read_csv(os.path.join(ROOT, "attribution/captures/e13-reschar-ward-universe.csv"), dtype=str)
e13["pin10"] = e13["pin"].str[:10]
e13["yr"] = pd.to_numeric(e13["year"], errors="coerce")
e13["sf"] = pd.to_numeric(e13["char_bldg_sf"], errors="coerce")
E13_PINS = set(e13.pin10)
latest = e13.groupby("pin")["yr"].transform("max")
e13_latest = e13[e13["yr"] == latest]
assessor = e13_latest.groupby("pin").agg(
    yr=("yr", "max"), n_cards=("sf", "size"), sf=("sf", "sum")).reset_index()
assessor["pin10"] = assessor["pin"].str[:10]
assessor = assessor.groupby("pin10").agg(
    yr=("yr", "max"), n_cards=("n_cards", "sum"), sf=("sf", "sum")).reset_index()
assessor_by_pin = {r.pin10: (float(r.yr), int(r.n_cards), float(r.sf))
                   for r in assessor.itertuples()}

source = json.load(open(os.path.join(STAGE, "bulk/footprints-ward44-source.json")))
TX = Transformer.from_crs("EPSG:4326", "EPSG:6454", always_xy=True)

# --- census -------------------------------------------------------------
raw_n = len(source)
ids = [str(r["bldg_id"]) for r in source]
distinct_n = len(set(ids))
dup_n = raw_n - distinct_n
seen = set()
uniq = []
for r in source:
    if str(r["bldg_id"]) in seen:
        continue
    seen.add(str(r["bldg_id"]))
    uniq.append(r)

features = []
join_counts = defaultdict(list)   # pin10 -> list of area_m2
join_ambig = 0
join_unjoined = 0
outside_m4 = 0
for r in uniq:
    g = shape(r["the_geom"])
    if not M4.intersects(g):
        outside_m4 += 1
        continue
    c = g.centroid
    cand = []
    for j in n4_tree.query(c):
        poly = n4_geoms[int(j)]
        if poly.covers(c):
            cand.append((n4_area[int(j)], n4_pin[int(j)]))
    joined_pin = ""
    if cand:
        pins = sorted(set(p for _, p in cand))
        if len(pins) > 1:
            join_ambig += 1
        # declared rule: smallest-area covering parcel wins (most specific)
        joined_pin = min(cand)[1]
        join_counts[joined_pin].append(0.0)  # placeholder replaced below
    else:
        join_unjoined += 1
    gm = unary_union([g]) if g.geom_type == "MultiPolygon" else g
    from shapely.ops import transform as shp_transform
    gm6454 = shp_transform(lambda x, y, z=None: TX.transform(x, y), gm)
    area_m2 = round(gm6454.area, 6)
    if joined_pin:
        join_counts[joined_pin][-1] = area_m2
    props = {
        "bldg_id": str(r["bldg_id"]),
        "year_built": r.get("year_built", ""),
        "stories": r.get("stories", ""),
        "no_stories": r.get("no_stories", ""),
        "bldg_sq_fo": r.get("bldg_sq_fo", ""),
        "shape_area": r.get("shape_area", ""),
        "bldg_statu": r.get("bldg_statu", ""),
        "area_m2": area_m2,
        "area_ft2": round(area_m2 * FT2_PER_M2, 6),
        "cent_pin10": joined_pin,
        "join_status": "JOINED" if joined_pin else "UNJOINED",
        "height_m": None,
        "height_note": "NO HEIGHT COLUMN IN SOURCE (as-published; absent declared)",
    }
    features.append({"type": "Feature", "geometry": json.loads(json.dumps(r["the_geom"])),
                     "properties": props})

features.sort(key=lambda f: int(f["properties"]["bldg_id"]))

geo = {
    "type": "FeatureCollection",
    "b1_metadata": {
        "source_dataset": "syp8-uezg",
        "source_host": "data.cityofchicago.org",
        "source_rows_bbox_query": raw_n,
        "duplicate_bldg_id_dropped": dup_n,
        "outside_m4": outside_m4,
        "intersecting_feature_count": len(features),
        "join_rule": "footprint centroid covered by N4 polygon -> N4 pin10; multi-pin ties -> smallest-area parcel",
        "join_ambiguous": join_ambig,
        "join_unjoined": join_unjoined,
        "year_columns_as_published": ["year_built", "stories", "no_stories"],
        "height_column": "ABSENT (declared; no height synthesized)",
        "area_basis": "EPSG:6454 projection area (m2); ft2 = m2 * 10.7639",
    },
    "features": features,
}
with open(os.path.join(STAGE, "b1-footprints-ward44.geojson"), "w") as fh:
    json.dump(geo, fh, sort_keys=True, separators=(",", ":"))

# --- footprint-by-pin ---------------------------------------------------
TOL = 0.20
rows = []
for pin in sorted(set(join_counts) | E13_PINS | AXIS):
    in_axis = pin in AXIS
    in_e13 = pin in E13_PINS
    if in_e13:
        universe = "RESIDENTIAL-E13"
    elif in_axis:
        universe = "OUT-OF-UNIVERSE-NON-E13"
    else:
        universe = "NON-AXIS-FOOTPRINT-PIN"
    areas = sorted(join_counts.get(pin, []))
    fp_n = len(areas)
    fp_m2 = round(sum(areas), 6)
    fp_ft2 = round(fp_m2 * FT2_PER_M2, 6)
    fp_m2_mean = round(fp_m2 / fp_n, 6) if fp_n else 0.0
    fp_ft2_mean = round(fp_ft2 / fp_n, 6) if fp_n else 0.0
    area_list = "|".join("%.6f" % a for a in areas)
    if in_e13:
        yr, nc, sf = assessor_by_pin[pin]
        assessor_yr = "%g" % yr
        assessor_cards = nc
        assessor_ft2 = round(sf, 6)
    else:
        assessor_yr = ""
        assessor_cards = 0
        assessor_ft2 = ""
    if fp_n:
        status = "FOOTPRINT-PRESENT"
    else:
        status = "FOOTPRINT-ABSENT" if in_e13 else "NO-FOOTPRINT-OUT-OF-UNIVERSE"
    delta_ft2 = ""
    delta_pct = ""
    delta_class = ""
    if in_e13 and fp_n and assessor_ft2 > 0:
        delta_ft2 = round(fp_ft2 - assessor_ft2, 6)
        delta_pct = round(delta_ft2 / assessor_ft2, 6)
        if abs(delta_pct) <= TOL:
            delta_class = "WITHIN-TOL-HIGH" if delta_ft2 > 0 else "WITHIN-TOL-LOW"
        else:
            delta_class = "OUT-OF-TOL-HIGH" if delta_ft2 > 0 else "OUT-OF-TOL-LOW"
    elif in_e13 and not fp_n:
        delta_class = "NO-FOOTPRINT-RESIDENTIAL"
    elif in_e13:
        delta_class = "ZERO-ASSESSOR-AREA"
    elif not in_e13:
        delta_class = "OUT-OF-UNIVERSE-NO-CROSSCHECK"
    rows.append({
        "pin10": pin,
        "universe": universe,
        "axis_class": axis_class.get(pin, ""),
        "status": status,
        "assessor_latest_year": assessor_yr,
        "assessor_n_cards": assessor_cards,
        "assessor_char_bldg_sf_ft2": assessor_ft2,
        "footprint_n": fp_n,
        "footprint_area_m2_sum": fp_m2,
        "footprint_area_ft2_sum": fp_ft2,
        "footprint_area_m2_per_structure": fp_m2_mean,
        "footprint_area_ft2_per_structure": fp_ft2_mean,
        "per_structure_area_m2_list": area_list,
        "delta_ft2": delta_ft2,
        "delta_pct": delta_pct,
        "delta_class": delta_class,
    })

bypin_cols = ["pin10", "universe", "axis_class", "status", "assessor_latest_year",
              "assessor_n_cards", "assessor_char_bldg_sf_ft2", "footprint_n",
              "footprint_area_m2_sum", "footprint_area_ft2_sum",
              "footprint_area_m2_per_structure", "footprint_area_ft2_per_structure",
              "per_structure_area_m2_list", "delta_ft2", "delta_pct", "delta_class"]
with open(os.path.join(STAGE, "b1-footprint-by-pin.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=bypin_cols, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)

# --- density-by-corridor (ground coverage, projection/parcel, m2/m2) ---
by_class = defaultdict(lambda: {"pins": 0, "fp": 0, "fpm2": 0.0, "n4m2": 0.0})
for pin in AXIS:
    cls = axis_class.get(pin, "")
    acc = by_class[cls]
    acc["pins"] += 1
    acc["fp"] += len(join_counts.get(pin, []))
    acc["fpm2"] += sum(join_counts.get(pin, []))
    acc["n4m2"] += n4_area_by_pin.get(pin, 0.0)

dens_cols = ["corridor_class", "pin_n", "footprint_n", "footprint_projection_m2",
             "n4_parcel_m2", "ground_coverage_ratio", "ratio_basis", "source_pin"]
with open(os.path.join(STAGE, "b1-density-by-corridor.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=dens_cols, lineterminator="\n")
    w.writeheader()
    tot = {"pins": 0, "fp": 0, "fpm2": 0.0, "n4m2": 0.0}
    for cls in sorted(by_class):
        acc = by_class[cls]
        ratio = round(acc["fpm2"] / acc["n4m2"], 9) if acc["n4m2"] else ""
        w.writerow({"corridor_class": cls, "pin_n": acc["pins"], "footprint_n": acc["fp"],
                    "footprint_projection_m2": round(acc["fpm2"], 6),
                    "n4_parcel_m2": round(acc["n4m2"], 6),
                    "ground_coverage_ratio": ratio,
                    "ratio_basis": "footprint_projection_m2 / N4 area_m2 (EPSG:6454); GROUND-COVERAGE, NOT GFA/parcel",
                    "source_pin": "N2 axis (frozen) + N4 area_m2 (gated)"})
        for k in tot:
            tot[k] += acc[k]
    ratio = round(tot["fpm2"] / tot["n4m2"], 9) if tot["n4m2"] else ""
    w.writerow({"corridor_class": "WARD-TOTAL", "pin_n": tot["pins"], "footprint_n": tot["fp"],
                "footprint_projection_m2": round(tot["fpm2"], 6),
                "n4_parcel_m2": round(tot["n4m2"], 6),
                "ground_coverage_ratio": ratio,
                "ratio_basis": "footprint_projection_m2 / N4 area_m2 (EPSG:6454); GROUND-COVERAGE, NOT GFA/parcel",
                "source_pin": "N2 axis (frozen) + N4 area_m2 (gated)"})

# --- census print -------------------------------------------------------
print("RAW bbox rows", raw_n, "distinct bldg_id", distinct_n, "dup", dup_n)
print("outside M4", outside_m4, "intersecting features", len(features))
print("join ambiguous", join_ambig, "join unjoined", join_unjoined)
print("by-pin rows", len(rows))
from collections import Counter
print("universe", Counter(r["universe"] for r in rows))
print("status", Counter(r["status"] for r in rows))
print("delta_class", Counter(r["delta_class"] for r in rows))
e13rows = [r for r in rows if r["universe"] == "RESIDENTIAL-E13"]
print("e13 present", sum(r["status"] == "FOOTPRINT-PRESENT" for r in e13rows),
      "e13 absent", sum(r["status"] == "FOOTPRINT-ABSENT" for r in e13rows))
print("example pin10 1420108011",
      next(r for r in rows if r["pin10"] == "1420108011"))
print("assessor multi-card pins",
      sum(1 for p, (_, n, _) in assessor_by_pin.items() if n > 1))
print("non-axis footprint pins",
      [r["pin10"] for r in rows if r["universe"] == "NON-AXIS-FOOTPRINT-PIN"])
