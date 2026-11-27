# N4 parcel-geometry build: P1 reuse -> geometry -> dedup -> per-precinct.
# Deterministic: fixed input order, fixed serialization, no randomness, no clock.
import csv
import json
import os
from collections import Counter, defaultdict

import geopandas as gpd
import numpy as np
import pandas as pd
from pyproj import Transformer
from shapely import transform
from shapely.geometry import shape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))


def p(rel):
    return os.path.join(ROOT, rel)


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


# ---- load frozen inputs ----
p1 = json.load(open(p("raw/stage-8/P1-parcels-2021-ward.geojson"), encoding="utf-8"))
m4j = json.load(open(p("verified/stage-1/M4-ward44-boundary.geojson"), encoding="utf-8"))
M4 = shape(m4j["features"][0]["geometry"])

axis = pd.read_csv(
    p("attribution/analysis/n2-corridor/n2-corridor-axis.csv"),
    skiprows=1,
    dtype=str,
)
axis_pins = list(axis["pin10"])
axis_set = set(axis_pins)

addr = pd.read_csv(
    p("attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv"),
    dtype=str,
    keep_default_na=False,
)
units = defaultdict(set)
for pin, p10 in zip(addr["pin"], addr["pin10"]):
    units[p10].add(pin[10:])
addr_set = set(addr["pin10"])

e13 = pd.read_csv(
    p("attribution/captures/e13-reschar-ward-universe.csv"),
    usecols=["pin", "year", "tieback_key_pin"],
    dtype=str,
    keep_default_na=False,
)
t13 = pd.read_csv(
    p("attribution/analysis/t13-demolition/t13-precinct-universe.csv"),
    dtype={"ward_precinct": str},
)
t13_partition_sum = int(t13["stage8_distinct_pin10_n"].sum())

# ---- topology rule: representative INTERIOR point within M4 (declared) ----
# centroid-within is computed only as a declared-forbidden alternative count.
tf = Transformer.from_crs("EPSG:4326", "EPSG:6454", always_xy=True).transform


def to_6454(coords):
    x, y = tf(coords[:, 0], coords[:, 1])
    return np.column_stack([x, y])


kept = []
centroid_alt = 0
geoms = {}
areas = {}
parts = {}
for i, feat in enumerate(p1["features"]):
    g = shape(feat["geometry"])
    rp = g.representative_point()
    if not M4.covers(rp):
        continue
    kept.append(i)
    if M4.covers(g.centroid):
        centroid_alt += 1
    geoms[i] = g
    gm = g.geoms if hasattr(g, "geoms") else [g]
    parts[i] = len(gm)
    areas[i] = round(transform(g, to_6454).area, 6)

assert len(kept) == 5230, ("rep-point feature census", len(kept))
assert centroid_alt == 5229, ("centroid alternative (declared forbidden)", centroid_alt)

# ---- n4-parcels-ward44.geojson ----
geo_features = []
by_pin_polys = defaultdict(list)
poly_lookup = {}
for i in kept:
    pr = p1["features"][i]["properties"]
    poly_id = "N4P%04d" % i
    item = {
        "type": "Feature",
        "properties": {
            "poly_id": poly_id,
            "pin10": pr["pin10"],
            "pinu": pr["pinu"],
            "parceltype": pr["parceltype"],
            "pin14": pr["pin14"],
            "pid": pr["pid"],
            "ward_precinct": pr["ward_precinct"],
            "n_parts": parts[i],
            "area_m2": areas[i],
        },
        "geometry": p1["features"][i]["geometry"],
    }
    geo_features.append(item)
    by_pin_polys[pr["pin10"]].append(poly_id)
    poly_lookup[poly_id] = (i, pr["pin10"])
geo_obj = {
    "type": "FeatureCollection",
    "name": "n4-parcels-ward44-representative-point-EPSG6454-area",
    "features": geo_features,
}
with open(os.path.join(HERE, "n4-parcels-ward44.geojson"), "w", encoding="utf-8") as fh:
    json.dump(geo_obj, fh, separators=(",", ":"), ensure_ascii=False)
    fh.write("\n")

geom_set = set(by_pin_polys)
assert len(geom_set) == 5137, ("distinct pin10 census", len(geom_set))
assert not (axis_set - geom_set), "axis pin missing from geometry"
aggregates = sorted(geom_set - addr_set)
assert aggregates == ["1420999001", "1421999001", "1428999001", "1429999001"]

malformed = set()
for k, v in by_pin_polys.items():
    for pid in v:
        i, _ = poly_lookup[pid]
        pin14 = str(p1["features"][i]["properties"]["pin14"])
        if len(pin14) != 14 or not pin14.isdigit() or pin14[:10] != k:
            malformed.add(k)
assert len(malformed) == 17, ("malformed pin14", len(malformed))

# ---- e13 tieback dedup (SHARED-ROOM merge class = multi-pin tieback key) ----
# Snapshot rule: latest e13 year per pin10; if >1 key at that year take min
# (deterministic). Only keys shared by >=2 axis PIN10s collapse.
latest_year = {}
for r in e13.itertuples(index=False):
    p10 = r.pin[:10]
    y = int(float(r.year))
    if p10 not in latest_year or y > latest_year[p10][0]:
        latest_year[p10] = (y, set())
    if y == latest_year[p10][0] and r.tieback_key_pin:
        latest_year[p10][1].add(str(r.tieback_key_pin)[:10])
tb_key = {}
tb_conflicts = 0
for p10, (_, keys) in latest_year.items():
    if keys:
        if len(keys) > 1:
            tb_conflicts += 1
        tb_key[p10] = min(keys)

groups = defaultdict(list)
for p10 in axis_pins:
    if p10 in tb_key:
        groups[tb_key[p10]].append(p10)
collapse = {k: sorted(v) for k, v in groups.items() if len(v) >= 2}
collapse_reduction = sum(len(v) - 1 for v in collapse.values())
physical_total = len(axis_set) - collapse_reduction

dedup_group = {}
for p10 in axis_pins:
    if p10 in tb_key and tb_key[p10] in collapse:
        dedup_group[p10] = tb_key[p10]
    else:
        dedup_group[p10] = p10
assert len(set(dedup_group[p] for p in axis_pins)) == physical_total

# ---- n4-taxpin-vs-physical.csv (union universe, bidirectional census) ----
universe = sorted(axis_set | geom_set)
rows = []
for p10 in universe:
    in_geom = p10 in geom_set
    in_axis = p10 in axis_set
    in_addr = p10 in addr_set
    if in_axis and in_geom and in_addr:
        reason = "MATCHED-AXIS-GEOM-ADDR"
    elif in_geom and not in_addr:
        reason = "GEOM-NOT-IN-ADDRESS-AGGREGATE-99XX"
    elif in_axis and not in_geom:
        reason = "AXIS-NO-GEOMETRY"
    elif in_axis and not in_addr:
        reason = "AXIS-NO-ADDRESS"
    else:
        reason = "GEOM-ONLY-UNCLASSIFIED"
    flags = []
    if p10 in malformed:
        flags.append("MALFORMED-PIN14")
    if p10 in aggregates:
        flags.append("AGGREGATE-99XX")
    ids = sorted(by_pin_polys.get(p10, []))
    grp = dedup_group.get(p10, p10)
    cls = "SHARED-ROOM-COLLAPSE" if grp in collapse else "SINGLE"
    member = grp in collapse
    rows.append([
        p10,
        int(in_geom), int(in_axis), int(in_addr), reason,
        ";".join(ids), len(ids), parts[poly_lookup[ids[0]][0]] if ids else 0,
        len(units.get(p10, ())),
        tb_key.get(p10, ""), grp, cls, int(member), int(p10 in malformed),
        ";".join(sorted(flags)),
    ])
write_csv(
    os.path.join(HERE, "n4-taxpin-vs-physical.csv"),
    ["pin10", "in_geometry", "in_axis", "in_address", "status_reason",
     "polygon_ids", "n_polygons", "n_parts", "unit_count",
     "e13_tieback_key_pin10", "dedup_group", "dedup_class", "collapse_member",
     "malformed_pin14", "flags"],
    rows,
)

# ---- enumerated collapse (pin-by-pin) ----
with open(os.path.join(HERE, "n4-tieback-collapse.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["dedup_group", "member_pin10", "group_size", "collapse_saving"])
    for key in sorted(collapse):
        mem = collapse[key]
        for j, m in enumerate(mem):
            w.writerow([key, m, len(mem), 1 if j else 0])

# ---- M2 / M1 spatial assignment ----
m2 = gpd.read_file(p("verified/stage-1/M2-precincts-2025.zip"))
m2 = m2[m2["ward_preci"].astype(str).str.startswith("44")].copy()
m1 = gpd.read_file(p("verified/stage-1/M1-precincts-2023-2024.zip"))
m1 = m1[m1["ward_preci"].astype(str).str.startswith("44")].copy()
assert len(m2) == 21 and len(m1) == 21

m2prec = list(m2["ward_preci"].astype(str))
m1prec = list(m1["ward_preci"].astype(str))


def assign(point, precincts, gdf):
    hits = sorted(gdf.sindex.query(point, predicate="within"))
    if not hits:
        hits = sorted(gdf.sindex.query(point, predicate="intersects"))
    if not hits:
        return "UNASSIGNED"
    return precincts[hits[0]]


pin_rep = {}
straddle_features = 0
straddle_pins = set()
for pid, (i, p10) in poly_lookup.items():
    g = geoms[i]
    rp = g.representative_point()
    if p10 not in pin_rep:  # lowest poly_id owns the pin representative
        pin_rep[p10] = rp
    s = sorted(m2.sindex.query(g, predicate="intersects"))
    if len(s) > 1:
        straddle_features += 1
        straddle_pins.add(p10)

m2_pin = {p10: assign(rp, m2prec, m2) for p10, rp in pin_rep.items()}
m1_pin = {p10: assign(rp, m1prec, m1) for p10, rp in pin_rep.items()}
m2_feat = {}
m1_feat = {}
for pid, (i, _p10) in poly_lookup.items():
    rp = geoms[i].representative_point()
    m2_feat[pid] = assign(rp, m2prec, m2)
    m1_feat[pid] = assign(rp, m1prec, m1)
feat_reassign_pairs = Counter(
    (m1_feat[pid], m2_feat[pid])
    for pid in poly_lookup
    if m1_feat[pid] != m2_feat[pid]
)

# group representative = lowest pin10 in the collapse group
group_rep = {}
for p10 in axis_pins:
    g = dedup_group[p10]
    if g not in group_rep or p10 < group_rep[g]:
        group_rep[g] = p10

phys_precinct = Counter()
tax_precinct = Counter()
straddle_assigned = Counter()
reassign = Counter()
reassign_pairs = Counter()
reassign_features = Counter()
for pid in poly_lookup:
    if m1_feat[pid] != m2_feat[pid]:
        reassign_features[m2_feat[pid]] += 1
for p10 in axis_pins:
    pr = m2_pin[p10]
    tax_precinct[pr] += 1
    g = dedup_group[p10]
    if group_rep[g] == p10:
        phys_precinct[pr] += 1
        if p10 in straddle_pins:
            straddle_assigned[pr] += 1
    if m1_pin[p10] != pr:
        reassign[pr] += 1
        reassign_pairs[(m1_pin[p10], pr)] += 1

assert sum(phys_precinct.values()) == physical_total
assert sum(tax_precinct.values()) == len(axis_set)
assert "UNASSIGNED" not in m2_pin.values()

prec_rows = []
for pcode in sorted(set(m2prec)):
    ph = phys_precinct[pcode]
    tx = tax_precinct[pcode]
    prec_rows.append([
        pcode, ph, tx, ph - tx, straddle_assigned[pcode], reassign[pcode],
        reassign_features[pcode],
    ])
write_csv(
    os.path.join(HERE, "n4-physical-parcels-by-precinct.csv"),
    ["ward_preci", "physical_parcels", "m2_tax_pin10",
     "delta_physical_minus_tax", "straddler_pin10_assigned",
     "m1_to_m2_reassigned_pin10", "m1_to_m2_reassigned_features"],
    prec_rows,
)

# ---- readout to stdout (facts only) ----
print("FEATURE_CENSUS features=%d pin10=%d centroid_alt=%d" % (len(kept), len(geom_set), centroid_alt))
print("JOIN axis=%d geom=%d addr=%d axis-minus-geom=%d geom-minus-addr=%s malformed=%d"
      % (len(axis_set), len(geom_set), len(addr_set), len(axis_set - geom_set), aggregates, len(malformed)))
print("DEDUP e13_pins=%d tb_conflicts=%d tieback_keys_multi=%d collapse_pins=%d reduction=%d physical=%d"
      % (len(tb_key), tb_conflicts, len(collapse),
         sum(len(v) for v in collapse.values()), collapse_reduction, physical_total))
print("PRECINCT n=%d phys_sum=%d tax_sum=%d t13_partition_sum=%d"
      % (len(prec_rows), sum(phys_precinct.values()), sum(tax_precinct.values()), t13_partition_sum))
print("STRADDLE features=%d pin10=%d" % (straddle_features, len(straddle_pins)))
print("M1M2 reassigned_pin10=%d pairs=%s"
      % (sum(reassign.values()), dict(sorted(reassign_pairs.items()))))
print("M1M2 reassigned_features=%d pairs=%s"
      % (sum(feat_reassign_pairs.values()), dict(sorted(feat_reassign_pairs.items()))))
print("RESIDUAL delta_total=%d (=-collapse_reduction)" % (physical_total - len(axis_set)))
