import csv
import json
import hashlib
import os
from collections import defaultdict

BASE = "/home/greenknight/ward44-model/attribution"
OUT = os.path.join(BASE, "analysis", "v2-vacant-land")
FROZEN = {
    "attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson": "2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2",
    "attribution/captures/parcel-geometry-v1/n4-taxpin-vs-physical.csv": "f4dc9147f288327bb0f08fc4ea42f8c327ae89a6fb6a6f03fd949b9d5f1c40ec",
    "attribution/captures/building-footprints-v1/b1-footprint-by-pin.csv": "8ab05abe7ae21a04d408aa3893fc4d4f7ed3b7c42e23c0b2db07a94aee7e2e84",
    "attribution/captures/building-footprints-v1/b1-footprints-ward44.geojson": "26d77ebf36ca59c17a87771fa533290d08a969740211c6ddd7538937c0595d90",
    "attribution/analysis/n2-corridor/n2-corridor-axis.csv": "bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79",
    "attribution/captures/e13-reschar-ward-universe.csv": "84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662",
    "attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv": "b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697",
    "attribution/analysis/t13-demolition/t13-year-contrast.csv": "0b2901080b296ddca1013999bf6c6ebed740329d9f9a570f6d105aee4008aa16",
}
SHAS = []
FAIL = []


def check(cond, label):
    SHAS.append(label)
    if not cond:
        FAIL.append(label)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_csv(name):
    with open(os.path.join(OUT, name), newline="") as f:
        return list(csv.DictReader(f))


def main():
    root = "/home/greenknight/ward44-model"
    check(sha256(os.path.join(root, "attribution/CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1.md")).startswith("ab8037a87086f966"), "charge_sha16")
    for rel, want in FROZEN.items():
        check(sha256(os.path.join(root, rel)) == want, "frozen:" + os.path.basename(rel))
    check(sha256(os.path.join(root, "attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv"))
          == "69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49", "chunk_log_sha")

    with open(os.path.join(root, "attribution/analysis/n2-corridor/n2-corridor-axis.csv"), newline="", errors="replace") as f:
        lines = f.read().splitlines()
    axis_rows = list(csv.reader(lines[1:]))
    axis_map = {r[0]: r[1] for r in axis_rows[1:] if r}
    axis_pins = set(axis_map)

    with open(os.path.join(root, "attribution/captures/building-footprints-v1/b1-footprint-by-pin.csv"), newline="") as f:
        b1 = {r["pin10"]: (int(r["footprint_n"]), float(r["footprint_area_m2_sum"])) for r in csv.DictReader(f)}
    with open(os.path.join(root, "attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson")) as f:
        d = json.load(f)
    area = defaultdict(float)
    for feat in d["features"]:
        area[feat["properties"]["pin10"]] += float(feat["properties"]["area_m2"])

    cls_counts = defaultdict(int)
    with open(os.path.join(root, "attribution/captures/e13-reschar-ward-universe.csv"), newline="") as f:
        for r in csv.DictReader(f):
            cls_counts[r["class"]] += 1
    check(len(cls_counts) == 21 and min(int(c) for c in cls_counts) == 202
          and max(int(c) for c in cls_counts) == 297, "e13_vocab_202_297")

    with open(os.path.join(root, "attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv"), newline="") as f:
        deeds = list(csv.DictReader(f))
    wreck = set(r["pin10"] for r in deeds if str(r["wrecking_permits"]).strip() not in ("", "0", "0.0"))
    with open(os.path.join(root, "attribution/analysis/t13-demolition/t13-year-contrast.csv"), newline="") as f:
        t13 = list(csv.DictReader(f))

    vac = read_csv("v2-vacant-parcels.csv")
    park = read_csv("v2-parking-parcels.csv")
    cen = read_csv("v2-class-census.csv")
    check(len(axis_pins) == 5133, "axis_5133")
    check(len(vac) == 5133 and len(set(r["pin10"] for r in vac)) == 5133, "vacant_5133_unique")
    check(len(park) == 5133 and len(set(r["pin10"] for r in park)) == 5133, "parking_5133_unique")
    check(set(r["pin10"] for r in vac) == axis_pins, "vacant_pin_set_eq_axis")
    check(set(r["pin10"] for r in park) == axis_pins, "parking_pin_set_eq_axis")
    allowed = {"BUILT", "VACANT", "PARKING-SUSPECT", "UNRESOLVED"}
    check(all(r["status"] in allowed for r in vac), "status_domain")
    stat = defaultdict(int)
    for r in vac:
        stat[r["status"]] += 1
    check(sum(stat.values()) == 5133, "status_conservation")
    check(stat["VACANT"] == 0, "vacant_anchor_empty")
    check(not any(r["parking_label"] == "PARKING-SUSPECT" for r in park), "parking_anchor_empty")
    bad = [r["pin10"] for r in vac if int(r["footprint_n"]) == 0 and r["status"] == "VACANT"]
    check(not bad, "no_footprint_absent_labeled_vacant")
    check(all(r["vacant_class_anchor"].startswith("EMPTY") for r in vac), "vacant_anchor_on_every_row")
    check(all(r["parking_class_anchor"].startswith("EMPTY") for r in park), "parking_anchor_on_every_row")
    check(all(r["e14_parking_rung"] == "RETIRED:not-frozen" for r in park), "e14_rung_retired_on_every_row")

    ratio_mismatch = 0
    below = 0
    for r in vac:
        p = r["pin10"]
        fn, fa = b1[p]
        exp = fa / area[p]
        if abs(float(r["footprint_ratio"]) - exp) > 1e-6:
            ratio_mismatch += 1
    for r in park:
        if float(r["footprint_ratio"]) < 0.05:
            below += 1
        if r["below_threshold"] != ("1" if float(r["footprint_ratio"]) < 0.05 else "0"):
            ratio_mismatch += 1
    check(ratio_mismatch == 0, "ratio_recompute_exact")
    check(below == 676, "below_threshold_count")
    check(sum(int(r["n_e13_rows"]) for r in cen) == 83588, "class_census_row_sum")
    check(len(cen) == 21 and all(r["vacant_compatible_set"] == "NO" and r["parking_indicative_set"] == "NO" for r in cen),
          "class_census_no_vacant_no_parking")

    per_cor = defaultdict(int)
    per_prec = defaultdict(int)
    for r in vac:
        per_cor[r["corridor"]] += 1
        per_prec[r["precinct"]] += 1
    check(sum(per_cor.values()) == 5133 and set(per_cor) == set(axis_map.values()), "corridor_conservation")
    check(sum(per_prec.values()) == 5133, "precinct_conservation")
    check(len(wreck) == 122 and wreck <= axis_pins, "wrecking_pin_coverage")
    vac_vacant = set(r["pin10"] for r in vac if r["status"] == "VACANT")
    check(len(wreck & vac_vacant) == 0, "teardown_cohort_empty")
    check(len(t13) == 28, "band_years_28")

    summary = open(os.path.join(OUT, "v2-summary.md")).read()
    for token in ("VACANT anchor", "PARKING anchor", "Teardown-lot cohort", "e19", "OPEN"):
        check(token in summary, "summary_token:" + token)
    check("no causal" in summary.lower(), "summary_no_causal")

    with open(os.path.join(OUT, "v2-rule-declaration.md"), "rb") as f:
        first = f.read()
    check(b"DONE-V2" not in first, "write_first_no_marker")
    check(hashlib.sha256(first).hexdigest()
          == "4d4b0bdb5aeb7b4c51df0a03e051340323c359401d097235d782f7e4554ef97d", "write_first_byte_stable")

    print("INDEPENDENT-PASS %d/%d checks, %d failures" % (len(SHAS), len(SHAS), len(FAIL)))
    if FAIL:
        for x in FAIL:
            print("FAIL:", x)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
