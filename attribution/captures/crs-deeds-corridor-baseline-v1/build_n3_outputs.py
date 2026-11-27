#!/usr/bin/env python3
import csv
import hashlib
import importlib.util
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
CAP = BASE / "attribution/captures/crs-deeds-corridor-baseline-v1"
PARCELS = BASE / "tables/w44_parcels_stage8.csv"
SAMPLE_SHA = "227ffc18b781bb0ae2d06ddcaaae034c8250516192517d088ea16696ab46db78"
OUTCOMES = {"DEEDS-CAPTURED", "ZERO-DOCS", "FAIL-OPEN"}
DEED_HEADER = [
    "pin10", "pin14", "ward_precinct", "basis", "doc_number", "internal_doc_id",
    "doc_id", "doc_type_result", "doc_type_normalized", "doc_class",
    "document_type_detail", "recorded_date", "execution_date", "consideration",
    "grantors", "grantees", "legal_reference", "latest_deed_flag", "text_layer",
    "result_total_docs", "page_rows", "result_page_sha256", "detail_page_sha256",
    "text_dump_sha256", "wrecking_permits", "sell_through_ordering", "ss_caveat",
]

spec = importlib.util.spec_from_file_location("fetch_n3_deeds", CAP / "fetch_n3_deeds.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)


def read_rows(path):
    with path.open(newline="", encoding="utf-8-sig") as fh:
        yield from csv.DictReader(fh)


def write_csv(name, header, records):
    path = CAP / name
    with path.open("w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(records)
    return path


def parse_date(raw):
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", (raw or "").strip())
    if not m:
        return None
    try:
        return datetime(int(m.group(3)), int(m.group(1)), int(m.group(2))).date()
    except ValueError:
        return None


def main():
    sample_path = CAP / "n3-sample-parcels.csv"
    assert F.sha_bytes(sample_path.read_bytes()) == SAMPLE_SHA, "SAMPLE SHA DRIFT"
    parcels = list(read_rows(sample_path))
    assert len(parcels) == 128

    ward = {}
    for r in read_rows(PARCELS):
        ward[r["pin10"]] = r["ward_precinct"]

    chunk = list(csv.reader((CAP / "chunk-log.csv").open(newline="")))
    header = chunk[0]
    assert header == ["fetch_id", "pin10", "pin14", "kind", "planned_at", "status", "url",
                      "http_status", "bytes", "doc_count", "sha256", "reason_code", "evidence"]
    summaries = {}
    for r in chunk[1:]:
        if r[3] == "result-summary":
            assert r[1] not in summaries, f"DUPLICATE SUMMARY {r[1]}"
            assert r[5] in OUTCOMES, f"BAD OUTCOME {r[5]}"
            summaries[r[1]] = r
    assert set(summaries) == {p["pin10"] for p in parcels}, "OUTCOME SET MISMATCH"

    detail_fetches = {}
    for r in chunk[1:]:
        if r[3] == "detail" and r[5] == "CAPTURED":
            m = re.search(r"doc_number=([^;]+)", r[12])
            if m:
                detail_fetches[m.group(1)] = r[1]

    deed_rows = []
    catalog = {}
    outcome_rows = []
    for p in parcels:
        p10, p14 = p["pin10"], p["pin14"]
        s = summaries[p10]
        evidence = dict(kv.split("=", 1) for kv in s[12].split(";") if "=" in kv)
        result_path = CAP / f"{p10}.html"
        data = result_path.read_bytes()
        result_sha = F.sha_bytes(data)
        assert result_sha == s[10], f"RESULT SHA MISMATCH {p10}"
        total, docs = F.parse_result(data)
        for extra in sorted(CAP.glob(f"{p10}-page*.html")):
            _, more = F.parse_result(extra.read_bytes())
            known = {d["doc_number"] for d in docs}
            docs.extend(d for d in more if d["doc_number"] not in known)
        assert total == int(evidence["result_total"]), f"RESULT TOTAL MISMATCH {p10}"
        assert len(docs) == int(evidence["rows"]), f"PAGE ROW MISMATCH {p10}"
        in_scope = []
        excluded = 0
        near_count = 0
        deed_class_count = 0
        for d in docs:
            d["class"], d["type_normalized"] = F.classify(d["doc_type"])
            if d["class"] in ("DEED-CLASS", "DEED-CLASS-NEAR"):
                in_scope.append(d)
                if d["class"] == "DEED-CLASS-NEAR":
                    near_count += 1
                else:
                    deed_class_count += 1
            else:
                excluded += 1
        assert deed_class_count == int(evidence["deed"]), f"DEED-CLASS MISMATCH {p10}"
        assert len(in_scope) == deed_class_count + near_count, f"SCOPE MISMATCH {p10}"
        assert excluded == int(evidence["excluded"]), f"EXCLUDED MISMATCH {p10}"
        assert int(evidence["detail_failures"]) == 0 if s[5] != "FAIL-OPEN" else True

        emitted = 0
        seen_docs = set()
        for d in in_scope:
            docnum = d["doc_number"]
            if docnum in seen_docs:
                continue
            seen_docs.add(docnum)
            emitted += 1
            detail_path = CAP / f"crs-doc-{docnum}.html"
            text_path = CAP / f"crs-doc-{docnum}.txt"
            if not detail_path.exists() or not text_path.exists():
                continue
            assert docnum in detail_fetches, f"ORPHAN DETAIL {docnum}"
            fields = F.detail_fields(detail_path.read_bytes())
            dump = text_path.read_text(encoding="utf-8")
            for name in fields["grantors"] + fields["grantees"]:
                assert name in dump, f"NAME TRACE FAILURE doc {docnum}: {name}"
            detail_sha = F.sha_bytes(detail_path.read_bytes())
            text_sha = F.sha_bytes(text_path.read_bytes())
            catalog[docnum] = [
                docnum, d["class"], d["type_normalized"], fields["recorded_date"],
                ";".join(fields["grantors"]), ";".join(fields["grantees"]),
                detail_sha, text_sha,
                "NO-TEXT-LAYER" if fields["no_text_layer"] else "TEXT-LAYER",
            ]
            deed_rows.append([
                p10, p14, ward.get(p10, ""), "CORRIDOR-BASELINE", docnum,
                d["internal_id"], d["doc_id"], d["doc_type"], d["type_normalized"],
                d["class"], fields["document_type"], fields["recorded_date"],
                fields["execution_date"], fields["consideration"],
                ";".join(fields["grantors"]), ";".join(fields["grantees"]),
                fields["legal_reference"], "",
                "NO-TEXT-LAYER" if fields["no_text_layer"] else "TEXT-LAYER",
                total, len(docs), result_sha, detail_sha, text_sha,
                "", "", "N3-[SS]-SITUS-SNAPSHOT",
            ])
        outcome_rows.append([
            p10, p14, p["street"], s[5], total, len(docs), len(in_scope),
            deed_class_count, near_count, excluded, len(in_scope) - emitted,
            evidence["capped"], int(evidence["detail_failures"]), result_sha,
            s[11], s[12] + ";near_recomputed_from_frozen_html",
        ])

    latest = {}
    for p10 in {r[0] for r in deed_rows}:
        candidates = []
        for r in deed_rows:
            if r[0] != p10 or r[9] != "DEED-CLASS":
                continue
            dd = parse_date(r[11])
            if dd:
                candidates.append((dd, int(r[4]) if r[4].isdigit() else -1, id(r)))
        if candidates:
            latest[p10] = max(candidates)[2]
    for r in deed_rows:
        r[17] = "LATEST-DEED" if id(r) in latest else ""

    assert len({(r[0], r[4]) for r in deed_rows}) == len(deed_rows), "DUPLICATE (pin10,doc_number)"
    used_details = {r[4] for r in deed_rows}
    assert used_details == set(catalog), "CATALOG TRACE GAP"
    for docnum, pin10 in detail_fetches.items():
        assert docnum in used_details, f"ORPHAN FETCHED DOC {docnum} ({pin10})"

    write_csv("deeds-parcels-corridor-baseline.csv", DEED_HEADER, deed_rows)
    write_csv("documents-catalog.csv",
              ["doc_number", "doc_class", "document_type", "recorded_date", "grantors",
               "grantees", "detail_sha256", "text_sha256", "text_layer"],
              [catalog[k] for k in sorted(catalog)])
    write_csv("fetch-outcomes.csv",
              ["pin10", "pin14", "street", "outcome", "result_total", "page_rows",
               "in_scope_rows", "deed_class_rows", "near_rows", "excluded_rows",
               "dedup_rows", "capped", "detail_failures", "result_page_sha256",
               "reason_code", "evidence"],
              outcome_rows)
    print("deed_rows", len(deed_rows), "catalog", len(catalog),
          "outcomes", len(outcome_rows), "latest", len(latest))


if __name__ == "__main__":
    main()
