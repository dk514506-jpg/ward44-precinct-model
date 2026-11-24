#!/usr/bin/env python3
"""Derive the pin10 universe and write source_manifest.csv BEFORE any capture."""
import csv, json, os, sys
from collections import Counter
from datetime import datetime, timezone

ROOT = "/home/greenknight/ward44-model"
SLICES = os.path.join(ROOT, "dossier-2e", "slices")
WORK = os.path.join(SLICES, "work")
os.makedirs(WORK, exist_ok=True)

TABLE = os.path.join(ROOT, "tables", "w44_parcels_stage8.csv")

rows = 0
pins = []
with open(TABLE, newline="") as f:
    for rec in csv.DictReader(f):
        rows += 1
        pins.append(rec["pin10"].strip())

cnt = Counter(pins)
uniq = sorted(cnt)
dupe_rows = rows - len(uniq)
multi = sum(1 for v in cnt.values() if v > 1)

print(f"universe rows={rows} distinct_pin10={len(uniq)} duplicate_rows={dupe_rows}")

CHUNK = 500
chunks = [uniq[i:i + CHUNK] for i in range(0, len(uniq), CHUNK)]
print(f"chunk_size={CHUNK} chunk_count={len(chunks)} last_chunk={len(chunks[-1])}")

with open(os.path.join(WORK, "universe.json"), "w") as f:
    json.dump({
        "rows": rows,
        "distinct_pin10": len(uniq),
        "duplicate_rows": dupe_rows,
        "pins_with_multiple_rows": multi,
        "chunk_size": CHUNK,
        "chunks": chunks,
    }, f)

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ---- initial manifest (pre-capture) -------------------------------------------------
FIELDS_A = "pin,sale_date,sale_price,doc_no,deed_type,seller_name,buyer_name,year,row_id"
FIELDS_B = "pin,pin10,year,owner_address_name,mail_address_name,prop_address_full,row_id"
FIELDS_C = ("line_1_primary_pin,step_4_seller_name,step_4_buyer_name,"
            "line_11_full_consideration,line_5_instrument_type,date_recorded,"
            "document_number,line_1_county")
FIELDS_C2 = "declaration_id,pin,lot_size_or_acreage,lot_size_units,split_parcel"

QT_A = ("$where=substring(pin,1,10) IN ({chunk_pins})&$select=" + FIELDS_A +
        "&$order=:id&$limit=50000&$offset={offset}")
QT_B = ("$where=substring(pin,1,10) IN ({chunk_pins})&$select=" + FIELDS_B +
        "&$order=:id&$limit=50000&$offset={offset}")
QT_C = ("$where=line_1_county = 'Cook' AND substring(replace(line_1_primary_pin,'-',''),1,10) "
        "IN ({chunk_pins})&$select=" + FIELDS_C +
        "&$order=:id&$limit=50000&$offset={offset}")
QT_C2 = ("$where=substring(pin,1,10) IN ({chunk_pins})&$select=" + FIELDS_C2 +
         "&$order=:id&$limit=50000&$offset={offset}")

manifest_rows = [
    # probe rows: <=2 calls, $limit=1, field names only; no capture file
    ["PRE-LOCK-PROBE-A", "DONOR", "wvhk-k5uv",
     "https://datacatalog.cookcountyil.gov/resource/wvhk-k5uv.csv",
     "$limit=1 (header probe)", FIELDS_A, 0, now, "", "", 1],
    ["PRE-LOCK-PROBE-B", "DONOR", "3723-97qp",
     "https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv",
     "$limit=1 (header probe)", FIELDS_B, 0, now, "", "", 1],
    ["PRE-LOCK-PROBE-C", "DONOR", "it54-y4c6",
     "https://illinois-edp.data.socrata.com/resource/it54-y4c6.csv",
     "$where=line_1_county = 'Cook' AND substring(replace(line_1_primary_pin,'-',''),1,10) "
     "IN ('2731306004')&$limit=1 (composed-form probe)", FIELDS_C, 0, now, "", "", 1],
    ["PRE-LOCK-PROBE-C2", "DONOR", "ay2h-5hx3",
     "https://illinois-edp.data.socrata.com/resource/ay2h-5hx3.csv",
     "$limit=1 (header probe)", FIELDS_C2, 0, now, "", "", 1],
    # substantive captures
    ["SLICE-A", "DONOR", "wvhk-k5uv",
     "https://datacatalog.cookcountyil.gov/resource/wvhk-k5uv.csv",
     QT_A, FIELDS_A, len(chunks), "", "slice-a-parcel-sales.csv", "PENDING", ""],
    ["SLICE-B", "DONOR", "3723-97qp",
     "https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv",
     QT_B, FIELDS_B, len(chunks), "", "slice-b-parcel-addresses.csv", "PENDING", ""],
    ["SLICE-C", "DONOR", "it54-y4c6",
     "https://illinois-edp.data.socrata.com/resource/it54-y4c6.csv",
     QT_C, FIELDS_C, len(chunks), "", "slice-c-ptax203.csv", "PENDING", ""],
    ["SLICE-C-ADDL-PINS", "DONOR", "ay2h-5hx3",
     "https://illinois-edp.data.socrata.com/resource/ay2h-5hx3.csv",
     QT_C2, FIELDS_C2, len(chunks), "", "slice-c-additional-pins.csv", "PENDING", ""],
    ["SLICE-C-ADDL-BUYERS", "DONOR", "dwt7-rycp",
     "https://illinois-edp.data.socrata.com/resource/dwt7-rycp.csv",
     "EMPTY: source has no PIN field (schema: declaration_id, buyer_name); "
     "PIN-slicing would require an out-of-scope join on declaration_id to it54-y4c6",
     "declaration_id,buyer_name", 0, now, "", "", 0],
]

man_path = os.path.join(SLICES, "source_manifest.csv")
cols = ["slice_id", "scope", "dataset_id", "endpoint", "query_template", "fields",
        "chunk_count", "captured_at", "file", "sha256", "row_count"]
with open(man_path, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(cols)
    w.writerows(manifest_rows)
print("wrote", man_path)

# ---- chunk log header ---------------------------------------------------------------
with open(os.path.join(SLICES, "chunk-log.csv"), "w", newline="") as f:
    csv.writer(f).writerow(["slice_id", "chunk_index", "chunk_size", "pin_first",
                            "pin_last", "retry", "http_status", "rows_fetched",
                            "count_expected", "fetched_at"])
print("wrote chunk-log.csv")
