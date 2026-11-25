import csv
import hashlib
import os
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "attribution", "analysis", "enforcement-outcomes")
MANIFEST = os.path.join(ROOT, "attribution", "analysis", "wave-manifest.csv")

VIOL = "attribution/captures/e15-ordinance-violations-ward44.csv"
CHAR = "attribution/captures/e13-reschar-ward-universe.csv"
S311 = "verified/stage-5/R1-311.csv"
CROSS = "dossier-2e/slices/slice-b-parcel-addresses.csv"

SHA_PIN = {
    VIOL: "64f52de91802313910a5bc1c3d0a1730ff28c9969ff9b5a7ccbc21cba297da52",
    CHAR: "84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662",
    S311: "9911473fe183ef3453e340db02a3cfb1bbec7ae179971e50b1a77bdfb53c81c4",
    CROSS: "34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135",
}
ROWS_PIN = {VIOL: 8713, CHAR: 83588, S311: 29470, CROSS: 457565}

WINDOW_START = date(2024, 11, 23)
WINDOW_END = date(2026, 11, 22)
JOIN_BUCKETS = ("JOINED", "NO-ADDRESS-MATCH", "AMBIGUOUS-ADDRESS",
                "NO-E13-PIN-YEAR", "AMBIGUOUS-E13")
CENSUS_ROWS = JOIN_BUCKETS + ("TOTAL",)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load(path):
    with open(os.path.join(ROOT, path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def dec(value):
    return Decimal(value) if value not in ("", None) else None


def money(value):
    return f"{value:.2f}" if value is not None else "EMPTY"


def verify_inputs():
    shas = {}
    for rel, pinned in SHA_PIN.items():
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            raise SystemExit("INPUT-MISSING-STOP: " + rel)
        actual = sha256(path)
        if actual != pinned:
            raise SystemExit("SHA-MISMATCH-STOP: " + rel + " " + actual)
        shas[rel] = actual
    for rel, expected in ROWS_PIN.items():
        n = sum(1 for _ in open(os.path.join(ROOT, rel), encoding="utf-8")) - 1
        if n != expected:
            raise SystemExit("ROW-COUNT-STOP: " + rel + " " + str(n))
    return shas


def write_csv(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return path


def central_two(values):
    if not values:
        return None
    ordered = sorted(values)
    mid = len(ordered) // 2
    return ordered[mid] if len(ordered) % 2 else (ordered[mid - 1] + ordered[mid]) / 2


def stats_for(rows, disp_order):
    dispositions = Counter(r["case_disposition"] or "BLANK" for r in rows)
    fines = [dec(r["imposed_fine"]) for r in rows if r["imposed_fine"] != ""]
    costs = [dec(r["admin_costs"]) for r in rows if r["admin_costs"] != ""]
    return {
        "n": len(rows),
        "disp": [dispositions.get(d, 0) for d in disp_order],
        "fine_n": len(fines),
        "fine_median": money(central_two(fines)),
        "fine_sum": money(sum(fines, Decimal(0))) if fines else "EMPTY",
        "cost_n": len(costs),
        "cost_median": money(central_two(costs)),
        "cost_sum": money(sum(costs, Decimal(0))) if costs else "EMPTY",
    }


def build():
    input_shas = verify_inputs()
    os.makedirs(OUT, exist_ok=True)
    viol = load(VIOL)
    chars = load(CHAR)
    s311 = load(S311)
    cross = load(CROSS)

    counts = Counter(r["case_disposition"] or "BLANK" for r in viol)
    disp_order = [d for d, _ in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))]
    disp_cols = [("BLANK" if d == "BLANK" else d) for d in disp_order]

    ledger_header = ["case_disposition", "events", "events_n",
                     "imposed_fine_n", "imposed_fine_median", "imposed_fine_sum",
                     "admin_costs_n", "admin_costs_median", "admin_costs_sum"]
    ledger_rows = []
    for d in disp_order + ["TOTAL"]:
        rows = viol if d == "TOTAL" else [r for r in viol if (r["case_disposition"] or "BLANK") == d]
        s = stats_for(rows, disp_order)
        ledger_rows.append([d, s["n"], s["n"], s["fine_n"], s["fine_median"], s["fine_sum"],
                            s["cost_n"], s["cost_median"], s["cost_sum"]])
    ledger_path = write_csv("e17-outcome-ledger.csv", ledger_header, ledger_rows)

    year_header = ["year", "events"] + disp_cols + [
        "imposed_fine_n", "imposed_fine_median", "imposed_fine_sum",
        "admin_costs_n", "admin_costs_median", "admin_costs_sum"]
    by_year = {}
    for r in viol:
        by_year.setdefault(r["violation_date"][:4] or "BLANK", []).append(r)
    year_rows = []
    for y in [str(y) for y in range(2000, 2027)] + (["BLANK"] if "BLANK" in by_year else []):
        rows = by_year.get(y, [])
        s = stats_for(rows, disp_order)
        year_rows.append([y, s["n"]] + s["disp"] +
                         [s["fine_n"], s["fine_median"], s["fine_sum"],
                          s["cost_n"], s["cost_median"], s["cost_sum"]])
    year_path = write_csv("e17-by-year.csv", year_header, year_rows)

    code_counts = Counter(r["violation_code"] for r in viol)
    top_codes = [c for c, _ in sorted(code_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:20]]
    code_header = ["rank", "violation_code", "events"] + disp_cols + [
        "imposed_fine_n", "imposed_fine_median", "imposed_fine_sum",
        "admin_costs_n", "admin_costs_median", "admin_costs_sum"]
    code_rows = []
    for rank, code in enumerate(top_codes, 1):
        rows = [r for r in viol if r["violation_code"] == code]
        s = stats_for(rows, disp_order)
        code_rows.append([rank, code, s["n"]] + s["disp"] +
                         [s["fine_n"], s["fine_median"], s["fine_sum"],
                          s["cost_n"], s["cost_median"], s["cost_sum"]])
    code_path = write_csv("e17-by-code.csv", code_header, code_rows)

    address_pins = defaultdict(set)
    for r in cross:
        if r["prop_address_full"]:
            address_pins[r["prop_address_full"]].add(r["pin10"])
    e13 = defaultdict(list)
    for r in chars:
        e13[(r["pin"][:10], r["year"][:4])].append(
            (r["char_yrblt"], r["cdu"], r["char_repair_cnd"]))

    joined = {}
    bucket_rows = defaultdict(list)
    for r in viol:
        pins = address_pins.get(r["address"], set())
        if not pins:
            bucket = "NO-ADDRESS-MATCH"
        elif len(pins) > 1:
            bucket = "AMBIGUOUS-ADDRESS"
        else:
            pin = next(iter(pins))
            attrs = e13.get((pin, r["violation_date"][:4]), [])
            if not attrs:
                bucket = "NO-E13-PIN-YEAR"
            elif len(set(attrs)) > 1:
                bucket = "AMBIGUOUS-E13"
            else:
                bucket = "JOINED"
                joined[r["id"]] = attrs[0]
        bucket_rows[bucket].append(r)

    age_deciles = {}
    year_by_id = {r["id"]: r["violation_date"][:4] for r in viol}
    joined_ids = sorted(joined, key=lambda i: (
        int(year_by_id[i]) - int(Decimal(joined[i][0])), i))
    n_joined = len(joined_ids)
    for rank, event_id in enumerate(joined_ids):
        age_deciles[event_id] = "D" + str(min(10, rank * 10 // n_joined + 1))

    attr_header = ["axis", "value", "events"] + disp_cols + [
        "imposed_fine_median", "imposed_fine_sum"]
    attr_rows = []
    for bucket in CENSUS_ROWS:
        rows = viol if bucket == "TOTAL" else bucket_rows[bucket]
        s = stats_for(rows, disp_order)
        attr_rows.append(["JOIN-CENSUS", bucket, s["n"]] + s["disp"] +
                         [s["fine_median"], s["fine_sum"]])

    def add_axis(axis, selector, value_order):
        for value in value_order:
            rows = [r for r in viol if r["id"] in joined and selector(r) == value]
            if not rows:
                continue
            s = stats_for(rows, disp_order)
            attr_rows.append([axis, value, s["n"]] + s["disp"] +
                             [s["fine_median"], s["fine_sum"]])

    add_axis("AGE-DECILE", lambda r: age_deciles[r["id"]],
             ["D" + str(i) for i in range(1, 11)])
    add_axis("CDU", lambda r: joined[r["id"]][1] or "BLANK",
             sorted({joined[i][1] or "BLANK" for i in joined}))
    add_axis("REPAIR-CONDITION", lambda r: joined[r["id"]][2] or "BLANK",
             sorted({joined[i][2] or "BLANK" for i in joined}))
    attr_path = write_csv("e17-joined-attributes.csv", attr_header, attr_rows)

    manifest_header = ["slice_id", "scope", "dataset_id", "endpoint", "query_template",
                       "fields", "chunk_count", "captured_at", "file", "sha256", "row_count"]
    if not os.path.isfile(MANIFEST):
        with open(MANIFEST, "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerow(manifest_header)
    with open(MANIFEST, newline="", encoding="utf-8") as f:
        existing = list(csv.DictReader(f))
    if not any(r["slice_id"] == "E17-ENFORCE" for r in existing):
        with open(MANIFEST, "a", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerow([
                "E17-ENFORCE", "ANALYSIS", "ATTR-ANA-E17", "", "",
                ";".join(ledger_header), 1, "2026-11-25",
                os.path.relpath(ledger_path, ROOT), sha256(ledger_path), len(ledger_rows),
            ])

    complaints = [r for r in s311 if r["sr_type"] == "Building Violation"]
    comp_dates = sorted(r["created_date"][:10] for r in complaints)
    enforcements = [r for r in viol if WINDOW_START.isoformat() <= r["violation_date"][:10] <= WINDOW_END.isoformat()]

    outputs = {"e17-outcome-ledger.csv": ledger_path, "e17-by-year.csv": year_path,
               "e17-by-code.csv": code_path, "e17-joined-attributes.csv": attr_path}
    result = {
        "input_shas": input_shas,
        "output_shas": {k: sha256(p) for k, p in outputs.items()},
        "output_rows": {"e17-outcome-ledger.csv": len(ledger_rows),
                        "e17-by-year.csv": len(year_rows),
                        "e17-by-code.csv": len(code_rows),
                        "e17-joined-attributes.csv": len(attr_rows)},
        "dispositions": disp_order,
        "disp_counts": dict(counts),
        "buckets": {k: len(bucket_rows[k]) for k in JOIN_BUCKETS},
        "joined": n_joined,
        "join_rate": Decimal(n_joined) / Decimal(len(viol)),
        "complaints": len(complaints),
        "complaint_window": (comp_dates[0], comp_dates[-1]),
        "s311_window": (min(r["created_date"][:10] for r in s311),
                        max(r["created_date"][:10] for r in s311)),
        "enforcements": len(enforcements),
        "enforcement_window": (WINDOW_START.isoformat(), WINDOW_END.isoformat()),
        "ledger": ledger_rows,
    }
    return result


if __name__ == "__main__":
    r = build()
    for k, v in r["output_shas"].items():
        print(k, v, r["output_rows"][k])
    print("dispositions", r["disp_counts"])
    print("buckets", r["buckets"], "joined", r["joined"], "rate", f"{r['join_rate']:.8f}")
    print("complaints", r["complaints"], r["complaint_window"], "s311", r["s311_window"])
    print("enforcements", r["enforcements"], r["enforcement_window"])
