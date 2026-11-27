#!/usr/bin/env python3
"""T13-L signed-lag analysis (demolition -> renovation), stdlib only.

Deterministic: sorted iteration, lineterminator='\n', no network, no clock.
Inputs read-only; parent artifacts never written.

Conventions declared BEFORE computation (see t13l-delta-note.md / close):
  lag > 0  => wrecking year precedes the renovation event year.
  year-only resolution; earliest wrecking year per pin is primary; latest
  wrecking year is the declared sensitivity, never swapped silently.
  first-yes and transition are reported separately, never averaged.
  multi-TRANSITION pin: earliest change_year is primary, all change_years
  listed, latest change_year is a declared sensitivity column.
"""
import csv, re, hashlib, json
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
OUT = BASE / "attribution/analysis/t13l-lag"
PARCELS = BASE / "tables/w44_parcels_stage8.csv"
PERMITS = BASE / "attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv"
BRIDGE = BASE / "attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv"
ONSETS = BASE / "attribution/analysis/condition-transitions/e19-renovation-onsets.csv"
TIMING = BASE / "attribution/analysis/condition-transitions/e19-transition-event-timing.csv"

WRECK_TYPE = "PERMIT - WRECKING/DEMOLITION"
PIN10 = re.compile(r"\d{10}\Z")
SS = "[SS]"


def rows(p):
    with p.open(newline="", encoding="utf-8-sig") as fh:
        yield from csv.DictReader(fh)


def write(name, header, records):
    with (OUT / name).open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(records)


def share(n, d):
    return f"{n / d:.6f}" if d else "0.000000"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def median_str(vals):
    s = sorted(vals)
    n = len(s)
    if n == 0:
        return ""
    if n % 2:
        return str(s[n // 2])
    m = (s[n // 2 - 1] + s[n // 2]) / 2.0
    return str(int(m)) if m == int(m) else f"{m:.1f}"


def buckets(vals):
    b = {"le0": 0, "1_3": 0, "4_7": 0, "gt7": 0}
    for v in vals:
        if v <= 0:
            b["le0"] += 1
        elif v <= 3:
            b["1_3"] += 1
        elif v <= 7:
            b["4_7"] += 1
        else:
            b["gt7"] += 1
    assert sum(b.values()) == len(vals)
    return b


# ---------------- load placed-wrecking permits ----------------
parcel = defaultdict(set)
for r in rows(PARCELS):
    parcel[r["pin10"]].add(r["ward_precinct"])

# wrecking permits per pin: {pin10: [dict(permit_id, permit_, year, source)]}
wreck = defaultdict(list)

# token-placed wrecking rows (T13B logic: valid pin10 token, resolves to stage-8,
# single precinct). This is the single declared pass over input 4.
for r in rows(PERMITS):
    if r["permit_type"] != WRECK_TYPE:
        continue
    toks = [t for t in re.split(r"[|\s]+", r["pin_list"]) if t]
    valid = [t for t in toks if PIN10.fullmatch(t)]
    if not valid:
        continue
    resolved = [t for t in valid if t in parcel]
    if any(len(parcel[t]) > 1 for t in resolved):
        continue
    if not resolved:
        continue
    found = sorted({p for t in resolved for p in parcel[t]})
    if len(found) != 1:
        continue
    pin = resolved[0]
    year = r["issue_date"][:4]
    assert year.isdigit()
    wreck[pin].append({"permit_id": r["id"], "permit_": r["permit_"],
                       "year": int(year), "source": "TOKEN"})

# bridge-placed wrecking rows (input 1)
for r in rows(BRIDGE):
    assert r["issue_year"].isdigit()
    wreck[r["pin10"]].append({"permit_id": r["permit_id"], "permit_": r["permit_"],
                              "year": int(r["issue_year"]), "source": "BRIDGE"})

placed_pins = set(wreck)
n_permits = sum(len(v) for v in wreck.values())
multi_pins = sorted(p for p, v in wreck.items() if len(v) > 1)

# ---------------- E19 sets ----------------
first_yes = {}
for r in rows(ONSETS):
    if r["record_type"] == "FIRST-YES-PIN":
        assert r["pin10"] not in first_yes
        first_yes[r["pin10"]] = int(r["year"])

transition = defaultdict(list)
for r in rows(TIMING):
    if r["record_type"] == "TRANSITION":
        transition[r["pin10"]].append(int(r["change_year"]))
for k in transition:
    transition[k] = sorted(transition[k])

# ---------------- intersect ----------------
inter = sorted(p for p in placed_pins if p in first_yes or p in transition)
noninter = sorted(p for p in placed_pins if p not in first_yes and p not in transition)
assert len(inter) + len(noninter) == len(placed_pins)

JOIN_HDR = ["pin10", "wrecking_basis_label", "wrecking_permit_count",
            "wrecking_permits", "wrecking_issue_years_all",
            "earliest_wrecking_year", "latest_wrecking_year",
            "first_yes_year", "lag_first_yes",
            "transition_change_year", "transition_change_years_all", "lag_transition",
            "multi_wrecking_pin", "situs_snapshot",
            "lag_first_yes_latest_wrecking", "lag_transition_latest_wrecking",
            "lag_transition_latest_transition"]

join_rows = []
dist = {}
for pin in inter:
    recs = sorted(wreck[pin], key=lambda d: (d["year"], d["permit_id"]))
    sources = sorted({d["source"] for d in recs})
    basis = "+".join(sources)
    years = [d["year"] for d in recs]
    earliest, latest = min(years), max(years)
    fy = first_yes.get(pin)
    try_ = transition.get(pin)
    tr_primary = try_[0] if try_ else None
    lag_fy = fy - earliest if fy is not None else None
    lag_tr = tr_primary - earliest if tr_primary is not None else None
    lag_fy_lw = fy - latest if fy is not None else None
    lag_tr_lw = tr_primary - latest if tr_primary is not None else None
    lag_tr_lt = try_[-1] - earliest if try_ else None
    join_rows.append([
        pin, basis, len(recs),
        ";".join(f'{d["permit_id"]}:{d["year"]}' for d in recs),
        ";".join(str(y) for y in years),
        earliest, latest,
        fy if fy is not None else "",
        lag_fy if lag_fy is not None else "",
        tr_primary if tr_primary is not None else "",
        ";".join(str(y) for y in try_) if try_ else "",
        lag_tr if lag_tr is not None else "",
        "Y" if len(recs) > 1 else "N",
        SS if "BRIDGE" in sources else "",
        lag_fy_lw if lag_fy_lw is not None else "",
        lag_tr_lw if lag_tr_lw is not None else "",
        lag_tr_lt if lag_tr_lt is not None else "",
    ])
    if lag_fy is not None:
        dist.setdefault("first_yes", []).append(lag_fy)
        dist.setdefault("first_yes_lw", []).append(lag_fy_lw)
    if lag_tr is not None:
        dist.setdefault("transition", []).append(lag_tr)
        dist.setdefault("transition_lw", []).append(lag_tr_lw)
        dist.setdefault("transition_lt", []).append(lag_tr_lt)

write("t13l-pin-join.csv", JOIN_HDR, join_rows)

# ---------------- distribution ----------------
DIST_HDR = ["distribution_set", "metric", "n", "median", "min", "max",
            "bucket_le0_n", "bucket_le0_share", "bucket_1_3_n", "bucket_1_3_share",
            "bucket_4_7_n", "bucket_4_7_share", "bucket_gt7_n", "bucket_gt7_share",
            "denominator_note"]
SETS = [
    ("first_yes", "LAG-FIRST-YES-PRIMARY", "placed pins intersecting FIRST-YES set"),
    ("transition", "LAG-TRANSITION-PRIMARY", "placed pins intersecting TRANSITION set"),
    ("first_yes_lw", "SENS-LAG-FIRST-YES-LATEST-WRECKING", "placed pins intersecting FIRST-YES set"),
    ("transition_lw", "SENS-LAG-TRANSITION-LATEST-WRECKING", "placed pins intersecting TRANSITION set"),
    ("transition_lt", "SENS-LAG-TRANSITION-LATEST-TRANSITION", "placed pins intersecting TRANSITION set"),
]
dist_rows = []
for key, label, note in SETS:
    vals = dist.get(key, [])
    b = buckets(vals)
    n = len(vals)
    dist_rows.append([label, key, n, median_str(vals), min(vals) if vals else "",
                      max(vals) if vals else "",
                      b["le0"], share(b["le0"], n), b["1_3"], share(b["1_3"], n),
                      b["4_7"], share(b["4_7"], n), b["gt7"], share(b["gt7"], n), note])
write("t13l-lag-distribution.csv", DIST_HDR, dist_rows)

# ---------------- precedence census ----------------
CEN_HDR = ["record_type", "set_name", "denominator_pins", "lag_gt0_n", "lag_gt0_share",
           "lag_le0_n", "lag_le0_share", "lag_eq0_n", "multi_wrecking_pins",
           "max_permits_per_pin", "note"]
cen_rows = []
for key, label, note in SETS[:2]:
    vals = dist[key]
    n = len(vals)
    gt0 = sum(1 for v in vals if v > 0)
    le0 = sum(1 for v in vals if v <= 0)
    eq0 = sum(1 for v in vals if v == 0)
    assert gt0 + le0 == n
    cen_rows.append(["PRECEDENCE", label, n, gt0, share(gt0, n), le0, share(le0, n),
                     eq0, "", "", note])
cen_rows.append(["DENOMINATOR", "NON-INTERSECTING-PLACED-PINS", len(noninter),
                 "", "", "", "", "", "", "", "placed-wrecking pins with no E19 intersection (counted, not dropped)"])
cen_rows.append(["DENOMINATOR", "PLACED-PINS-DISTINCT", len(placed_pins),
                 "", "", "", "", "", "", "", "distinct pin10 in token-placed + bridge-placed wrecking set"])
cen_rows.append(["DENOMINATOR", "PLACED-WRECKING-PERMITS", n_permits,
                 "", "", "", "", "", "", "", "3 token-placed + 509 bridge-placed"])
cen_rows.append(["DENOMINATOR", "MULTI-WRECKING-PINS", len(multi_pins),
                 "", "", "", "", "", "", max(len(v) for v in wreck.values()),
                 "pins carrying >1 wrecking permit; earliest year is primary"])
write("t13l-precedence-census.csv", CEN_HDR, cen_rows)

# ---------------- asserts / reconciliation ----------------
assert len(join_rows) == len(inter)
assert len(inter) + len(noninter) == len(placed_pins) == 469
assert len(inter) == 97 and len(noninter) == 372
assert n_permits == 512
assert len(multi_pins) == 40
assert len(dist["first_yes"]) == 54
assert len(dist["transition"]) == 58
assert sum(1 for p in inter if p in first_yes and p in transition) == 15
assert len([p for p in first_yes if p in transition]) == 17
assert sum(len(v) for p, v in transition.items() if p in placed_pins) == 59
assert sum(1 for p, v in wreck.items() if any(d["source"] == "TOKEN" for d in v)) == 3

summary = {
    "placed_permits": n_permits,
    "placed_pins_distinct": len(placed_pins),
    "multi_wrecking_pins": len(multi_pins),
    "intersecting_pins": len(inter),
    "non_intersecting_pins": len(noninter),
    "first_yes_n": len(dist["first_yes"]),
    "transition_n": len(dist["transition"]),
    "both_n": sum(1 for p in inter if p in first_yes and p in transition),
    "transition_multirow_pins": sorted(p for p, v in transition.items() if len(v) > 1),
    "token_pins": sorted(p for p, v in wreck.items() if any(d["source"] == "TOKEN" for d in v)),
}
print(json.dumps(summary, indent=2, sort_keys=True))
json.dump(summary, open(OUT / ".t13l-summary.json", "w"), indent=2, sort_keys=True)

print("SHAS")
for p in sorted(OUT.glob("*.csv")):
    print(p.name, sha(p))
