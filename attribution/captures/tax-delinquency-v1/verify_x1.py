#!/usr/bin/env python3
"""X1 independent verifier — re-derives from frozen inputs + bulk without importing build_x1."""
import csv
import json
import os
import re
from collections import Counter

ROOT = "/home/greenknight/ward44-model"
STAGE = os.path.dirname(os.path.abspath(__file__))
AXIS = os.path.join(ROOT, "attribution/analysis/n2-corridor/n2-corridor-axis.csv")
XW = os.path.join(ROOT, "attribution/analysis/r1-rent/r1-pin-block-crosswalk.csv")
E22 = os.path.join(ROOT, "attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv")

fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def pin10(p):
    return re.sub(r"\D", "", p)[:10]


axis = set()
for line in open(AXIS):
    if not line.startswith("#") and line.strip() and not line.startswith("pin10,"):
        axis.add(line.split(",")[0])
check(len(axis) == 5133, "axis count != 5133")

xw = {}
for r in csv.DictReader(open(XW)):
    xw[r["pin10"]] = (r["geoid"], r["assignment_status"])
e22 = set()
for r in csv.DictReader(open(E22)):
    if r["variant"] == "WARD44_ONLY" and r["boundary_mode"] == "INCLUDING_APPROX":
        e22.add(r["geoid"])

panel = list(csv.DictReader(open(os.path.join(STAGE, "x1-delinquency-panel.csv"))))
record = list(csv.DictReader(open(os.path.join(STAGE, "x1-scavenger-record.csv"))))
census = json.load(open(os.path.join(STAGE, "x1-census.json")))

check(len(panel) == 1368, "panel row count %d" % len(panel))
check(len(record) == 1368, "record row count %d" % len(record))
check(len(panel) == len(record), "panel/record row mismatch")

bulk_total = 0
axis_total = 0
out_total = 0
for s in census["sources"]:
    ds = s["dataset"]
    rows = list(csv.DictReader(open(os.path.join(STAGE, "bulk", ds + ".csv"))))
    check(len(rows) == s["bulk_rows"], "%s bulk_rows mismatch" % ds)
    a = sum(1 for r in rows if pin10(r["pin"]) in axis)
    o = len(rows) - a
    check(a == s["axis_rows"], "%s axis_rows mismatch" % ds)
    check(o == s["out_of_universe_rows"], "%s out rows mismatch" % ds)
    bulk_total += len(rows)
    axis_total += a
    out_total += o
check(bulk_total == 1368, "bulk total %d" % bulk_total)
check(axis_total + out_total == 1368, "conservation gap")

check(Counter(r["universe_status"] for r in panel)["IN-UNIVERSE"] == axis_total,
      "panel in-universe count mismatch")
check(Counter(r["universe_status"] for r in panel)["OUT-OF-UNIVERSE"] == out_total,
      "panel out count mismatch")

for r in panel:
    check(r["pin10"] == pin10(r["pin_raw"]), "pin10 rule fail %s" % r["pin_raw"])
    check(bool(r["year"]), "blank year %s" % r["pin10"])
    check(r["delinquent_flag"] == "true", "delinquent flag not true")
    if r["universe_status"] == "OUT-OF-UNIVERSE":
        check(r["pin10"] not in axis, "out row actually in axis")
        check(r["e22_status"] == "NOT-APPLICABLE-OUT-OF-UNIVERSE", "out row e22 status")
    else:
        check(r["pin10"] in axis, "in row not in axis")
        g, st = xw.get(r["pin10"], ("", "UNASSIGNED"))
        check(r["block_geoid"] == (g if st == "ASSIGNED" else ""), "geoid mismatch %s" % r["pin10"])

for r in panel:
    check("buyer_name" not in r, "buyer name leaked into panel")
    if r["source_dataset"] in ("v5vh-4ezv", "ae8r-hsd6", "srx8-x3i5", "z5gk-rh7u",
                               "59pv-ew92", "iydd-mh8u", "wsmt-5pai", "qr56-3n7b"):
        check(r["tax_amount_offered"] == "" and r["amount_paid"] == "",
              "historic amount not blank")
    if r["source_dataset"] == "55ju-2fs9":
        check(r["outcome_raw"] in ("true", "false"), "55ju outcome code not raw bool")

mech = Counter(r["mechanism"] for r in panel)
check(set(mech) == {"ANNUAL-TAX-SALE", "SCAVENGER-SALE", "FORFEITURE"}, "mechanism set")
check(not any(r["mechanism"] == "TAX-JUDGMENT" for r in panel), "tax-judgment merged in")

names = [r["buyer_name_raw"] for r in record if r["buyer_name_raw"]]
check(len(names) > 0, "no buyer names captured")
check(all(r["sale_date"].startswith("EMPTY:") for r in record), "sale_date not EMPTY-labeled")

print("INDEPENDENT-PASS CLEAN — 0 failures" if not fails else "FAILURES:\n" + "\n".join(fails[:30]))
print("checks: bulk=%d axis=%d out=%d panel=%d record=%d mech=%s" %
      (bulk_total, axis_total, out_total, len(panel), len(record), dict(mech)))
