#!/usr/bin/env python3
"""Independent stdlib verifier for P1 outputs. Re-derives from frozen inputs.

Does not import the build script. Any failure exits non-zero.
"""
import csv
import hashlib
import io
import os
import re
import sys
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_HALF_UP

ROOT = "/home/greenknight/ward44-model"
STAGE = os.path.join(ROOT, "attribution/analysis/p1-construction-series")
PINS = {
    "attribution/CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1.md":
        "a70c5252dab0ce4e4d1f6aeadf8415f6b2e9b2be100f3972b8946f004e7fc9ad",
    "attribution/captures/e5-permits-ward44.csv":
        "554c8289ea13ba2d29d8f5af0caa0419b74fec782c7d7e5c8e15f0284897a66e",
    "attribution/analysis/n2-corridor/n2-corridor-axis.csv":
        "bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79",
    "attribution/analysis/t13-demolition/t13-year-contrast.csv":
        "0b2901080b296ddca1013999bf6c6ebed740329d9f9a570f6d105aee4008aa16",
    "attribution/analysis/t13-demolition/t13-precinct-year-demolition.csv":
        "22a1be46c5a81072f2940023ed6bad74c11c1e3576398955a4a86890897d8c92",
    "attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv":
        "69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49",
}
RULE_SHA = "9756d3ff077dd7d2b648ceef97f69619cd5fa450f1bbfc0cd7a3386bc470d67e"
EXPECTED_COUNTS = {
    "PERMIT - NEW CONSTRUCTION": 975,
    "PERMIT - RENOVATION/ALTERATION": 3786,
    "PERMIT - WRECKING/DEMOLITION": 653,
    "PERMIT – EXPRESS PERMIT PROGRAM": 5456,
    "PERMIT - EASY PERMIT PROCESS": 4395,
    "PERMIT - SIGNS": 1945,
    "PERMIT - ELEVATOR EQUIPMENT": 630,
    "PERMIT - SCAFFOLDING": 364,
    "PERMIT - REINSTATE REVOKED PMT": 132,
}
CLS = {
    "PERMIT - NEW CONSTRUCTION": "NEW-CONSTRUCTION",
    "PERMIT - RENOVATION/ALTERATION": "ALTERATION",
    "PERMIT - WRECKING/DEMOLITION": "DEMOLITION-ADJACENT",
    "PERMIT – EXPRESS PERMIT PROGRAM": "OTHER-CHANNEL",
    "PERMIT - EASY PERMIT PROCESS": "OTHER-CHANNEL",
    "PERMIT - SIGNS": "OTHER-WORK",
    "PERMIT - ELEVATOR EQUIPMENT": "OTHER-WORK",
    "PERMIT - SCAFFOLDING": "OTHER-WORK",
    "PERMIT - REINSTATE REVOKED PMT": "OTHER-WORK",
}
AXIS_CLASSES = {"CORRIDOR-COMMERCIAL", "OTHER", "RESIDENTIAL-STREET",
                "UNCLASSIFIABLE-ADDRESS"}
COMMON_CLASSES = set(CLS.values()) | {"UNMAPPED"}

passes = []
fails = []


def check(name, cond):
    (passes if cond else fails).append(name)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def rd(rel):
    with open(os.path.join(ROOT, rel), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def money(d):
    return format(d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), "f")


def mean(total, n):
    return "" if n == 0 else format(
        (total / Decimal(n)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP), "f")


def main():
    for rel, want in PINS.items():
        check("sha " + os.path.basename(rel), sha(os.path.join(ROOT, rel)) == want)
    check("write-first rule byte-stable",
          sha(os.path.join(STAGE, "p1-rule-declaration.md")) == RULE_SHA)

    e5 = rd("attribution/captures/e5-permits-ward44.csv")
    check("e5 18336 rows", len(e5) == 18336)
    types = Counter(r["permit_type"] for r in e5)
    check("9 distinct permit_type", len(types) == 9)
    check("permit_type counts match charge", dict(types) == EXPECTED_COUNTS)
    check("en-dash EXPRESS exact string",
          "PERMIT – EXPRESS PERMIT PROGRAM" in types and
          "PERMIT - EXPRESS PERMIT PROGRAM" not in types)

    census = rd("attribution/analysis/p1-construction-series/p1-permit-class-census.csv")
    val_rows = [r for r in census if r["row_kind"] == "VALUE"]
    tot_rows = [r for r in census if r["row_kind"] == "CLASS-TOTAL"]
    grand = [r for r in census if r["row_kind"] == "GRAND-TOTAL"]
    check("census 9 VALUE rows", len(val_rows) == 9)
    check("census values exact", all(EXPECTED_COUNTS[r["permit_type"]] == int(r["permit_n"])
                                     for r in val_rows))
    check("census classes exact", all(CLS[r["permit_type"]] == r["class"] for r in val_rows))
    check("census 5 CLASS-TOTAL rows", len(tot_rows) == 5)
    check("census class totals", all(
        sum(int(r["permit_n"]) for r in val_rows if r["class"] == t["class"]) ==
        int(t["permit_n"]) for t in tot_rows))
    check("census grand total", len(grand) == 1 and int(grand[0]["permit_n"]) == 18336)

    # independent re-derivation of corridor resolution
    axis_text = "".join(l for l in open(os.path.join(ROOT,
        "attribution/analysis/n2-corridor/n2-corridor-axis.csv"), encoding="utf-8")
        if not l.startswith("#"))
    ax = {r["pin10"]: r["class"] for r in csv.DictReader(io.StringIO(axis_text))}
    check("axis 5133 pins", len(ax) == 5133)

    def corridor(s):
        s = s.strip()
        if not s:
            return "UNASSIGNED-NO-PIN"
        parts = [p for p in s.split("|") if p.strip()]
        if len(parts) == 1:
            k = "".join(ch for ch in parts[0] if ch.isdigit())[:10]
            return ax.get(k, "UNASSIGNED-NO-PIN")
        hits = [ax.get("".join(ch for ch in p if ch.isdigit())[:10]) for p in parts]
        if all(h is not None for h in hits) and len(set(hits)) == 1:
            return hits[0]
        return "UNASSIGNED-MULTI"

    raw_count = Counter()
    raw_cell = defaultdict(lambda: [0, 0, 0, 0, Decimal("0")])
    raw_year = Counter()
    raw_corr = Counter()
    for r in e5:
        yr = r["issue_date"][:4] if re.match(r"^\d{4}", r["issue_date"]) else "UNASSIGNED-NO-ISSUE-DATE"
        co = corridor(r["pin_list"])
        cl = CLS.get(r["permit_type"], "UNMAPPED")
        raw_count[(yr, co, cl)] += 1
        raw_year[yr] += 1
        raw_corr[co] += 1
        c = raw_cell[(yr, co, cl)]
        c[0] += 1
        s = r["reported_cost"].strip()
        if not s:
            c[2] += 1
        else:
            d = Decimal(s)
            c[1] += 1
            c[4] += d
            if d == 0:
                c[3] += 1

    series = rd("attribution/analysis/p1-construction-series/p1-value-series.csv")
    keys = [(r["year"], r["corridor"], r["permit_class"]) for r in series]
    check("series 356 rows", len(series) == 356)
    check("series keys unique", len(set(keys)) == len(keys))
    check("series keys exactly re-derived", set(keys) == set(raw_count))
    check("series keys sorted", keys == sorted(keys))
    check("series permit_n exactly re-derived",
          all(int(r["permit_n"]) == raw_count[(r["year"], r["corridor"], r["permit_class"])]
              for r in series))
    check("series sum permit_n = 18336", sum(int(r["permit_n"]) for r in series) == 18336)
    check("no row double-counted (sum=unique rows)", len(keys) == len(series) and
          sum(int(r["permit_n"]) for r in series) == len(e5))

    syear = Counter()
    for r in series:
        syear[r["year"]] += int(r["permit_n"])
    check("per-year conservation", dict(syear) == dict(raw_year))
    check("year set 2006..2026", sorted(syear) == [str(y) for y in range(2006, 2027)])
    check("no unassigned year", "UNASSIGNED-NO-ISSUE-DATE" not in syear)
    check("year counts match charge 2006=307/2026=619",
          syear["2006"] == 307 and syear["2026"] == 619)

    corr_domain = {r["corridor"] for r in series}
    check("corridor domain valid",
          corr_domain <= (AXIS_CLASSES | {"UNASSIGNED-NO-PIN", "UNASSIGNED-MULTI"}))
    check("all 4 axis classes present", AXIS_CLASSES <= corr_domain)
    check("class domain valid", {r["permit_class"] for r in series} <= COMMON_CLASSES)
    check("UNMAPPED bucket absent on frozen corpus",
          "UNMAPPED" not in {r["permit_class"] for r in series})
    check("UNASSIGNED-NO-PIN 10603", raw_corr["UNASSIGNED-NO-PIN"] == 10603)
    check("UNASSIGNED-MULTI 53", raw_corr["UNASSIGNED-MULTI"] == 53)
    check("single on-axis 7561", raw_corr["CORRIDOR-COMMERCIAL"] +
          raw_corr["OTHER"] + raw_corr["RESIDENTIAL-STREET"] +
          raw_corr["UNCLASSIFIABLE-ADDRESS"] == 7680)
    check("street secondary declared for UNASSIGNED",
          all(r["street_secondary"] == "UNASSIGNED" for r in series
              if r["corridor"].startswith("UNASSIGNED-")))
    check("street secondary nonempty for axis rows",
          all(r["street_secondary"] for r in series if r["corridor"] in AXIS_CLASSES))

    ok_cells = True
    for r in series:
        k = (r["year"], r["corridor"], r["permit_class"])
        c = raw_cell[k]
        ok_cells &= (int(r["permit_n"]) == c[0] and int(r["cost_present_n"]) == c[1]
                     and int(r["cost_blank_n"]) == c[2] and int(r["cost_zero_n"]) == c[3]
                     and r["cost_sum"] == money(c[4])
                     and r["cost_mean"] == mean(c[4], c[1]))
    check("all 356 cells cost fields re-derived", ok_cells)
    check("present+blank=permit_n every cell",
          all(int(r["cost_present_n"]) + int(r["cost_blank_n"]) == int(r["permit_n"])
              for r in series))
    check("total cost_present_n 17584", sum(int(r["cost_present_n"]) for r in series) == 17584)
    check("total cost_blank_n 752", sum(int(r["cost_blank_n"]) for r in series) == 752)
    check("total cost_zero_n 453", sum(int(r["cost_zero_n"]) for r in series) == 453)
    check("mean blank iff present_n=0",
          all((r["cost_mean"] == "") == (int(r["cost_present_n"]) == 0) for r in series))

    summary = open(os.path.join(STAGE, "p1-summary.md"), encoding="utf-8").read()
    check("summary caveat inherited", summary.count("2026-situs, not year-of-permit") >= 3)
    check("summary census present", "OTHER-CHANNEL=9851" in summary)
    check("summary year table 2006..2026", all("| %d |" % y in summary for y in range(2006, 2027)))
    t13y = rd("attribution/analysis/t13-demolition/t13-year-contrast.csv")
    band = [r for r in t13y if 2006 <= int(r["year"]) <= 2026]
    check("summary band years 21", len(band) == 21 and
          all("| %s |" % r["year"] in summary for r in band))
    check("summary names 13 OPENs", summary.count("\n- ") >= 13)
    check("summary no causal claim", "no causal" in summary.lower())
    blob = summary + "".join(open(os.path.join(STAGE, f), encoding="utf-8").read()
                             for f in ["p1-value-series.csv", "p1-permit-class-census.csv",
                                       "p1-rule-declaration.md"])
    check("no network tokens in outputs",
          not any(t in blob.lower() for t in ["http://", "https://", "webfetch", "curl "]))
    check("parents byte-unchanged (all pins re-measured)",
          all(sha(os.path.join(ROOT, rel)) == want for rel, want in PINS.items()))

    print("INDEPENDENT-PASS %d/%d checks, %d failures" %
          (len(passes), len(passes) + len(fails), len(fails)))
    if fails:
        for f in fails:
            print("FAIL:", f)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
