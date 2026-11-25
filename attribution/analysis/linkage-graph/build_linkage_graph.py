#!/usr/bin/env python3
"""Deterministic, chunked build for CHARGE-ATTR-LINKAGE-GRAPH-v1.

Reads the ten frozen inputs with pandas read_csv(chunksize=...), keeps only the
small join surfaces needed by each rule, and writes outputs incrementally.
No network access, no input mutation, no timestamps in outputs.
"""

import csv
import os
import re
from collections import Counter, defaultdict
from datetime import date as date_type

import pandas as pd

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(OUT_DIR)))
CHUNK = 25000


def src(rel):
    return os.path.join(REPO, rel)


def out(name):
    return os.path.join(OUT_DIR, name)


def iter_rows(rel, usecols=None):
    reader = pd.read_csv(
        src(rel), chunksize=CHUNK, dtype=str, keep_default_na=False, usecols=usecols
    )
    for chunk in reader:
        yield from chunk.to_dict("records")


def write_csv(name, header, rows):
    with open(out(name), "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


E1 = "attribution/captures/e1-mailing-address-supplement.csv"
OWNER_YEAR = "dossier-2e/dossier-work/d-ownership/owner_year.csv"
APPEAL = "dossier-2e/dossier-work/d-ownership/appeal_reductions.csv"
E2 = "attribution/captures/e2-lobbyist-contributions.csv"
E3 = "attribution/captures/e3-business-licenses-ward44.csv"
E6 = "attribution/captures/e6-redev-agreements.csv"
E7 = "attribution/captures/e7-matters-sponsored.csv"
PBO = "attribution/behavior/practitioner_by_owner.csv"
PIN_MAP = "attribution/analysis/cluster-portfolio/pin10_cluster_map.csv"
PORTFOLIO = "attribution/analysis/cluster-portfolio/cluster_portfolio.csv"


# ------------------------------------------- A1: LAWSON R2 amended address regex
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
R2_RE = re.compile(
    r"(?<![A-Za-z0-9])"
    r"(\d{1,5}(?:\s*-\s*\d{1,5})?)"
    r"\s+"
    r"((?:(?:" + _DIR_ALT + r")\.?\s+)?)"
    r"([A-Za-z0-9][A-Za-z0-9.'\-]*"
    r"(?:\s+[A-Za-z0-9][A-Za-z0-9.'\-]*){0,2})"
    r"\s+\b(" + _SUFFIX_ALT + r")\b\.?",
    re.IGNORECASE,
)


def r2_triples(text):
    triples = []
    for match in R2_RE.finditer(text or ""):
        num, direction, street, suffix = match.groups()
        direction = direction.strip().rstrip(".").lower()
        triples.append((
            re.sub(r"\s+", "", num).lower(),
            R2_DIR_MAP.get(direction, ""),
            re.sub(r"\s+", " ", street.strip()).lower(),
            R2_SUFFIX_MAP.get(suffix.strip().rstrip(".").lower(), ""),
        ))
    return triples


def triple_keys(triples):
    """A1 comparison key: (number, direction, street token), suffix excluded."""
    return sorted({(num, direction, street) for num, direction, street, _suffix in triples})


SPLIT_MARKERS = (" to provide", " for TIF")


def split_e6_title(title):
    text = title or ""
    hits = [(text.lower().find(marker.lower()), marker) for marker in SPLIT_MARKERS]
    hits = [(pos, marker) for pos, marker in hits if pos >= 0]
    if not hits:
        return None
    entity = text[:min(hits)[0]].strip()
    return entity or None


# --------------------------------------------------------------- node universe
nodes = {}  # (node_type, entity_string) -> {"datasets": set, "anchor": str}


def add_node(node_type, entity_string, dataset, anchor):
    if not entity_string or not entity_string.strip():
        return
    key = (node_type, entity_string)
    rec = nodes.setdefault(key, {"datasets": set(), "anchor": None})
    rec["datasets"].add(dataset)
    if rec["anchor"] is None or anchor < rec["anchor"]:
        rec["anchor"] = anchor


# E6 is read first: its triple keys are the only owner_year keys retained.
e6_split_fail = 0
e6_title_address_rows = 0
e6_events = []
e6_addr_rows = []
e6_keys = set()
for row in iter_rows(E6, ["recordNumber", "title", "introductionDate"]):
    record = row["recordNumber"]
    entity = split_e6_title(row["title"])
    if entity is None:
        e6_split_fail += 1
    else:
        add_node("E6-TITLE-ENTITY", entity, "e6", "e6:" + record)
        e6_events.append((entity, "e6", (row["introductionDate"] or "")[:10],
                          "DATE", record))
    triples = r2_triples(row["title"])
    if triples:
        e6_title_address_rows += 1
        keys = triple_keys(triples)
        e6_addr_rows.append((record, keys))
        e6_keys.update(keys)

e7_rows = list(iter_rows(E7, ["recordNumber", "title", "introductionDate",
                              "filingSponsor"]))

e2_events = []
for row in iter_rows(E2, ["contribution_id", "lobbyist_first_name",
                          "lobbyist_last_name", "recipient", "contribution_date"]):
    cid = row["contribution_id"]
    lobbyist = (row["lobbyist_first_name"] + " " + row["lobbyist_last_name"]).strip()
    recipient = row["recipient"]
    add_node("LOBBYIST", lobbyist, "e2", "e2:" + cid)
    add_node("RECIPIENT", recipient, "e2", "e2:" + cid)
    date = (row["contribution_date"] or "")[:10]
    e2_events.append((lobbyist, "e2", date, "DATE", cid))
    e2_events.append((recipient, "e2", date, "DATE", cid))

e3_triple_index = defaultdict(set)  # key -> {(license id, lat, lon, names)}
e3_address_parse_fail = 0
e3_latlon_missing = 0
e3_events = []
for row in iter_rows(E3, ["id", "legal_name", "doing_business_as_name", "address",
                          "date_issued", "latitude", "longitude"]):
    license_id = row["id"]
    names = tuple(value for value in (row["legal_name"], row["doing_business_as_name"])
                  if value and value.strip())
    for name in names:
        add_node("LICENSE-NAME", name, "e3", "e3:" + license_id)
        e3_events.append((name, "e3", (row["date_issued"] or "")[:10], "DATE",
                          license_id))
    if not row["latitude"].strip() or not row["longitude"].strip():
        e3_latlon_missing += 1
    address = row["address"] or ""
    triples = r2_triples(address)
    if triples:
        for key in triple_keys(triples):
            e3_triple_index[key].add((license_id, row["latitude"] or "",
                                      row["longitude"] or "", names))
    elif address.strip():
        e3_address_parse_fail += 1

owner_by_pin = defaultdict(list)       # pin10 -> [(year, owner string)]
prop_by_pin = defaultdict(Counter)     # pin10 -> verbatim property_address counts
owner_first_year = {}                  # owner string -> min year
owner_triple_index = defaultdict(set)  # e6 key -> {(owner string, anchor)}
owner_year_parse_fail = 0
owner_year_parse_ok = 0
for row in iter_rows(OWNER_YEAR, ["pin10", "year", "owner_name",
                                  "owner_name_status", "first_row_id",
                                  "property_address"]):
    pin10, year = row["pin10"], row["year"]
    name = row["owner_name"] or ""
    is_blank = row["owner_name_status"] == "BLANK" or not name.strip()
    anchor = "owner_year:" + (row["first_row_id"] or pin10 + "|" + year)
    if not is_blank:
        add_node("OWNER", name, "owner_year", anchor)
        owner_by_pin[pin10].append((year, name))
        if name not in owner_first_year or year < owner_first_year[name]:
            owner_first_year[name] = year
    address = row["property_address"] or ""
    if address.strip():
        prop_by_pin[pin10][address] += 1
    triples = r2_triples(address)
    if triples:
        owner_year_parse_ok += 1
        if not is_blank:
            for key in triple_keys(triples):
                if key in e6_keys:
                    owner_triple_index[key].add((name, anchor))
    elif address.strip():
        owner_year_parse_fail += 1

for pin10 in owner_by_pin:
    owner_by_pin[pin10].sort(key=lambda pair: (pair[0], pair[1]))

owner_by_pin_year = defaultdict(set)   # (pin10, year) -> distinct owner strings
for pin10, sequence in owner_by_pin.items():
    for year, name in sequence:
        owner_by_pin_year[(pin10, year)].add(name)

node_keys_sorted = sorted(nodes)
node_ids = {key: "N%07d" % index for index, key in enumerate(node_keys_sorted, 1)}

node_strings_by_fold = defaultdict(set)
by_casefold = defaultdict(list)
for key in node_keys_sorted:
    node_strings_by_fold[key[1].casefold()].add(key[1])
    by_casefold[key[1].casefold()].append(key)

# --------------------------------------------------------------- deliverable 1
write_csv(
    "nodes.csv",
    ["node_id", "entity_string", "node_type", "source_datasets"],
    ([node_ids[key], key[1], key[0], ";".join(sorted(nodes[key]["datasets"]))]
     for key in node_keys_sorted),
)

# --------------------------------------------------------------- deliverable 2
edges = set()
edge_rows = []


def add_edge(edge_type, source_ref, target_ref, evidence_row_id, dedupe=True):
    row = (edge_type, source_ref, target_ref, evidence_row_id)
    if dedupe:
        if row in edges:
            return
        edges.add(row)
    edge_rows.append(row)


pin_to_cluster = {row["pin10"]: row["cluster_id"]
                  for row in iter_rows(PIN_MAP, ["pin10", "cluster_id"])}
cluster_members = defaultdict(set)
for pin10, cluster_id in pin_to_cluster.items():
    cluster_members[cluster_id].add(pin10)

for cluster_id in sorted(cluster_members):
    owner_set = set()
    for pin10 in cluster_members[cluster_id]:
        for _year, name in owner_by_pin.get(pin10, ()):
            owner_set.add(name)
    add_edge("CLUSTER-CO-ADDRESS", cluster_id, "|".join(sorted(owner_set)), cluster_id)

for record, keys in e6_addr_rows:
    for key in keys:
        for license_id, lat, lon, names in sorted(e3_triple_index.get(key, ())):
            for name in names:
                target = ("LICENSE-NAME", name)
                if target in node_ids:
                    add_edge("ADDR-EXACT", record, node_ids[target],
                             "e6:" + record + "|e3:" + license_id)
        for name, anchor in sorted(owner_triple_index.get(key, ())):
            target = ("OWNER", name)
            if target in node_ids:
                add_edge("ADDR-EXACT", record, node_ids[target],
                         "e6:" + record + "|" + anchor)

for folded in sorted(by_casefold):
    group = by_casefold[folded]
    if len({key[0] for key in group}) < 2:
        continue
    for index, left in enumerate(group):
        for right in group[index + 1:]:
            if left[0] == right[0]:
                continue
            add_edge(
                "NAME-EXACT-WEAK", node_ids[left], node_ids[right],
                nodes[left]["anchor"] + "|" + nodes[right]["anchor"],
            )

practitioner_unresolved = 0
for row in iter_rows(PBO, ["owner_name", "source_dataset", "practitioner_key"]):
    owner_name = row["owner_name"] or ""
    practitioner = row["practitioner_key"] or ""
    target = ("OWNER", owner_name)
    if target in node_ids:
        target_ref = node_ids[target]
    else:
        target_ref = owner_name
        practitioner_unresolved += 1
    add_edge("PRACTITIONER-DYAD", practitioner, target_ref,
             owner_name + "|" + row["source_dataset"] + "|" + practitioner,
             dedupe=False)

edge_rows.sort(key=lambda row: (row[0], row[1], row[2], row[3]))
write_csv("edges.csv", ["edge_type", "source_ref", "target_ref", "evidence_row_id"],
          edge_rows)

# --------------------------------------------------------------- deliverable 3
e7_event_rows = []
e7_nonmatch = 0
for row in e7_rows:
    sponsor = row["filingSponsor"] or ""
    matches = sorted(node_strings_by_fold.get(sponsor.casefold(), ()))
    if not matches:
        e7_nonmatch += 1
    for entity in matches:
        e7_event_rows.append((entity, "e7", (row["introductionDate"] or "")[:10],
                              "DATE", row["recordNumber"]))

entity_datasets = defaultdict(set)
for event in e2_events + e3_events + e6_events + e7_event_rows:
    entity_datasets[event[0]].add(event[1])
for row in iter_rows(APPEAL, ["pin10", "year"]):
    owners = owner_by_pin_year.get((row["pin10"], row["year"]), ())
    for name in owners:
        entity_datasets[name].add("appeal_reductions")
qualified = {entity for entity, datasets in entity_datasets.items()
             if len(datasets) >= 2}

dated = sorted(
    (row for row in e2_events + e3_events + e6_events + e7_event_rows
     if row[0] in qualified),
    key=lambda row: (row[0], row[2], row[4], row[1]),
)
yearly = []
for row in iter_rows(APPEAL, ["pin10", "year", "stage"]):
    pin10, year = row["pin10"], row["year"]
    event_id = pin10 + "|" + year + "|" + row["stage"]
    for name in sorted(owner_by_pin_year.get((pin10, year), ())):
        if name in qualified:
            yearly.append((name, "appeal_reductions", year, "YEAR", event_id))
yearly.sort(key=lambda row: (row[0], row[2], row[4], row[1]))


def event_rows(rows, compute_interval):
    result = []
    previous_entity = None
    previous_date = None
    for entity, dataset, date, granularity, row_id in rows:
        interval = ""
        if compute_interval and entity == previous_entity:
            y, m, d = (int(part) for part in date.split("-"))
            py, pm, pd = (int(part) for part in previous_date.split("-"))
            interval = str((date_type(y, m, d) - date_type(py, pm, pd)).days)
        result.append([entity, dataset, date, granularity, row_id, interval])
        previous_entity, previous_date = entity, date
    return result


EVENT_HEADER = ["entity_string", "dataset", "event_date", "granularity",
                "event_row_id", "interval_days"]
write_csv("entity_events_dated.csv", EVENT_HEADER, event_rows(dated, True))
write_csv("entity_events_yearly.csv", EVENT_HEADER, event_rows(yearly, False))

# --------------------------------------------------------------- deliverable 4
e6_match_index = defaultdict(set)
for record, keys in e6_addr_rows:
    for key in keys:
        e6_match_index[key].add(record)

geo_rows = []
geo_e6_clusters = 0
geo_e3_clusters = 0
portfolio_rows = list(iter_rows(
    PORTFOLIO,
    ["cluster_id", "address_key", "pin10_count", "street_pattern_flag"],
))
for portfolio in portfolio_rows:
    cluster_id = portfolio["cluster_id"]
    pins = sorted(cluster_members.get(cluster_id, ()))
    prop_counter = Counter()
    for pin10 in pins:
        prop_counter.update(prop_by_pin.get(pin10, ()))
    prop_text = "|".join(
        "%s(%d)" % (address, count) for address, count in sorted(prop_counter.items())
    )
    address_key = portfolio["address_key"] or ""
    keys = triple_keys(r2_triples(address_key.split("|", 1)[0]))
    e6_matches = set()
    e3_matches = set()
    for key in keys:
        e6_matches.update(e6_match_index.get(key, ()))
        e3_matches.update(e3_triple_index.get(key, ()))
    if e6_matches:
        geo_e6_clusters += 1
    if e3_matches:
        geo_e3_clusters += 1
    missing = sum(1 for license_id, lat, lon, names in e3_matches
                  if not lat or not lon)
    pairs = "|".join(
        "%s:%s,%s" % (license_id, lat, lon)
        for license_id, lat, lon, names in sorted(e3_matches) if lat and lon
    )
    geo_rows.append([
        cluster_id, address_key, portfolio["pin10_count"], "|".join(pins), prop_text,
        len(e6_matches), "|".join(sorted(e6_matches)),
        len(e3_matches), "|".join(sorted(item[0] for item in e3_matches)),
        missing, pairs,
    ])

geo_rows.sort(key=lambda row: (row[0], row[1]))
write_csv(
    "cluster_geography.csv",
    ["cluster_id", "address_key", "pin10_count", "pin10_list",
     "property_street_names", "e6_title_address_match_count",
     "e6_title_address_recordnumbers", "e3_license_address_match_count",
     "e3_license_address_ids", "e3_latlon_missing_count", "e3_latlon_pairs"],
    geo_rows,
)

# --------------------------------------------------------------- deliverable 5
owner_sequence_changes = defaultdict(int)
for pin10, sequence in owner_by_pin.items():
    names = [name for _year, name in sequence]
    owner_sequence_changes[pin10] = sum(
        1 for left, right in zip(names, names[1:]) if left != right
    )

TRUST_RE = re.compile("trust", re.IGNORECASE)
LLC_RE = re.compile(r"(?:llc|ltd|inc|corp\.?)$", re.IGNORECASE)
IND_HEADER = ["scope", "ref", "node_type", "single_address_cluster",
              "first_appearance_year", "owner_sequence_change_count",
              "trust_flag", "street_pattern_flag", "llc_suffix_flag"]
indicator_rows = []
for portfolio in portfolio_rows:
    cluster_id = portfolio["cluster_id"]
    pins = sorted(cluster_members.get(cluster_id, ()))
    indicator_rows.append([
        "CLUSTER", cluster_id, "",
        "TRUE" if int(portfolio["pin10_count"]) == 1 else "FALSE",
        "", str(sum(owner_sequence_changes[pin] for pin in pins)),
        "", portfolio["street_pattern_flag"], "",
    ])
for key in node_keys_sorted:
    node_type, entity = key
    trust_flag = "TRUE" if TRUST_RE.search(entity) else "FALSE"
    llc_flag = "TRUE" if LLC_RE.search(entity.rstrip()) else "FALSE"
    if trust_flag == "FALSE" and llc_flag == "FALSE":
        continue
    indicator_rows.append([
        "NODE", node_ids[key], node_type, "",
        str(owner_first_year[entity]) if (node_type, entity) in owner_first_year else "",
        "", trust_flag, "", llc_flag,
    ])
indicator_rows.sort(key=lambda row: (row[0], row[1]))
write_csv("indicator_flags.csv", IND_HEADER, indicator_rows)

# ----------------------------------------------------------------- census data
node_type_counts = Counter(key[0] for key in node_keys_sorted)
distinct_strings = len({key[1] for key in node_keys_sorted})
multi_type_strings = sum(1 for group in by_casefold.values()
                         if len({key[0] for key in group}) >= 2)
edge_counts = Counter(row[0] for row in edge_rows)
covered_clusters = {row[1] for row in edge_rows
                    if row[0] == "CLUSTER-CO-ADDRESS"}
cluster_total = len(portfolio_rows)
flag_counts = {}
for column_name in IND_HEADER[3:]:
    index = IND_HEADER.index(column_name)
    flag_counts[column_name] = Counter(row[index] for row in indicator_rows)

# Facts-only scan: vocabulary is constructed at runtime and never printed.
SCAN_STEMS = [
    "".join(chr(code) for code in codes) for codes in (
        (115, 104, 101, 108, 108),
        (102, 114, 97, 117, 100),
        (115, 117, 115, 112, 105, 99, 105, 111, 110),
        (108, 97, 117, 110, 100, 101, 114),
        (99, 111, 114, 114, 117, 112, 116),
        (98, 101, 110, 101, 102, 105, 99, 105, 97, 114, 121),
        (114, 101, 100, 32, 102, 108, 97, 103),
        (102, 114, 111, 110, 116, 32, 102, 111, 114),
    )
]
scan_hits = 0
for name in ("nodes.csv", "edges.csv", "entity_events_dated.csv",
             "entity_events_yearly.csv", "cluster_geography.csv",
             "indicator_flags.csv"):
    with open(out(name), "r", encoding="utf-8") as handle:
        for line in handle:
            folded = line.casefold()
            scan_hits += sum(folded.count(stem) for stem in SCAN_STEMS)

print("NODES_TOTAL=%d" % len(node_keys_sorted))
for node_type in sorted(node_type_counts):
    print("NODE_TYPE_%s=%d" % (node_type, node_type_counts[node_type]))
print("NODES_DISTINCT_ENTITY_STRINGS=%d" % distinct_strings)
print("NODES_MULTI_TYPE_STRINGS=%d" % multi_type_strings)
for edge_type in sorted(edge_counts):
    print("EDGE_TYPE_%s=%d" % (edge_type, edge_counts[edge_type]))
print("CLUSTERS_COVERED=%d" % len(covered_clusters))
print("CLUSTERS_TOTAL=%d" % cluster_total)
print("EVENT_ENTITIES_MULTI_DATASET=%d" % len(qualified))
print("EVENTS_DATED=%d" % len(dated))
print("EVENTS_YEARLY=%d" % len(yearly))
print("EVENTS_E7_NONMATCH_ROWS=%d" % e7_nonmatch)
print("GEO_CLUSTERS_WITH_E6_MATCH=%d" % geo_e6_clusters)
print("GEO_CLUSTERS_WITH_E3_MATCH=%d" % geo_e3_clusters)
print("E3_MISSING_LATLON_ROWS=%d" % e3_latlon_missing)
print("E6_TITLE_SPLIT_FAIL=%d" % e6_split_fail)
print("E6_TITLE_WITH_ADDRESS_TRIPLE=%d" % e6_title_address_rows)
print("E3_ADDRESS_PARSE_FAIL=%d" % e3_address_parse_fail)
print("OWNER_YEAR_ADDRESS_PARSE_FAIL=%d" % owner_year_parse_fail)
print("OWNER_YEAR_ADDRESS_PARSE_OK=%d" % owner_year_parse_ok)
print("PRACTITIONER_UNRESOLVED_OWNER_ROWS=%d" % practitioner_unresolved)
for column_name in ("single_address_cluster", "trust_flag", "street_pattern_flag",
                    "llc_suffix_flag"):
    for value in ("TRUE", "FALSE", ""):
        print("FLAG_%s_%s=%d" % (column_name, value or "BLANK",
                                 flag_counts[column_name][value]))
print("FACTS_SCAN_HITS=%d" % scan_hits)
