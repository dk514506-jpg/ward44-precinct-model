#!/usr/bin/env python3
"""T13-R placement-gap analysis (ADDENDUM layer over T13B; T13B stays authoritative).

Exact-normalized-address joins only. No fuzzy matching, no geocoding, no coordinate
inference. Deterministic: stdlib only, sorted iteration, no network.

Inputs (read-only):
  tables/w44_parcels_stage8.csv                         (pin10 -> ward_precinct)
  attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
  attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv
"""
import csv, re, json, hashlib, os
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
OUT = BASE / "attribution/analysis/t13r-pin-placement"
PARCELS = BASE / "tables/w44_parcels_stage8.csv"
BRIDGE = BASE / "attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv"
PERMITS = BASE / "attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv"
T13B_CENSUS = BASE / "attribution/analysis/t13-demolition/t13-placement-census.csv"
T13B_PYEAR = BASE / "attribution/analysis/t13-demolition/t13-precinct-year-demolition.csv"

WRECK_TYPE = "PERMIT - WRECKING/DEMOLITION"
KEYWORD = re.compile(r"demoli|wreck", re.I)
PIN10 = re.compile(r"\d{10}\Z")

# ---- DECLARED NORMALIZATION TABLES (bound the transform; anything outside -> UNPLACED) ----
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
    """case-fold, strip punctuation, collapse whitespace, drop unit designators + following token."""
    s = (s or "").upper()
    s = PUNCT.sub(" ", s)
    s = s.replace("#", " # ")
    toks = s.split()
    out = []
    i = 0
    while i < len(toks):
        t = toks[i]
        if t in UNIT_DESIGNATORS:
            i += 2  # drop designator + its value
            continue
        out.append(t)
        i += 1
    return out


def name_suffix(words):
    """Split street-name words into (name, suffix) using the declared SUFFIX table."""
    if not words:
        return "", ""
    if words[-1] in SUFFIX:
        return " ".join(words[:-1]), SUFFIX[words[-1]]
    return " ".join(words), ""


def canonical_from_parts(number, direction, street_name):
    """Canonical key from the permit's structured fields. Returns (key, covered, reason)."""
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
    """Canonical key from the assessor prop_address_full (NUM [DIR] NAME [SUF] [UNIT...]).

    Unit stripping is deterministic and bounded:
      - once a recognised street SUFFIX is seen, every trailing token is treated
        as a unit and discarded;
      - when no suffix is present, trailing tokens matching UNIT_TOKEN are
        discarded (at least one street-name word is always retained).
    Returns (key, covered, reason). Nothing outside the declared tables yields a key.
    """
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


# ---------------- load ----------------
parcel = defaultdict(set)
for r in rows(PARCELS):
    parcel[r["pin10"]].add(r["ward_precinct"])
parcel = {k: sorted(v) for k, v in parcel.items()}

# bridge: canonical address -> set(pin10)
bridge = defaultdict(set)
bridge_covered_rows = 0
bridge_uncovered_rows = 0
bridge_key_rowcount = Counter()
for r in rows(BRIDGE):
    key, ok, why = canonical_from_full(r["property_address"])
    if not ok:
        bridge_uncovered_rows += 1
        continue
    bridge[key].add(r["pin10"])
    bridge_covered_rows += 1
    bridge_key_rowcount[key] += 1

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

# ---------------- placement by address bridge ----------------
def bridge_row(e):
    """Resolve one permit row to a placement status via exact normalized-address join."""
    r = e["row"]
    if not r["street_number"].strip():
        return ("NO-ADDRESS-TOKEN", "", "", "", "")
    key, ok, why = canonical_from_parts(r["street_number"], r["street_direction"], r["street_name"])
    if not ok:
        return ("NORMALIZATION-NOT-COVERED:" + why, "", "", "", "")
    hits = sorted(bridge.get(key, ()))
    if not hits:
        return ("ADDRESS-NO-BRIDGE-HIT", key, "", "", "")
    if len(hits) > 1:
        return ("AMBIGUOUS-ADDRESS-MULTI-PIN10", key, "|".join(hits), "", "")
    pin = hits[0]
    precs = parcel.get(pin, [])
    if len(precs) > 1:
        return ("AMBIGUOUS-PIN10-PRECINCT-COLLISION", key, pin, "|".join(precs), "")
    if len(precs) == 1:
        return ("PLACED-ADDRESS-BRIDGE", key, pin, precs[0], "")
    return ("BRIDGE-PIN10-NOT-IN-STAGE8", key, pin, "", "")

# ---- cohort A: 650 token-less wrecking permit-type rows ----
wreck = [e for e in enriched if e["wreck"]]
wreck_tokenless = [e for e in wreck if not e["valid_pins"]]
wreck_tokenless_status = Counter()
placed_records = []
for e in wreck_tokenless:
    st, key, pin, prec, extra = bridge_row(e)
    base = st.split(":")[0] if st.startswith("NORMALIZATION") else st
    wreck_tokenless_status[base] += 1
    if base == "PLACED-ADDRESS-BRIDGE":
        placed_records.append({
            "permit_id": e["row"]["id"], "permit_": e["row"]["permit_"],
            "issue_date": e["row"]["issue_date"], "issue_year": e["year"],
            "street_number": e["row"]["street_number"],
            "street_direction": e["row"]["street_direction"],
            "street_name": e["row"]["street_name"],
            "normalized_key": key, "pin10": pin, "ward_precinct": prec,
        })

# ---- cohort B: description-keyword-only demolition slice (not wrecking type) ----
kw_only = [e for e in enriched if e["kw"] and not e["wreck"]]
kw_only_tokenless = [e for e in kw_only if not e["valid_pins"]]
kw_tokenless_status = Counter()
for e in kw_only_tokenless:
    st, key, pin, prec, extra = bridge_row(e)
    base = st.split(":")[0] if st.startswith("NORMALIZATION") else st
    kw_tokenless_status[base] += 1

# ---------------- census: full reconciliation ----------------
def partition_counts(es):
    c = Counter()
    placed = 0
    amb = 0
    unpl = 0
    for e in es:
        if e["valid_pins"]:
            # PIN-token placement decides first (T13B authoritative logic)
            if e["loc"] in ("UNPLACED-PIN10-NOT-IN-STAGE8", "UNPLACED-MULTI-PRECINCT", "UNPLACED-AMBIGUOUS-PARCEL"):
                c[e["loc"]] += 1
                unpl += 1
            elif e["loc"].isdigit():
                c["PLACED-BY-PIN10-TOKEN"] += 1
                placed += 1
            else:
                c[e["loc"]] += 1
                unpl += 1
        else:
            st, key, pin, prec, extra = bridge_row(e)
            base = st.split(":")[0] if st.startswith("NORMALIZATION") else st
            c["ADDR-" + base] += 1
            if base == "PLACED-ADDRESS-BRIDGE":
                placed += 1
            elif base.startswith("AMBIGUOUS") or base == "BRIDGE-PIN10-NOT-IN-STAGE8":
                amb += 1
            else:
                unpl += 1
    return c, placed, amb, unpl

full_c, f_placed, f_amb, f_unpl = partition_counts(enriched)

# ---------------- precinct-year wrecking addendum ----------------
# placed wrecking permits: 3-by-token (T13B) + address-bridge placements
precinct_year = defaultdict(lambda: {"n": 0, "wreck": 0, "wreck_token": 0, "wreck_bridge": 0})
for e in enriched:
    p = None
    etype = None
    if e["valid_pins"] and e["loc"].isdigit():
        p = e["loc"]; etype = "token"
    elif e["wreck"] and not e["valid_pins"]:
        st, key, pin, prec, extra = bridge_row(e)
        if st == "PLACED-ADDRESS-BRIDGE":
            p = prec; etype = "bridge"
    if p is None:
        continue
    key2 = (p, e["year"])
    precinct_year[key2]["n"] += 1
    if e["wreck"]:
        precinct_year[key2]["wreck"] += 1
        if etype == "token":
            precinct_year[key2]["wreck_token"] += 1
        else:
            precinct_year[key2]["wreck_bridge"] += 1

# ---------------- 1,736 UNPLACED-PIN10-NOT-IN-STAGE8 census-only ----------------
not8 = [e for e in enriched if e["loc"] == "UNPLACED-PIN10-NOT-IN-STAGE8"]
not8_status = Counter()
not8_bridge_examples = 0
for e in not8:
    st, key, pin, prec, extra = bridge_row(e)
    base = st.split(":")[0] if st.startswith("NORMALIZATION") else st
    not8_status[base] += 1
    if base == "PLACED-ADDRESS-BRIDGE":
        not8_bridge_examples += 1

# ---------------- write outputs ----------------
# 1. declared normalization tables
recs = []
for k in sorted(DIRECTIONAL):
    recs.append(["DIRECTIONAL", k, DIRECTIONAL[k], ""])
for k in sorted(SUFFIX):
    recs.append(["SUFFIX", k, SUFFIX[k], ""])
for k in sorted(UNIT_DESIGNATORS):
    recs.append(["UNIT-DESIGNATOR-STRIPPED", k, "", "designator + following token removed"])
recs.append(["PUNCTUATION-STRIPPED", ".,#", "", "replaced by space then split"])
recs.append(["CASE", "UPPER", "", "case-fold to upper before tokenizing"])
recs.append(["MATCH-POLICY", "EXACT-NORMALIZED-STRING", "", "no fuzzy/geocode/coordinate"])
write("t13r-normalization-rules.csv",
      ["rule_class", "input_token", "canonical", "note"], recs)

# 2. match-rate census for the 650 wrecking token-less rows
order = ["PLACED-ADDRESS-BRIDGE", "AMBIGUOUS-ADDRESS-MULTI-PIN10",
         "AMBIGUOUS-PIN10-PRECINCT-COLLISION", "BRIDGE-PIN10-NOT-IN-STAGE8",
         "ADDRESS-NO-BRIDGE-HIT", "NO-ADDRESS-TOKEN", "NORMALIZATION-NOT-COVERED"]
recs = []
tot = len(wreck_tokenless)
for st in order:
    if st == "NORMALIZATION-NOT-COVERED":
        n = sum(v for k, v in wreck_tokenless_status.items() if k.startswith("NORMALIZATION-NOT-COVERED"))
    else:
        n = wreck_tokenless_status.get(st, 0)
    recs.append([st, n, share(n, tot)])
s = sum(r[1] for r in recs)
assert s == tot, (s, tot)
write("t13r-match-census-wrecking-tokenless.csv",
      ["match_status", "n", "share_of_tokenless_wrecking"], recs)

# 3. placed wrecking rows (exact replay set)
placed_records.sort(key=lambda d: (d["pin10"], d["issue_date"], d["permit_"]))
write("t13r-placed-wrecking-address-bridge.csv",
      ["permit_id", "permit_", "issue_date", "issue_year", "street_number",
       "street_direction", "street_name", "normalized_key", "pin10", "ward_precinct"],
      [[d["permit_id"], d["permit_"], d["issue_date"], d["issue_year"], d["street_number"],
        d["street_direction"], d["street_name"], d["normalized_key"], d["pin10"], d["ward_precinct"]]
       for d in placed_records])

# 4. keyword-only demolition slice census (separate)
recs = []
kwtot = len(kw_only_tokenless)
for st in order:
    if st == "NORMALIZATION-NOT-COVERED":
        n = sum(v for k, v in kw_tokenless_status.items() if k.startswith("NORMALIZATION-NOT-COVERED"))
    else:
        n = kw_tokenless_status.get(st, 0)
    recs.append([st, n, share(n, kwtot)])
assert sum(r[1] for r in recs) == kwtot
write("t13r-match-census-keyword-slice.csv",
      ["match_status", "n", "share_of_keyword_tokenless"], recs)

# 5. updated precinct-year wrecking share (ADDENDUM)
recs = []
for (p, y) in sorted(precinct_year, key=lambda t: (t[0], t[1] == "UNKNOWN-YEAR", t[1])):
    v = precinct_year[(p, y)]
    recs.append([p, y, v["n"], v["wreck"], v["wreck_token"], v["wreck_bridge"],
                 share(v["wreck"], v["n"])])
write("t13r-precinct-year-wrecking-addendum.csv",
      ["precinct", "year", "permits_n", "wrecking_permits_n", "wrecking_by_pin_token_n",
       "wrecking_by_address_bridge_n", "wrecking_share"], recs)

# 6. delta table vs T13B 3-permit baseline
t13b = {}
for r in rows(T13B_CENSUS):
    t13b[r["placement_status"]] = (int(r["n"]), int(r["wrecking_permits_n"]))
place_total = len(placed_records)
recs = [
    ["WRECKING-PLACED-T13B", t13b.get("44016", (0, 0))[1] + t13b.get("44019", (0, 0))[1], "T13B pin10-token placements (44016=1, 44019=2)"],
    ["WRECKING-PLACED-BY-ADDRESS-BRIDGE-T13R", place_total, "exact normalized-address joins"],
    ["WRECKING-PLACED-TOTAL-T13R", t13b.get("44016", (0, 0))[1] + t13b.get("44019", (0, 0))[1] + place_total, "T13B token + T13R bridge"],
    ["WRECKING-TOKENLESS-TOTAL", len(wreck_tokenless), "650 baseline"],
    ["WRECKING-TOKENLESS-UNPLACED-T13R", wreck_tokenless_status.get("ADDRESS-NO-BRIDGE-HIT", 0) + wreck_tokenless_status.get("NO-ADDRESS-TOKEN", 0) + sum(v for k, v in wreck_tokenless_status.items() if k.startswith("NORMALIZATION")), "remain UNPLACED"],
    ["WRECKING-TOKENLESS-AMBIGUOUS-T13R", wreck_tokenless_status.get("AMBIGUOUS-ADDRESS-MULTI-PIN10", 0) + wreck_tokenless_status.get("AMBIGUOUS-PIN10-PRECINCT-COLLISION", 0) + wreck_tokenless_status.get("BRIDGE-PIN10-NOT-IN-STAGE8", 0), "counted, not placed"],
]
write("t13r-delta-vs-t13b.csv", ["metric", "n", "note"], recs)

# 7. precinct-level delta (T13B vs T13R placed wrecking)
t13b_prec_wreck = {k: v[1] for k, v in t13b.items() if k.isdigit()}
t13r_prec_wreck = defaultdict(int)
for (p, y), v in precinct_year.items():
    t13r_prec_wreck[p] += v["wreck"]
recs = []
for p in sorted(set(t13b_prec_wreck) | set(t13r_prec_wreck)):
    recs.append([p, t13b_prec_wreck.get(p, 0), t13r_prec_wreck.get(p, 0),
                 t13r_prec_wreck.get(p, 0) - t13b_prec_wreck.get(p, 0)])
write("t13r-precinct-delta-vs-t13b.csv",
      ["ward_precinct", "wrecking_t13b", "wrecking_t13r", "delta"], recs)

# 8. 1,736 UNPLACED-PIN10-NOT-IN-STAGE8 census-only pass
recs = []
n1736 = len(not8)
for st in order:
    if st == "NORMALIZATION-NOT-COVERED":
        n = sum(v for k, v in not8_status.items() if k.startswith("NORMALIZATION-NOT-COVERED"))
    else:
        n = not8_status.get(st, 0)
    recs.append([st, n, share(n, n1736)])
assert sum(r[1] for r in recs) == n1736
write("t13r-unplaced-pin10-not-in-stage8-census.csv",
      ["address_bridge_status", "n", "share_of_class"], recs)

# 9. full 18,336 partition reconciliation
recs = []
for k, v in sorted(full_c.items()):
    recs.append([k, v])
recs.append(["TOTAL", sum(full_c.values())])
assert sum(full_c.values()) == len(permits), (sum(full_c.values()), len(permits))
write("t13r-partition-reconciliation.csv", ["bucket", "n"], recs)

summary = {
    "permits_total": len(permits),
    "wrecking_total": len(wreck),
    "wrecking_tokenless": len(wreck_tokenless),
    "wrecking_tokenless_status": dict(sorted(wreck_tokenless_status.items())),
    "wrecking_placed_by_bridge": place_total,
    "keyword_only_tokenless": kwtot,
    "keyword_tokenless_status": dict(sorted(kw_tokenless_status.items())),
    "bridge_canonical_keys": len(bridge),
    "bridge_covered_address_rows": bridge_covered_rows,
    "bridge_uncovered_address_rows": bridge_uncovered_rows,
    "not8_total": n1736,
    "not8_status": dict(sorted(not8_status.items())),
    "not8_bridge_to_stage8": not8_bridge_examples,
    "full_partition": dict(sorted(full_c.items())),
}
print(json.dumps(summary, indent=2))
json.dump(summary, open(OUT / ".analysis-summary.json", "w"), indent=2)

# shas
print("\nSHAS")
for p in sorted(OUT.glob("*.csv")):
    print(p.name, sha(p))
