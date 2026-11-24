#!/usr/bin/env python3
# SEAT B GAP-1 closure — STEP 1a: manifest lock BEFORE any capture.
# Appends exactly two planned retrieval rows (SUP-001, SUP-002) to source_manifest_b.csv
# using the existing 15-column schema. no network access in this script.
import csv, os, sys

WORK = "/home/greenknight/ward44-model/dossier-2e/dossier-work/b-crossmatch"
MAN = f"{WORK}/source_manifest_b.csv"

ROWS = [
    {
        "capture_id": "SUP-001",
        "query_entity": "PTAX-203 declarations (Cook, in-ward pin10 universe)",
        "roster_id": "",
        "strings_tried": ("$select=declaration_id,line_1_primary_pin | $where=line_1_county='Cook' AND "
                          "substring(replace(line_1_primary_pin,'-',''),1,10) IN (<500 pin10 per chunk; "
                          "11 chunks = universe.json 5,137 pin10>)"),
        "endpoint": "illinois-edp.data.socrata.com/resource/it54-y4c6.csv",
        "url": "https://illinois-edp.data.socrata.com/resource/it54-y4c6.csv",
        "retrieved_at": "PENDING",
        "http_status": "PENDING",
        "total_documents": "",
        "pages": "PENDING",
        "exact_grantor_matches": "",
        "exact_grantee_matches": "",
        "page1_rows_parsed": "",
        "file": f"{WORK}/supplement-ptax-declarations.csv",
        "sha256": "PENDING-AT-CAPTURE",
    },
    {
        "capture_id": "SUP-002",
        "query_entity": "PTAX-203 additional buyers (declaration_id IN SUP-001 set)",
        "roster_id": "",
        "strings_tried": ("$select=declaration_id,buyer_name | $where=declaration_id IN "
                          "(<500 declaration_id per chunk, from SUP-001> )"),
        "endpoint": "illinois-edp.data.socrata.com/resource/dwt7-rycp.csv",
        "url": "https://illinois-edp.data.socrata.com/resource/dwt7-rycp.csv",
        "retrieved_at": "PENDING",
        "http_status": "PENDING",
        "total_documents": "",
        "pages": "PENDING",
        "exact_grantor_matches": "",
        "exact_grantee_matches": "",
        "page1_rows_parsed": "",
        "file": f"{WORK}/supplement-additional-buyers.csv",
        "sha256": "PENDING-AT-CAPTURE",
    },
]

COLS = ["capture_id", "query_entity", "roster_id", "strings_tried", "endpoint", "url",
        "retrieved_at", "http_status", "total_documents", "pages",
        "exact_grantor_matches", "exact_grantee_matches", "page1_rows_parsed", "file", "sha256"]

with open(MAN, newline="", encoding="utf-8") as f:
    existing = list(csv.DictReader(f))
assert existing and list(existing[0].keys()) == COLS, "manifest schema unexpected"

have = {r["capture_id"] for r in existing}
todo = [r for r in ROWS if r["capture_id"] not in have]
if not todo:
    print("manifest already locked: SUP-001, SUP-002 present; no rows written")
    sys.exit(0)

with open(MAN, "a", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS)
    for r in todo:
        w.writerow(r)
print(f"LOCKED {len(todo)} row(s) -> {MAN}")
for r in todo:
    print(" ", r["capture_id"], r["endpoint"], "sha=", r["sha256"])
