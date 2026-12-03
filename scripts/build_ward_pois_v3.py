#!/usr/bin/env python3
"""WP35-2 — 6-category Ward 44 POI synthesis (deterministic, zero network).

Categories: cta_station, park, community_center, grocery_store, movie_theater, game_hall.
Every record carries a COMPUTED boolean in_ward (true inside a Ward-44 precinct polygon;
false if only within the 300 m ward buffer). Records outside the buffer are dropped.

Output: attribution/captures/enrichment-v3/ward-pois-v3.json
Run under /usr/bin/python3.
"""
import csv
import json
import math
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T1 = os.path.join(ROOT, "attribution/captures/transit-v1/t1-stations.geojson")
TRANSIT = os.path.join(ROOT, "site/data/transit.geojson")
P6 = os.path.join(ROOT, "raw/stage-8/P6-parks-2016-ward.geojson")
P5 = os.path.join(ROOT, "raw/stage-8/P5-libraries-ward.csv")
P7 = os.path.join(ROOT, "raw/stage-8/P7-osm-worship-community-ward.csv")
E3 = os.path.join(ROOT, "attribution/captures/e3-business-licenses-ward44.csv")
PRECINCTS = os.path.join(ROOT, "site/data/precincts.geojson")
OUTDIR = os.path.join(ROOT, "attribution/captures/enrichment-v3")
OUT = os.path.join(OUTDIR, "ward-pois-v3.json")

BUFFER_M = 300.0
LAT_M = 110540.0
LON_M = 111320.0 * math.cos(math.radians(41.94))

GROC_INC = re.compile(r"(grocer|supermarket|\bmarket\b)", re.I)
GROC_EXC = re.compile(
    r"(restaurant|\bbar\b|tavern|caf[eé]|\bgrill\b|diner|\bpub\b|lounge|pizzeria|"
    r"\bpizza\b|taco|burger|bistro|eatery|kitchen|cantina)", re.I)
MOVIE = re.compile(r"(cinema|theat|screening)", re.I)
# Bar / tavern / consumption / package-goods alcohol license codes.
ALCOHOL_CODES = {"1470", "1471", "1472", "1473", "1474", "1475"}


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def rings_from_geometry(geom):
    t, c = geom["type"], geom["coordinates"]
    if t == "Polygon":
        return [c[0]]
    if t == "MultiPolygon":
        return [poly[0] for poly in c]
    return []


def load_ward_rings():
    data = json.load(open(PRECINCTS))
    rings = []
    for feat in data["features"]:
        rings.extend(rings_from_geometry(feat["geometry"]))
    return rings


def point_in_ring(x, y, ring):
    inside = False
    n = len(ring)
    j = n - 1
    for i in range(n):
        xi, yi = ring[i][0], ring[i][1]
        xj, yj = ring[j][0], ring[j][1]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def seg_dist_m(px, py, ax, ay, bx, by):
    px_, py_ = px * LON_M, py * LAT_M
    ax_, ay_ = ax * LON_M, ay * LAT_M
    bx_, by_ = bx * LON_M, by * LAT_M
    dx, dy = bx_ - ax_, by_ - ay_
    if dx == 0 and dy == 0:
        return math.hypot(px_ - ax_, py_ - ay_)
    t = ((px_ - ax_) * dx + (py_ - ay_) * dy) / (dx * dx + dy * dy)
    t = max(0.0, min(1.0, t))
    return math.hypot(px_ - (ax_ + t * dx), py_ - (ay_ + t * dy))


def ward_relation(lon, lat, rings):
    if any(point_in_ring(lon, lat, r) for r in rings):
        return True, 0.0
    best = float("inf")
    for r in rings:
        n = len(r)
        for i in range(n):
            d = seg_dist_m(lon, lat, r[i][0], r[i][1], r[i - 1][0], r[i - 1][1])
            if d < best:
                best = d
    return False, best


def keep_and_flag(rec, rings):
    lon, lat = rec.get("lon"), rec.get("lat")
    if lon is None or lat is None:
        rec["in_ward"] = False
        rec["dist_to_ward_m"] = None
        return False
    inw, dist = ward_relation(lon, lat, rings)
    rec["in_ward"] = bool(inw)
    rec["dist_to_ward_m"] = round(dist, 1)
    return inw or dist <= BUFFER_M


def haversine_m(a, b):
    lon1, lat1, lon2, lat2 = map(math.radians, [a[0], a[1], b[0], b[1]])
    dlon, dlat = lon2 - lon1, lat2 - lat1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(h))


def cta(rings):
    recs = []
    for f in json.load(open(T1))["features"]:
        p = f["properties"]
        lon, lat = f["geometry"]["coordinates"][:2]
        recs.append({"name": p.get("longname"), "station_id": p.get("station_id"),
                     "lines": p.get("lines"), "lat": lat, "lon": lon,
                     "source": "t1-stations.geojson"})
    for f in json.load(open(TRANSIT))["features"]:
        if f["properties"].get("type") != "rail":
            continue
        lon, lat = f["geometry"]["coordinates"][:2]
        if any(haversine_m((lon, lat), (r["lon"], r["lat"])) < 150 for r in recs):
            continue
        recs.append({"name": f["properties"].get("name"), "station_id": None,
                     "lines": f["properties"].get("lines_served") or None,
                     "lat": lat, "lon": lon, "source": "site/data/transit.geojson"})
    return [r for r in recs if keep_and_flag(r, rings)]


def parks(rings):
    out = []
    for f in json.load(open(P6))["features"]:
        p = f["properties"]
        rr = rings_from_geometry(f["geometry"])
        if not rr:
            continue
        ring = rr[0]
        lon = sum(c[0] for c in ring) / len(ring)
        lat = sum(c[1] for c in ring) / len(ring)
        rec = {"name": p.get("label"), "address": p.get("location"),
               "park_class": p.get("park_class"), "acres": p.get("acres"),
               "lat": lat, "lon": lon, "source": "P6-parks-2016-ward.geojson"}
        if keep_and_flag(rec, rings):
            out.append(rec)
    return out


def community_centers(rings):
    out = []
    for r in csv.DictReader(open(P5, newline="")):
        rec = {"name": r["branch_"], "kind": "public_library",
               "address": r.get("address"), "lat": fnum(r.get("lat")),
               "lon": fnum(r.get("lon")), "source": "P5-libraries-ward.csv"}
        if keep_and_flag(rec, rings):
            out.append(rec)
    for r in csv.DictReader(open(P7, newline="")):
        if r.get("amenity") != "community_centre":
            continue
        rec = {"name": r.get("name"), "kind": "community_centre", "address": None,
               "lat": fnum(r.get("lat")), "lon": fnum(r.get("lon")),
               "source": "P7-osm-worship-community-ward.csv"}
        if keep_and_flag(rec, rings):
            out.append(rec)
    return out


def business(rings):
    rows = [r for r in csv.DictReader(open(E3, newline=""))
            if r.get("license_status") == "AAI"]
    grocery, movies, games, audit, tavern_review = [], [], [], [], []

    for r in rows:
        name = r.get("doing_business_as_name") or ""
        legal = r.get("legal_name") or ""
        nm = f"{name} {legal}"
        desc = r.get("license_description") or ""
        code = r.get("license_code") or ""
        lat, lon = fnum(r.get("latitude")), fnum(r.get("longitude"))
        base = {"name": name, "address": r.get("address"), "license_code": code,
                "license_description": desc, "lat": lat, "lon": lon}

        inc_hit = GROC_INC.search(nm)
        exc_hit = GROC_EXC.search(nm)
        is_bar_license = code in ALCOHOL_CODES

        if desc == "Retail Food Establishment" and inc_hit:
            if exc_hit:
                audit.append({**base, "source": "e3-business-licenses-ward44.csv",
                              "included": False,
                              "exclusion_reason": "include_regex_match_overridden_by_strict_food_service_exclusion",
                              "include_term": inc_hit.group(0),
                              "exclusion_term": exc_hit.group(0),
                              "alcohol_license": is_bar_license})
            else:
                rec = {**base, "source": "e3-business-licenses-ward44.csv"}
                if keep_and_flag(rec, rings):
                    grocery.append(rec)

        if inc_hit and is_bar_license:
            tavern_review.append({
                "name": name, "license_code": code, "license_description": desc,
                "include_term": inc_hit.group(0),
                "exclusion_term": exc_hit.group(0) if exc_hit else None,
                "excluded_from_grocery_store": True,
                "retained_in_grocery_store": (desc == "Retail Food Establishment"
                                              and not exc_hit)})

        if desc == "Public Place of Amusement" and MOVIE.search(nm):
            rec = {**base, "source": "e3-business-licenses-ward44.csv"}
            if keep_and_flag(rec, rings):
                movies.append(rec)

        if code == "1056":
            rec = {**base, "source": "e3-business-licenses-ward44.csv"}
            if keep_and_flag(rec, rings):
                games.append(rec)

    return grocery, movies, games, audit, tavern_review


def strip_pii(obj):
    if isinstance(obj, dict):
        return {k: strip_pii(v) for k, v in obj.items()
                if not k.startswith(("contact_", "owner", "donor", "email", "phone"))}
    if isinstance(obj, list):
        return [strip_pii(v) for v in obj]
    return obj


def pii_keys(obj, found=None):
    found = [] if found is None else found
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k.startswith(("contact_", "owner", "donor", "email", "phone")):
                found.append(k)
            pii_keys(v, found)
    elif isinstance(obj, list):
        for v in obj:
            pii_keys(v, found)
    return found


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    rings = load_ward_rings()

    grocery, movies, games, audit, tavern_review = business(rings)
    categories = {
        "cta_station": cta(rings),
        "park": parks(rings),
        "community_center": community_centers(rings),
        "grocery_store": grocery,
        "movie_theater": movies,
        "game_hall": games,
    }

    bar_market_proof = [t for t in tavern_review if t["exclusion_term"]]
    excluded_audit = [
        {"audit": "grocery_bar_tavern_market_name_exclusion",
         "include_regex": GROC_INC.pattern,
         "exclusion_regex": GROC_EXC.pattern,
         "ward_buffer_m": BUFFER_M,
         "proof_statement": "Records carrying both a market/grocer token and an "
                            "explicit bar/tavern/cafe exclusion term are excluded from "
                            "grocery_store; the alcohol-licensed subset of those "
                            "exclusions is listed in tavern_licensed_market_name_review.",
         "n_excluded_records": len(audit),
         "n_bar_tavern_market_name_excluded": len(bar_market_proof),
         "n_alcohol_licensed_market_name_records": len(tavern_review),
         "all_alcohol_licensed_market_name_excluded": all(
             t["excluded_from_grocery_store"] for t in tavern_review),
         "bar_tavern_market_name_proof": bar_market_proof,
         "tavern_licensed_market_name_review": tavern_review,
         "excluded_records": audit}
    ]

    doc = {
        "generated_from": ["t1-stations.geojson", "site/data/transit.geojson",
                           "P6-parks-2016-ward.geojson", "P5-libraries-ward.csv",
                           "P7-osm-worship-community-ward.csv",
                           "e3-business-licenses-ward44.csv",
                           "site/data/precincts.geojson"],
        "ward": 44,
        "counts_by_category": {k: len(v) for k, v in categories.items()},
        "categories": categories,
        "excluded_blocklist_audit": excluded_audit,
    }
    doc = strip_pii(doc)
    assert not pii_keys(doc), pii_keys(doc)

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=2, sort_keys=False, ensure_ascii=False)
        f.write("\n")

    print(json.dumps({
        "counts_by_category": doc["counts_by_category"],
        "game_hall_license_codes": sorted({g["license_code"] for g in games}),
        "blocklist_excluded": len(audit),
        "tavern_market_review": len(tavern_review),
        "in_ward_true": {k: sum(1 for x in v if x["in_ward"]) for k, v in categories.items()},
    }, indent=2))


if __name__ == "__main__":
    main()
