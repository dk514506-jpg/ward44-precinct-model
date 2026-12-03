#!/usr/bin/env python3
"""WP35-1 — Parcel building-class & unit-band resolution (deterministic, zero network).

5-tier precedence cascade over the 2,736 original UNKNOWN rows:
  T1 e13_char_apts -> T2 e14_commval_tot_units -> T3 vp1_condo_pin14_count
  -> T4 typed non-residential -> T5 honest UNKNOWN residual.

Inputs (read-only, zero globs):
  map-fabric/parcel-master.csv
  attribution/captures/e13-reschar-ward-universe.csv
  attribution/captures/e14-commval-ward-universe.csv
  attribution/captures/value-panel-v1/vp1-assessed-panel.csv
Outputs:
  attribution/captures/enrichment-v3/parcel-master-resolved-v3.csv (5,230 rows)
  attribution/captures/enrichment-v3/parcel-resolution-audit-v3.json
Run under /usr/bin/python3.
"""
import csv
import hashlib
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARCEL = os.path.join(ROOT, "map-fabric/parcel-master.csv")
E13 = os.path.join(ROOT, "attribution/captures/e13-reschar-ward-universe.csv")
E14 = os.path.join(ROOT, "attribution/captures/e14-commval-ward-universe.csv")
VP1 = os.path.join(ROOT, "attribution/captures/value-panel-v1/vp1-assessed-panel.csv")
OUTDIR = os.path.join(ROOT, "attribution/captures/enrichment-v3")
OUT_CSV = os.path.join(OUTDIR, "parcel-master-resolved-v3.csv")
OUT_AUDIT = os.path.join(OUTDIR, "parcel-resolution-audit-v3.json")

WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
         "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
COLUMNS = ["poly_id", "pin10", "ward_precinct", "class_code", "class_bucket",
           "building_class_v3", "unit_band", "unit_count", "commercial_unit_count",
           "unit_source", "pin10_dup"]
NONRES_BAND = {"commercial_mixed": "0_COMMERCIAL_NONRES",
               "institutional_exempt": "0_INSTITUTIONAL_EXEMPT",
               "vacant_special": "0_VACANT_PARCEL"}
LEGACY_BAND = {"single family": "1_UNIT", "duplex": "2_6_UNITS",
               "three-flat": "2_6_UNITS", "4-6": "2_6_UNITS"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def wordnum(x):
    x = "" if x is None else str(x).strip().lower()
    if not x:
        return None
    if x in WORDS:
        return WORDS[x]
    try:
        return int(float(x))
    except ValueError:
        return None


def band(n):
    if n is None:
        return "UNKNOWN"
    if n <= 1:
        return "1_UNIT"
    if n <= 6:
        return "2_6_UNITS"
    if n <= 19:
        return "7_19_UNITS"
    if n <= 49:
        return "20_49_UNITS"
    return "50_PLUS_UNITS"


def building_class(bucket, unit_band):
    if unit_band == "UNKNOWN":
        return "UNKNOWN"
    if unit_band == "0_COMMERCIAL_NONRES":
        return "commercial_nonresidential"
    if unit_band == "0_INSTITUTIONAL_EXEMPT":
        return "institutional_exempt"
    if unit_band == "0_VACANT_PARCEL":
        return "vacant_parcel"
    if bucket == "condominium":
        return "condominium_multicard"
    if unit_band == "1_UNIT":
        return "single_family"
    if unit_band == "2_6_UNITS":
        return "flat_2_to_6"
    return "multifamily_7plus"


def latest(cell):
    """Latest-year value among usable (>=1) panel rows; tie-break max."""
    good = [(y, v) for y, v in cell if v is not None and v >= 1]
    if not good:
        return None
    ymax = max(y for y, _ in good)
    return max(v for y, v in good if y == ymax)


def load_panel(path, key_field):
    cell = {}
    for r in csv.DictReader(open(path, newline="")):
        v = wordnum(r.get("char_apts")) if key_field == "pin" else _as_int(r.get("tot_units"))
        if v is None or v < 1:
            continue
        p = r[key_field].replace("-", "")[:10]
        cell.setdefault(p, []).append((_as_int(r.get("year")), v))
    return {p: latest(c) for p, c in cell.items() if latest(c) is not None}


def _as_int(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return None


def load_vp1():
    cell = {}
    for r in csv.DictReader(open(VP1, newline="")):
        y = _as_int(r.get("year"))
        if y is None or not (2024 <= y <= 2026):
            continue
        cell.setdefault(r["pin10"], set()).add(r["pin14"])
    return {p: len(s) for p, s in cell.items() if len(s) >= 2}


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    e13 = load_panel(E13, "pin")
    e14 = load_panel(E14, "keypin")
    vp1 = load_vp1()
    rows = list(csv.DictReader(open(PARCEL, newline="")))

    src = {"parcel_master_existing": 0, "e13_char_apts": 0,
           "e14_commval_tot_units": 0, "vp1_condo_pin14_count": 0,
           "typed_nonresidential": 0, "UNKNOWN_residual": 0}
    nonres = {"0_COMMERCIAL_NONRES": 0, "0_INSTITUTIONAL_EXEMPT": 0, "0_VACANT_PARCEL": 0}
    residual = {}
    overlaps = []
    band_before, band_after = {}, {}
    out = []

    for r in rows:
        p, bucket, orig = r["pin10"], r["class_bucket"], r["unit_band"]
        band_before[orig] = band_before.get(orig, 0) + 1
        comm = ""

        if orig != "UNKNOWN":
            ub = LEGACY_BAND.get(orig, "UNKNOWN")
            unit_count = ""
            usrc = "parcel_master_existing"
            src[usrc] += 1
        else:
            n13, n14, nvp = e13.get(p), e14.get(p), vp1.get(p)
            if n13:
                unit_count, ub, usrc = str(n13), band(n13), "e13_char_apts"
                src[usrc] += 1
                if n14:
                    comm = str(n14)
                    overlaps.append({"pin10": p, "poly_id": r["poly_id"],
                                     "overlap_type": "e13+e14",
                                     "e13_char_apts": n13, "e14_tot_units": n14,
                                     "vp1_condo_pin14_count": nvp,
                                     "resolved_tier": "T1", "resolved_units": n13,
                                     "resolved_band": ub, "commercial_unit_count": comm})
                elif nvp:
                    overlaps.append({"pin10": p, "poly_id": r["poly_id"],
                                     "overlap_type": "e13+vp1",
                                     "e13_char_apts": n13, "e14_tot_units": None,
                                     "vp1_condo_pin14_count": nvp,
                                     "resolved_tier": "T1", "resolved_units": n13,
                                     "resolved_band": ub, "commercial_unit_count": ""})
            elif n14:
                unit_count, ub, usrc = str(n14), band(n14), "e14_commval_tot_units"
                src[usrc] += 1
            elif nvp:
                unit_count, ub, usrc = str(nvp), band(nvp), "vp1_condo_pin14_count"
                src[usrc] += 1
            elif bucket in NONRES_BAND:
                unit_count, ub, usrc = "0", NONRES_BAND[bucket], "typed_nonresidential"
                nonres[ub] += 1
                src[usrc] += 1
            else:
                unit_count, ub, usrc = "", "UNKNOWN", "UNKNOWN_residual"
                residual[bucket] = residual.get(bucket, 0) + 1
                src[usrc] += 1

        band_after[ub] = band_after.get(ub, 0) + 1
        out.append({"poly_id": r["poly_id"], "pin10": p,
                    "ward_precinct": r["ward_precinct"], "class_code": r["class_code"],
                    "class_bucket": bucket, "building_class_v3": building_class(bucket, ub),
                    "unit_band": ub, "unit_count": unit_count,
                    "commercial_unit_count": comm, "unit_source": usrc,
                    "pin10_dup": r["pin10_dup"]})

    assert len(rows) == 5230, len(rows)
    assert len(out) == 5230, len(out)

    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(out)

    unknown_after = band_after.get("UNKNOWN", 0)
    unknown_before = sum(1 for r in rows if r["unit_band"] == "UNKNOWN")
    assert unknown_before == 2736, unknown_before
    assert unknown_after == sum(residual.values()), "residual mismatch"
    assert unknown_after <= 200, unknown_after
    assert len(overlaps) == 48, len(overlaps)

    audit = {
        "generated_by": "scripts/resolve_parcel_classes_v3.py",
        "row_count": len(out),
        "distinct_pin10": len({o["pin10"] for o in out}),
        "unknown_before": unknown_before,
        "unknown_after": unknown_after,
        "unknown_after_pct": round(100.0 * unknown_after / len(out), 4),
        "unknown_cap_rows": 200,
        "unknown_cap_pct": 4.0,
        "cascade_source_counts": src,
        "tier4_nonresidential_band_counts": nonres,
        "residual_unknown_breakdown": residual,
        "unit_band_before": band_before,
        "unit_band_after": band_after,
        "overlap_reconciliation": {
            "count": len(overlaps),
            "definition": "UNKNOWN rows where a lower tier is also present but T1 e13 "
                          "takes precedence; 47 e13+e14 plus 1 e13+vp1 = 48",
            "rows": sorted(overlaps, key=lambda x: (x["overlap_type"], x["pin10"])),
        },
        "pre_resolved_note": "2,494 rows already carried a non-UNKNOWN unit_band in "
                             "parcel-master; legacy labels are re-expressed in the v3 "
                             "5-band vocabulary via LEGACY_BAND; exact unit_count is not "
                             "carried in the source and is left blank.",
        "band_vocabulary": ["1_UNIT", "2_6_UNITS", "7_19_UNITS", "20_49_UNITS",
                            "50_PLUS_UNITS", "0_COMMERCIAL_NONRES",
                            "0_INSTITUTIONAL_EXEMPT", "0_VACANT_PARCEL", "UNKNOWN"],
        "input_sha256": {
            "parcel-master.csv": sha256(PARCEL),
            "e13-reschar-ward-universe.csv": sha256(E13),
            "e14-commval-ward-universe.csv": sha256(E14),
            "vp1-assessed-panel.csv": sha256(VP1),
        },
        "output_sha256": sha256(OUT_CSV),
    }
    with open(OUT_AUDIT, "w", encoding="utf-8") as f:
        json.dump(audit, f, indent=2, sort_keys=True, ensure_ascii=False)
        f.write("\n")

    print(json.dumps({"rows": len(out), "unknown_before": unknown_before,
                      "unknown_after": unknown_after,
                      "cascade_source_counts": src,
                      "tier4_nonresidential_band_counts": nonres,
                      "overlap_count": len(overlaps),
                      "unit_band_after": band_after,
                      "csv_sha256": audit["output_sha256"]}, indent=2))


def residual_rows(d):
    return [1] * sum(d.values())


if __name__ == "__main__":
    main()
