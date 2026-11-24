#!/usr/bin/env python3
"""SLICE-CONTEXT G1: derive PIN universe, probe field names, write manifest skeleton.

Runs BEFORE any substantive capture. Writes:
  work/universe.json
  source_manifest_context.csv   (probe rows filled; capture rows PENDING)
"""
import csv
import json
import os
import sys
import hashlib
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BASE = "/home/greenknight/ward44-model/dossier-2e/slices/context"
STAGE8 = "/home/greenknight/ward44-model/tables/w44_parcels_stage8.csv"
CHUNK_SIZE = 500
BBOX = (41.92, -87.67, 41.97, -87.63)  # south, west, north, east (charge, literal)

CHICAGO = "https://data.cityofchicago.org/resource"
COOK = "https://datacatalog.cookcountyil.gov/resource"


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def probe(url, params):
    q = urllib.parse.urlencode(params)
    with urllib.request.urlopen(url + "?" + q, timeout=90) as r:
        d = json.loads(r.read().decode("utf-8"))
    if not d:
        return []
    return list(d[0].keys())


def main():
    os.makedirs(os.path.join(BASE, "work"), exist_ok=True)

    pins = []
    with open(STAGE8) as f:
        for row in csv.DictReader(f):
            pins.append(row["pin10"].strip())
    uniq = sorted(set(pins))
    assert all(len(p) == 10 and p.isdigit() for p in uniq), "non-10-digit pin10"
    chunks = [uniq[i:i + CHUNK_SIZE] for i in range(0, len(uniq), CHUNK_SIZE)]
    flat = [p for c in chunks for p in c]
    assert len(flat) == len(set(flat)) == len(uniq), "chunk partition not exact"

    universe = {
        "source": STAGE8,
        "rows": len(pins),
        "distinct_pin10": len(uniq),
        "chunk_size": CHUNK_SIZE,
        "chunk_count": len(chunks),
        "chunks": chunks,
        "derived_at": now(),
    }
    with open(os.path.join(BASE, "work/universe.json"), "w") as f:
        json.dump(universe, f, indent=1)
    print(f"universe: rows={len(pins)} distinct={len(uniq)} chunks={len(chunks)}")

    ts = now()

    # --- PRE-LOCK PROBES ($limit=1, field names only) ---
    probes = []
    p = probe(CHICAGO + "/ydr8-5enu.json", {"$limit": 1})
    probes.append(("PRE-LOCK-PROBE-E", "ydr8-5enu", CHICAGO + "/ydr8-5enu.csv", "$limit=1 (header probe)", ",".join(p)))
    p = probe(CHICAGO + "/85ca-t3if.json", {"$limit": 1})
    probes.append(("PRE-LOCK-PROBE-G", "85ca-t3if", CHICAGO + "/85ca-t3if.csv", "$limit=1 (header probe)", ",".join(p)))
    p = probe(CHICAGO + "/eejr-xtfb.json", {"$limit": 1})
    probes.append(("PRE-LOCK-PROBE-I-BOUND", "jkpc-3pjb", CHICAGO + "/eejr-xtfb.csv",
                   "$limit=1 (header probe; map view jkpc-3pjb -> backing eejr-xtfb)", ",".join(p)))
    p = probe(CHICAGO + "/mex4-ppfc.json", {"$limit": 1})
    probes.append(("PRE-LOCK-PROBE-I-PROJ", "v3a3-hhqn", CHICAGO + "/mex4-ppfc.csv",
                   "$limit=1 (header probe; map view v3a3-hhqn -> backing mex4-ppfc)", ",".join(p)))
    p = probe(COOK + "/55ju-2fs9.json", {"$limit": 1})
    probes.append(("PRE-LOCK-PROBE-J", "55ju-2fs9", COOK + "/55ju-2fs9.csv", "$limit=1 (header probe)", ",".join(p)))
    for name, ds, ep, qt, fields in probes:
        print(f"probe {name} ({ds}): {fields[:120]}")

    s, w, n, e = BBOX
    bbox_poly = (f"POLYGON(({w} {s}, {e} {s}, {e} {n}, {w} {n}, {w} {s}))")

    rows = []
    for name, ds, ep, qt, fields in probes:
        rows.append([name, "CONTEXT", ds, ep, qt, fields, 0, ts, "", "", 1])

    rows.append(["SLICE-E", "CONTEXT", "ydr8-5enu", CHICAGO + "/ydr8-5enu.csv",
                 f"$where=permit_type like '%DEMOLITION%' AND latitude > {s} AND latitude < {n} AND longitude > {w} AND longitude < {e}"
                 "&$select=<fields>&$order=:id&$limit=50000&$offset={offset}",
                 "id,permit_,permit_type,review_type,application_start_date,issue_date,street_number,street_direction,street_name,work_description,reported_cost,ward,community_area,census_tract,latitude,longitude,location,pin_list",
                 "PENDING", ts, "", "", "PENDING"])

    rows.append(["SLICE-F", "CONTEXT", "(none)", "(none)",
                 "DECLARED GAP: no eviction dataset on the Cook County open-data domain; catalog hits are federated NYC/Maryland/Fulton/Connecticut; 'Cook County Evictions 6z8x-wfk4' is a NYC DOI dataset. Not probed (pre-measured 2026-11-24).",
                 "", 0, ts, "", "", 0])

    rows.append(["SLICE-G", "CONTEXT", "85ca-t3if", CHICAGO + "/85ca-t3if.csv",
                 f"$where=latitude > {s} AND latitude < {n} AND longitude > {w} AND longitude < {e}"
                 "&$select=<fields>&$order=:id&$limit=50000&$offset={offset}",
                 "crash_date,latitude,longitude,most_severe_injury,injuries_total,injuries_fatal,crash_type,first_crash_type",
                 "PENDING", ts, "", "", "PENDING"])

    rows.append(["SLICE-H", "CONTEXT", "(aldermanic menu)", "(ATTEMPT)",
                 "ATTEMPT: bounded search (<=3) for a machine-readable aldermanic-menu file; chicago.gov/city/en/depts/obm/supp_info/aldermanic_menu.html returned 404 on 2026-11-24.",
                 "", 0, ts, "", "", 0])

    rows.append(["SLICE-I-TIF-BOUNDARIES", "CONTEXT", "jkpc-3pjb", CHICAGO + "/eejr-xtfb.csv",
                 f"resolved backing dataset eejr-xtfb; $where=intersects(the_geom, '{bbox_poly}')&$select=<fields>&$order=:id&$limit=50000&$offset={{offset}}",
                 "objectid,name,ref,ind,type,use,show,name_trim,sbif,comm_area,wards,approval_d,expiration,shape_leng,shape_area,the_geom",
                 "PENDING", ts, "", "", "PENDING"])

    rows.append(["SLICE-I-TIF-PROJECTS", "CONTEXT", "v3a3-hhqn", CHICAGO + "/mex4-ppfc.csv",
                 "resolved backing dataset mex4-ppfc; $where=tif_district IN ({districts from SLICE-I-TIF-BOUNDARIES})&$select=<fields>&$order=:id&$limit=50000&$offset={offset}",
                 "id,tif_district,project_name,address,developer,project_description,cdc_date,approved_amount,total_project_cost,tif_subsidy_percentage,ward,community_area,latitude,longitude,location",
                 "PENDING", ts, "", "", "PENDING"])

    rows.append(["SLICE-J", "CONTEXT", "55ju-2fs9", COOK + "/55ju-2fs9.csv",
                 "$where=substring(replace(pin,'-',''),1,10) IN ({chunk_pins})&$select=<fields>&$order=:id&$limit=50000&$offset={offset}",
                 "tax_sale_year,pin,classification,township_name,sold_at_sale,tax_amount_offered,penalty_amount_offered,winning_bid_percent,buyer_name,location_1",
                 "PENDING", ts, "", "", "PENDING"])

    header = ["slice_id", "scope", "dataset_id", "endpoint", "query_template", "fields",
              "chunk_count", "captured_at", "file", "sha256", "row_count"]
    with open(os.path.join(BASE, "source_manifest_context.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(f"manifest written: {len(rows)} rows (probe+planned) at {ts}")


if __name__ == "__main__":
    main()
