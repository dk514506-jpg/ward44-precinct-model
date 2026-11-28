import csv
import json
import hashlib
import os
from collections import defaultdict

BASE = "/home/greenknight/ward44-model/attribution"
OUT = os.path.join(BASE, "analysis", "v2-vacant-land")
THRESHOLD = 0.05
EMPTY_VACANT = "EMPTY:no-vacant-class-source"
EMPTY_PARKING = "EMPTY:no-parking-class-source"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fmt(x):
    return format(x, ".6f")


def open_axis():
    with open(os.path.join(BASE, "analysis/n2-corridor/n2-corridor-axis.csv"), newline="", errors="replace") as f:
        lines = f.read().splitlines()
    rows = list(csv.reader(lines[1:]))
    header = rows[0]
    data = [dict(zip(header, r)) for r in rows[1:] if r]
    return {r["pin10"]: r for r in data}, [r["pin10"] for r in data]


def open_b1():
    with open(os.path.join(BASE, "captures/building-footprints-v1/b1-footprint-by-pin.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    out = {}
    for r in rows:
        out[r["pin10"]] = {
            "footprint_n": int(r["footprint_n"]),
            "fp_area": float(r["footprint_area_m2_sum"]),
        }
    return out


def open_n4():
    with open(os.path.join(BASE, "captures/parcel-geometry-v1/n4-parcels-ward44.geojson")) as f:
        d = json.load(f)
    area = defaultdict(float)
    prec = {}
    best_area = {}
    for feat in d["features"]:
        p = feat["properties"]
        pin = p["pin10"]
        a = float(p["area_m2"])
        area[pin] += a
        pr = str(p["ward_precinct"])
        if pin not in best_area or a > best_area[pin] or (a == best_area[pin] and pr < prec[pin]):
            best_area[pin] = a
            prec[pin] = pr
    return area, prec, len(d["features"])


def open_e13():
    counts = defaultdict(int)
    best = {}
    with open(os.path.join(BASE, "captures/e13-reschar-ward-universe.csv"), newline="") as f:
        for r in csv.DictReader(f):
            cls = r["class"]
            counts[cls] += 1
            try:
                yr = float(r["year"])
            except ValueError:
                continue
            pin14 = r["pin"]
            pin10 = pin14[:10]
            card = r["card"]
            key = (pin10, pin14)
            rank = (yr, card)
            if key not in best or rank > best[key][0]:
                best[key] = (rank, cls)
    by10 = defaultdict(list)
    for (pin10, pin14), (rank, cls) in best.items():
        by10[pin10].append((rank[0], pin14, cls))
    cls_by10 = {}
    for pin10, lst in by10.items():
        lst.sort(key=lambda t: (-t[0], t[1]))
        cls_by10[pin10] = lst[0][2]
    return counts, cls_by10


def open_deeds():
    with open(os.path.join(BASE, "captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    wreck = set()
    for r in rows:
        if str(r["wrecking_permits"]).strip() not in ("", "0", "0.0"):
            wreck.add(r["pin10"])
    return rows, wreck


def open_t13():
    with open(os.path.join(BASE, "analysis/t13-demolition/t13-year-contrast.csv"), newline="") as f:
        return list(csv.DictReader(f))


def write_csv(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return path


def main():
    axis, axis_order = open_axis()
    b1 = open_b1()
    area, prec, n_features = open_n4()
    cls_counts, cls_by10 = open_e13()
    deeds, wreck = open_deeds()
    t13 = open_t13()
    order = sorted(axis_order)
    nd = len(axis_order)

    census_rows = []
    for cls in sorted(cls_counts, key=lambda c: (int(c), c)):
        census_rows.append([
            cls,
            cls_counts[cls],
            "NO",
            "NO",
            "e13 residential 202-297; no vacant-land 1xx class; PA5-S5-A2 unreachable; e14 retired",
        ])
    census_path = write_csv(
        "v2-class-census.csv",
        ["class_code", "n_e13_rows", "vacant_compatible_set", "parking_indicative_set", "basis"],
        census_rows,
    )

    vacant_rows = []
    parking_rows = []
    status_count = defaultdict(int)
    reason_count = defaultdict(int)
    corridor_status = defaultdict(lambda: defaultdict(int))
    precinct_status = defaultdict(lambda: defaultdict(int))
    below = 0
    fp_present = 0
    for pin in order:
        c = axis[pin]
        corridor = c["class"]
        pr = prec.get(pin, "")
        a = area[pin]
        b = b1[pin]
        fp_n = b["footprint_n"]
        fp_presence = "present" if fp_n > 0 else "none"
        fp_area = b["fp_area"]
        ratio = fp_area / a if a > 0 else 0.0
        cls = cls_by10.get(pin, "")
        cls_basis = "E13-LATEST-YEAR" if cls else "NO-E13-CLASS"
        if fp_n > 0:
            status = "BUILT"
            reason = ""
            fp_present += 1
        else:
            status = "UNRESOLVED"
            reason = "NO-FOOTPRINT;NO-VACANT-CLASS-SOURCE;FOOTPRINT-ABSENCE-PROXY"
        status_count[status] += 1
        reason_count[reason] += 1
        corridor_status[corridor][status] += 1
        precinct_status[pr][status] += 1
        vacant_rows.append([
            pin, corridor, pr, fmt(a), fp_presence, fp_n, fmt(fp_area), fmt(ratio),
            cls, cls_basis, EMPTY_VACANT, status, reason,
        ])
        is_below = 1 if ratio < THRESHOLD else 0
        below += is_below
        parking_rows.append([
            pin, corridor, pr, fmt(a), fmt(fp_area), fmt(ratio), is_below,
            format(THRESHOLD, ".2f"), EMPTY_PARKING, "RETIRED:not-frozen",
            "NOT-LABELED",
            ("RATIO-BELOW-THRESHOLD;NO-PARKING-ANCHOR" if is_below
             else "RATIO-AT-OR-ABOVE-THRESHOLD;NO-PARKING-ANCHOR"),
        ])
    vacant_path = write_csv(
        "v2-vacant-parcels.csv",
        [
            "pin10", "corridor", "precinct", "n4_area_m2", "footprint_presence",
            "footprint_n", "footprint_area_m2_sum", "footprint_ratio", "class_code",
            "class_basis", "vacant_class_anchor", "status", "reason",
        ],
        vacant_rows,
    )
    parking_path = write_csv(
        "v2-parking-parcels.csv",
        [
            "pin10", "corridor", "precinct", "n4_area_m2", "footprint_area_m2_sum",
            "footprint_ratio", "below_threshold", "threshold", "parking_class_anchor",
            "e14_parking_rung", "parking_label", "reason",
        ],
        parking_rows,
    )

    vacant_pins = set(r[0] for r in vacant_rows if r[11] == "VACANT")
    teardown = sorted(wreck & vacant_pins)
    t13_by_year = {r["year"]: r for r in t13}
    wreck_by_year = defaultdict(int)
    for r in t13:
        wreck_by_year[r["year"]] = int(r["wrecking_permits_n"])

    lines = []
    lines.append("# V2 summary — vacant / parking-lot inventory (ward 44 axis)")
    lines.append("")
    lines.append("Facts only. Class anchors EMPTY under declared rules; no causal,")
    lines.append("use-improvement, or market judgments. R-B3 binds where names appear.")
    lines.append("")
    lines.append("## Basis")
    lines.append("")
    lines.append("- Universe: %d axis PIN10, each exactly once. N4 %d polygon features," % (nd, n_features))
    lines.append("  N4 area_m2 in EPSG:6454 consumed from N4 (ground coverage, not GFA).")
    lines.append("- footprint_ratio = B1 footprint_area_m2_sum / N4 area_m2; threshold 0.05.")
    lines.append("- VACANT anchor: %s (0 vacant-land class codes in e13; no class source reachable)." % EMPTY_VACANT)
    lines.append("- PARKING anchor: %s; e14 rung RETIRED (not frozen)." % EMPTY_PARKING)
    lines.append("")
    lines.append("## Ward-wide counts")
    lines.append("")
    lines.append("| status | pins |")
    lines.append("|---|---:|")
    for st in ("BUILT", "VACANT", "PARKING-SUSPECT", "UNRESOLVED"):
        lines.append("| %s | %d |" % (st, status_count[st]))
    lines.append("| total | %d |" % sum(status_count.values()))
    lines.append("")
    lines.append("- footprint present: %d; footprint absent: %d." % (fp_present, nd - fp_present))
    lines.append("- VACANT labeled: 0 (class anchor EMPTY).")
    lines.append("- PARKING-SUSPECT labeled: 0 (parking anchor EMPTY).")
    lines.append("- Ratio strictly below 0.05: %d pins (counted, ratio-only, never labeled)." % below)
    lines.append("- UNRESOLVED reason census:")
    for reason in sorted(reason_count):
        lines.append("  - %s : %d" % (reason if reason else "(none)", reason_count[reason]))
    lines.append("")
    lines.append("## By corridor")
    lines.append("")
    lines.append("| corridor | BUILT | VACANT | PARKING-SUSPECT | UNRESOLVED | total |")
    lines.append("|---|---:|---:|---:|---:|---:|")
    for cor in sorted(corridor_status):
        d = corridor_status[cor]
        tot = sum(d.values())
        lines.append("| %s | %d | %d | %d | %d | %d |" % (
            cor, d["BUILT"], d["VACANT"], d["PARKING-SUSPECT"], d["UNRESOLVED"], tot))
    lines.append("")
    lines.append("## By precinct")
    lines.append("")
    lines.append("| precinct | BUILT | VACANT | PARKING-SUSPECT | UNRESOLVED | total |")
    lines.append("|---|---:|---:|---:|---:|---:|")
    for pr in sorted(precinct_status):
        d = precinct_status[pr]
        tot = sum(d.values())
        lines.append("| %s | %d | %d | %d | %d | %d |" % (
            pr or "(unassigned)", d["BUILT"], d["VACANT"], d["PARKING-SUSPECT"], d["UNRESOLVED"], tot))
    lines.append("")
    lines.append("## Demolition-band cross-tab (frozen inputs 5-6 only)")
    lines.append("")
    lines.append("- Wrecking-placement pin10 in deeds wave1: %d (all in axis)." % len(wreck))
    lines.append("- Teardown-lot cohort = wrecking pin10 that are VACANT: %d (VACANT anchor EMPTY)." % len(teardown))
    lines.append("- Band years from t13-year-contrast.csv (28 rows, 1999-2026); counted, no causal claim.")
    lines.append("")
    lines.append("| year | wrecking_permits_n | description_demolition_permits_n | teardown_lot_pins_n |")
    lines.append("|---|---:|---:|---:|")
    for r in t13:
        lines.append("| %s | %s | %s | %d |" % (
            r["year"], r["wrecking_permits_n"], r["description_demolition_permits_n"], len(teardown)))
    lines.append("")
    lines.append("## OPEN (named, never fabricated here)")
    lines.append("")
    lines.append("- No vacant-land class source reachable; no parking-indicative class source.")
    lines.append("- e14 parking fields retired (not frozen; parking 0/1553, parkingsf 5/1553 nonblank).")
    lines.append("- No land-use / improvement / market layer; parking is a proxy only.")
    lines.append("- e19 per-PIN condition onsets: no artifact at disk (aggregate e19_transitions_n")
    lines.append("  exists in input 6); named secondary view, not computed.")
    lines.append("- Footprint vintage gaps: missing footprint on a built-class parcel is a layer")
    lines.append("  artifact; residual ambiguity counted (defect 1).")
    lines.append("- Vacant-class tax status can lag actual use (defect 3).")
    lines.append("")
    summary_path = os.path.join(OUT, "v2-summary.md")
    with open(summary_path, "w", newline="") as f:
        f.write("\n".join(lines) + "\n")

    for label, path in (
        ("v2-class-census.csv", census_path),
        ("v2-vacant-parcels.csv", vacant_path),
        ("v2-parking-parcels.csv", parking_path),
        ("v2-summary.md", summary_path),
    ):
        n = sum(1 for _ in open(path, newline="")) - 1 if path.endswith(".csv") else sum(1 for _ in open(path))
        print("%s rows=%d sha256=%s" % (label, n, sha256(path)))
    print("status_counts=%s below_threshold=%d wreck=%d teardown=%d" % (
        dict(status_count), below, len(wreck), len(teardown)))


if __name__ == "__main__":
    main()
