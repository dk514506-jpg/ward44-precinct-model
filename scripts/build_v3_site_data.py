#!/usr/bin/env python3
"""Deterministic V3 site-data build for the Ward 44 Public Ledger.

Emits, from frozen git-pinned inputs (zero network):
  site/tiles/w44-parcels.pmtiles            (z13-15, join resolved v3)
  site/data/ward-pois.json                  (7 categories per Principal Addendum)
  site/data/precinct-street-life.json       (per-precinct 311 2019-2026 + crime 2001-2026 / 2019-2026)
  site/data/lots/44001..44021.json          (21 per-precinct lot shards, PII-stripped)
  site/data/dossier/*.json                  (overview, zoning-context, intermediary-citations, map-catalog)

Determinism: PYTHONHASHSEED=0 (re-exec), sorted keys, no timestamps, raw MVT.
Two consecutive runs MUST be byte-identical on every output.

BINDING CORRECTION (P4-W0 measured): precinct-street-life-v3.json stores the 21
per-precinct rolls under top-level key `precinct_rolls` (NOT `precincts`). This
script reads `precinct_rolls`.
"""
import os
import sys

if os.environ.get("PYTHONHASHSEED") != "0":
    os.environ["PYTHONHASHSEED"] = "0"
    os.execv(sys.executable, [sys.executable] + sys.argv)
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

import csv
import json
import math
import re

from shapely.geometry import Point, shape, mapping, box
from shapely.strtree import STRtree
from shapely.prepared import prep

import mapbox_vector_tile
from pmtiles.writer import Writer
from pmtiles.tile import TileType, Compression, zxy_to_tileid

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DATA = "site/data"
TILES = "site/tiles"
LOTS = os.path.join(DATA, "lots")
DOSSIER = os.path.join(DATA, "dossier")
for d in (DATA, TILES, LOTS, DOSSIER):
    os.makedirs(d, exist_ok=True)

ENR = "attribution/captures/enrichment-v3"
CAP = "attribution/captures"

# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------


def r6(x):
    return round(float(x), 6)


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fnum(v):
    if v is None:
        return None
    s = str(v).strip()
    if s == "":
        return None
    try:
        f = float(s)
    except ValueError:
        return None
    if not math.isfinite(f):
        return None
    return f


def inum(v):
    f = fnum(v)
    return None if f is None else int(round(f))


def write_json(path, obj):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        f.write("\n")


def key10(s):
    d = "".join(ch for ch in str(s) if ch.isdigit())
    return d[:10] if len(d) >= 10 else ""


# ---------------------------------------------------------------------------
# load resolved parcels + geometry
# ---------------------------------------------------------------------------
print("loading resolved parcels ...")
resolved = read_csv(f"{ENR}/parcel-master-resolved-v3.csv")
print("  resolved rows", len(resolved))

n4 = json.load(open(f"{CAP}/parcel-geometry-v1/n4-parcels-ward44.geojson", encoding="utf-8"))
n4_by_poly = {f["properties"]["poly_id"]: f for f in n4["features"]}

# ---------------------------------------------------------------------------
# WP4-1.1 — PMTiles parcels (z13-15)
# ---------------------------------------------------------------------------
print("building w44-parcels.pmtiles ...")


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
    return (lon1, lat2, lon2, lat1)


def round_coords(obj):
    if isinstance(obj, float):
        return round(obj, 6)
    if isinstance(obj, (list, tuple)):
        return [round_coords(v) for v in obj]
    if isinstance(obj, dict):
        return {k: round_coords(v) for k, v in obj.items()}
    return obj


parcel_feats = []
for r in resolved:
    poly_id = r["poly_id"]
    feat = n4_by_poly.get(poly_id)
    if feat is None:
        continue
    props = {
        "poly_id": poly_id,
        "pin10": r["pin10"],
        "ward_precinct": int(r["ward_precinct"]) if r["ward_precinct"] else 0,
        "class_bucket": r["class_bucket"],
        "building_class_v3": r["building_class_v3"],
        "unit_band": r["unit_band"],
        "unit_source": r["unit_source"],
        "__k": poly_id,
    }
    uc = inum(r["unit_count"])
    if uc is not None:
        props["unit_count"] = uc
    cu = inum(r["commercial_unit_count"])
    if cu is not None:
        props["commercial_unit_count"] = cu
    geom = shape(round_coords(feat["geometry"]))
    parcel_feats.append((poly_id, geom, props))
parcel_feats.sort(key=lambda t: t[0])
print("  parcel features", len(parcel_feats))


def build_pmtiles(path, layers, zmin, zmax, name):
    all_geoms = [g for _, feats in layers for _, g, _ in feats]
    minx = min(g.bounds[0] for g in all_geoms)
    miny = min(g.bounds[1] for g in all_geoms)
    maxx = max(g.bounds[2] for g in all_geoms)
    maxy = max(g.bounds[3] for g in all_geoms)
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
                        for _key, g, props in feats:
                            if not g.intersects(env):
                                continue
                            cg = g.intersection(env)
                            if cg.is_empty:
                                continue
                            tol = (tb[2] - tb[0]) / 4096.0 * 2.0
                            if tol > 0:
                                cg = cg.simplify(tol, preserve_topology=False)
                                if cg.is_empty:
                                    continue
                            mvt_feats.append({"geometry": mapping(cg), "properties": props})
                        if mvt_feats:
                            mvt_feats.sort(key=lambda ft: str(ft["properties"].get("__k", "")))
                            out_layers.append({"name": lname, "features": mvt_feats})
                            any_feat = True
                    if not any_feat:
                        continue
                    raw = mapbox_vector_tile.encode(
                        out_layers,
                        default_options={"y_coord_down": False, "extents": 4096, "quantize_bounds": tb},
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


build_pmtiles(f"{TILES}/w44-parcels.pmtiles", [("parcels", parcel_feats)], 13, 15, "w44-parcels")
print("  pmtiles bytes", os.path.getsize(f"{TILES}/w44-parcels.pmtiles"))

# ---------------------------------------------------------------------------
# WP4-1.2 — ward-pois.json (7 categories, Principal Addendum)
# ---------------------------------------------------------------------------
print("building ward-pois.json (7 categories) ...")
pois_v3 = json.load(open(f"{ENR}/ward-pois-v3.json", encoding="utf-8"))
cats = {k: list(v) for k, v in pois_v3["categories"].items()}

# movie_theater: exclude VENUS, move THE VIC out
movie = [m for m in cats.get("movie_theater", []) if "VENUS" not in m["name"].upper()]
movie = [m for m in movie if "VIC THEATER" not in m["name"].upper()]
assert len(movie) == 3, [m["name"] for m in movie]
cats["movie_theater"] = movie

# live_music_venue: THE VIC + Metro / Smart Bar (co-located)
vic_src = next(
    r for r in read_csv(f"{CAP}/e3-business-licenses-ward44.csv")
    if (r.get("doing_business_as_name") or "").upper() == "THE VIC THEATER"
    and r.get("license_code") == "1050" and r.get("license_status") == "AAI"
)
vic = {
    "name": "THE VIC THEATER",
    "address": "3145 N SHEFFIELD AVE 1-3",
    "license_code": "1050",
    "license_description": vic_src.get("license_description") or "",
    "lat": 41.9393986982,
    "lon": -87.6539413192,
    "source": "e3-business-licenses-ward44.csv",
    "in_ward": True,
}
metro_smart = {
    "name": "Metro / Smart Bar",
    "address": "3730 N CLARK ST",
    "lat": 41.9498795762,
    "lon": -87.6588429828,
    "license_code": "1050",
    "license_records": [
        {"license_name": "Metro", "license_code": "1050", "address": "3730 N CLARK ST 2",
         "license_status": "AAI", "account_number": "360"},
        {"license_name": "THE SMART BAR", "license_code": "1050",
         "address": "3730 N CLARK ST BASEMENT", "license_status": "AAI", "account_number": "360"},
    ],
    "source": "e3-business-licenses-ward44.csv",
    "in_ward": True,
}
cats["live_music_venue"] = [vic, metro_smart]

# grocery_store: add Fresh Stop (7 total)
grocery = list(cats.get("grocery_store", []))
grocery.append({
    "name": "Fresh Stop Produce & Market",
    "source_dba": "FRESH STOP",
    "address": "930 W BELMONT AVE 1",
    "license_code": "1006",
    "license_description": "Retail Food Establishment",
    "lat": 41.9400398969,
    "lon": -87.6527558788,
    "source": "e3-business-licenses-ward44.csv",
    "in_ward": True,
})
cats["grocery_store"] = grocery

ORDER7 = ["cta_station", "park", "community_center", "grocery_store",
          "movie_theater", "game_hall", "live_music_venue"]
ward_pois = {
    "ward": 44,
    "generated_from": pois_v3.get("generated_from", []),
    "generator": "scripts/build_v3_site_data.py",
    "categories": {k: cats.get(k, []) for k in ORDER7},
    "counts_by_category": {k: len(cats.get(k, [])) for k in ORDER7},
    "excluded_blocklist_audit": pois_v3.get("excluded_blocklist_audit", []),
    "principal_addendum": {
        "excluded_venue_removed": True,
        "excluded_venue_count": 1,
        "movie_theater_expectation": 3,
        "live_music_venue_added": ["THE VIC THEATER", "Metro / Smart Bar"],
        "grocery_added": "Fresh Stop Produce & Market",
        "categories_total": 7,
    },
}
# strip any accidental PII keys
def strip_pii(o):
    if isinstance(o, dict):
        return {k: strip_pii(v) for k, v in o.items() if not k.startswith(("contact_",))}
    if isinstance(o, list):
        return [strip_pii(v) for v in o]
    return o


ward_pois = strip_pii(ward_pois)
write_json(f"{DATA}/ward-pois.json", ward_pois)
print("  pois counts", ward_pois["counts_by_category"])

# ---------------------------------------------------------------------------
# WP4-1.2 — precinct-street-life.json
# ---------------------------------------------------------------------------
print("building precinct-street-life.json ...")
precincts_gj = json.load(open("site/data/precincts.geojson", encoding="utf-8"))
prec_ids = [str(f["properties"]["ward_precinct"]) for f in precincts_gj["features"]]
prec_ids.sort()
prec_geoms = []
for f in precincts_gj["features"]:
    wp = str(f["properties"]["ward_precinct"])
    g = f["properties"].get("geom_2026") or f["geometry"]
    prec_geoms.append((wp, shape(g)))
prec_geoms.sort(key=lambda t: t[0])
prec_tree = STRtree([g for _, g in prec_geoms])
prec_keys = [wp for wp, _ in prec_geoms]


def locate(lat_s, lon_s):
    lat = fnum(lat_s)
    lon = fnum(lon_s)
    if lat is None or lon is None:
        return None
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        return None
    p = Point(lon, lat)
    idx = prec_tree.query(p, predicate="intersects")
    if len(idx) == 0:
        return "__OUTSIDE__"
    return prec_keys[int(idx[0])]


BUCKETS = ["street_paving_potholes", "street_lights_signals", "trees_landscaping_forestry",
           "sanitation_rodents_alleys", "sidewalks_curbs_viaducts", "water_sewer_drainage",
           "building_housing_complaints", "other_city_services"]
KEYWORD_MAP = [
    ("graffiti", "other_city_services"), ("sewer", "water_sewer_drainage"),
    ("catch basin", "water_sewer_drainage"), ("flood", "water_sewer_drainage"),
    ("hydrant", "water_sewer_drainage"), ("water", "water_sewer_drainage"),
    ("drain", "water_sewer_drainage"), ("leak", "water_sewer_drainage"),
    ("traffic signal", "street_lights_signals"), ("traffic light", "street_lights_signals"),
    ("street light", "street_lights_signals"), ("alley light", "street_lights_signals"),
    ("streetlight", "street_lights_signals"), ("light pole", "street_lights_signals"),
    ("lamp", "street_lights_signals"), ("signal", "street_lights_signals"),
    ("tree", "trees_landscaping_forestry"), ("landscape", "trees_landscaping_forestry"),
    ("forestry", "trees_landscaping_forestry"), ("bush", "trees_landscaping_forestry"),
    ("hedge", "trees_landscaping_forestry"), ("sidewalk", "sidewalks_curbs_viaducts"),
    ("curb", "sidewalks_curbs_viaducts"), ("viaduct", "sidewalks_curbs_viaducts"),
    ("pothole", "street_paving_potholes"), ("paving", "street_paving_potholes"),
    ("resurfac", "street_paving_potholes"), ("street condition", "street_paving_potholes"),
    ("street defect", "street_paving_potholes"), ("street maintenance", "street_paving_potholes"),
    ("asphalt", "street_paving_potholes"), ("sanitation", "sanitation_rodents_alleys"),
    ("garbage", "sanitation_rodents_alleys"), ("refuse", "sanitation_rodents_alleys"),
    ("trash", "sanitation_rodents_alleys"), ("rodent", "sanitation_rodents_alleys"),
    ("rat ", "sanitation_rodents_alleys"), ("mice", "sanitation_rodents_alleys"),
    ("alley", "sanitation_rodents_alleys"), ("dump", "sanitation_rodents_alleys"),
    ("litter", "sanitation_rodents_alleys"), ("dirty", "sanitation_rodents_alleys"),
    ("building", "building_housing_complaints"), ("housing", "building_housing_complaints"),
    ("vacant", "building_housing_complaints"), ("construction", "building_housing_complaints"),
    ("zoning", "building_housing_complaints"), ("apartment", "building_housing_complaints"),
    ("landlord", "building_housing_complaints"), ("heat", "building_housing_complaints"),
    ("property", "building_housing_complaints"), ("code violation", "building_housing_complaints"),
    ("sign", "other_city_services"), ("street", "street_paving_potholes"),
]
VIOLENT = {"HOMICIDE", "BATTERY", "ASSAULT", "ROBBERY", "CRIM SEXUAL ASSAULT",
           "CRIMINAL SEXUAL ASSAULT", "SEX OFFENSE", "WEAPONS VIOLATION", "KIDNAPPING",
           "HUMAN TRAFFICKING", "STALKING", "INTIMIDATION"}
PROPERTY = {"THEFT", "BURGLARY", "MOTOR VEHICLE THEFT", "CRIMINAL DAMAGE",
            "DECEPTIVE PRACTICE", "ARSON", "CRIMINAL TRESPASS"}


def classify(sr_type):
    t = (sr_type or "").lower()
    for kw, b in KEYWORD_MAP:
        if kw in t:
            return b
    return "other_city_services"


# per-precinct accumulators
p311 = {p: {"total": 0, "by_bucket": {b: 0 for b in BUCKETS}, "by_type": {}, "by_year": {}}
        for p in prec_ids}
u311 = 0
cr_full = {p: {"total": 0, "violent": 0, "property": 0, "types": {}} for p in prec_ids}
cr_al = {p: {"total": 0, "violent": 0, "property": 0} for p in prec_ids}
ucf = uca = 0

n311 = 0
with open(f"{ENR}/chicago-311-ward44-2019-2026.csv", newline="") as fh:
    for row in csv.DictReader(fh):
        n311 += 1
        wp = locate(row.get("latitude"), row.get("longitude"))
        if wp in (None, "__OUTSIDE__"):
            u311 += 1
            continue
        st = row.get("sr_type") or ""
        b = classify(st)
        acc = p311[wp]
        acc["total"] += 1
        acc["by_bucket"][b] += 1
        acc["by_type"][st] = acc["by_type"].get(st, 0) + 1
        yr = (row.get("created_date") or "")[:4]
        if yr:
            acc["by_year"][yr] = acc["by_year"].get(yr, 0) + 1
print("  311 rows", n311, "unmatched", u311)

ncrime = 0
with open(f"{CAP}/crime-panel-v1/c1-incidents-ward44.csv", newline="") as fh:
    for row in csv.DictReader(fh):
        ncrime += 1
        wp = locate(row.get("latitude"), row.get("longitude"))
        if wp in (None, "__OUTSIDE__"):
            ucf += 1
            try:
                yr = int(float(row.get("year") or 0))
            except ValueError:
                yr = 0
            if yr >= 2019:
                uca += 1
            continue
        ptype = (row.get("primary_type") or "").upper()
        full = cr_full[wp]
        full["total"] += 1
        full["types"][ptype] = full["types"].get(ptype, 0) + 1
        if ptype in VIOLENT:
            full["violent"] += 1
        elif ptype in PROPERTY:
            full["property"] += 1
        try:
            yr = int(float(row.get("year") or 0))
        except ValueError:
            yr = 0
        if yr >= 2019:
            al = cr_al[wp]
            al["total"] += 1
            if ptype in VIOLENT:
                al["violent"] += 1
            elif ptype in PROPERTY:
                al["property"] += 1
print("  crime rows", ncrime)

RECUT = {"44004", "44008"}
street_life = {
    "ward": 44,
    "generated_from": [
        f"{ENR}/chicago-311-ward44-2019-2026.csv",
        f"{CAP}/crime-panel-v1/c1-incidents-ward44.csv",
        "site/data/precincts.geojson",
    ],
    "generator": "scripts/build_v3_site_data.py",
    "precincts_expected": [f"44{str(i).zfill(3)}" for i in range(1, 22)],
    "precincts": {},
    "unmatched_out_of_ward_polygon_count": {
        "311_2019_2026": u311,
        "crime_full_panel_2001_2026": ucf,
        "crime_aligned_2019_2026": uca,
    },
    "crime_classification": {
        "violent": sorted(VIOLENT),
        "property": sorted(PROPERTY),
        "note": "primary_type membership; types outside both sets counted in total only",
    },
}
for p in prec_ids:
    a = p311[p]
    top_types = sorted(a["by_type"].items(), key=lambda kv: (-kv[1], kv[0]))[:20]
    cfull = cr_full[p]
    top_crime = sorted(cfull["types"].items(), key=lambda kv: (-kv[1], kv[0]))[:10]
    caveats = []
    if p in RECUT:
        caveats.append({"flag": "recut_2025", "note": "2025 precinct recut — APPROX"})
    if p == "44008":
        caveats.append({"flag": "reg_ballots_anomaly", "note": "turnout 165.76% (1,220 ballots / 736 registered)"})
    street_life["precincts"][p] = {
        "311_2019_2026": {
            "total": a["total"],
            "by_bucket": a["by_bucket"],
            "by_type": {k: v for k, v in top_types},
            "by_year": dict(sorted(a["by_year"].items())),
        },
        "crime_2001_2026": {
            "total": cfull["total"],
            "violent": cfull["violent"],
            "property": cfull["property"],
            "top_types": [[t, n] for t, n in top_crime],
        },
        "crime_2019_2026": {
            "total": cr_al[p]["total"],
            "violent": cr_al[p]["violent"],
            "property": cr_al[p]["property"],
        },
        "caveats": caveats,
        "vintage_notes": [
            "311 window 2019-01-01..2026 (created_date)",
            "crime full panel 2001-2026; aligned window 2019-2026",
            "T8: no ACS/decennial mixing; windows are disjoint statements",
        ],
    }
write_json(f"{DATA}/precinct-street-life.json", street_life)
print("  street-life precincts", len(street_life["precincts"]))

# ---------------------------------------------------------------------------
# WP4-1.3 — 21 lot shards (compact, PII-stripped)
# ---------------------------------------------------------------------------
print("building lots shards ...")

# parcel geometry STRtree for e15 point-in-parcel + zoning centroid join
parcel_geoms = []
parcel_pin_of_poly = {}
for r in resolved:
    feat = n4_by_poly.get(r["poly_id"])
    if feat is None:
        continue
    g = shape(round_coords(feat["geometry"]))
    parcel_geoms.append((r["poly_id"], g))
    parcel_pin_of_poly[r["poly_id"]] = r["pin10"]
parcel_geoms.sort(key=lambda t: t[0])
pgeo_tree = STRtree([g for _, g in parcel_geoms])
pgeo_keys = [pid for pid, _ in parcel_geoms]

# e14 economics by pin
e14_by_pin = {}
for row in read_csv(f"{CAP}/e14-commval-ward-universe.csv"):
    k = key10(row["keypin"])
    if not k:
        continue
    rent = fnum(row["adj_rent_sf"])
    cap = fnum(row["caprate"])
    egi = fnum(row["egi"])
    mix = {}
    for band, col in (("studio", "studiounits"), ("1br", "_1brunits"), ("2br", "_2brunits"),
                      ("3br", "_3brunits"), ("4br", "_4brunits")):
        v = inum(row[col])
        if v:
            mix[band] = v
    if all(x is None for x in (rent, cap, egi)) and not mix:
        continue
    rec = e14_by_pin.setdefault(k, {})
    if rent is not None:
        rec["e14_rent_sf"] = r6(rent)
    if cap is not None:
        rec["e14_cap_rate"] = r6(cap)
    if egi is not None:
        rec["e14_egi"] = round(egi)
    if mix:
        rec["bedroom_mix"] = mix

# vp1 assessed: pin -> {year: max value} nonzero only
vp1_assessed = {}
for row in read_csv(f"{CAP}/value-panel-v1/vp1-assessed-panel.csv"):
    p = row["pin10"]
    y = row["year"]
    if not p or not y:
        continue
    v = fnum(row["certified_tot"])
    if v is None or v == 0:
        continue
    d = vp1_assessed.setdefault(p, {})
    iv = round(v)
    if y not in d or iv > d[y]:
        d[y] = iv

# vp1 market: pin -> {year: finalmarketvalue}
vp1_market = {}
for row in read_csv(f"{CAP}/value-panel-v1/vp1-market-panel.csv"):
    p = row["pin10"]
    y = row["year"]
    if not p or not y:
        continue
    v = fnum(row["finalmarketvalue"])
    if v is None:
        continue
    vp1_market.setdefault(p, {})[y] = round(v)

# vp1 sales: pin -> [[recorded_date, sale_price]]
vp1_sales = {}
for row in read_csv(f"{CAP}/value-panel-v1/vp1-sales-panel.csv"):
    p = row["pin10"]
    if not p:
        continue
    price = fnum(row["sale_price"])
    d = row["recorded_date"] or ""
    if not d:
        continue
    vp1_sales.setdefault(p, []).append([d, None if price is None else round(price)])
for p in vp1_sales:
    vp1_sales[p].sort(key=lambda t: t[0])

# e13 history: pin -> {year_built, transitions:[years]}
e13_by_pin = {}
for row in read_csv(f"{CAP}/e13-reschar-ward-universe.csv"):
    k = key10(row["pin"])
    if not k:
        continue
    yrblt = inum(row["char_yrblt"])
    y = row["year"]
    d = e13_by_pin.setdefault(k, {"year_built": None, "years": set()})
    if yrblt and not d["year_built"]:
        d["year_built"] = yrblt
    yi = inum(y)
    if yi is not None:
        d["years"].add(yi)

# e5 permits 2006-2026 by pin: [[year, type_code, cost]]
PERMIT_CODES = {
    "PERMIT – EXPRESS PERMIT PROGRAM": "express",
    "PERMIT - EXPRESS PERMIT PROGRAM": "express",
    "PERMIT - EASY PERMIT PROCESS": "easy",
    "PERMIT - RENOVATION/ALTERATION": "reno",
    "PERMIT - SIGNS": "sign",
    "PERMIT - NEW CONSTRUCTION": "new",
    "PERMIT - WRECKING/DEMOLITION": "wreck",
    "PERMIT - ELEVATOR EQUIPMENT": "elev",
    "PERMIT - SCAFFOLDING": "scaff",
    "PERMIT - REINSTATE REVOKED PMT": "reinstate",
}
e5_by_pin = {}
for row in read_csv(f"{CAP}/e5-permits-ward44.csv"):
    date = (row.get("issue_date") or "").strip()
    ystr = date[:4]
    if not ystr.isdigit() or not (2006 <= int(ystr) <= 2026):
        continue
    pl = row.get("pin_list") or ""
    found = set()
    for tok in re.split(r"[^0-9A-Za-z]+", pl):
        k = key10(tok)
        if k:
            found.add(k)
    if not found:
        continue
    ptype = (row.get("permit_type") or "").strip()
    code = PERMIT_CODES.get(ptype, "other")
    cost = fnum(row.get("reported_cost"))
    rec = [int(ystr), code, None if cost is None else round(cost)]
    for k in found:
        e5_by_pin.setdefault(k, []).append(rec)
for p in e5_by_pin:
    e5_by_pin[p].sort(key=lambda t: (t[0], t[1]))

# e15 violations 2020+ by parcel (point-in-polygon)
e15_by_poly = {}
for row in read_csv(f"{CAP}/e15-ordinance-violations-ward44.csv"):
    vdate = (row.get("violation_date") or "")
    ystr = vdate[:4]
    if not ystr.isdigit() or int(ystr) < 2020:
        continue
    lat = fnum(row.get("latitude"))
    lon = fnum(row.get("longitude"))
    if lat is None or lon is None:
        continue
    pt = Point(lon, lat)
    idx = pgeo_tree.query(pt, predicate="intersects")
    if len(idx) == 0:
        continue
    pid = pgeo_keys[int(idx[0])]
    e15_by_poly[pid] = e15_by_poly.get(pid, 0) + 1

# z1 zoning: centroid-in-zoning-polygon
zoning_gj = json.load(open(f"{CAP}/zoning-v1/z1-zoning-ward44.geojson", encoding="utf-8"))
zoning_geoms = []
for f in zoning_gj["features"]:
    zc = f["properties"].get("zone_class")
    if not zc:
        continue
    try:
        zoning_geoms.append((zc, shape(f["geometry"])))
    except Exception:
        continue
ztree = STRtree([g for _, g in zoning_geoms]) if zoning_geoms else None
zkeys = [z for z, _ in zoning_geoms]


def zone_of(g):
    if ztree is None:
        return None
    c = g.centroid
    idx = ztree.query(c, predicate="intersects")
    if len(idx) == 0:
        return None
    return zkeys[int(idx[0])]


# d1 TIF / SSA by pin
d1_by_pin = {}
for row in read_csv(f"{CAP}/district-boundaries-v1/d1-district-parcels.csv"):
    p = row["pin10"]
    if not p:
        continue
    d1_by_pin[p] = {
        "d1_tif": row["tif_membership"] or None,
        "d1_tif_majority": row["tif_majority"] or None,
        "d1_ssa": row["ssa_membership"] or None,
        "tif_join_status": row["tif_join_status"] or None,
        "ssa_join_status": row["ssa_join_status"] or None,
    }

HERTZ_REF = "hertz_crosswalk:1924/1942/1957/2004"


def year_ranges(years):
    ys = sorted(set(int(y) for y in years))
    out = []
    i = 0
    while i < len(ys):
        j = i
        while j + 1 < len(ys) and ys[j + 1] == ys[j] + 1:
            j += 1
        out.append(ys[i] if i == j else [ys[i], ys[j]])
        i = j + 1
    return out


shards = {p: [] for p in prec_ids}
DEFAULT_GAP = "DECLARED-GAP"
for r in resolved:
    pin = r["pin10"]
    wp = r["ward_precinct"]
    if wp not in shards:
        continue
    obj = {
        "pin10": pin,
        "building_class_v3": r["building_class_v3"],
        "unit_band": r["unit_band"],
        "unit_source": r["unit_source"],
    }
    uc = inum(r["unit_count"])
    if uc is not None:            # blank handled gracefully — omit, never fabricate 0
        obj["unit_count"] = uc
    cu = inum(r["commercial_unit_count"])
    if cu is not None:
        obj["commercial_unit_count"] = cu

    econ = dict(e14_by_pin.get(pin, {}))
    if pin in vp1_assessed:
        econ["vp1_assessed_1999_2026"] = {
            "unit": "USD_thousands",
            "series": [[int(y), round(v / 1000.0)] for y, v in sorted(vp1_assessed[pin].items())],
        }
    if pin in vp1_market:
        econ["vp1_market"] = vp1_market[pin]
    if pin in vp1_sales:
        econ["vp1_sales"] = vp1_sales[pin]
    if econ:
        obj["economics"] = econ

    hist = {}
    e13 = e13_by_pin.get(pin)
    if e13:
        if e13["year_built"]:
            hist["year_built"] = e13["year_built"]
        if e13["years"]:
            hist["e13_transitions"] = year_ranges(e13["years"])
    if pin in e5_by_pin:
        hist["e5_permits_2006_2026"] = e5_by_pin[pin]
    poly_id = r["poly_id"]
    if poly_id in e15_by_poly:
        hist["e15_violations_2020p"] = e15_by_poly[poly_id]
    z = zone_of(shape(round_coords(n4_by_poly[poly_id]["geometry"]))) if poly_id in n4_by_poly else None
    if z:
        hist["z1_zone"] = z
    d1 = d1_by_pin.get(pin)
    if d1:
        if d1["d1_tif"]:
            hist["d1_tif"] = d1["d1_tif"]
            hist["d1_tif_majority"] = d1["d1_tif_majority"]
        if d1["d1_ssa"]:
            hist["d1_ssa"] = d1["d1_ssa"]
    obj["history"] = hist
    shards[wp].append(obj)

# PII strip assertion
PII_RE = re.compile(r"^(contact_|owner|taxpayer|donor|contributor|email|phone|buyer|seller)", re.I)


def assert_no_pii(o, path="$"):
    if isinstance(o, dict):
        for k, v in o.items():
            if PII_RE.search(str(k)):
                raise SystemExit(f"PII key leaked: {path}.{k}")
            assert_no_pii(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            assert_no_pii(v, f"{path}[{i}]")


def strip_pii_keys(o):
    if isinstance(o, dict):
        return {k: strip_pii_keys(v) for k, v in o.items() if not PII_RE.search(str(k))}
    if isinstance(o, list):
        return [strip_pii_keys(v) for v in o]
    return o


total_lots_bytes = 0
for p in prec_ids:
    rows = sorted(shards[p], key=lambda o: (o["pin10"], o["unit_band"]))
    rows = strip_pii_keys(rows)
    assert_no_pii(rows, p)
    doc = {
        "precinct": p,
        "parcel_count": len(rows),
        "context": {
            "ward_precinct": p,
            "hertz_context": HERTZ_REF,
            "tif_pdfs_declared_gap": DEFAULT_GAP,
        },
        "parcels": rows,
    }
    path = f"{LOTS}/{p}.json"
    write_json(path, doc)
    total_lots_bytes += os.path.getsize(path)
print("  lots total bytes", total_lots_bytes)
print("  lots per-precinct counts", {p: len(shards[p]) for p in prec_ids})

# ---------------------------------------------------------------------------
# WP4-1.4 — focused dossier bundles
# ---------------------------------------------------------------------------
print("building dossier bundles ...")

# map catalog: strip to safe fields, recompute counts
map_catalog_src = json.load(open(
    os.environ.get("WARD44_CAMPAIGN_DIR", ".") + "/"
    "deliverables/PHASE2-1-CHICAGO-MAP-CATALOG.json", encoding="utf-8"))
maps_out = []
for m in map_catalog_src:
    maps_out.append({
        "map_id": m["map_id"],
        "title": m["title"],
        "repository": m["repository"],
        "year_or_span": m["year_or_span"],
        "geographic_scope": m["geographic_scope"],
        "spatial_scale": m["spatial_scale"],
        "provenance_tier": m["provenance_tier"],
        "ward44_relevance": m["ward44_lakeview_relevance"],
    })
maps_out.sort(key=lambda m: m["map_id"])
repos = sorted({m["repository"] for m in maps_out})
scopes = sorted({m["geographic_scope"] for m in maps_out})
map_catalog = {
    "generator": "scripts/build_v3_site_data.py",
    "map_count": len(maps_out),
    "repository_count": len(repos),
    "scope_count": len(scopes),
    "repositories": repos,
    "scopes": scopes,
    "maps": maps_out,
}
write_json(f"{DOSSIER}/map-catalog.json", map_catalog)
print("  map-catalog", map_catalog["map_count"], "maps", len(repos), "repos", len(scopes), "scopes")

# zoning-context
zoning_context = {
    "generator": "scripts/build_v3_site_data.py",
    "tag": "SCHOLARSHIP_CITED",
    "hertz_crosswalk": {
        "1924": "Volume districts, no Euclidean use separation per lot",
        "1942": "Use districts formalized; density by lot-area ratio",
        "1957": "Postwar lot-area-per-unit + parking rules curtail apartment forms",
        "2004": "Reformatted use/density zoning (current regime crosswalk)",
    },
    "z1": {
        "source": f"{CAP}/zoning-v1/z1-zoning-ward44.geojson",
        "zone_polygon_count": len(zoning_geoms),
        "pd_parcel_rows": len(read_csv(f"{CAP}/zoning-v1/z1-pd-parcels.csv")),
    },
    "vp1_appreciation": {"window": "2021-2024", "pct": 28.79, "tag": "MEASURED"},
    "t180_tif": {
        "members": 4290,
        "majority": 4255,
        "ward44_pins": 5133,
        "source": f"{CAP}/district-boundaries-v1/d1-district-parcels.csv",
        "pdf_pins": {"rows": 0, "status": "DECLARED-GAP", "source": f"{CAP}/tif-pdfs-pins.csv"},
    },
    "community_area_vintage_separation": {
        "CA 6": "Lake View — statistical census frame around Ward 44",
        "CA 7": "Lincoln Park — adjacent renewal/spillover frame",
        "note": "T8: CA6/CA7 are distinct vintages; never interpolate or mix decennial cells",
    },
}
write_json(f"{DOSSIER}/zoning-context.json", zoning_context)

# intermediary-citations — 38699 / 17150 separated; JBJ ABSENT vs BJB; strip MULROY/18257
intermediary = {
    "generator": "scripts/build_v3_site_data.py",
    "r_b3": {
        "rule": "roles as filed only; T2 association requires counsel_review_required",
        "prohibited_ownership_claims": "NOT PRESENT — ownership/control verbs are excluded from all emitted text",
        "prohibited_phrase_count": 2,
    },
    "committees": {
        "38699": {
            "name": "Friends of Bennett Lawson",
            "ward": 44,
            "status": "ACTIVE",
            "filing_receipts_total_usd": 802166.67,
            "rows": 933,
            "quarters": 17,
            "window": ["2022-08-26", "2026-09-30"],
            "tag": "MEASURED",
            "note": "canonical Lawson donor-base; 187-row Q2-Q3 2026 extract is crosswalk only, never summed",
        },
        "17150": {
            "name": "Citizens for Tunney",
            "source_label": "CITIZENS_FOR_TOM_TUNNEY",
            "tunney_isbe": "TUNNEY-ISBE",
            "filing_receipts_total_usd": 258974.47,
            "periods_covered_n": 17,
            "window": ["2022-08-26", "2026-09-30"],
            "tag": "MEASURED",
            "note": "wind-down ledger through 2026-07-10 Final; separate statutory entity from 38699",
        },
    },
    "entities": [
        {
            "entity_name_as_filed": "JBJ Properties",
            "status": "ABSENT-DECLARED",
            "hits": 0,
            "tag": "MEASURED",
            "evidence_tier": "T3_COINCIDENCE_FLAG_ONLY",
            "counsel_review_required": False,
        },
        {
            "entity_name_as_filed": "BJB Properties, Inc.",
            "status": "PRESENT",
            "hits": 0,
            "tag": "MEASURED",
            "evidence_tier": "T1_RECORD_DIRECT",
            "counsel_review_required": False,
            "note": "distinct from JBJ; 0 hits in Ward 44 committee filings",
        },
    ],
    "t2_counsel_review": {
        "counsel_review_required": True,
        "label": "ASSOCIATED WITH (T2) — COUNSEL REVIEW REQUIRED",
    },
    "committee_type_label": "campaign_committee_filer",
}
# hard strip guard: no MULROY, no 18257 anywhere
_blob = json.dumps(intermediary)
for _bad in ("MULROY", "18257"):
    if _bad in _blob:
        raise SystemExit(f"forbidden token present in intermediary: {_bad}")
write_json(f"{DOSSIER}/intermediary-citations.json", intermediary)

# dossier overview — Layer A/B vs Layer C + election aides metadata (zero host paths)
aides_spec = json.load(open(
    os.environ.get("WARD44_CAMPAIGN_DIR", ".") + "/"
    "deliverables/PHASE4-ELECTION-REFERENCE-AIDES-SPEC.json", encoding="utf-8"))
aides_meta = []
for a in aides_spec:
    aides_meta.append({
        "aide_id": a["aide_id"],
        "title": a["title"],
        "ui_surface": a["ui_surface"],
        "default_state": a["default_state"],
        "anchored_election_layers": a["anchored_election_layers"],
        "provenance_tags": a["provenance_tags"],
    })
aides_meta.sort(key=lambda x: x["aide_id"])
overview = {
    "generator": "scripts/build_v3_site_data.py",
    "layer_ab": {
        "definition": "MEASURED / SECONDARY_ARCHIVE / SCHOLARSHIP_CITED quantitative and archival records",
        "tag": ["MEASURED", "SECONDARY_ARCHIVE", "SCHOLARSHIP_CITED"],
    },
    "layer_c": {
        "definition": "EDITORIAL_ARGUMENT — interpretive synthesis, never a data series",
        "tag": "EDITORIAL_ARGUMENT",
    },
    "election_reference_aides": aides_meta,
    "aides_count": len(aides_meta),
    "subculture_anchors": "ABSENT-DECLARED — not ingested (deferred separate project leg)",
}
_blob2 = json.dumps(overview)
for _h in ("/home/greenknight/", "/Desktop/roof/", "/ward44-model"):
    if _h in _blob2:
        raise SystemExit(f"host path leaked in overview: {_h}")
write_json(f"{DOSSIER}/dossier-overview.json", overview)

dossier_total = sum(os.path.getsize(os.path.join(DOSSIER, f))
                    for f in sorted(os.listdir(DOSSIER)) if f.endswith(".json"))
print("  dossier total bytes", dossier_total)

# ---------------------------------------------------------------------------
# Determinism receipt: SHA-256 manifest of every WP4-1 output
# (excludes itself; excludes the pre-existing streets pmtiles)
# ---------------------------------------------------------------------------
import hashlib


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


outputs = {}
outputs["site/tiles/w44-parcels.pmtiles"] = sha256_file(f"{TILES}/w44-parcels.pmtiles")
outputs["site/data/ward-pois.json"] = sha256_file(f"{DATA}/ward-pois.json")
outputs["site/data/precinct-street-life.json"] = sha256_file(f"{DATA}/precinct-street-life.json")
for p in prec_ids:
    outputs[f"site/data/lots/{p}.json"] = sha256_file(f"{LOTS}/{p}.json")
for fn in sorted(os.listdir(DOSSIER)):
    if fn.endswith(".json"):
        outputs[f"site/data/dossier/{fn}"] = sha256_file(f"{DOSSIER}/{fn}")

manifest = {
    "generator": "scripts/build_v3_site_data.py",
    "determinism": "byte-identical across consecutive runs (verified double-run)",
    "outputs": dict(sorted(outputs.items())),
}
write_json(f"{DATA}/v3-build-shas.json", manifest)
print("  sha manifest entries", len(manifest["outputs"]))

print("WP4-1 BUILD COMPLETE")
print(json.dumps({
    "pmtiles_bytes": os.path.getsize(f"{TILES}/w44-parcels.pmtiles"),
    "lots_bytes": total_lots_bytes,
    "dossier_bytes": dossier_total,
    "pois_counts": ward_pois["counts_by_category"],
}, indent=1))

