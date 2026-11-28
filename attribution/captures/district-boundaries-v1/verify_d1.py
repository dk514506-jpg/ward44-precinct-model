import csv
import json
import os

STAGE = os.path.dirname(os.path.abspath(__file__))
AXIS = "/home/greenknight/ward44-model/attribution/analysis/n2-corridor/n2-corridor-axis.csv"


def rows(path):
    with open(os.path.join(STAGE, path), encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def main():
    checks = []
    def chk(name, cond, detail):
        checks.append((name, "PASS" if cond else "FAIL", detail))

    parcels = rows("d1-district-parcels.csv")
    census = rows("d1-district-census.csv")
    cross = rows("d1-tif-crosscheck.csv")

    axis = set()
    with open(AXIS, encoding="utf-8") as fh:
        lines = [line for line in fh if not line.startswith("#") and line.strip()]
    for line in lines[1:]:
        axis.add(line.split(",")[0])
    chk("parcel row count == axis pin count", len(parcels) == len(axis) == 5133,
        "parcels=%d axis=%d" % (len(parcels), len(axis)))
    chk("pin set identical to axis", {r["pin10"] for r in parcels} == axis, "")
    chk("no duplicate pins", len({r["pin10"] for r in parcels}) == len(parcels), "")

    for layer, col, stat in [("SSA", "ssa_", "ssa_join_status"), ("TIF", "tif_", "tif_join_status")]:
        maj = sum(1 for r in parcels if r[col + "majority"])
        amb = sum(1 for r in parcels if r[stat] == "AMBIGUOUS-SLIVER")
        none = sum(1 for r in parcels if r[stat] == "NO-DISTRICT")
        chk("%s partition reconciles" % layer, maj + amb + none == len(parcels),
            "majority=%d ambiguous=%d none=%d total=%d" % (maj, amb, none, len(parcels)))
        csv_maj = sum(1 for r in parcels if r[col + "majority"])
        cen_maj = sum(int(r["parcel_count_majority"]) for r in census if r["layer"] == layer)
        chk("%s majority census reconciles" % layer, csv_maj == cen_maj,
            "csv=%d census=%d" % (csv_maj, cen_maj))
        member_csv = {}
        for r in parcels:
            for d in filter(None, r[col + "membership"].split(";")):
                member_csv[d] = member_csv.get(d, 0) + 1
        member_cen = {r["district_id"]: int(r["parcel_count_member"]) for r in census if r["layer"] == layer}
        chk("%s member census reconciles per district" % layer, member_csv == member_cen,
            "csv=%s census=%s" % (sorted(member_csv.items()), sorted(member_cen.items())))

    total_maj = sum(int(r["parcel_count_majority"]) for r in census if r["layer"] == "ALL")
    layer_maj = sum(int(r["parcel_count_majority"]) for r in census if r["layer"] in ("SSA", "TIF"))
    chk("overall majority total reconciles", total_maj == layer_maj,
        "total=%d layers=%d" % (total_maj, layer_maj))
    total_mem = sum(int(r["parcel_count_member"]) for r in census if r["layer"] == "ALL")
    layer_mem = sum(int(r["parcel_count_member"]) for r in census if r["layer"] in ("SSA", "TIF"))
    chk("overall member total reconciles", total_mem == layer_mem,
        "total=%d layers=%d" % (total_mem, layer_mem))

    for fn, layer, ids in [("d1-ssa-ward44.geojson", "SSA", {"SSA# 8", "SSA#17-2025", "SSA#18", "SSA#23", "SSA#27"}),
                           ("d1-tif-ward44.geojson", "TIF", {"T-180"})]:
        g = json.load(open(os.path.join(STAGE, fn), encoding="utf-8"))
        gid = {f["properties"]["d1_district_id"] for f in g["features"]}
        chk("%s geojson feature set" % layer, gid == ids and len(g["features"]) == len(ids),
            "features=%d ids=%s" % (len(g["features"]), sorted(gid)))
        chk("%s geojson no duplicate id" % layer, len(gid) == len(g["features"]), "")
        for f in g["features"]:
            p = f["properties"]
            c = next(r for r in census if r["layer"] == layer and r["district_id"] == p["d1_district_id"])
            chk("%s %s embedded counts" % (layer, p["d1_district_id"]),
                int(p["d1_parcel_count_majority"]) == int(c["parcel_count_majority"]) and
                int(p["d1_parcel_count_member"]) == int(c["parcel_count_member"]), "")

    dirs = {}
    for r in cross:
        dirs[r["direction"]] = dirs.get(r["direction"], 0) + 1
    diag = json.load(open(os.path.join(STAGE, "d1-diagnostics.json"), encoding="utf-8"))
    chk("crosscheck matched reconciles", dirs.get("MATCHED", 0) == diag["crosscheck_matched"], "")
    chk("crosscheck pdf_only reconciles", dirs.get("PDF_ONLY", 0) == diag["crosscheck_pdf_only"], "")
    chk("crosscheck polygon_only reconciles", dirs.get("POLYGON_ONLY", 0) == diag["crosscheck_polygon_only"], "")
    chk("crosscheck delta never absorbed (pdf empty, polygon>0)", diag["pdf_pin_count"] == 0 and diag["polygon_tif_pin_count"] > 0,
        "pdf=%d polygon=%d" % (diag["pdf_pin_count"], diag["polygon_tif_pin_count"]))

    failed = [c for c in checks if c[1] == "FAIL"]
    for n, s, d in checks:
        print("%-4s %-48s %s" % (s, n, d))
    print("CHECKS=%d PASS=%d FAIL=%d" % (len(checks), len(checks) - len(failed), len(failed)))
    assert not failed, "verification FAIL"


if __name__ == "__main__":
    main()
