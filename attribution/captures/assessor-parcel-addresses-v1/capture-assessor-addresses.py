#!/usr/bin/env python3
"""T13-R capture v2: Assessor - Parcel Addresses (3723-97qp) for the stage-8 pin10 universe.

Deterministic, chunked ($where pin10 in(...) ~200 per chunk). Chunk log row written
with status PLANNED BEFORE each slice fetch, updated after. Two-source row count:
sum of $select=count(*) probes per chunk vs sum of rows actually fetched.

Raw fetched rows are cached to raw-rows.jsonl.gz so any re-derivation is offline
and byte-reproducible. The frozen output keeps the LATEST tax_year per pin10; within
the latest tax_year every DISTINCT address row is retained (a corner parcel legitimately
has more than one situs address) so no bridge candidate is silently dropped.
Superseded rows (earlier tax years, and exact-duplicate rows at the latest year) are
counted, never silently deduped.

Actual endpoint columns (declared deviation from the charge's conceptual column names):
  pin, pin10, year, prop_address_full, prop_address_city_name,
  prop_address_state, prop_address_zipcode_1
frozen output columns:
  pin, pin10, tax_year, property_address, property_city, property_state, property_zip
"""
import csv, json, time, hashlib, os, gzip, datetime
import requests

BASE = "/home/greenknight/ward44-model"
OUTDIR = os.path.join(BASE, "attribution/captures/assessor-parcel-addresses-v1")
OUTCSV = os.path.join(OUTDIR, "parcel-addresses-stage8.csv")
RAW = os.path.join(OUTDIR, "raw-rows.jsonl.gz")
CHUNKLOG = os.path.join(OUTDIR, "chunk-log.csv")
STAGE8 = os.path.join(BASE, "tables/w44_parcels_stage8.csv")
URL = "https://datacatalog.cookcountyil.gov/resource/3723-97qp.json"

SEL = "pin,pin10,year,prop_address_full,prop_address_city_name,prop_address_state,prop_address_zipcode_1"
FIELDS = ["pin", "pin10", "tax_year", "property_address", "property_city", "property_state", "property_zip"]
CHUNK = 200


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fetch_json(params, retries=5):
    last = None
    for i in range(retries):
        try:
            r = requests.get(URL, params=params, timeout=120)
            if r.status_code == 200:
                return r.status_code, r.json(), i
            last = (r.status_code, r.text[:200], i)
        except Exception as e:
            last = ("ERR", str(e), i)
        time.sleep(1.5 * (i + 1))
    raise RuntimeError("fetch failed after retries: %r" % (last,))


def capture():
    pins = sorted({r["pin10"] for r in csv.DictReader(open(STAGE8)) if r["pin10"]})
    chunks = [pins[i:i+CHUNK] for i in range(0, len(pins), CHUNK)]

    with open(CHUNKLOG, "w", newline="") as cf, gzip.open(RAW, "wt", encoding="utf-8") as rf:
        cw = csv.writer(cf)
        cw.writerow(["dataset","chunk_index","chunk_size","offset","expected_count",
                     "count_http_status","count_retries","capture_http_statuses",
                     "capture_retries","rows_fetched","delta","status","recorded_at","query"])
        sum_count_probe = 0
        sum_fetched = 0
        for ci, chunk in enumerate(chunks):
            where = "pin10 in(" + ",".join("'%s'" % p for p in chunk) + ")"
            query_str = "$where=%s&$select=%s&$order=:id" % (where, SEL)
            cw.writerow(["T13R", ci, len(chunk), 0, "", "", "", "", "", "", "",
                         "PLANNED", now(), query_str]); cf.flush()

            cs, cj, cret = fetch_json({"$select": "count(*)", "$where": where})
            expected = int(cj[0]["count"])
            sum_count_probe += expected

            rows = []
            off = 0
            free = 0
            statuses = []
            while True:
                st, page, ret = fetch_json({"$select": SEL, "$where": where,
                                            "$limit": "50000", "$offset": str(off),
                                            "$order": ":id"})
                statuses.append(str(st))
                free += ret
                rows += page
                if len(page) < 50000:
                    break
                off += 50000
            for r in rows:
                rf.write(json.dumps([ci, r], sort_keys=True) + "\n")
            fetched = len(rows)
            sum_fetched += fetched
            cw.writerow(["T13R", ci, len(chunk), 0, expected, cs, cret,
                         "|".join(statuses), free, fetched, fetched - expected,
                         "CAPTURED", now(), query_str]); cf.flush()

    return {"pin10_universe": len(pins), "chunks": len(chunks),
            "rows_count_probe_sum": sum_count_probe, "rows_fetched_sum": sum_fetched,
            "two_source_delta": sum_fetched - sum_count_probe}


def derive(diag):
    """Offline, deterministic derivation of the frozen output from raw-rows.jsonl.gz."""
    by_pin = {}
    total_raw = 0
    for line in gzip.open(RAW, "rt", encoding="utf-8"):
        ci, r = json.loads(line)
        total_raw += 1
        p = r.get("pin10", "")
        try:
            yr = int(r.get("year"))
        except (TypeError, ValueError):
            yr = -1
        rec = (r.get("pin", ""), r.get("prop_address_full", ""),
               r.get("prop_address_city_name", ""), r.get("prop_address_state", ""),
               r.get("prop_address_zipcode_1", ""))
        by_pin.setdefault(p, []).append((yr, rec))

    kept = []
    superseded_older_year = 0
    superseded_dup_latest = 0
    pins_multiple_years = 0
    pins_multi_distinct_addr_latest = 0
    pins_blank_year = 0
    for p in sorted(by_pin):
        recs = by_pin[p]
        if any(yr < 0 for yr, _ in recs):
            pins_blank_year += 1
        maxyr = max(yr for yr, _ in recs)
        at_max = [rec for yr, rec in recs if yr == maxyr]
        older = [rec for yr, rec in recs if yr != maxyr]
        superseded_older_year += len(older)
        if len({yr for yr, _ in recs if yr >= 0}) > 1:
            pins_multiple_years += 1
        distinct = sorted(set(at_max))
        if len(distinct) > 1:
            pins_multi_distinct_addr_latest += 1
        superseded_dup_latest += len(at_max) - len(distinct)
        for rec in distinct:
            kept.append({"pin": rec[0], "pin10": p, "tax_year": str(maxyr) if maxyr >= 0 else "",
                         "property_address": rec[1], "property_city": rec[2],
                         "property_state": rec[3], "property_zip": rec[4]})

    kept.sort(key=lambda r: (r["pin10"], r["property_address"], r["pin"], r["property_zip"]))
    with open(OUTCSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for r in kept:
            w.writerow(r)

    sha = hashlib.sha256(open(OUTCSV, "rb").read()).hexdigest()
    diag.update({
        "raw_rows_total": total_raw,
        "distinct_pin10_returned": len(by_pin),
        "pin10_universe_missing": diag.get("pin10_universe", 0) - len(by_pin),
        "output_rows": len(kept),
        "superseded_older_year_rows": superseded_older_year,
        "superseded_dup_latest_rows": superseded_dup_latest,
        "pins_multiple_years": pins_multiple_years,
        "pins_multi_distinct_addr_latest": pins_multi_distinct_addr_latest,
        "pins_blank_year": pins_blank_year,
        "output_sha256": sha,
    })
    return diag


def main():
    diag = capture()
    diag.update(derive(diag))
    print(json.dumps(diag, indent=2))
    json.dump(diag, open(os.path.join(OUTDIR, ".capture-diag.json"), "w"), indent=2)
    return diag


if __name__ == "__main__":
    main()
