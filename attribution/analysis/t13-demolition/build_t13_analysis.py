#!/usr/bin/env python3
"""Deterministic T13-B demolition analysis. Stdlib only; no network, no input writes."""

import csv
import re
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
OUT = BASE / "attribution/analysis/t13-demolition"
PERMITS = BASE / "attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv"
PARCELS = BASE / "tables/w44_parcels_stage8.csv"
CROSSWALK = BASE / "tables/crosswalk_legacy_to_2023.csv"
STAGE2_CURRENT = BASE / "verified/stage-2/E1-2023-aldermanic-w44.csv"
STAGE2_LEGACY = BASE / "verified/stage-2/E6-2019-aldermanic-w44-LEGACY.csv"
REGISTER_INDEX = BASE / "attribution/analysis/names-register/register-index.csv"
E19_ONSETS = BASE / "attribution/analysis/condition-transitions/e19-renovation-onsets.csv"
E19_TIMING = BASE / "attribution/analysis/condition-transitions/e19-transition-event-timing.csv"

WRECK_TYPE = "PERMIT - WRECKING/DEMOLITION"
KEYWORD = re.compile(r"demoli|wreck", re.I)
PIN10 = re.compile(r"\d{10}\Z")
BINS = ["BLANK", "0", "1-999", "1000-9999", "10000-49999", "50000-99999",
        "100000-499999", "500000-999999", "1000000-ABOVE"]


def rows(path):
    with path.open(newline="", encoding="utf-8-sig") as fh:
        yield from csv.DictReader(fh)


def write(name, header, records):
    path = OUT / name
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(records)


def share(n, d):
    return f"{n / d:.6f}" if d else "0.000000"


def cost_bin(v):
    if v is None:
        return "BLANK"
    if v == 0:
        return "0"
    if v < 1000:
        return "1-999"
    if v < 10000:
        return "1000-9999"
    if v < 50000:
        return "10000-49999"
    if v < 100000:
        return "50000-99999"
    if v < 500000:
        return "100000-499999"
    if v < 1000000:
        return "500000-999999"
    return "1000000-ABOVE"


parcel = defaultdict(set)
for r in rows(PARCELS):
    parcel[r["pin10"]].add(r["ward_precinct"])
parcel = {k: sorted(v) for k, v in parcel.items()}

current = sorted({r["id"] for r in rows(STAGE2_CURRENT) if r["ward"] == "44"})
legacy = sorted({r["id"] for r in rows(STAGE2_LEGACY) if r["ward"] == "44"})
xwalk = defaultdict(list)
xwalk_rows = 0
for r in rows(CROSSWALK):
    xwalk_rows += 1
    xwalk[r["new_ward_precinct"]].append((r["legacy_full_text"], r["weight"], r["rank"]))
for k in xwalk:
    xwalk[k].sort()

register_names = set()
with REGISTER_INDEX.open(newline="", encoding="utf-8-sig") as fh:
    for rec in csv.reader(fh):
        if rec:
            register_names.add(rec[0])

permits = list(rows(PERMITS))
enriched = []
placement = Counter()
for r in permits:
    tokens = [t for t in re.split(r"[|\s]+", r["pin_list"]) if t]
    valid = [t for t in tokens if PIN10.fullmatch(t)]
    resolved = [t for t in valid if t in parcel]
    if any(len(parcel[t]) > 1 for t in resolved):
        loc = "UNPLACED-AMBIGUOUS-PARCEL"
    elif not valid:
        loc = "UNPLACED-NO-PIN10-TOKEN"
    elif not resolved:
        loc = "UNPLACED-PIN10-NOT-IN-STAGE8"
    else:
        found = sorted({p for t in resolved for p in parcel[t]})
        loc = found[0] if len(found) == 1 else "UNPLACED-MULTI-PRECINCT"
    placement[loc] += 1
    issue_year = r["issue_date"][:4]
    year = issue_year if issue_year.isdigit() else "UNKNOWN-YEAR"
    raw_cost = r["reported_cost"]
    cost = Decimal(raw_cost) if raw_cost else None
    wreck = r["permit_type"] == WRECK_TYPE
    kw = bool(KEYWORD.search(r["work_description"]))
    enriched.append({
        "row": r, "loc": loc, "year": year, "cost": cost,
        "wreck": wreck, "kw": kw, "valid_pins": valid,
        "rejected_tokens": len(tokens) - len(valid),
        "status_blank": not r["permit_status"],
        "pre2000": year.isdigit() and int(year) < 2000,
    })

# 1. precinct x year demolition share
years = sorted({e["year"] for e in enriched},
               key=lambda y: (y == "UNKNOWN-YEAR", int(y) if y.isdigit() else 0))
groups = defaultdict(list)
for e in enriched:
    groups[(e["loc"], e["year"])].append(e)
header = ["precinct", "year", "permits_n", "wrecking_permits_n", "wrecking_share",
          "description_demolition_permits_n", "description_demolition_share",
          "demolition_union_n", "demolition_union_share",
          "reported_cost_blank_n", "permit_status_blank_n", "pre_2000_n"]
recs = []
locs = current + sorted(k for k in placement if k.startswith("UNPLACED")) + ["ALL-WARD44"]
for loc in locs:
    for year in years:
        es = enriched if loc == "ALL-WARD44" else groups.get((loc, year), [])
        if loc == "ALL-WARD44":
            es = [e for e in es if e["year"] == year]
        n = len(es)
        w = sum(e["wreck"] for e in es)
        k = sum(e["kw"] for e in es)
        u = sum(e["wreck"] or e["kw"] for e in es)
        recs.append([loc, year, n, w, share(w, n), k, share(k, n), u, share(u, n),
                     sum(e["cost"] is None for e in es), sum(e["status_blank"] for e in es),
                     sum(e["pre2000"] for e in es)])
write("t13-precinct-year-demolition.csv", header, recs)

# 2. cost distribution
cohorts = {
    "ALL-WARD44": lambda e: True,
    "WRECKING-PERMIT-TYPE": lambda e: e["wreck"],
    "DESCRIPTION-DEMOLITION-KEYWORD": lambda e: e["kw"],
    "NON-DEMOLITION-BOTH-FLAGS-FALSE": lambda e: not e["wreck"] and not e["kw"],
}
header = ["cohort", "cost_bin", "n", "share_cohort", "cost_sum_usd", "cost_min_usd", "cost_max_usd"]
recs = []
for cohort, pred in cohorts.items():
    subset = [e for e in enriched if pred(e)]
    bybin = defaultdict(list)
    for e in subset:
        bybin[cost_bin(e["cost"])].append(e["cost"])
    for b in BINS:
        vals = [c for c in bybin.get(b, []) if c is not None]
        n = len(bybin.get(b, []))
        recs.append([cohort, b, n, share(n, len(subset)), str(sum(vals, Decimal(0))),
                     str(min(vals)) if vals else "", str(max(vals)) if vals else ""])
write("t13-cost-distribution.csv", header, recs)

# 3. contact census (register lane as census only)
contacts = defaultdict(lambda: {"n": 0, "types": set()})
for e in enriched:
    r = e["row"]
    for slot in ("1", "2"):
        name = r[f"contact_{slot}_name"] or "BLANK"
        typ = r[f"contact_{slot}_type"] or "BLANK"
        key = (f"CONTACT_{slot}", name)
        contacts[key]["n"] += 1
        contacts[key]["types"].add(typ)
header = ["contact_slot", "name_verbatim", "contact_type_values", "n_permits", "in_register_index"]
recs = [[slot, name, "|".join(sorted(v["types"])), v["n"],
         "TRUE" if name in register_names else "FALSE"]
        for (slot, name), v in sorted(contacts.items())]
write("t13-contact-census.csv", header, recs)

# 4. vocabularies: verbatim, blank as explicit bucket, never merged
header = ["field", "value", "n"]
recs = []
for field in ("permit_type", "permit_status", "work_type", "contact_1_type", "contact_2_type"):
    c = Counter(r[field] or "BLANK" for r in permits)
    for value, n in sorted(c.items()):
        recs.append([field, value, n])
write("t13-vocabulary-census.csv", header, recs)

# 5. placement and precinct universe
header = ["placement_status", "n", "share_all_permits", "wrecking_permits_n"]
recs = []
for loc, n in sorted(placement.items()):
    w = sum(e["wreck"] for e in enriched if e["loc"] == loc)
    recs.append([loc, n, share(n, len(permits)), w])
write("t13-placement-census.csv", header, recs)

header = ["ward_precinct", "in_stage2_current", "stage8_distinct_pin10_n",
          "crosswalk_legacy_full_text", "crosswalk_rows", "crosswalk_weight_sum", "demolition_permits_n"]
recs = []
for p in sorted(set(current) | set(xwalk)):
    entries = xwalk.get(p, [])
    recs.append([p, "TRUE" if p in current else "FALSE",
                 sum(1 for vals in parcel.values() if p in vals),
                 ";".join(e[0] for e in entries), len(entries),
                 f"{sum(Decimal(e[1]) for e in entries):.12f}",
                 sum(1 for e in enriched if e["loc"] == p and e["wreck"])])
write("t13-precinct-universe.csv", header, recs)

# 6. E19 contrast (standalone; no T1 gate assumed)
onsets = list(rows(E19_ONSETS))
timing = list(rows(E19_TIMING))
first_yes = defaultdict(list)
for r in onsets:
    if r["record_type"] == "FIRST-YES-PIN":
        first_yes[r["pin10"]].append(r["year"])
transitions = Counter(r["change_year"] for r in timing if r["record_type"] == "TRANSITION")
header = ["year", "wrecking_permits_n", "description_demolition_permits_n",
          "wrecking_permits_with_pin10_n", "renovation_first_yes_pins_n", "e19_transitions_n"]
recs = []
contrast_years = sorted(set(y for y in years if y != "UNKNOWN-YEAR") | set(transitions) |
                        {y for vals in first_yes.values() for y in vals}, key=int)
for y in contrast_years:
    es = [e for e in enriched if e["year"] == y]
    recs.append([y, sum(e["wreck"] for e in es), sum(e["kw"] for e in es),
                 sum(e["wreck"] and bool(e["valid_pins"]) for e in es),
                 sum(y in v for v in first_yes.values()), transitions.get(y, 0)])
write("t13-year-contrast.csv", header, recs)

wreck_pins = {p for e in enriched if e["wreck"] for p in e["valid_pins"]}
kw_pins = {p for e in enriched if e["kw"] for p in e["valid_pins"]}
yes_pins = set(first_yes)
header = ["metric", "n"]
recs = [
    ["E19-FIRST-YES-PINS", len(yes_pins)],
    ["WRECKING-PERMIT-PINS", len(wreck_pins)],
    ["DESCRIPTION-DEMOLITION-PERMIT-PINS", len(kw_pins)],
    ["FIRST-YES-PINS-WITH-WRECKING-PERMIT", len(yes_pins & wreck_pins)],
    ["FIRST-YES-PINS-WITH-DESCRIPTION-DEMOLITION-PERMIT", len(yes_pins & kw_pins)],
    ["FIRST-YES-PINS-WITHOUT-WRECKING-PERMIT", len(yes_pins - wreck_pins)],
    ["WRECKING-PERMIT-PINS-WITHOUT-FIRST-YES", len(wreck_pins - yes_pins)],
    ["WRECKING-PERMITS-WITH-NO-PIN10-TOKEN", sum(e["wreck"] and not e["valid_pins"] for e in enriched)],
    ["WRECKING-PERMITS-WITH-PIN10-NOT-IN-STAGE8", sum(e["wreck"] and bool(e["valid_pins"]) and not any(p in parcel for p in e["valid_pins"]) for e in enriched)],
]
write("t13-pin-overlap.csv", header, recs)

# 7. data-quality wall: counted, never dropped
header = ["check", "value", "n", "disposition"]
c = Counter()
for e in enriched:
    if e["pre2000"]:
        c["ISSUE-YEAR-PRE-2000"] += 1
    if e["year"] == "UNKNOWN-YEAR":
        c["ISSUE-YEAR-UNKNOWN"] += 1
    if e["status_blank"]:
        c["BLANK-PERMIT-STATUS"] += 1
    if e["cost"] is None:
        c["BLANK-REPORTED-COST"] += 1
    if e["wreck"] and e["pre2000"]:
        c["WRECKING-ISSUE-YEAR-PRE-2000"] += 1
    if e["wreck"] and e["status_blank"]:
        c["WRECKING-BLANK-PERMIT-STATUS"] += 1
    if e["rejected_tokens"]:
        c["ROWS-WITH-NON-PIN10-TOKEN"] += 1
recs = [
    ["WARD44-ROWS", "ward=44", len(permits), "COUNTED"],
    ["NON-44-ROWS", "ward!=44", sum(r["ward"] != "44" for r in permits), "COUNTED"],
    ["DISTINCT-PERMIT-IDS", "permit_", len({r["permit_"] for r in permits}), "COUNTED"],
]
for k in sorted(set(c) | {"ISSUE-YEAR-PRE-2000", "ISSUE-YEAR-UNKNOWN",
                          "BLANK-PERMIT-STATUS", "BLANK-REPORTED-COST",
                          "WRECKING-ISSUE-YEAR-PRE-2000", "WRECKING-BLANK-PERMIT-STATUS",
                          "ROWS-WITH-NON-PIN10-TOKEN"}):
    recs.append([k, "rows", c.get(k, 0), "COUNTED-NOT-DROPPED"])
recs.append(["BLANK-APPLICATION-START-DATE", "rows",
             sum(not r["application_start_date"] for r in permits), "COUNTED-NOT-DROPPED"])
for k, v in sorted(placement.items()):
    recs.append(["PLACEMENT", k, v, "COUNTED-NOT-DROPPED"])
recs.extend([
    ["CROSSWALK-ROWS", "legacy_to_2023", xwalk_rows, "COUNTED"],
    ["STAGE2-CURRENT-W44-PRECINCTS", "E1-2023", len(current), "COUNTED"],
    ["STAGE2-LEGACY-W44-PRECINCTS", "E6-2019", len(legacy), "COUNTED"],
    ["REGISTER-INDEX-NAMES", "name_verbatim set", len(register_names), "CENSUS-ONLY"],
])
write("t13-data-quality.csv", header, recs)

print("permits", len(permits), "placement", dict(sorted(placement.items())),
      "current_precincts", len(current), "legacy_precincts", len(legacy),
      "crosswalk_rows", xwalk_rows, "register_names", len(register_names),
      "first_yes_pins", len(yes_pins), "transitions", sum(transitions.values()))
