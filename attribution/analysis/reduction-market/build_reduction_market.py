import csv
import hashlib
import os
import re
import statistics
from collections import defaultdict
from decimal import Decimal

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "attribution", "analysis", "reduction-market")
MANIFEST = os.path.join(ROOT, "attribution", "analysis", "wave-manifest.csv")

GEO = "attribution/analysis/portfolio-geography/practitioner_geography.csv"
RED = "dossier-2e/dossier-work/d-ownership/appeal_reductions.csv"
OY = "dossier-2e/dossier-work/d-ownership/owner_year.csv"
PBO = "attribution/behavior/practitioner_by_owner.csv"

SHA_PIN = {
    RED: "525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691",
    OY: "ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392",
    PBO: "51239c051109b96079b772bea29b9b7b95b59281dd14ad8ea7def72a8ae2a180",
}

A0_HEAD = "e373ef16f48d117fabf2d9e5ab988436542dabfe"
A0_STATUS = """?? $COMMANDCODE_SCRATCHPAD/
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ANA-E16.log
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


def ratio(value):
    return f"{value:.8f}"


def verify_inputs():
    for rel, pinned in SHA_PIN.items():
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            raise SystemExit("INPUT-MISSING-STOP: " + rel)
        actual = sha256(path)
        if not actual.startswith(pinned[:8]) or actual[-4:] != pinned[-4:]:
            raise SystemExit("SHA-MISMATCH-STOP: " + rel + " " + actual)
    geo_path = os.path.join(ROOT, GEO)
    if not os.path.isfile(geo_path):
        raise SystemExit("INPUT-MISSING-STOP: " + GEO)
    with open(geo_path, newline="", encoding="utf-8") as f:
        geo_n = sum(1 for _ in csv.DictReader(f))
    if geo_n != 528:
        raise SystemExit("GEOGRAPHY-ROW-COUNT-STOP: " + str(geo_n))
    return {rel: sha256(os.path.join(ROOT, rel)) for rel in list(SHA_PIN) + [GEO]}


def load_events():
    events = {}
    with open(os.path.join(ROOT, RED), newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            key = (row["pin10"], row["year"], row["source"])
            if row["stage"] != "CERTIFIED":
                continue
            if key in events:
                raise SystemExit("DUPLICATE-CERTIFIED-STOP: " + repr(key))
            mailed = dec(row["mailed_value_sum"])
            certified = dec(row["certified_value_sum"])
            outcome = "WIN" if certified < mailed else ("FLAT" if certified == mailed else "LOSS")
            events[key] = {
                "dollars": dec(row["reduction_dollars"]),
                "outcome": outcome,
                "year": row["year"],
                "pin": row["pin10"],
            }
    return events


def load_owners():
    owners = defaultdict(set)
    owner_rows = 0
    with open(os.path.join(ROOT, OY), newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            owner_rows += 1
            if row["owner_name_status"] == "BLANK" or not row["owner_name"]:
                continue
            owners[(row["pin10"], row["year"])].add(row["owner_name"])
    return owners, owner_rows


def load_practitioners():
    by_owner = defaultdict(set)
    rows = 0
    with open(os.path.join(ROOT, PBO), newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows += 1
            by_owner[row["owner_name"]].add(row["practitioner_key"])
    return by_owner, rows


def classify(owner_name):
    if TRUST_RE.search(owner_name):
        return "trust"
    if LLC_RE.search(owner_name):
        return "LLC-family"
    if INDIVIDUAL_RE.fullmatch(owner_name) and not (set(owner_name.split()) & ENTITY_MARKERS):
        return "individual"
    return "other"


def write_csv(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return path


def build():
    input_shas = verify_inputs()
    os.makedirs(OUT, exist_ok=True)
    events = load_events()
    owners, owner_rows = load_owners()
    by_owner, pbo_rows = load_practitioners()

    event_owners = {}
    for key in events:
        event_owners[key] = owners.get((key[0], key[1]), set())
    linked_events = sum(1 for key in events if event_owners[key])

    pract = defaultdict(lambda: {"dollars": Decimal(0), "events": 0, "pins": set(),
                                 "pin_years": set(), "owners": set()})
    pairs = defaultdict(lambda: {"dollars": Decimal(0), "events": 0, "years": set(),
                                 "pins": set()})
    form_events = defaultdict(dict)

    for key, ev in events.items():
        event_forms = set()
        for owner in event_owners[key]:
            event_forms.add(classify(owner))
            for practitioner in by_owner.get(owner, ()):
                p = pract[practitioner]
                p["dollars"] += ev["dollars"]
                p["events"] += 1
                p["pins"].add(ev["pin"])
                p["pin_years"].add((ev["pin"], ev["year"]))
                p["owners"].add(owner)
                pair_key = (practitioner, owner)
                q = pairs[pair_key]
                q["dollars"] += ev["dollars"]
                q["events"] += 1
                q["years"].add(ev["year"])
                q["pins"].add(ev["pin"])
        for form in event_forms:
            form_events[form][key] = ev

    total_dollars = sum((p["dollars"] for p in pract.values()), Decimal(0))
    total_events = sum(p["events"] for p in pract.values())
    total_pins = sum(len(p["pins"]) for p in pract.values())
    ordered = sorted(pract.items(), key=lambda kv: (-kv[1]["dollars"], kv[0]))
    hhi = sum((p["dollars"] / total_dollars) ** 2 for p in pract.values()) if total_dollars else Decimal(0)

    def top_share(n, field):
        if field == "dollars":
            vals = [p["dollars"] for _, p in ordered[:n]]
            den = total_dollars
        else:
            vals = [len(p["pins"]) for _, p in ordered[:n]]
            den = Decimal(total_pins)
        return (sum(vals, Decimal(0)) / den) if den else Decimal(0)

    summary = {}
    for n in (1, 5, 10, 20):
        summary[f"top{n}_dollar_share"] = top_share(n, "dollars")
        summary[f"top{n}_pin_share"] = top_share(n, "pins")

    conc_header = [
        "rank", "practitioner_key", "certified_reduction_dollars", "certified_reduction_dollars_n",
        "distinct_pins", "distinct_pins_n", "distinct_pin_years", "distinct_pin_years_n",
        "appeal_events", "appeal_events_n", "distinct_owner_strings", "distinct_owner_strings_n",
        "dollar_share", "dollar_share_n", "hhi_dollar_share", "hhi_dollar_share_n",
        "hhi_dollar_share_x10000", "hhi_x10000_n",
        "sum_certified_dollars_all_practitioners", "sum_dollars_n",
        "sum_appeal_events_all_practitioners", "sum_events_n",
    ]
    for n in (1, 5, 10, 20):
        conc_header += [f"top{n}_dollar_share", f"top{n}_dollar_share_n",
                        f"top{n}_pin_share", f"top{n}_pin_share_n"]
    conc_rows = []
    for i, (key, p) in enumerate(ordered, 1):
        share = (p["dollars"] / total_dollars) if total_dollars else Decimal(0)
        row = [i, key, money(p["dollars"]), p["events"], len(p["pins"]), len(p["pins"]),
               len(p["pin_years"]), len(p["pin_years"]), p["events"], p["events"],
               len(p["owners"]), len(p["owners"]), ratio(share), total_events,
               ratio(hhi), len(pract), money(hhi * 10000), len(pract),
               money(total_dollars), total_events, total_events, total_events]
        for n in (1, 5, 10, 20):
            row += [ratio(summary[f"top{n}_dollar_share"]), min(n, len(ordered)),
                    ratio(summary[f"top{n}_pin_share"]), min(n, len(ordered))]
        conc_rows.append(row)
    conc_path = write_csv("e16-concentration.csv", conc_header, conc_rows)

    gradient_header = [
        "client_form", "appeal_events", "appeal_events_n",
        "certified_reduction_dollars_mean", "mean_n",
        "certified_reduction_dollars_median", "median_n",
        "certified_reduction_dollars_sum", "sum_n",
        "win", "win_n", "flat", "flat_n", "loss", "loss_n",
        "outcome_classified", "outcome_classified_n",
        "distinct_owner_strings", "distinct_owner_strings_n",
    ]
    gradient_rows = []
    for form in FORMS:
        subset = form_events[form]
        vals = [e["dollars"] for e in subset.values()]
        n = len(vals)
        outcome_counts = {k: sum(1 for e in subset.values() if e["outcome"] == k)
                          for k in ("WIN", "FLAT", "LOSS")}
        distinct_owners = set()
        for key in subset:
            distinct_owners.update(o for o in event_owners[key] if classify(o) == form)
        gradient_rows.append([
            form, n, n,
            money(sum(vals) / n) if n else "EMPTY", n,
            money(statistics.median(vals)) if n else "EMPTY", n,
            money(sum(vals, Decimal(0))) if n else "0", n,
            outcome_counts["WIN"], outcome_counts["WIN"],
            outcome_counts["FLAT"], outcome_counts["FLAT"],
            outcome_counts["LOSS"], outcome_counts["LOSS"],
            sum(outcome_counts.values()), n,
            len(distinct_owners), len(distinct_owners),
        ])
    grad_path = write_csv("e16-client-form-gradient.csv", gradient_header, gradient_rows)

    qualified = [(k, v) for k, v in pairs.items()
                 if len(v["years"]) >= 2 and len(v["pins"]) >= 2]
    qualified.sort(key=lambda kv: (-len(kv[1]["years"]), -len(kv[1]["pins"]),
                                   -kv[1]["events"], -kv[1]["dollars"], kv[0][0], kv[0][1]))
    repeat_header = [
        "rank", "practitioner_key", "owner_name", "distinct_years", "distinct_years_n",
        "distinct_pins", "distinct_pins_n", "appeal_events", "appeal_events_n",
        "certified_reduction_dollars", "certified_reduction_dollars_n",
        "first_year", "last_year",
    ]
    repeat_rows = []
    for i, ((practitioner, owner), q) in enumerate(qualified[:20], 1):
        repeat_rows.append([i, practitioner, owner, len(q["years"]), len(q["years"]),
                            len(q["pins"]), len(q["pins"]), q["events"], q["events"],
                            money(q["dollars"]), q["events"],
                            min(q["years"]), max(q["years"])])
    repeat_path = write_csv("e16-repeat-pairs.csv", repeat_header, repeat_rows)

    manifest_header = ["slice_id", "scope", "dataset_id", "endpoint", "query_template",
                       "fields", "chunk_count", "captured_at", "file", "sha256", "row_count"]
    if not os.path.isfile(MANIFEST):
        with open(MANIFEST, "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerow(manifest_header)
    with open(MANIFEST, newline="", encoding="utf-8") as f:
        existing = list(csv.DictReader(f))
    if not any(r["slice_id"] == "E16-REDUCT" for r in existing):
        with open(MANIFEST, "a", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerow([
                "E16-REDUCT", "ANALYSIS", "ATTR-ANA-E16", "", "",
                "practitioner_key;certified_reduction_dollars;distinct_pins;appeal_events;dollar_share;HHI",
                1, "2026-11-25", os.path.relpath(conc_path, ROOT), sha256(conc_path), len(conc_rows),
            ])

    output_shas = {os.path.basename(p): sha256(p) for p in (conc_path, grad_path, repeat_path)}
    stats = {
        "input_shas": input_shas,
        "events": len(events),
        "linked_events": linked_events,
        "owner_rows": owner_rows,
        "pbo_rows": pbo_rows,
        "distinct_owners_in_pbo": len(by_owner),
        "distinct_practitioner_keys_in_pbo": len({k for v in by_owner.values() for k in v}),
        "practitioners_with_events": len(pract),
        "total_dollars": total_dollars,
        "total_events": total_events,
        "hhi": hhi,
        "summary": summary,
        "qualified_pairs": len(qualified),
        "gradient": {form: (len(form_events[form]),
                            sum((e["dollars"] for e in form_events[form].values()), Decimal(0)))
                     for form in FORMS},
        "output_shas": output_shas,
        "output_rows": {"e16-concentration.csv": len(conc_rows),
                        "e16-client-form-gradient.csv": len(gradient_rows),
                        "e16-repeat-pairs.csv": len(repeat_rows)},
    }
    return stats


if __name__ == "__main__":
    s = build()
    for k, v in s["output_shas"].items():
        print(k, v, s["output_rows"][k])
    print("events", s["events"], "linked", s["linked_events"])
    print("practitioners", s["practitioners_with_events"], "qualified_pairs", s["qualified_pairs"])
    print("hhi", ratio(s["hhi"]))
