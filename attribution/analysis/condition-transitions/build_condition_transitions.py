import csv
import hashlib
import os
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "attribution", "analysis", "condition-transitions")
MANIFEST = os.path.join(ROOT, "attribution", "analysis", "wave-manifest.csv")

CHAR = "attribution/captures/e13-reschar-ward-universe.csv"
OWNER = "dossier-2e/dossier-work/d-ownership/owner_year.csv"
PERMIT = "attribution/captures/e5-permits-ward44.csv"

SHA_PIN = {
    CHAR: "84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662",
    OWNER: "ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392",
    PERMIT: "554c8289ea13ba2d29d8f5af0caa0419b74fec782c7d7e5c8e15f0284897a66e",
}
ROWS_PIN = {CHAR: 83588, OWNER: 407797, PERMIT: 18336}

BLANK = "BLANK"
WITH = "WITH-EVENTS"
WITHOUT = "WITHOUT-EVENTS"
B_WITH = "PINS-WITH-EVENTS"
B_WITHOUT = "PINS-WITHOUT-EVENTS"
B_NONE = "PINS-NO-EVENTS"

PANEL_HEADER = ["axis", "value", "pins", "snapshots", "years", "n"]
TRANS_HEADER = ["record_type", "pin10", "cdu_from", "cdu_to", "prior_snapshot_year",
                "change_year", "event_bucket", "owner_event_status",
                "nearest_owner_change_year", "owner_distance_years",
                "permit_event_status", "nearest_permit_year", "permit_distance_years",
                "event_type", "distance_years", "n"]
RENO_HEADER = ["record_type", "pin10", "year", "n"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_inputs():
    shas = {}
    for rel, pinned in SHA_PIN.items():
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            raise SystemExit("INPUT-MISSING-STOP: " + rel)
        actual = sha256(path)
        if actual != pinned:
            raise SystemExit("SHA-MISMATCH-STOP: " + rel + " " + actual)
        shas[rel] = actual
    for rel, expected in ROWS_PIN.items():
        n = sum(1 for _ in open(os.path.join(ROOT, rel), encoding="utf-8")) - 1
        if n != expected:
            raise SystemExit("ROW-COUNT-STOP: " + rel + " " + str(n))
    return shas


def load(path):
    with open(os.path.join(ROOT, path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return path


def year_of(value):
    return str(int(float(value)))


def panel():
    groups = defaultdict(list)
    metrics = Counter()
    for r in load(CHAR):
        if len(r["pin"]) != 14:
            metrics["PIN-LENGTH-FAIL"] += 1
            continue
        if not r["year"]:
            metrics["YEAR-BLANK"] += 1
            continue
        if "." in r["year"]:
            metrics["YEAR-DECIMAL-NORMALIZED"] += 1
        year = year_of(r["year"])
        card = float(r["card"]) if r["card"] else float("inf")
        groups[(r["pin"][:10], year)].append((card, r["row_id"], r))
    snapshots = {}
    for key, rows in groups.items():
        rows.sort(key=lambda x: (x[0], x[1]))
        if len(rows) > 1:
            metrics["MULTICARD-GROUP"] += 1
        if not any(row[0] == 1 for row in rows):
            metrics["NO-CARD-1-GROUP"] += 1
        picked = rows[0][2]
        attrs = (picked["cdu"] or BLANK, picked["char_repair_cnd"] or BLANK,
                 picked["char_renovation"] or BLANK)
        for col, idx in (("cdu", 0), ("char_repair_cnd", 1), ("char_renovation", 2)):
            if len({row[2][col] or BLANK for row in rows}) > 1:
                metrics[col + "-CONFLICT-GROUP"] += 1
        snapshots[key] = attrs
    by_pin = defaultdict(list)
    for (pin10, year), attrs in snapshots.items():
        by_pin[pin10].append((int(year), attrs))
    for pin10 in by_pin:
        by_pin[pin10].sort(key=lambda x: x[0])
    metrics["DISTINCT-PIN10"] = len(by_pin)
    metrics["DISTINCT-SNAPSHOTS"] = len(snapshots)

    panel_rows = []
    for label, threshold in (("TOTAL", 0), ("GE5", 5), ("GE10", 10), ("GE20", 20)):
        cohort = [p for p, ys in by_pin.items() if len(ys) >= threshold]
        n_snap = sum(len(by_pin[p]) for p in cohort)
        panel_rows.append(["PANEL", label, len(cohort), n_snap, "", len(cohort)])

    by_year = defaultdict(list)
    for (pin10, year) in snapshots:
        by_year[int(year)].append(pin10)
    for year in range(min(by_year), max(by_year) + 1):
        pins = by_year.get(year, [])
        panel_rows.append(["YEAR-COVERAGE", str(year), len(set(pins)), len(pins),
                           str(year), len(pins)])
    for pin10 in sorted(by_pin):
        years = [str(y) for y, _ in by_pin[pin10]]
        panel_rows.append(["PIN-COVERAGE", pin10, 1, len(years), ";".join(years), len(years)])
    for label in ("PIN-LENGTH-FAIL", "YEAR-BLANK", "YEAR-DECIMAL-NORMALIZED",
                  "MULTICARD-GROUP", "NO-CARD-1-GROUP", "cdu-CONFLICT-GROUP",
                  "char_repair_cnd-CONFLICT-GROUP", "char_renovation-CONFLICT-GROUP"):
        panel_rows.append(["FORMAT-ARTIFACT", label, "", "", "", metrics[label]])
    return by_pin, metrics, panel_rows


def transition_matrix(by_pin, column):
    counts = Counter()
    for years in by_pin.values():
        for i in range(len(years) - 1):
            counts[(years[i][1][column], years[i + 1][1][column])] += 1
    rows = [[a, b, n] for (a, b), n in sorted(counts.items())]
    return rows, counts, sum(counts.values())


def owner_events():
    per_pin = defaultdict(list)
    metrics = Counter()
    with open(os.path.join(ROOT, OWNER), newline="", encoding="utf-8") as f:
        for index, r in enumerate(csv.DictReader(f)):
            name = r["owner_name"]
            if name == "" or name == BLANK:
                metrics["BLANK-OWNER-ROW"] += 1
                continue
            per_pin[r["pin10"]].append((int(year_of(r["year"])), index, name))
    event_years = {}
    for pin10, rows in per_pin.items():
        rows.sort(key=lambda x: (x[0], x[1]))
        events = set()
        for prev, cur in zip(rows, rows[1:]):
            metrics["ADJACENT-PAIR"] += 1
            if prev[2] != cur[2]:
                metrics["ADJACENT-CHANGE"] += 1
                if prev[0] == cur[0]:
                    metrics["SAME-YEAR-CHANGE"] += 1
                events.add(cur[0])
        event_years[pin10] = events
    metrics["PINS-WITH-OWNER-EVENT"] = sum(1 for v in event_years.values() if v)
    metrics["OWNER-EVENT-YEAR-INCIDENCE"] = sum(len(v) for v in event_years.values())
    return event_years, metrics


def permit_events():
    per_pin = defaultdict(set)
    metrics = Counter()
    with open(os.path.join(ROOT, PERMIT), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            raw = r["pin_list"]
            if not raw:
                metrics["BLANK-PIN-LIST"] += 1
                continue
            metrics["NONBLANK-PIN-LIST"] += 1
            for token in raw.replace("|", " ").split():
                if len(token) == 10 and token.isdigit():
                    year = r["issue_date"][:4]
                    if year.isdigit():
                        per_pin[token].add(int(year))
                    else:
                        metrics["BLANK-ISSUE-YEAR"] += 1
                    metrics["PIN-TOKEN-ACCEPTED"] += 1
                else:
                    metrics["PIN-TOKEN-REJECTED"] += 1
    metrics["PINS-WITH-PERMIT-EVENT"] = sum(1 for v in per_pin.values() if v)
    metrics["PERMIT-EVENT-YEAR-INCIDENCE"] = sum(len(v) for v in per_pin.values())
    return per_pin, metrics


def nearest(change_year, event_years):
    if not event_years:
        return "", "", WITHOUT
    target = min(sorted(event_years), key=lambda y: (abs(change_year - y), y))
    return str(target), str(abs(change_year - target)), WITH


def cdu_changes(by_pin):
    out = []
    for pin10 in sorted(by_pin):
        years = by_pin[pin10]
        for i in range(len(years) - 1):
            if years[i][1][0] != years[i + 1][1][0]:
                out.append((pin10, years[i][0], years[i][1][0], years[i + 1][1][0],
                            years[i + 1][0]))
    return out


def timing_rows(changes, owner_years, permit_years):
    rows = []
    cells = Counter()
    for pin10, prior_year, cdu_from, cdu_to, change_year in changes:
        own = owner_years.get(pin10, set())
        perm = permit_years.get(pin10, set())
        oy, od, os_ = nearest(change_year, own)
        py, pd, ps = nearest(change_year, perm)
        bucket = B_WITH if (own or perm) else B_NONE
        rows.append(["TRANSITION", pin10, cdu_from, cdu_to, str(prior_year),
                     str(change_year), bucket, os_, oy, od, ps, py, pd, "", "", 1])
        for event_type, events, distance in (("OWNER-CHANGE", own, od),
                                              ("PERMIT", perm, pd)):
            if events:
                cells[(event_type, B_WITH, distance)] += 1
            elif own or perm:
                cells[(event_type, B_WITHOUT, "NA")] += 1
            else:
                cells[(event_type, B_NONE, "NA")] += 1
    for (event_type, bucket, distance), n in sorted(cells.items()):
        rows.append(["CELL", "", "", "", "", "", bucket, "", "", "", "", "", "",
                     event_type, distance, n])
    return rows, cells


def renovation_rows(by_pin):
    first_years = {}
    for pin10, years in by_pin.items():
        for year, attrs in years:
            if attrs[2] == "Yes":
                first_years[pin10] = year
                break
    onsets = Counter(first_years.values())
    rows = []
    for pin10 in sorted(first_years):
        rows.append(["FIRST-YES-PIN", pin10, str(first_years[pin10]), 1])
    for year in range(min(y for _, ys in by_pin.items() for y, _ in ys),
                      max(y for _, ys in by_pin.items() for y, _ in ys) + 1):
        rows.append(["ONSET-YEAR", "", str(year), onsets.get(year, 0)])
    rows.append(["ONSET-YEAR", "", BLANK, sum(1 for ys in by_pin.values()
                 if all(a[2] != "Yes" for _, a in ys))])
    rows.append(["ONSET-YEAR", "", "TOTAL", len(first_years)])
    return rows, first_years


def build():
    input_shas = verify_inputs()
    os.makedirs(OUT, exist_ok=True)
    by_pin, panel_metrics, panel_rows = panel()
    cdu_rows, cdu_counts, cdu_total = transition_matrix(by_pin, 0)
    repair_rows, repair_counts, repair_total = transition_matrix(by_pin, 1)
    owner_years, owner_metrics = owner_events()
    permit_years, permit_metrics = permit_events()
    changes = cdu_changes(by_pin)
    timing, cells = timing_rows(changes, owner_years, permit_years)
    reno, first_years = renovation_rows(by_pin)

    paths = {
        "e19-panel-census.csv": write_csv("e19-panel-census.csv", PANEL_HEADER, panel_rows),
        "e19-cdu-transition-matrix.csv": write_csv(
            "e19-cdu-transition-matrix.csv", ["cdu_from", "cdu_to", "n"], cdu_rows),
        "e19-repair-transition-matrix.csv": write_csv(
            "e19-repair-transition-matrix.csv", ["repair_from", "repair_to", "n"], repair_rows),
        "e19-transition-event-timing.csv": write_csv(
            "e19-transition-event-timing.csv", TRANS_HEADER, timing),
        "e19-renovation-onsets.csv": write_csv(
            "e19-renovation-onsets.csv", RENO_HEADER, reno),
    }
    panel_path = paths["e19-panel-census.csv"]

    if not os.path.isfile(MANIFEST):
        with open(MANIFEST, "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerow([
                "slice_id", "scope", "dataset_id", "endpoint", "query_template",
                "fields", "chunk_count", "captured_at", "file", "sha256", "row_count"])
    with open(MANIFEST, newline="", encoding="utf-8") as f:
        existing = list(csv.DictReader(f))
    if not any(r["slice_id"] == "E19-CONDTRANS" for r in existing):
        with open(MANIFEST, "a", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerow([
                "E19-CONDTRANS", "ANALYSIS", "ATTR-ANA-E19", "", "",
                ";".join(PANEL_HEADER), 1, "2026-11-25",
                os.path.relpath(panel_path, ROOT), sha256(panel_path), len(panel_rows)])
        existing.append({"slice_id": "E19-CONDTRANS"})

    output_shas = {k: sha256(p) for k, p in paths.items()}
    output_shas["attribution/analysis/wave-manifest.csv"] = sha256(MANIFEST)
    return {
        "input_shas": input_shas,
        "output_shas": output_shas,
        "output_rows": {k: len(v) for k, v in (
            ("e19-panel-census.csv", panel_rows),
            ("e19-cdu-transition-matrix.csv", cdu_rows),
            ("e19-repair-transition-matrix.csv", repair_rows),
            ("e19-transition-event-timing.csv", timing),
            ("e19-renovation-onsets.csv", reno),
            ("attribution/analysis/wave-manifest.csv", existing))},
        "panel_metrics": dict(panel_metrics),
        "cdu_counts": {"pairs": len(cdu_counts), "transitions": cdu_total,
                       "changed": len(changes)},
        "repair_counts": {"pairs": len(repair_counts), "transitions": repair_total},
        "owner_metrics": dict(owner_metrics),
        "permit_metrics": dict(permit_metrics),
        "cells": {"/".join(k): v for k, v in sorted(cells.items())},
        "reno": {"pins_with_first_yes": len(first_years),
                 "first_yes_min": min(first_years.values()) if first_years else None,
                 "first_yes_max": max(first_years.values()) if first_years else None},
        "cdu_rows": cdu_rows,
        "repair_rows": repair_rows,
    }


if __name__ == "__main__":
    r = build()
    for k, v in r["output_shas"].items():
        print(k, v, r["output_rows"][k])
    print("PANEL", r["panel_metrics"])
    print("CDU", r["cdu_counts"], "REPAIR", r["repair_counts"])
    print("OWNER", r["owner_metrics"])
    print("PERMIT", r["permit_metrics"])
    print("CELLS", r["cells"])
    print("RENO", r["reno"])
