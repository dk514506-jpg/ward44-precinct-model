#!/usr/bin/env python3
"""Independent verifier for T13-N. Separate implementation path; compares to
the build CSVs. Reads inputs afresh; writes nothing to the analysis dir."""

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

B = Path("/home/greenknight/ward44-model")
OUT = B / "attribution/analysis/t13n-ownership"
PERMITS = B / "attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv"
PLACED = B / "attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv"
PARCELS = B / "tables/w44_parcels_stage8.csv"

PIN10 = re.compile(r"^\d{10}$")
mismatches = []


def check(label, got, want):
    if got != want:
        mismatches.append((label, got, want))


permit_rows = [r for r in csv.DictReader(open(PERMITS, newline="",
                                              encoding="utf-8-sig"))]
wr = [r for r in permit_rows if r["permit_type"] == "PERMIT - WRECKING/DEMOLITION"]
placed_idx = {(r["permit_id"]): r["ward_precinct"]
              for r in csv.DictReader(open(PLACED, newline="", encoding="utf-8-sig"))}

pin2prec = defaultdict(set)
for r in csv.DictReader(open(PARCELS, newline="", encoding="utf-8-sig")):
    pin2prec[r["pin10"]].add(r["ward_precinct"])

# independent placement resolution
res = []
for r in wr:
    if r["id"] in placed_idx:
        res.append((r, placed_idx[r["id"]]))
        continue
    toks = [t for t in re.split(r"[|\s]+", r["pin_list"]) if t]
    valid = [t for t in toks if PIN10.match(t)]
    precs = sorted({p for t in valid if t in pin2prec for p in pin2prec[t]})
    res.append((r, precs[0] if len(precs) == 1 else "UNPLACED"))

check("wrecking_total_653", len(res), 653)
check("placed_512", sum(1 for _, p in res if p != "UNPLACED"), 512)

# read build output
census = list(csv.DictReader(open(OUT / "t13n-operator-census.csv", newline="")))
sums = {r["contact_slot"]: r for r in census if r["record_class"] == "RECONCILIATION"
        and r["name_verbatim"] == "SUM-PERMITS"}
for slotnum, slot in (("1", "CONTACT_1"), ("2", "CONTACT_2")):
    check(f"{slot}_sum_n", int(sums[slot]["n_permits"]), 653)
    check(f"{slot}_sum_placed", int(sums[slot]["n_permits_placed"]), 512)

# independent per-slot distinct + top-1/3/5/10 from the CSV rows
for slot in ("CONTACT_1", "CONTACT_2"):
    name_rows = [r for r in census if r["record_class"] == "NAME-ROW"
                 and r["contact_slot"] == slot]
    tot = sum(int(r["n_permits"]) for r in name_rows)
    check(f"{slot}_rows_sum", tot, 653)
    conc = {r["name_verbatim"]: int(r["n_permits"]) for r in census
            if r["record_class"] == "CONCENTRATION" and r["contact_slot"] == slot}
    ordered = sorted(((int(r["n_permits"]), r["name_verbatim"]) for r in name_rows),
                     reverse=True)
    for k in (1, 3, 5, 10):
        want = sum(n for n, _ in ordered[:k])
        check(f"{slot}_top{k}_cum", conc[f"TOP-{k}"], want)

# normalized-basis reconciliation
nb = list(csv.DictReader(open(OUT / "t13n-operator-census-normalized-basis.csv",
                              newline="")))
for slot in ("CONTACT_1", "CONTACT_2"):
    s = [r for r in nb if r["contact_slot"] == slot and r["record_class"] ==
         "NORM-RECONCILIATION" and r["name_normalized"] == "SUM-PERMITS"][0]
    check(f"{slot}_norm_sum", int(s["n_permits"]), 653)
    check(f"{slot}_norm_placed", int(s["n_permits_placed"]), 512)

# independently recompute NAME-NORM concentration for contact_2
PUNCT = set(".,#&'()-/_")
UNIT = {"#", "APT", "APARTMENT", "UNIT", "STE", "SUITE", "FL", "FLOOR"}


def nn(raw):
    s = "".join(" " if c in PUNCT else c for c in (raw or "").upper())
    t = s.split()
    for i in range(1, len(t) - 1):
        if t[i] in UNIT and t[i + 1].isdigit():
            return " ".join(t[:i])
    return " ".join(t)


c2 = Counter(nn(r["contact_2_name"]) for r, _ in res)
o2 = sorted(c2.items(), key=lambda kv: (-kv[1], kv[0]))
for k in (1, 3, 5, 10):
    label = f"TOP-{k}"
    got = [int(r["cumulative_n"]) for r in nb
           if r["record_class"] == "NORM-CONCENTRATION" and
           r["contact_slot"] == "CONTACT_2" and r["name_normalized"] == label][0]
    want = sum(n for _, n in o2[:k])
    check(f"c2_norm_top{k}", got, want)

# precinct table reconciliation + independent crosstab for 44002/44016
prec_rows = list(csv.DictReader(open(OUT / "t13n-operator-by-precinct.csv",
                                     newline="")))
allrow = [r for r in prec_rows if r["record_class"] == "RECONCILIATION" and
          r["operator_or_precinct"] == "ALL"][0]
check("precinct_total", int(allrow["n_permits"]), 512)
indep_prec = Counter()
for r, p in res:
    if p != "UNPLACED":
        indep_prec[p] += 1
build_prec = {r["operator_or_precinct"]: int(r["n_permits"]) for r in prec_rows
              if r["record_class"] == "PRECINCT-ALL-OPERATORS"}
check("precinct_map", build_prec, dict(indep_prec))
for p in ("44002", "44016"):
    ops = Counter(nn(r["contact_2_name"]) for r, pp in res if pp == p)
    got = [int(r["n_permits"]) for r in prec_rows
           if r["record_class"] == "PRECINCT-DISTINCT-OPERATORS" and
           r["operator_or_precinct"] == p][0]
    check(f"distinct_ops_{p}", got, len(ops))
    got_lead = [r["precinct"] for r in prec_rows
                if r["record_class"] == "PRECINCT-LEAD-OPERATOR" and
                r["operator_or_precinct"] == p][0]
    check(f"lead_op_{p}", got_lead, max(ops.items(), key=lambda kv: (kv[1], kv[0]))[0])

# match-census invariants
mc = list(csv.DictReader(open(OUT / "t13n-name-match-census.csv", newline="")))
check("every_match_has_universe", all(r["universe"] for r in mc), True)
check("every_match_has_normpath", all(r["normalization_path"] for r in mc), True)
check("every_match_has_collision_flag",
      all(r["collision_flag"] for r in mc), True)
print("match_rows", len(mc))
print("MISMATCHES", len(mismatches))
for m in mismatches:
    print("  ", m)
print("INDEPENDENT-PASS", "CLEAN" if not mismatches else "FAIL")
