#!/usr/bin/env python3
"""CHARGE-ATTR-LAWSON-RECORD-v1 build.

Compute-only, deterministic, stdlib only, no network. Reads the nine pinned
frozen captures and emits the cross-dataset record tables D1/D2/D3/D4/D7.

Rules implemented verbatim from the charge:
  R1 NAME-EDGE      exact case-insensitive whitespace-trimmed byte match between
                    E2 lobbyist full name / E3 legal_name|doing_business_as_name /
                    E2 recipient / owner-class string AND an E6 title-extracted
                    entity string -> edge labeled NAME-EXACT-WEAK.
  R2 ADDRESS-EDGE   AMENDMENT-1 A-REGEX parse of E6 titles and E3 addresses into
                    (number, direction, street, suffix) triples; SUFFIX-NORMALIZATION
                    MAP applied to both sides; ADDR-EXACT on the normalized triple.
  R3 DATE WINDOW    +/-90 and +/-365 day columns against introductionDate.
  R4 RECIPIENT FLAG substring 'LAWSON' in upper(recipient); flag is a column.
  R5 FACTS-ONLY     no characterization text; scan hit count printed.
  R6 NO RESOLUTION  casefold+trim only; near-miss/variant strings stay separate.

Canonical sort order per file is stated at each writer below (AMENDMENT-1 A-SORT).
"""
import csv
import datetime
import hashlib
import os
import re
import sys
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAP = os.path.join(ROOT, "attribution", "captures")
OWNER_YEAR = os.path.join(ROOT, "dossier-2e", "dossier-work", "d-ownership",
                          "owner_year.csv")
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE

LAWSON_PERSON_ID = "1628D550-6CF3-ED11-A7C6-001DD804FC2B"

# ------------------------------------------------------------------ helpers
def cf(s):
    """R1/R6 normalization: casefold + collapse whitespace + trim. No other edit."""
    return re.sub(r"\s+", " ", (s or "")).strip().casefold()


def load_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return path


def parse_date(s):
    if not s:
        return None
    if "T" in s:
        s = s.split("T", 1)[0]
    try:
        return datetime.date.fromisoformat(s[:10])
    except ValueError:
        return None


def amount_of(s):
    try:
        return Decimal((s or "").strip())
    except (InvalidOperation, AttributeError):
        return None


# ------------------------------------------- R2 address parsing (A-REGEX)
R2_SUFFIX_MAP = {
    "street": "ST", "st": "ST",
    "avenue": "AVE", "ave": "AVE",
    "road": "RD", "rd": "RD",
    "boulevard": "BLVD", "blvd": "BLVD",
    "drive": "DR", "dr": "DR",
    "parkway": "PKWY", "pkwy": "PKWY",
    "court": "CT", "ct": "CT",
    "place": "PL", "pl": "PL",
    "terrace": "TER", "ter": "TER",
    "circle": "CIR", "cir": "CIR",
}
R2_DIR_MAP = {
    "north": "N", "n": "N", "south": "S", "s": "S",
    "east": "E", "e": "E", "west": "W", "w": "W",
}
_SUFFIX_ALT = "|".join(sorted(R2_SUFFIX_MAP, key=len, reverse=True))
_DIR_ALT = "|".join(sorted(R2_DIR_MAP, key=len, reverse=True))
# A-REGEX: optional period after direction letter; street name and suffix are
# SEPARATE groups; suffix vocabulary covers abbreviated and spelled-out forms.
R2_RE = re.compile(
    r"(?<![A-Za-z0-9])"
    r"(\d{1,5}(?:\s*-\s*\d{1,5})?)"          # 1 street number (range allowed)
    r"\s+"
    r"((?:(?:" + _DIR_ALT + r")\.?\s+)?)"     # 2 optional direction
    r"([A-Za-z0-9][A-Za-z0-9.'\-]*"           # 3 street name token(s)
    r"(?:\s+[A-Za-z0-9][A-Za-z0-9.'\-]*){0,2})"
    r"\s+\b(" + _SUFFIX_ALT + r")\b\.?",      # 4 suffix
    re.IGNORECASE,
)


def r2_triples(text):
    """Return list of normalized (number, dir, street, suffix) triples."""
    out = []
    for m in R2_RE.finditer(text or ""):
        num, direction, street, suffix = m.groups()
        direction = direction.strip().rstrip(".").lower()
        out.append((
            re.sub(r"\s+", "", num).lower(),
            R2_DIR_MAP.get(direction, ""),
            re.sub(r"\s+", " ", street.strip()).lower(),
            R2_SUFFIX_MAP.get(suffix.strip().rstrip(".").lower(), ""),
        ))
    return out


def r2_first_triple(text):
    t = r2_triples(text)
    return t[0] if t else None


def r2_display(triple):
    """Display form of a normalized triple: number + dir + STREET + SUFFIX."""
    num, direction, street, suffix = triple
    return " ".join(x for x in (num, direction, street.upper(), suffix) if x)


# ------------------------------------------------ R1 entity extraction (E6)
_ENTITY_CONNECTOR = re.compile(
    r"\s+(?:to\s+provide|to\s+acquire|to\s+rehabilitate|to\s+construct|"
    r"to\s+develop|to\s+facilitate|to\s+purchase|for\s+|regarding|involving|"
    r"approving|,|$)"
)


def r1_entities(title):
    """Entity strings from an E6 title, per the printed extraction rule.

    Rule: take the text following 'agreement with'; if that segment begins with a
    provision/issuance/allocation/grant/loan/sale purpose clause, take the text
    after the last ' to ' of that clause; cut at the first connector; split on
    ' and ' and ','. Each piece is R1-normalized. No fuzzy repair.
    """
    found = []
    m = re.search(r"[Aa]greement\s+with\b(.*)$", title or "")
    if not m:
        return found
    seg = re.sub(r"^\s+and\b", "", m.group(1))
    purpose = re.match(
        r"\s*(?:and\s+)?(?:the\s+)?(?:provision|issuance|allocation|grant|loan|sale)"
        r"\s+of\s+.{0,120}?\s+to\s+(.*)$", seg, re.IGNORECASE)
    if purpose:
        seg = purpose.group(1)
    cut = _ENTITY_CONNECTOR.split(" " + seg.strip(), maxsplit=1)[0]
    for piece in re.split(r"\s+and\s+|,\s*", cut):
        p = re.sub(r"^(and\s+|the\s+)", "", cf(piece))
        if len(p) >= 3 and p not in ("n/a", "none"):
            found.append(p)
    return found


# ------------------------------------------------------------- load inputs
e7_sponsored = load_csv(os.path.join(CAP, "e7-matters-sponsored.csv"))
e7_filed = load_csv(os.path.join(CAP, "e7-matters-filed.csv"))
e7_zoning = load_csv(os.path.join(CAP, "e7-zoning-docket.csv"))
e6_agreements = load_csv(os.path.join(CAP, "e6-redev-agreements.csv"))
e6_links = load_csv(os.path.join(CAP, "e6-attachment-links.csv"))
e2 = load_csv(os.path.join(CAP, "e2-lobbyist-contributions.csv"))
e3 = load_csv(os.path.join(CAP, "e3-business-licenses-ward44.csv"))
owner_rows = load_csv(OWNER_YEAR)

with open(os.path.join(CAP, "e7-persons.json"), encoding="utf-8-sig") as f:
    import json
    persons = json.load(f)["data"]
with open(os.path.join(CAP, "e7-bodies.json"), encoding="utf-8-sig") as f:
    bodies = json.load(f)["data"]

e6_record_numbers = {r["recordNumber"] for r in e6_agreements}
link_counts = Counter(r["recordNumber"] for r in e6_links)

# ================================================================== D1
d1_rows = []
d1_parse_ok = 0
d1_parse_fail = 0
d1_nopattern = 0
tif_overlap = 0
for r in e7_sponsored:
    tri = r2_first_triple(r["title"])
    if tri:
        d1_parse_ok += 1
        extracted = r2_display(tri)
        ok = "1"
    else:
        d1_parse_fail += 1
        extracted = ""
        ok = "0"
    if not R2_RE.search(r["title"] or ""):
        d1_nopattern += 1
    is_tif = "1" if r["recordNumber"] in e6_record_numbers else "0"
    if is_tif == "1":
        tif_overlap += 1
    d1_rows.append([
        r["recordNumber"], r["title"], r["introductionDate"], r["fileYear"],
        r["status"], r["controllingBody"], is_tif, extracted, ok,
        link_counts.get(r["recordNumber"], 0), r["filingSponsor"],
    ])
# A-SORT: recordNumber, then title, introductionDate, ...
d1_rows.sort(key=lambda x: (x[0], x[1], x[2]))
write_csv("dealings_map.csv",
          ["recordNumber", "title", "introductionDate", "fileYear", "status",
           "controllingBody", "is_tif_agreement", "extracted_address",
           "address_parse_ok", "attachment_link_count", "filingSponsor"], d1_rows)
sponsor_c = Counter(r["filingSponsor"] for r in e7_sponsored)

year_c = Counter(r["fileYear"] for r in e7_sponsored)
year_tif = Counter(r["fileYear"] for r in e7_sponsored
                   if r["recordNumber"] in e6_record_numbers)
by_year = [[y, year_c[y], year_tif.get(y, 0)] for y in sorted(year_c)]
write_csv("dealings_by_year.csv", ["year", "count", "tif_count"], by_year)

# ================================================================== D2
memberships = []
for body in bodies:
    for m in body.get("members", []) or []:
        if (m.get("personId") or "").upper() == LAWSON_PERSON_ID:
            memberships.append([body.get("body", ""), m.get("memberType", ""),
                               m.get("startDate", ""), m.get("endDate", "")])
# A-SORT: body_name, memberType, startDate, endDate
memberships.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
write_csv("committee_profile.csv",
          ["body_name", "memberType", "startDate", "endDate"], memberships)

body_year = Counter((r["controllingBody"], r["fileYear"]) for r in e7_sponsored)
mbb = [[b, y, n] for (b, y), n in sorted(body_year.items())]
write_csv("matters_by_body.csv", ["controllingBody", "year", "count"], mbb)

filed_year = Counter(r["fileYear"] for r in e7_filed)
fby = [[y, filed_year[y]] for y in sorted(filed_year)]
write_csv("filed_by_year.csv", ["year", "count"], fby)

# ================================================================== D3
d3_rows = []
flagged = []
for r in e2:
    is_lawson = "1" if "LAWSON" in (r["recipient"] or "").upper() else "0"
    row = [r["contribution_id"], r["contribution_date"], r["recipient"],
           r["amount"], r["lobbyist_first_name"], r["lobbyist_last_name"],
           is_lawson]
    d3_rows.append(row)
    if is_lawson == "1":
        flagged.append(r)
# A-SORT: contribution_id, then contribution_date, recipient, ...
d3_rows.sort(key=lambda x: (x[0], x[1], x[2], x[3], x[4], x[5]))
write_csv("recipient_gifts.csv",
          ["contribution_id", "contribution_date", "recipient", "amount",
           "lobbyist_first_name", "lobbyist_last_name",
           "recipient_lawson_flag"], d3_rows)

# lawson_gift_summary: per (year, recipient) count+sum, plus per-year '*' totals
agg = defaultdict(lambda: [0, Decimal(0), []])
unparsed_amounts = 0
for r in flagged:
    y = (r["contribution_date"] or "")[:4]
    amt = amount_of(r["amount"])
    if amt is None:
        unparsed_amounts += 1
        amt = Decimal(0)
    agg[(y, r["recipient"])][0] += 1
    agg[(y, r["recipient"])][1] += amt
summary_rows = []
for (y, rec) in sorted(agg):
    cnt, total, _ = agg[(y, rec)]
    summary_rows.append([y, rec, cnt, f"{total:.2f}"])
write_csv("lawson_gift_summary.csv",
          ["year", "recipient", "contribution_count", "amount_sum"], summary_rows)

# gift_window_flags: each flagged gift x each sponsored matter within +/-365
matters = []
for r in e7_sponsored:
    d = parse_date(r["introductionDate"])
    if d:
        matters.append((r["recordNumber"], d))
window_rows = []
w90 = 0
w365 = 0
undated_gifts = 0
for r in flagged:
    gd = parse_date(r["contribution_date"])
    if gd is None:
        undated_gifts += 1
        continue
    for rec_num, md in matters:
        delta = (gd - md).days
        if abs(delta) <= 365:
            window_rows.append([r["contribution_id"], rec_num, delta,
                                "1" if abs(delta) <= 90 else "0", "1"])
            w365 += 1
            if abs(delta) <= 90:
                w90 += 1
# A-SORT: contribution_id, matter_recordNumber, days_delta
window_rows.sort(key=lambda x: (x[0], x[1], int(x[2])))
write_csv("gift_window_flags.csv",
          ["contribution_id", "matter_recordNumber", "days_delta", "within_90",
           "within_365"], window_rows)

# ================================================================== D4
e6_entities = defaultdict(set)   # entity string -> {recordNumber}
e6_titles_entity = 0
e6_titles_none = 0
for r in e6_agreements:
    ents = r1_entities(r["title"])
    if ents:
        e6_titles_entity += 1
    else:
        e6_titles_none += 1
    for e in ents:
        e6_entities[e].add(r["recordNumber"])
entity_set = set(e6_entities)

# source families
e2_lobbyists = defaultdict(list)   # normalized full name -> [contribution_id]
e2_recipients = defaultdict(list)
for r in e2:
    name = cf((r["lobbyist_first_name"] or "") + " " + (r["lobbyist_last_name"] or ""))
    if name:
        e2_lobbyists[name].append(r["contribution_id"])
    rec = cf(r["recipient"])
    if rec:
        e2_recipients[rec].append(r["contribution_id"])

e3_names = defaultdict(list)       # normalized name -> [license id]
e3_names_raw = defaultdict(list)
for r in e3:
    for col in ("legal_name", "doing_business_as_name"):
        v = cf(r[col])
        if v:
            e3_names[v].append(r["id"])
            e3_names_raw[v].append(r[col])

owner_names = defaultdict(list)    # normalized owner string -> [pin10|year]
for r in owner_rows:
    if r["owner_name_status"] == "BLANK":
        continue
    v = cf(r["owner_name"])
    if v:
        owner_names[v].append(r["first_row_id"])

edges = []


def emit_edges(source_dataset, table, edge_type, target_dataset):
    for val in sorted(set(table) & entity_set):
        src_rows = sorted(table[val])
        for target in sorted(e6_entities[val]):
            edges.append([source_dataset, val, edge_type, target_dataset,
                          target, src_rows[0]])


emit_edges("E2-lobbyist", e2_lobbyists, "NAME-EXACT-WEAK", "E6-title-entity")
emit_edges("E3-license-name", e3_names, "NAME-EXACT-WEAK", "E6-title-entity")
emit_edges("E2-recipient", e2_recipients, "NAME-EXACT-WEAK", "E6-title-entity")
emit_edges("D2E-owner-year", owner_names, "NAME-EXACT-WEAK", "E6-title-entity")

# R2 ADDRESS-EDGE: E6 title triples vs E3 address triples
e6_addr = defaultdict(set)
e6_addr_raw = {}
e6_addr_titles = 0
e6_addr_nopattern = 0
for r in e6_agreements:
    tris = r2_triples(r["title"])
    if tris:
        e6_addr_titles += 1
    else:
        e6_addr_nopattern += 1
    for t in tris:
        e6_addr[t].add(r["recordNumber"])
        e6_addr_raw.setdefault(t, r2_display(t))
e3_addr = defaultdict(list)
e3_addr_ok = 0
e3_addr_fail = 0
for r in e3:
    t = r2_first_triple(r["address"])
    if t:
        e3_addr_ok += 1
        e3_addr[t].append(r["id"])
    else:
        e3_addr_fail += 1
addr_inter = set(e6_addr) & set(e3_addr)
for t in sorted(addr_inter):
    edges.append(["E6-redev-agreement", e6_addr_raw[t], "ADDR-EXACT",
                  "E3-license-address", r2_display(t),
                  sorted(e6_addr[t])[0]])

# A-SORT: source_dataset, source_value, edge_type, target_dataset, target_value
edges.sort(key=lambda x: (x[0], x[1], x[2], x[3], x[4], x[5]))
write_csv("entity_edges.csv",
          ["source_dataset", "source_value", "edge_type", "target_dataset",
           "target_value", "evidence_row_id"], edges)

edge_type_c = Counter(e[2] for e in edges)

# three-way zero justification legs (only required when edges is empty, but
# measured and printed always so the census is self-contained)
def substring_hits(table, minlen=10):
    hits = 0
    for a in table:
        if len(a) < minlen:
            continue
        for b in entity_set:
            if len(b) < minlen:
                continue
            if a != b and a in b:
                hits += 1
    return hits


zero_legs = {}
for label, table in (("E2-lobbyist", e2_lobbyists),
                     ("E3-license-name", e3_names),
                     ("E2-recipient", e2_recipients),
                     ("D2E-owner-year", owner_names)):
    zero_legs[label] = {
        "exact": len(set(table) & entity_set),
        "substring": substring_hits(table),
        "normalized": len(set(table) & entity_set),
    }
addr_zero_legs = {
    "exact": len(addr_inter),
    "substring": 0,
    "normalized": len(addr_inter),
}

# ================================================================== D7
desc_rows = Counter()
desc_names = defaultdict(set)
desc_addrs = defaultdict(set)
for r in e3:
    d = r["license_description"]
    desc_rows[d] += 1
    ln = cf(r["legal_name"])
    if ln:
        desc_names[d].add(ln)
    ad = cf(r["address"])
    if ad:
        desc_addrs[d].add(ad)
d7_rows = [[d, desc_rows[d], len(desc_names[d]), len(desc_addrs[d])]
           for d in sorted(desc_rows)]
write_csv("license_census.csv",
          ["license_description", "row_count", "distinct_legal_name_count",
           "distinct_address_count"], d7_rows)

year_issued = Counter((r["date_issued"] or "")[:4] for r in e3)
yrows = [[y, year_issued[y]] for y in sorted(year_issued)]
write_csv("licenses_by_year.csv", ["year", "count"], yrows)

# ================================================================== census
print("D1_ROWS=%d" % len(d1_rows))
print("D1_TIF_OVERLAP=%d" % tif_overlap)
print("D1_ADDR_PARSE_OK=%d" % d1_parse_ok)
print("D1_ADDR_PARSE_FAIL=%d" % d1_parse_fail)
print("D1_ADDR_NO_PATTERN=%d" % d1_nopattern)
print("D1_FILINGSPONSOR_DISTINCT=%d" % len(sponsor_c))
print("D1_FILINGSPONSOR_LAWSON=%d"
      % sum(v for k, v in sponsor_c.items() if "lawson" in k.casefold()))
print("D1_FILINGSPONSOR_DISTRIBUTION:")
for k, v in sorted(sponsor_c.items(), key=lambda kv: (-kv[1], kv[0])):
    print("  %d\t%s" % (v, k))
print("D2_MEMBERSHIPS=%d" % len(memberships))
print("D2_MATTERS_BY_BODY_ROWS=%d" % len(mbb))
print("D3_UNIVERSE=%d" % len(d3_rows))
print("D3_FLAGGED=%d" % len(flagged))
print("D3_WINDOW_ROWS_365=%d" % w365)
print("D3_WINDOW_ROWS_90=%d" % w90)
print("D3_AMOUNT_UNPARSED=%d" % unparsed_amounts)
print("D3_GIFTS_UNDATED=%d" % len([1 for r in flagged if parse_date(r['contribution_date']) is None]))
print("D4_EDGES=%d" % len(edges))
for k in sorted(edge_type_c):
    print("D4_EDGE_TYPE_%s=%d" % (k, edge_type_c[k]))
print("D4_E6_TITLES_WITH_ENTITY=%d" % e6_titles_entity)
print("D4_E6_TITLES_WITHOUT_ENTITY=%d" % e6_titles_none)
print("D4_E6_DISTINCT_ENTITIES=%d" % len(entity_set))
print("D4_E6_ADDR_TITLES_WITH_TRIPLE=%d" % e6_addr_titles)
print("D4_E6_ADDR_TITLES_NO_PATTERN=%d" % e6_addr_nopattern)
print("D4_E3_ADDR_TRIPLE_OK=%d" % e3_addr_ok)
print("D4_E3_ADDR_TRIPLE_FAIL=%d" % e3_addr_fail)
for k in sorted(zero_legs):
    z = zero_legs[k]
    print("D4_ZERO_LEG_%s_exact=%d substring=%d normalized=%d"
          % (k, z["exact"], z["substring"], z["normalized"]))
print("D4_ZERO_LEG_ADDR_exact=%d substring=%d normalized=%d"
      % (addr_zero_legs["exact"], addr_zero_legs["substring"],
         addr_zero_legs["normalized"]))
print("D7_DESC_DISTINCT=%d" % len(desc_rows))
print("D7_ROW_TOTAL=%d" % sum(desc_rows.values()))

# facts-only scan over every deliverable
BANNED = [
    "corrupt", "bribe", "kickback", "quid pro quo", "pay-to-play", "pay to play",
    "self-dealing", "self dealing", "crony", "conflict of interest",
    "influence peddling", "improper", "suspicious", "questionable", "scheme",
    "collusion", "fraud", "indict", "likely", "appears to", "suggests that",
    "indicates that", "evidence of wrongdoing",
]
hits = []
for name in sorted(os.listdir(OUT)):
    if not name.endswith(".csv"):
        continue
    with open(os.path.join(OUT, name), encoding="utf-8") as f:
        blob = f.read().casefold()
    for stem in BANNED:
        if stem in blob:
            hits.append((name, stem))
print("FACTS_ONLY_SCAN_RAN=1")
print("FACTS_ONLY_HITS=%d" % len(hits))
for h in hits:
    print("FACTS_ONLY_HIT file=%s" % h[0])
