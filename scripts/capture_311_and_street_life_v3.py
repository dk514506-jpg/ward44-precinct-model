#!/usr/bin/env python3
"""WP35-3 (P35-W2): batched Socrata 311 capture (v6vf-nfxy, 2019-2026, ward 44)
+ dual-window crime spatial join against site/data/precincts.geojson
+ deterministic sr_type bucket rollup + independent P35-W1 disjoint audit.

Single batched invocation per TOKEN-COST-PINS #3 (pagination + spatial joins).
Writes ONLY under attribution/captures/enrichment-v3/.
"""
import csv
import datetime
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "attribution/captures/enrichment-v3")
URL = "https://data.cityofchicago.org/resource/v6vf-nfxy.json"
SELECT = ("sr_number,sr_type,sr_short_code,created_department,status,created_date,"
          "closed_date,street_address,latitude,longitude,ward")
WHERE0 = "ward='44' AND created_date >= '2019-01-01T00:00:00'"
LIMIT = 50000
CSV_PATH = os.path.join(OUT, "chicago-311-ward44-2019-2026.csv")
RESUME_PATH = os.path.join(OUT, "socrata-311-resume.json")
RECEIPT_PATH = os.path.join(OUT, "chicago-311-capture-receipt-v3.json")
STREETLIFE_PATH = os.path.join(OUT, "precinct-street-life-v3.json")
AUDIT_PATH = os.path.join(OUT, "p35w1-disjoint-audit-v3.json")
CRIME_PATH = os.path.join(BASE, "attribution/captures/crime-panel-v1/c1-incidents-ward44.csv")
PRECINCT_PATH = os.path.join(BASE, "site/data/precincts.geojson")
RESOLVED_PATH = os.path.join(OUT, "parcel-master-resolved-v3.csv")
PARCEL_AUDIT_PATH = os.path.join(OUT, "parcel-resolution-audit-v3.json")
POIS_PATH = os.path.join(OUT, "ward-pois-v3.json")

BUCKETS = ["street_paving_potholes", "street_lights_signals", "trees_landscaping_forestry",
           "sanitation_rodents_alleys", "sidewalks_curbs_viaducts", "water_sewer_drainage",
           "building_housing_complaints", "other_city_services"]

KEYWORD_MAP = [
    ("graffiti", "other_city_services"),
    ("sewer", "water_sewer_drainage"),
    ("catch basin", "water_sewer_drainage"),
    ("flood", "water_sewer_drainage"),
    ("hydrant", "water_sewer_drainage"),
    ("water", "water_sewer_drainage"),
    ("drain", "water_sewer_drainage"),
    ("leak", "water_sewer_drainage"),
    ("traffic signal", "street_lights_signals"),
    ("traffic light", "street_lights_signals"),
    ("street light", "street_lights_signals"),
    ("alley light", "street_lights_signals"),
    ("streetlight", "street_lights_signals"),
    ("light pole", "street_lights_signals"),
    ("lamp", "street_lights_signals"),
    ("signal", "street_lights_signals"),
    ("tree", "trees_landscaping_forestry"),
    ("landscape", "trees_landscaping_forestry"),
    ("forestry", "trees_landscaping_forestry"),
    ("bush", "trees_landscaping_forestry"),
    ("hedge", "trees_landscaping_forestry"),
    ("sidewalk", "sidewalks_curbs_viaducts"),
    ("curb", "sidewalks_curbs_viaducts"),
    ("viaduct", "sidewalks_curbs_viaducts"),
    ("pothole", "street_paving_potholes"),
    ("paving", "street_paving_potholes"),
    ("resurfac", "street_paving_potholes"),
    ("street condition", "street_paving_potholes"),
    ("street defect", "street_paving_potholes"),
    ("street maintenance", "street_paving_potholes"),
    ("asphalt", "street_paving_potholes"),
    ("sanitation", "sanitation_rodents_alleys"),
    ("garbage", "sanitation_rodents_alleys"),
    ("refuse", "sanitation_rodents_alleys"),
    ("trash", "sanitation_rodents_alleys"),
    ("rodent", "sanitation_rodents_alleys"),
    ("rat ", "sanitation_rodents_alleys"),
    ("mice", "sanitation_rodents_alleys"),
    ("alley", "sanitation_rodents_alleys"),
    ("dump", "sanitation_rodents_alleys"),
    ("litter", "sanitation_rodents_alleys"),
    ("dirty", "sanitation_rodents_alleys"),
    ("building", "building_housing_complaints"),
    ("housing", "building_housing_complaints"),
    ("vacant", "building_housing_complaints"),
    ("construction", "building_housing_complaints"),
    ("zoning", "building_housing_complaints"),
    ("apartment", "building_housing_complaints"),
    ("landlord", "building_housing_complaints"),
    ("heat", "building_housing_complaints"),
    ("property", "building_housing_complaints"),
    ("code violation", "building_housing_complaints"),
    ("sign", "other_city_services"),
    ("street", "street_paving_potholes"),
]


def iso_now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def classify(sr_type):
    t = (sr_type or "").lower()
    for kw, bucket in KEYWORD_MAP:
        if kw in t:
            return bucket
    return "other_city_services"


# ---------------------------------------------------------------- 311 capture
def fetch_page(where, attempts=4):
    params = {"$select": SELECT, "$where": where, "$order": "sr_number",
              "$limit": str(LIMIT)}
    url = URL + "?" + urllib.parse.urlencode(params)
    last_err = None
    for i in range(attempts):
        try:
            req = urllib.request.Request(url, headers={
                "Accept": "application/json",
                "User-Agent": "ward44-wp35-3/1.0 (research capture)"})
            t0 = time.time()
            with urllib.request.urlopen(req, timeout=120) as resp:
                body = resp.read()
                status = resp.status
            rows = json.loads(body)
            return {"rows": rows, "status": status, "url": url,
                    "elapsed_s": round(time.time() - t0, 2),
                    "attempts_used": i + 1, "error": None}
        except Exception as e:  # noqa: BLE001 - receipt records the failure text
            last_err = f"{type(e).__name__}: {e}"
            if i < attempts - 1:
                time.sleep(2 * (i + 1))
    return {"rows": [], "status": None, "url": url, "elapsed_s": None,
            "attempts_used": attempts, "error": last_err}


def capture_311():
    started = iso_now()
    pages_log = []
    rows_total = 0
    created_min = None
    created_max = None
    wards = set()
    fieldnames = SELECT.split(",")

    max_sr = None
    if os.path.exists(RESUME_PATH):
        try:
            with open(RESUME_PATH) as fh:
                st = json.load(fh)
            max_sr = st.get("max_sr_number") or None
            rows_total = int(st.get("rows_written", 0))
            created_min = st.get("created_date_min")
            created_max = st.get("created_date_max")
            pages_log = st.get("pages_log", [])
        except Exception:
            max_sr = None

    append = os.path.exists(CSV_PATH) and max_sr is not None
    mode = "a" if append else "w"
    with open(CSV_PATH, mode, newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, extrasaction="ignore")
        if not append:
            writer.writeheader()
        while True:
            where = WHERE0 if max_sr is None else f"({WHERE0}) AND sr_number > '{max_sr}'"
            res = fetch_page(where)
            page_no = len(pages_log) + 1
            if res["error"] is not None and not res["rows"]:
                pages_log.append({"page": page_no, "http_status": res["status"],
                                  "rows": 0, "max_sr_number": max_sr,
                                  "attempts_used": res["attempts_used"],
                                  "elapsed_s": res["elapsed_s"], "error": res["error"]})
                with open(RESUME_PATH, "w") as rf:
                    json.dump({"max_sr_number": max_sr,
                               "pages_completed": page_no - 1,
                               "rows_written": rows_total,
                               "created_date_min": created_min,
                               "created_date_max": created_max,
                               "csv_path": CSV_PATH, "updated_at": iso_now(),
                               "pages_log": pages_log}, rf, indent=1)
                return {"started": started, "finished": iso_now(), "pages_log": pages_log,
                        "rows_total": rows_total, "created_date_min": created_min,
                        "created_date_max": created_max, "wards": sorted(wards),
                        "failed": True, "error": res["error"]}
            for r in res["rows"]:
                writer.writerow({k: r.get(k, "") for k in fieldnames})
                cd = r.get("created_date") or ""
                if cd:
                    created_min = cd if created_min is None else min(created_min, cd)
                    created_max = cd if created_max is None else max(created_max, cd)
                wards.add(str(r.get("ward", "")))
            rows_total += len(res["rows"])
            if res["rows"]:
                max_sr = res["rows"][-1].get("sr_number", max_sr)
            pages_log.append({"page": page_no, "http_status": res["status"],
                              "rows": len(res["rows"]), "max_sr_number": max_sr,
                              "attempts_used": res["attempts_used"],
                              "elapsed_s": res["elapsed_s"], "error": res["error"]})
            with open(RESUME_PATH, "w") as rf:
                json.dump({"max_sr_number": max_sr, "pages_completed": page_no,
                           "rows_written": rows_total,
                           "created_date_min": created_min,
                           "created_date_max": created_max,
                           "csv_path": CSV_PATH, "updated_at": iso_now(),
                           "pages_log": pages_log}, rf, indent=1)
            if len(res["rows"]) < LIMIT:
                break
    return {"started": started, "finished": iso_now(), "pages_log": pages_log,
            "rows_total": rows_total, "created_date_min": created_min,
            "created_date_max": created_max, "wards": sorted(wards),
            "failed": False, "error": None}


# ------------------------------------------------------------- spatial join
def load_precincts():
    from shapely.geometry import shape
    from shapely.prepared import prep
    with open(PRECINCT_PATH) as fh:
        gj = json.load(fh)
    prepared = []
    for feat in gj["features"]:
        wp = str(feat["properties"]["ward_precinct"])
        geom = shape(feat["geometry"])
        prepared.append((wp, prep(geom), geom.bounds))
    return [p[0] for p in prepared], prepared


def locate(lat_s, lon_s, prepared):
    try:
        lat = float(lat_s)
        lon = float(lon_s)
    except (TypeError, ValueError):
        return None
    if not (-90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0):
        return None
    from shapely.geometry import Point
    pt = Point(lon, lat)
    for wp, pg, (minx, miny, maxx, maxy) in prepared:
        if minx <= lon <= maxx and miny <= lat <= maxy and pg.covers(pt):
            return wp
    return "__OUTSIDE__"


def main():
    t_start = time.time()
    os.makedirs(OUT, exist_ok=True)

    cap = capture_311()

    receipt = {
        "endpoint": URL,
        "projection": SELECT,
        "where_base": WHERE0,
        "order": "sr_number",
        "limit_per_page": LIMIT,
        "pagination": "per-page max(sr_number) cursor -> socrata-311-resume.json",
        "capture": cap,
        "output_csv": CSV_PATH,
        "output_csv_sha256": sha256_file(CSV_PATH) if os.path.exists(CSV_PATH) else None,
        "fallback_used": False,
        "fallback_note": ("live capture completed from endpoint; local-cache fallback not needed"
                          if not cap["failed"] else
                          "live capture failed after retries; partial CSV + resume cursor preserved for continuation"),
        "generated_at": iso_now(),
        "generator": "scripts/capture_311_and_street_life_v3.py",
    }
    with open(RECEIPT_PATH, "w") as fh:
        json.dump(receipt, fh, indent=1)

    prepared_ids, prepared = load_precincts()
    precincts = sorted(set(prepared_ids))

    # ---- 311 spatial + buckets
    n311 = 0
    miss311 = 0
    out311 = 0
    per311 = {p: {b: 0 for b in BUCKETS} for p in precincts}
    bucket_totals = {b: 0 for b in BUCKETS}
    sr_freq = {}
    if os.path.exists(CSV_PATH):
        with open(CSV_PATH, newline="") as fh:
            for row in csv.DictReader(fh):
                n311 += 1
                st = row.get("sr_type", "")
                sr_freq[st] = sr_freq.get(st, 0) + 1
                b = classify(st)
                bucket_totals[b] += 1
                wp = locate(row.get("latitude"), row.get("longitude"), prepared)
                if wp is None:
                    miss311 += 1
                elif wp == "__OUTSIDE__":
                    out311 += 1
                else:
                    per311[wp][b] += 1

    # ---- crime dual windows
    crime = {"full_panel_2001_2026": {"rows": 0, "matched": 0,
                                      "missing_coordinates": 0,
                                      "outside_polygon": 0},
             "aligned_2019_2026": {"rows": 0, "matched": 0,
                                   "missing_coordinates": 0,
                                   "outside_polygon": 0}}
    per_crime = {p: {"full_panel_2001_2026": 0, "aligned_2019_2026": 0}
                 for p in precincts}
    with open(CRIME_PATH, newline="") as fh:
        rdr = csv.DictReader(fh)
        for row in rdr:
            try:
                year = int(float(row.get("year") or 0))
            except ValueError:
                year = 0
            wp = locate(row.get("latitude"), row.get("longitude"), prepared)
            for win in ("full_panel_2001_2026",
                        "aligned_2019_2026" if year >= 2019 else None):
                if win is None:
                    continue
                crime[win]["rows"] += 1
                if wp is None:
                    crime[win]["missing_coordinates"] += 1
                elif wp == "__OUTSIDE__":
                    crime[win]["outside_polygon"] += 1
                else:
                    crime[win]["matched"] += 1
                    per_crime[wp][win] += 1

    street_life = {
        "generated_from": ["attribution/captures/enrichment-v3/chicago-311-ward44-2019-2026.csv",
                           "attribution/captures/crime-panel-v1/c1-incidents-ward44.csv",
                           "site/data/precincts.geojson"],
        "ward": 44,
        "precincts_expected": [f"44{str(i).zfill(3)}" for i in range(1, 22)],
        "precincts_found": precincts,
        "generated_at": iso_now(),
        "generator": "scripts/capture_311_and_street_life_v3.py",
        "capture_receipt": "chicago-311-capture-receipt-v3.json",
        "requests_311_2019_2026": {
            "rows": n311,
            "created_date_min": cap.get("created_date_min"),
            "created_date_max": cap.get("created_date_max"),
            "matched_to_precinct": n311 - miss311 - out311,
            "unmatched_out_of_ward_polygon_count": miss311 + out311,
            "unmatched_breakdown": {"missing_coordinates": miss311,
                                    "outside_polygon": out311},
        },
        "crime_windows": {
            "full_panel_2001_2026": {
                **crime["full_panel_2001_2026"],
                "unmatched_out_of_ward_polygon_count":
                    crime["full_panel_2001_2026"]["missing_coordinates"]
                    + crime["full_panel_2001_2026"]["outside_polygon"],
            },
            "aligned_2019_2026": {
                **crime["aligned_2019_2026"],
                "unmatched_out_of_ward_polygon_count":
                    crime["aligned_2019_2026"]["missing_coordinates"]
                    + crime["aligned_2019_2026"]["outside_polygon"],
            },
        },
        "unmatched_out_of_ward_polygon_count": {
            "311_2019_2026": miss311 + out311,
            "crime_full_panel_2001_2026":
                crime["full_panel_2001_2026"]["missing_coordinates"]
                + crime["full_panel_2001_2026"]["outside_polygon"],
            "crime_aligned_2019_2026":
                crime["aligned_2019_2026"]["missing_coordinates"]
                + crime["aligned_2019_2026"]["outside_polygon"],
        },
        "sr_type_bucket_counts": bucket_totals,
        "sr_type_classification_rules": {
            "method": "deterministic first-match ordered keyword map on lowercased sr_type; fallback other_city_services",
            "keyword_map": [{"keyword": k, "bucket": b} for k, b in KEYWORD_MAP],
            "bucket_order": BUCKETS,
            "note": ("'graffiti' intentionally classified to other_city_services "
                     "(ambiguity recorded in OPEN items); 'sign' -> other_city_services; "
                     "generic 'street' -> street_paving_potholes only after all specific rules"),
        },
        "sr_type_frequency_top30": dict(sorted(sr_freq.items(), key=lambda kv: -kv[1])[:30]),
        "sr_type_distinct_count": len(sr_freq),
        "precinct_rolls": {
            p: {
                "requests_311_2019_2026": sum(per311[p].values()),
                "requests_311_by_bucket": per311[p],
                "crime_full_panel_2001_2026": per_crime[p]["full_panel_2001_2026"],
                "crime_aligned_2019_2026": per_crime[p]["aligned_2019_2026"],
            } for p in precincts
        },
    }
    with open(STREETLIFE_PATH, "w") as fh:
        json.dump(street_life, fh, indent=1)

    # ------------------------------------------------- P35-W1 disjoint audit
    checks = []
    with open(RESOLVED_PATH, newline="") as fh:
        rdr = csv.reader(fh)
        header = next(rdr)
        rows = list(rdr)
    expected_header = ["poly_id", "pin10", "ward_precinct", "class_code", "class_bucket",
                       "building_class_v3", "unit_band", "unit_count",
                       "commercial_unit_count", "unit_source", "pin10_dup"]
    checks.append({"check": "parcel_rows_eq_5230", "expected": 5230,
                   "measured": len(rows), "result": "PASS" if len(rows) == 5230 else "FAIL"})
    bi = header.index("unit_band") if "unit_band" in header else -1
    bands = [r[bi] for r in rows] if bi >= 0 else []
    n_unknown = sum(1 for b in bands if b == "UNKNOWN")
    checks.append({"check": "residual_unknown_le_200", "expected": "<=200",
                   "measured": n_unknown, "result": "PASS" if n_unknown <= 200 else "FAIL"})
    checks.append({"check": "exact_11_column_contract", "expected": ",".join(expected_header),
                   "measured": ",".join(header),
                   "result": "PASS" if header == expected_header else "FAIL"})
    legacy = {"three-flat", "single family", "duplex", "4-6"}
    vocab = {"1_UNIT", "2_6_UNITS", "7_19_UNITS", "20_49_UNITS", "50_PLUS_UNITS",
             "0_COMMERCIAL_NONRES", "0_INSTITUTIONAL_EXEMPT", "0_VACANT_PARCEL", "UNKNOWN"}
    n_legacy = sum(1 for b in bands if b in legacy)
    n_off_vocab = sum(1 for b in bands if b not in vocab)
    checks.append({"check": "zero_legacy_band_labels",
                   "expected": "0 rows with unit_band in {three-flat, single family, duplex, 4-6}",
                   "measured": n_legacy, "measured_off_vocab_total": n_off_vocab,
                   "result": "PASS" if n_legacy == 0 and n_off_vocab == 0 else "FAIL"})

    with open(PARCEL_AUDIT_PATH) as fh:
        pa = json.load(fh)
    overlap_rows = (pa.get("overlap_reconciliation") or {}).get("rows") or []
    checks.append({"check": "overlap_reconciliation_48_rows", "expected": 48,
                   "measured": len(overlap_rows),
                   "result": "PASS" if len(overlap_rows) == 48 else "FAIL"})

    with open(POIS_PATH) as fh:
        pois = json.load(fh)
    cats = pois.get("categories") or {}
    counts = pois.get("counts_by_category") or {}
    six = ["cta_station", "park", "community_center", "grocery_store",
           "movie_theater", "game_hall"]
    non_empty = {c: len(cats.get(c) or []) for c in six}
    checks.append({"check": "six_categories_non_empty",
                   "expected": "all 6 > 0", "measured": non_empty,
                   "result": "PASS" if all(v > 0 for v in non_empty.values())
                             and all(counts.get(c, 0) > 0 for c in six)
                             else "FAIL"})
    gh = cats.get("game_hall") or []
    gh_ok = all(str(g.get("license_code")) == "1056" for g in gh) and len(gh) > 0
    checks.append({"check": "game_hall_license_code_1056_strict",
                   "expected": "all license_code=='1056'",
                   "measured": [g.get("license_code") for g in gh],
                   "result": "PASS" if gh_ok else "FAIL"})
    blocklist = pois.get("excluded_blocklist_audit") or []
    checks.append({"check": "excluded_blocklist_audit_non_empty", "expected": ">0",
                   "measured": len(blocklist),
                   "result": "PASS" if len(blocklist) > 0 else "FAIL"})
    pii_hits = []
    pii_keys = ("owner", "donor", "email", "phone")

    def scan(node, path="$"):
        if isinstance(node, dict):
            for k, v in node.items():
                lk = str(k).lower()
                if lk.startswith("contact_") or lk in pii_keys:
                    pii_hits.append(f"{path}.{k}")
                scan(v, f"{path}.{k}")
        elif isinstance(node, list):
            for i, v in enumerate(node):
                scan(v, f"{path}[{i}]")

    scan(pois)
    checks.append({"check": "zero_pii_keys", "expected": 0, "measured": len(pii_hits),
                   "hits": pii_hits[:10],
                   "result": "PASS" if not pii_hits else "FAIL"})

    audit = {"generated_at": iso_now(),
             "generator": "scripts/capture_311_and_street_life_v3.py",
             "subject": "P35-W1 outputs in attribution/captures/enrichment-v3/",
             "method": "independent re-measurement from disk (seat self-reports ignored)",
             "checks": checks,
             "all_pass": all(c["result"] == "PASS" for c in checks)}
    with open(AUDIT_PATH, "w") as fh:
        json.dump(audit, fh, indent=1)

    print(json.dumps({
        "capture_rows": cap["rows_total"],
        "pages": len(cap["pages_log"]),
        "created_min": cap["created_date_min"],
        "created_max": cap["created_date_max"],
        "capture_failed": cap["failed"],
        "csv_sha256": receipt["output_csv_sha256"],
        "rows_311_scanned": n311,
        "unmatched_311": {"missing": miss311, "outside": out311},
        "crime": crime,
        "bucket_totals": bucket_totals,
        "precincts_covered": {p: sum(per311[p].values()) for p in precincts},
        "crime_per_precinct": {p: per_crime[p] for p in precincts},
        "audit_checks": checks,
        "audit_all_pass": audit["all_pass"],
        "elapsed_s": round(time.time() - t_start, 2),
    }, indent=1))


if __name__ == "__main__":
    main()
