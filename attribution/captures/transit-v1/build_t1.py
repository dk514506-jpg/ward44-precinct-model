import csv, json, math, os
from collections import defaultdict

from pyproj import Transformer
from shapely.geometry import Point, shape
from shapely.strtree import STRtree
from shapely.ops import transform as shp_transform

STAGE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(STAGE, "..", "..", ".."))
TO6454 = Transformer.from_crs(4326, 6454, always_xy=True)
RADIUS_M = 3000.0


def to_m(geom):
    return shp_transform(lambda x, y, z=None: TO6454.transform(x, y), geom)


def jdump(path, obj):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, separators=(",", ":"), ensure_ascii=False)
        fh.write("\n")


def load_axis():
    path = os.path.join(ROOT, "attribution/analysis/n2-corridor/n2-corridor-axis.csv")
    rows = []
    with open(path, newline="", encoding="utf-8") as fh:
        r = csv.DictReader((line for i, line in enumerate(fh) if i != 0))
        for row in r:
            rows.append(row)
    return rows


def load_p1_rep_points():
    path = os.path.join(ROOT, "raw/stage-8/P1-parcels-2021-ward.geojson")
    fc = json.load(open(path, encoding="utf-8"))
    by_pin = defaultdict(list)
    for idx, feat in enumerate(fc["features"]):
        pin10 = str(feat["properties"]["pin10"])
        geom = to_m(shape(feat["geometry"]))
        by_pin[pin10].append((idx, geom))
    reps = {}
    for pin10, parts in by_pin.items():
        parts.sort(key=lambda t: (-t[1].area, t[0]))
        _, chosen = parts[0]
        p = chosen.representative_point()
        reps[pin10] = (p.x, p.y, len(parts))
    return reps, by_pin


def main():
    ward = shape(json.load(open(os.path.join(ROOT, "verified/stage-1/M4-ward44-boundary.geojson"),
                                encoding="utf-8"))["features"][0]["geometry"])
    ward_m = to_m(ward)

    axis = load_axis()
    axis_pins = [r["pin10"] for r in axis]
    reps, p1_by_pin = load_p1_rep_points()

    parcels_m = [g for parts in p1_by_pin.values() for _, g in parts]
    tree = STRtree(parcels_m)

    stations = json.load(open(os.path.join(STAGE, "bulk/stations-source.json"), encoding="utf-8"))
    lines = json.load(open(os.path.join(STAGE, "bulk/lines-source.json"), encoding="utf-8"))

    station_records = []
    for st in stations:
        lon, lat = st["the_geom"]["coordinates"]
        pt_m = Point(TO6454.transform(lon, lat))
        dist_m4 = pt_m.distance(ward_m)
        nearest_idx = tree.nearest(pt_m)
        dist_parcel = pt_m.distance(parcels_m[nearest_idx])
        nm = str(st.get("longname", ""))
        line_txt = str(st.get("lines", ""))
        brown = "brown" in line_txt.lower()
        sid = int(st["station_id"])
        station_records.append({
            "station_id": sid,
            "longname": nm,
            "lines": line_txt,
            "legend": str(st.get("legend", "")),
            "lon": lon,
            "lat": lat,
            "x": pt_m.x,
            "y": pt_m.y,
            "dist_m4_m": dist_m4,
            "dist_parcel_m": dist_parcel,
            "in_ward": dist_m4 == 0.0 or ward_m.covers(pt_m),
            "brown": brown,
        })
    station_records.sort(key=lambda r: r["station_id"])

    radius_set = [s for s in station_records if s["dist_parcel_m"] <= RADIUS_M]
    brown_set = [s for s in radius_set if s["brown"]]
    assert len(radius_set) > 0 and len(brown_set) > 0

    def nearest(recs, x, y):
        best = None
        for s in recs:
            d = math.hypot(x - s["x"], y - s["y"])
            key = (d, s["station_id"])
            if best is None or key < best[0]:
                best = (key, s, d)
        return best[1], best[2]

    out_rows = []
    band_counts = defaultdict(int)
    unknown = 0
    for row in axis:
        pin = row["pin10"]
        assert pin in reps, "missing P1 rep point for axis pin " + pin
        x, y, nparts = reps[pin]
        st, d = nearest(radius_set, x, y)
        bst, bd = nearest(brown_set, x, y)
        if d <= 400:
            band = "LE400"
        elif d <= 800:
            band = "400-800"
        elif d <= 1600:
            band = "800-1600"
        else:
            band = "GT1600"
        band_counts[band] += 1
        addr = row["address"]
        addr_flag = "ADDR-UNKNOWN" if addr == "UNKNOWN" else "ADDR-PRESENT"
        if addr == "UNKNOWN":
            unknown += 1
        out_rows.append({
            "pin10": pin,
            "class": row["class"],
            "street": row["street"],
            "address": addr,
            "addr_flag": addr_flag,
            "rep_point_lon": "%.10f" % TO6454.transform(x, y, direction="INVERSE")[0],
            "rep_point_lat": "%.10f" % TO6454.transform(x, y, direction="INVERSE")[1],
            "rep_x_6454_m": "%.6f" % x,
            "rep_y_6454_m": "%.6f" % y,
            "p1_parts": nparts,
            "nearest_station_id": st["station_id"],
            "nearest_station_name": st["longname"],
            "nearest_station_lines": st["lines"],
            "nearest_station_dist_m": "%.3f" % d,
            "nearest_brown_station_id": bst["station_id"],
            "nearest_brown_station_name": bst["longname"],
            "nearest_brown_dist_m": "%.3f" % bd,
            "band": band,
        })

    assert len(out_rows) == 5133, len(out_rows)
    assert sum(band_counts.values()) == 5133
    assert unknown == 10, unknown
    assert len(set(r["pin10"] for r in out_rows)) == 5133

    csv_path = os.path.join(STAGE, "t1-pin-station-distance.csv")
    header = [
        "# straight-line (not network walk) distance; metres; EPSG:6454; PIN point = largest-part P1 representative interior point",
        "# bands LE400 / 400-800 / 800-1600 / GT1600 are left-open right-closed at 400/800/1600; each PIN in exactly one band",
        "# radius set = CTA stations within 3000 m of any P1 ward parcel; Brown roster = source lines field contains 'Brown'",
        "# 10 ADDR-UNKNOWN pins flagged, not dropped; pre-2009 Brown Line expansion = OPEN; stations layer (not entrances) pinned in probe",
    ]
    fields = list(out_rows[0].keys())
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        for line in header:
            fh.write(line + "\n")
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        for r in out_rows:
            w.writerow(r)

    st_features = []
    for s in radius_set:
        st_features.append({
            "type": "Feature",
            "geometry": {"type": "Point", "coordinates": [s["lon"], s["lat"]]},
            "properties": {
                "station_id": s["station_id"],
                "longname": s["longname"],
                "lines": s["lines"],
                "legend": s["legend"],
                "in_ward": s["in_ward"],
                "dist_to_m4_m": round(s["dist_m4_m"], 3),
                "dist_to_nearest_parcel_m": round(s["dist_parcel_m"], 3),
                "brown_line": s["brown"],
                "x_6454_m": round(s["x"], 6),
                "y_6454_m": round(s["y"], 6),
            },
        })
    jdump(os.path.join(STAGE, "t1-stations.geojson"), {
        "type": "FeatureCollection",
        "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}},
        "features": st_features,
    })

    ln_features = []
    for feat in lines:
        geom = shape(feat["the_geom"])
        if not geom.intersects(ward):
            continue
        line_txt = str(feat.get("lines", ""))
        brown = "brown" in line_txt.lower()
        ln_features.append({
            "type": "Feature",
            "geometry": feat["the_geom"],
            "properties": {
                "lines": line_txt,
                "description": str(feat.get("description", "")),
                "type": str(feat.get("type", "")),
                "legend": str(feat.get("legend", "")),
                "shape_len": feat.get("shape_len"),
                "brown_line": brown,
                "t1_label": "Brown Line" if brown else line_txt,
            },
        })
    ln_features.sort(key=lambda f: (f["properties"]["description"], f["properties"]["lines"],
                                    f["properties"]["shape_len"]))
    jdump(os.path.join(STAGE, "t1-rail-lines.geojson"), {
        "type": "FeatureCollection",
        "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}},
        "features": ln_features,
    })

    print("axis_pins", len(out_rows))
    print("band_counts", dict(sorted(band_counts.items())))
    print("unknown", unknown)
    print("stations_source", len(station_records), "radius_set", len(radius_set), "brown_set", len(brown_set))
    print("radius_names", [s["longname"] for s in radius_set])
    print("brown_names", [s["longname"] for s in brown_set])
    print("line_features_intersecting", len(ln_features))
    print("named_dist_m4", {s["longname"]: round(s["dist_m4_m"], 1) for s in station_records
                            if s["longname"] in ("Diversey", "Sheridan", "Fullerton", "Wilson", "Lawrence",
                                                 "Addison-North Main", "Belmont-North Main", "Southport", "Wellington")})


if __name__ == "__main__":
    main()
