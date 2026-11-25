import csv
import hashlib
import os
from collections import Counter, defaultdict
from decimal import Decimal

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "attribution", "analysis", "fine-gap")
MANIFEST = os.path.join(ROOT, "attribution", "analysis", "wave-manifest.csv")

VIOL = "attribution/captures/e15-ordinance-violations-ward44.csv"
SHA_PIN = "64f52de91802313910a5bc1c3d0a1730ff28c9969ff9b5a7ccbc21cba297da52"
ROWS_PIN = 8713
INPUTS = (VIOL,)
METRICS = ("imposed_fine", "admin_costs")
NA = "NA"
BLANK = "BLANK"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_inputs():
    shas = {}
    for rel in INPUTS:
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            raise SystemExit("INPUT-MISSING-STOP: " + rel)
        actual = sha256(path)
        if actual != SHA_PIN:
            raise SystemExit("SHA-MISMATCH-STOP: " + rel + " " + actual)
        n = sum(1 for _ in open(path, encoding="utf-8")) - 1
        if n != ROWS_PIN:
            raise SystemExit("ROW-COUNT-STOP: " + rel + " " + str(n))
        shas[rel] = actual
    return shas


def load(path):
    with open(os.path.join(ROOT, path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def usd(value):
    return f"{value:.2f}" if value is not None else BLANK


def central_two(values):
    if not values:
        return None
    ordered = sorted(values)
    mid = len(ordered) // 2
    return ordered[mid] if len(ordered) % 2 else (ordered[mid - 1] + ordered[mid]) / 2


def cells(rows, metric):
    present = [(r, Decimal(r[metric])) for r in rows if r[metric] != ""]
    blank = sum(1 for r in rows if r[metric] == "")
    return present, blank


def deciles(present):
    ordered = sorted(present, key=lambda pair: pair[1])
    n = len(ordered)
    groups = defaultdict(list)
    for rank, (row, value) in enumerate(ordered):
        groups[min(10, rank * 10 // n + 1)].append((row, value))
    return groups


def histogram_rows(rows, cohort=None, with_deciles=True):
    header = (["metric", "cohort"] if cohort else ["metric"]) + [
        "bin_type", "bin", "n", "dollar_sum", "bin_low", "bin_high", "median_usd"]
    out = []
    for metric in METRICS:
        present, blank = cells(rows, metric)
        values = [v for _, v in present]
        total = sum(values, Decimal(0))
        median = central_two(values)
        low = usd(min(values)) if values else BLANK
        high = usd(max(values)) if values else BLANK
        buckets = defaultdict(list)
        for row, value in present:
            buckets[value].append(value)

        def add(bin_type, label, n, dollar_sum, bin_low, bin_high, med):
            row = [metric] + ([cohort] if cohort else []) + [
                bin_type, label, n, dollar_sum, bin_low, bin_high, med]
            out.append(row)

        for value in sorted(buckets):
            members = buckets[value]
            add("VALUE", usd(value), len(members), usd(sum(members, Decimal(0))),
                usd(value), usd(value), NA)
        if with_deciles:
            groups = deciles(present)
            for d in range(1, 11):
                members = [v for _, v in groups.get(d, [])]
                if not members:
                    continue
                add("DECILE", "D" + str(d), len(members), usd(sum(members, Decimal(0))),
                    usd(min(members)), usd(max(members)), NA)
        zeros = [v for v in values if v == 0]
        add("ZERO", "ZERO", len(zeros), usd(sum(zeros, Decimal(0))),
            usd(Decimal(0)) if zeros else BLANK, usd(Decimal(0)) if zeros else BLANK, NA)
        add("BLANK", BLANK, blank, BLANK, BLANK, BLANK, BLANK)
        add("TOTAL", "TOTAL", len(rows), usd(total), low, high, usd(median))
    return header, out


def stats(rows):
    fine, fine_blank = cells(rows, "imposed_fine")
    cost, cost_blank = cells(rows, "admin_costs")
    fv = [v for _, v in fine]
    cv = [v for _, v in cost]
    liable = sum(1 for r in rows if r["case_disposition"] == "Liable")
    return {
        "n": len(rows),
        "fine_n": len(fv), "fine_blank": fine_blank,
        "fine_median": usd(central_two(fv)),
        "fine_sum": usd(sum(fv, Decimal(0))) if fv else BLANK,
        "cost_n": len(cv), "cost_blank": cost_blank,
        "cost_median": usd(central_two(cv)),
        "cost_sum": usd(sum(cv, Decimal(0))) if cv else BLANK,
        "liable_n": liable,
        "liable_share_pct": f"{Decimal(liable) * 100 / Decimal(len(rows)):.6f}" if rows else NA,
    }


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
    viol = load(VIOL)

    dist_header, dist_rows = histogram_rows(viol)
    dist_path = write_csv("e18-fine-distribution.csv", dist_header, dist_rows)

    counts = Counter(r["violation_code"] or BLANK for r in viol)
    top = [c for c, _ in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:20]]
    code_header = ["rank", "violation_code", "n", "imposed_fine_n", "imposed_fine_median",
                   "imposed_fine_sum", "admin_costs_n", "admin_costs_median", "admin_costs_sum",
                   "liable_n", "liable_share_pct"]
    code_rows = []
    for rank, code in enumerate(top, 1):
        s = stats([r for r in viol if (r["violation_code"] or BLANK) == code])
        code_rows.append([rank, code, s["n"], s["fine_n"], s["fine_median"], s["fine_sum"],
                          s["cost_n"], s["cost_median"], s["cost_sum"],
                          s["liable_n"], s["liable_share_pct"]])
    code_path = write_csv("e18-by-code.csv", code_header, code_rows)

    by_year = defaultdict(list)
    for r in viol:
        by_year[r["violation_date"][:4] or BLANK].append(r)
    year_header = ["year", "n", "imposed_fine_n", "imposed_fine_median", "imposed_fine_sum",
                   "admin_costs_n", "admin_costs_median", "admin_costs_sum"]
    year_rows = []
    for y in [str(y) for y in range(2000, 2027)] + ([BLANK] if BLANK in by_year else []):
        s = stats(by_year.get(y, []))
        year_rows.append([y, s["n"], s["fine_n"], s["fine_median"], s["fine_sum"],
                          s["cost_n"], s["cost_median"], s["cost_sum"]])
    year_path = write_csv("e18-by-year.csv", year_header, year_rows)

    liable = [r for r in viol if r["case_disposition"] == "Liable"]
    rest = [r for r in viol if r["case_disposition"] != "Liable"]
    lr_header, lr_rows = histogram_rows(liable, "Liable", False)
    _, rest_rows = histogram_rows(rest, "REST", False)
    lr_rows.extend(rest_rows)
    lr_path = write_csv("e18-liable-vs-rest.csv", lr_header, lr_rows)

    manifest_header = ["slice_id", "scope", "dataset_id", "endpoint", "query_template",
                       "fields", "chunk_count", "captured_at", "file", "sha256", "row_count"]
    if not os.path.isfile(MANIFEST):
        with open(MANIFEST, "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerow(manifest_header)
    with open(MANIFEST, newline="", encoding="utf-8") as f:
        existing = list(csv.DictReader(f))
    if not any(r["slice_id"] == "E18-FINEGAP" for r in existing):
        with open(MANIFEST, "a", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerow([
                "E18-FINEGAP", "ANALYSIS", "ATTR-ANA-E18", "", "",
                ";".join(dist_header), 1, "2026-11-25",
                os.path.relpath(dist_path, ROOT), sha256(dist_path), len(dist_rows),
            ])
            existing.append({"slice_id": "E18-FINEGAP"})

    outputs = {
        "e18-fine-distribution.csv": dist_path,
        "e18-by-code.csv": code_path,
        "e18-by-year.csv": year_path,
        "e18-liable-vs-rest.csv": lr_path,
        "attribution/analysis/wave-manifest.csv": MANIFEST,
    }
    return {
        "input_shas": input_shas,
        "output_shas": {k: sha256(p) for k, p in outputs.items()},
        "output_rows": {
            "e18-fine-distribution.csv": len(dist_rows),
            "e18-by-code.csv": len(code_rows),
            "e18-by-year.csv": len(year_rows),
            "e18-liable-vs-rest.csv": len(lr_rows),
            "attribution/analysis/wave-manifest.csv": len(existing),
        },
        "totals": stats(viol),
        "liable": stats(liable),
        "rest": stats(rest),
        "dist_rows": dist_rows,
        "year_rows": year_rows,
        "code_rows": code_rows,
        "lr_rows": lr_rows,
    }


if __name__ == "__main__":
    r = build()
    for k, v in r["output_shas"].items():
        print(k, v, r["output_rows"][k])
    print("TOTAL", r["totals"])
    print("LIABLE", r["liable"])
    print("REST", r["rest"])
