#!/usr/bin/env python3
"""Independent verification pass for T13-L (separate code path from the build).

Re-derives the placed-wrecking set, the E19 sets, and every join row from the
raw gated inputs, then compares field-by-field against the three CSVs. Also
re-checks that every lag on a row equals its own (event_year, wrecking_year)
pair, and recomputes the distribution/precedence tables from the join CSV.
Prints MISMATCH counts; exit code 1 if any mismatch.
"""
import csv, re, sys, hashlib
from collections import defaultdict
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
OUT = BASE / "attribution/analysis/t13l-lag"
PARCELS = BASE / "tables/w44_parcels_stage8.csv"
PERMITS = BASE / "attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv"
BRIDGE = BASE / "attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv"
ONSETS = BASE / "attribution/analysis/condition-transitions/e19-renovation-onsets.csv"
TIMING = BASE / "attribution/analysis/condition-transitions/e19-transition-event-timing.csv"

mismatch = 0


def bad(msg):
    global mismatch
    mismatch += 1
    if mismatch <= 40:
        print("MISMATCH:", msg)


def rd(p):
    with p.open(newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


# parcel -> set of precincts (independent: list scan via dict of lists)
parcels = defaultdict(list)
for r in rd(PARCELS):
    parcels[r["pin10"]].append(r["ward_precinct"])

# placed-wrecking permits per pin — independent construction
wreck = defaultdict(list)

# token rows: independent tokenization (split on '|', strip, length check)
for r in rd(PERMITS):
    if r["permit_type"].strip() != "PERMIT - WRECKING/DEMOLITION":
        continue
    if not any('|' in r["pin_list"] for _ in [0]) and not r["pin_list"].strip():
        continue
    raw = r["pin_list"]
    cand = [x.strip() for x in re.split(r"[|,;\s]+", raw) if x.strip()]
    ok_pins = []
    for tok in cand:
        if len(tok) == 10 and tok.isdigit() and tok in parcels:
            ok_pins.append(tok)
    if not ok_pins:
        continue
    if any(len(set(parcels[p])) > 1 for p in ok_pins):
        continue
    # all resolving tokens must map to the same single precinct (T13B rule)
    precs = {q for p in ok_pins for q in parcels[p]}
    if len(precs) != 1:
        continue
    pin = sorted(ok_pins)[0]
    wreck[pin].append(int(r["issue_date"][:4]))

for r in rd(BRIDGE):
    wreck[r["pin10"]].append(int(r["issue_year"]))

first_yes = {r["pin10"]: int(r["year"]) for r in rd(ONSETS) if r["record_type"] == "FIRST-YES-PIN"}
trans = defaultdict(list)
for r in rd(TIMING):
    if r["record_type"] == "TRANSITION":
        trans[r["pin10"]].append(int(r["change_year"]))
trans = {k: sorted(v) for k, v in trans.items()}

bridge_pins = {r["pin10"] for r in rd(BRIDGE)}
token_pins = {p for p in wreck if p not in bridge_pins}
expected = {}
for pin, years in wreck.items():
    if pin not in first_yes and pin not in trans:
        continue
    e, l = min(years), max(years)
    fy = first_yes.get(pin)
    tv = trans.get(pin)
    in_bridge = pin in bridge_pins
    in_token = pin in token_pins
    basis = "+".join([s for s, c in (("BRIDGE", in_bridge), ("TOKEN", in_token)) if c])
    expected[pin] = dict(
        basis=basis, count=len(years), e=e, l=l, fy=fy,
        tr=tv[0] if tv else None, tr_all=("%s" % ";".join(map(str, tv))) if tv else "",
        lag_fy=(fy - e) if fy is not None else None,
        lag_tr=(tv[0] - e) if tv else None,
        multi="Y" if len(years) > 1 else "N",
        ss="[SS]" if in_bridge else "",
        lag_fy_lw=(fy - l) if fy is not None else None,
        lag_tr_lw=(tv[0] - l) if tv else None,
        lag_tr_lt=(tv[-1] - e) if tv else None,
    )

join = rd(OUT / "t13l-pin-join.csv")
if len(join) != len(expected):
    bad(f"join row count {len(join)} != expected {len(expected)}")
if {r["pin10"] for r in join} != set(expected):
    bad("join pin set differs from expected")


def s(x):
    return "" if x is None else str(x)


for r in join:
    p = r["pin10"]
    if p not in expected:
        continue
    e = expected[p]
    checks = {
        "wrecking_basis_label": e["basis"],
        "wrecking_permit_count": str(e["count"]),
        "earliest_wrecking_year": str(e["e"]),
        "latest_wrecking_year": str(e["l"]),
        "first_yes_year": s(e["fy"]),
        "lag_first_yes": s(e["lag_fy"]),
        "transition_change_year": s(e["tr"]),
        "transition_change_years_all": e["tr_all"],
        "lag_transition": s(e["lag_tr"]),
        "multi_wrecking_pin": e["multi"],
        "situs_snapshot": e["ss"],
        "lag_first_yes_latest_wrecking": s(e["lag_fy_lw"]),
        "lag_transition_latest_wrecking": s(e["lag_tr_lw"]),
        "lag_transition_latest_transition": s(e["lag_tr_lt"]),
    }
    for col, want in checks.items():
        if r[col] != want:
            bad(f"{p} {col}: got {r[col]!r} want {want!r}")
    # trace: every lag is its own (event_year, wrecking_year) difference
    if r["first_yes_year"] and r["lag_first_yes"]:
        if int(r["first_yes_year"]) - int(r["earliest_wrecking_year"]) != int(r["lag_first_yes"]):
            bad(f"{p} lag_first_yes trace fail")
    if r["transition_change_year"] and r["lag_transition"]:
        if int(r["transition_change_year"]) - int(r["earliest_wrecking_year"]) != int(r["lag_transition"]):
            bad(f"{p} lag_transition trace fail")

# recompute distribution from join CSV
def med(v):
    v = sorted(v); n = len(v)
    if n == 0: return ""
    if n % 2: return str(v[n // 2])
    m = (v[n // 2 - 1] + v[n // 2]) / 2
    return str(int(m)) if m == int(m) else f"{m:.1f}"


def bkt(v):
    return dict(le0=sum(1 for x in v if x <= 0), b13=sum(1 for x in v if 1 <= x <= 3),
                b47=sum(1 for x in v if 4 <= x <= 7), gt7=sum(1 for x in v if x > 7))


cols = {"first_yes": "lag_first_yes", "transition": "lag_transition",
        "first_yes_lw": "lag_first_yes_latest_wrecking",
        "transition_lw": "lag_transition_latest_wrecking",
        "transition_lt": "lag_transition_latest_transition"}
metric = {"first_yes": "first_yes", "transition": "transition", "first_yes_lw": "first_yes_lw",
          "transition_lw": "transition_lw", "transition_lt": "transition_lt"}
dist = {r["metric"]: r for r in rd(OUT / "t13l-lag-distribution.csv")}
for key, col in cols.items():
    vals = [int(r[col]) for r in join if r[col] != ""]
    row = dist[metric[key]]
    b = bkt(vals); n = len(vals)
    if row["n"] != str(n): bad(f"dist {key} n")
    if row["median"] != med(vals): bad(f"dist {key} median {row['median']} vs {med(vals)}")
    if row["min"] != str(min(vals)): bad(f"dist {key} min")
    if row["max"] != str(max(vals)): bad(f"dist {key} max")
    for k, rk in (("le0", "bucket_le0_n"), ("b13", "bucket_1_3_n"), ("b47", "bucket_4_7_n"), ("gt7", "bucket_gt7_n")):
        if row[rk] != str(b[k]): bad(f"dist {key} {rk}")

cen = {r["set_name"]: r for r in rd(OUT / "t13l-precedence-census.csv")}
for label, col in (("LAG-FIRST-YES-PRIMARY", "lag_first_yes"), ("LAG-TRANSITION-PRIMARY", "lag_transition")):
    vals = [int(r[col]) for r in join if r[col] != ""]
    gt0 = sum(1 for x in vals if x > 0); le0 = sum(1 for x in vals if x <= 0)
    row = cen[label]
    if row["lag_gt0_n"] != str(gt0) or row["lag_le0_n"] != str(le0) or row["denominator_pins"] != str(len(vals)):
        bad(f"census {label}")

print("verified rows:", len(join), "| mismatch count:", mismatch)
sys.exit(1 if mismatch else 0)
