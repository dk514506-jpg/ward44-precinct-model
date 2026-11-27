#!/usr/bin/env python3
"""Deterministic T13-N ownership census. Stdlib only; no network, no input writes."""

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
OUT = BASE / "attribution/analysis/t13n-ownership"
PERMITS = BASE / "attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv"
PLACED = BASE / "attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv"
PARCELS = BASE / "tables/w44_parcels_stage8.csv"
DONORS = BASE / "attribution/captures/isbe-d2-38699-contributors.csv"
LOBBY = BASE / "attribution/captures/lob-clients-full.csv"
OWNER_YEAR = BASE / "dossier-2e/dossier-work/d-ownership/owner_year.csv"

WRECK_TYPE = "PERMIT - WRECKING/DEMOLITION"
PIN10 = re.compile(r"\d{10}\Z")

# DECLARED NAME NORMALIZATION (set before any matching; see
# t13n-normalization-rules.csv). Case + punctuation only. No suffix
# stripping, no initial expansion, no nickname folding, no fuzzy.
PUNCT = set(".,#&'()-/_")
UNIT_TOKENS = {"#", "APT", "APARTMENT", "UNIT", "STE", "SUITE", "FL", "FLOOR"}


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


def name_norm(raw):
    """NAME-NORM v1: upper; punctuation class -> space; collapse; trim.
    A unit designator is stripped ONLY where it is followed by a numeric
    unit token (declared), so entity names like 'MELROSE APARTMENT LLC'
    are never truncated. No suffix/initial/nickname transform."""
    s = (raw or "").upper()
    s = "".join(" " if c in PUNCT else c for c in s)
    toks = s.split()
    for i in range(1, len(toks) - 1):
        if toks[i] in UNIT_TOKENS and toks[i + 1].isdigit():
            toks = toks[:i]
            break
    return " ".join(toks)


def is_blank(raw):
    return not (raw or "").strip()


# ---------- universes ----------
def build_universe(path, name_fields, entity_field):
    """norm_name -> {'entities': set(entity), 'verbatim': set(string)}"""
    uni = defaultdict(lambda: {"entities": set(), "verbatim": set()})
    n_rows = 0
    for r in rows(path):
        n_rows += 1
        for f in name_fields:
            raw = r.get(f, "")
            if is_blank(raw):
                continue
            uni[name_norm(raw)]["entities"].add(r.get(entity_field, ""))
            uni[name_norm(raw)]["verbatim"].add(raw)
    return uni, n_rows


donor_uni, donor_rows = build_universe(DONORS, ["donor_name_verbatim"], "raw_line")
lobby_uni, lobby_rows = build_universe(LOBBY, ["name"], "client_id")
owner_uni, owner_rows = build_universe(OWNER_YEAR, ["owner_name"], "pin10")

# ---------- permits / wrecking ----------
perms = list(rows(PERMITS))
wreck = [r for r in perms if r["permit_type"] == WRECK_TYPE]

placed_rows = list(rows(PLACED))
placed_pin = {r["permit_id"]: r for r in placed_rows}

parcel = defaultdict(set)
for r in rows(PARCELS):
    parcel[r["pin10"]].add(r["ward_precinct"])

# placement resolution for each wrecking row (T13B token rule + T13R bridge)
recs = []
for r in wreck:
    toks = [t for t in re.split(r"[|\s]+", r["pin_list"]) if t]
    valid = [t for t in toks if PIN10.fullmatch(t)]
    if r["id"] in placed_pin:
        prec = placed_pin[r["id"]]["ward_precinct"]
        basis = "BRIDGE"
        pin = placed_pin[r["id"]]["pin10"]
    elif valid:
        res = sorted({p for t in valid if t in parcel for p in parcel[t]})
        prec = res[0] if len(res) == 1 else "UNPLACED"
        basis = "PIN-TOKEN"
        pin = valid[0]
    else:
        prec = "UNPLACED"
        basis = "UNPLACED"
        pin = ""
    recs.append({"r": r, "prec": prec, "basis": basis, "pin": pin})

placed = [e for e in recs if e["prec"] != "UNPLACED"]
N653, N512 = len(recs), len(placed)

# ---------- 1. operator census ----------
SLOTS = (("1", "CONTACT_1"), ("2", "CONTACT_2"))
census = []
for slotnum, slot in SLOTS:
    agg = {}
    for e in recs:
        r = e["r"]
        name = r[f"contact_{slotnum}_name"]
        typ = r[f"contact_{slotnum}_type"]
        key = (name if not is_blank(name) else "BLANK",
               typ if not is_blank(typ) else "BLANK")
        a = agg.setdefault(key, {"n": 0, "placed": 0})
        a["n"] += 1
        if e["prec"] != "UNPLACED":
            a["placed"] += 1
    ordered = sorted(agg.items(), key=lambda kv: (-kv[1]["n"], kv[0]))
    cum = 0
    for rank, ((name, typ), a) in enumerate(ordered, 1):
        cum += a["n"]
        cls = "BLANK" if name == "BLANK" else "NAMED"
        census.append(["NAME-ROW", slot, typ, cls, name, a["n"],
                       share(a["n"], N653), a["placed"], share(a["placed"], N512),
                       rank, cum, share(cum, N653)])

    # concentration
    cum = 0
    for i, ((name, typ), a) in enumerate(ordered, 1):
        cum += a["n"]
        if i in (1, 3, 5, 10):
            census.append(["CONCENTRATION", slot, "", "", f"TOP-{i}", cum,
                           share(cum, N653),
                           sum(v["placed"] for _, v in ordered[:i]),
                           share(sum(v["placed"] for _, v in ordered[:i]), N512),
                           i, cum, share(cum, N653)])
    census.append(["RECONCILIATION", slot, "", "", "DISTINCT-NAMES",
                   len(ordered), share(len(ordered), N653), "", "",
                   "", "", ""])
    census.append(["RECONCILIATION", slot, "", "", "SUM-PERMITS",
                   sum(a["n"] for _, a in ordered), share(N653, N653),
                   sum(a["placed"] for _, a in ordered), share(N512, N512),
                   "", "", ""])
    for cls_name, pred in (("BLANK-NAME", lambda k: k[0] == "BLANK"),
                           ("BLANK-TYPE", lambda k: k[1] == "BLANK")):
        n = sum(a["n"] for k, a in ordered if pred(k))
        census.append(["RECONCILIATION", slot, "", "", cls_name, n,
                       share(n, N653), "", "", "", "", ""])

write("t13n-operator-census.csv",
      ["record_class", "contact_slot", "contact_type_value", "name_class",
       "name_verbatim", "n_permits", "share_of_653", "n_permits_placed",
       "share_of_512", "rank_in_slot", "cumulative_n", "cumulative_share_of_653"],
      census)

# ---------- 1b. DECLARED-NORMALIZED basis (reported separately, never merged) ----------
# NAME-NORM v1 grouping of the same rows. This is a declared name-grouping
# basis, NOT an identity claim and NOT the verbatim census above. Reported
# side by side so the verbatim fragmentation is visible, never collapsed.
norm_basis = []
for slotnum, slot in SLOTS:
    agg = defaultdict(lambda: {"n": 0, "placed": 0, "verbatim": set(), "types": set()})
    for e in recs:
        r = e["r"]
        raw = r[f"contact_{slotnum}_name"]
        key = name_norm(raw) if not is_blank(raw) else "BLANK"
        a = agg[key]
        a["n"] += 1
        a["verbatim"].add(raw)
        a["types"].add(r[f"contact_{slotnum}_type"] or "BLANK")
        if e["prec"] != "UNPLACED":
            a["placed"] += 1
    ordered = sorted(agg.items(), key=lambda kv: (-kv[1]["n"], kv[0]))
    cum = 0
    for rank, (key, a) in enumerate(ordered, 1):
        cum += a["n"]
        norm_basis.append(["NORM-NAME-ROW", slot,
                           "|".join(sorted(a["types"])),
                           "BLANK" if key == "BLANK" else "NAMED",
                           key, a["n"], share(a["n"], N653), a["placed"],
                           share(a["placed"], N512), rank, cum,
                           share(cum, N653), len(a["verbatim"])])
    cum = 0
    for i, (key, a) in enumerate(ordered, 1):
        cum += a["n"]
        if i in (1, 3, 5, 10):
            norm_basis.append(["NORM-CONCENTRATION", slot, "", "", f"TOP-{i}",
                               cum, share(cum, N653),
                               sum(v["placed"] for _, v in ordered[:i]),
                               share(sum(v["placed"] for _, v in ordered[:i]), N512),
                               i, cum, share(cum, N653),
                               sum(len(v["verbatim"]) for _, v in ordered[:i])])
    split = [k for k, a in ordered if len(a["verbatim"]) > 1]
    norm_basis.append(["NORM-RECONCILIATION", slot, "", "", "DISTINCT-NORM-NAMES",
                       len(ordered), share(len(ordered), N653), "", "", "", "", "",
                       sum(len(a["verbatim"]) for _, a in ordered)])
    norm_basis.append(["NORM-RECONCILIATION", slot, "", "", "NORM-KEYS-SPLIT-ACROSS-VARIANTS",
                       len(split), share(len(split), N653), "", "", "", "", "",
                       sum(len(ordered[i][1]["verbatim"]) for i, (k, _) in
                           enumerate(ordered) if k in split)])
    norm_basis.append(["NORM-RECONCILIATION", slot, "", "", "SUM-PERMITS",
                       sum(a["n"] for _, a in ordered), share(N653, N653),
                       sum(a["placed"] for _, a in ordered), share(N512, N512),
                       "", "", "", ""])

write("t13n-operator-census-normalized-basis.csv",
      ["record_class", "contact_slot", "contact_type_value", "name_class",
       "name_normalized", "n_permits", "share_of_653", "n_permits_placed",
       "share_of_512", "rank_in_slot", "cumulative_n", "cumulative_share_of_653",
       "verbatim_variants_n"],
      norm_basis)

# ---------- 2. operator x precinct (placed 512) ----------
# OPERATOR GROUPING = NAME-NORM v1 (declared) of the contact_2 slot, which is
# the contractor side (contact_1 is uniformly OWNER across all 653 rows).
# A cross-tab needs ONE operator definition; the verbatim census above keeps
# the fragmentation visible. Variant counts are carried here explicitly.
OP_SLOT = "2"
opagg = defaultdict(Counter)
opvariants = defaultdict(set)
for e in placed:
    r = e["r"]
    raw = r["contact_2_name"]
    key = name_norm(raw) if not is_blank(raw) else "BLANK"
    opagg[key][e["prec"]] += 1
    opvariants[key].add(raw)

top10 = [n for n, _ in sorted(opagg.items(),
                              key=lambda kv: (-sum(kv[1].values()), kv[0]))[:10]]
all_prec = sorted({e["prec"] for e in placed})
out2 = []
for name in top10:
    tot = sum(opagg[name].values())
    for p in all_prec:
        n = opagg[name][p]
        out2.append(["TOP-OPERATOR", name, p, n, share(n, tot), len(opvariants[name]),
                     "|".join(sorted(opvariants[name]))])
    out2.append(["TOP-OPERATOR-TOTAL", name, "ALL", tot, share(tot, N512),
                 len(opvariants[name]), "|".join(sorted(opvariants[name]))])
rest = {k: v for k, v in opagg.items() if k not in top10}
for p in all_prec:
    n = sum(v[p] for v in rest.values())
    out2.append(["REST-AGGREGATED", "REST", p, n, share(n, N512), "", ""])
out2.append(["REST-AGGREGATED-TOTAL", "REST", "ALL",
             sum(sum(v.values()) for v in rest.values()),
             share(sum(sum(v.values()) for v in rest.values()), N512), "", ""])
for p in all_prec:
    tot = sum(v[p] for v in opagg.values())
    dist = sorted(((v[p], k) for k, v in opagg.items() if v[p] > 0),
                  key=lambda x: (-x[0], x[1]))
    lead = dist[0] if dist else (0, "")
    top3 = sum(n for n, _ in dist[:3])
    out2.append(["PRECINCT-ALL-OPERATORS", p, "ALL", tot, "1.000000", "", ""])
    out2.append(["PRECINCT-DISTINCT-OPERATORS", p, "ALL", len(dist),
                 share(len(dist), tot) if tot else "0.000000", "", ""])
    out2.append(["PRECINCT-TOP3-OPERATORS-SHARE", p, "ALL", top3,
                 share(top3, tot) if tot else "0.000000", "", ""])
    out2.append(["PRECINCT-LEAD-OPERATOR", p, lead[1], lead[0],
                 share(lead[0], tot) if tot else "0.000000",
                 len(opvariants.get(lead[1], ())), ""])
out2.append(["RECONCILIATION", "ALL", "ALL",
             sum(sum(v.values()) for v in opagg.values()),
             share(N512, N512), len(opagg), ""])
out2.append(["RECONCILIATION", "ALL", "DISTINCT-OPERATORS-NORM-BASIS",
             len(opagg), "", "", ""])
write("t13n-operator-by-precinct.csv",
      ["record_class", "operator_or_precinct", "precinct", "n_permits", "share",
       "operator_verbatim_variants_n", "operator_verbatim_variants"],
      out2)

# ---------- 3. name match census ----------
UNIVERSES = [("DONOR", donor_uni), ("OWNER", owner_uni),
             ("LOBBYIST-CLIENT", lobby_uni)]
match_rows = []

# operator inventory: normalize each contact slot name once
op_inv = {}
for e in recs:
    for slotnum, slot in SLOTS:
        raw = e["r"][f"contact_{slotnum}_name"]
        if is_blank(raw):
            continue
        key = (slot, raw)
        a = op_inv.setdefault(key, {"norm": name_norm(raw), "n": 0, "placed": 0,
                                    "types": set()})
        a["n"] += 1
        a["types"].add(e["r"][f"contact_{slotnum}_type"] or "BLANK")
        if e["prec"] != "UNPLACED":
            a["placed"] += 1


def flags(norm, uni):
    f = []
    if len(norm.split()) == 1:
        f.append("COMMON-NAME-SINGLE-TOKEN")
    ent = len(uni[norm]["entities"])
    if ent > 1:
        f.append(f"MULTI-ENTITY-{ent}")
    if ent >= 5:
        f.append(f"HIGH-FREQ-{ent}")
    return ";".join(f) if f else "NONE"


for (slot, name), a in sorted(op_inv.items()):
    norm = a["norm"]
    if not norm:
        continue
    for uname, uni in UNIVERSES:
        if norm not in uni:
            continue
        mtype = ("EXACT-VERBATIM" if name in uni[norm]["verbatim"]
                 else "DECLARED-NORMALIZED")
        match_rows.append([
            slot, name, norm, "|".join(sorted(a["types"])), uname, mtype,
            "VERBATIM" if mtype == "EXACT-VERBATIM" else "CASE+PUNCT+WS",
            len(uni[norm]["entities"]), len(uni[norm]["verbatim"]),
            flags(norm, uni), a["n"], a["placed"],
            ";".join(sorted(uni[norm]["verbatim"])[:5]),
        ])

write("t13n-name-match-census.csv",
      ["operator_slot", "operator_name_verbatim", "operator_name_normalized",
       "operator_contact_types", "universe", "match_type", "normalization_path",
       "universe_entity_count", "universe_verbatim_variants", "collision_flag",
       "operator_permits_n", "operator_permits_placed_n",
       "universe_name_verbatim_sample"],
      match_rows)

# per-universe summary + universal reconciliation
summary = []
for uname, uni in UNIVERSES:
    rows_u = [r for r in match_rows if r[4] == uname]
    distinct_op = {r[1] for r in rows_u}
    flagged = [r for r in rows_u if r[9] != "NONE"]
    summary.append(["UNIVERSE-MATCH", uname, "MATCH-ROWS", len(rows_u), "", ""])
    summary.append(["UNIVERSE-MATCH", uname, "DISTINCT-OPERATOR-NAMES", len(distinct_op), "", ""])
    summary.append(["UNIVERSE-MATCH", uname, "EXACT-VERBATIM-ROWS",
                    sum(r[5] == "EXACT-VERBATIM" for r in rows_u), "", ""])
    summary.append(["UNIVERSE-MATCH", uname, "DECLARED-NORMALIZED-ROWS",
                    sum(r[5] == "DECLARED-NORMALIZED" for r in rows_u), "", ""])
    summary.append(["UNIVERSE-MATCH", uname, "COLLISION-FLAGGED-ROWS",
                    len(flagged), "", ""])
    summary.append(["UNIVERSE-MATCH", uname, "PERMITS-COVERED",
                    sum(r[10] for r in rows_u), "", ""])
    summary.append(["UNIVERSE-MATCH", uname, "PERMITS-PLACED-COVERED",
                    sum(r[11] for r in rows_u), "", ""])
op_names_all = {k for k in op_inv}
matched_names = {r[1] for r in match_rows}
summary.append(["UNIVERSAL-RECONCILIATION", "ALL", "DISTINCT-OPERATOR-NAMES-ALL-SLOTS",
                len(op_names_all), "", ""])
summary.append(["UNIVERSAL-RECONCILIATION", "ALL", "DISTINCT-OPERATOR-NAMES-MATCHED-ANY",
                len(matched_names), "", ""])
summary.append(["UNIVERSAL-RECONCILIATION", "ALL", "MATCH-ROWS-TOTAL",
                len(match_rows), "", ""])
summary.append(["UNIVERSAL-RECONCILIATION", "ALL", "LAW",
                "NAME-MATCH-IS-A-LEAD-NOT-AN-IDENTITY", "", ""])
write("t13n-name-match-summary.csv",
      ["record_class", "universe", "metric", "n", "note_a", "note_b"], summary)

# ---------- rules table (declared before matching) ----------
rules = [
    ["CASE", "upper", "", "case-fold to upper before tokenizing"],
    ["PUNCTUATION-STRIPPED", ".,#&'()-/_", " ", "declared punctuation class replaced by space then split"],
    ["WHITESPACE", "collapse", "", "collapse runs, trim ends"],
    ["UNIT-DESIGNATOR-STRIPPED", "#,APT,APARTMENT,UNIT,STE,SUITE,FL,FLOOR", "", "designator AND a following NUMERIC unit token required; entity names are never truncated"],
    ["NO-SUFFIX-STRIPPING", "INC,LLC,CORP,LTD,CO", "", "entity suffixes NOT stripped (declared; defect class 1)"],
    ["NO-INITIALS-EXPANSION", "initials", "", "no initial expansion"],
    ["NO-NICKNAME-FOLDING", "nicknames", "", "no nickname folding"],
    ["MATCH-POLICY", "EXACT-NORMALIZED-STRING", "", "no fuzzy matching; unmatched stays unmatched"],
    ["T13R-RULE-INHERITANCE", "case/punctuation", "", "T13R rule set inherited; name suffix/initial rules added as declared above"],
]
write("t13n-normalization-rules.csv",
      ["rule_class", "input_token", "canonical", "note"], rules)

print("permits", len(perms), "wrecking", N653, "placed", N512,
      "unplaced", N653 - N512,
      "donor_rows", donor_rows, "donor_norm", len(donor_uni),
      "lobby_rows", lobby_rows, "lobby_norm", len(lobby_uni),
      "owner_rows", owner_rows, "owner_norm", len(owner_uni),
      "match_rows", len(match_rows),
      "top10", top10)
print("basis", Counter(e["basis"] for e in recs))
print("placed_precincts", Counter(e["prec"] for e in placed).most_common())
