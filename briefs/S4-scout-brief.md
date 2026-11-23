# BRIEF — W44 STAGE 4 SCOUT (READ-ONLY, DOWNLOADS NOTHING)

You are a discovery scout for demographic data covering Ward 44 (Chicago).
Download no data. Write only to /home/greenknight/ward44-model/deliverables/S4-scout.md.

## Context
- Ward 44 boundary pinned: verified/stage-1/M4-ward44-boundary.geojson (ward 44, 2023- wards).
- Precinct geometry pinned: verified/stage-1/ M1 (2023-2024) and M2 (2025-).
- Census blocks 2020 with ward/tract fields pinned: verified/stage-1/M5-census-blocks-2020.csv
  (38,784 rows; block_full, tract_fips, ward, commarea, zip + geometry).
- Tooling: ~/miniconda/bin/python (pandas, geopandas 1.2.0 available locally — you may use
  it for read-only geometry inspection of PINNED files, but no new data downloads).

## Scout targets (verify endpoints with $limit=2-style probes only)
1. Census API (api.census.gov): exact query URLs for ACS 5-year (latest released vintage)
   block-group tables for Cook County IL covering Ward 44's tracts. Variables wanted:
   B01003 (total pop), B25003 (tenure owner/renter), B19013 (median household income),
   B15003 (education), B08201 (household vehicles), B25024 (building type/units),
   B25064/B25031 (rents). Determine: which vintage is current, the exact state/county
   tract+block-group URL syntax, and whether an API key is required at these volumes.
2. Identify the set of census tract GEOIDs intersecting Ward 44 (use the pinned M5 blocks'
   tract_fips values for ward==44 — reading the pinned CSV is allowed, it is already ours).
   Report the exact tract list and count.
3. Alternative fallback: Census Reporter or nhgis if API blocked — note only, no download.
4. Report tract-to-precinct assignment feasibility: M1 precincts vs block groups — note
   that block-group-to-precinct join will use the same area-overlap method as Stage 1b
   (report any complication you see from the pinned geometry, e.g. block groups spanning
   ward lines).

## Deliverable
Per target: exact URL/endpoint, probe evidence, CONFIRMED/GAP. Plus the tract GEOID list.
Off-list finds: one line each, never fetched.

Close: last line `S4-SCOUT-OK`. Max ~40 turns. No cleanup.
