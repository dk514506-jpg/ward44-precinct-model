#!/usr/bin/env python3
"""Deterministic G1 panel builder. Enumerates the expected cell universe FIRST."""
import csv
import hashlib
import json
import os
from decimal import Decimal, ROUND_HALF_UP

from g1_fetch import BULK
from g1_spec import (ROOT, STAGE, TRACT_SET, BG_SET, METRICS, DEFLATOR,
                     DEFLATOR_NAME, BASE_YEAR_INDEX, ERA)

OUT = os.path.join(STAGE, "g1-demographic-panel.csv")
FIELDS = ["geography", "geography_level", "year", "vintage", "source_host",
          "source_dataset", "source_table", "metric", "estimate_variable",
          "estimate_value", "estimate_moe", "denominator_variable",
          "denominator_value", "denominator_moe", "value",
          "value_nominal_usd", "value_real_2023_usd", "deflator_name",
          "deflator_index", "basis", "status", "reason", "citation"]

HOST = "api.census.gov"
SRC = {"00sf1": "2000/dec/sf1", "00sf3": "2000/dec/sf3",
       "10sf1": "2010/dec/sf1", "20pl": "2020/dec/pl",
       "acs2019": "2019/acs/acs5", "acs2024": "2024/acs/acs5"}


def num(s):
    if s is None or s == "" or s == "-":
        return None
    return Decimal(str(s))


def fmt(d, places=10):
    if d is None:
        return ""
    if places == 0:
        return str(int(d))
    q = Decimal(1).scaleb(-places)
    return str(d.quantize(q, rounding=ROUND_HALF_UP))


def load_rows(tag):
    """Return (by-key dict, out-of-universe count) for a fetched source."""
    by = {}
    outside = 0
    allowed4 = {t[5:9] for t in TRACT_SET}
    for tract in TRACT_SET:
        path = os.path.join(BULK, "%s-%s.json" % (tag, tract))
        if not os.path.exists(path):
            continue
        arr = json.load(open(path))
        if len(arr) < 2:
            continue
        head = arr[0]
        for row in arr[1:]:
            rec = dict(zip(head, row))
            if tag in ("00sf1", "00sf3"):
                key = rec["tract"]
                if key not in allowed4:
                    outside += 1
                    continue
            else:
                bg = rec.get("block group", "")
                key = rec["state"].zfill(2) + rec["county"].zfill(3) + \
                    rec["tract"].zfill(6) + bg.zfill(1)
                if key not in BG_SET:
                    outside += 1
                    continue
            by[key] = rec
    return by, outside


DATA = {tag: load_rows(tag) for tag in SRC}
OUTSIDE = {tag: v[1] for tag, v in DATA.items()}
DATA = {tag: v[0] for tag, v in DATA.items()}


def blank_row(geo, level, era, vintage, tag, metric, var, reason, table):
    return dict(geography=geo, geography_level=level,
                year=era.replace("ACS", ""), vintage=vintage, source_host=HOST,
                source_dataset=SRC[tag] if tag in SRC else "1990/dec/sf3",
                source_table=table, metric=metric, estimate_variable=var,
                estimate_value="", estimate_moe="", denominator_variable="",
                denominator_value="", denominator_moe="", value="",
                value_nominal_usd="", value_real_2023_usd="",
                deflator_name="", deflator_index="", basis="", status="EMPTY",
                reason=reason, citation="%s %s %s" % (HOST, SRC.get(tag, "1990/dec/sf3"), table))


def emit(geo, level, era, vintage, tag, metric, var, est, den_var=None,
         den=None, est_moe=None, den_moe=None, table="", basis="", income=False,
         real=False, defl_index=None, ratio=False):
    e = num(est)
    d = num(den) if den is not None else None
    if e is None:
        return blank_row(geo, level, era, vintage, tag, metric, var,
                         "EMPTY:no-published-value", table)
    if ratio:
        if d is None:
            return blank_row(geo, level, era, vintage, tag, metric, var,
                             "EMPTY:denominator-unavailable", table)
        value = "0" if d == 0 else fmt(e / d)
    else:
        value = fmt(e, 0)
    row = dict(geography=geo, geography_level=level, year=era.replace("ACS", ""),
               vintage=vintage, source_host=HOST, source_dataset=SRC[tag],
               source_table=table, metric=metric, estimate_variable=var,
               estimate_value=fmt(e, 0), estimate_moe=fmt(num(est_moe), 0),
               denominator_variable=den_var or "",
               denominator_value=fmt(d, 0) if d is not None else "",
               denominator_moe=fmt(num(den_moe), 0), value=value,
               value_nominal_usd="", value_real_2023_usd="",
               deflator_name="", deflator_index="", basis=basis, status="OK",
               reason="", citation="%s %s %s %s" % (HOST, SRC[tag], table, var))
    if income:
        row["value_nominal_usd"] = fmt(e, 2)
        row["value_real_2023_usd"] = fmt(e * Decimal(str(BASE_YEAR_INDEX)) / Decimal(str(defl_index)), 2)
        row["deflator_name"] = DEFLATOR_NAME
        row["deflator_index"] = str(defl_index)
    return row


def build_2000(geo, rec_sf1, rec_sf3, metric):
    t = SRC["00sf1"] if metric != "median_household_income" and metric != "bachelors_plus_share" else SRC["00sf3"]
    table = "SF1" if t.endswith("sf1") else "SF3"
    if rec_sf1 is None and table == "SF1":
        return blank_row(geo, "TRACT", "2000", "2000-dec-sf1", "00sf1", metric, "",
                         "EMPTY:unreachable-2000-tract-code-204", table)
    if rec_sf3 is None and table == "SF3":
        return blank_row(geo, "TRACT", "2000", "2000-dec-sf3", "00sf3", metric, "",
                         "EMPTY:unreachable-2000-tract-code-204", table)
    g = rec_sf1 or {}
    s = rec_sf3 or {}
    pop = g.get("P001001")
    if metric == "population_total":
        return emit(geo, "TRACT", "2000", "2000-dec-sf1", "00sf1", metric, "P001001", pop, table="SF1")
    if metric == "median_household_income":
        return emit(geo, "TRACT", "2000", "2000-dec-sf3", "00sf3", metric, "P053001",
                    s.get("P053001"), table="SF3", basis="nominal 1999 USD", income=True,
                    defl_index=DEFLATOR["2000"])
    race = {"white_alone_share": "P007002", "black_alone_share": "P007003",
            "asian_alone_share": "P007005", "two_or_more_races_share": "P007008",
            "hispanic_or_latino_share": "P006002"}
    if metric in race:
        return emit(geo, "TRACT", "2000", "2000-dec-sf1", "00sf1", metric, race[metric],
                    g.get(race[metric]), "P001001", pop, table="SF1",
                    basis="share over total population", ratio=True)
    if metric == "owner_occupied_units":
        return emit(geo, "TRACT", "2000", "2000-dec-sf1", "00sf1", metric, "H004002", g.get("H004002"), table="SF1")
    if metric == "renter_occupied_units":
        return emit(geo, "TRACT", "2000", "2000-dec-sf1", "00sf1", metric, "H004003", g.get("H004003"), table="SF1")
    if metric == "owner_occupied_share":
        o, r = num(g.get("H004002")), num(g.get("H004003"))
        den = None if o is None or r is None else o + r
        return emit(geo, "TRACT", "2000", "2000-dec-sf1", "00sf1", metric, "H004002",
                    g.get("H004002"), "H004002+H004003", den, table="SF1",
                    basis="owner over occupied (owner+renter)", ratio=True)
    if metric == "vacancy_rate":
        return emit(geo, "TRACT", "2000", "2000-dec-sf1", "00sf1", metric, "H003003",
                    g.get("H003003"), "H003001", g.get("H003001"), table="SF1",
                    basis="vacant over total housing units", ratio=True)
    if metric == "bachelors_plus_share":
        parts = ["P037015", "P037016", "P037017", "P037018", "P037032", "P037033", "P037034", "P037035"]
        vals = [num(s.get(p)) for p in parts]
        est = sum(vals) if all(v is not None for v in vals) else None
        return emit(geo, "TRACT", "2000", "2000-dec-sf3", "00sf3", metric, "+".join(parts),
                    est, "P037001", s.get("P037001"), table="SF3",
                    basis="BA+ over population age 25+", ratio=True)
    return blank_row(geo, "TRACT", "2000", "2000", "00sf1", metric, "", "EMPTY:unmapped", table)


def build_2010(geo, g, metric):
    tag = "10sf1"
    table = "SF1"
    if metric == "median_household_income":
        return blank_row(geo, "BLOCK-GROUP", "2010", "2010-dec-sf1", tag, metric, "B19013_001E",
                         "EMPTY:no-income-table-in-2010-sf1", table)
    if metric == "bachelors_plus_share":
        return blank_row(geo, "BLOCK-GROUP", "2010", "2010-dec-sf1", tag, metric, "B15003_001E",
                         "EMPTY:no-education-table-in-2010-sf1", table)
    pop = g.get("P001001")
    if metric == "population_total":
        return emit(geo, "BLOCK-GROUP", "2010", "2010-dec-sf1", tag, metric, "P001001", pop, table=table)
    race = {"white_alone_share": "P008003", "black_alone_share": "P008004",
            "asian_alone_share": "P008006", "two_or_more_races_share": "P008009",
            "hispanic_or_latino_share": "P009002"}
    if metric in race:
        return emit(geo, "BLOCK-GROUP", "2010", "2010-dec-sf1", tag, metric, race[metric],
                    g.get(race[metric]), "P001001", pop, table=table,
                    basis="share over total population", ratio=True)
    if metric == "owner_occupied_units":
        o, f = num(g.get("H004002")), num(g.get("H004003"))
        return emit(geo, "BLOCK-GROUP", "2010", "2010-dec-sf1", tag, metric, "H004002+H004003",
                    None if o is None or f is None else o + f, table=table)
    if metric == "renter_occupied_units":
        return emit(geo, "BLOCK-GROUP", "2010", "2010-dec-sf1", tag, metric, "H004004", g.get("H004004"), table=table)
    if metric == "owner_occupied_share":
        o, f, r = num(g.get("H004002")), num(g.get("H004003")), num(g.get("H004004"))
        den = None if None in (o, f, r) else o + f + r
        return emit(geo, "BLOCK-GROUP", "2010", "2010-dec-sf1", tag, metric, "H004002+H004003",
                    None if o is None or f is None else o + f, "H004002+H004003+H004004", den,
                    table=table, basis="owner over occupied", ratio=True)
    if metric == "vacancy_rate":
        return emit(geo, "BLOCK-GROUP", "2010", "2010-dec-sf1", tag, metric, "H003003",
                    g.get("H003003"), "H003001", g.get("H003001"), table=table,
                    basis="vacant over total housing units", ratio=True)
    return blank_row(geo, "BLOCK-GROUP", "2010", "2010", tag, metric, "", "EMPTY:unmapped", table)


def build_2020(geo, g, metric):
    tag = "20pl"
    table = "PL 94-171"
    empty_for = {"median_household_income": ("B19013_001E", "EMPTY:no-income-table-in-2020-pl"),
                 "bachelors_plus_share": ("B15003_001E", "EMPTY:no-education-table-in-2020-pl"),
                 "owner_occupied_units": ("B25003_002E", "EMPTY:no-tenure-table-in-2020-pl"),
                 "renter_occupied_units": ("B25003_003E", "EMPTY:no-tenure-table-in-2020-pl"),
                 "owner_occupied_share": ("B25003_002E", "EMPTY:no-tenure-table-in-2020-pl")}
    if metric in empty_for:
        v, r = empty_for[metric]
        return blank_row(geo, "BLOCK-GROUP", "2020", "2020-dec-pl", tag, metric, v, r, table)
    pop = g.get("P1_001N")
    if metric == "population_total":
        return emit(geo, "BLOCK-GROUP", "2020", "2020-dec-pl", tag, metric, "P1_001N", pop, table=table)
    race = {"white_alone_share": "P3_003N", "black_alone_share": "P3_004N",
            "asian_alone_share": "P3_006N", "two_or_more_races_share": "P3_009N",
            "hispanic_or_latino_share": "P2_002N"}
    if metric in race:
        return emit(geo, "BLOCK-GROUP", "2020", "2020-dec-pl", tag, metric, race[metric],
                    g.get(race[metric]), "P1_001N", pop, table=table,
                    basis="share over total population", ratio=True)
    if metric == "vacancy_rate":
        return emit(geo, "BLOCK-GROUP", "2020", "2020-dec-pl", tag, metric, "H1_003N",
                    g.get("H1_003N"), "H1_001N", g.get("H1_001N"), table=table,
                    basis="vacant over total housing units", ratio=True)
    return blank_row(geo, "BLOCK-GROUP", "2020", "2020", tag, metric, "", "EMPTY:unmapped", table)


def build_acs(geo, g, era, metric):
    tag = era.lower()
    table = "ACS 5-year"
    v = ERA[era][1] and tag
    pop = g.get("B01003_001E")
    popm = g.get("B01003_001M")
    if metric == "population_total":
        return emit(geo, "BLOCK-GROUP", era.replace("ACS", ""), tag + "-5yr", tag, metric,
                    "B01003_001E", pop, est_moe=popm, table=table)
    if metric == "median_household_income":
        return emit(geo, "BLOCK-GROUP", era.replace("ACS", ""), tag + "-5yr", tag, metric,
                    "B19013_001E", g.get("B19013_001E"), est_moe=g.get("B19013_001M"),
                    table=table, basis="nominal as-published USD", income=True,
                    defl_index=DEFLATOR[era.replace("ACS", "")])
    race = {"white_alone_share": "B02001_002E", "black_alone_share": "B02001_003E",
            "asian_alone_share": "B02001_005E", "two_or_more_races_share": "B02001_008E",
            "hispanic_or_latino_share": "B03003_003E"}
    if metric in race:
        return emit(geo, "BLOCK-GROUP", era.replace("ACS", ""), tag + "-5yr", tag, metric,
                    race[metric], g.get(race[metric]), "B01003_001E", pop,
                    g.get(race[metric][:-1] + "M"), popm, table=table,
                    basis="share over total population", ratio=True)
    if metric == "owner_occupied_units":
        return emit(geo, "BLOCK-GROUP", era.replace("ACS", ""), tag + "-5yr", tag, metric,
                    "B25003_002E", g.get("B25003_002E"), est_moe=g.get("B25003_002M"), table=table)
    if metric == "renter_occupied_units":
        return emit(geo, "BLOCK-GROUP", era.replace("ACS", ""), tag + "-5yr", tag, metric,
                    "B25003_003E", g.get("B25003_003E"), est_moe=g.get("B25003_003M"), table=table)
    if metric == "owner_occupied_share":
        return emit(geo, "BLOCK-GROUP", era.replace("ACS", ""), tag + "-5yr", tag, metric,
                    "B25003_002E", g.get("B25003_002E"), "B25003_001E", g.get("B25003_001E"),
                    g.get("B25003_002M"), g.get("B25003_001M"), table=table,
                    basis="owner over occupied housing units", ratio=True)
    if metric == "vacancy_rate":
        return emit(geo, "BLOCK-GROUP", era.replace("ACS", ""), tag + "-5yr", tag, metric,
                    "B25002_003E", g.get("B25002_003E"), "B25002_001E", g.get("B25002_001E"),
                    g.get("B25002_003M"), g.get("B25002_001M"), table=table,
                    basis="vacant over total housing units", ratio=True)
    if metric == "bachelors_plus_share":
        parts = ["B15003_022E", "B15003_023E", "B15003_024E", "B15003_025E"]
        vals = [num(g.get(p)) for p in parts]
        est = sum(vals) if all(x is not None for x in vals) else None
        moes = [num(g.get(p[:-1] + "M")) for p in parts]
        moe = max((m for m in moes if m is not None), default=None)
        return emit(geo, "BLOCK-GROUP", era.replace("ACS", ""), tag + "-5yr", tag, metric,
                    "+".join(parts), est, "B15003_001E", g.get("B15003_001E"),
                    moe, g.get("B15003_001M"), table=table,
                    basis="BA+ over population age 25+; numerator MOE=max(component MOEs)", ratio=True)
    return blank_row(geo, "BLOCK-GROUP", era.replace("ACS", ""), "", tag, metric, "", "EMPTY:unmapped", table)


def main():
    expected = []
    for era, (level, _tags) in ERA.items():
        geos = TRACT_SET if level == "TRACT" else BG_SET
        for geo in geos:
            for metric in METRICS:
                expected.append((geo, era, metric))
    expected.sort(key=lambda x: (list(ERA).index(x[1]), x[0], METRICS.index(x[2])))

    rows = []
    for geo, era, metric in expected:
        level = ERA[era][0]
        if era == "1990":
            rows.append(blank_row(geo, "TRACT", "1990", "1990-dec", "1990",
                                  metric, "", "EMPTY:unreachable-1990", "SF3"))
        elif era == "2000":
            code = geo[5:9]
            rows.append(build_2000(geo, DATA["00sf1"].get(code), DATA["00sf3"].get(code), metric))
        elif era == "2010":
            g = DATA["10sf1"].get(geo)
            rows.append(build_2010(geo, g, metric) if g else
                        blank_row(geo, "BLOCK-GROUP", "2010", "2010-dec-sf1", "10sf1",
                                  metric, "", "EMPTY:geography-absent-in-vintage", "SF1"))
        elif era == "2020":
            g = DATA["20pl"].get(geo)
            rows.append(build_2020(geo, g, metric) if g else
                        blank_row(geo, "BLOCK-GROUP", "2020", "2020-dec-pl", "20pl",
                                  metric, "", "EMPTY:geography-absent-in-vintage", "PL 94-171"))
        else:
            g = DATA[era.lower()].get(geo)
            rows.append(build_acs(geo, g, era, metric) if g else
                        blank_row(geo, "BLOCK-GROUP", era.replace("ACS", ""), era.lower() + "-5yr",
                                  era.lower(), metric, "", "EMPTY:geography-absent-in-vintage", "ACS 5-year"))

    with open(OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    from collections import Counter
    status = Counter(r["status"] for r in rows)
    reasons = Counter(r["reason"] for r in rows if r["status"] == "EMPTY")
    print("expected_cells", len(expected), "written_rows", len(rows))
    print("status", dict(status))
    print("reasons", dict(reasons))
    print("outside_rows_excluded", OUTSIDE)
    print("panel_sha256", hashlib.sha256(open(OUT, "rb").read()).hexdigest())


if __name__ == "__main__":
    main()
