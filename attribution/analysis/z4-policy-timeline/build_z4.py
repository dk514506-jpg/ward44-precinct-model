#!/usr/bin/env python3
"""Deterministic builder for Seat Z4 policy-timeline artifacts.

Reads the frozen Z3 matters index only. No network. Derived CSVs are
written with a fixed header, fixed sort order and LF line endings so a
re-run is byte-identical.
"""
import csv
import collections
import os

STAGE = os.path.dirname(os.path.abspath(__file__))
ATTRIB = os.path.dirname(os.path.dirname(STAGE))
INDEX = os.path.join(ATTRIB, "captures", "z3-elms-timeline-v1", "z3-matters-index.csv")

ASSIGN_COLS = [
    "MATTER-KEY", "survivor_recordNumber", "tenure", "zoning_related", "zoning_basis",
    "zoning_true_any_row", "timeline_status", "year", "year_basis",
    "final_action_date_or_empty", "status", "introduction_date",
    "sponsor_membership", "filing_sponsor", "refil_of_rows",
]
SERIES_COLS = [
    "tenure", "year", "year_basis", "zoning_related", "timeline_status",
    "matter_key_n", "sponsor_membership_n", "filing_sponsor_n", "refil_of_n",
]
CENSUS_COLS = [
    "zoning_related", "timeline_status", "matter_key_n",
    "sponsor_membership_n", "filing_sponsor_n", "refil_of_n",
]


def fa_present(r):
    return not r["TIMELINE-ANCHOR"].startswith("EMPTY:")


def is_final(r):
    return r["status"] == "90-Final"


def status_class(r):
    if fa_present(r) and is_final(r):
        return "ENACTED"
    if not fa_present(r) and not is_final(r):
        return "PENDING"
    return "OTHER"


def tenure_of(r):
    return "TUNNEY-2003-2023" if r["sponsor_name"] == "Tunney, Thomas" else "LAWSON-2023-2026"


def year_of(r):
    return r["TIMELINE-ANCHOR"][:4] if fa_present(r) else r["fileYear"]


def year_basis_of(r):
    return "FINAL-ACTION" if fa_present(r) else "FILING"


def write_csv(name, cols, rows):
    path = os.path.join(STAGE, name)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        w.writerows(rows)
    return path


def main():
    with open(INDEX, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    by_mk = collections.defaultdict(list)
    for r in rows:
        by_mk[r["MATTER-KEY"]].append(r)

    assignments = []
    for mk in sorted(by_mk):
        rr = by_mk[mk]
        named = set(r["REFIL-OF"] for r in rr if r["REFIL-OF"])
        if named:
            assert len(named) == 1, (mk, named)
            survivor = named.pop()
        else:
            recs = set(r["recordNumber"] for r in rr)
            assert len(recs) == 1, (mk, recs)
            survivor = recs.pop()
        sv = [r for r in rr if r["recordNumber"] == survivor]
        rep = next((r for r in sv if r["FILTER"] == "SPONSOR-MEMBERSHIP"), sv[0])
        sig = set((r["TIMELINE-ANCHOR"], r["status"], r["ZONING-RELATED"], r["fileYear"]) for r in sv)
        assert len(sig) == 1, ("survivor rows disagree", mk, sig)
        assignments.append([
            mk, survivor, tenure_of(rep), rep["ZONING-RELATED"], rep["ZONING-BASIS"],
            "TRUE" if any(r["ZONING-RELATED"] == "TRUE" for r in rr) else "FALSE",
            status_class(rep), year_of(rep), year_basis_of(rep), rep["TIMELINE-ANCHOR"],
            rep["status"], rep["introductionDate"],
            1 if any(r["FILTER"] == "SPONSOR-MEMBERSHIP" for r in sv) else 0,
            1 if any(r["FILTER"] == "FILING-SPONSOR" for r in sv) else 0,
            sum(1 for r in rr if r["REFIL-OF"]),
        ])
    write_csv("z4-matter-key-assignment.csv", ASSIGN_COLS, assignments)

    agg = collections.defaultdict(lambda: [0, 0, 0, 0])
    cens = collections.defaultdict(lambda: [0, 0, 0, 0])
    for a in assignments:
        ten, yr, yb, zon, sts = a[2], a[7], a[8], a[3], a[6]
        sm, fs, rf = a[12], a[13], a[14]
        k = (ten, yr, yb, zon, sts)
        agg[k][0] += 1
        agg[k][1] += sm
        agg[k][2] += fs
        agg[k][3] += rf
        c = (zon, sts)
        cens[c][0] += 1
        cens[c][1] += sm
        cens[c][2] += fs
        cens[c][3] += rf
    series_rows = []
    for k in sorted(agg):
        v = agg[k]
        series_rows.append([k[0], k[1], k[2], k[3], k[4], v[0], v[1], v[2], v[3]])
    write_csv("z4-zoning-series.csv", SERIES_COLS, series_rows)

    census_rows = []
    for zon in ["TRUE", "FALSE"]:
        for sts in ["ENACTED", "PENDING", "OTHER"]:
            v = cens[(zon, sts)]
            census_rows.append([zon, sts, v[0], v[1], v[2], v[3]])
    write_csv("z4-classification-census.csv", CENSUS_COLS, census_rows)

    print("index rows", len(rows), "distinct MATTER-KEY", len(assignments))
    print("assignment flags: sponsor", sum(a[12] for a in assignments),
          "filing", sum(a[13] for a in assignments),
          "refil_of rows", sum(a[14] for a in assignments))
    print("series rows", len(series_rows), "census cells", len(census_rows))
    for row in census_rows:
        print("  CENSUS", row)


if __name__ == "__main__":
    main()
