import csv
import hashlib
import os
import re
from collections import defaultdict
from datetime import datetime

ROOT = "/home/greenknight/ward44-model"
OUT = os.path.join(ROOT, "attribution/analysis/servicetogive")
V2 = os.path.join(ROOT, "attribution/captures/isbe-d2-receipts-v2/text")
FROZEN38699 = os.path.join(ROOT, "attribution/captures/isbe-d2-text")
DOSSIER = os.path.join(ROOT, "dossier-2e/dossier-work/a-census/work/txt")
BASELINE = os.path.join(FROZEN38699)

DONATION_RE = re.compile(r"^\s{4,}(\d{1,2}/\d{1,2}/\d{4})\s+\$([\d,]+)\.(\d\d)\s+\$([\d,]+)\.(\d\d)\s*$")
BAD_NAME = re.compile(r"\b(?:SCHEDULE|PART [0-9]|DATES?|AMOUNTS?|ITEMS?|REPORTING|CANDIDATE|IDENTIFICATION|FOR OFFICE|TOTAL|CONTINUED|PAGES?)\b", re.I)
ENTITY_SUFFIX = re.compile(r"\b(?:LLC|INC\.?|LP|LTD|CO)\b\s*$", re.I)
ADDRESSISH = re.compile(r"^\d+\s+[NSEW]\.?(?:\s|$)|^\d+\s+[^\n]*\b(?:AVE|ST|RD|BLVD|DR|CT|LN|PL|TER|PKWY)\b\.?(?:\s|$)|, IL\b|\bIL \d|CHICAGO,|SUITE\b|UNIT\b|APARTMENT\b|PO BOX|\b(AVE|ST|RD|BLVD|DR|CT|LN|PL|TER|PKWY)\b\.?($|\s)", re.I)
INDIV_RE = re.compile(r"^[A-Z][A-Za-z'\-]*,\s+[A-Z]")


def sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def norm(s):
    s = re.split(r"\s{2,}(?=(?:Employer|Occupation):)", s)[0]
    return re.sub(r"\s+", " ", re.sub(r"[^A-Za-z0-9 ]", "", s.upper())).strip()


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def write_csv(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def parse_text(path, committee):
    lines = open(path, encoding="utf-8", errors="replace").read().splitlines()
    rows = []
    in_part1 = False
    for idx, line in enumerate(lines, 1):
        if "PART 1: INDIVIDUAL CONTRIBUTIONS" in line:
            in_part1 = True
            continue
        if re.search(r"PART 2:|SCHEDULE B|SCHEDULE C", line):
            in_part1 = False
            continue
        if not in_part1:
            continue
        m = DONATION_RE.match(line)
        if not m:
            continue
        name_line = None
        for back in range(idx - 2, max(0, idx - 9), -1):
            candidate_line = lines[back]
            if not candidate_line or candidate_line[0].isspace():
                continue
            if BAD_NAME.search(candidate_line) or (ADDRESSISH.search(candidate_line) and not ENTITY_SUFFIX.search(candidate_line)):
                continue
            candidate = re.split(r"\s{2,}(?=(?:Employer|Occupation):)", candidate_line)[0].strip()
            if candidate and "$" not in candidate and len(candidate) < 100:
                name_line = candidate
                break
        if not name_line:
            continue
        amount = "$" + m.group(2) + "." + m.group(3)
        rows.append({
            "committee": committee,
            "name_verbatim": name_line,
            "donor_key": norm(name_line),
            "name_class": "INDIVIDUAL" if INDIV_RE.match(name_line) else "CORPORATE-ENTITY",
            "date": datetime.strptime(m.group(1), "%m/%d/%Y").date().isoformat(),
            "amount": amount,
            "file": os.path.relpath(path, os.path.join(ROOT, "attribution/captures")),
            "line": idx,
        })
    return rows


def parse_name_lines(path):
    lines = open(path, encoding="utf-8", errors="replace").read().splitlines()
    names = []
    in_part1 = False
    for idx, line in enumerate(lines, 1):
        if "PART 1: INDIVIDUAL CONTRIBUTIONS" in line:
            in_part1 = True
            continue
        if re.search(r"PART 2:|SCHEDULE B|SCHEDULE C", line):
            in_part1 = False
            continue
        if not in_part1 or not line or line[0].isspace():
            continue
        if BAD_NAME.search(line) or (ADDRESSISH.search(line) and not ENTITY_SUFFIX.search(line)):
            continue
        candidate = re.split(r"\s{2,}(?=(?:Employer|Occupation):)", line)[0].strip()
        if candidate and "$" not in candidate and len(candidate) < 100:
            names.append((norm(candidate), candidate, idx))
    return names


def canonical_files():
    files = sorted(os.path.join(V2, f) for f in os.listdir(V2) if f.endswith(".txt"))
    files += sorted(os.path.join(BASELINE, f) for f in os.listdir(BASELINE) if f.startswith("38699-") and f.endswith(".txt"))
    return sorted(files)


def service_rows(parcel_by_pin):
    rows = []
    e5 = read_csv(os.path.join(ROOT, "attribution/captures/e5-permits-ward44.csv"))
    for i, r in enumerate(e5, 2):
        for slot in (1, 2):
            name = r.get("contact_%d_name" % slot, "").strip()
            if not name:
                continue
            pin = re.split(r"[;,]", r.get("pin_list") or "")[0].strip()
            placement = parcel_by_pin.get(pin)
            ward = ("IN-WARD" if placement.startswith("44") else "OUT-OF-WARD") if placement else "NOT-DETERMINABLE"
            basis = ("parcels pin10=" + pin) if placement else ("no parcel match for pin " + (pin or "blank") + "; row ward=" + (r.get("ward") or "blank"))
            rows.append({
                "dataset": "e5-permits-ward44 slots1-2",
                "ref": "e5-permits-ward44.csv:%d" % i,
                "name": name,
                "date": (r.get("application_start_date") or r.get("issue_date") or "")[:10],
                "address": " ".join(x for x in (r.get("street_number"), r.get("street_direction"), r.get("street_name")) if x),
                "ward": ward,
                "basis": basis,
            })
    city = read_csv(os.path.join(ROOT, "attribution/analysis/targeted-clark/permits-contacts.csv"))
    for i, r in enumerate(city, 2):
        for slot in range(1, 16):
            name = r.get("contact_%d_name" % slot, "").strip()
            if name:
                rows.append({
                    "dataset": "permits-contacts citywide slots1-15 (bounded)",
                    "ref": "attribution/analysis/targeted-clark/permits-contacts.csv:%d slot%d" % (i, slot),
                    "name": name,
                    "date": (r.get("issue_date") or "")[:10],
                    "address": "citywide (no address in source row)",
                    "ward": "NOT-DETERMINABLE",
                    "basis": "citywide contact sweep; no pin field in source row",
                })
    e3 = read_csv(os.path.join(ROOT, "attribution/captures/e3-business-licenses-ward44.csv"))
    for i, r in enumerate(e3, 2):
        for field in ("legal_name", "doing_business_as_name"):
            name = (r.get(field) or "").strip()
            if not name:
                continue
            rows.append({
                "dataset": "e3-business-licenses " + field,
                "ref": "e3-business-licenses-ward44.csv:%d" % i,
                "name": name,
                "date": min([d for d in ((r.get("license_start_date") or "")[:10], (r.get("date_issued") or "")[:10]) if d], default=""),
                "address": (r.get("address") or "") + ", " + (r.get("city") or ""),
                "ward": "NOT-DETERMINABLE",
                "basis": "no pin in e3; row ward=" + (r.get("ward") or "blank"),
            })
    e6 = read_csv(os.path.join(ROOT, "attribution/captures/e6-redev-agreements.csv"))
    for i, r in enumerate(e6, 2):
        m = re.search(r"agreement with (.+?) to provide", r.get("title") or "", re.I)
        if not m:
            continue
        for name in re.split(r",\s+|\s+and\s+", m.group(1)):
            rows.append({
                "dataset": "e6-redev-agreements title developer",
                "ref": "e6-redev-agreements.csv:%d" % i,
                "name": name.strip(),
                "date": (r.get("introductionDate") or "")[:10],
                "address": (r.get("title") or "")[:180],
                "ward": "NOT-DETERMINABLE",
                "basis": "legislation title; no parcel ref",
            })
    for fn in ("e7-matters-filed.csv", "e7-matters-sponsored.csv"):
        e7 = read_csv(os.path.join(ROOT, "attribution/captures/" + fn))
        for i, r in enumerate(e7, 2):
            name = (r.get("filingSponsor") or "").strip()
            if not name:
                continue
            rows.append({
                "dataset": fn + " filingSponsor",
                "ref": "" + fn + ":%d" % i,
                "name": name,
                "date": (r.get("introductionDate") or "")[:10],
                "address": (r.get("title") or "")[:180],
                "ward": "NOT-DETERMINABLE",
                "basis": "legislation sponsor; no parcel ref",
            })
    return rows


def money(rows):
    cents = 0
    for r in rows:
        a = r["amount"].replace("$", "").replace(",", "")
        whole, frac = a.split(".")
        cents += int(whole) * 100 + int(frac)
    return "%.2f" % (cents / 100)


def baseline_class(key, baseline_keys, coverage):
    if key in baseline_keys:
        return "NOT-LAWSON-SPECIFIC"
    if coverage == 0:
        return "INSUFFICIENT-COVERAGE"
    return "LAWSON-SPECIFIC"


def main():
    files = canonical_files()
    donor_rows = []
    for path in files:
        donor_rows.extend(parse_text(path, "38699"))
    donor_rows.sort(key=lambda r: (r["file"], r["line"], r["donor_key"]))
    by_key = defaultdict(list)
    for r in donor_rows:
        by_key[r["donor_key"]].append(r)

    control_expected = {
        ("MANGAN JOHN", "2022-09-28", "$500.00"),
        ("MANGAN ROBERT", "2022-09-28", "$500.00"),
        ("MANGAN JOHN W", "2022-12-02", "$400.00"),
        ("MANGAN ROBERT", "2023-05-14", "$200.00"),
        ("MANGAN JOHN W", "2023-07-16", "$400.00"),
        ("MANGAN JOHN W", "2024-04-26", "$1,000.00"),
        ("MANGAN ROBERT", "2025-08-03", "$500.00"),
        ("MANGAN ROBERT", "2026-06-23", "$1,000.00"),
    }
    control_actual = {(r["donor_key"], r["date"], r["amount"]) for r in donor_rows if r["donor_key"].startswith("MANGAN ")}
    control_ok = control_actual == control_expected
    print("CONTROL_OK=%s expected=%d actual=%d missing=%s extra=%s" % (
        control_ok, len(control_expected), len(control_actual),
        sorted(control_expected - control_actual), sorted(control_actual - control_expected)))
    if not control_ok:
        with open(os.path.join(OUT, "control-stop.txt"), "w", encoding="utf-8") as fh:
            fh.write("CONTROL FAIL; NO NEW-LEAD OUTPUT\nmissing=%s\nextra=%s\n" % (
                sorted(control_expected - control_actual), sorted(control_actual - control_expected)))
        return

    baseline_rows = []
    for fn in sorted(os.listdir(BASELINE)):
        if fn.startswith("18257-") and fn.endswith(".txt"):
            baseline_rows.extend(parse_text(os.path.join(BASELINE, fn), "18257"))
    baseline_keys = {r["donor_key"] for r in baseline_rows}
    baseline_coverage = len(baseline_rows)
    print("BASELINE_ROWS=%d KEYS=%d" % (baseline_coverage, len(baseline_keys)))

    parcels = read_csv(os.path.join(ROOT, "tables/w44_parcels_stage8.csv"))
    parcel_by_pin = {}
    for r in parcels:
        pin = (r.get("pin10") or "").strip()
        if pin and pin not in parcel_by_pin:
            parcel_by_pin[pin] = (r.get("ward_precinct") or "").strip()
    services = service_rows(parcel_by_pin)
    print("SERVICE_ROWS=%d" % len(services))

    donor_header = ["donor_key", "name_verbatim", "name_class", "date", "amount", "file", "line"]
    write_csv("donor-universe.csv", donor_header, [
        [r["donor_key"], r["name_verbatim"], r["name_class"], r["date"], r["amount"], r["file"], r["line"]]
        for r in donor_rows])

    name_only = {}
    for path in files:
        for key, verbatim, line in parse_name_lines(path):
            if key not in by_key and key not in name_only:
                name_only[key] = (verbatim, os.path.relpath(path, os.path.join(ROOT, "attribution/captures")), line)

    exact = defaultdict(list)
    for s in services:
        key = norm(s["name"])
        if key in by_key:
            exact[key].append(s)
    print("EXACT_KEYS=%d EXACT_HITS=%d" % (len(exact), sum(len(v) for v in exact.values())))
    print("EXACT_KEY_LIST=%s" % sorted(exact))

    cross = []
    candidate_keys = set(exact)
    for key in sorted(candidate_keys):
        drows = by_key[key]
        variants = sorted({r["name_verbatim"] for r in drows})
        dates = sorted(r["date"] for r in drows)
        amounts = [r["amount"] for r in drows]
        refs = ["%s:%d" % (r["file"], r["line"]) for r in drows]
        total = money(drows)
        for s in sorted(exact[key], key=lambda x: (x["dataset"], x["ref"], x["name"])):
            sd = s["date"]
            if not sd or not dates:
                outcome = "NO-DATE-ORDERING-POSSIBLE"
            elif min(dates) > sd:
                outcome = "DONATION-FOLLOWS-SERVICE"
            elif max(dates) < sd:
                outcome = "DONATION-PRECEDES-SERVICE"
            elif min(dates) == sd and max(dates) == sd:
                outcome = "INDETERMINATE"
            else:
                outcome = "INDETERMINATE"
            cross.append([
                key, " | ".join(variants), drows[0]["name_class"], "EXACT-NORMALIZED", "TWO-LEG", "YES",
                s["dataset"], s["ref"], s["name"], sd, s["address"], s["ward"], s["basis"],
                " | ".join(refs), " | ".join(dates), " | ".join(amounts), len(drows),
                total, outcome, baseline_class(key, baseline_keys, baseline_coverage), baseline_coverage,
            ])

    surname_index = defaultdict(set)
    for key in candidate_keys:
        parts = key.split()
        if len(parts) > 1:
            surname_index[parts[0]].add(key)
    unresolved = []
    for s in services:
        key = norm(s["name"])
        parts = key.split()
        if len(parts) < 2 or key in by_key:
            continue
        if parts[0] not in surname_index:
            continue
        for cand in sorted(surname_index[parts[0]]):
            if cand.split()[1] == parts[1]:
                continue
            unresolved.append([
                cand, " | ".join(sorted({r["name_verbatim"] for r in by_key[cand]})), by_key[cand][0]["name_class"],
                "SURNAME-LEVEL-UNRESOLVED", "UNRESOLVED-NAME", "NO",
                s["dataset"], s["ref"], s["name"], s["date"], s["address"], s["ward"], s["basis"],
                " | ".join("%s:%d" % (r["file"], r["line"]) for r in by_key[cand]),
                " | ".join(sorted(r["date"] for r in by_key[cand])),
                " | ".join(r["amount"] for r in by_key[cand]), len(by_key[cand]),
                money(by_key[cand]),
                "INDETERMINATE", baseline_class(cand, baseline_keys, baseline_coverage),
                baseline_coverage,
            ])
    print("UNRESOLVED_ROWS=%d" % len(unresolved))

    one_lead = []
    for s in services:
        key = norm(s["name"])
        if key not in name_only or key in by_key:
            continue
        verbatim, path, line = name_only[key]
        one_lead.append([
            key, verbatim, "INDIVIDUAL" if INDIV_RE.match(verbatim) else "CORPORATE-ENTITY",
            "ONE-LEAD-ONLY", "ONE-LEAD-ONLY", "N/A",
            s["dataset"], s["ref"], s["name"], s["date"], s["address"], s["ward"], s["basis"],
            "%s:%d" % (path, line), "", "", 0, "0.00", "NO-DATE-ORDERING-POSSIBLE",
            baseline_class(key, baseline_keys, baseline_coverage), baseline_coverage,
        ])
    print("ONE_LEAD_ROWS=%d" % len(one_lead))
    cross += unresolved + one_lead
    cross.sort(key=lambda r: (r[3], r[0], r[7]))

    header = [
        "donor_key", "donor_name_variants", "donor_name_class", "match_class", "lead_class", "first_name_agreement",
        "service_dataset", "service_row_ref", "service_name_verbatim", "service_date", "service_address",
        "out_of_ward_flag", "ward_flag_basis", "donation_row_refs", "donation_dates", "donation_amounts",
        "donation_count", "donation_total_usd", "outcome_class", "baseline_class", "baseline_coverage_rows",
    ]
    write_csv("servicetogive-crosswalk.csv", header, cross)

    distinct_individual = len({r["donor_key"] for r in donor_rows if r["name_class"] == "INDIVIDUAL"})
    distinct_corporate = len({r["donor_key"] for r in donor_rows if r["name_class"] == "CORPORATE-ENTITY"})
    print("DONOR_ROWS=%d DISTINCT_INDIVIDUAL=%d DISTINCT_CORPORATE=%d CROSSWALK=%d ONE_LEAD=%d" % (
        len(donor_rows), distinct_individual, distinct_corporate, len(cross), len(one_lead)))
    dossier_shas = sorted(sha(os.path.join(DOSSIER, f)) for f in os.listdir(DOSSIER) if f.endswith(".txt"))
    canonical_shas = sorted(sha(f) for f in files)
    print("DOSSIER_DUPLICATE_SHA_IDENTICAL=%s" % (dossier_shas == canonical_shas))


if __name__ == "__main__":
    main()
