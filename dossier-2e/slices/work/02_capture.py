#!/usr/bin/env python3
"""Chunked, counted, hash-pinned captures of the donor slices."""
import csv, hashlib, io, json, os, sys, time
from datetime import datetime, timezone

import requests

ROOT = "/home/greenknight/ward44-model"
SLICES = os.path.join(ROOT, "dossier-2e", "slices")
WORK = os.path.join(SLICES, "work")
PAGE = 50000
UA = {"User-Agent": "ward44-slices-donor/1.0"}

with open(os.path.join(WORK, "universe.json")) as f:
    U = json.load(f)
chunks = U["chunks"]
print(f"chunks={len(chunks)} universe={U['distinct_pin10']}")

FIELDS_A = "pin,sale_date,sale_price,doc_no,deed_type,seller_name,buyer_name,year,row_id"
FIELDS_B = "pin,pin10,year,owner_address_name,mail_address_name,prop_address_full,row_id"
FIELDS_C = ("line_1_primary_pin,step_4_seller_name,step_4_buyer_name,"
            "line_11_full_consideration,line_5_instrument_type,date_recorded,"
            "document_number,line_1_county")
FIELDS_C2 = "declaration_id,pin,lot_size_or_acreage,lot_size_units,split_parcel"

DATASETS = [
    dict(slice_id="SLICE-A", url="https://datacatalog.cookcountyil.gov/resource/wvhk-k5uv.csv",
         fields=FIELDS_A.split(","), file="slice-a-parcel-sales.csv",
         where=lambda p: "substring(pin,1,10) IN (" + ",".join("'%s'" % x for x in p) + ")"),
    dict(slice_id="SLICE-B", url="https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv",
         fields=FIELDS_B.split(","), file="slice-b-parcel-addresses.csv",
         where=lambda p: "substring(pin,1,10) IN (" + ",".join("'%s'" % x for x in p) + ")"),
    dict(slice_id="SLICE-C", url="https://illinois-edp.data.socrata.com/resource/it54-y4c6.csv",
         fields=FIELDS_C.split(","), file="slice-c-ptax203.csv",
         where=lambda p: ("line_1_county = 'Cook' AND substring(replace(line_1_primary_pin,'-',''),1,10) IN ("
                          + ",".join("'%s'" % x for x in p) + ")")),
    dict(slice_id="SLICE-C-ADDL-PINS", url="https://illinois-edp.data.socrata.com/resource/ay2h-5hx3.csv",
         fields=FIELDS_C2.split(","), file="slice-c-additional-pins.csv",
         where=lambda p: "substring(pin,1,10) IN (" + ",".join("'%s'" % x for x in p) + ")"),
]


def get_csv(url, params, timeout=300, attempts=6):
    delay = 2.0
    last = None
    for i in range(attempts):
        try:
            r = requests.get(url, params=params, headers=UA, timeout=timeout)
        except requests.RequestException as e:
            last = e
            if i == attempts - 1:
                raise
            time.sleep(delay); delay *= 2; continue
        if r.status_code in (429, 500, 502, 503, 504):
            last = requests.HTTPError(f"HTTP {r.status_code}", response=r)
            if i == attempts - 1:
                raise last
            time.sleep(delay); delay *= 2; continue
        if r.status_code >= 400:
            raise requests.HTTPError(f"HTTP {r.status_code}: {r.text[:300]}", response=r)
        return r.content.decode("utf-8", errors="replace")
    raise last


def count_rows(url, where):
    text = get_csv(url, {"$where": where, "$select": "count(*)"})
    rd = csv.DictReader(io.StringIO(text))
    return int(next(rd)["count"])


def fetch_all(url, where, select):
    expected = count_rows(url, where)
    rows, offset, hdr = [], 0, None
    while True:
        text = get_csv(url, {"$where": where, "$select": select, "$order": ":id",
                             "$limit": PAGE, "$offset": offset})
        rd = csv.DictReader(io.StringIO(text))
        hdr = rd.fieldnames
        batch = list(rd)
        if not batch:
            break
        rows.extend(batch)
        if len(batch) < PAGE:
            break
        offset += PAGE
    if len(rows) != expected:
        raise RuntimeError(f"COUNT MISMATCH expected={expected} fetched={len(rows)}")
    return hdr, rows, expected


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def log_chunk(slice_id, idx, pins, retry, status, rows, expected):
    with open(os.path.join(SLICES, "chunk-log.csv"), "a", newline="") as f:
        csv.writer(f).writerow([
            slice_id, idx, len(pins), pins[0], pins[-1], retry, status,
            rows, expected, datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")])


def capture_run(config):
    out = os.path.join(SLICES, config["file"])
    print(f"\n=== {config['slice_id']} -> {config['file']} ===", flush=True)
    total = 0
    with open(out, "w", newline="") as f:
        dw = csv.DictWriter(f, fieldnames=config["fields"])
        dw.writeheader()

        def write_pins(pins, idx, retry):
            nonlocal total
            where = config["where"](pins)
            hdr, rows, expected = fetch_all(config["url"], where, ",".join(config["fields"]))
            if hdr != config["fields"]:
                raise RuntimeError(f"HEADER MISMATCH at {config['slice_id']} chunk {idx}:\n"
                                   f" expected={config['fields']}\n got={hdr}")
            for r in rows:
                dw.writerow({k: r.get(k, "") for k in config["fields"]})
            f.flush()
            total += len(rows)
            log_chunk(config["slice_id"], idx, pins, retry, 200, len(rows), expected)
            print(f"  chunk {idx:02d} retry={retry} pins={len(pins)} rows={len(rows)} (expected {expected})",
                  flush=True)

        for idx, pins in enumerate(chunks):
            try:
                write_pins(pins, idx, 0)
            except Exception as e:
                print(f"  chunk {idx:02d} FAILED at 500: {e}", flush=True)
                if len(pins) <= 250:
                    raise
                mid = len(pins) // 2
                print(f"  chunk {idx:02d} retrying as two {mid}/{len(pins)-mid} sub-chunks", flush=True)
                write_pins(pins[:mid], idx, 1)
                write_pins(pins[mid:], idx, 1)

    sha = sha256_file(out)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    update_manifest(config["slice_id"], file=config["file"], sha=sha, rows=total,
                    captured_at=now, chunk_count=len(chunks))
    print(f"  DONE rows={total} sha256={sha}", flush=True)


def update_manifest(slice_id, **kw):
    path = os.path.join(SLICES, "source_manifest.csv")
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
        cols = rows[0].keys() if rows else [
            "slice_id", "scope", "dataset_id", "endpoint", "query_template", "fields",
            "chunk_count", "captured_at", "file", "sha256", "row_count"]
    for r in rows:
        if r["slice_id"] == slice_id:
            if "file" in kw: r["file"] = kw["file"]
            if "sha" in kw: r["sha256"] = kw["sha"]
            if "rows" in kw: r["row_count"] = str(kw["rows"])
            if "captured_at" in kw: r["captured_at"] = kw["captured_at"]
            if "chunk_count" in kw: r["chunk_count"] = str(kw["chunk_count"])
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cols))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    which = sys.argv[1:] or [d["slice_id"] for d in DATASETS]
    for cfg in DATASETS:
        if cfg["slice_id"] in which:
            capture_run(cfg)
    print("\nALL REQUESTED CAPTURES COMPLETE")
