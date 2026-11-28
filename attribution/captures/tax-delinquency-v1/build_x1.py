#!/usr/bin/env python3
"""X1 deterministic build: delinquency panel + scavenger record.

Reads frozen axis, frozen e22 panel, frozen R1 crosswalk, and the 10 bulk
source CSVs captured under bulk/. Writes two derived CSVs byte-identically
across re-runs. No network. No comments in outputs beyond declared columns.
"""
import csv
import json
import os
import re
from collections import OrderedDict

ROOT = "/home/greenknight/ward44-model"
STAGE = os.path.dirname(os.path.abspath(__file__))
AXIS = os.path.join(ROOT, "attribution/analysis/n2-corridor/n2-corridor-axis.csv")
E22 = os.path.join(ROOT, "attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv")
XW = os.path.join(ROOT, "attribution/analysis/r1-rent/r1-pin-block-crosswalk.csv")

SOURCES = [
    # (dataset id, display name, mechanism, outcome raw kind, kind)
    ("55ju-2fs9", "Treasurer - Annual Tax Sale", "ANNUAL-TAX-SALE", "SOLD_AT_SALE", "panel+record"),
    ("ydgz-vkrp", "Treasurer - Scavenger Tax Sale", "SCAVENGER-SALE", "SOLD_AT_SALE", "panel+record"),
    ("59pv-ew92", "Treasurer - 2009 Annual Tax Sale Forfeited PINS", "FORFEITURE", "FORFEITED-PIN-LIST", "panel+record"),
    ("iydd-mh8u", "Treasurer - 2010 Annual Tax Sale Forfeited PINS", "FORFEITURE", "FORFEITED-PIN-LIST", "panel+record"),
    ("v5vh-4ezv", "Treasurer - 2010 Annual Tax Sale Sold PINS", "ANNUAL-TAX-SALE", "SOLD-PIN-LIST", "panel+record"),
    ("ae8r-hsd6", "Treasurer - 2009 Annual Tax Sale Sold PINS", "ANNUAL-TAX-SALE", "SOLD-PIN-LIST", "panel+record"),
    ("srx8-x3i5", "Treasurer - 2009 Scavenger Sale No-bid PINS", "SCAVENGER-SALE", "NO-BID-PIN-LIST", "panel+record"),
    ("z5gk-rh7u", "Treasurer - 2011 Scavenger Sale No-bid PINs", "SCAVENGER-SALE", "NO-BID-PIN-LIST", "panel+record"),
    ("wsmt-5pai", "Treasurer - 2009 Scavenger Sale Sold PINS", "SCAVENGER-SALE", "SOLD-PIN-LIST", "panel+record"),
    ("qr56-3n7b", "Treasurer - 2011 Scavenger Sale Sold PINs", "SCAVENGER-SALE", "SOLD-PIN-LIST", "panel+record"),
]

PANEL_COLS = [
    "pin10", "pin_raw", "row_ordinal", "source_dataset", "source_name",
    "mechanism", "year", "year_basis", "delinquent_flag", "outcome_raw",
    "tax_amount_offered", "penalty_amount_offered",
    "total_tax_and_penalty_offered", "amount_paid", "amount_forfeited",
    "amount_basis", "delinquency_from_year", "delinquency_to_year",
    "universe_status", "block_geoid", "e22_slice", "mean_effective_rate",
    "mean_certified_value", "e22_status",
]

RECORD_COLS = [
    "pin10", "pin_raw", "row_ordinal", "source_dataset", "source_name",
    "mechanism", "sale_year_published", "sale_date", "dataset_year_label",
    "outcome_code_raw", "outcome_declaration", "vol_raw", "buyer_number_raw",
    "buyer_name_raw", "delinquency_from_year", "delinquency_to_year",
    "universe_status", "block_geoid", "e22_slice", "mean_effective_rate",
    "mean_certified_value", "e22_status",
]

DATASET_YEAR_LABEL = {
    "59pv-ew92": "2009", "iydd-mh8u": "2010", "v5vh-4ezv": "2010",
    "ae8r-hsd6": "2009", "srx8-x3i5": "2009", "z5gk-rh7u": "2011",
    "wsmt-5pai": "2009", "qr56-3n7b": "2011",
}

AMOUNT_BASIS_55JU = (
    "tax_amount_offered=TAX_ONLY;penalty_amount_offered=PENALTY;"
    "total_tax_and_penalty_amount_offered=TAX_PLUS_PENALTY;"
    "amount_paid=PAID_AT_ANNUAL_SALE;amount_forfeited=FORFEITED;"
    "grain=SALE_ANNUAL_NOT_PER_INSTALLMENT"
)
AMOUNT_BASIS_YDGZ = (
    "amount_paid=PAID_AT_SCAVENGER_SALE;"
    "delinquency_from_year_to_year=PUBLISHED_SPAN;grain=SALE_CYCLE"
)
AMOUNT_BASIS_HIST = "NO_AMOUNT_COLUMN_PUBLISHED"


def pin10_of(pin):
    return re.sub(r"\D", "", pin)[:10]


def load_axis():
    s = set()
    with open(AXIS) as f:
        lines = [line for line in f if not line.startswith("#") and line.strip()]
    for row in csv.DictReader(lines):
        s.add(row["pin10"])
    return s


def load_xw():
    out = {}
    with open(XW) as f:
        for r in csv.DictReader(f):
            out[r["pin10"]] = (r["geoid"], r["assignment_status"])
    return out


def load_e22():
    out = {}
    with open(E22) as f:
        for r in csv.DictReader(f):
            key = (r["variant"], r["boundary_mode"], r["geoid"])
            out[key] = (r["mean_effective_rate"], r["mean_certified_value"])
    return out


def e22_lookup(pin10, xw, e22):
    geoid, status = xw.get(pin10, ("", "UNASSIGNED"))
    if status != "ASSIGNED" or not geoid:
        return ("", "", "", "", "NO-ASSIGNED-BLOCK-GROUP-GEOID")
    primary = ("WARD44_ONLY", "INCLUDING_APPROX", geoid)
    if primary in e22:
        a, b = e22[primary]
        return (geoid, "WARD44_ONLY|INCLUDING_APPROX", a, b, "E22-PRIMARY-SLICE")
    for key, (a, b) in e22.items():
        if key[2] == geoid:
            return (geoid, "|".join([key[0], key[1]]), a, b, "E22-ALTERNATE-SLICE")
    return (geoid, "", "", "", "GEOID-NOT-IN-E22-PANEL")


def field(r, *names):
    for n in names:
        if n in r:
            return r[n]
    return ""


def row_values(dsid, name, mechanism, outcome_kind, r, ordinal, axis, xw, e22):
    pin_raw = field(r, "pin")
    pin10 = pin10_of(pin_raw)
    in_uni = pin10 in axis
    geo, sl, mer, mcv, e_status = e22_lookup(pin10, xw, e22) if in_uni else ("", "", "", "", "NOT-APPLICABLE-OUT-OF-UNIVERSE")
    universe = "IN-UNIVERSE" if in_uni else "OUT-OF-UNIVERSE"
    base = dict(pin10=pin10, pin_raw=pin_raw, row_ordinal=ordinal,
                source_dataset=dsid, source_name=name, mechanism=mechanism,
                universe_status=universe, block_geoid=geo, e22_slice=sl,
                mean_effective_rate=mer, mean_certified_value=mcv,
                e22_status=e_status)
    if dsid == "55ju-2fs9":
        year = r["tax_sale_year"]
        outcome = r["sold_at_sale"]
        panel = dict(base, year=year, year_basis="ANNUAL_TAX_SALE_YEAR",
                     delinquent_flag="true", outcome_raw=outcome,
                     tax_amount_offered=r["tax_amount_offered"],
                     penalty_amount_offered=r["penalty_amount_offered"],
                     total_tax_and_penalty_offered=r["total_tax_and_penalty_amount_offered"],
                     amount_paid=r["total_amount_paid"],
                     amount_forfeited=r["total_amount_forfeited"],
                     amount_basis=AMOUNT_BASIS_55JU,
                     delinquency_from_year="", delinquency_to_year="")
        record = dict(base, sale_year_published=year, sale_date="EMPTY:DAY-MONTH-NOT-PUBLISHED",
                      dataset_year_label="", outcome_code_raw=outcome,
                      outcome_declaration="ANNUAL_SALE_SOLD_AT_SALE_TRUE_FALSE",
                      vol_raw="", buyer_number_raw="",
                      buyer_name_raw=r["buyer_name"],
                      delinquency_from_year="", delinquency_to_year="")
    elif dsid == "ydgz-vkrp":
        year = r["tax_sale_year"]
        outcome = r["sold_at_sale"]
        panel = dict(base, year=year, year_basis="SCAVENGER_SALE_YEAR",
                     delinquent_flag="true", outcome_raw=outcome,
                     tax_amount_offered="", penalty_amount_offered="",
                     total_tax_and_penalty_offered="", amount_paid=r["total_amount_paid"],
                     amount_forfeited="", amount_basis=AMOUNT_BASIS_YDGZ,
                     delinquency_from_year=r["from_year"], delinquency_to_year=r["to_year"])
        record = dict(base, sale_year_published=year, sale_date="EMPTY:DAY-MONTH-NOT-PUBLISHED",
                      dataset_year_label="", outcome_code_raw=outcome,
                      outcome_declaration="SCAVENGER_SOLD_AT_SALE_TRUE_FALSE",
                      vol_raw=r["vol"], buyer_number_raw=r["buyer"],
                      buyer_name_raw=r["buyer_name"],
                      delinquency_from_year=r["from_year"], delinquency_to_year=r["to_year"])
    else:
        ty = field(r, "tax_year", "taxyear")
        raw_tax_type = field(r, "tax_type", "taxtype")
        panel = dict(base, year=ty, year_basis="TAX_YEAR_AS_PUBLISHED",
                     delinquent_flag="true", outcome_raw=outcome_kind,
                     tax_amount_offered="", penalty_amount_offered="",
                     total_tax_and_penalty_offered="", amount_paid="",
                     amount_forfeited="", amount_basis=AMOUNT_BASIS_HIST,
                     delinquency_from_year=ty, delinquency_to_year=ty)
        record = dict(base, sale_year_published="",
                      sale_date="EMPTY:NO-SALE-DATE-COLUMN",
                      dataset_year_label=DATASET_YEAR_LABEL[dsid],
                      outcome_code_raw=outcome_kind,
                      outcome_declaration="DATASET_MEMBERSHIP_" + outcome_kind,
                      vol_raw="", buyer_number_raw="", buyer_name_raw="",
                      delinquency_from_year=ty, delinquency_to_year=ty)
    return panel, record


def write_csv(path, cols, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main():
    axis = load_axis()
    xw = load_xw()
    e22 = load_e22()
    panel_rows, record_rows = [], []
    census = []
    for dsid, name, mech, okind, _ in SOURCES:
        src = os.path.join(STAGE, "bulk", dsid + ".csv")
        with open(src) as f:
            rows = list(csv.DictReader(f))
        for i, r in enumerate(rows, 1):
            p, q = row_values(dsid, name, mech, okind, r, i, axis, xw, e22)
            panel_rows.append(p)
            record_rows.append(q)
        inu = [r for r in rows if pin10_of(field(r, "pin")) in axis]
        out = [r for r in rows if pin10_of(field(r, "pin")) not in axis]
        pkeys = set()
        for r in inu:
            ty = field(r, "tax_sale_year", "tax_year", "taxyear")
            pkeys.add((pin10_of(field(r, "pin")), ty))
        census.append(OrderedDict([
            ("dataset", dsid), ("bulk_rows", len(rows)),
            ("axis_rows", len(inu)), ("out_of_universe_rows", len(out)),
            ("distinct_pin10_in", len(set(pin10_of(field(r, "pin")) for r in inu))),
            ("distinct_pin10_year_keys", len(pkeys)),
            ("duplicate_rows", len(inu) - len(pkeys)),
        ]))
    panel_rows.sort(key=lambda r: (r["pin10"], r["year"], r["source_dataset"], int(r["row_ordinal"])))
    record_rows.sort(key=lambda r: (r["pin10"], r["sale_year_published"], r["source_dataset"], int(r["row_ordinal"])))
    write_csv(os.path.join(STAGE, "x1-delinquency-panel.csv"), PANEL_COLS, panel_rows)
    write_csv(os.path.join(STAGE, "x1-scavenger-record.csv"), RECORD_COLS, record_rows)
    with open(os.path.join(STAGE, "x1-census.json"), "w") as f:
        json.dump({"sources": census,
                   "panel_rows": len(panel_rows), "record_rows": len(record_rows)}, f, indent=2)
    print(json.dumps({"panel_rows": len(panel_rows), "record_rows": len(record_rows)}, indent=2))


if __name__ == "__main__":
    main()
