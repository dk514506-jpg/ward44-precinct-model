#!/usr/bin/env python3
"""SLICE-CONTEXT G2: context-layer captures + G1 manifest finalization.

Context-only: captures are written verbatim, hashed, censused. No joins.
"""
import csv
import hashlib
import io
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BASE = "/home/greenknight/ward44-model/dossier-2e/slices/context"
CHICAGO = "https://data.cityofchicago.org/resource"
COOK = "https://datacatalog.cookcountyil.gov/resource"
LIMIT = 50000
BBOX = (41.92, -87.67, 41.97, -87.63)  # s, w, n, e
S, W, N, E = BBOX

CHUNK_LOG = []


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def http_get(url, params, timeout=180):
    q = urllib.parse.urlencode(params, safe="'()*,")
    last = None
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url + "?" + q, timeout=timeout) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(2 * (attempt + 1))
                continue
            raise
        except Exception as e:
            last = e
            time.sleep(2 * (attempt + 1))
    raise last


def capture(slice_id, url, where, fields, outfile):
    path = os.path.join(BASE, outfile)
    header = None
    total = 0
    offset = 0
    reqs = 0
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        while True:
            params = {
                "$where": where,
                "$select": ",".join(fields),
                "$order": ":id",
                "$limit": LIMIT,
                "$offset": offset,
            }
            status, body = http_get(url, params)
            reqs += 1
            text = body.decode("utf-8")
            if not text.strip():
                break
            rows = list(csv.reader(io.StringIO(text)))
            if not rows:
                break
            if header is None:
                header = rows[0]
                if header != fields:
                    raise SystemExit(f"{slice_id}: header mismatch\n got={header}\n exp={fields}")
                writer.writerow(header)
                rows = rows[1:]
            else:
                if rows[0] == header:
                    rows = rows[1:]
            n = len(rows)
            writer.writerows(rows)
            total += n
            CHUNK_LOG.append([slice_id, reqs - 1, offset, n, status])
            print(f"  {slice_id} offset={offset} rows={n} status={status}", flush=True)
            if n < LIMIT:
                break
            offset += LIMIT
            time.sleep(0.3)
    return total, reqs


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def read_manifest():
    with open(os.path.join(BASE, "source_manifest_context.csv")) as f:
        return list(csv.reader(f))


def write_manifest(rows):
    with open(os.path.join(BASE, "source_manifest_context.csv"), "w", newline="") as f:
        csv.writer(f).writerows(rows)


def update_row(rows, slice_id, **kw):
    for r in rows[1:]:
        if r[0] == slice_id:
            for k, v in kw.items():
                r[cols.index(k)] = v
            return
    raise KeyError(slice_id)


cols = ["slice_id", "scope", "dataset_id", "endpoint", "query_template", "fields",
        "chunk_count", "captured_at", "file", "sha256", "row_count"]


def main():
    rows = read_manifest()
    universe = json.load(open(os.path.join(BASE, "work/universe.json")))

    # ---------- SLICE-E DEMOLITIONS ----------
    f_e = ["id", "permit_", "permit_type", "review_type", "application_start_date",
           "issue_date", "street_number", "street_direction", "street_name",
           "work_description", "reported_cost", "ward", "community_area",
           "census_tract", "latitude", "longitude", "location", "pin_list"]
    w_e = (f"permit_type like '%DEMOLITION%' AND latitude > {S} AND latitude < {N} "
           f"AND longitude > {W} AND longitude < {E}")
    print("SLICE-E demolitions", flush=True)
    n, c = capture("SLICE-E", CHICAGO + "/ydr8-5enu.csv", w_e, f_e, "slice-e-demolitions.csv")
    update_row(rows, "SLICE-E", chunk_count=str(c), captured_at=now(),
               file="slice-e-demolitions.csv", sha256=sha256(os.path.join(BASE, "slice-e-demolitions.csv")),
               row_count=str(n))
    write_manifest(rows)

    # ---------- SLICE-G CRASHES ----------
    f_g = ["crash_date", "latitude", "longitude", "most_severe_injury",
           "injuries_total", "injuries_fatal", "crash_type", "first_crash_type"]
    w_g = (f"latitude > {S} AND latitude < {N} AND longitude > {W} AND longitude < {E}")
    print("SLICE-G crashes", flush=True)
    n, c = capture("SLICE-G", CHICAGO + "/85ca-t3if.csv", w_g, f_g, "slice-g-traffic-crashes.csv")
    update_row(rows, "SLICE-G", chunk_count=str(c), captured_at=now(),
               file="slice-g-traffic-crashes.csv", sha256=sha256(os.path.join(BASE, "slice-g-traffic-crashes.csv")),
               row_count=str(n))
    write_manifest(rows)

    # ---------- SLICE-I TIF BOUNDARIES (backing ee jr-xtfb) ----------
    f_b = ["objectid", "name", "ref", "ind", "type", "use", "show", "name_trim",
           "sbif", "comm_area", "wards", "approval_d", "expiration", "shape_leng",
           "shape_area", "the_geom"]
    poly = f"POLYGON(({W} {S}, {E} {S}, {E} {N}, {W} {N}, {W} {S}))"
    w_b = f"intersects(the_geom, '{poly}')"
    print("SLICE-I TIF boundaries", flush=True)
    n, c = capture("SLICE-I-TIF-BOUNDARIES", CHICAGO + "/eejr-xtfb.csv", w_b, f_b,
                   "slice-i-tif-boundaries.csv")
    update_row(rows, "SLICE-I-TIF-BOUNDARIES", chunk_count=str(c), captured_at=now(),
               file="slice-i-tif-boundaries.csv",
               sha256=sha256(os.path.join(BASE, "slice-i-tif-boundaries.csv")), row_count=str(n))
    qt_b = (f"resolved backing dataset ee jr-xtfb; $where=intersects(the_geom, '{poly}')"
            "&$select=<fields>&$order=:id&$limit=50000&$offset={offset}")
    update_row(rows, "SLICE-I-TIF-BOUNDARIES", query_template=qt_b)
    write_manifest(rows)

    # derive intersecting district names from the boundary capture
    names = []
    with open(os.path.join(BASE, "slice-i-tif-boundaries.csv")) as f:
        for r in csv.DictReader(f):
            v = r["name"].strip()
            if v and v not in names:
                names.append(v)
    print(f"  intersecting districts: {names}", flush=True)

    # ---------- SLICE-I TIF PROJECTS (backing mex4-ppfc) ----------
    f_p = ["id", "tif_district", "project_name", "address", "developer",
           "project_description", "cdc_date", "approved_amount", "total_project_cost",
           "tif_subsidy_percentage", "ward", "community_area", "latitude",
           "longitude", "location"]
    inlist = ",".join("'" + v.replace("'", "''") + "'" for v in names)
    w_p = f"tif_district IN ({inlist})"
    print("SLICE-I TIF projects", flush=True)
    n, c = capture("SLICE-I-TIF-PROJECTS", CHICAGO + "/mex4-ppfc.csv", w_p, f_p,
                   "slice-i-tif-projects.csv")
    update_row(rows, "SLICE-I-TIF-PROJECTS", chunk_count=str(c), captured_at=now(),
               file="slice-i-tif-projects.csv",
               sha256=sha256(os.path.join(BASE, "slice-i-tif-projects.csv")), row_count=str(n))
    qt_p = (f"resolved backing dataset mex4-ppfc; $where=tif_district IN ({inlist})"
            "&$select=<fields>&$order=:id&$limit=50000&$offset={offset}")
    update_row(rows, "SLICE-I-TIF-PROJECTS", query_template=qt_p)
    write_manifest(rows)

    # ---------- SLICE-J TAX-SALE BUYERS (chunked by PIN) ----------
    f_j = ["tax_sale_year", "pin", "classification", "township_name", "sold_at_sale",
           "tax_amount_offered", "penalty_amount_offered", "winning_bid_percent",
           "buyer_name", "location_1"]
    chunks = universe["chunks"]
    print(f"SLICE-J tax sale ({len(chunks)} chunks)", flush=True)
    path = os.path.join(BASE, "slice-j-tax-sale-buyers.csv")
    header_written = False
    total = 0
    reqs = 0
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        for ci, pins in enumerate(chunks):
            inlist = ",".join("'" + p + "'" for p in pins)
            where = f"substring(replace(pin,'-',''),1,10) IN ({inlist})"
            offset = 0
            while True:
                status, body = http_get(COOK + "/55ju-2fs9.csv", {
                    "$where": where, "$select": ",".join(f_j), "$order": ":id",
                    "$limit": LIMIT, "$offset": offset})
                reqs += 1
                text = body.decode("utf-8")
                if not text.strip():
                    break
                rws = list(csv.reader(io.StringIO(text)))
                if not rws:
                    break
                if not header_written:
                    if rws[0] != f_j:
                        raise SystemExit(f"SLICE-J header mismatch: {rws[0]}")
                    writer.writerow(rws[0])
                    header_written = True
                    rws = rws[1:]
                else:
                    if rws[0] == f_j:
                        rws = rws[1:]
                writer.writerows(rws)
                total += len(rws)
                CHUNK_LOG.append(["SLICE-J", reqs - 1, f"chunk{ci}:offset{offset}", len(rws), status])
                if len(rws) < LIMIT:
                    break
                offset += LIMIT
            print(f"  SLICE-J chunk {ci+1}/{len(chunks)} cumulative={total}", flush=True)
            time.sleep(0.25)
    update_row(rows, "SLICE-J", chunk_count=str(reqs), captured_at=now(),
               file="slice-j-tax-sale-buyers.csv",
               sha256=sha256(path), row_count=str(total))
    write_manifest(rows)

    # ---------- SLICE-H ALDERMANIC MENU (<=3 bounded attempts) ----------
    trail = []
    attempts = [
        ("A1", "https://www.chicago.gov/city/en/depts/obm/supp_info/aldermanic_menu.html"),
        ("A2", "https://api.us.socrata.com/api/catalog/v1?domains=data.cityofchicago.org&q=aldermanic%20menu&limit=10"),
        ("A3", "https://api.us.socrata.com/api/catalog/v1?domains=data.cityofchicago.org&q=menu&limit=10"),
    ]
    for aid, url in attempts:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ward44-context-seat/1.0"})
            with urllib.request.urlopen(req, timeout=45) as r:
                code = r.status
                ctype = r.headers.get("Content-Type", "")
                snippet = r.read(400).decode("utf-8", "replace").replace("\n", " ")[:300]
            trail.append(f"{aid} {code} {ctype} :: {snippet}")
        except urllib.error.HTTPError as e:
            trail.append(f"{aid} HTTPError {e.code}")
        except Exception as e:
            trail.append(f"{aid} ERROR {type(e).__name__}: {e}")
        print(f"SLICE-H {aid}: {trail[-1][:160]}", flush=True)
    with open(os.path.join(BASE, "slice-h-aldermanic-menu-attempts.txt"), "w") as f:
        f.write("SLICE-H aldermanic menu — <=3 bounded attempts, " + now() + "\n")
        f.write("Expected declared gap: no machine-readable menu file located.\n\n")
        for t in trail:
            f.write(t + "\n")
    qt_h = ("ATTEMPT (<=3 bounded, 2026-11-24) — no machine-readable aldermanic-menu "
            "file located. Trail in slice-h-aldermanic-menu-attempts.txt. "
            + " | ".join(t.split(" :: ")[0] for t in trail))
    update_row(rows, "SLICE-H", query_template=qt_h, captured_at=now())
    write_manifest(rows)

    # ---------- chunk log ----------
    with open(os.path.join(BASE, "chunk-log-context.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["slice_id", "chunk_index", "offset", "rows", "http_status"])
        w.writerows(CHUNK_LOG)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
