import csv
import hashlib
import os
import re
import statistics
from collections import defaultdict
from decimal import Decimal

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "attribution", "analysis", "machine-scorecard")
MANIFEST = os.path.join(ROOT, "attribution", "analysis", "wave-manifest.csv")
LAWSON = os.path.join(ROOT, "attribution", "analysis", "lawson-record")

RED = "dossier-2e/dossier-work/d-ownership/appeal_reductions.csv"
OY = "dossier-2e/dossier-work/d-ownership/owner_year.csv"
PBO = "attribution/behavior/practitioner_by_owner.csv"
CM = "attribution/analysis/cluster-portfolio/pin10_cluster_map.csv"
PIP = "attribution/analysis/portfolio-geography/pip_audit.csv"
ROLL = "attribution/analysis/portfolio-geography/precinct_rollup.csv"
GIFT_FLAGS = "attribution/analysis/lawson-record/gift_window_flags.csv"
GIFT_SUMMARY = "attribution/analysis/lawson-record/lawson_gift_summary.csv"

SHA_PIN = {
    RED: "525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691",
    OY: "ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392",
    PBO: "51239c051109b96079b772bea29b9b7b95b59281dd14ad8ea7def72a8ae2a180",
    CM: "e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce",
    PIP: "0cddeea38ef22e5df8d20e40fb8585691c41b4504fc45a8b0673d7f61831d9ae",
    ROLL: "6e3e0c235a7479a1ee69d671cf6fbc11e35a8e58a06e13703c8c9449cd1e480c",
    GIFT_FLAGS: "756c07623edd03625984429d5b8393b585c7389e88337f96477483ce1575e8bc",
    GIFT_SUMMARY: "37a71e6e522bcece2037e604abdc5a58e0a96bd2d290ea28e4883d7dd33dd697",
}
ROW_PIN = {RED: 405582, OY: 407797, PBO: 96901, CM: 5133, PIP: 4042, ROLL: 1291,
           GIFT_FLAGS: 13218, GIFT_SUMMARY: 24}

A0_HEAD = "19233d9636963fe1e45d4727a7c8cc09989dccdc"
A0_STATUS = """?? $COMMANDCODE_SCRATCHPAD/
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ANA-E21.log
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-D2EXTRACT.log
?? logs/CAP-D2EXTRACTb.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/CAP-PORTGEOb.log
?? logs/CAP-PORTGEOd.log
?? logs/CAP-PORTGEOe.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log"""

TRUST_RE = re.compile(r"\bTRUST\b|\bTRUSTS\b|\bTRUSTEE\b")
LLC_RE = re.compile(r"\bLLC\b|\bLLC\.|\bL\.L\.C\.?\b|\bL L C\b")
INDIVIDUAL_RE = re.compile(r"^[A-Z][A-Z'\-]*(?: [A-Z][A-Z'\-]*){1,3}$")
ENTITY_MARKERS = set("""
TRUST TRUSTS TRUSTEE LLC INC INCORPORATED CORP CORPORATION CO COMPANY LTD LP LLP
PARTNER PARTNERS PARTNERSHIPS ASSN ASSOCIATION ASSOCIATES FOUNDATION AUTHORITY AUTH
DEPT DEPARTMENT CITY CHICAGO COUNTY STATE UNITED USA U S BANK BK SAVINGS MORTGAGE
REALTY PROPERTIES PROPERTY HOLDINGS HOLDING ENTERPRISES ENTERPRISE DEVELOPMENT DEV
GROUP MANAGEMENT MGMT SERVICES SERVICE INVESTMENTS INVESTMENT FUNDS FUND CAPITAL
VENTURES VENTURE EXEMPT TAXPAYER TAX PAYER CURRENT OWNER UNIT LAND TITLE TRADING
SYSTEMS CENTER CENTRE CLUB HOSPITAL HEALTH UNIVERSITY COLLEGE SCHOOL CHURCH
INSURANCE UNION AGENCY OFFICE BOARD COMMISSION PARK PARKING STORES STORE MARKET
HOTEL RESTAURANT TRUSTCO
""".split())
FORMS = ("trust", "LLC-family", "individual", "other")
FORM_COLS = ("form_trust_events", "form_LLC_family_events",
             "form_individual_events", "form_other_events")
N_A_GATED = "N/A-GATED"
GIFT_BASIS = "GATED-NO-PRACTITIONER-MATCH-TABLE"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def dec(value):
    return Decimal(value) if value not in ("", None) else Decimal(0)


def money(value):
    return f"{value:.2f}"


def read_rows(rel):
    with open(os.path.join(ROOT, rel), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def verify_inputs():
    actual = {}
    for rel, pinned in SHA_PIN.items():
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            raise SystemExit("INPUT-MISSING-STOP: " + rel)
        actual[rel] = sha256(path)
        if actual[rel] != pinned:
            raise SystemExit("SHA-MISMATCH-STOP: " + rel + " " + actual[rel])
        n = sum(1 for _ in read_rows(rel))
        if n != ROW_PIN[rel]:
            raise SystemExit("ROW-COUNT-STOP: " + rel + " " + str(n))
    for name in os.listdir(LAWSON):
        if "practitioner" in name.lower() and "match" in name.lower():
            raise SystemExit("GATED-MATCH-TABLE-PRESENT-REVIEW-STOP: " + name)
    return actual


def classify(owner_name):
    if TRUST_RE.search(owner_name):
        return "trust"
    if LLC_RE.search(owner_name):
        return "LLC-family"
    if INDIVIDUAL_RE.fullmatch(owner_name) and not (set(owner_name.split()) & ENTITY_MARKERS):
        return "individual"
    return "other"


def load_events():
    events = {}
    for row in read_rows(RED):
        if row["stage"] != "CERTIFIED":
            continue
        key = (row["pin10"], row["year"], row["source"])
        if key in events:
            raise SystemExit("DUPLICATE-CERTIFIED-STOP: " + repr(key))
        mailed = dec(row["mailed_value_sum"])
        certified = dec(row["certified_value_sum"])
        events[key] = {
            "dollars": dec(row["reduction_dollars"]),
            "outcome": "WIN" if certified < mailed else ("FLAT" if certified == mailed else "LOSS"),
            "pin": row["pin10"],
            "year": row["year"],
        }
    return events


def load_owners():
    owners = defaultdict(set)
    for row in read_rows(OY):
        if row["owner_name_status"] == "BLANK" or not row["owner_name"]:
            continue
        owners[(row["pin10"], row["year"])].add(row["owner_name"])
    return owners


def load_practitioners():
    by_owner = defaultdict(set)
    for row in read_rows(PBO):
        by_owner[row["owner_name"]].add(row["practitioner_key"])
    return by_owner


def load_geography():
    pin_cluster = {}
    for row in read_rows(CM):
        pin_cluster[row["pin10"]] = row["cluster_id"]
    cluster_precinct = {}
    for row in read_rows(PIP):
        if not row["precinct_id"]:
            continue
        prior = cluster_precinct.setdefault(row["cluster_id"], row["precinct_id"])
        if prior != row["precinct_id"]:
            raise SystemExit("AMBIGUOUS-CLUSTER-PRECINCT-STOP: " + row["cluster_id"])
    ward44 = {}
    for row in read_rows(ROLL):
        if row["in_ward44"] == "TRUE":
            ward44[row["precinct_id"]] = row
    pin_precinct = {pin: cluster_precinct.get(cluster, "")
                    for pin, cluster in pin_cluster.items()}
    return pin_precinct, ward44


def stats_for(values, outcomes, forms, pins, precincts, events):
    counts = {k: outcomes.get(k, 0) for k in ("WIN", "FLAT", "LOSS")}
    total = sum(values, Decimal(0))
    return {
        "pins": len(pins), "pins_n": len(pins),
        "precincts": len(precincts), "precincts_n": len(precincts),
        "events": events, "events_n": events,
        "counts": counts, "sum": total,
        "mean": (total / len(values)) if values else Decimal(0),
        "median": statistics.median(values) if values else Decimal(0),
        "values": values, "forms": forms,
    }


def write_csv(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return path


def upsert_manifest(path, row_count):
    header = ["slice_id", "scope", "dataset_id", "endpoint", "query_template",
              "fields", "chunk_count", "captured_at", "file", "sha256", "row_count"]
    if not os.path.isfile(MANIFEST):
        write_manifest(header, [])
    with open(MANIFEST, newline="", encoding="utf-8") as f:
        existing = list(csv.reader(f))
    rows = existing[1:]
    slice_id = "E21-SCORECARD"
    rel = os.path.relpath(path, ROOT)
    replacement = [slice_id, "ANALYSIS", "ATTR-ANA-E21", "", "",
                   ";".join(["practitioner_key", "pins", "precincts", "appeal_events",
                             "win", "flat", "loss", "certified_reduction_dollars_mean",
                             "certified_reduction_dollars_median", "client_form_mix",
                             "gift_window_donation_count"]),
                   1, "2026-11-25", rel, sha256(path), row_count]
    found = False
    for i, row in enumerate(rows):
        if row and row[0] == slice_id:
            rows[i] = replacement
            found = True
    if not found:
        rows.append(replacement)
    write_manifest(header, rows)


def write_manifest(header, rows):
    with open(MANIFEST, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def grad_row(universe, form, subset, owners_func):
    vals = [e["dollars"] for e in subset.values()]
    n = len(vals)
    counts = {k: sum(1 for e in subset.values() if e["outcome"] == k)
              for k in ("WIN", "FLAT", "LOSS")}
    distinct_owners = set()
    for key in subset:
        distinct_owners.update(owners_func(key))
    return [universe, form, n, n,
            money(sum(vals) / n) if n else "EMPTY", n,
            money(statistics.median(vals)) if n else "EMPTY", n,
            money(sum(vals, Decimal(0))) if n else "0", n,
            counts["WIN"], counts["WIN"], counts["FLAT"], counts["FLAT"],
            counts["LOSS"], counts["LOSS"], sum(counts.values()), n,
            len(distinct_owners), len(distinct_owners)]


def build():
    input_shas = verify_inputs()
    os.makedirs(OUT, exist_ok=True)
    events = load_events()
    owners = load_owners()
    by_owner = load_practitioners()
    pin_precinct, ward44 = load_geography()

    event_owners = {key: owners.get((key[0], key[1]), set()) for key in events}
    linked_events = sum(1 for key in events if event_owners[key])
    mapped_events = sum(1 for key in events if pin_precinct.get(events[key]["pin"]))

    pract = defaultdict(lambda: {"values": [], "outcomes": defaultdict(int),
                                 "forms": defaultdict(set), "pins": set(),
                                 "precincts": set(), "events": 0})
    all_form_events = defaultdict(dict)
    linked_form_events = defaultdict(dict)
    precinct_events = defaultdict(dict)
    precinct_pins = defaultdict(lambda: defaultdict(set))

    for key in sorted(events):
        ev = events[key]
        event_forms = {classify(o) for o in event_owners[key]}
        for form in event_forms:
            all_form_events[form][key] = ev
        precinct = pin_precinct.get(ev["pin"], "")
        if precinct:
            precinct_events[precinct][key] = ev["dollars"]
        for owner in event_owners[key]:
            for practitioner in by_owner.get(owner, ()):
                p = pract[practitioner]
                p["values"].append(ev["dollars"])
                p["outcomes"][ev["outcome"]] += 1
                p["forms"][key].add(classify(owner))
                p["pins"].add(ev["pin"])
                p["events"] += 1
                if precinct:
                    p["precincts"].add(precinct)
                    precinct_pins[precinct][practitioner].add(ev["pin"])
                    linked_form_events[classify(owner)][key] = ev

    ordered = sorted(pract.items(),
                     key=lambda kv: (-sum(kv[1]["values"], Decimal(0)), kv[0]))
    stats = {k: stats_for(v["values"], v["outcomes"],
                          {f: sum(1 for forms in v["forms"].values() if f in forms)
                           for f in FORMS},
                          v["pins"], v["precincts"], v["events"])
             for k, v in ordered}

    score_header = [
        "row_class", "rank_by_dollars", "top10_by_dollars_rank", "practitioner_key",
        "pins", "pins_n", "precincts", "precincts_n", "appeal_events", "appeal_events_n",
        "win", "win_n", "flat", "flat_n", "loss", "loss_n",
        "certified_reduction_dollars_mean", "mean_n",
        "certified_reduction_dollars_median", "median_n",
        "certified_reduction_dollars_sum", "sum_n",
        *FORM_COLS, "gift_window_donation_count", "gift_window_basis",
    ]

    def score_row(row_class, rank, top10, key, s):
        form_counts = [s["forms"][f] for f in FORMS]
        return [row_class, rank, top10, key,
                s["pins"], s["pins_n"], s["precincts"], s["precincts_n"],
                s["events"], s["events_n"],
                s["counts"]["WIN"], s["counts"]["WIN"],
                s["counts"]["FLAT"], s["counts"]["FLAT"],
                s["counts"]["LOSS"], s["counts"]["LOSS"],
                money(s["mean"]), len(s["values"]),
                money(s["median"]), len(s["values"]),
                money(s["sum"]), len(s["values"]),
                *form_counts, N_A_GATED, GIFT_BASIS]

    score_rows = []
    for i, (key, s) in enumerate(((k, stats[k]) for k in stats), 1):
        score_rows.append(score_row("PRACTITIONER", i, i if i <= 10 else "", key, s))

    all_values = [d for k in stats for d in stats[k]["values"]]
    total_stats = stats_for(
        all_values,
        {o: sum(s["counts"][o] for s in stats.values()) for o in ("WIN", "FLAT", "LOSS")},
        {f: sum(stats[k]["forms"][f] for k in stats) for f in FORMS},
        set(), set(),
        sum(s["events"] for s in stats.values()),
    )
    all_pins = set()
    all_precincts = set()
    for key in stats:
        all_pins.update(pract[key]["pins"])
        all_precincts.update(pract[key]["precincts"])
    total_stats["pins"] = total_stats["pins_n"] = len(all_pins)
    total_stats["precincts"] = total_stats["precincts_n"] = len(all_precincts)
    score_rows.append(score_row("TOTALS", "", "", "TOTALS", total_stats))
    for i, (key, s) in enumerate(((k, stats[k]) for k in list(stats)[:10]), 1):
        score_rows.append(score_row("TOP10_BY_DOLLARS", "", i, key, s))
    score_path = write_csv("e21-scorecard.csv", score_header, score_rows)

    grad_header = ["universe", "client_form", "appeal_events", "appeal_events_n",
                   "certified_reduction_dollars_mean", "mean_n",
                   "certified_reduction_dollars_median", "median_n",
                   "certified_reduction_dollars_sum", "sum_n",
                   "win", "win_n", "flat", "flat_n", "loss", "loss_n",
                   "outcome_classified", "outcome_classified_n",
                   "distinct_owner_strings", "distinct_owner_strings_n"]
    grad_rows = []
    for form in FORMS:
        grad_rows.append(grad_row("ALL_EVENTS", form, all_form_events[form],
                                  lambda key: {o for o in event_owners[key]
                                               if classify(o) == form}))
    for form in FORMS:
        grad_rows.append(grad_row("PRACTITIONER_LINKED", form, linked_form_events[form],
                                  lambda key: {o for o in event_owners[key]
                                               if classify(o) == form}))
    grad_path = write_csv("e21-client-form-gradient.csv", grad_header, grad_rows)

    cross_header = ["precinct_id", "in_ward44", "data_status", "rollup_pin10_count",
                    "rollup_cluster_count", "precinct_reduction_dollars",
                    "precinct_appeal_events", "precinct_distinct_pins",
                    "top3_practitioner_1", "top3_pins_1",
                    "top3_practitioner_2", "top3_pins_2",
                    "top3_practitioner_3", "top3_pins_3"]
    cross_rows = []
    for precinct in sorted(ward44):
        roll = ward44[precinct]
        amounts = precinct_events.get(precinct, {})
        ranking = sorted(precinct_pins.get(precinct, {}).items(),
                         key=lambda kv: (-len(kv[1]), kv[0]))[:3]
        row = [precinct, roll["in_ward44"], roll["data_status"],
               roll["pin10_count"], roll["cluster_count"],
               money(sum(amounts.values(), Decimal(0))), len(amounts),
               len({key[0] for key in amounts}),
               ]
        for i in range(3):
            if i < len(ranking):
                row += [ranking[i][0], len(ranking[i][1])]
            else:
                row += ["", 0]
        cross_rows.append(row)
    cross_path = write_csv("e21-precinct-crosscut.csv", cross_header, cross_rows)

    upsert_manifest(score_path, len(score_rows))
    outputs = [score_path, grad_path, cross_path, MANIFEST]
    return {
        "input_shas": input_shas,
        "events": len(events), "linked_events": linked_events,
        "mapped_events": mapped_events,
        "practitioners": len(pract), "all_values": len(all_values),
        "total_dollars": sum(all_values, Decimal(0)),
        "outputs": {os.path.basename(p): (sha256(p), len(read_rows(os.path.relpath(p, ROOT))))
                    for p in outputs[:3]},
        "manifest_sha": sha256(MANIFEST),
        "ward44": len(ward44),
        "ward44_data": sum(1 for r in ward44.values() if r["data_status"] == "DATA"),
        "blank_keys": sum(1 for v in by_owner.values() for k in v if k == ""),
    }


if __name__ == "__main__":
    result = build()
    for name, (digest, nrows) in result["outputs"].items():
        print(name, digest, nrows)
    print("manifest", result["manifest_sha"])
    for key in ("events", "linked_events", "mapped_events", "practitioners",
                "all_values", "total_dollars", "ward44", "ward44_data", "blank_keys"):
        print(key, result[key])
