#!/usr/bin/env python3
"""Deterministic ETL for The Public Ledger (Ward 44) — Phase 0.

Emits, from frozen git-pinned inputs:
  site/data/precincts.geojson
  site/data/contests.json
  site/data/permits-2010-2026.geojson
  site/data/transit.geojson
  site/data/provenance-manifest.json
  site/tiles/w44-parcels.pmtiles
  site/tiles/w44-streets.pmtiles

Determinism: sorted JSON keys, 6dp float-rounded coordinates, raw (uncompressed)
MVT tiles, no timestamps, and PYTHONHASHSEED pinned to 0 via re-exec (the pmtiles writer
dedups tiles on bytes hash()). Two consecutive runs MUST be byte-identical.
"""
import os
import sys

if os.environ.get("PYTHONHASHSEED") != "0":
    os.environ["PYTHONHASHSEED"] = "0"
    os.execv(sys.executable, [sys.executable] + sys.argv)

import csv
import gzip
import hashlib
import io
import json
import math
import shutil
import zipfile
import tempfile

import geopandas as gpd
from shapely.geometry import Point, shape, box, mapping
from shapely.strtree import STRtree
from shapely.ops import transform, linemerge, unary_union

import mapbox_vector_tile
from pmtiles.writer import Writer
from pmtiles.tile import TileType, Compression, zxy_to_tileid

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DATA_DIR = "site/data"
TILE_DIR = "site/tiles"
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(TILE_DIR, exist_ok=True)

FROZEN_PINS = {
    "tables/w44_precinct_master.csv": "9df907cdf9e794be409d6fc759cd83f91cdee8c7",
    "tables/w44_schoolboard_4a_precincts.csv": "8d0c5871ad0c80c49ec7dfb29cdd5eef0925f26f",
    "tables/swing_bch_to_surcharge.csv": "f038b391b2e81f8a375dae030c976085a43d9054",
    "tables/w44_acs_precincts.csv": "b83641c0d0603756626e90e14b1d6fd7acde90e0",
    "tables/w44_factions.csv": "84a8264fa7044fb1de1ce83118052e43d39c626e",
    "tables/w44_transit_points.csv": "493914c94870092307a7f229104d76c457d98b0e",
    "verified/stage-1/M1-precincts-2023-2024.zip": "bfdbf21847e0ff1058d393e1795d7466459512b4",
    "verified/stage-1/M2-precincts-2025.zip": "f0816394a5fa2d9109cc43c59a5e286ca63ff51d",
    "verified/stage-1/M4-ward44-boundary.geojson": "f191e4bbf4a539521d0a0a426e350b6e502cceb9",
    "map-fabric/parcel-master.csv": "ef9b02c535b6780b585738565b29ce6f6858df1a",
    "map-fabric/streets-v1/streets.geojson": "f5e2cac41cf3f735958f86691b4eac8642e2e3c9",
    "map-fabric/pin10-collision-register.csv": "96750cff5567b08bca4dd14284cc1e810aa30234",
    "map-fabric/unit-count-census.csv": "b9eee6aa5f531f6ba7367f94ebd31e9f50f2a49d",
    "map-fabric/unknown-by-band-source.csv": "c97dd9a811029f1c6715fdbf7556666b0ef1a1e2",
    "map-fabric/violations-unmatched-2020p.csv": "65724354e0d2505ffe0f26f61d1b928cbc738fd6",
    "attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson": "b1faae9311d2868759dd2b2628e33488aa27cc02",
    "attribution/captures/e5-permits-ward44.csv": "86fda83d60a307972245a023e76590c799e99c0b",
    "raw/stage-8/P6-parks-2016-ward.geojson": "6a12da2517d9ce1aaf53e0e9c5cbcb30a5dced16",
    "maps/render_map.py": "c1c1680c051fc95214307bbb7a45ad0b2b1a1fb6",
    "deliverables/ecosystem-research/ADDENDUM-D-RATIFIED.md": "e75a8626dd6e3b93af08d466f36803f682a78fcc",
    "deliverables/ecosystem-research/ADDENDUM-D2-SUBLATED-SPEC.md": "4023de7878e4190296b8f6c911bc10945fd4d868",
    "deliverables/ecosystem-research/ARCHITECTURE-PUBLIC-LEDGER-v1.md": "6477c3c5f8c1b998c45e734efa8c1a4bf766cfa7",
}

# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def r6(x):
    return round(float(x), 6)


def round_coords(obj):
    if isinstance(obj, float):
        return round(obj, 6)
    if isinstance(obj, (list, tuple)):
        return [round_coords(v) for v in obj]
    if isinstance(obj, dict):
        return {k: round_coords(v) for k, v in obj.items()}
    return obj


def geom_json(geom):
    return round_coords(mapping(geom))


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read_csv_skip_comments(path, comment="#"):
    with open(path, encoding="utf-8") as f:
        lines = [ln for ln in f.read().splitlines() if not ln.startswith(comment)]
    return list(csv.DictReader(io.StringIO("\n".join(lines))))


def fnum(v):
    if v is None:
        return None
    s = str(v).strip()
    if s == "":
        return None
    try:
        return float(s)
    except ValueError:
        return None


def inum(v):
    f = fnum(v)
    return None if f is None else int(f)


def write_json(path, obj):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        f.write("\n")


def load_ward44_shp(zip_path):
    d = tempfile.mkdtemp()
    with zipfile.ZipFile(zip_path) as z:
        z.extractall(d)
    shp = [os.path.join(d, f) for f in os.listdir(d) if f.endswith(".shp")][0]
    g = gpd.read_file(shp)
    w = g[g["ward"] == 44].copy()
    w["ward_preci"] = w["ward_preci"].astype(str).str.zfill(5)
    return w.sort_values("ward_preci").reset_index(drop=True)


# ---------------------------------------------------------------------------
# load inputs
# ---------------------------------------------------------------------------

print("loading inputs ...")
pm_rows = read_csv("tables/w44_precinct_master.csv")
pm = {r["ward_precinct"]: r for r in pm_rows}
pids = sorted(pm.keys())

a4_rows = read_csv_skip_comments("tables/w44_schoolboard_4a_precincts.csv")
a4 = {r["ward_precinct"]: r for r in a4_rows}

swing = {r["ward_precinct"]: r for r in read_csv("tables/swing_bch_to_surcharge.csv")}
acs = {r["ward_precinct"]: r for r in read_csv("tables/w44_acs_precincts.csv")}
factions = {r["ward_precinct"]: r for r in read_csv("tables/w44_factions.csv")}

m1 = load_ward44_shp("verified/stage-1/M1-precincts-2023-2024.zip")
m2 = load_ward44_shp("verified/stage-1/M2-precincts-2025.zip")
m1_by = {str(r["ward_preci"]): r.geometry for _, r in m1.iterrows()}
m2_by = {str(r["ward_preci"]): r.geometry for _, r in m2.iterrows()}

# ---------------------------------------------------------------------------
# 1. precincts.geojson
# ---------------------------------------------------------------------------

print("building precincts.geojson ...")
OUTSIDE_4A = {"44003", "44009", "44012"}
A4_METRIC_MAP = {
    "schoolboard_4a_total_votes": "total_4a_votes",
    "schoolboard_4a_leader_share_pct": "leader_share_pct",
    "schoolboard_4a_runner_up_share_pct": "runner_up_share_pct",
    "schoolboard_4a_gap_pp": "gap_pp",
    "schoolboard_4a_alvarez_share_pct": "alvarez_share_pct",
    "schoolboard_4a_sherratt_share_pct": "sherratt_share_pct",
    "schoolboard_4a_zaccor_share_pct": "zaccor_share_pct",
}


def turnout(reg, bal):
    r = fnum(reg)
    b = fnum(bal)
    if r is None or b is None or r == 0:
        return None
    return round(b / r * 100.0, 6)


def legacy_mayor(row):
    cols = [c for c in row if c.startswith("legacy_2019_mayor_") and c.endswith("_pct_est")]
    vals = []
    for c in cols:
        v = fnum(row[c])
        if v is not None:
            name = c[len("legacy_2019_mayor_"):-len("_pct_est")]
            vals.append((v, name))
    if not vals:
        return None, None
    vals.sort(reverse=True)
    leader = vals[0][1]
    gap = round(vals[0][0] - vals[1][0], 6) if len(vals) > 1 else None
    return leader, gap


features = []
for pid in pids:
    row = pm[pid]
    props = {
        "ward_precinct": int(pid),
        "ward": inum(row["ward"]),
        "precinct": inum(row["precinct"]),
        "geom_gen_2023_24": row["geom_gen_2023_24"],
        "geom_gen_2026": row["geom_gen_2026"],
        "reg_2024_primary": inum(row["reg_2024_primary"]),
        "ballots_2024_primary": inum(row["ballots_2024_primary"]),
        "turnout_2024_primary": turnout(row["reg_2024_primary"], row["ballots_2024_primary"]),
        "reg_2024_general": inum(row["reg_2024_general"]),
        "ballots_2024_general": inum(row["ballots_2024_general"]),
        "turnout_2024_general": turnout(row["reg_2024_general"], row["ballots_2024_general"]),
        "reg_2026": inum(row["reg_2026"]),
        "ballots_2026": inum(row["ballots_2026"]),
        "turnout_2026": turnout(row["reg_2026"], row["ballots_2026"]),
        "runoff_2023_johnson_pct": fnum(row["runoff_2023_johnson_pct"]),
        "runoff_2023_vallas_pct": fnum(row["runoff_2023_vallas_pct"]),
        "bch_2024_yes_pct": fnum(row["bch_2024_yes_pct"]),
        "sbp_2026_biggs_pct": fnum(row["sbp_2026_biggs_pct"]),
        "sbp_2026_dominguez_pct": fnum(row["sbp_2026_dominguez_pct"]),
        "ge_2024_president_harris_pct": fnum(row["ge_2024_president_harris_pct"]),
        "m203_yes_pct": fnum(row["m203_yes_pct"]),
        "flag_recut_2025": row["flag_recut_2025"],
        "flag_44008_reg_ballots_anomaly": row["flag_44008_reg_ballots_anomaly"],
        "flag_2026_ballots_gt_registered": row["flag_2026_ballots_gt_registered"],
        "flag_2024ge_ballots_gt_registered": row["flag_2024ge_ballots_gt_registered"],
    }

    # swing
    if pid in swing:
        props["swing_sur_minus_bch"] = fnum(swing[pid]["swing_sur_minus_bch"])
    else:
        props["swing_sur_minus_bch"] = None

    # acs
    if pid in acs:
        rs = fnum(acs[pid]["renter_share_est"])
        props["acs_renter_share_pct"] = None if rs is None else round(rs * 100.0, 6)
        props["acs_median_hh_income"] = fnum(acs[pid]["median_hh_income_est"])
    else:
        props["acs_renter_share_pct"] = None
        props["acs_median_hh_income"] = None

    # factions
    if pid in factions:
        props["faction_id"] = factions[pid]["faction_id"]
        props["faction_label"] = factions[pid]["faction_label"]
    else:
        props["faction_id"] = None
        props["faction_label"] = None

    # legacy mayor plurality (derived)
    leader, gap = legacy_mayor(row)
    props["legacy_2019_mayor_leader"] = leader
    props["legacy_2019_mayor_gap_pp"] = gap

    # 4A: null (never 0) for structurally absent precincts
    if pid in OUTSIDE_4A or pid not in a4:
        props["schoolboard_4a_total_votes"] = None
        props["schoolboard_4a_leader"] = None
        props["schoolboard_4a_runner_up"] = None
        for k, src in A4_METRIC_MAP.items():
            props[k] = None
    else:
        r4 = a4[pid]
        props["schoolboard_4a_total_votes"] = inum(r4["total_4a_votes"])
        props["schoolboard_4a_leader"] = r4["leader"]
        props["schoolboard_4a_runner_up"] = r4["runner_up"]
        for k, src in A4_METRIC_MAP.items():
            if k == "schoolboard_4a_total_votes":
                continue
            props[k] = fnum(r4[src])

    # geometry sets carried as properties (both eras)
    props["geom_2023_24"] = geom_json(m1_by[pid])
    props["geom_2026"] = geom_json(m2_by[pid])

    features.append({
        "type": "Feature",
        "geometry": geom_json(m2_by[pid]),
        "properties": props,
    })

precincts = {"type": "FeatureCollection", "features": features}
write_json(os.path.join(DATA_DIR, "precincts.geojson"), precincts)

# ---------------------------------------------------------------------------
# 1b. Precinct-anchored Lake Michigan western shoreline (G0.3 / A3)
# ---------------------------------------------------------------------------
# Derive the eastern shoreline chain as the exterior-ring arc of the
# (44012-M2 ∪ 44003-M2 ∪ 44008-M2 ∪ 44004-M1) union between the pinned north
# and south vertices, then extrapolate and close east into a CCW water polygon.

print("deriving precinct-anchored shoreline ...")
_shore_union = unary_union([m2_by["44012"], m2_by["44003"], m2_by["44008"], m1_by["44004"]])
_shore_poly = _shore_union if _shore_union.geom_type == "Polygon" else max(_shore_union.geoms, key=lambda p: p.area)
_ring = list(_shore_poly.exterior.coords)
_NORTH = (-87.638224, 41.948211)
_SOUTH = (-87.632102, 41.932727)


def _nearest_vertex(pt):
    return min(range(len(_ring)), key=lambda i: (_ring[i][0] - pt[0]) ** 2 + (_ring[i][1] - pt[1]) ** 2)


def _arc(i, j):
    return _ring[i:j + 1] if i <= j else _ring[i:] + _ring[:j + 1]


_iN, _iS = _nearest_vertex(_NORTH), _nearest_vertex(_SOUTH)
_a1, _a2 = _arc(_iN, _iS), _arc(_iS, _iN)
_east = _a1 if (sum(p[0] for p in _a1) / len(_a1)) > (sum(p[0] for p in _a2) / len(_a2)) else _a2
if _east[0][1] < _east[-1][1]:
    _east = _east[::-1]
_chain = [_east[0]]
for _p in _east[1:]:
    if _p != _chain[-1]:
        _chain.append(_p)
_chain = [[r6(p[0]), r6(p[1])] for p in _chain]
_water_ring = ([[-87.6435, 42.0200]] + _chain +
               [[-87.6210, 41.8800], [-87.4500, 41.8800], [-87.4500, 42.0200], [-87.6435, 42.0200]])
_geo_path = "site/src/generated-geo.json"
_geo = json.load(open(_geo_path, encoding="utf-8"))
_geo["water"] = {
    "type": "Feature",
    "geometry": {"type": "Polygon", "coordinates": [_water_ring]},
    "properties": {},
}
write_json(_geo_path, _geo)
print("  shoreline chain vertices", len(_chain))

# ---------------------------------------------------------------------------
# 2. contests.json
# ---------------------------------------------------------------------------

print("building contests.json ...")


def vals_of(key):
    out = {}
    for f in features:
        v = f["properties"].get(key)
        if v is not None:
            out[f["properties"]["ward_precinct"]] = v
    return out


def summarize(vals):
    xs = sorted(vals.values())
    n = len(xs)
    if n == 0:
        return {"n": 0, "min": None, "max": None, "mean": None, "median": None}
    mean = round(sum(xs) / n, 6)
    med = xs[n // 2] if n % 2 else round((xs[n // 2 - 1] + xs[n // 2]) / 2.0, 6)
    return {"n": n, "min": round(xs[0], 6), "max": round(xs[-1], 6), "mean": mean, "median": med}


def rug(vals):
    return [{"wardPrecinct": k, "value": vals[k]} for k in sorted(vals, key=lambda p: (vals[p], p))]


def pct_breaks(vals, max_breaks=7):
    """Fixed round thresholds sized to the domain, capped at max_breaks.

    Picks the smallest "nice" step (1,5,10,25,50,100,250,500,...) that keeps
    the threshold count bounded, so dollar-denominated domains do not explode.
    Step 2 is excluded so percentage-domain breaks land on multiples of 5
    (Charge §4.3).
    """
    mn, mx = min(vals), max(vals)
    span = mx - mn
    steps = [1.0, 5.0, 10.0, 25.0, 50.0, 100.0, 250.0, 500.0,
             1000.0, 2500.0, 5000.0, 10000.0, 25000.0, 50000.0, 100000.0]
    step = steps[-1]
    for s in steps:
        if span / s <= max_breaks:
            step = s
            break
    lo = math.ceil(mn / step) * step
    hi = math.floor(mx / step) * step
    b = []
    x = lo
    while x <= hi + 1e-9:
        b.append(round(float(x), 6))
        x += step
    if not b:
        b = [round(float(lo), 6)]
    return b


def centroid(pid):
    c = m2_by[str(pid)].centroid
    return [r6(c.x), r6(c.y)]


centroid_map = {int(p): centroid(p) for p in pids}


RECUT_CAVEAT = [
    {"wardPrecinct": 44004, "flag": "recut_2025", "note": "2025 precinct recut — APPROX"},
    {"wardPrecinct": 44008, "flag": "recut_2025", "note": "2025 precinct recut — APPROX"},
]
REG_ANOMALY_CAVEAT = {"wardPrecinct": 44008, "flag": "reg_ballots_anomaly",
                      "note": "reg_2026=736 < ballots_2026=1220 — registration anomaly"}
GE_GT_REG_CAVEAT = [
    {"wardPrecinct": wp, "flag": "ballots_gt_registered_2024ge",
     "note": "2024 general ballots > registered (101.01–102.95%)"}
    for wp in (44006, 44014, 44020, 44021)
]
SMALL_LEAD_CAVEAT = {"wardPrecinct": 44004, "flag": "small_lead_margin",
                     "note": "0.43 pp lead — statistical near-tie"}


def caveats_for(cid):
    out = [dict(c) for c in RECUT_CAVEAT]
    if cid == "turnout_2026":
        out.append(dict(REG_ANOMALY_CAVEAT))
    if cid in ("ge_harris_2024", "m203_yes_2024"):
        out.extend(dict(c) for c in GE_GT_REG_CAVEAT)
    if cid == "schoolboard_4a":
        out.append(dict(SMALL_LEAD_CAVEAT))
    out.sort(key=lambda c: (c["wardPrecinct"], c["flag"]))
    return out


def build_contest(cid, label, short, group, source, column, topology, ramp,
                  unit, status, vals, *, hinge=None, breaks=None, domain=None,
                  leader_column=None, margin_column=None, source_column=None,
                  hue_map=None, excluded=None, caveats=None, callouts=None):
    if caveats is None:
        caveats = caveats_for(cid)
    if breaks is None:
        breaks = pct_breaks(list(vals.values()))
    if domain is None:
        domain = [round(min(vals.values()), 6), round(max(vals.values()), 6)]
    spec = {
        "id": cid,
        "label": label,
        "shortLabel": short,
        "group": group,
        "sourceTable": source,
        "column": column,
        "topology": topology,
        "rampId": ramp,
        "breaks": breaks,
        "domainWindow": domain,
        "unitSuffix": unit,
        "status": status,
        "editorialCallouts": callouts or [],
    }
    if hinge is not None:
        spec["hinge"] = hinge
    if leader_column:
        spec["leaderColumn"] = leader_column
    if margin_column:
        spec["marginColumn"] = margin_column
    if source_column:
        spec["sourceColumn"] = source_column
    if hue_map:
        spec["leaderHueMap"] = hue_map
    if excluded:
        spec["excludedPrecincts"] = excluded
    if caveats:
        spec["caveatPrecincts"] = caveats
    spec["rug"] = rug(vals)
    spec["summary"] = summarize(vals)
    return spec


P1_BREAKS = [35.0, 40.0, 45.0, 50.0, 55.0, 60.0, 65.0]
P1_DOMAIN = [33.0, 65.0]

contest_specs = []

contest_specs.append(build_contest(
    "runoff_2023", "2023 Aldermanic Runoff — Johnson vs Vallas", "Runoff 2023",
    "2023_municipal", "tables/w44_precinct_master.csv", "runoff_2023_johnson_pct",
    "diverging_split", "P1_diverging", "%", ["OFFICIAL"],
    vals_of("runoff_2023_johnson_pct"), hinge=50.0, breaks=P1_BREAKS, domain=P1_DOMAIN,
))

contest_specs.append(build_contest(
    "bch_2024", "2024 Bring Chicago Home Referendum — Yes Share", "BCH 2024",
    "2024_general", "tables/w44_precinct_master.csv", "bch_2024_yes_pct",
    "diverging_split", "P1_diverging", "%", ["OFFICIAL"],
    vals_of("bch_2024_yes_pct"), hinge=50.0, breaks=P1_BREAKS, domain=P1_DOMAIN,
))

# 4A plurality
a4_vals = vals_of("schoolboard_4a_gap_pp")
contest_specs.append(build_contest(
    "schoolboard_4a", "2026 School Board Subdistrict 4A — Lead Margin", "4A Margin",
    "2026_primary", "tables/w44_schoolboard_4a_precincts.csv", "schoolboard_4a_gap_pp",
    "plurality_margin", "P2_plurality", "pp", ["ESTIMATE_DERIVED", "UNOFFICIAL_2026"],
    a4_vals, breaks=[5.0, 10.0, 20.0], domain=[0.0, 13.0],
    leader_column="schoolboard_4a_leader", margin_column="schoolboard_4a_gap_pp",
    source_column="gap_pp",
    hue_map={"Ellen Sherratt": "cand1_slateTeal", "Karen Zaccor": "cand2_terracottaOchre"},
    excluded=[{"wardPrecinct": 44003, "reason": "OUTSIDE_4A"},
              {"wardPrecinct": 44009, "reason": "OUTSIDE_4A"},
              {"wardPrecinct": 44012, "reason": "OUTSIDE_4A"}],
    callouts=[{
        "id": "co_4a_44004", "wardPrecinct": 44004, "anchorLonLat": centroid_map[44004],
        "offsetPx": [18, -22], "headline": "Near-tie in 4A",
        "detail": "44004 splits Zaccor/Sherratt by 0.43 pp on 692 votes.",
        "sourceCitation": "w44_schoolboard_4a_precincts.csv :: gap_pp"}],
))

contest_specs.append(build_contest(
    "sbp_biggs_2026", "2026 School Board President — Biggs Share", "SBP Biggs",
    "2026_primary", "tables/w44_precinct_master.csv", "sbp_2026_biggs_pct",
    "sequential_share", "P3_sequential", "%", ["UNOFFICIAL_2026"],
    vals_of("sbp_2026_biggs_pct"), breaks=[55.0, 60.0, 65.0], domain=[53.0, 67.0],
))

contest_specs.append(build_contest(
    "sbp_dominguez_2026", "2026 School Board President — Dominguez Share", "SBP Dominguez",
    "2026_primary", "tables/w44_precinct_master.csv", "sbp_2026_dominguez_pct",
    "sequential_share", "P3_sequential", "%", ["UNOFFICIAL_2026"],
    vals_of("sbp_2026_dominguez_pct"),
))

contest_specs.append(build_contest(
    "turnout_2026", "2026 Primary Turnout Rate", "Turnout 2026",
    "2026_primary", "tables/w44_precinct_master.csv", "turnout_2026",
    "sequential_share", "P3_sequential", "%", ["UNOFFICIAL_2026"],
    vals_of("turnout_2026"), breaks=[60.0, 70.0, 80.0, 90.0, 100.0, 150.0],
    domain=[55.0, 170.0],
    callouts=[{
        "id": "co_turnout_44008", "wardPrecinct": 44008, "anchorLonLat": centroid_map[44008],
        "offsetPx": [-30, -18], "headline": "Registration anomaly",
        "detail": "44008 reports 1,220 ballots against 736 registered voters.",
        "sourceCitation": "w44_precinct_master.csv :: reg_2026/ballots_2026"}],
))

contest_specs.append(build_contest(
    "ge_harris_2024", "2024 President — Harris Share", "Harris 2024",
    "2024_general", "tables/w44_precinct_master.csv", "ge_2024_president_harris_pct",
    "sequential_share", "P3_sequential", "%", ["OFFICIAL"],
    vals_of("ge_2024_president_harris_pct"),
))

contest_specs.append(build_contest(
    "m203_yes_2024", "2024 Ballot Measure 203 — Yes Share", "M203 2024",
    "2024_general", "tables/w44_precinct_master.csv", "m203_yes_pct",
    "sequential_share", "P3_sequential", "%", ["OFFICIAL"],
    vals_of("m203_yes_pct"),
))

contest_specs.append(build_contest(
    "swing_bch_to_surcharge", "2024 BCH → 2026 Surcharge Yes-Shift", "BCH Swing",
    "swing", "tables/swing_bch_to_surcharge.csv", "swing_sur_minus_bch",
    "directional_swing", "P4_swing_pos", "pp", ["UNOFFICIAL_2026"],
    vals_of("swing_sur_minus_bch"), breaks=[15.0, 20.0, 25.0, 30.0], domain=[7.0, 40.0],
    callouts=[{
        "id": "co_swing_44004", "wardPrecinct": 44004, "anchorLonLat": centroid_map[44004],
        "offsetPx": [20, -20], "headline": "Largest swing",
        "detail": "44004 shifts +39.05 pp toward the surcharge.",
        "sourceCitation": "swing_bch_to_surcharge.csv :: swing_sur_minus_bch"}],
))

contest_specs.append(build_contest(
    "acs_renter_share", "ACS Renter Share", "Renter Share",
    "acs_context", "tables/w44_acs_precincts.csv", "acs_renter_share_pct",
    "sequential_share", "P3_sequential", "%", ["ESTIMATE_ACS"],
    vals_of("acs_renter_share_pct"),
))

contest_specs.append(build_contest(
    "acs_median_income", "ACS Median Household Income", "Median Income",
    "acs_context", "tables/w44_acs_precincts.csv", "acs_median_hh_income",
    "sequential_share", "P3_sequential", "$", ["ESTIMATE_ACS"],
    vals_of("acs_median_hh_income"),
))

# legacy 2019 mayor plurality (derived leader + gap)
legacy_vals = vals_of("legacy_2019_mayor_gap_pp")
legacy_leaders = {}
for f in features:
    ldr = f["properties"].get("legacy_2019_mayor_leader")
    if ldr:
        legacy_leaders[ldr] = legacy_leaders.get(ldr, 0) + 1
hue_cycle = ["cand1_slateTeal", "cand2_terracottaOchre", "cand3_oliveSage", "cand4_dustyPlum"]
legacy_hue = {}
for i, name in enumerate(sorted(legacy_leaders)):
    legacy_hue[name] = hue_cycle[i % 4]
contest_specs.append(build_contest(
    "legacy_2019_mayor", "2019 Mayor — Lead Margin (Legacy)", "2019 Mayor",
    "legacy_2019", "tables/w44_precinct_master.csv", "legacy_2019_mayor_gap_pp",
    "plurality_margin", "P2_plurality", "pp", ["LEGACY_2019"],
    legacy_vals, breaks=[5.0, 10.0, 20.0], domain=[0.0, 40.0],
    leader_column="legacy_2019_mayor_leader", margin_column="legacy_2019_mayor_gap_pp",
    hue_map=legacy_hue,
))

contests = {"contests": contest_specs}
write_json(os.path.join(DATA_DIR, "contests.json"), contests)

# ---------------------------------------------------------------------------
# 3. permits-2010-2026.geojson
# ---------------------------------------------------------------------------

print("building permits-2010-2026.geojson ...")

e5 = read_csv("attribution/captures/e5-permits-ward44.csv")


def normalize_type(raw):
    t = raw.replace("\u2013", "-").replace("\u2014", "-").upper()
    t = " ".join(t.split())
    if "WRECKING" in t or "DEMOLITION" in t:
        return "demolition"
    if "NEW CONSTRUCTION" in t:
        return "new_construction"
    if "RENOVATION" in t or "ALTERATION" in t:
        return "renovation"
    if "EASY PERMIT PROCESS" in t or "EXPRESS PERMIT PROGRAM" in t:
        return "express_easy"
    return "other"


# M2 precinct shapely geometries for point-in-polygon
pip_ids = sorted(m2_by.keys())
pip_geoms = [m2_by[k] for k in pip_ids]
tree = STRtree(pip_geoms)


def assign_wp(lon, lat):
    p = Point(lon, lat)
    idx = tree.query(p, predicate="intersects")
    if len(idx) == 0:
        return None
    return int(pip_ids[int(idx[0])])


permit_feats = []
counts = {"demolition": 0, "new_construction": 0, "renovation": 0, "express_easy": 0, "other": 0}
per_year = {}
excluded_window = 0
excluded_nocoord = 0

for r in e5:
    date = (r.get("issue_date") or "").strip()
    ystr = date[:4]
    if not ystr.isdigit() or not (2010 <= int(ystr) <= 2026):
        excluded_window += 1
        continue
    lat = fnum(r.get("latitude"))
    lon = fnum(r.get("longitude"))
    if lat is None or lon is None:
        excluded_nocoord += 1
        continue
    year = int(ystr)
    cat = normalize_type(r.get("permit_type", ""))
    cost = fnum(r.get("reported_cost"))
    if cost is not None and float(cost).is_integer():
        cost = int(cost)
    addr = " ".join(
        s for s in [
            (r.get("street_number") or "").strip(),
            (r.get("street_direction") or "").strip(),
            (r.get("street_name") or "").strip(),
        ] if s
    )
    wp = assign_wp(lon, lat)
    prop = {
        "id": str(r.get("id", "")),
        "y": year,
        "c": cat,
        "cost": cost,
        "addr": addr,
        "wp": wp,
    }
    counts[cat] += 1
    per_year[year] = per_year.get(year, 0) + 1
    permit_feats.append({
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [r6(lon), r6(lat)]},
        "properties": prop,
    })

permit_feats.sort(key=lambda f: (int(f["properties"]["id"]) if f["properties"]["id"].isdigit() else 0))

permits = {"type": "FeatureCollection", "features": permit_feats}
write_json(os.path.join(DATA_DIR, "permits-2010-2026.geojson"), permits)
print("  permits emitted", len(permit_feats), "counts", counts, "years", dict(sorted(per_year.items())))

# ---------------------------------------------------------------------------
# 4. transit.geojson
# ---------------------------------------------------------------------------

print("building transit.geojson ...")
transit_rows = read_csv("tables/w44_transit_points.csv")
tfeats = []
for r in transit_rows:
    if str(r["in_ward"]).lower() != "true":
        continue
    lat = fnum(r["lat"])
    lon = fnum(r["lon"])
    if lat is None or lon is None:
        continue
    tfeats.append({
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [r6(lon), r6(lat)]},
        "properties": {
            "osm_id": str(r["osm_id"]),
            "type": r["type"],
            "name": r["name"],
            "lines_served": r["lines_served"],
        },
    })
tfeats.sort(key=lambda f: f["properties"]["osm_id"])
transit = {"type": "FeatureCollection", "features": tfeats}
write_json(os.path.join(DATA_DIR, "transit.geojson"), transit)
print("  transit emitted", len(tfeats))

# ---------------------------------------------------------------------------
# 5. PMTiles — parcels & streets
# ---------------------------------------------------------------------------

print("building PMTiles ...")


def tile_xyz(lon, lat, z):
    n = 2 ** z
    x = int((lon + 180.0) / 360.0 * n)
    lat_r = math.radians(lat)
    y = int((1.0 - math.log(math.tan(lat_r) + 1.0 / math.cos(lat_r)) / math.pi) / 2.0 * n)
    return max(0, min(n - 1, x)), max(0, min(n - 1, y))


def tile_bounds(z, x, y):
    n = 2 ** z
    lon1 = x / n * 360.0 - 180.0
    lon2 = (x + 1) / n * 360.0 - 180.0
    lat1 = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n))))
    lat2 = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (y + 1) / n))))
    return (lon1, lat2, lon2, lat1)  # minx, miny, maxx, maxy


def bbox_of(geoms):
    minx = min(g.bounds[0] for g in geoms)
    miny = min(g.bounds[1] for g in geoms)
    maxx = max(g.bounds[2] for g in geoms)
    maxy = max(g.bounds[3] for g in geoms)
    return minx, miny, maxx, maxy


def build_pmtiles(path, layers, zmin, zmax, name):
    # layers: list of (layer_name, [(key, shapely_geom, props_dict), ...])
    all_geoms = [g for _, feats in layers for _, g, _ in feats]
    minx, miny, maxx, maxy = bbox_of(all_geoms)
    with open(path, "wb") as f:
        w = Writer(f)
        for z in range(zmin, zmax + 1):
            x0, y0 = tile_xyz(minx, maxy, z)
            x1, y1 = tile_xyz(maxx, miny, z)
            for x in range(x0, x1 + 1):
                for y in range(y0, y1 + 1):
                    tb = tile_bounds(z, x, y)
                    dx = (tb[2] - tb[0]) * 64.0 / 4096.0
                    dy = (tb[3] - tb[1]) * 64.0 / 4096.0
                    env = box(tb[0] - dx, tb[1] - dy, tb[2] + dx, tb[3] + dy)
                    out_layers = []
                    any_feat = False
                    for lname, feats in layers:
                        mvt_feats = []
                        for key, g, props in feats:
                            if not g.intersects(env):
                                continue
                            cg = g.intersection(env)
                            if cg.is_empty:
                                continue
                            tolerance = (tb[2] - tb[0]) / 4096.0 * 2.0
                            if tolerance > 0:
                                cg = cg.simplify(tolerance, preserve_topology=False)
                                if cg.is_empty:
                                    continue
                            mvt_feats.append({
                                "geometry": mapping(cg),
                                "properties": props,
                            })
                        if mvt_feats:
                            mvt_feats.sort(key=lambda ft: str(ft["properties"].get("__k", "")))
                            out_layers.append({"name": lname, "features": mvt_feats})
                            any_feat = True
                    if not any_feat:
                        continue
                    raw = mapbox_vector_tile.encode(
                        out_layers,
                        default_options={
                            "y_coord_down": False,
                            "extents": 4096,
                            "quantize_bounds": tb,
                        },
                    )
                    w.write_tile(zxy_to_tileid(z, x, y), raw)
        header = {
            "tile_type": TileType.MVT,
            "tile_compression": Compression.NONE,
            "min_zoom": zmin,
            "max_zoom": zmax,
            "min_lon_e7": int(minx * 1e7),
            "min_lat_e7": int(miny * 1e7),
            "max_lon_e7": int(maxx * 1e7),
            "max_lat_e7": int(maxy * 1e7),
        }
        metadata = {
            "format": "pbf",
            "name": name,
            "type": "overlay",
            "vector_layers": [{"id": lname, "fields": {}} for lname, _ in layers],
        }
        w.finalize(header, metadata)


def _k(props):
    d = dict(props)
    d["__k"] = props.get("poly_id") or props.get("objectid") or props.get("label") or ""
    return d


# parcels
n4 = json.load(open("attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson", encoding="utf-8"))
pmaster = {r["poly_id"]: r for r in read_csv("map-fabric/parcel-master.csv")}
parcel_feats = []
join_ok = 0
for feat in n4["features"]:
    p = feat["properties"]
    poly_id = p["poly_id"]
    if poly_id not in pmaster:
        continue
    join_ok += 1
    m = pmaster[poly_id]
    props = {
        "poly_id": poly_id,
        "pin10": str(m["pin10"]),
        "ward_precinct": int(m["ward_precinct"]),
        "class_bucket": m["class_bucket"],
        "unit_band": m["unit_band"],
        "band_source": m["band_source"],
        "viol_count_2020p": inum(m["viol_count_2020p"]) or 0,
        "assessment_unknown": inum(m["assessment_unknown"]) or 0,
    }
    geom = shape(round_coords(feat["geometry"]))
    parcel_feats.append((poly_id, geom, props))
parcel_feats.sort(key=lambda t: t[0])
print("  parcel join ok", join_ok)

build_pmtiles(os.path.join(TILE_DIR, "w44-parcels.pmtiles"),
              [("parcels", parcel_feats)], 13, 15, "w44-parcels")

# streets + parks
streets_gj = json.load(open("map-fabric/streets-v1/streets.geojson", encoding="utf-8"))
parks_gj = json.load(open("raw/stage-8/P6-parks-2016-ward.geojson", encoding="utf-8"))

def _title(s):
    return str(s).strip().title() if s else ""


street_groups = {}
for feat in streets_gj["features"]:
    pr = feat.get("properties") or {}
    streetname = str(pr.get("streetname", ""))
    cls = str(pr.get("class", ""))
    key = (streetname, cls)
    street = " ".join(
        s for s in [pr.get("pre_dir"), pr.get("street_nam"), pr.get("street_typ"), pr.get("suf_dir")] if s
    )
    if pr.get("street_nam"):
        label = _title(str(pr.get("street_nam")) + " " + str(pr.get("street_typ") or ""))
    else:
        label = _title(streetname)
    grp = street_groups.get(key)
    if grp is None:
        grp = {"geoms": [], "street": street, "label": label, "class": cls, "streetname": streetname}
        street_groups[key] = grp
    grp["geoms"].append(shape(round_coords(feat["geometry"])))

street_feats = []
for key in sorted(street_groups):
    grp = street_groups[key]
    _merged = unary_union(grp["geoms"])
    if _merged.geom_type == "LineString":
        dissolved = _merged
    else:
        try:
            dissolved = linemerge(_merged)
        except ValueError:
            dissolved = _merged
    if dissolved.is_empty:
        continue
    props = {
        "street": grp["street"],
        "streetname": grp["streetname"],
        "class": grp["class"],
        "street_label": grp["label"],
        "__k": grp["streetname"] + "|" + grp["class"],
    }
    street_feats.append((props["__k"], dissolved, props))
street_feats.sort(key=lambda t: t[0])

park_feats = []
for feat in parks_gj["features"]:
    pr = feat.get("properties") or {}
    props = {
        "label": str(pr.get("label", "")),
        "park_class": str(pr.get("park_class", "")),
        "acres": fnum(pr.get("acres")),
    }
    key = props["label"] + "|" + str(pr.get("OBJECTID", ""))
    park_feats.append((key, shape(round_coords(feat["geometry"])), props))
park_feats.sort(key=lambda t: t[0])

build_pmtiles(os.path.join(TILE_DIR, "w44-streets.pmtiles"),
              [("streets", street_feats), ("parks", park_feats)], 10, 14, "w44-streets")
print("  tiles built")

# ---------------------------------------------------------------------------
# 6. provenance-manifest.json
# ---------------------------------------------------------------------------

print("building provenance-manifest.json ...")

pin10_collisions = len(read_csv("map-fabric/pin10-collision-register.csv"))
unit_count_census = {r["unit_count_status"]: int(r["n_rows"]) for r in read_csv("map-fabric/unit-count-census.csv")}
unknown_band = {f'{r["unit_band"]}|{r["band_source"]}': int(r["n_rows"])
                for r in read_csv("map-fabric/unknown-by-band-source.csv")}
violations_unmatched = len(read_csv("map-fabric/violations-unmatched-2020p.csv"))

unit_band_counts = {}
for _, _, props in parcel_feats:
    ub = props["unit_band"]
    unit_band_counts[ub] = unit_band_counts.get(ub, 0) + 1

field_epistemic_map = {}
for _c in contest_specs:
    _legacy = "LEGACY_2019" in _c["status"]
    field_epistemic_map[_c["column"]] = {
        "epistemic_status": list(_c["status"]),
        "source_table": _c["sourceTable"],
        "vintage": "2019 (legacy — pre-recut estimates)" if _legacy else "2023–2026",
    }
_precinct_meta = {
    "ward_precinct": (["OFFICIAL"], "tables/w44_precinct_master.csv"),
    "turnout_2024_primary": (["OFFICIAL"], "tables/w44_precinct_master.csv"),
    "turnout_2024_general": (["OFFICIAL"], "tables/w44_precinct_master.csv"),
    "turnout_2026": (["UNOFFICIAL_2026"], "tables/w44_precinct_master.csv"),
    "reg_2026": (["OFFICIAL"], "tables/w44_precinct_master.csv"),
    "ballots_2026": (["UNOFFICIAL_2026"], "tables/w44_precinct_master.csv"),
    "acs_renter_share_pct": (["ESTIMATE_ACS"], "tables/w44_acs_precincts.csv"),
    "acs_median_hh_income": (["ESTIMATE_ACS"], "tables/w44_acs_precincts.csv"),
    "legacy_2019_mayor_leader": (["LEGACY_2019"], "tables/w44_precinct_master.csv"),
    "legacy_2019_mayor_gap_pp": (["LEGACY_2019"], "tables/w44_precinct_master.csv"),
}
for _f, (_st, _src) in _precinct_meta.items():
    field_epistemic_map[_f] = {
        "epistemic_status": _st,
        "source_table": _src,
        "vintage": "2019 (legacy — pre-recut estimates)" if "LEGACY_2019" in _st else "2023–2026",
    }

manifest = {
    "artifact": "public-ledger-ward44-v1",
    "charge": "CHARGE-PRODUCTION-MAP-RUN-v1",
    "frozen_input_pins_git_blob": dict(sorted(FROZEN_PINS.items())),
    "field_epistemic_map": field_epistemic_map,
    "vintages": {
        "precinct_geometry_M1": "2023-2024 (M1)",
        "precinct_geometry_M2": "2025 (M2)",
        "results": "w44_precinct_master.csv — through 2026 primary (UNOFFICIAL)",
        "acs": "American Community Survey block-group aggregation",
        "permits": "e5-permits-ward44.csv — issue_date 2006-2026; lens window 2010-2026",
    },
    "toolchain_pins": {
        "python": sys.version.split()[0],
        "pmtiles_writer": "pmtiles==3.8.1 (python pmtiles.Writer, MVT/raw)",
        "mvt_encoder": "mapbox-vector-tile==2.2.0",
        "geopandas": gpd.__version__,
        "shapely": __import__("shapely").__version__,
        "pmtiles_tile_compression": "none (raw MVT)",
        "pmtiles_tile_type": "mvt",
        "parcels_zoom_range": [13, 15],
        "streets_zoom_range": [10, 14],
    },
    "counts": {
        "precincts": len(features),
        "parcels": len(parcel_feats),
        "permits_emitted": len(permit_feats),
        "permits_excluded_out_of_window": excluded_window,
        "permits_excluded_no_coords": excluded_nocoord,
        "permit_category_counts": counts,
        "permits_per_year": {str(k): v for k, v in sorted(per_year.items())},
        "transit_in_ward": len(tfeats),
        "streets": len(street_feats),
        "parks": len(parks_gj["features"]),
        "unit_band_counts": dict(sorted(unit_band_counts.items())),
        "unit_band_unknown": unit_band_counts.get("UNKNOWN", 0),
    },
    "completeness_caveats": {
        "pin10_collision_register_rows": pin10_collisions,
        "unit_count_census": dict(sorted(unit_count_census.items())),
        "unknown_by_band_source": dict(sorted(unknown_band.items())),
        "violations_unmatched_2020p_rows": violations_unmatched,
    },
    "exclusions": [
        "Zero owner/donor/contributor names (attribution/ graph excluded).",
        "Zero contact_*_name values from e5-permits-ward44.csv (all contact fields dropped).",
        "attribution/captures/ raw corpus excluded from deploy payload.",
    ],
}
write_json(os.path.join(DATA_DIR, "provenance-manifest.json"), manifest)

# ---------------------------------------------------------------------------
# 7. Canonical twin sync (A2 / W1P Q6): site/data → docs/data
# ---------------------------------------------------------------------------

print("syncing canonical twins site/data → docs/data ...")
os.makedirs("docs/data", exist_ok=True)
for _twin in ("contests.json", "precincts.geojson", "provenance-manifest.json"):
    shutil.copyfile(os.path.join(DATA_DIR, _twin), os.path.join("docs/data", _twin))
print("  twins synced")

print("ETL complete.")
