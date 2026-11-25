import csv
import hashlib
import os
import re
from collections import defaultdict
from decimal import Decimal

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "attribution", "analysis", "owner-donor-bridge")
MANIFEST = os.path.join(ROOT, "attribution", "analysis", "wave-manifest.csv")

DONORS = "attribution/captures/isbe-d2-38699-contributors.csv"
E1 = "attribution/captures/e1-mailing-address-supplement.csv"
OWNERS = "dossier-2e/dossier-work/d-ownership/owner_year.csv"
APPEAL = "dossier-2e/dossier-work/d-ownership/appeal_reductions.csv"
LOBBY = "attribution/captures/lob-clients-full.csv"

SHA_PIN = {
    DONORS: "2cf8030f978cffef5a18722bf96716dcb16d3f552257b6d895733378c04a9645",
    E1: "e1269fca90cfa4f42d09b5c0c59dedc0f70503ee74e48cb6cf95473c731348af",
    OWNERS: "ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392",
    APPEAL: "525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691",
    LOBBY: "af82e50042039afd9f377c12c7c7d61eb6283167e792d3563854a56b9ddadb0e",
}
ROWS_PIN = {DONORS: 187, E1: 457565, OWNERS: 407797, APPEAL: 405582, LOBBY: 22467}
CO_RE = re.compile(r"C\s*/\s*O", re.IGNORECASE)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def norm(value):
    return " ".join(re.sub(r"[^A-Z0-9]+", " ", str(value or "").upper()).split())


def money(value):
    return f"{value:.2f}"


def read_csv(rel):
    with open(os.path.join(ROOT, rel), newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def verify_inputs():
    for rel, pinned in SHA_PIN.items():
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            raise SystemExit("INPUT-MISSING-STOP: " + rel)
        actual = sha256(path)
        if actual != pinned:
            raise SystemExit("SHA-MISMATCH-STOP: " + rel + " " + actual)
        n = len(read_csv(rel))
        if n != ROWS_PIN[rel]:
            raise SystemExit("ROW-COUNT-STOP: " + rel + " " + str(n))
    return {rel: sha256(os.path.join(ROOT, rel)) for rel in SHA_PIN}


def co_tail(value):
    m = CO_RE.search(str(value or ""))
    return norm(str(value)[m.end():]) if m else ""


def e1_composite(row, field, city, state, zipcode):
    return " ".join(str(row[k]).strip() for k in (field, city, state, zipcode))


def build():
    input_shas = verify_inputs()
    os.makedirs(OUT, exist_ok=True)

    donors = read_csv(DONORS)
    e1_rows = read_csv(E1)
    owner_rows = read_csv(OWNERS)
    appeal_rows = read_csv(APPEAL)
    lobby_rows = read_csv(LOBBY)

    donation_sum = defaultdict(Decimal)
    donation_n = defaultdict(int)
    for row in donors:
        key = row["donor_name_verbatim"]
        donation_sum[key] += Decimal(row["amount"].replace("$", "").replace(",", ""))
        donation_n[key] += 1

    owner_pins = defaultdict(set)
    pins_by_owner_key = defaultdict(set)
    owner_strings_by_pin = defaultdict(set)
    for row in owner_rows:
        name = row["owner_name"]
        if not name or row["owner_name_status"] == "BLANK":
            continue
        owner_pins[name].add(row["pin10"])
        pins_by_owner_key[norm(name)].add(row["pin10"])
        owner_strings_by_pin[row["pin10"]].add(name)

    cert_dollars_by_pin = defaultdict(Decimal)
    cert_events_by_pin = defaultdict(int)
    cert_keys = set()
    for row in appeal_rows:
        if row["stage"] != "CERTIFIED":
            continue
        key = (row["pin10"], row["year"], row["source"])
        if key in cert_keys:
            raise SystemExit("DUPLICATE-CERTIFIED-STOP: " + repr(key))
        cert_keys.add(key)
        cert_dollars_by_pin[row["pin10"]] += Decimal(row["reduction_dollars"] or "0")
        cert_events_by_pin[row["pin10"]] += 1

    def owner_totals(owner_string):
        pins = owner_pins[owner_string]
        return (len(pins), sum((cert_dollars_by_pin[p] for p in pins), Decimal(0)),
                sum(cert_events_by_pin[p] for p in pins), ";".join(sorted(pins)))

    e1_address = defaultdict(set)
    e1_co = defaultdict(set)
    for row in e1_rows:
        variants = (
            ("mail_address_full", "mail_address_city_name", "mail_address_state", "mail_address_zipcode_1"),
            ("owner_address_full", "owner_address_city_name", "owner_address_state", "owner_address_zipcode_1"),
        )
        for field, city, state, zipcode in variants:
            composite = e1_composite(row, field, city, state, zipcode)
            e1_address[norm(composite)].add((composite, row["pin10"], field + "+city+state+zip"))
            if CO_RE.search(row[field]):
                e1_co[co_tail(row[field])].add((row[field], row["pin10"]))

    lobby_name = defaultdict(set)
    lobby_co = defaultdict(set)
    lobby_co_rows = 0
    for row in lobby_rows:
        composite = " ".join(str(row[k]).strip() for k in
                             ("address_1", "address_2", "city", "state", "zip"))
        lobby_name[norm(row["name"])].add((row["name"], row["client_id"], row["year"], composite))
        if any(CO_RE.search(str(row[k])) for k in ("name", "address_1", "address_2")):
            lobby_co_rows += 1
            for field in ("name", "address_1", "address_2"):
                if CO_RE.search(str(row[field])):
                    lobby_co[co_tail(row[field])].add((row[field], row["client_id"]))

    owner_name_co = defaultdict(set)
    for name in owner_pins:
        if CO_RE.search(name):
            owner_name_co[co_tail(name)].add(name)

    detail_header = [
        "donor_name_verbatim", "match_rule", "match_target", "donor_field_verbatim",
        "donor_field_value_verbatim", "matched_source_file", "matched_source_field",
        "matched_source_value_verbatim", "matched_owner_string_verbatim", "owner_string_status",
        "matched_pin10_count", "address_pin10_count", "owner_certified_reduction_dollars",
        "owner_certified_events_n", "evidence_pin10_list", "donor_donation_sum_dollars",
        "donor_contribution_rows_n",
    ]
    detail = []
    seen_detail = set()
    incidence = defaultdict(set)
    rules_by_donor = defaultdict(set)
    owner_match_donors = set()
    lobby_match_donors = set()

    def add_detail(rule, target, donor, field, value, source_file, source_field,
                   source_value, owner_string, owner_status, pin_count, address_pin_count,
                   owner_dollars, owner_events, evidence_pins):
        row = [
            donor, rule, target, field, value, source_file, source_field,
            source_value, owner_string, owner_status, "" if pin_count is None else pin_count,
            "" if address_pin_count is None else address_pin_count,
            "" if owner_dollars is None else money(owner_dollars),
            "" if owner_events is None else owner_events, evidence_pins,
            money(donation_sum[donor]), donation_n[donor],
        ]
        key = tuple(row)
        if key not in seen_detail:
            seen_detail.add(key)
            detail.append(row)
        incidence[rule].add((donor, value, source_value))
        rules_by_donor[donor].add(rule)
        if target == "OWNER-UNIVERSE":
            owner_match_donors.add(donor)
        else:
            lobby_match_donors.add(donor)

    for row in donors:
        donor = row["donor_name_verbatim"]

        key = norm(row["donor_name_verbatim"])
        for owner_string in sorted((name for name in owner_pins if norm(name) == key)):
            pin_count, dollars, events, pins = owner_totals(owner_string)
            add_detail("R1", "OWNER-UNIVERSE", donor, "donor_name_verbatim",
                       row["donor_name_verbatim"], OWNERS, "owner_name", owner_string,
                       owner_string, "MATCHED", pin_count, None, dollars, events, pins)

        key = norm(row["donor_address_verbatim"])
        for composite, pin10, source_field in sorted(e1_address.get(key, ())):
            address_pins = sorted({p for c, p, f in e1_address[key] if c == composite})
            for owner_string in sorted({name for p in address_pins
                                        for name in owner_strings_by_pin[p]}):
                pin_count, dollars, events, pins = owner_totals(owner_string)
                add_detail("R2", "OWNER-UNIVERSE", donor, "donor_address_verbatim",
                           row["donor_address_verbatim"], E1, source_field, composite,
                           owner_string, "MATCHED", pin_count, len(address_pins),
                           dollars, events, ";".join(address_pins))

        key = norm(row["employer_verbatim"])
        if key:
            for name, client_id, year, address in sorted(lobby_name.get(key, ())):
                add_detail("R3", "LOBBYIST-CLIENT", donor, "employer_verbatim",
                           row["employer_verbatim"], LOBBY, "name+" + client_id + "@" + year,
                           name + " | " + address, "", "NOT-APPLICABLE-LOBBY-CLIENT",
                           None, None, None, None, "")

        for field in ("donor_name_verbatim", "donor_address_verbatim", "employer_verbatim"):
            value = row[field]
            if not CO_RE.search(value):
                continue
            tail = co_tail(value)
            if not tail:
                continue
            for owner_tail in sorted(k for k in owner_name_co if k and (tail in k or k in tail)):
                for owner_string in sorted(owner_name_co[owner_tail]):
                    pin_count, dollars, events, pins = owner_totals(owner_string)
                    add_detail("R4", "OWNER-UNIVERSE", donor, field, value,
                               OWNERS, "owner_name", owner_string, owner_string,
                               "MATCHED", pin_count, None, dollars, events, pins)
            for owner_tail in sorted(k for k in e1_co if k and (tail in k or k in tail)):
                for source_value, pin10 in sorted(e1_co[owner_tail]):
                    add_detail("R4", "OWNER-UNIVERSE", donor, field, value,
                               E1, "mail_address_full/owner_address_full", source_value,
                               "", "NO-OWNER-STRING-IN-GATED-OWNER-YEAR", None, None,
                               None, None, pin10)
            for lobby_tail in sorted(k for k in lobby_co if k and (tail in k or k in tail)):
                for source_value, client_id in sorted(lobby_co[lobby_tail]):
                    add_detail("R4", "LOBBYIST-CLIENT", donor, field, value,
                               LOBBY, "name/address_1/address_2", source_value + " | " + client_id,
                               "", "NOT-APPLICABLE-LOBBY-CLIENT", None, None, None, None, "")

    census_header = ["axis", "cell", "rule", "target", "n", "denominator", "share", "source"]
    census = []

    def census_row(axis, cell, rule, target, n, denominator="", source=""):
        share = money(Decimal(n) / Decimal(denominator)) if denominator else ""
        census.append([axis, cell, rule, target, n, denominator, share, source])

    total_donors = len({r["donor_name_verbatim"] for r in donors})
    cells = {
        "OWNER-ONLY": len(owner_match_donors - lobby_match_donors),
        "LOBBYIST-CLIENT-ONLY": len(lobby_match_donors - owner_match_donors),
        "BOTH": len(owner_match_donors & lobby_match_donors),
        "NEITHER": len(set(r["donor_name_verbatim"] for r in donors)
                       - owner_match_donors - lobby_match_donors),
    }
    for cell in ("OWNER-ONLY", "LOBBYIST-CLIENT-ONLY", "BOTH", "NEITHER"):
        census_row("MATCH-CLASS", cell, "", "", cells[cell], total_donors, "e20-match-census.csv")
    census_row("MATCH-CLASS", "TOTAL", "", "", sum(cells.values()), total_donors, "e20-match-census.csv")

    for rule, target in (("R1", "OWNER-UNIVERSE"), ("R2", "OWNER-UNIVERSE"),
                         ("R3", "LOBBYIST-CLIENT"), ("R4", "OWNER-UNIVERSE+LOBBYIST-CLIENT")):
        donors_hit = len({r[0] for r in detail if r[1] == rule})
        census_row("MATCH-RULE-DONORS", "DISTINCT-DONORS", rule, target,
                   donors_hit, total_donors, "e20-matched-detail.csv")
        census_row("MATCH-RULE-INCIDENCES", "DISTINCT-DONOR-SOURCE-PAIRS", rule, target,
                   len(incidence[rule]), "", "e20-matched-detail.csv")
        census_row("DETAIL-ROWS", "ROWS", rule, target,
                   sum(1 for r in detail if r[1] == rule), "", "e20-matched-detail.csv")

    e1_co_lines = sum(1 for line in open(os.path.join(ROOT, E1), encoding="utf-8-sig")
                      if CO_RE.search(line))
    donor_co_fields = sum(1 for r in donors for f in ("donor_name_verbatim",
                          "donor_address_verbatim", "employer_verbatim") if CO_RE.search(r[f]))
    for cell, n, source in (
        ("DONOR-ROWS", len(donors), DONORS),
        ("DISTINCT-DONORS", total_donors, DONORS),
        ("DONOR-C/O-FIELDS", donor_co_fields, DONORS),
        ("E1-MAILING-ROWS", len(e1_rows), E1),
        ("E1-C/O-LINES", e1_co_lines, E1),
        ("OWNER-YEAR-ROWS", len(owner_rows), OWNERS),
        ("DISTINCT-OWNER-STRINGS", len(owner_pins), OWNERS),
        ("APPEAL-ROWS", len(appeal_rows), APPEAL),
        ("APPEAL-CERTIFIED-ROWS", len(cert_keys), APPEAL),
        ("LOBBY-CLIENT-ROWS", len(lobby_rows), LOBBY),
        ("LOBBY-C/O-ROWS", lobby_co_rows, LOBBY),
        ("MATCHED-DETAIL-ROWS", len(detail), "e20-matched-detail.csv"),
    ):
        census_row("INPUT-CENSUS", cell, "", "", n, "", source)

    for cell, n, source in (
        ("RECIPIENT-LAWSON-FLAGGED-ROWS", 85, "attribution/analysis/lawson-record/close-lawson-record.md"),
        ("LAWSON-SPELLING-VARIANTS", 5, "attribution/analysis/lawson-record/close-lawson-record.md"),
        ("GIFT-WITHIN-90", 3586, "attribution/analysis/lawson-record/close-lawson-record.md"),
        ("GIFT-WITHIN-365", 13218, "attribution/analysis/lawson-record/close-lawson-record.md"),
    ):
        census_row("LAWSON-CITE", cell, "", "", n, "", source)

    def write_csv(name, header, rows):
        path = os.path.join(OUT, name)
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(header)
            writer.writerows(rows)
        return path

    census_path = write_csv("e20-match-census.csv", census_header, census)
    detail_path = write_csv("e20-matched-detail.csv", detail_header, detail)

    manifest_header = ["slice_id", "scope", "dataset_id", "endpoint", "query_template",
                       "fields", "chunk_count", "captured_at", "file", "sha256", "row_count"]
    if not os.path.isfile(MANIFEST):
        with open(MANIFEST, "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerow(manifest_header)
    with open(MANIFEST, newline="", encoding="utf-8") as f:
        existing = list(csv.DictReader(f))
    manifest_row = [
        "E20-BRIDGE", "ANALYSIS", "ATTR-ANA-E20", "", "",
        "axis;cell;rule;target;n;denominator;share;source", 1, "2026-11-25",
        os.path.relpath(census_path, ROOT), sha256(census_path), len(census),
    ]
    found = [i for i, r in enumerate(existing) if r["slice_id"] == "E20-BRIDGE"]
    if not found:
        with open(MANIFEST, "a", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerow(manifest_row)
    elif any([existing[i][k] for k in manifest_header] != [str(v) for v in manifest_row]
             for i in found):
        if len(found) != 1:
            raise SystemExit("MANIFEST-DUPLICATE-STOP: E20-BRIDGE")
        existing[found[0]] = dict(zip(manifest_header, (str(v) for v in manifest_row)))
        with open(MANIFEST, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=manifest_header, lineterminator="\n")
            writer.writeheader()
            writer.writerows(existing)

    return {
        "input_shas": input_shas,
        "cells": cells,
        "rule_donors": {r: len({d[0] for d in detail if d[1] == r}) for r in ("R1", "R2", "R3", "R4")},
        "rule_incidences": {r: len(incidence[r]) for r in ("R1", "R2", "R3", "R4")},
        "rule_detail_rows": {r: sum(1 for d in detail if d[1] == r) for r in ("R1", "R2", "R3", "R4")},
        "detail_rows": len(detail),
        "census_rows": len(census),
        "donation_sum_all": money(sum(donation_sum.values(), Decimal(0))),
        "e1_co_lines": e1_co_lines,
        "lobby_co_rows": lobby_co_rows,
        "donor_co_fields": donor_co_fields,
        "output_shas": {
            "e20-match-census.csv": sha256(census_path),
            "e20-matched-detail.csv": sha256(detail_path),
            "build_owner_donor_bridge.py": sha256(__file__),
            "attribution/analysis/wave-manifest.csv": sha256(MANIFEST),
        },
    }


if __name__ == "__main__":
    stats = build()
    for key in ("cells", "rule_donors", "rule_incidences", "rule_detail_rows",
                "detail_rows", "census_rows", "donation_sum_all", "e1_co_lines",
                "lobby_co_rows", "donor_co_fields", "output_shas"):
        print(key, stats[key])
