import csv
import json
import os

from pyproj import Transformer
from shapely.geometry import shape
from shapely.ops import transform as shp_transform

STAGE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/greenknight/ward44-model"

M4 = os.path.join(ROOT, "verified/stage-1/M4-ward44-boundary.geojson")
AXIS = os.path.join(ROOT, "attribution/analysis/n2-corridor/n2-corridor-axis.csv")
N4 = os.path.join(ROOT, "attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson")
PDF_PINS = os.path.join(ROOT, "attribution/captures/tif-pdfs-pins.csv")

SSA_BULK = os.path.join(STAGE, "bulk/ssa-ward-bbox-source.geojson")
TIF_BULK = os.path.join(STAGE, "bulk/tif-ward-bbox-source.geojson")

TO_M = Transformer.from_crs("urn:ogc:def:crs:OGC:1.3:CRS84", "EPSG:6454", always_xy=True).transform


def f6(x):
    return format(float(x), ".6f")


def load_m4():
    g = json.load(open(M4, encoding="utf-8"))
    geo = shape(g["features"][0]["geometry"])
    return shp_transform(TO_M, geo)


def load_axis():
    pins = []
    with open(AXIS, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or not line.strip():
                continue
            pins.append(line.rstrip("\n"))
    reader = csv.DictReader(pins)
    out = []
    for r in reader:
        out.append({"pin10": r["pin10"], "class": r["class"], "street": r["street"], "address": r["address"]})
    return out


def load_n4():
    out = {}
    g = json.load(open(N4, encoding="utf-8"))
    for feat in g["features"]:
        p = feat["properties"]
        out[p["pin10"]] = shp_transform(TO_M, shape(feat["geometry"]))
    return out


def load_districts(bulk_path, m4, id_key):
    g = json.load(open(bulk_path, encoding="utf-8"))
    ds = []
    for feat in g["features"]:
        props = dict(feat["properties"])
        geo = shp_transform(TO_M, shape(feat["geometry"]))
        inward = geo.intersection(m4)
        if not inward.is_empty:
            ds.append({"id": str(props[id_key]), "props": props, "geo": geo,
                       "inward": inward, "area_m2": inward.area})
    ds.sort(key=lambda d: (d["id"], str(d["props"].get("objectid", ""))))
    return ds


def memberships(parcel, districts):
    rows = []
    parcel_area = parcel.area
    for d in districts:
        inter = parcel.intersection(d["geo"])
        if inter.is_empty or inter.area <= 0:
            continue
        share = inter.area / parcel_area if parcel_area else 0.0
        rows.append({"id": d["id"], "area": inter.area, "share": share})
    rows.sort(key=lambda r: (-r["share"], r["id"]))
    majority = None
    if rows and rows[0]["share"] > 0.5:
        majority = rows[0]["id"]
    status = "NO-DISTRICT"
    if rows:
        status = "MAJORITY" if majority is not None else "AMBIGUOUS-SLIVER"
    return rows, majority, status


def write_geojson(path, districts, layer, majority_counts, member_counts):
    feats = []
    for d in districts:
        props = dict(d["props"])
        props["d1_district_id"] = d["id"]
        props["d1_layer"] = layer
        props["d1_inward_area_m2"] = f6(d["area_m2"])
        props["d1_parcel_count_majority"] = majority_counts.get(d["id"], 0)
        props["d1_parcel_count_member"] = member_counts.get(d["id"], 0)
        if layer == "SSA":
            props["d1_ssa_number"] = d["id"]
            props["d1_ssa_name"] = d["props"].get("name", "")
            props["d1_levy_rate_year"] = "NOT-PUBLISHED-IN-LAYER"
        else:
            props["d1_tif_name"] = d["props"].get("name", "")
            props["d1_tif_ref"] = d["id"]
            ap = str(d["props"].get("approval_d") or "")
            props["d1_designation_year"] = ap[:4] if len(ap) >= 4 else "NOT-PUBLISHED-IN-LAYER"
            props["d1_expiration"] = str(d["props"].get("expiration") or "NOT-PUBLISHED-IN-LAYER")
        feats.append({"type": "Feature", "geometry": json.loads(json.dumps(shape_geojson(d["geo"]))),
                      "properties": props})
    obj = {"type": "FeatureCollection", "name": "D1 %s districts intersecting ward 44" % layer,
           "features": feats}
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def shape_geojson(geom):
    return json.loads(json.dumps(geom.__geo_interface__))


def main():
    m4 = load_m4()
    axis = load_axis()
    n4 = load_n4()
    covered = [p for p in axis if p["pin10"] in n4]
    assert len(covered) == len(axis), "uncovered axis pins: %d" % (len(axis) - len(covered))

    ssa = load_districts(SSA_BULK, m4, "ref_no")
    tif = load_districts(TIF_BULK, m4, "ref")

    rows = []
    ssa_majority, ssa_members = {}, {}
    tif_majority, tif_members = {}, {}
    ssa_ambig = tif_ambig = 0
    ssa_multi = tif_multi = 0
    ssa_none = tif_none = 0

    for p in axis:
        parcel = n4[p["pin10"]]
        srows, smaj, sstat = memberships(parcel, ssa)
        trows, tmaj, tstat = memberships(parcel, tif)
        ssa_ambig += sstat == "AMBIGUOUS-SLIVER"
        tif_ambig += tstat == "AMBIGUOUS-SLIVER"
        ssa_none += sstat == "NO-DISTRICT"
        tif_none += tstat == "NO-DISTRICT"
        ssa_multi += len(srows) > 1
        tif_multi += len(trows) > 1
        if smaj:
            ssa_majority[smaj] = ssa_majority.get(smaj, 0) + 1
        if tmaj:
            tif_majority[tmaj] = tif_majority.get(tmaj, 0) + 1
        for r in srows:
            ssa_members[r["id"]] = ssa_members.get(r["id"], 0) + 1
        for r in trows:
            tif_members[r["id"]] = tif_members.get(r["id"], 0) + 1
        rows.append({
            "pin10": p["pin10"], "corridor_class": p["class"], "street": p["street"], "address": p["address"],
            "parcel_area_m2": f6(parcel.area),
            "ssa_membership": ";".join(r["id"] for r in srows),
            "ssa_member_n": len(srows),
            "ssa_majority": smaj or "",
            "ssa_majority_share": f6(srows[0]["share"]) if smaj else "",
            "ssa_join_status": sstat,
            "tif_membership": ";".join(r["id"] for r in trows),
            "tif_member_n": len(trows),
            "tif_majority": tmaj or "",
            "tif_majority_share": f6(trows[0]["share"]) if tmaj else "",
            "tif_join_status": tstat,
            "multi_district": "MULTI" if (len(srows) > 1 or len(trows) > 1) else "SINGLE",
        })

    write_geojson(os.path.join(STAGE, "d1-ssa-ward44.geojson"), ssa, "SSA", ssa_majority, ssa_members)
    write_geojson(os.path.join(STAGE, "d1-tif-ward44.geojson"), tif, "TIF", tif_majority, tif_members)

    cols = ["pin10", "corridor_class", "street", "address", "parcel_area_m2",
            "ssa_membership", "ssa_member_n", "ssa_majority", "ssa_majority_share", "ssa_join_status",
            "tif_membership", "tif_member_n", "tif_majority", "tif_majority_share", "tif_join_status",
            "multi_district"]
    with open(os.path.join(STAGE, "d1-district-parcels.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    census = []
    for layer, ds, maj, mem in [("SSA", ssa, ssa_majority, ssa_members), ("TIF", tif, tif_majority, tif_members)]:
        for d in ds:
            census.append({"layer": layer, "district_id": d["id"], "district_name": d["props"].get("name", ""),
                           "inward_area_m2": f6(d["area_m2"]),
                           "parcel_count_majority": maj.get(d["id"], 0),
                           "parcel_count_member": mem.get(d["id"], 0)})
    census.append({"layer": "ALL", "district_id": "TOTAL", "district_name": "",
                   "inward_area_m2": "", "parcel_count_majority": sum(ssa_majority.values()) + sum(tif_majority.values()),
                   "parcel_count_member": sum(ssa_members.values()) + sum(tif_members.values())})
    with open(os.path.join(STAGE, "d1-district-census.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["layer", "district_id", "district_name", "inward_area_m2",
                                           "parcel_count_majority", "parcel_count_member"])
        w.writeheader()
        w.writerows(census)

    pdf = set()
    with open(PDF_PINS, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            v = (r.get("normalized_pin14") or "").strip()
            if v:
                pdf.add(v)
    poly = {r["pin10"] for r in rows if r["tif_membership"]}
    matched = sorted(pdf & poly)
    pdf_only = sorted(pdf - poly)
    poly_only = sorted(poly - pdf)
    with open(os.path.join(STAGE, "d1-tif-crosscheck.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["direction", "pin10", "corridor_class", "tif_membership", "note"])
        for p in matched:
            w.writerow(["MATCHED", p, "", "", "in both PDF-derived and polygon-derived sets"])
        for p in pdf_only:
            w.writerow(["PDF_ONLY", p, "", "", "PDF-derived pin absent from polygon-derived set"])
        for p in poly_only:
            r = next(x for x in rows if x["pin10"] == p)
            w.writerow(["POLYGON_ONLY", p, r["corridor_class"], r["tif_membership"],
                        "PDF-derived pin set is EMPTY (0 rows); delta reported, not absorbed"])

    diag = {
        "axis_pins": len(axis), "axis_pins_with_n4_geometry": len(covered),
        "ssa_districts_intersecting_ward": len(ssa), "tif_districts_intersecting_ward": len(tif),
        "ward_area_m2": f6(m4.area),
        "ssa_sum_inward_area_m2": f6(sum(d["area_m2"] for d in ssa)),
        "tif_sum_inward_area_m2": f6(sum(d["area_m2"] for d in tif)),
        "ssa_majority_assigned": sum(ssa_majority.values()), "tif_majority_assigned": sum(tif_majority.values()),
        "ssa_ambiguous_sliver": ssa_ambig, "tif_ambiguous_sliver": tif_ambig,
        "ssa_no_district": ssa_none, "tif_no_district": tif_none,
        "ssa_multi_district_pins": ssa_multi, "tif_multi_district_pins": tif_multi,
        "ssa_majority_by_district": dict(sorted(ssa_majority.items())),
        "ssa_member_by_district": dict(sorted(ssa_members.items())),
        "tif_majority_by_district": dict(sorted(tif_majority.items())),
        "tif_member_by_district": dict(sorted(tif_members.items())),
        "pdf_pin_count": len(pdf), "polygon_tif_pin_count": len(poly),
        "crosscheck_matched": len(matched), "crosscheck_pdf_only": len(pdf_only),
        "crosscheck_polygon_only": len(poly_only),
    }
    with open(os.path.join(STAGE, "d1-diagnostics.json"), "w", encoding="utf-8") as fh:
        json.dump(diag, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print(json.dumps(diag, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
