#!/usr/bin/env python3
"""Independent stdlib recomputation of every T13-F2 output. Zero network access."""

import csv
import datetime
import re
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
OUT = BASE / "attribution/analysis/t13f2-flippers"
SRC = {
    "flips": BASE / "attribution/analysis/t13dc-deed-chain/t13dc-flip-census.csv",
    "chains": BASE / "attribution/analysis/t13dc-deed-chain/t13dc-pin-chains.csv",
    "donor": BASE / "attribution/captures/isbe-d2-38699-contributors.csv",
    "owner": BASE / "dossier-2e/dossier-work/d-ownership/owner_year.csv",
    "lobby": BASE / "attribution/captures/lob-clients-full.csv",
    "operator": BASE / "attribution/analysis/t13n-ownership/t13n-operator-census-normalized-basis.csv",
    "chunklog": BASE / "attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv",
}
SOURCE_NOTE = "T13DC flip census pair; chain-grain consideration; NAME-NORM v1; LEADS-ONLY; no fetch"
TRANS = str.maketrans({c: " " for c in ".,#&'()-/_"})
UNITS = {"#", "APT", "APARTMENT", "UNIT", "STE", "SUITE", "FL", "FLOOR"}
MONEY = re.compile(r"\$?[0-9][0-9,]*(?:\.[0-9]+)?\Z")
fails = []


def check(ok, label):
    if not ok:
        fails.append(label)


def table(path):
    with path.open(newline="", encoding="utf-8-sig") as fh:
        reader = csv.reader(fh)
        header = next(reader)
        return header, list(reader)


def idx(header, name):
    return header.index(name)


def nm(raw):
    toks = (raw or "").upper().translate(TRANS).split()
    for i in range(1, len(toks) - 1):
        if toks[i] in UNITS and toks[i + 1].isdigit():
            toks = toks[:i]
            break
    return " ".join(toks)


def cash(raw):
    s = raw.strip()
    if not s or not MONEY.fullmatch(s):
        return None
    return Decimal(s.replace("$", "").replace(",", ""))


def amount(value):
    return "" if value is None else f"{value:.2f}"


def rate(n, d):
    return f"{n / d:.6f}" if d else "0.000000"


def names(cell):
    return sorted({nm(t) for t in cell.split(";") if t.strip() and nm(t)})


def col(r, header, name):
    return r[idx(header, name)]


fh, fr = table(SRC["flips"])
ch, cr = table(SRC["chains"])
chain = {(col(r, ch, "pin10"), col(r, ch, "doc_number")): r for r in cr}
check(len(cr) == 650 and len(chain) == 650, "chain grain 650 unique")
check(len(fr) == 192, "flip census 192")
check(len({(col(r, fh, "pin10"), col(r, fh, "d1_doc_number"), col(r, fh, "d2_doc_number")) for r in fr}) == 192,
      "flip keys unique")

verbatim = defaultdict(set)
for r in fr:
    for t in col(r, fh, "seller_overlap_names").split(";"):
        if t.strip():
            verbatim[nm(t)].add(t.strip())
    d2 = chain[(col(r, fh, "pin10"), col(r, fh, "d2_doc_number"))]
    for t in col(d2, ch, "grantees").split(";"):
        if t.strip():
            verbatim[nm(t)].add(t.strip())
flip_uni = {k: (set(v), set(v)) for k, v in verbatim.items()}


def flag(n):
    out = []
    if len(n.split()) == 1:
        out.append("COMMON-NAME-SINGLE-TOKEN")
    k = len(flip_uni[n][0])
    if k > 1:
        out.append(f"MULTI-ENTITY-{k}")
    if k >= 5:
        out.append(f"HIGH-FREQ-{k}")
    return ";".join(out) or "NONE"


def cellflag(ns):
    out = sorted({f for n in ns for f in flag(n).split(";") if f != "NONE"})
    return ";".join(out) or "NONE"


expected_pairs = {}
for r in fr:
    pin = col(r, fh, "pin10")
    d1 = chain[(pin, col(r, fh, "d1_doc_number"))]
    d2 = chain[(pin, col(r, fh, "d2_doc_number"))]
    d1_date = datetime.date.fromisoformat(col(r, fh, "d1_recorded_date"))
    d2_date = datetime.date.fromisoformat(col(r, fh, "d2_recorded_date"))
    check((d2_date - d1_date).days == int(col(r, fh, "days_between")), f"window {pin}")
    a, b = cash(col(d1, ch, "consideration")), cash(col(d2, ch, "consideration"))
    status = "BOTH-NUMERIC" if a is not None and b is not None else (
        "D1-ONLY" if a is not None else ("D2-ONLY" if b is not None else "MISSING"))
    delta = b - a if a is not None and b is not None else None
    ay = int(col(d1, ch, "anchor_issue_year"))
    y1, y2 = d1_date.year, d2_date.year
    position = ("DEMOLISHED-BETWEEN" if y1 < ay < y2 else
                "DEMOLISHED-BEFORE-PAIR" if ay < y1 and ay < y2 else
                "DEMOLISHED-AFTER-PAIR" if ay > y1 and ay > y2 else "BOUNDARY-UNPLACEABLE")
    shared = ";".join(d for d, c in ((col(r, fh, "d1_doc_number"), d1),
                                     (col(r, fh, "d2_doc_number"), d2))
                      if col(c, ch, "shared_document") == "1")
    seller_norm, buyer_norm = names(col(r, fh, "seller_overlap_names")), names(col(d2, ch, "grantees"))
    check(";".join(buyer_norm) == col(r, fh, "buyer_names"), f"buyer cell {pin}")
    key = (pin, col(r, fh, "d1_doc_number"), col(r, fh, "d2_doc_number"))
    expected_pairs[key] = {
        "pin10": pin,
        "d1_doc_number": col(r, fh, "d1_doc_number"),
        "d1_recorded_date": col(r, fh, "d1_recorded_date"),
        "d1_doc_class": col(r, fh, "d1_doc_class"),
        "d2_doc_number": col(r, fh, "d2_doc_number"),
        "d2_recorded_date": col(r, fh, "d2_recorded_date"),
        "d2_doc_class": col(r, fh, "d2_doc_class"),
        "days_between": col(r, fh, "days_between"),
        "days_recomputed": str((d2_date - d1_date).days),
        "window_check": "MATCH",
        "seller": col(r, fh, "seller_overlap_names"),
        "seller_names_normalized": ";".join(seller_norm),
        "buyer": col(d2, ch, "grantees"),
        "buyer_names_normalized": ";".join(buyer_norm),
        "d1_consideration_raw": col(d1, ch, "consideration"),
        "d2_consideration_raw": col(d2, ch, "consideration"),
        "d1_consideration_usd": amount(a),
        "d2_consideration_usd": amount(b),
        "consideration_status": status,
        "consideration_delta_usd": amount(delta),
        "anchor_year": str(ay),
        "anchor_source": col(d1, ch, "anchor_source"),
        "d1_year": str(y1),
        "d2_year": str(y2),
        "demolition_position": position,
        "boundary_flag": "1" if position.startswith("BOUNDARY") else "0",
        "completeness_label": col(r, fh, "completeness_label"),
        "shared_document_docs": shared,
        "capped_pin_lower_bound": "1" if col(r, fh, "completeness_label") == "TRUNCATION-SUSPECT" else "0",
        "seller_collision_flag": cellflag(seller_norm),
        "buyer_collision_flag": cellflag(buyer_norm),
        "source_note": SOURCE_NOTE,
    }
    if delta is not None:
        check(amount(a) != "" and amount(b) != "", f"delta source cells {pin}")

ph, pr = table(OUT / "t13f2-flip-pairs.csv")
check(len(pr) == 192, "pair output row count")
seen_keys = set()
for r in pr:
    key = (col(r, ph, "pin10"), col(r, ph, "d1_doc_number"), col(r, ph, "d2_doc_number"))
    check(key in expected_pairs, f"invented pair {key}")
    check(key not in seen_keys, f"duplicate pair {key}")
    seen_keys.add(key)
    if key in expected_pairs:
        for column, value in expected_pairs[key].items():
            check(col(r, ph, column) == value, f"pair cell {key} {column}")
check(seen_keys == set(expected_pairs), "bidirectional pair key reconciliation")

buyer_attrib, seller_attrib = defaultdict(list), defaultdict(list)
for row in expected_pairs.values():
    for n in row["seller_names_normalized"].split(";"):
        if n:
            seller_attrib[n].append(row)
    for n in row["buyer_names_normalized"].split(";"):
        if n:
            buyer_attrib[n].append(row)
N = sum(len(v) for v in buyer_attrib.values())
M = sum(len(v) for v in seller_attrib.values())
check(N == 333 and M == 276, f"attribution denominators {N}/{M}")

expected_rec = {}
for name, assoc in buyer_attrib.items():
    ds = [Decimal(r["d2_consideration_usd"]) for r in assoc if r["d2_consideration_usd"]]
    deltas = [Decimal(r["consideration_delta_usd"]) for r in assoc if r["consideration_delta_usd"]]
    dates = sorted(r["d2_recorded_date"] for r in assoc)
    expected_rec[("NAME", name)] = [
        str(len(assoc)), str(len({r["pin10"] for r in assoc})), amount(sum(ds, Decimal("0"))) if ds else "",
        str(len(ds)), str(len(assoc) - len(ds)), amount(sum(deltas, Decimal("0"))) if deltas else "",
        dates[0], dates[-1], "RECURRING-FLIPPER" if len(assoc) >= 2 else "ONE-OFF",
        flag(name), SOURCE_NOTE,
    ]
recurring = [n for n, v in buyer_attrib.items() if len(v) >= 2]
oneoff = [n for n, v in buyer_attrib.items() if len(v) == 1]
readout_values = {
    "ALL-BUYER-ATTRIBUTIONS": N,
    "RECURRING-FLIPPER-NAMES": len(recurring),
    "ONE-OFF-BUYER-NAMES": len(oneoff),
    "ATTRIBUTIONS-HELD-BY-RECURRING": sum(len(buyer_attrib[n]) for n in recurring),
}
rh, rr = table(OUT / "t13f2-flipper-recurrence.csv")
check(len(rr) == len(expected_rec) + len(readout_values), "recurrence row count")
for r in rr:
    key = (col(r, rh, "row_type"), col(r, rh, "buyer_name_normalized"))
    if key[0] == "NAME":
        check(key in expected_rec, f"recurrence unexpected {key}")
        if key in expected_rec:
            check([col(r, rh, h) for h in rh[2:]] == expected_rec[key], f"recurrence cells {key}")
    else:
        check(key[1] in readout_values, f"unexpected readout {key}")
        if key[1] in readout_values:
            check(col(r, rh, "qualifying_flip_pairs") == str(readout_values[key[1]]), f"readout value {key}")
            check(col(r, rh, "recurrence_class") == "N/A-READOUT" and col(r, rh, "collision_flag") == "N/A-READOUT",
                  f"readout flags {key}")

expected_conc = []


def conc(axis, attrib, denom):
    ranked = sorted(((n, len(v)) for n, v in attrib.items()), key=lambda kv: (-kv[1], kv[0]))
    run, tops = 0, {}
    for rank, (name, count) in enumerate(ranked[:10], 1):
        run += count
        expected_conc.append([axis, "NAME", str(rank), name, str(count), str(denom), rate(count, denom),
                              str(run), rate(run, denom), "", "", "NAME-NORM v1; deduped within pair"])
    run = 0
    for rank, (_, count) in enumerate(ranked, 1):
        run += count
        if rank in (1, 3, 5, 10):
            tops[rank] = run
    for k in (1, 3, 5, 10):
        expected_conc.append([axis, "TOP", str(k), "", str(tops.get(k, 0)), str(denom), rate(tops.get(k, 0), denom),
                              str(tops.get(k, 0)), rate(tops.get(k, 0), denom), "", "",
                              "pre-registered; denominator = total name attributions"])
    verdict = "CONCENTRATED" if tops[5] / denom >= 0.40 else ("DIFFUSE" if tops[5] / denom < 0.25 else "MIXED")
    expected_conc.append([axis, "VERDICT", "", "", str(tops[5]), str(denom), rate(tops[5], denom), "", "",
                          "CONCENTRATED>=0.40;DIFFUSE<0.25;else MIXED", verdict, "fixed before computation; not re-tuned"])
    return verdict, tops


bv, bt = conc("BUYER", buyer_attrib, N)
sv, st = conc("SELLER", seller_attrib, M)
ch2, cr2 = table(OUT / "t13f2-flipper-concentration.csv")
check(len(cr2) == len(expected_conc), "concentration row count")
for i, (actual, want) in enumerate(zip(cr2, expected_conc)):
    check(actual == want, f"concentration row {i}")


def universe(path, name_field, entity_fields):
    uh, ur = table(path)
    u = defaultdict(lambda: [set(), set()])
    ni = idx(uh, name_field)
    eis = [idx(uh, f) for f in entity_fields]
    for row in ur:
        if not row[ni].strip():
            continue
        key = nm(row[ni])
        u[key][0].add("|".join(row[i] for i in eis))
        u[key][1].add(row[ni])
    return dict(u)


unis = [
    ("DONOR", universe(SRC["donor"], "donor_name_verbatim", ["raw_line"]), "NAME-NORM-V1", "donor_name_verbatim"),
    ("OWNER", universe(SRC["owner"], "owner_name", ["pin10"]), "NAME-NORM-V1", "owner_name (non-blank)"),
    ("LOBBYIST-CLIENT", universe(SRC["lobby"], "name", ["client_id"]), "NAME-NORM-V1", "name"),
]
oh, orows = table(SRC["operator"])
op = defaultdict(lambda: [set(), set()])
for row in orows:
    if col(row, oh, "record_class") != "NORM-NAME-ROW" or not col(row, oh, "name_normalized").strip():
        continue
    key = col(row, oh, "name_normalized")
    op[key][0].add(col(row, oh, "contact_slot") + "|" + col(row, oh, "contact_type_value"))
    op[key][1].add(key)
unis.append(("OPERATOR", dict(op), "PRE-NORMALIZED-CENSUS", "name_normalized"))

expected_matches = {}
all_names = sorted(set(buyer_attrib) | set(seller_attrib))
for name in all_names:
    b, s = len(buyer_attrib.get(name, [])), len(seller_attrib.get(name, []))
    role = "BOTH" if b and s else ("BUYER" if b else "SELLER")
    parcels = {r["pin10"] for r in buyer_attrib.get(name, []) + seller_attrib.get(name, [])}
    for uname, uni, path_label, source_field in unis:
        if name not in uni:
            continue
        ents, vs = uni[name]
        cf = []
        if len(name.split()) == 1:
            cf.append("COMMON-NAME-SINGLE-TOKEN")
        if len(ents) > 1:
            cf.append(f"MULTI-ENTITY-{len(ents)}")
        if len(ents) >= 5:
            cf.append(f"HIGH-FREQ-{len(ents)}")
        expected_matches[(name, uname)] = [
            role, name, ";".join(sorted(verbatim.get(name, {name}))), uname, source_field,
            "EXACT-NORMALIZED-STRING", path_label, ";".join(sorted(vs)), str(len(ents)), str(len(vs)),
            str(b), str(s), str(len(parcels)), ";".join(cf) or "NONE",
            "LEAD ONLY — recurring-name match, never an identity (R-B3)",
            "exact normalized string; no fuzzy/initial/suffix folding; no fetch",
        ]
mh, mr = table(OUT / "t13f2-flip-name-match.csv")
check(len(mr) == len(expected_matches), f"name-match row count {len(mr)}/{len(expected_matches)}")
for r in mr:
    key = (col(r, mh, "flipper_name_normalized"), col(r, mh, "universe"))
    check(key in expected_matches, f"unexpected lead {key}")
    if key in expected_matches:
        check([col(r, mh, h) for h in mh] == expected_matches[key], f"lead cells {key}")
        check(col(r, mh, "collision_flag") != "", f"unflagged lead {key}")

summary = (OUT / "t13f2-summary.md").read_text(encoding="utf-8")
for needle in (f"N = {N}", f"M = {M}", f"**{bv}**", f"**{sv}**",
               "DEMOLISHED-BETWEEN: 3/192", "DEMOLISHED-BEFORE-PAIR: 35/192",
               "DEMOLISHED-AFTER-PAIR: 94/192", "BOUNDARY-UNPLACEABLE: 60/192",
               "192/192 MATCH, 0 mismatches", "DONOR 0", "LOBBYIST-CLIENT 0"):
    check(needle in summary, f"summary readout {needle}")

import hashlib
check(hashlib.sha256(SRC["chunklog"].read_bytes()).hexdigest() ==
      "69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49", "chunk-log sha unchanged")

print(f"INDEPENDENT-PASS {'CLEAN' if not fails else 'FAIL'} — {len(fails)} mismatches")
for f in fails[:25]:
    print("  " + f)
raise SystemExit(0 if not fails else 1)
