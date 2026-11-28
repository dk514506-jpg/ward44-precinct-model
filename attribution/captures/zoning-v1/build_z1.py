import argparse
import csv
import json
import math
import warnings
from collections import Counter, defaultdict
from pathlib import Path

warnings.filterwarnings("ignore")
from pyproj import Transformer
from shapely.geometry import shape
from shapely.ops import transform as shp_transform
from shapely.strtree import STRtree

ROOT = Path("/home/greenknight/ward44-model")
STAGE = ROOT / "attribution/captures/zoning-v1"
TX = Transformer.from_crs("EPSG:4326", "EPSG:6454", always_xy=True).transform
REPO = lambda g: shp_transform(TX, g)


def load(path):
    with open(path) as fh:
        return json.load(fh)


def write_json(path, obj):
    path.write_text(json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n")


def write_csv(path, header, rows):
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    m4 = load(ROOT / "verified/stage-1/M4-ward44-boundary.geojson")
    ward = REPO(shape(m4["features"][0]["geometry"]))
    ward_area = ward.area

    source = load(STAGE / "bulk/zoning-expanded-002.geojson")
    axis = {}
    with open(ROOT / "attribution/analysis/n2-corridor/n2-corridor-axis.csv") as fh:
        for line in fh:
            if line.startswith("#") or line.startswith("pin10,"):
                continue
            pin, cls, street, addr = line.rstrip("\n").split(",")
            axis[pin] = {"class": cls, "street": street, "address": addr}
    n4 = {}
    for f in load(ROOT / "attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson")["features"]:
        n4[str(f["properties"]["pin10"])] = REPO(shape(f["geometry"]))

    seen = {}
    duplicates = 0
    for f in source["features"]:
        p = f["properties"]
        oid = str(p.get("objectid"))
        if oid in seen or not f.get("geometry"):
            duplicates += 1
            continue
        seen[oid] = f
    recs = []
    for oid, f in seen.items():
        g = REPO(shape(f["geometry"]))
        if not ward.intersects(g):
            continue
        c = ward.intersection(g)
        p = f["properties"]
        recs.append({
            "objectid": int(oid), "zone_class": p.get("zone_class") or "UNCLASSIFIED",
            "zone_type": p.get("zone_type"), "pd_prefix": p.get("pd_prefix"),
            "pd_num": p.get("pd_num"), "edit_date": p.get("edit_date"),
            "create_dat": p.get("create_dat"), "ordinance": p.get("ordinance"),
            "case_numbe": p.get("case_numbe"), "geom": c,
            "area_m2": c.area,
        })
    recs.sort(key=lambda r: r["objectid"])
    polys = [r["geom"] for r in recs]

    claimed = None
    overlap_area = 0.0
    for r in recs:
        if claimed is None:
            r["exclusive"] = r["geom"]
            claimed = r["geom"]
        else:
            r["exclusive"] = r["geom"].difference(claimed)
            overlap_area += (r["area_m2"] - r["exclusive"].area)
            claimed = claimed.union(r["geom"])
    zoned_area = claimed.area if claimed is not None else 0.0
    unzoned_area = ward_area - zoned_area

    tree = STRtree(polys)
    assign = {}
    pin_detail = {}
    ambiguous = 0
    unzoned_pins = 0
    overlap_pins = 0
    for pin in sorted(axis):
        parcel = n4[pin]
        idx = [int(i) for i in tree.query(parcel)]
        ov = [(parcel.intersection(polys[i]).area, i) for i in idx]
        ov = [x for x in ov if x[0] > 1e-9]
        if not ov:
            assign[pin] = "UNZONED-NO-POLYGON"
            pin_detail[pin] = (None, 0.0, 0, 0.0)
            unzoned_pins += 1
            continue
        ov.sort(reverse=True, key=lambda x: x[0])
        top, top_i = ov[0]
        second = ov[1][0] if len(ov) > 1 else 0.0
        cover = sum(a for a, _ in ov)
        if cover > parcel.area * (1 + 1e-9):
            overlap_pins += 1
        share = top / parcel.area
        if share > 0.5 and (top - second) > 1e-7 * parcel.area:
            assign[pin] = recs[top_i]["zone_class"]
            pin_detail[pin] = (recs[top_i]["objectid"], top, len(ov), share)
        else:
            assign[pin] = "AMBIGUOUS-SLIVER"
            pin_detail[pin] = (recs[top_i]["objectid"], top, len(ov), share)
            ambiguous += 1

    poly_pin = Counter()
    for pin, cls in assign.items():
        if cls in ("UNZONED-NO-POLYGON", "AMBIGUOUS-SLIVER"):
            continue
        oid = pin_detail[pin][0]
        poly_pin[oid] += 1

    classes = sorted(set([r["zone_class"] for r in recs] + list(set(assign.values()))))
    exclusive_by_class = defaultdict(float)
    poly_by_class = Counter()
    for r in recs:
        exclusive_by_class[r["zone_class"]] += r["exclusive"].area
        poly_by_class[r["zone_class"]] += 1
    exclusive_by_class["UNZONED-NO-POLYGON"] = unzoned_area
    pin_by_class = Counter(assign.values())

    area_shares = {c: exclusive_by_class.get(c, 0.0) / ward_area * 100 for c in classes}
    pin_shares = {c: pin_by_class.get(c, 0) / len(axis) * 100 for c in classes}
    area_r = {c: round(v, 6) for c, v in area_shares.items()}
    pin_r = {c: round(v, 6) for c, v in pin_shares.items()}
    adj = round(100.0 - sum(area_r.values()), 6)
    biggest = max(area_r, key=area_r.get)
    area_r[biggest] = round(area_r[biggest] + adj, 6)
    adjp = round(100.0 - sum(pin_r.values()), 6)
    pin_biggest = max(pin_r, key=pin_r.get)
    pin_r[pin_biggest] = round(pin_r[pin_biggest] + adjp, 6)

    census = []
    for c in classes:
        census.append([c, poly_by_class.get(c, 0), f"{exclusive_by_class.get(c,0.0):.6f}",
                       f"{area_r[c]:.6f}", pin_by_class.get(c, 0), f"{pin_r[c]:.6f}"])

    features = []
    for r in recs:
        oid = r["objectid"]
        n = poly_pin.get(oid, 0)
        p = {"objectid": oid, "zone_class": r["zone_class"], "zone_type": r["zone_type"],
             "pd_prefix": r["pd_prefix"], "pd_num": r["pd_num"], "edit_date": r["edit_date"],
             "create_dat": r["create_dat"], "ordinance": r["ordinance"],
             "case_numbe": r["case_numbe"], "area_m2": round(r["area_m2"], 6),
             "area_share_pct": round(r["area_m2"] / ward_area * 100, 6),
             "pin_count": n, "pin_share_pct": round(n / len(axis) * 100, 6)}
        features.append({"type": "Feature", "geometry": r["geom"].__geo_interface__,
                         "properties": p})
    write_json(out / "z1-zoning-ward44.geojson", {
        "type": "FeatureCollection",
        "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}},
        "features": features})

    write_csv(out / "z1-district-census.csv",
              ["zone_class", "polygon_count", "inward_area_m2", "area_share_pct", "pin_count", "pin_share_pct"],
              census)

    pd_rows = []
    for pin in sorted(axis):
        cls = assign[pin]
        if not (cls.startswith("PD ") or cls.startswith("PD-") or cls.startswith("PD")):
            continue
        oid, top, npolys, share = pin_detail[pin]
        rec = next(r for r in recs if r["objectid"] == oid)
        pd_rows.append([pin, axis[pin]["class"], cls, rec["pd_num"] or "", rec["pd_prefix"] or "",
                        f"{top:.6f}", f"{share:.6f}", "PARTIAL" if npolys > 1 else "WHOLE", oid])
    write_csv(out / "z1-pd-parcels.csv",
              ["pin10", "corridor_class", "zone_class", "pd_num", "pd_prefix",
               "containment_m2", "containment_share", "partial_parcel", "objectid"], pd_rows)

    diag = {
        "ward_area_m2": ward_area, "source_features": len(source["features"]),
        "duplicate_rows_skipped": duplicates, "intersecting_polygons": len(recs),
        "outside_m4": len(seen) - len(recs), "sum_clipped_area_m2": sum(r["area_m2"] for r in recs),
        "overlap_area_m2": overlap_area, "zoned_union_area_m2": zoned_area,
        "unzoned_gap_area_m2": unzoned_area, "axis_pins": len(axis),
        "ambiguous_slivers": ambiguous, "unzoned_pins": unzoned_pins,
        "overlap_affected_pins": overlap_pins, "pd_pins": len(pd_rows),
        "pd_partial_pins": sum(1 for r in pd_rows if r[7] == "PARTIAL"),
        "area_share_sum": sum(area_r.values()), "pin_share_sum": sum(pin_r.values()),
        "class_counts": dict(Counter(assign.values())),
    }
    (out / "z1-diagnostics.json").write_text(json.dumps(diag, indent=2, sort_keys=True) + "\n")
    print(json.dumps(diag, indent=2, sort_keys=True))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(STAGE))
    main(Path(ap.parse_args().out))
