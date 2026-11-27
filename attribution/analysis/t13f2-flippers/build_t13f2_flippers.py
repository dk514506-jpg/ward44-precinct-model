#!/usr/bin/env python3
"""Deterministic T13-F2 flip-market analysis. Stdlib only; zero network access."""

import csv
import datetime
import statistics
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
OUT = BASE / "attribution/analysis/t13f2-flippers"
FLIPS = BASE / "attribution/analysis/t13dc-deed-chain/t13dc-flip-census.csv"
CHAINS = BASE / "attribution/analysis/t13dc-deed-chain/t13dc-pin-chains.csv"
DONORS = BASE / "attribution/captures/isbe-d2-38699-contributors.csv"
OWNER_YEAR = BASE / "dossier-2e/dossier-work/d-ownership/owner_year.csv"
LOBBY = BASE / "attribution/captures/lob-clients-full.csv"
OPERATOR = BASE / "attribution/analysis/t13n-ownership/t13n-operator-census-normalized-basis.csv"

PUNCT = set(".,#&'()-/_")
UNIT_TOKENS = {"#", "APT", "APARTMENT", "UNIT", "STE", "SUITE", "FL", "FLOOR"}
SOURCE_NOTE = "T13DC flip census pair; chain-grain consideration; NAME-NORM v1; LEADS-ONLY; no fetch"


def rows(path):
    with path.open(newline="", encoding="utf-8-sig") as fh:
        yield from csv.DictReader(fh)


def write(name, header, records):
    with (OUT / name).open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(records)


def name_norm(raw):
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


def money(raw):
    s = (raw or "").strip()
    if not s:
        return None
    s = s.replace("$", "").replace(",", "").strip()
    try:
        return Decimal(s)
    except InvalidOperation:
        return None


def usd(value):
    return f"{value:.2f}" if value is not None else ""


def share(n, d):
    return f"{n / d:.6f}" if d else "0.000000"


def split_cell(cell):
    verbatim = [t.strip() for t in (cell or "").split(";") if t.strip()]
    normalized = []
    seen = set()
    for token in verbatim:
        key = name_norm(token)
        if key and key not in seen:
            seen.add(key)
            normalized.append(key)
    return verbatim, sorted(normalized)


def collision_flag(norm, uni):
    flags = []
    if len(norm.split()) == 1:
        flags.append("COMMON-NAME-SINGLE-TOKEN")
    entities = len(uni[norm]["entities"])
    if entities > 1:
        flags.append(f"MULTI-ENTITY-{entities}")
    if entities >= 5:
        flags.append(f"HIGH-FREQ-{entities}")
    return ";".join(flags) if flags else "NONE"


def cell_flags(tokens, uni):
    found = []
    for token in tokens:
        for flag in collision_flag(token, uni).split(";"):
            if flag != "NONE" and flag not in found:
                found.append(flag)
    return ";".join(found) if found else "NONE"


flips = list(rows(FLIPS))
chains = list(rows(CHAINS))
chain_idx = {(r["pin10"], r["doc_number"]): r for r in chains}
assert len(flips) == 192
assert len(chains) == 650 and len(chain_idx) == 650

flip_keys = [(r["pin10"], r["d1_doc_number"], r["d2_doc_number"]) for r in flips]
assert len(set(flip_keys)) == 192

verbatim_by_name = defaultdict(set)
for r in flips:
    for token in r["seller_overlap_names"].split(";"):
        if token.strip():
            verbatim_by_name[name_norm(token)].add(token.strip())
    d2 = chain_idx[(r["pin10"], r["d2_doc_number"])]
    for token in d2["grantees"].split(";"):
        if token.strip():
            verbatim_by_name[name_norm(token)].add(token.strip())

flip_uni = {name: {"entities": {v for v in values}, "verbatim": set(values)}
            for name, values in verbatim_by_name.items()}

# 1. enriched flip pairs
pair_header = ["pin10", "d1_doc_number", "d1_recorded_date", "d1_doc_class",
               "d2_doc_number", "d2_recorded_date", "d2_doc_class", "days_between",
               "days_recomputed", "window_check", "seller", "seller_names_normalized",
               "buyer", "buyer_names_normalized", "d1_consideration_raw",
               "d2_consideration_raw", "d1_consideration_usd", "d2_consideration_usd",
               "consideration_status", "consideration_delta_usd", "anchor_year",
               "anchor_source", "d1_year", "d2_year", "demolition_position",
               "boundary_flag", "completeness_label", "shared_document_docs",
               "capped_pin_lower_bound", "seller_collision_flag", "buyer_collision_flag",
               "source_note"]
pair_records = []
for r in flips:
    pin = r["pin10"]
    c1 = chain_idx[(pin, r["d1_doc_number"])]
    c2 = chain_idx[(pin, r["d2_doc_number"])]
    d1_date = datetime.date.fromisoformat(r["d1_recorded_date"])
    d2_date = datetime.date.fromisoformat(r["d2_recorded_date"])
    recomputed = (d2_date - d1_date).days
    carried = int(r["days_between"])
    assert recomputed == carried, (pin, r["d1_doc_number"], r["d2_doc_number"])

    seller_raw, seller_norm = split_cell(r["seller_overlap_names"])
    buyer_raw, buyer_norm = split_cell(c2["grantees"])
    assert ";".join(buyer_norm) == r["buyer_names"], (pin, buyer_norm, r["buyer_names"])

    c1_money = money(c1["consideration"])
    c2_money = money(c2["consideration"])
    if c1_money is not None and c2_money is not None:
        status, delta = "BOTH-NUMERIC", c2_money - c1_money
    elif c1_money is not None:
        status, delta = "D1-ONLY", None
    elif c2_money is not None:
        status, delta = "D2-ONLY", None
    else:
        status, delta = "MISSING", None

    anchor_year = int(c1["anchor_issue_year"])
    assert anchor_year == int(c2["anchor_issue_year"])
    y1, y2 = d1_date.year, d2_date.year
    if y1 < anchor_year < y2:
        position = "DEMOLISHED-BETWEEN"
    elif anchor_year < y1 and anchor_year < y2:
        position = "DEMOLISHED-BEFORE-PAIR"
    elif anchor_year > y1 and anchor_year > y2:
        position = "DEMOLISHED-AFTER-PAIR"
    else:
        position = "BOUNDARY-UNPLACEABLE"

    shared = ";".join(doc for doc, c in ((r["d1_doc_number"], c1), (r["d2_doc_number"], c2))
                      if c["shared_document"] == "1")

    pair_records.append([
        pin, r["d1_doc_number"], r["d1_recorded_date"], r["d1_doc_class"],
        r["d2_doc_number"], r["d2_recorded_date"], r["d2_doc_class"], carried,
        recomputed, "MATCH", r["seller_overlap_names"], ";".join(seller_norm),
        c2["grantees"], ";".join(buyer_norm), c1["consideration"], c2["consideration"],
        usd(c1_money), usd(c2_money), status, usd(delta), anchor_year,
        c1["anchor_source"], y1, y2, position, 1 if position.startswith("BOUNDARY") else 0,
        r["completeness_label"], shared,
        1 if r["completeness_label"] == "TRUNCATION-SUSPECT" else 0,
        cell_flags(seller_norm, flip_uni), cell_flags(buyer_norm, flip_uni), SOURCE_NOTE,
    ])

write("t13f2-flip-pairs.csv", pair_header, pair_records)

# 2. buyer attribution and recurrence
buyer_pairs = defaultdict(list)
seller_pairs = defaultdict(list)
for row in pair_records:
    for name in row[11].split(";"):
        if name:
            seller_pairs[name].append(row)
    for name in row[13].split(";"):
        if name:
            buyer_pairs[name].append(row)

N = sum(len(v) for v in buyer_pairs.values())
M = sum(len(v) for v in seller_pairs.values())

rec_header = ["row_type", "buyer_name_normalized", "qualifying_flip_pairs",
              "distinct_parcels", "total_consideration_moved_usd", "numeric_pair_count",
              "missing_pair_count", "total_numeric_delta_usd", "first_flip_date",
              "last_flip_date", "recurrence_class", "collision_flag", "source_note"]
rec_records = []
for name, associated in sorted(buyer_pairs.items(),
                               key=lambda kv: (-len(kv[1]),
                                               -len({r[0] for r in kv[1]}), kv[0])):
    d2_values = [money(r[17]) for r in associated]
    numeric = [v for v in d2_values if v is not None]
    deltas = [Decimal(r[19]) for r in associated if r[19]]
    dates = sorted(r[5] for r in associated)
    rec_records.append([
        "NAME", name, len(associated), len({r[0] for r in associated}),
        usd(sum(numeric, Decimal("0"))) if numeric else "", len(numeric),
        len(associated) - len(numeric), usd(sum(deltas, Decimal("0"))) if deltas else "",
        dates[0], dates[-1],
        "RECURRING-FLIPPER" if len(associated) >= 2 else "ONE-OFF",
        collision_flag(name, flip_uni), SOURCE_NOTE,
    ])

recurring = [n for n, v in buyer_pairs.items() if len(v) >= 2]
one_off = [n for n, v in buyer_pairs.items() if len(v) == 1]
rec_records.extend([
    ["READOUT", "ALL-BUYER-ATTRIBUTIONS", N, len(buyer_pairs), "", "", "", "", "", "",
     "N/A-READOUT", "N/A-READOUT", "one attribution per normalized buyer name per pair"],
    ["READOUT", "RECURRING-FLIPPER-NAMES", len(recurring), "", "", "", "", "", "", "",
     "N/A-READOUT", "N/A-READOUT", "buyer in >=2 qualifying pairs"],
    ["READOUT", "ONE-OFF-BUYER-NAMES", len(one_off), "", "", "", "", "", "", "",
     "N/A-READOUT", "N/A-READOUT", "buyer in exactly 1 qualifying pair"],
    ["READOUT", "ATTRIBUTIONS-HELD-BY-RECURRING", sum(len(buyer_pairs[n]) for n in recurring), "", "", "", "", "", "", "",
     "N/A-READOUT", "N/A-READOUT", "attribution-level count, not distinct pairs"],
])
write("t13f2-flipper-recurrence.csv", rec_header, rec_records)

# 3. concentration on the pre-registered attribution denominators
conc_header = ["axis", "row_type", "rank", "name", "attributions", "denominator",
               "share", "cumulative_attributions", "cumulative_share", "thresholds",
               "verdict", "source_note"]
conc_records = []


def concentration(axis, counter, denominator):
    ranked = sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))
    cumulative = 0
    for rank, (name, count) in enumerate(ranked[:10], 1):
        cumulative += count
        conc_records.append([axis, "NAME", rank, name, count, denominator,
                             share(count, denominator), cumulative,
                             share(cumulative, denominator), "", "",
                             "NAME-NORM v1; deduped within pair"])
    top = {}
    running = 0
    for rank, (_, count) in enumerate(ranked, 1):
        running += count
        if rank in (1, 3, 5, 10):
            top[rank] = running
    for k in (1, 3, 5, 10):
        conc_records.append([axis, "TOP", k, "", top.get(k, 0), denominator,
                             share(top.get(k, 0), denominator), top.get(k, 0),
                             share(top.get(k, 0), denominator), "", "",
                             "pre-registered; denominator = total name attributions"])
    top5 = top.get(5, 0)
    verdict = "CONCENTRATED" if top5 / denominator >= 0.40 else (
        "DIFFUSE" if top5 / denominator < 0.25 else "MIXED")
    conc_records.append([axis, "VERDICT", "", "", top5, denominator,
                         share(top5, denominator), "", "",
                         "CONCENTRATED>=0.40;DIFFUSE<0.25;else MIXED", verdict,
                         "fixed before computation; not re-tuned"])
    return verdict, top, len(ranked)


buyer_counts = Counter({name: len(associated) for name, associated in buyer_pairs.items()})
seller_counts = Counter({name: len(associated) for name, associated in seller_pairs.items()})
buyer_verdict, buyer_top, buyer_distinct = concentration("BUYER", buyer_counts, N)
seller_verdict, seller_top, seller_distinct = concentration("SELLER", seller_counts, M)
write("t13f2-flipper-concentration.csv", conc_header, conc_records)

# 4. exact-normalized-string lead matches against the four gated universes
def build_universe(path, name_fields, entity_field):
    uni = defaultdict(lambda: {"entities": set(), "verbatim": set()})
    for r in rows(path):
        for field in name_fields:
            raw = r.get(field, "")
            if is_blank(raw):
                continue
            key = name_norm(raw)
            uni[key]["entities"].add(r.get(entity_field, ""))
            uni[key]["verbatim"].add(raw)
    return dict(uni)


donor_uni = build_universe(DONORS, ["donor_name_verbatim"], "raw_line")
owner_uni = build_universe(OWNER_YEAR, ["owner_name"], "pin10")
lobby_uni = build_universe(LOBBY, ["name"], "client_id")
operator_uni = defaultdict(lambda: {"entities": set(), "verbatim": set()})
for r in rows(OPERATOR):
    if r["record_class"] != "NORM-NAME-ROW" or is_blank(r["name_normalized"]):
        continue
    key = r["name_normalized"]
    operator_uni[key]["entities"].add((r["contact_slot"], r["contact_type_value"]))
    operator_uni[key]["verbatim"].add(key)
operator_uni = dict(operator_uni)

UNIVERSES = [
    ("DONOR", donor_uni, "NAME-NORM-V1", "donor_name_verbatim"),
    ("OWNER", owner_uni, "NAME-NORM-V1", "owner_name (non-blank)"),
    ("LOBBYIST-CLIENT", lobby_uni, "NAME-NORM-V1", "name"),
    ("OPERATOR", operator_uni, "PRE-NORMALIZED-CENSUS", "name_normalized"),
]

match_header = ["flipper_role", "flipper_name_normalized", "flipper_name_verbatim",
                "universe", "universe_source_field", "match_type", "normalization_path",
                "universe_name_verbatim", "universe_entity_count",
                "universe_verbatim_variants", "pairs_as_buyer", "pairs_as_seller",
                "distinct_parcels", "collision_flag", "lead_note", "source_note"]
match_records = []
all_names = sorted(set(buyer_pairs) | set(seller_pairs))
for name in all_names:
    verbatims = sorted(verbatim_by_name.get(name, {name}))
    as_buyer = len(buyer_pairs.get(name, []))
    as_seller = len(seller_pairs.get(name, []))
    parcels = {r[0] for r in buyer_pairs.get(name, []) + seller_pairs.get(name, [])}
    role = "BOTH" if as_buyer and as_seller else ("BUYER" if as_buyer else "SELLER")
    for uname, uni, path_label, source_field in UNIVERSES:
        if name not in uni:
            continue
        match_records.append([
            role, name, ";".join(verbatims), uname, source_field,
            "EXACT-NORMALIZED-STRING", path_label,
            ";".join(sorted(uni[name]["verbatim"])),
            len(uni[name]["entities"]), len(uni[name]["verbatim"]),
            as_buyer, as_seller, len(parcels), collision_flag(name, uni),
            "LEAD ONLY — recurring-name match, never an identity (R-B3)",
            "exact normalized string; no fuzzy/initial/suffix folding; no fetch",
        ])
match_records.sort(key=lambda r: (r[3], r[0], r[1]))
write("t13f2-flip-name-match.csv", match_header, match_records)

# 5. summary readout
deltas = sorted(Decimal(r[19]) for r in pair_records if r[19])
both_numeric = len(deltas)
d2_numeric = sum(1 for r in pair_records if r[17])
d1_numeric = sum(1 for r in pair_records if r[16])
positions = Counter(r[24] for r in pair_records)
completeness = Counter(r[26] for r in pair_records)
flags_buyer = Counter(r[30] for r in pair_records)
flags_seller = Counter(r[29] for r in pair_records)
lead_by_universe = Counter(r[3] for r in match_records)
lead_flagged = sum(1 for r in match_records if r[13] != "NONE")
shared_pairs = sum(1 for r in pair_records if r[27])
capped_pairs = sum(1 for r in pair_records if r[28] == 1)

lines = [
    "# T13-F2 — flip-market analysis readout",
    "",
    "Charge: CHARGE-ATTR-T13F2-FLIPPERS-v1; sha256 89b0a2690be563349428d578f402d8760b96694d9b50a0ff5471db20dd72c0bf. Zero network fetches; all facts from the gated corpus.",
    "",
    "## Reconciliation and falsifiers",
    "",
    f"- 192 T13DC flip pairs → 192 enriched rows; distinct reconciliation keys (pin10,d1_doc_number,d2_doc_number) = {len({(r[0],r[1],r[4]) for r in pair_records})}; 0 gaps in either direction; 0 invented pairs; 87 distinct parcels.",
    "- Carried days_between vs recomputed calendar days: 192/192 MATCH, 0 mismatches (window falsifier clean).",
    f"- Chain grain: 650 distinct (pin10,doc_number) links, every d1/d2 doc joined; 841-row wave1 grain never used. {shared_pairs} pairs touch a shared document; {capped_pairs} pairs sit on TRUNCATION-SUSPECT pins (lower-bound facts).",
    "",
    "## Concentration verdict (pre-registered, applied as written)",
    "",
    f"- Denominator = total buyer-name attributions N = {N} over the 192 pairs (explode ';', NAME-NORM v1, dedupe within pair); distinct buyer names = {buyer_distinct}.",
    f"- Buyer top-1/3/5/10 = {buyer_top[1]}/{N} = {share(buyer_top[1],N)}; {buyer_top[3]}/{N} = {share(buyer_top[3],N)}; {buyer_top[5]}/{N} = {share(buyer_top[5],N)}; {buyer_top[10]}/{N} = {share(buyer_top[10],N)}.",
    f"- **{buyer_verdict}** — top-5 share {share(buyer_top[5],N)} under CONCENTRATED >=0.40 / DIFFUSE <0.25 / else MIXED. Not re-tuned.",
    f"- Secondary seller view: denominator M = {M}; distinct seller names = {seller_distinct}; top-1/3/5/10 shares {share(seller_top[1],M)} / {share(seller_top[3],M)} / {share(seller_top[5],M)} / {share(seller_top[10],M)}; **{seller_verdict}**.",
    "- Seller-side shares are name-level, not entity-level: a seller is the grantor(d2) ∩ grantee(d1) overlap and may be one of several grantors on d2.",
    "",
    "## Flipper recurrence census",
    "",
    f"- Distinct normalized buyer names = {len(buyer_pairs)}; RECURRING-FLIPPER (>=2 pairs) = {len(recurring)} names; ONE-OFF = {len(one_off)} names.",
    "- Top recurring buyer names (RECURRING-NAME facts, never identities):",
]
for name, associated in sorted(buyer_pairs.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:10]:
    if len(associated) < 2:
        continue
    lines.append(f"- {name} — {len(associated)} pairs, {len({r[0] for r in associated})} parcels, collision_flag={collision_flag(name, flip_uni)}")
lines.extend([
    "",
    "## Margin picture (raw; never annualized, never imputed)",
    "",
    f"- Both d1 and d2 consideration numeric: {both_numeric}/192 = {share(both_numeric,192)}; d2 numeric {d2_numeric}/192 = {share(d2_numeric,192)}; d1 numeric {d1_numeric}/192 = {share(d1_numeric,192)}. Blanks are CONSIDERATION-MISSING, never filled.",
    f"- Numeric deltas (d2 − d1): n={both_numeric}, min={usd(deltas[0]) if deltas else ''}, median={usd(statistics.median(deltas)) if deltas else ''}, max={usd(deltas[-1]) if deltas else ''}; positive={sum(1 for d in deltas if d>0)}, zero={sum(1 for d in deltas if d==0)}, negative={sum(1 for d in deltas if d<0)}.",
    "- As-recorded consideration may be $0 or nominal for quit-claims/trust transfers; a small delta is not characterized as an arm's-length or non-arm's-length transfer.",
    "",
    "## Demolition-position census (year grain, strict inequality)",
    "",
])
for key in ("DEMOLISHED-BETWEEN", "DEMOLISHED-BEFORE-PAIR", "DEMOLISHED-AFTER-PAIR", "BOUNDARY-UNPLACEABLE"):
    lines.append(f"- {key}: {positions[key]}/192 = {share(positions[key],192)}")
lines.extend([
    "- BOUNDARY-UNPLACEABLE = anchor year equal to d1_year or d2_year; counted separately with their window days and deltas, never silently assigned. No intent or beneficial-owner claim.",
    f"- Boundary sensitivity population (n={positions['BOUNDARY-UNPLACEABLE']}; pin10, d1 doc, d2 doc, anchor year, d1 year, d2 year, window days, delta USD):",
])
for r in pair_records:
    if r[24].startswith("BOUNDARY"):
        lines.append(f"- {r[0]}, {r[1]}, {r[4]}, {r[20]}, {r[22]}, {r[23]}, {r[8]}, {r[19] or 'CONSIDERATION-MISSING'}")
lines.extend([
    f"- Completeness labels on pairs: " + "; ".join(f"{k} {v}" for k, v in sorted(completeness.items())) + ".",
    f"- Pair-level collision flags (buyer cell): " + "; ".join(f"{k} {v}" for k, v in sorted(flags_buyer.items())) + ".",
    f"- Pair-level collision flags (seller cell): " + "; ".join(f"{k} {v}" for k, v in sorted(flags_seller.items())) + ".",
    "",
    "## Lead list (LEADS ONLY)",
    "",
    f"- Exact-normalized-string matches: {len(match_records)} rows over {len({r[1] for r in match_records})} distinct flipper names; " + "; ".join(f"{u[0]} {lead_by_universe[u[0]]}" for u in sorted(UNIVERSES, key=lambda x: x[0])) + f"; {lead_flagged} collision-flagged rows.",
    "- A name match is a lead derived from a recurring name string; it is never an identity, beneficial-owner, or intent claim (R-B3). Trust-style strings are grantee-of-record strings.",
    "- Flipper names with leads:",
])
for row in match_records:
    lines.append(f"- {row[1]} ({row[0]}) ↔ {row[3]}: universe_verbatim={row[7]}; collision_flag={row[13]}")
lines.extend([
    "",
    "## OPEN items (declared, not fetched)",
    "",
    "- OPEN-IDENTITY: recurring seller/buyer names and collision flags cannot resolve entities; named fetch = Illinois Secretary of State business entity registry (NOT executed; R-B3 forbids identity claims).",
    "- OPEN-CAPPED: TRUNCATION-SUSPECT pins may hide earlier deeds, so pair windows and deltas are lower bounds; named fetch = CRS Search/ResultByPin full sorted result walk plus Document/Detail for every missing doc_number on those pins.",
    "- OPEN-PREDIGITAL: CHAIN-GAP-DECLARED pairs may predate the captured index depth; named fetch = Cook County Clerk historical deed index for the named gap pins' earliest captured deed years.",
    "- OPEN-CONSIDERATION: blank or non-numeric consideration is CONSIDERATION-MISSING; named fetch = CRS Document/Detail image review for the named doc_numbers (NOT executed).",
    "- OPEN-BOUNDARY: anchor year equal to a deed year is unplaceable at year grain; named fetch = original wrecking permit issue date detail and deed execution-date detail for the boundary pairs (NOT executed).",
    "",
    "Acceptance: pair reconciliation, determinism, and independent-pass results are recorded in close-T13F2-flippers.md.",
    "",
])
(OUT / "t13f2-summary.md").write_text("\n".join(lines), encoding="utf-8")
