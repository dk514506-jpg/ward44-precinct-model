#!/usr/bin/env python3
"""Derive distinct 11-char tract GEOIDs from the verified stage-4 blockgroup table.

Read-only against /home/greenknight/ward44-model/tables/acs_2024_blockgroups.csv.
Writes only inside slices/census/.
"""
import csv
import os
import sys

SRC = "/home/greenknight/ward44-model/tables/acs_2024_blockgroups.csv"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "geoids_tracts.csv")

tracts = set()
rows = 0
with open(SRC, newline="") as fh:
    reader = csv.DictReader(fh)
    for row in reader:
        rows += 1
        g = (row.get("geoid") or "").strip()
        if len(g) < 11:
            continue
        # state(2) + county(3) + tract(6) = first 11 chars
        tracts.add(g[:11])

tracts = sorted(tracts)
print(f"input_rows={rows}")
print(f"distinct_tract_geoids={len(tracts)}")
print("tract_geoids=" + ",".join(tracts))

with open(OUT, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["tract_geoid", "state", "county", "tract"])
    for t in tracts:
        w.writerow([t, t[:2], t[2:5], t[5:11]])
print(f"wrote={OUT}")
print(f"key_env_present={'SET' if os.environ.get('CENSUS_API_KEY') else 'UNSET'}")
