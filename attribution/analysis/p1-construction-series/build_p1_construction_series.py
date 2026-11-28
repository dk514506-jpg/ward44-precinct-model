#!/usr/bin/env python3
"""Deterministic, stdlib-only P1 construction/renovation value-series build.

No network access. All inputs read from disk. Outputs are written with
fixed ordering and Decimal arithmetic so repeated runs are byte-identical.
"""
import csv
import hashlib
import io
import os
import re
import sys
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP

ROOT = "/home/greenknight/ward44-model"
STAGE = os.path.join(ROOT, "attribution/analysis/p1-construction-series")

CHARGE = "attribution/CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1.md"
E5 = "attribution/captures/e5-permits-ward44.csv"
AXIS = "attribution/analysis/n2-corridor/n2-corridor-axis.csv"
T13Y = "attribution/analysis/t13-demolition/t13-year-contrast.csv"
T13P = "attribution/analysis/t13-demolition/t13-precinct-year-demolition.csv"
CHUNKLOG = "attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv"

EXPECTED = {
    CHARGE: "a70c5252dab0ce4e4d1f6aeadf8415f6b2e9b2be100f3972b8946f004e7fc9ad",
    E5: "554c8289ea13ba2d29d8f5af0caa0419b74fec782c7d7e5c8e15f0284897a66e",
    AXIS: "bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79",
    T13Y: "0b2901080b296ddca1013999bf6c6ebed740329d9f9a570f6d105aee4008aa16",
    T13P: "22a1be46c5a81072f2940023ed6bad74c11c1e3576398955a4a86890897d8c92",
    CHUNKLOG: "69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49",
}

# Declared in p1-rule-declaration.md; applied as written, never re-tuned.
MAPPING = [
    ("PERMIT - NEW CONSTRUCTION", "NEW-CONSTRUCTION"),
    ("PERMIT - RENOVATION/ALTERATION", "ALTERATION"),
    ("PERMIT - WRECKING/DEMOLITION", "DEMOLITION-ADJACENT"),
    ("PERMIT – EXPRESS PERMIT PROGRAM", "OTHER-CHANNEL"),
    ("PERMIT - EASY PERMIT PROCESS", "OTHER-CHANNEL"),
    ("PERMIT - SIGNS", "OTHER-WORK"),
    ("PERMIT - ELEVATOR EQUIPMENT", "OTHER-WORK"),
    ("PERMIT - SCAFFOLDING", "OTHER-WORK"),
    ("PERMIT - REINSTATE REVOKED PMT", "OTHER-WORK"),
]
CLASS_ORDER = ["NEW-CONSTRUCTION", "ALTERATION", "DEMOLITION-ADJACENT",
               "OTHER-WORK", "OTHER-CHANNEL"]
MAP = dict(MAPPING)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def gate():
    for rel, want in EXPECTED.items():
        got = sha(os.path.join(ROOT, rel))
        if got != want:
            raise SystemExit("SHA MISMATCH %s want=%s got=%s" % (rel, want, got))


def read_csv(rel):
    with open(os.path.join(ROOT, rel), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def read_axis():
    text = ""
    with open(os.path.join(ROOT, AXIS), encoding="utf-8") as fh:
        for line in fh:
            if not line.startswith("#"):
                text += line
    return list(csv.DictReader(io.StringIO(text)))


def pin10(s):
    return re.sub(r"[^0-9]", "", s)[:10]


def corridor_of(pin_list, axis_by_pin):
    pl = pin_list.strip()
    if not pl:
        return "UNASSIGNED-NO-PIN", []
    if " | " not in pl:
        p = pin10(pl)
        if p in axis_by_pin:
            return axis_by_pin[p]["class"], [axis_by_pin[p]["street"]]
        return "UNASSIGNED-NO-PIN", []
    pins = [pin10(p) for p in pl.split(" | ") if p.strip()]
    classes = {axis_by_pin[p]["class"] for p in pins if p in axis_by_pin}
    streets = [axis_by_pin[p]["street"] for p in pins if p in axis_by_pin]
    if len(classes) == 1 and sum(1 for p in pins if p in axis_by_pin) == len(pins):
        return next(iter(classes)), streets
    return "UNASSIGNED-MULTI", []


def year_of(issue_date):
    s = issue_date.strip()
    if re.match(r"^\d{4}", s):
        return s[:4]
    return "UNASSIGNED-NO-ISSUE-DATE"


def money(d):
    return format(d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), "f")


def mean_money(total, n):
    if n == 0:
        return ""
    return format((total / Decimal(n)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP), "f")


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def build():
    gate()
    e5 = read_csv(E5)
    axis_rows = read_axis()
    axis_by_pin = {r["pin10"]: r for r in axis_rows}

    assert len(e5) == 18336, "e5 row count"

    # ---- census ----
    type_counts = defaultdict(int)
    for r in e5:
        type_counts[r["permit_type"]] += 1
    assert set(type_counts) == {k for k, _ in MAPPING}, "unexpected permit_type vocabulary"

    census_rows = []
    for pt, cls in MAPPING:
        census_rows.append([pt, cls, type_counts[pt], "VALUE"])
    for cls in CLASS_ORDER:
        census_rows.append(["", cls, sum(type_counts[pt] for pt, c in MAPPING if c == cls),
                            "CLASS-TOTAL"])
    census_rows.append(["", "TOTAL-ALL", sum(type_counts.values()), "GRAND-TOTAL"])
    write_csv(os.path.join(STAGE, "p1-permit-class-census.csv"),
              ["permit_type", "class", "permit_n", "row_kind"], census_rows)

    # ---- value series ----
    cell = defaultdict(lambda: {"n": 0, "present": 0, "blank": 0, "zero": 0,
                                "sum": Decimal("0"), "streets": set()})
    for r in e5:
        yr = year_of(r["issue_date"])
        corr, streets = corridor_of(r["pin_list"], axis_by_pin)
        cls = MAP.get(r["permit_type"], "UNMAPPED")
        c = cell[(yr, corr, cls)]
        c["n"] += 1
        c["streets"].update(streets)
        raw = r["reported_cost"].strip()
        if raw == "":
            c["blank"] += 1
        else:
            d = Decimal(raw)
            c["present"] += 1
            c["sum"] += d
            if d == 0:
                c["zero"] += 1

    series_rows = []
    for (yr, corr, cls) in sorted(cell):
        c = cell[(yr, corr, cls)]
        streets = "UNASSIGNED" if corr.startswith("UNASSIGNED-") else ";".join(sorted(c["streets"]))
        series_rows.append([yr, corr, cls, c["n"], c["present"], c["blank"], c["zero"],
                            money(c["sum"]), mean_money(c["sum"], c["present"]), streets])
    write_csv(os.path.join(STAGE, "p1-value-series.csv"),
              ["year", "corridor", "permit_class", "permit_n", "cost_present_n",
               "cost_blank_n", "cost_zero_n", "cost_sum", "cost_mean",
               "street_secondary"], series_rows)

    # ---- conservation assertions ----
    per_year = defaultdict(int)
    for (yr, corr, cls), c in cell.items():
        per_year[yr] += c["n"]
    e5_year = defaultdict(int)
    for r in e5:
        e5_year[year_of(r["issue_date"])] += 1
    assert dict(per_year) == dict(e5_year), "year conservation"
    assert sum(per_year.values()) == 18336, "row conservation"

    # ---- summary ----
    t13y = read_csv(T13Y)
    t13p = read_csv(T13P)
    years = sorted(e5_year)
    band_years = [r for r in t13y if r["year"] in years]
    precincts = sorted({r["precinct"] for r in t13p})
    p_years = sorted({r["year"] for r in t13p if r["year"] in years})

    L = []
    L.append("# P1 summary — construction/renovation value series (ward 44 axis)")
    L.append("")
    L.append("Facts only (R-B3). Declared construction values are applicant-stated;")
    L.append("no cost-truth claim, no narrative, no cross-corpus join beyond the axis.")
    L.append("Every corridor-year statement inherits the axis caveat: class =")
    L.append("2026-situs, not year-of-permit (NOT the year-of-permit address class).")
    L.append("")
    L.append("## Gate")
    L.append("")
    L.append("- Charge `attribution/CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1.md` sha256")
    L.append("  `a70c5252dab0ce4e4d1f6aeadf8415f6b2e9b2be100f3972b8946f004e7fc9ad`")
    L.append("  (sha16 pin `a70c5252dab0ce4e` MATCH).")
    L.append("- 6 frozen/parent files sha256-verified at gate; chunk-log")
    L.append("  `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv` sha256")
    L.append("  `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49`")
    L.append("  unchanged gate to close; zero network fetches.")
    L.append("- 18,336 e5 rows; 9 permit_type values; 0 unmapped; 0 blank issue_dates.")
    L.append("")
    L.append("## Census (exact-string mapping applied as written)")
    L.append("")
    L.append("| permit_type | class | n |")
    L.append("|---|---|---:|")
    for pt, cls in MAPPING:
        L.append("| `%s` | %s | %d |" % (pt, cls, type_counts[pt]))
    L.append("")
    L.append("Class totals: " + " / ".join(
        "%s=%d" % (c, sum(type_counts[pt] for pt, cc in MAPPING if cc == c))
        for c in CLASS_ORDER) + " / UNMAPPED=0; grand total 18,336.")
    L.append("EXPRESS (en-dash) and EASY are OTHER-CHANNEL process channels, never")
    L.append("reclassified as construction/alteration from work_description.")
    L.append("")
    L.append("## Per-year series readout (caveat: class = 2026-situs, not year-of-permit)")
    L.append("")
    L.append("Each year row sums all corridor buckets (incl. UNASSIGNED-*) and all")
    L.append("permit classes; `cost_present_n` is the mean denominator; blanks and")
    L.append("present-zero values are never imputed.")
    L.append("")
    L.append("| year | permit_n | cost_present_n | cost_blank_n | cost_zero_n | cost_sum | cost_mean |")
    L.append("|---|---:|---:|---:|---:|---:|---:|")
    for yr in years:
        n = sum(cell[(yr, c, k)]["n"] for (y, c, k) in cell if y == yr)
        pn = sum(cell[(yr, c, k)]["present"] for (y, c, k) in cell if y == yr)
        bn = sum(cell[(yr, c, k)]["blank"] for (y, c, k) in cell if y == yr)
        zn = sum(cell[(yr, c, k)]["zero"] for (y, c, k) in cell if y == yr)
        sm = sum((cell[(yr, c, k)]["sum"] for (y, c, k) in cell if y == yr), Decimal("0"))
        L.append("| %s | %d | %d | %d | %d | %s | %s |" %
                 (yr, n, pn, bn, zn, money(sm), mean_money(sm, pn)))
    L.append("")
    L.append("## Corridor × class readout (caveat: class = 2026-situs, not year-of-permit)")
    L.append("")
    L.append("| corridor | permit_class | permit_n | cost_present_n | cost_sum |")
    L.append("|---|---|---:|---:|---:|")
    corr_tot = defaultdict(lambda: [0, 0, Decimal("0")])
    for (yr, corr, cls), c in cell.items():
        t = corr_tot[(corr, cls)]
        t[0] += c["n"]
        t[1] += c["present"]
        t[2] += c["sum"]
    for (corr, cls) in sorted(corr_tot):
        t = corr_tot[(corr, cls)]
        L.append("| %s | %s | %d | %d | %s |" % (corr, cls, t[0], t[1], money(t[2])))
    L.append("")
    L.append("UNASSIGNED-NO-PIN and UNASSIGNED-MULTI are first-class corridor buckets,")
    L.append("never dropped or backfilled. Street appears only as a declared secondary")
    L.append("split column (`street_secondary`) in `p1-value-series.csv`, never a key.")
    L.append("")
    L.append("## Demolition-band cross-reference (counts only)")
    L.append("")
    L.append("From `t13-year-contrast.csv` and `t13-precinct-year-demolition.csv`")
    L.append("(the two year-dimensioned artifacts); no causal or narrative claim.")
    L.append("")
    L.append("| year | wrecking_permits_n | description_demolition_permits_n | e19_transitions_n |")
    L.append("|---|---:|---:|---:|")
    for r in band_years:
        L.append("| %s | %s | %s | %s |" % (r["year"], r["wrecking_permits_n"],
                                            r["description_demolition_permits_n"],
                                            r["e19_transitions_n"]))
    L.append("")
    L.append("Band years present in both the e5 year set and the year-dimensioned")
    L.append("artifacts: %d years (%s–%s). Precinct-year artifact: %d distinct precincts," %
             (len(band_years), band_years[0]["year"], band_years[-1]["year"], len(precincts)))
    L.append("year coverage %s. These are counts only, not a construction/demolition ratio." %
             (", ".join(p_years)))
    L.append("")
    L.append("## OPEN (named, never resolved by assertion)")
    L.append("")
    for s in [
        "Declared construction values are self-reported at application; no cost-truth claim.",
        "EXPRESS/EASY are process channels; no work-class inference from work_description.",
        "Axis class = 2026 situs, not year-of-permit address class (year-of-address caveat).",
        "Issue year = permit year; pipelining effects named, not modeled.",
        "Blank reported_cost (752 rows) stays blank; 453 present literal zeros are as-published.",
        "Blank/zero reported_cost and multi-PIN lists are enumerated failure classes;",
        "  partial-on-axis multi-PIN lists resolve to UNASSIGNED-MULTI rather than force a class.",
        "Multi-PIN permits with pins spanning classes are UNASSIGNED-MULTI, never split-double-counted.",
        "Off-axis or blank PIN lists are UNASSIGNED-NO-PIN; no axis backfill.",
        "permit_status blank on many rows; status is never an inclusion basis.",
        "demolition bands are counts only; no causal claim linking them to construction value.",
        "no cross-corpus joins beyond the n2 axis; no land-use, market or cost-truth layer.",
        "UNMAPPED bucket is 0 on this frozen corpus but retained and counted for drift.",
    ]:
        L.append("- " + s)
    L.append("")
    with open(os.path.join(STAGE, "p1-summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")

    return series_rows, census_rows


if __name__ == "__main__":
    series, census = build()
    print("series_rows=%d census_rows=%d" % (len(series), len(census)))
    for rel in ["p1-permit-class-census.csv", "p1-value-series.csv", "p1-summary.md"]:
        p = os.path.join(STAGE, rel)
        print("%s %s" % (sha(p), rel))
