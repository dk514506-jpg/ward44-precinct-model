#!/usr/bin/env python3
"""T13-F fold leg: fold T13R address-bridge placements into the T13B precinct-year
demolition union and re-run the E19 contrast on the folded 512-basis.

Deterministic: stdlib only, sorted iteration, no network, no input writes.
T13B and T13R outputs are read-only and stay authoritative.

Placement basis law:
  - the 28 AMBIGUOUS + 113 UNPLACED token-less wrecking rows stay unplaced;
  - the 580 census-only contradiction rows in the 1,736 NOT-IN-STAGE8 class are
    NOT reclassified;
  - the T13R situs-snapshot caveat is carried verbatim (CAVEAT below).
"""
import csv, re, json, hashlib
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
OUT = BASE / "attribution/analysis/t13f-fold"
PERMITS = BASE / "attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv"
PARCELS = BASE / "tables/w44_parcels_stage8.csv"
BRIDGE = BASE / "attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv"
T13R_PLACED = BASE / "attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv"
T13B_PYEAR = BASE / "attribution/analysis/t13-demolition/t13-precinct-year-demolition.csv"
T13B_YEAR = BASE / "attribution/analysis/t13-demolition/t13-year-contrast.csv"
T13B_PLACE = BASE / "attribution/analysis/t13-demolition/t13-placement-census.csv"
T13B_PINOV = BASE / "attribution/analysis/t13-demolition/t13-pin-overlap.csv"
E19_ONSETS = BASE / "attribution/analysis/condition-transitions/e19-renovation-onsets.csv"
E19_TIMING = BASE / "attribution/analysis/condition-transitions/e19-transition-event-timing.csv"

WRECK_TYPE = "PERMIT - WRECKING/DEMOLITION"
KEYWORD = re.compile(r"demoli|wreck", re.I)
PIN10 = re.compile(r"\d{10}\Z")

CAVEAT = ("CAVEAT (T13R defect ledger 3): assessor addresses are situs snapshots from "
          "the latest tax_year (2026); year-of-address is NOT asserted, so a bridge "
          "placement says the address currently resolves to that parcel, not that it did "
          "at permit issue. Even a 2006-issue wrecking permit resolves against the 2026 "
          "situs snapshot.")

# ---- EXACT T13R normalization tables (verbatim; bounds the transform) ----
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
    return "%s|%s|%s|%s" % (num, dir_c, name, suf), True, ""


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
        fh.write("# " + CAVEAT + "\n")
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(records)


def share(n, d):
    return f"{n / d:.6f}" if d else "0.000000"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def year_of(r):
    y = r["issue_date"][:4]
    return y if y.isdigit() else "UNKNOWN-YEAR"


# ---------------- load ----------------
parcel = defaultdict(set)
for r in rows(PARCELS):
    parcel[r["pin10"]].add(r["ward_precinct"])
parcel = {k: sorted(v) for k, v in parcel.items()}

bridge = defaultdict(set)
for r in rows(BRIDGE):
    key, ok, why = canonical_from_full(r["property_address"])
    if ok:
        bridge[key].add(r["pin10"])


def bridge_row(e):
    """Exact-normalized-address placement (T13R logic verbatim). Returns dict."""
    r = e["row"]
    if not r["street_number"].strip():
        return {"status": "NO-ADDRESS-TOKEN", "precinct": ""}
    key, ok, why = canonical_from_parts(r["street_number"], r["street_direction"], r["street_name"])
    if not ok:
        return {"status": "NORMALIZATION-NOT-COVERED", "precinct": ""}
    hits = sorted(bridge.get(key, ()))
    if not hits:
        return {"status": "ADDRESS-NO-BRIDGE-HIT", "precinct": ""}
    if len(hits) > 1:
        return {"status": "AMBIGUOUS-ADDRESS-MULTI-PIN10", "precinct": ""}
    pin = hits[0]
    precs = parcel.get(pin, [])
    if len(precs) > 1:
        return {"status": "AMBIGUOUS-PIN10-PRECINCT-COLLISION", "precinct": ""}
    if len(precs) == 1:
        return {"status": "PLACED-ADDRESS-BRIDGE", "precinct": precs[0], "pin10": pin}
    return {"status": "BRIDGE-PIN10-NOT-IN-STAGE8", "precinct": ""}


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
    enriched.append({
        "row": r, "id": r["id"], "year": year_of(r), "token_loc": loc,
        "valid_pins": valid,
        "is_wreck": r["permit_type"] == WRECK_TYPE,
        "is_kw": bool(KEYWORD.search(r["work_description"])),
    })

# ---------------- reproduce bridge placements (fold applies to token-less rows only) ----------------
bridge_status = {k: Counter() for k in ("wreck_tokenless", "kw_only_tokenless")}
placed_bridge = {"wreck": [], "kw_only": []}
for e in enriched:
    if e["valid_pins"]:
        continue  # token-bearing rows are NOT bridged (T13R law)
    br = bridge_row(e)
    e["bridge"] = br
    base = br["status"]
    if e["is_wreck"]:
        bridge_status["wreck_tokenless"][base] += 1
        if base == "PLACED-ADDRESS-BRIDGE":
            placed_bridge["wreck"].append(e)
    elif e["is_kw"]:
        bridge_status["kw_only_tokenless"][base] += 1
        if base == "PLACED-ADDRESS-BRIDGE":
            placed_bridge["kw_only"].append(e)

# guard: reproduce the 509-row gated set exactly
gated = list(rows(T13R_PLACED))
gated_ids = {r["permit_id"] for r in gated}
recomputed_wreck_ids = {e["id"] for e in placed_bridge["wreck"]}
assert len(gated_ids) == 509, len(gated_ids)
assert recomputed_wreck_ids == gated_ids, (
    "509 placed-row reproduction failed",
    len(recomputed_wreck_ids ^ gated_ids))
assert len(placed_bridge["kw_only"]) == 17, len(placed_bridge["kw_only"])

# ---------------- folded per-permit placement ----------------
bridge_wreck_ids = gated_ids
bridge_kw_ids = {e["id"] for e in placed_bridge["kw_only"]}
bridge_precinct = {r["permit_id"]: r["ward_precinct"] for r in gated}
for e in placed_bridge["kw_only"]:
    bridge_precinct[e["id"]] = e["bridge"]["precinct"]

for e in enriched:
    if e["id"] in bridge_wreck_ids or e["id"] in bridge_kw_ids:
        e["folded_label"] = bridge_precinct[e["id"]]
        e["basis"] = "bridge"
    elif e["token_loc"].isdigit():
        e["folded_label"] = e["token_loc"]
        e["basis"] = "token"
    else:
        e["folded_label"] = e["token_loc"]
        e["basis"] = "unplaced"

# ---------------- folded precinct-year table (superset of T13B, T13B block verbatim) ----------------
t13b_rows = list(rows(T13B_PYEAR))
years = sorted({r["year"] for r in t13b_rows}, key=lambda y: (y == "UNKNOWN-YEAR", int(y) if y.isdigit() else 0))
labels = []
for r in t13b_rows:
    if not labels or labels[-1] != r["precinct"]:
        labels.append(r["precinct"])

# folded aggregates keyed by (label, year); ALL-WARD44 computed over all permits
agg = defaultdict(lambda: Counter())
for e in enriched:
    key = (e["folded_label"], e["year"])
    a = agg[key]
    a["permits_folded_n"] += 1
    placed = e["basis"] in ("token", "bridge")
    if e["is_wreck"]:
        if placed:
            a["wrecking_placed_n"] += 1
            a["wrecking_" + e["basis"] + "_n"] += 1
        else:
            a["wrecking_unplaced_n"] += 1
    if e["is_kw"]:
        if placed:
            a["description_demolition_placed_n"] += 1
            a["description_demolition_" + e["basis"] + "_n"] += 1
            if e["basis"] == "bridge":
                if e["is_wreck"]:
                    a["description_demolition_bridge_wreck_overlap_n"] += 1
                else:
                    a["description_demolition_bridge_keyword_only_n"] += 1
        else:
            a["description_demolition_unplaced_keyword_n"] += 1
    if placed and (e["is_wreck"] or e["is_kw"]):
        a["demolition_union_placed_n"] += 1

allagg = defaultdict(lambda: Counter())
for e in enriched:
    a = allagg[e["year"]]
    a["permits_folded_n"] += 1
    placed = e["basis"] in ("token", "bridge")
    if e["is_wreck"]:
        if placed:
            a["wrecking_placed_n"] += 1
            a["wrecking_" + e["basis"] + "_n"] += 1
        else:
            a["wrecking_unplaced_n"] += 1
    if e["is_kw"]:
        if placed:
            a["description_demolition_placed_n"] += 1
            a["description_demolition_" + e["basis"] + "_n"] += 1
            if e["basis"] == "bridge":
                if e["is_wreck"]:
                    a["description_demolition_bridge_wreck_overlap_n"] += 1
                else:
                    a["description_demolition_bridge_keyword_only_n"] += 1
        else:
            a["description_demolition_unplaced_keyword_n"] += 1
    if placed and (e["is_wreck"] or e["is_kw"]):
        a["demolition_union_placed_n"] += 1

FOLD_COLS = ["permits_folded_n", "wrecking_placed_n", "wrecking_token_n",
             "wrecking_bridge_n", "wrecking_unplaced_n",
             "description_demolition_placed_n", "description_demolition_token_n",
             "description_demolition_bridge_n", "description_demolition_bridge_wreck_overlap_n",
             "description_demolition_bridge_keyword_only_n", "description_demolition_unplaced_keyword_n",
             "demolition_union_placed_n"]
header = ["precinct", "year", "permits_n", "wrecking_permits_n", "wrecking_share",
          "description_demolition_permits_n", "description_demolition_share",
          "demolition_union_n", "demolition_union_share",
          "reported_cost_blank_n", "permit_status_blank_n", "pre_2000_n"] + FOLD_COLS + ["union_share"]
recs = []
for r in t13b_rows:
    label, year = r["precinct"], r["year"]
    a = (allagg[year] if label == "ALL-WARD44" else agg[(label, year)])
    fold = [a.get(c, 0) for c in FOLD_COLS]
    ushare = share(a.get("demolition_union_placed_n", 0), a.get("permits_folded_n", 0))
    recs.append([r["precinct"], r["year"], r["permits_n"], r["wrecking_permits_n"],
                 r["wrecking_share"], r["description_demolition_permits_n"],
                 r["description_demolition_share"], r["demolition_union_n"],
                 r["demolition_union_share"], r["reported_cost_blank_n"],
                 r["permit_status_blank_n"], r["pre_2000_n"]] + fold + [ushare])
write("t13f-precinct-year-demolition-union.csv", header, recs)

# ---------------- E19 contrast on folded basis (long form, per-count basis label) ----------------
onsets = list(rows(E19_ONSETS))
timing = list(rows(E19_TIMING))
first_yes = defaultdict(list)
for r in onsets:
    if r["record_type"] == "FIRST-YES-PIN":
        first_yes[r["pin10"]].append(r["year"])
transitions = Counter(r["change_year"] for r in timing if r["record_type"] == "TRANSITION")

placed_wreck_pins = set()
placed_kw_pins = set()
for e in enriched:
    if e["basis"] == "token" and e["is_wreck"]:
        placed_wreck_pins.update(e["valid_pins"])
    elif e["basis"] == "bridge" and e["is_wreck"]:
        placed_wreck_pins.add(e["bridge"]["pin10"])
    if e["basis"] == "token" and e["is_kw"]:
        placed_kw_pins.update(e["valid_pins"])
    elif e["basis"] == "bridge" and e["is_kw"]:
        placed_kw_pins.add(e["bridge"]["pin10"])
placed_union_pins = placed_wreck_pins | placed_kw_pins

# T13B token-only pin sets (basis-consistent comparators for the delta table)
t13b_wreck_pins = set()
t13b_kw_pins = set()
for e in enriched:
    if e["is_wreck"] and e["valid_pins"]:
        t13b_wreck_pins.update(e["valid_pins"])
    if e["is_kw"] and e["valid_pins"]:
        t13b_kw_pins.update(e["valid_pins"])
t13b_union_pins = t13b_wreck_pins | t13b_kw_pins

placed_wreck_by_year = Counter(e["year"] for e in enriched if e["basis"] in ("token", "bridge") and e["is_wreck"])
placed_kw_by_year = Counter(e["year"] for e in enriched if e["basis"] in ("token", "bridge") and e["is_kw"])
placed_union_by_year = Counter(e["year"] for e in enriched if e["basis"] in ("token", "bridge") and (e["is_wreck"] or e["is_kw"]))

contrast_years = sorted(set(y for y in years if y != "UNKNOWN-YEAR") | set(transitions) |
                        {y for vals in first_yes.values() for y in vals}, key=int)

BASIS = {
    "WRECKING-PLACED-N": "PLACEMENT-BASIS=TOKEN+BRIDGE(512); year=permit issue_year",
    "DESCRIPTION-DEMOLITION-PLACED-N": "PLACEMENT-BASIS=TOKEN+BRIDGE(keyword); year=permit issue_year",
    "UNION-PLACED-N": "PLACEMENT-BASIS=TOKEN+BRIDGE(wreck|keyword); year=permit issue_year",
    "RENOVATION-FIRST-YES-PINS-N": "E19-BASIS=FIRST-YES-PIN; year=first-yes year",
    "E19-TRANSITIONS-N": "E19-BASIS=TRANSITION; year=change_year",
    "FIRST-YES-PINS-WITH-WRECKING-PLACED-N": "PIN-SET=E19 FIRST-YES-PIN ∩ PLACED-WRECKING(TOKEN+BRIDGE); year=first-yes year",
    "FIRST-YES-PINS-WITH-DESCRIPTION-DEMOLITION-PLACED-N": "PIN-SET=E19 FIRST-YES-PIN ∩ PLACED-KEYWORD(TOKEN+BRIDGE); year=first-yes year",
    "FIRST-YES-PINS-WITH-UNION-PLACED-N": "PIN-SET=E19 FIRST-YES-PIN ∩ PLACED-UNION(TOKEN+BRIDGE); year=first-yes year",
    "TRANSITION-PINS-WITH-WRECKING-PLACED-N": "PIN-SET=E19 TRANSITION ∩ PLACED-WRECKING(TOKEN+BRIDGE); year=change_year",
    "TRANSITION-PINS-WITH-DESCRIPTION-DEMOLITION-PLACED-N": "PIN-SET=E19 TRANSITION ∩ PLACED-KEYWORD(TOKEN+BRIDGE); year=change_year",
    "TRANSITION-PINS-WITH-UNION-PLACED-N": "PIN-SET=E19 TRANSITION ∩ PLACED-UNION(TOKEN+BRIDGE); year=change_year",
}
transition_pins = {r["pin10"] for r in timing if r["record_type"] == "TRANSITION"}
recs = []
for y in contrast_years:
    fy = [p for p, vals in first_yes.items() if y in vals]
    tr = [r for r in timing if r["record_type"] == "TRANSITION" and r["change_year"] == y]
    rows_y = [
        ("WRECKING-PLACED-N", placed_wreck_by_year.get(y, 0)),
        ("DESCRIPTION-DEMOLITION-PLACED-N", placed_kw_by_year.get(y, 0)),
        ("UNION-PLACED-N", placed_union_by_year.get(y, 0)),
        ("RENOVATION-FIRST-YES-PINS-N", len(fy)),
        ("E19-TRANSITIONS-N", len(tr)),
        ("FIRST-YES-PINS-WITH-WRECKING-PLACED-N", sum(p in placed_wreck_pins for p in fy)),
        ("FIRST-YES-PINS-WITH-DESCRIPTION-DEMOLITION-PLACED-N", sum(p in placed_kw_pins for p in fy)),
        ("FIRST-YES-PINS-WITH-UNION-PLACED-N", sum(p in placed_union_pins for p in fy)),
        ("TRANSITION-PINS-WITH-WRECKING-PLACED-N", sum(r["pin10"] in placed_wreck_pins for r in tr)),
        ("TRANSITION-PINS-WITH-DESCRIPTION-DEMOLITION-PLACED-N", sum(r["pin10"] in placed_kw_pins for r in tr)),
        ("TRANSITION-PINS-WITH-UNION-PLACED-N", sum(r["pin10"] in placed_union_pins for r in tr)),
    ]
    for metric, n in rows_y:
        recs.append([y, metric, n, BASIS[metric]])
write("t13f-e19-contrast.csv", ["year", "metric", "n", "basis_label"], recs)

# ---------------- delta vs T13B (deltas only, no restatement) ----------------
t13b_by_key = {(r["precinct"], r["year"]): r for r in t13b_rows}
recs = []
for r in t13b_rows:
    label, year = r["precinct"], r["year"]
    if not label.isdigit():
        continue  # ALL-WARD44 is an aggregate (all-wreck, not placed) and UNPLACED-* are not precinct-years
    a = agg[(label, year)]
    pairs = [
        ("WRECKING-PLACED", a.get("wrecking_placed_n", 0) - int(r["wrecking_permits_n"]),
         "PLACED-WRECKING: FOLDED(TOKEN+BRIDGE) - T13B(TOKEN)"),
        ("PERMITS-FOLDED", a.get("permits_folded_n", 0) - int(r["permits_n"]),
         "PERMITS: FOLDED(TOKEN+BRIDGE) - T13B(TOKEN)"),
        ("DESCRIPTION-DEMOLITION-PLACED", a.get("description_demolition_placed_n", 0) - int(r["description_demolition_permits_n"]),
         "PLACED-KEYWORD: FOLDED(TOKEN+BRIDGE) - T13B(TOKEN)"),
        ("UNION-PLACED", a.get("demolition_union_placed_n", 0) - int(r["demolition_union_n"]),
         "PLACED-UNION: FOLDED(TOKEN+BRIDGE) - T13B(TOKEN)"),
    ]
    for metric, delta, basis in pairs:
        if delta != 0:
            recs.append(["PRECINCT-YEAR", f"{label}|{year}", metric, delta, basis])

# E19-contrast deltas (basis-consistent: T13B token-only pin sets vs folded placed pin sets)
t13b_year = {r["year"]: r for r in rows(T13B_YEAR)}
for y in contrast_years:
    fy = [p for p, vals in first_yes.items() if y in vals]
    tr = [r for r in timing if r["record_type"] == "TRANSITION" and r["change_year"] == y]
    tb = t13b_year.get(y)
    tb_wpin = int(tb["wrecking_permits_with_pin10_n"]) if tb else 0
    pairs = [
        ("WRECKING-PLACED", placed_wreck_by_year.get(y, 0) - tb_wpin,
         "PLACED-WRECKING: FOLDED(TOKEN+BRIDGE) - T13B(TOKEN-PIN10)"),
        ("FIRST-YES-PINS-WITH-WRECKING-PLACED", sum(p in placed_wreck_pins for p in fy) - sum(p in t13b_wreck_pins for p in fy),
         "PIN-SET: FOLDED-PLACED-WRECKING - T13B-TOKEN-WRECKING"),
        ("FIRST-YES-PINS-WITH-DESCRIPTION-DEMOLITION-PLACED", sum(p in placed_kw_pins for p in fy) - sum(p in t13b_kw_pins for p in fy),
         "PIN-SET: FOLDED-PLACED-KEYWORD - T13B-TOKEN-KEYWORD"),
        ("FIRST-YES-PINS-WITH-UNION-PLACED", sum(p in placed_union_pins for p in fy) - sum(p in t13b_union_pins for p in fy),
         "PIN-SET: FOLDED-PLACED-UNION - T13B-TOKEN-UNION"),
        ("TRANSITION-PINS-WITH-WRECKING-PLACED", sum(r["pin10"] in placed_wreck_pins for r in tr) - sum(r["pin10"] in t13b_wreck_pins for r in tr),
         "PIN-SET: FOLDED-PLACED-WRECKING - T13B-TOKEN-WRECKING"),
        ("TRANSITION-PINS-WITH-DESCRIPTION-DEMOLITION-PLACED", sum(r["pin10"] in placed_kw_pins for r in tr) - sum(r["pin10"] in t13b_kw_pins for r in tr),
         "PIN-SET: FOLDED-PLACED-KEYWORD - T13B-TOKEN-KEYWORD"),
        ("TRANSITION-PINS-WITH-UNION-PLACED", sum(r["pin10"] in placed_union_pins for r in tr) - sum(r["pin10"] in t13b_union_pins for r in tr),
         "PIN-SET: FOLDED-PLACED-UNION - T13B-TOKEN-UNION"),
    ]
    for metric, delta, basis in pairs:
        if delta != 0:
            recs.append(["E19-CONTRAST", y, metric, delta, basis])
write("t13f-delta-vs-t13b.csv", ["scope", "key", "metric", "delta", "basis_label"], recs)

# ---------------- reconciliation + summary ----------------
summary = {
    "permits_total": len(permits),
    "wrecking_total": sum(e["is_wreck"] for e in enriched),
    "keyword_total": sum(e["is_kw"] for e in enriched),
    "bridge_wreck_placed": len(placed_bridge["wreck"]),
    "bridge_kw_only_placed": len(placed_bridge["kw_only"]),
    "bridge_status_wreck_tokenless": dict(sorted(bridge_status["wreck_tokenless"].items())),
    "bridge_status_kw_only_tokenless": dict(sorted(bridge_status["kw_only_tokenless"].items())),
    "folded_wrecking_placed_real_precincts": sum(
        agg[(p, y)].get("wrecking_placed_n", 0) for p in labels if p.isdigit() for y in years),
    "folded_wrecking_token_total": sum(agg[(p, y)].get("wrecking_token_n", 0) for p in labels for y in years),
    "folded_wrecking_bridge_total": sum(agg[(p, y)].get("wrecking_bridge_n", 0) for p in labels for y in years),
    "folded_wrecking_unplaced_total": sum(agg[(p, y)].get("wrecking_unplaced_n", 0) for p in labels for y in years),
    "folded_kw_bridge_total": sum(agg[(p, y)].get("description_demolition_bridge_n", 0) for p in labels for y in years),
    "folded_kw_bridge_wreck_overlap": sum(agg[(p, y)].get("description_demolition_bridge_wreck_overlap_n", 0) for p in labels for y in years),
    "folded_kw_bridge_keyword_only": sum(agg[(p, y)].get("description_demolition_bridge_keyword_only_n", 0) for p in labels for y in years),
    "folded_permits_partition_total": sum(agg[(p, y)].get("permits_folded_n", 0) for p in labels for y in years),
    "folded_permits_all_total": sum(allagg[y].get("permits_folded_n", 0) for y in years),
    "placed_wreck_pins": len(placed_wreck_pins),
    "placed_kw_pins": len(placed_kw_pins),
    "placed_union_pins": len(placed_union_pins),
    "first_yes_pins": len(first_yes),
    "transitions": sum(transitions.values()),
}
# assertions (falsifiers)
assert summary["folded_wrecking_placed_real_precincts"] == 512, summary["folded_wrecking_placed_real_precincts"]
assert summary["folded_wrecking_token_total"] == 3, summary["folded_wrecking_token_total"]
assert summary["folded_wrecking_bridge_total"] == 509, summary["folded_wrecking_bridge_total"]
assert summary["folded_wrecking_unplaced_total"] == 141, summary["folded_wrecking_unplaced_total"]
assert summary["folded_kw_bridge_total"] == 524, summary["folded_kw_bridge_total"]
assert summary["folded_kw_bridge_wreck_overlap"] == 507, summary["folded_kw_bridge_wreck_overlap"]
assert summary["folded_kw_bridge_keyword_only"] == 17, summary["folded_kw_bridge_keyword_only"]
assert summary["folded_permits_partition_total"] == len(permits), summary["folded_permits_partition_total"]
assert summary["folded_permits_all_total"] == len(permits), summary["folded_permits_all_total"]
print(json.dumps(summary, indent=2))

print("\nSHAS")
for p in sorted(OUT.glob("*.csv")):
    print(p.name, sha(p))
