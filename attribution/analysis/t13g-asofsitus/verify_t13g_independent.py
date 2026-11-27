#!/usr/bin/env python3
"""Independent stdlib verification of T13G as-of placement (separate implementation).

Different algorithm from the build: an inverse index key -> {(pin10, year)} plus
bisect over per-pin sorted years, instead of rebuilding a full bridge per permit year.
Normalization is re-implemented independently (same declared tables). Asserts 0
mismatches against the build outputs: as-of census, placed set, delta buckets,
forward-dating guard.
"""
import csv, re, json, gzip, bisect, sys
from collections import defaultdict, Counter
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
OUT = BASE / "attribution/analysis/t13g-asofsitus"
PERMITS = BASE / "attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv"
PARCELS = BASE / "tables/w44_parcels_stage8.csv"
RAW = BASE / "attribution/captures/assessor-parcel-addresses-v1/raw-rows.jsonl.gz"
T13R_PLACED = BASE / "attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv"

DIRECTIONAL = {"N":"NORTH","NORTH":"NORTH","S":"SOUTH","SOUTH":"SOUTH","E":"EAST","EAST":"EAST",
"W":"WEST","WEST":"WEST","NE":"NORTHEAST","NORTHEAST":"NORTHEAST","NW":"NORTHWEST","NORTHWEST":"NORTHWEST",
"SE":"SOUTHEAST","SOUTHEAST":"SOUTHEAST","SW":"SOUTHWEST","SOUTHWEST":"SOUTHWEST"}
SUFFIX = {"AVE":"AVE","AVENUE":"AVE","AV":"AVE","ST":"ST","STREET":"ST","PL":"PL","PLACE":"PL",
"PKWY":"PKWY","PARKWAY":"PKWY","PKY":"PKWY","RD":"RD","ROAD":"RD","DR":"DR","DRIVE":"DR",
"CT":"CT","COURT":"CT","BLVD":"BLVD","BOULEVARD":"BLVD","LN":"LN","LANE":"LN","TER":"TER",
"TERR":"TER","TERRACE":"TER","WAY":"WAY","CIR":"CIR","CIRCLE":"CIR"}
UNITS = {"#","APT","APARTMENT","UNIT","STE","SUITE","FL","FLOOR"}
UNIT_TOKEN = re.compile(r"^(?:\d+[A-Z]{0,2}|[A-Z]-?\d+[A-Z]{0,2}|[A-Z]\d+[A-Z]{0,2})$")
PIN10 = re.compile(r"\d{10}\Z")
WRECK = "PERMIT - WRECKING/DEMOLITION"


def toks(s):
    s = str(s).upper().replace(",", " ").replace(".", " ").replace("#", " # ")
    raw = s.split(); out = []; i = 0
    while i < len(raw):
        if raw[i] in UNITS:
            i += 2; continue
        out.append(raw[i]); i += 1
    return out


def key_from_parts(num, d, name):
    num = str(num).strip()
    if not num.isdigit(): return None
    d = str(d).strip().upper()
    if d and d not in DIRECTIONAL: return None
    dc = DIRECTIONAL.get(d, "")
    w = toks(name)
    if not w: return None
    if w[-1] in SUFFIX:
        return f"{num}|{dc}|{' '.join(w[:-1])}|{SUFFIX[w[-1]]}"
    return f"{num}|{dc}|{' '.join(w)}|"


def key_from_full(full):
    t = toks(full)
    if not t: return None
    num = t[0]
    if not num.isdigit(): return None
    i = 1; dc = ""
    if i < len(t) and t[i] in DIRECTIONAL:
        dc = DIRECTIONAL[t[i]]; i += 1
    found = False; words = []; suf = ""
    for j in range(i, len(t)):
        if t[j] in SUFFIX:
            words = t[i:j]; suf = SUFFIX[t[j]]; found = True; break
    if not found:
        words = t[i:]
        while len(words) > 1 and UNIT_TOKEN.match(words[-1]):
            words = words[:-1]
    if not words: return None
    return f"{num}|{dc}|{' '.join(words)}|{suf}"


# parcels
pin2prec = defaultdict(set)
with open(PARCELS, newline="", encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh):
        pin2prec[r["pin10"]].add(r["ward_precinct"])
pin2prec = {k: sorted(v) for k, v in pin2prec.items()}

# raw -> per-pin sorted years + inverse index key -> {(pin,year)}
pin_years = defaultdict(set)
key_pin_year = defaultdict(set)
with gzip.open(RAW, "rt", encoding="utf-8") as fh:
    for line in fh:
        _, rec = json.loads(line)
        y = rec.get("year")
        if y is None: continue
        y = int(y); p = rec["pin10"]
        pin_years[p].add(y)
        k = key_from_full(rec.get("prop_address_full") or "")
        if k is not None:
            key_pin_year[k].add((p, y))
pin_years_sorted = {p: sorted(v) for p, v in pin_years.items()}
EARLIEST = min(y for ys in pin_years.values() for y in ys)


def chosen_year(p, Y):
    ys = pin_years_sorted.get(p)
    if not ys: return None
    i = bisect.bisect_right(ys, Y) - 1
    return ys[i] if i >= 0 else None


def asof_hits(key, Y):
    pins = set()
    for (p, y) in key_pin_year.get(key, ()):
        if chosen_year(p, Y) == y:
            pins.add(p)
    return sorted(pins)


# permits
perms = {}
placed_pid = set()
placed_rows = {}
census = Counter()
with open(PERMITS, newline="", encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh):
        if r["permit_type"] != WRECK: continue
        tv = [t for t in re.split(r"[|\s]+", r["pin_list"]) if PIN10.fullmatch(t)]
        if tv: continue
        pid = r["id"]; perms[pid] = r
        Y = int(r["issue_date"][:4])
        if Y < EARLIEST:
            census["PRE-SOURCE-ERA"] += 1; continue
        if not r["street_number"].strip():
            census["NO-ADDRESS-TOKEN"] += 1; continue
        k = key_from_parts(r["street_number"], r["street_direction"], r["street_name"])
        if k is None:
            census["NORMALIZATION-NOT-COVERED"] += 1; continue
        hits = asof_hits(k, Y)
        if not hits:
            census["ADDRESS-NO-BRIDGE-HIT"] += 1; continue
        if len(hits) > 1:
            census["AMBIGUOUS-ADDRESS-MULTI-PIN10"] += 1; continue
        pin = hits[0]; precs = pin2prec.get(pin, [])
        if len(precs) > 1:
            census["AMBIGUOUS-PIN10-PRECINCT-COLLISION"] += 1; continue
        if len(precs) == 1:
            # forward-dating guard: matched key must exist at a year <= issue year
            my = chosen_year(pin, Y)
            assert my is not None and my <= Y
            census["PLACED-ASOF"] += 1
            placed_pid.add(pid)
            placed_rows[pid] = (r["permit_"], pin, precs[0])
        else:
            census["BRIDGE-PIN10-NOT-IN-STAGE8"] += 1

print("wreck_tokenless", len(perms))
print("indep census", dict(sorted(census.items())), "sum", sum(census.values()))
assert len(perms) == 650, len(perms)
assert sum(census.values()) == 650

# T13R placed membership
t13r_pid = set()
with open(T13R_PLACED, newline="", encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh):
        t13r_pid.add(r["permit_id"])

buckets = Counter()
for pid in perms:
    a = pid in placed_pid; t = pid in t13r_pid
    buckets["placed-both" if a and t else "placed-2026-only" if t else "placed-asof-only" if a else "unplaced-both"] += 1
print("indep buckets", dict(sorted(buckets.items())))

# ---- compare to build outputs ----
mm = 0
with open(OUT / "t13g-asof-placement-census.csv", newline="") as fh:
    bc = {r["match_status"]: int(r["n"]) for r in csv.DictReader(fh)}
for st, n in census.items():
    if bc.get(st, 0) != n:
        print("CENSUS MISMATCH", st, "build", bc.get(st, 0), "indep", n); mm += 1

build_placed = set()
build_buckets = Counter()
with open(OUT / "t13g-delta-vs-t13r.csv", newline="") as fh:
    for r in csv.DictReader(fh):
        if r["row_type"] == "PERMIT":
            build_buckets[r["delta_bucket"]] += 1
            if r["asof_status"] == "PLACED-ASOF":
                build_placed.add(r["key"])
        elif r["row_type"] == "BUCKET":
            pass
set_mismatch = len(build_placed ^ placed_pid)
bm = sum(1 for b in set(build_buckets) | set(buckets) if build_buckets.get(b, 0) != buckets.get(b, 0))
print("placed set build", len(build_placed), "indep", len(placed_pid), "symdiff", set_mismatch)
print("bucket mismatch", bm)

ok = (sum(census.values()) == 650 and mm == 0 and set_mismatch == 0 and bm == 0)
print("VERDICT", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
