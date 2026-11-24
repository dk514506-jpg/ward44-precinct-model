#!/usr/bin/env python3
# SEAT B GAP-1 closure — STEP 1 retrieval (manifest already locked as SUP-001/SUP-002).
# R1: it54-y4c6 -> declaration_id, line_1_primary_pin for Cook County rows whose pin10 is in
#     the 5,137-pin10 in-ward universe (same 11 chunk sets as the frozen G3 run).
# R2: dwt7-rycp -> declaration_id, buyer_name for declaration_ids recovered by R1.
# Count-verified per chunk ($select=count(*)); paginated at 50,000; sha256 at capture.
# No writes outside b-crossmatch/.
import csv, hashlib, io, json, os, sys, time
from datetime import datetime, timezone

import requests

WORK = "/home/greenknight/ward44-model/dossier-2e/dossier-work/b-crossmatch"
UNIVERSE = "/home/greenknight/ward44-model/dossier-2e/slices/work/universe.json"
MAN = f"{WORK}/source_manifest_b.csv"
OUT1 = f"{WORK}/supplement-ptax-declarations.csv"
OUT2 = f"{WORK}/supplement-additional-buyers.csv"
LOG = f"{WORK}/work/gap1_retrieval.jsonl"
PAGE = 50000
UA = {"User-Agent": "ward44-seat-b-gap1/1.0 (bounded retrieval)"}
BASE = "https://illinois-edp.data.socrata.com/resource"
URL1 = f"{BASE}/it54-y4c6.csv"
URL2 = f"{BASE}/dwt7-rycp.csv"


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
        return r.status_code, r.content.decode("utf-8", errors="replace")
    raise last


def count_rows(url, where):
    st, text = get_csv(url, {"$where": where, "$select": "count(*)"})
    rd = csv.DictReader(io.StringIO(text))
    return st, int(next(rd)["count"])


def fetch_all(url, where, select):
    st, expected = count_rows(url, where)
    rows, hdr, offset = [], None, 0
    while True:
        _, text = get_csv(url, {"$where": where, "$select": select, "$order": ":id",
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
    return st, hdr, rows, expected


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def soql_in(vals):
    return ",".join("'%s'" % str(v).replace("'", "''") for v in vals)


def log(rec):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec) + "\n")


def main():
    U = json.load(open(UNIVERSE))
    chunks = U["chunks"]
    assert len(chunks) == 11 and U["distinct_pin10"] == 5137, "universe changed"
    print(f"universe: {U['distinct_pin10']} pin10 / {len(chunks)} chunks", flush=True)

    # ---------- R1 ----------
    print("\n=== R1 it54-y4c6 -> supplement-ptax-declarations.csv ===", flush=True)
    hdr1 = ["declaration_id", "line_1_primary_pin"]
    total1 = 0
    with open(OUT1, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=hdr1)
        w.writeheader()
        for idx, pins in enumerate(chunks):
            where = ("line_1_county = 'Cook' AND substring(replace(line_1_primary_pin,'-',''),1,10) IN ("
                     + soql_in(pins) + ")")
            st, hdr, rows, expected = fetch_all(URL1, where, ",".join(hdr1))
            if hdr != hdr1:
                raise RuntimeError(f"R1 HEADER MISMATCH chunk {idx}: {hdr}")
            for r in rows:
                w.writerow({k: r.get(k, "") for k in hdr1})
            total1 += len(rows)
            log({"run": "R1", "chunk": idx, "pins": len(pins), "pin_first": pins[0],
                 "pin_last": pins[-1], "http": st, "rows": len(rows), "expected": expected})
            print(f"  chunk {idx:02d} pins={len(pins)} rows={len(rows)} (expected {expected})", flush=True)
    sha1 = sha256_file(OUT1)
    print(f"  R1 DONE rows={total1} sha256={sha1}", flush=True)

    # declaration_id set
    dids = []
    with open(OUT1, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d = (r["declaration_id"] or "").strip()
            if d:
                dids.append(d)
    dids = sorted(set(dids))
    print(f"  declaration_id set: {len(dids)} distinct", flush=True)
    if not dids:
        print("STOP: declaration_id set is EMPTY (dispatch STOP condition)", flush=True)
        sys.exit(2)

    # ---------- R2 ----------
    print("\n=== R2 dwt7-rycp -> supplement-additional-buyers.csv ===", flush=True)
    hdr2 = ["declaration_id", "buyer_name"]
    total2 = 0
    dchunks = [dids[i:i + 500] for i in range(0, len(dids), 500)]
    with open(OUT2, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=hdr2)
        w.writeheader()
        for idx, ds in enumerate(dchunks):
            where = "declaration_id IN (" + soql_in(ds) + ")"
            st, hdr, rows, expected = fetch_all(URL2, where, ",".join(hdr2))
            if hdr != hdr2:
                raise RuntimeError(f"R2 HEADER MISMATCH chunk {idx}: {hdr}")
            for r in rows:
                w.writerow({k: r.get(k, "") for k in hdr2})
            total2 += len(rows)
            log({"run": "R2", "chunk": idx, "dids": len(ds), "did_first": ds[0],
                 "did_last": ds[-1], "http": st, "rows": len(rows), "expected": expected})
            print(f"  chunk {idx:02d} dids={len(ds)} rows={len(rows)} (expected {expected})", flush=True)
    sha2 = sha256_file(OUT2)
    print(f"  R2 DONE rows={total2} sha256={sha2}", flush=True)

    # ---------- manifest finalisation ----------
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(MAN, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    cols = list(rows[0].keys())
    for r in rows:
        if r["capture_id"] == "SUP-001":
            r.update({"retrieved_at": now, "http_status": "200", "total_documents": str(total1),
                      "pages": f"{len(chunks)} chunks", "page1_rows_parsed": str(total1),
                      "sha256": sha1})
        elif r["capture_id"] == "SUP-002":
            r.update({"retrieved_at": now, "http_status": "200", "total_documents": str(total2),
                      "pages": f"{len(dchunks)} chunks", "page1_rows_parsed": str(total2),
                      "sha256": sha2})
    with open(MAN, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print(f"\nMANIFEST updated at {now}", flush=True)
    json.dump({"r1_rows": total1, "r1_sha256": sha1, "declaration_ids": len(dids),
               "r2_rows": total2, "r2_sha256": sha2, "captured_at": now,
               "chunks": len(chunks), "did_chunks": len(dchunks)},
              open(f"{WORK}/work/gap1_capture_summary.json", "w"), indent=2)


if __name__ == "__main__":
    main()
