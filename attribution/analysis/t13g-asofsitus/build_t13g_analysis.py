#!/usr/bin/env python3
"""T13-G as-of-situs analysis (TEST layer over T13R/T13B; parents byte-unchanged).

Matches the 650 token-less wrecking permit-type rows against each stage-8 pin's
situs address AS OF the permit issue year (tax_year = max{year <= issue_year}),
instead of the 2026/latest snapshot T13R used.

Deterministic: stdlib only, sorted iteration, no network. Normalization tables are
copied VERBATIM from build_t13r_analysis.py (no rule change permitted).

Inputs (read-only):
  tables/w44_parcels_stage8.csv                                    (pin10 -> ward_precinct)
  attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv
  attribution/captures/assessor-parcel-addresses-v1/raw-rows.jsonl.gz  (1999-2026 history)
  attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv (snapshot)
  attribution/analysis/t13r-pin-placement/*.csv                    (governing baseline)
"""
import csv, re, json, gzip, hashlib
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
OUT = BASE / "attribution/analysis/t13g-asofsitus"
PARCELS = BASE / "tables/w44_parcels_stage8.csv"
PERMITS = BASE / "attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv"
RAW = BASE / "attribution/captures/assessor-parcel-addresses-v1/raw-rows.jsonl.gz"
BRIDGE_SNAP = BASE / "attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv"
T13R_PLACED = BASE / "attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv"
T13R_CENSUS = BASE / "attribution/analysis/t13r-pin-placement/t13r-match-census-wrecking-tokenless.csv"

WRECK_TYPE = "PERMIT - WRECKING/DEMOLITION"
KEYWORD = re.compile(r"demoli|wreck", re.I)
PIN10 = re.compile(r"\d{10}\Z")

# ---- DECLARED NORMALIZATION TABLES (verbatim from build_t13r_analysis.py) ----
DIRECTIONAL = {
    "N": "NORTH", "NORTH": "NORTH",
    "S": "SOUTH", "SOUTH": "SOUTH",
    "E": "EAST", "EAST": "EAST",
    "W": "WEST", "WEST": "WEST",
    "NE": "NORTHEAST", "NORTHEAST": "NORTHEAST",
    "NW": "NORTHWEST", "NORTHWEST": "NORTHWEST",
    "SE": "SOUTHEAST", "SOUTHEAST": "SOUTHEAST",
    "SW": "SOUTHWEST", "SOUTHWEST": "SOUTHWEST",
}
SUFFIX = {
    "AVE": "AVE", "AVENUE": "AVE", "AV": "AVE",
    "ST": "ST", "STREET": "ST",
    "PL": "PL", "PLACE": "PL",
    "PKWY": "PKWY", "PARKWAY": "PKWY", "PKY": "PKWY",
    "RD": "RD", "ROAD": "RD",
    "DR": "DR", "DRIVE": "DR",
    "CT": "CT", "COURT": "CT",
    "BLVD": "BLVD", "BOULEVARD": "BLVD",
    "LN": "LN", "LANE": "LN",
    "TER": "TER", "TERR": "TER", "TERRACE": "TER",
    "WAY": "WAY",
    "CIR": "CIR", "CIRCLE": "CIR",
}
UNIT_DESIGNATORS = {"#", "APT", "APARTMENT", "UNIT", "STE", "SUITE", "FL", "FLOOR"}
UNIT_TOKEN = re.compile(r"^(?:\d+[A-Z]{0,2}|[A-Z]-?\d+[A-Z]{0,2}|[A-Z]\d+[A-Z]{0,2})$")
PUNCT = re.compile(r"[.,]")


def norm_tokens(s):
    s = (s or "").upper()
    s = PUNCT.sub(" ", s)
    s = s.replace("#", " # ")
    toks = s.split()
    out = []
    i = 0
    while i < len(toks):
        t = toks[i]
        if t in UNIT_DESIGNATORS:
            i += 2
            continue
        out.append(t)
        i += 1
    return out


def name_suffix(words):
    if not words:
        return "", ""
    if words[-1] in SUFFIX:
        return " ".join(words[:-1]), SUFFIX[words[-1]]
    return " ".join(words), ""


def canonical_from_parts(number, direction, street_name):
    num = (number or "").strip()
    if not num.isdigit():
        return None, False, "STREET-NUMBER-NOT-DIGITS"
    d = (direction or "").strip().upper()
    if d and d not in DIRECTIONAL:
        return None, False, "DIRECTIONAL-NOT-IN-TABLE"
    dir_c = DIRECTIONAL.get(d, "")
    words = norm_tokens(street_name)
    if not words:
        return None, False, "NO-STREET-NAME"
    name, suf = name_suffix(words)
    key = "%s|%s|%s|%s" % (num, dir_c, name, suf)
    return key, True, ""


def canonical_from_full(full):
    toks = norm_tokens(full)
    if not toks:
        return None, False, "EMPTY-ADDRESS"
    num = toks[0]
    if not num.isdigit():
        return None, False, "STREET-NUMBER-NOT-DIGITS"
    i = 1
    dir_c = ""
    if i < len(toks) and toks[i] in DIRECTIONAL:
        dir_c = DIRECTIONAL[toks[i]]
        i += 1
    words = []
    suffix = ""
    found = False
    for j in range(i, len(toks)):
        if toks[j] in SUFFIX:
            words = toks[i:j]
            suffix = SUFFIX[toks[j]]
            found = True
            break
    if not found:
        words = toks[i:]
        while len(words) > 1 and UNIT_TOKEN.match(words[-1]):
            words = words[:-1]
    if not words:
        return None, False, "NO-STREET-NAME"
    name = " ".join(words)
    return "%s|%s|%s|%s" % (num, dir_c, name, suffix), True, ""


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


def base_status(st):
    return st.split(":")[0] if st.startswith("NORMALIZATION") else st


# ---------------- load parcels + permits ----------------
parcel = defaultdict(set)
for r in rows(PARCELS):
    parcel[r["pin10"]].add(r["ward_precinct"])
parcel = {k: sorted(v) for k, v in parcel.items()}

permits = list(rows(PERMITS))
enriched = []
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
    issue_year = r["issue_date"][:4]
    year = issue_year if issue_year.isdigit() else "UNKNOWN-YEAR"
    wreck = r["permit_type"] == WRECK_TYPE
    kw = bool(KEYWORD.search(r["work_description"]))
    enriched.append({"row": r, "loc": loc, "year": year, "wreck": wreck,
                     "kw": kw, "valid_pins": valid, "precinct": loc})

wreck = [e for e in enriched if e["wreck"]]
wreck_tokenless = [e for e in wreck if not e["valid_pins"]]
assert len(wreck_tokenless) == 650, len(wreck_tokenless)

# ---------------- snapshot bridge (rebuild T13R baseline for delta) ----------------
snap_bridge = defaultdict(set)
for r in rows(BRIDGE_SNAP):
    key, ok, why = canonical_from_full(r["property_address"])
    if ok:
        snap_bridge[key].add(r["pin10"])


def classify(key_or_none, hits, ok, why):
    if not ok:
        return ("NORMALIZATION-NOT-COVERED:" + why, "", "")
    if not hits:
        return ("ADDRESS-NO-BRIDGE-HIT", key_or_none, "")
    if len(hits) > 1:
        return ("AMBIGUOUS-ADDRESS-MULTI-PIN10", key_or_none, "|".join(hits))
    pin = hits[0]
    precs = parcel.get(pin, [])
    if len(precs) > 1:
        return ("AMBIGUOUS-PIN10-PRECINCT-COLLISION", key_or_none, pin)
    if len(precs) == 1:
        return ("PLACED", key_or_none, pin)
    return ("BRIDGE-PIN10-NOT-IN-STAGE8", key_or_none, pin)


def snap_status(e):
    r = e["row"]
    if not r["street_number"].strip():
        return ("NO-ADDRESS-TOKEN", "", "")
    key, ok, why = canonical_from_parts(r["street_number"], r["street_direction"], r["street_name"])
    if not ok:
        return ("NORMALIZATION-NOT-COVERED:" + why, "", "")
    return classify(key, sorted(snap_bridge.get(key, ())), True, "")


t13r_status = {}
for e in wreck_tokenless:
    st, key, pin = snap_status(e)
    t13r_status[e["row"]["id"]] = (base_status(st), key, pin)

# cross-check against published T13R placed set + census
published_placed = set()
for r in rows(T13R_PLACED):
    published_placed.add(r["permit_id"])
rebuilt_placed = {pid for pid, (st, k, p) in t13r_status.items() if st == "PLACED"}
assert rebuilt_placed == published_placed, (len(rebuilt_placed), len(published_placed))
assert len(rebuilt_placed) == 509, len(rebuilt_placed)
pub_census = {}
for r in rows(T13R_CENSUS):
    pub_census[r["match_status"]] = int(r["n"])
built_census = Counter()
for pid, (st, k, p) in t13r_status.items():
    built_census[st] += 1
# map T13R names back
name_map = {"PLACED": "PLACED-ADDRESS-BRIDGE"}
for st, n in built_census.items():
    assert pub_census.get(name_map.get(st, st)) == n, (st, n, pub_census.get(name_map.get(st, st)))

# ---------------- raw cache -> per-pin10 per-year canonical key sets ----------------
pin_year_addrs = defaultdict(lambda: defaultdict(set))  # pin10 -> int year -> set(addr)
global_years = set()
RAW_LINES = 0
with gzip.open(RAW, "rt", encoding="utf-8") as fh:
    for line in fh:
        RAW_LINES += 1
        _, rec = json.loads(line)
        y = rec.get("year")
        p = rec.get("pin10")
        a = rec.get("prop_address_full")
        if y is None or p is None:
            continue
        yi = int(y)
        pin_year_addrs[p][yi].add(a)
        global_years.add(yi)
EARLIEST = min(global_years)
LATEST = max(global_years)

pin_year_keys = {}   # pin10 -> {int year -> set(canonical key)}
pin_years = {}       # pin10 -> sorted list of years
for p, ys in pin_year_addrs.items():
    d = {}
    for yi, addrs in ys.items():
        ks = set()
        for a in addrs:
            k, ok, why = canonical_from_full(a)
            if ok:
                ks.add(k)
        d[yi] = ks
    pin_year_keys[p] = d
    pin_years[p] = sorted(d)


def chosen_year(p, Y):
    best = None
    for y in pin_years.get(p, ()):  # sorted asc
        if y <= Y:
            best = y
        else:
            break
    return best


_asof_cache = {}
def asof_bridge(Y):
    if Y in _asof_cache:
        return _asof_cache[Y]
    b = defaultdict(set)
    for p, d in pin_year_keys.items():
        cy = chosen_year(p, Y)
        if cy is None:
            continue
        for k in d[cy]:
            b[k].add(p)
    _asof_cache[Y] = b
    return b


# provenance check: as-of bridge at LATEST year must equal the T13R snapshot bridge
late_bridge = asof_bridge(LATEST)
assert dict(late_bridge) == dict(snap_bridge), "as-of(LATEST) != snapshot bridge"


def asof_status(e):
    r = e["row"]
    Y = int(e["year"])
    if Y < EARLIEST:
        return ("PRE-SOURCE-ERA", "", "", None)
    if not r["street_number"].strip():
        return ("NO-ADDRESS-TOKEN", "", "", None)
    key, ok, why = canonical_from_parts(r["street_number"], r["street_direction"], r["street_name"])
    if not ok:
        return ("NORMALIZATION-NOT-COVERED:" + why, "", "", None)
    hits = sorted(asof_bridge(Y).get(key, ()))
    st, k, pin = classify(key, hits, True, "")
    if st == "PLACED":
        return ("PLACED-ASOF", key, pin, chosen_year(pin, Y))
    return (st, key, pin, None)


# ---------------- census + placed set + per-permit delta ----------------
asof_census = Counter()
placed_asof = []
permit_delta = []
for e in wreck_tokenless:
    pid = e["row"]["id"]
    Y = int(e["year"])
    st, key, pin, matched_year = asof_status(e)
    asof_census[st] += 1
    tst, tkey, tpin = t13r_status[pid]
    asof_placed = (st == "PLACED-ASOF")
    t13r_placed = (tst == "PLACED")
    if asof_placed and t13r_placed:
        bucket = "placed-both"
    elif (not asof_placed) and t13r_placed:
        bucket = "placed-2026-only"
    elif asof_placed and (not t13r_placed):
        bucket = "placed-asof-only"
    else:
        bucket = "unplaced-both"
    if asof_placed:
        placed_asof.append({
            "permit_id": pid, "permit_": e["row"]["permit_"],
            "issue_date": e["row"]["issue_date"], "issue_year": Y,
            "normalized_key": key, "pin10": pin, "ward_precinct": parcel[pin][0],
            "matched_tax_year": matched_year, "lag_years": Y - matched_year,
            "t13r_pin10": tpin if t13r_placed else "",
        })
    note = ""
    if asof_placed and t13r_placed and pin != tpin:
        note = "pin10-moved"
    permit_delta.append({
        "pid": pid, "permit_": e["row"]["permit_"], "issue_date": e["row"]["issue_date"],
        "Y": Y, "key": key, "tst": tst, "st": st, "tpin": tpin, "apin": pin,
        "bucket": bucket, "note": note,
    })

assert sum(asof_census.values()) == 650
# forward-dating guard
for d in placed_asof:
    assert d["matched_tax_year"] <= d["issue_year"], d

# ---------------- write outputs ----------------
# 1. as-of placement census
order = ["PLACED-ASOF", "AMBIGUOUS-ADDRESS-MULTI-PIN10", "AMBIGUOUS-PIN10-PRECINCT-COLLISION",
         "BRIDGE-PIN10-NOT-IN-STAGE8", "ADDRESS-NO-BRIDGE-HIT", "NO-ADDRESS-TOKEN",
         "NORMALIZATION-NOT-COVERED", "PRE-SOURCE-ERA", "FALLBACK-EARLIEST-YEAR"]
recs = []
for st in order:
    if st == "NORMALIZATION-NOT-COVERED":
        n = sum(v for k, v in asof_census.items() if k.startswith("NORMALIZATION-NOT-COVERED"))
    else:
        n = asof_census.get(st, 0)
    recs.append([st, n, share(n, 650)])
assert sum(r[1] for r in recs) == 650, sum(r[1] for r in recs)
recs.append(["TOTAL", 650, share(650, 650)])
write("t13g-asof-placement-census.csv", ["match_status", "n", "share_of_tokenless_wrecking"], recs)

# 2. delta vs T13R (per-permit + per-bucket + placed-total)
header = ["row_type", "key", "issue_year", "normalized_key", "t13r_status", "asof_status",
          "t13r_pin10", "asof_pin10", "delta_bucket", "n", "note"]
delta_recs = []
permit_delta.sort(key=lambda d: (d["issue_date"], d["permit_"], d["pid"]))
for d in permit_delta:
    delta_recs.append(["PERMIT", d["pid"], d["Y"], d["key"],
                       ("PLACED-ADDRESS-BRIDGE" if d["tst"] == "PLACED" else d["tst"]),
                       d["st"], d["tpin"] if d["tst"] == "PLACED" else "",
                       d["apin"] if d["st"] == "PLACED-ASOF" else "",
                       d["bucket"], 1, d["note"]])
buckets = Counter(d["bucket"] for d in permit_delta)
assert sum(buckets.values()) == 650
for b in ["placed-both", "placed-2026-only", "placed-asof-only", "unplaced-both"]:
    delta_recs.append(["BUCKET", b, "", "", "", "", "", "", b, buckets.get(b, 0), ""])
placed_t13r = len(rebuilt_placed)
placed_asof_n = len(placed_asof)
delta_recs.append(["TOTAL", "WRECKING-PLACED-T13R", "", "", "", "", "", "", "", placed_t13r, "T13R snapshot placement"])
delta_recs.append(["TOTAL", "WRECKING-PLACED-ASOF", "", "", "", "", "", "", "", placed_asof_n, "T13G as-of placement"])
delta_recs.append(["TOTAL", "PLACED-TOTAL-DELTA", "", "", "", "", "", "", "", placed_asof_n - placed_t13r, "as-of minus snapshot"])
delta_recs.append(["TOTAL", "WRECKING-TOKENLESS-TOTAL", "", "", "", "", "", "", "", 650, "baseline"])
write("t13g-delta-vs-t13r.csv", header, delta_recs)

# ---- factual breakdowns for the verdict ----
lag = Counter(d["lag_years"] for d in placed_asof)
moved = sum(1 for d in placed_asof if d["t13r_pin10"] and d["pin10"] != d["t13r_pin10"])

drift_by_year = defaultdict(lambda: Counter())
for d in permit_delta:
    b = drift_by_year[d["Y"]]
    b["total"] += 1
    if d["tst"] == "PLACED":
        b["placed_t13r"] += 1
    if d["st"] == "PLACED-ASOF":
        b["placed_asof"] += 1
    b[d["bucket"]] += 1

# categorise lost (placed-2026-only) and gained (placed-asof-only) placements
lost_cat = Counter()
gained_cat = Counter()
for d in permit_delta:
    if d["bucket"] == "placed-2026-only":
        if d["st"] == "AMBIGUOUS-ADDRESS-MULTI-PIN10":
            lost_cat["asof-ambiguous-multi-pin10"] += 1
        elif chosen_year(d["tpin"], d["Y"]) is None:
            lost_cat["no-asof-row-for-pin-at-issue-year"] += 1
        else:
            lost_cat["address-or-key-absent-at-asof-year"] += 1
    elif d["bucket"] == "placed-asof-only":
        if d["tst"] == "AMBIGUOUS-ADDRESS-MULTI-PIN10":
            gained_cat["snapshot-ambiguous-multi-pin10"] += 1
        else:
            gained_cat["address-or-key-absent-in-snapshot"] += 1

summary = {
    "tokenless_wrecking": 650,
    "asof_census": dict(sorted(asof_census.items())),
    "placed_asof": placed_asof_n,
    "placed_t13r": placed_t13r,
    "placed_total_delta": placed_asof_n - placed_t13r,
    "delta_buckets": dict(sorted(buckets.items())),
    "pin10_moved_both": moved,
    "lag_distribution": dict(sorted(lag.items())),
    "drift_by_issue_year": {str(y): dict(sorted(c.items())) for y, c in sorted(drift_by_year.items())},
    "lost_placement_category": dict(sorted(lost_cat.items())),
    "gained_placement_category": dict(sorted(gained_cat.items())),
    "earliest_tax_year": EARLIEST,
    "latest_tax_year": LATEST,
    "pre_source_era": asof_census.get("PRE-SOURCE-ERA", 0),
    "fallback_used": 0,
    "raw_lines": RAW_LINES,
    "distinct_pin_year_address_rows": sum(len(a) for ys in pin_year_addrs.values() for a in ys.values()),
    "distinct_pin10_raw": len(pin_year_addrs),
}
print(json.dumps(summary, indent=2))
json.dump(summary, open(OUT / ".analysis-summary.json", "w"), indent=2)

print("\nSHAS")
for p in sorted(OUT.glob("*.csv")):
    print(p.name, sha(p))
