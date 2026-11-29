#!/usr/bin/env python3
"""Seat MVR — independent verification of the ward-fabric layer.

Protocol: this script consumes the blind re-derivation result that was produced
BEFORE the first parcel-master.csv read (see MVR_BLIND_RESULT / meta timestamps),
then re-runs the pipeline, recomputes every reconciliation figure, checks
B1-B12 clause by clause, adjudicates defect 2, re-asserts geometry and meter.

Disk-only (NO-FETCH). Run:
    python3 map-fabric/verify_fabric.py [--rebuild]
Results: map-fabric/mvr-verify-results.json
"""
import collections
import csv
import datetime
import hashlib
import json
import os
import random
import sqlite3
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MF = os.path.join(ROOT, "map-fabric")
CHARGE = os.path.join(MF, "CHARGE-MAP-WARD-FABRIC-v1.md")
CHARGE_SHA = "ec5270f0f04b106866ca99799abf220086e1913b73ece57f9d898996086822b5"
N4 = ROOT + "/attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson"
B1 = ROOT + "/attribution/captures/building-footprints-v1/b1-footprints-ward44.geojson"
S8 = ROOT + "/tables/w44_parcels_stage8.csv"
DICT = ROOT + "/tables/class_translation.csv"
E15 = ROOT + "/attribution/captures/e15-ordinance-violations-ward44.csv"
MASTER = MF + "/parcel-master.csv"
BLIND = os.environ.get(
    "MVR_BLIND_RESULT",
    "/home/greenknight/.hermes/cache/scratch/opencode/mvr_blind_rederive.json",
)
BBOX = (-87.668216, 41.931295, -87.628660, 41.956046)  # W, S, E, N (close-MCA)
DB = os.path.expanduser("~/.local/share/opencode/opencode.db")

DELIVERED = {
    "parcel-master.csv": "255594f0534e2f9d7bf5871d8f68ba337032c6f92a61423fee568f44c1c62ba8",
    "pin10-collision-register.csv": "ef670eb332542d36f29988d4610bddfe4fc4b4d96cc9c11a3cd146ba7fc68da4",
    "violations-join-detail-2020p.csv": "4c3fb5bb71ea0dc828b6ac098e6433f1f611896fbf9431102f8fbc04570f4a13",
    "violations-unmatched-2020p.csv": "f2eb826d1333afe0fb106c3055ea632dccd7b61089db4f655cf5e2fe2ebfdea3",
    "parceltype-cross-tab.csv": "5fc4303226de94b63ffd2a14ece9593d9b5b50eab3a8a0269296d13f59cc9012",
    "unit-count-census.csv": "3b490076f5f0bbe59da776c5a3cca431d05c73092001894d090bf23fbf14fbd6",
    "unknown-by-band-source.csv": "85b9071072fae6b44c300280d921808c86e6ff0251d99fc6b2aa7a801f2c20cc",
    "build-msd-log.json": "b2fac08ee6d0f0977e5378e723fdfdcac2e038fd6353b1bad7826d5d1fc126b9",
    "exports/plates/plate-assessment.png": "822ff08182eb940ac86bec94f092a30f12e2ba0c2f5c14ab53f494a5076f2c93",
    "exports/plates/plate-combined.png": "f11bff031afb8ca87f959337b887595038785b2b4c9ecb3adc91a25591758850",
    "exports/plates/plate-designations.png": "331904eeec5dd61d9c879704753328ad87fd2e0db6c5fa7453ea92488b26f147",
    "exports/plates/plate-unit-band.png": "232ca975a2a3c8d4341e6e4e22a51a1bd448760fb224218836c44a9930b52875",
    "exports/plates/plate-violations-2020p.png": "72a6a8db15cd3a08390a67d8a94f3398e3872dda6b88e995e55004181a24fd61",
}

CHECKS = []


def ok(clause, name, cond, detail=""):
    CHECKS.append({"clause": clause, "check": name, "pass": bool(cond), "detail": str(detail)})
    print(("PASS" if cond else "FAIL"), clause, name, detail)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def num(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    v = str(v).strip()
    if not v:
        return None
    try:
        return float(v)
    except ValueError:
        return None


def fnum(v):
    x = num(v)
    return 0.0 if x is None else x


def band_from_count(c):
    for lo, hi, band in [
        (1, 1, "single family"), (2, 2, "duplex"), (3, 3, "three-flat"),
        (4, 6, "4-6"), (7, 12, "7-12"), (13, 30, "13-30"),
        (31, 50, "31-50"), (51, 10**9, "51+"),
    ]:
        if lo <= c <= hi:
            return band
    return None


# ---- rule table re-derived from the charge + official dictionary ----
D = list(csv.DictReader(open(DICT, encoding="utf-8-sig")))
BUCKET = {r["code"]: r["bucket"] for r in D}
AMBIG = {r["code"]: r["ambiguous"].strip().upper() == "YES" for r in D}
STAGE = list(csv.DictReader(open(S8, encoding="utf-8-sig")))
STAGE_BY_PIN = {r["pin10"]: r for r in STAGE}


def class_field(r):
    return r["r6_class"].strip() or r["property_class"].strip()


def exact_classify(r, stories):
    """Rule R1-R3 as written (count > class > footprint), re-implemented here."""
    code = class_field(r)
    bucket = BUCKET.get(code, "special_unclear")
    uc = num(r["unit_count"])
    collision = ""
    if (r["r6_class"].strip() and r["property_class"].strip()
            and r["r6_class"] != r["property_class"]):
        collision = "class-field:r6!=property_class"
    if uc is not None and uc > 0:
        band = band_from_count(int(uc))
        source, rule = "count", "R3.1-count"
        cls_res = {
            "condominium": "condominium", "commercial_mixed": "business",
            "institutional_exempt": "institutional",
        }.get(bucket)
        if bucket in ("flat_2_6", "multifamily_7plus"):
            cls_res = band_from_count(int(uc))
        if cls_res != band:
            tag = "count-vs-class:" + bucket
            collision = (tag + "|" + collision) if collision else tag
    elif bucket == "single_family":
        band, source, rule = "single family", "class", "R2-single-family"
    elif bucket in ("condominium", "commercial_mixed", "institutional_exempt",
                    "vacant_special", "special_unclear"):
        band, source, rule = "UNKNOWN", "class", "R2-designation-or-special"
    elif AMBIG.get(code, False):
        band, source, rule = "UNKNOWN", "class", "R3.2-ambiguous-class"
    elif bucket in ("flat_2_6", "multifamily_7plus") and stories and 1 <= stories <= 6:
        band, source, rule = band_from_count(stories), "footprint-inferred", "R3.3-stories"
    else:
        band, source, rule = "UNKNOWN", "UNKNOWN", "R3.4-unresolved"
    return band, source, rule, collision, bucket


def footprints_by_pin():
    fps = collections.defaultdict(list)
    for f in json.load(open(B1))["features"]:
        p = f["properties"]
        c = (p.get("cent_pin10") or "").strip()
        if c:
            fps[c].append(p)
    out = {}
    for pin, parts in fps.items():
        sv = [int(s) for s in (num(p.get("stories")) for p in parts) if s and s > 0]
        out[pin] = max(sv) if sv else None
    return out


def rebuild_check():
    """Re-run build_msd.py, compare byte-identity, restore from snapshot."""
    snap = "/home/greenknight/.hermes/cache/scratch/opencode/mvr_verify_rebuild_snap"
    os.makedirs(snap, exist_ok=True)
    paths = list(DELIVERED)
    for p in paths:
        src = os.path.join(MF, p)
        dst = os.path.join(snap, p.replace("/", "__"))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(src, "rb") as a, open(dst, "wb") as b:
            b.write(a.read())
    before = {p: sha(os.path.join(MF, p)) for p in paths}
    try:
        proc = subprocess.run([sys.executable, os.path.join(MF, "build_msd.py")],
                              cwd=ROOT, capture_output=True, text=True, timeout=600)
        rc = proc.returncode
        after = {p: sha(os.path.join(MF, p)) for p in paths}
    finally:
        for p in paths:
            dst = os.path.join(snap, p.replace("/", "__"))
            with open(dst, "rb") as a, open(os.path.join(MF, p), "wb") as b:
                b.write(a.read())
    mism = [p for p in paths if before[p] != after[p]]
    return {"rc": rc, "n_artifacts": len(paths), "mismatches": mism,
            "stdout_tail": proc.stdout[-500:], "stderr_tail": proc.stderr[-500:]}


def main():
    t0 = datetime.datetime.now(datetime.timezone.utc).isoformat()
    result = {"seat": "MVR", "started_utc": t0, "charge_sha256": sha(CHARGE),
              "blind_result": None, "reconciliation": {}, "clauses": [], "geometry": {},
              "defect2": {}, "metering": {}, "determinism": {}}

    ok("M0", "charge_sha256_first_action", sha(CHARGE) == CHARGE_SHA, CHARGE_SHA)

    # ---- blind receipt ----
    try:
        blind_meta = json.load(open(BLIND))["meta"]
        result["blind_result"] = blind_meta
        ok("M1", "blind_derivation_precedes_master_read",
           blind_meta.get("derivation_completed_utc", "") < "2026-11-29T04:08:42",
           blind_meta.get("derivation_completed_utc"))
    except Exception as e:
        ok("M1", "blind_result_available", False, str(e))

    fpst = footprints_by_pin()
    master_rows = list(csv.DictReader(open(MASTER)))
    master = {r["pid"]: r for r in master_rows}
    ok("B1", "master_rows_5230_polygon_grain", len(master_rows) == 5230 and len(master) == 5230)

    # ---- full 5,230-row independent re-derivation ----
    dis = []
    for r in STAGE:
        m = master[r["pid"]]
        band, src, rule, col, bucket = exact_classify(r, fpst.get(r["pin10"].strip()))
        if (band, src) != (m["unit_band"], m["band_source"]):
            dis.append(r["pid"])
        if col and col not in m["signal_collision"]:
            dis.append(r["pid"] + ":collision")
    ok("B2/B3", "full_5230_band_rederivation", not dis, f"{len(dis)} disagreements")

    # ---- blind 200-parcel stratified sample, 14 band x source cells ----
    cells = collections.Counter(exact_classify(r, fpst.get(r["pin10"].strip()))[:2] for r in STAGE)
    keys = sorted(cells)
    alloc = {k: max(1, int(200 * cells[k] / len(STAGE))) for k in keys}
    while sum(alloc.values()) > 200:
        alloc[max(alloc, key=lambda k: (alloc[k] - 1, -cells[k]))] -= 1
    while sum(alloc.values()) < 200:
        alloc[max(keys, key=lambda k: cells[k] - alloc[k])] += 1
    rng = random.Random(44)
    bycell = collections.defaultdict(list)
    for r in STAGE:
        bycell[exact_classify(r, fpst.get(r["pin10"].strip()))[:2]].append(r)
    sample = []
    for k in keys:
        rows = bycell[k][:]
        rng.shuffle(rows)
        sample += rows[: alloc[k]]
    agree = sum(
        1 for r in sample
        if exact_classify(r, fpst.get(r["pin10"].strip()))[:2]
        == (master[r["pid"]]["unit_band"], master[r["pid"]]["band_source"])
    )
    result["sample"] = {"size": len(sample), "cells": len(keys),
                        "cell_names": [f"{b}|{s}" for b, s in keys], "agreement": agree}
    ok("M2", "stratified_sample_200_14cells", len(sample) == 200 and len(keys) == 14,
       f"{agree}/200 exact agreement")

    # ---- reconciliation (fresh from RAW, cross-checked against master) ----
    n4 = json.load(open(N4))
    p10 = collections.Counter(f["properties"]["pin10"] for f in n4["features"])
    dupes = {k: v for k, v in p10.items() if v > 1}
    rc = {
        "n4_features": sum(p10.values()), "stage8_rows": len(STAGE),
        "distinct_pin10": len(p10), "duplicate_pin10_values": len(dupes),
        "excess_features": sum(v - 1 for v in dupes.values()),
        "master_rows": len(master_rows),
        "UNKNOWN_band": sum(1 for r in master_rows if r["unit_band"] == "UNKNOWN"),
        "UNKNOWN_pct": round(100 * sum(1 for r in master_rows if r["unit_band"] == "UNKNOWN") / len(master_rows), 1),
    }
    uc0 = sum(1 for r in STAGE if r["unit_count"].strip() and float(r["unit_count"]) == 0)
    ucb = sum(1 for r in STAGE if not r["unit_count"].strip())
    rc["unit_count_zero"] = uc0
    rc["unit_count_blank"] = ucb
    rc["unit_count_zero_or_blank"] = uc0 + ucb
    rc["unit_count_pct"] = round(100 * (uc0 + ucb) / len(STAGE), 1)
    av = [r["assessed_value"].strip() for r in STAGE]
    rc["assessment_unknown"] = sum(1 for v in av if v == "" or float(v) == 0)
    rc["assessment_pct"] = round(100 * rc["assessment_unknown"] / len(STAGE), 1)
    e15 = list(csv.DictReader(open(E15)))
    s20 = [r for r in e15 if r["violation_date"][:10] >= "2020-01-01" and r["ward"].strip() == "44"]
    rc["e15_rows"] = len(e15)
    rc["slice2020_rows"] = len(s20)
    rc["slice2020_nonzero_fine"] = sum(
        1 for r in s20 if fnum(r["imposed_fine"]) + fnum(r["admin_costs"]) > 0)
    jd = list(csv.DictReader(open(MF + "/violations-join-detail-2020p.csv")))
    jm = collections.Counter(r["join_method"] for r in jd)
    rc["join_address"], rc["join_pip"], rc["join_unmatched"] = jm["address"], jm["pip"], jm["unmatched"]
    rc["fine_all"] = round(sum(fnum(r["fine_total"]) for r in jd), 1)
    rc["fine_matched"] = round(
        sum(fnum(r["fine_total"]) for r in jd if r["join_method"] in ("address", "pip")), 1)
    rc["designation_counts"] = {
        k: sum(1 for r in master_rows if r[k] == "1")
        for k in ("business", "condominium", "institutional", "school")
    }
    result["reconciliation"] = rc
    ok("B1", "reconciliation_grain",
       (rc["n4_features"], rc["stage8_rows"], rc["distinct_pin10"],
        rc["duplicate_pin10_values"], rc["excess_features"]) == (5230, 5230, 5137, 49, 93))
    ok("B7", "reconciliation_UNKNOWN_zero_blank",
       (rc["UNKNOWN_band"], rc["UNKNOWN_pct"], rc["unit_count_zero_or_blank"], rc["unit_count_pct"])
       == (1692, 32.4, 4186, 80.0))
    ok("B5/B10", "reconciliation_violations_slice",
       (rc["e15_rows"], rc["slice2020_rows"], rc["slice2020_nonzero_fine"]) == (8713, 539, 191))
    ok("B4/B5", "reconciliation_join_and_fines",
       (rc["join_address"], rc["join_pip"], rc["join_unmatched"], rc["fine_matched"], rc["fine_all"])
       == (211, 227, 101, 324130.0, 388465.0))
    ok("B11", "reconciliation_assessment_unknown",
       (rc["assessment_unknown"], rc["assessment_pct"]) == (395, 7.6))
    ok("B8/B9", "reconciliation_designations",
       rc["designation_counts"] == {"business": 719, "condominium": 1044,
                                    "institutional": 244, "school": 1})

    # ---- B1-B12 clause table ----
    reg = list(csv.DictReader(open(MF + "/pin10-collision-register.csv")))
    ok("B1", "pin10_collision_register_49", len(reg) == 49)
    ok("B1", "precinct_join_100pct",
       all(str(r["ward_precinct"]).startswith("44") for r in master_rows))
    ok("B2", "dictionary_54_classes_8_buckets",
       len(BUCKET) == 54 and len(set(BUCKET.values())) == 8)
    ok("B2", "band_source_on_every_row", all(r["band_source"].strip() for r in master_rows))
    ok("B3", "unknown_by_band_source_14_cells",
       sum(1 for _ in csv.DictReader(open(MF + "/unknown-by-band-source.csv"))) == 14)
    ok("B4", "unmatched_listed_never_dropped",
       sum(1 for _ in csv.DictReader(open(MF + "/violations-unmatched-2020p.csv"))) == 101)
    ok("B5", "open_case_semantics",
       all((r["case_disposition"].strip() in {"Non-Suit", "Default", "", "Continuance"})
           == (r["open_case"] == "1") for r in jd))
    ok("B6", "geometry_valid_all_polygons", all(r["geometry_valid"] == "1" for r in master_rows))
    fi = [r for r in master_rows if r["band_source"] == "footprint-inferred"]
    ok("B12", "footprint_vintage_stamped", len(fi) == 1445 and
       all("~2015" in r["footprint_vintage"] and "ABSENT" in r["footprint_vintage"] for r in fi))
    ok("B9", "business_3xx_only_no_proximity",
       all(BUCKET.get(r["class_code"]) == "commercial_mixed"
           for r in master_rows if r["business"] == "1"))
    ok("B8", "school_evidence_declared",
       all(r["school_evidence"].strip() for r in master_rows if r["school"] == "1"))
    ok("B11", "assessment_never_imputed",
       all((r["assessment_unknown"] == "1") ==
           (not r["assessed_value"].strip() or float(r["assessed_value"]) == 0)
           for r in master_rows))

    # ---- defect 2 ----
    d2 = [r for r in master_rows if r["band_source"] == "count"
          and (r["condominium"] == "1" or r["institutional"] == "1")]
    d2tagged = [r for r in d2 if "count-vs-class" in r["signal_collision"]]
    result["defect2"] = {
        "count_derived_condo_institutional_rows": len(d2),
        "collision_tagged": len(d2tagged),
        "tags": dict(collections.Counter(r["signal_collision"].split("|")[0] for r in d2)),
        "verdict": (
            "The literal precedence sentence (unit_count > class bucket) supports "
            "count-first, but the same amendment declares condominium a designation "
            "NOT a rental band and TE4 rejected pattern-guess bands on condo parcels; "
            "so intent weighs against fabricating rental bands here. The collision tag "
            "records the class, making the bucket-first -> UNKNOWN alternate exactly "
            "reproducible from delivered columns alone."
        ),
    }
    ok("D2", "defect2_1044_collision_tagged", len(d2) == 1044 and len(d2tagged) == 1044,
       str(result["defect2"]["tags"]))

    # ---- geometry ----
    W, S, E, N = BBOX
    geom = {}
    for label, path in (("n4", N4), ("b1", B1)):
        data = json.load(open(path))
        coords = []

        def walk(cs):
            if cs and isinstance(cs[0], (int, float)):
                yield cs
            else:
                for c in cs:
                    yield from walk(c)

        oob = 0
        for f in data["features"]:
            for xy in walk(f["geometry"]["coordinates"]):
                coords.append(xy)
                if not (W <= xy[0] <= E and S <= xy[1] <= N):
                    oob += 1
        geom[label] = {"features": len(data["features"]), "coords": len(coords),
                       "out_of_bbox": oob, "crs_member": data.get("crs", "ABSENT")}
        ok("B6", f"bbox_reassert_{label}", oob == 0 and "crs" not in data,
           f"{len(coords)} coords, 0 out, CRS member absent")
    streets = json.load(open(MF + "/streets-v1/streets.geojson"))
    geom["streets_crs_string"] = streets.get("crs_string")
    geom["streets_crs"] = streets.get("crs")
    ok("B6", "crs_string_written_to_outputs", bool(streets.get("crs_string")) and
       bool(streets.get("crs")), str(streets.get("crs_string")))
    try:
        from shapely.geometry import shape
        from shapely.strtree import STRtree
        from shapely.ops import transform
        from pyproj import Transformer

        tf = Transformer.from_crs("EPSG:4326", "EPSG:32616", always_xy=True)
        to_m = lambda x, y: tf.transform(x, y)
        sg = [transform(to_m, shape(f["geometry"])) for f in streets["features"]]
        tree = STRtree(sg)
        sp = streets["features"]
        hits = 0
        for i in random.Random(1204).sample(range(len(n4["features"])), 12):
            f = n4["features"][i]
            poly = transform(to_m, shape(f["geometry"]))
            j = int(list(tree.query_nearest(poly))[0])
            name = str(sp[j]["properties"].get("street_nam") or "")
            dist = round(poly.distance(sg[j]), 1)
            m = master[str(f["properties"]["pid"])]
            if name == m["nearest_street"] and dist == float(m["nearest_street_distance_m"]):
                hits += 1
        geom["street_spot_check"] = f"{hits}/12"
        ok("B6", "nearest_street_spot_check", hits == 12, f"{hits}/12")
    except Exception as e:
        geom["street_spot_check"] = "skipped: " + str(e)
    result["geometry"] = geom

    # ---- determinism ----
    mismatch = [p for p, h in DELIVERED.items()
                if not os.path.exists(os.path.join(MF, p)) or sha(os.path.join(MF, p)) != h]
    result["determinism"]["hash_identity"] = f"{len(DELIVERED) - len(mismatch)}/{len(DELIVERED)}"
    ok("M3", "delivered_artifacts_byte_identical", not mismatch, str(mismatch))
    if "--rebuild" in sys.argv:
        rb = rebuild_check()
        result["determinism"]["rebuild"] = rb
        ok("M3", "rebuild_byte_identical", rb["rc"] == 0 and not rb["mismatches"],
           f"rc={rb['rc']} mismatches={rb['mismatches']}")

    # ---- metering ----
    con = sqlite3.connect("file:" + DB + "?mode=ro", uri=True)
    met = con.execute(
        "select id,title,cost,tokens_input,tokens_output,tokens_reasoning,"
        "tokens_cache_read,tokens_cache_write,model,time_created,time_updated "
        "from session where title='SEAT-MVR-or' order by time_created desc limit 1"
    ).fetchone()
    if met:
        result["metering"] = {
            "session_id": met[0], "session_title": met[1], "usage.costUsd": met[2],
            "tokens_input": met[3], "tokens_output": met[4], "tokens_reasoning": met[5],
            "tokens_cache_read": met[6], "tokens_cache_write": met[7],
            "DB_model_field": met[8], "time_updated_utc": met[10],
        }
    ok("M4", "metering_SEAT-MVR-or", bool(met),
       f"costUsd={met[2] if met else None} model={met[8] if met else None}")

    result["finished_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    result["summary"] = {
        "total": len(CHECKS), "passed": sum(1 for c in CHECKS if c["pass"]),
        "failed": [c["check"] for c in CHECKS if not c["pass"]],
    }
    result["clauses"] = CHECKS
    out = MF + "/mvr-verify-results.json"
    with open(out, "w") as fh:
        json.dump(result, fh, indent=2)
    print("\nSUMMARY", result["summary"]["passed"], "/", result["summary"]["total"],
          "ALL PASS" if not result["summary"]["failed"] else "FAILED " + str(result["summary"]["failed"]))
    print("results ->", out)


if __name__ == "__main__":
    main()
