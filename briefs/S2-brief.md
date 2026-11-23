# BRIEF — W44-S2: Ward 44 demographic / issue-salience layer

## Objective
Build the demographic and municipal-data layer for the Ward 44 (Chicago Lakeview) electoral model. You are a data-retrieval seat. Download real data, join it to precincts where the geometry allows, and document every estimate as an estimate. No editorializing, no modeling of vote behavior.

## Workspace
- Working dir: /home/greenknight/ward44-model
- Raw files: /home/greenknight/ward44-model/raw/
- Deliverable: /home/greenknight/ward44-model/deliverables/S2-demographics.md
- Python available at ~/miniconda/bin/python (default python3 lacks numpy/pandas).

## What to retrieve

### A. Demographics, Ward 44 at the finest available geography
1. ACS 5-year (latest available) tables at block-group level for tracts covering Ward 44: population, age, tenure (owner/renter), household income, education, vehicles available, housing type. Census API (api.census.gov) needs no key for small batches; the 2023 ward-precinct boundary files let you spatially assign block groups.
2. Ward 44 boundary: Chicago Data Portal ward boundaries dataset (2023 wards). Export GeoJSON clipped to ward 44.

### B. Municipal issue-salience signals (all from Chicago Open Data / Cook County, all Socrata-downloadable)
3. 311 service requests, last 24 months, filtered to Ward 44 (ward field exists in the dataset): counts by type by precinct-proxy (use community area + lat/lon; note precinct-level join needs the shapefile from S1 — if not yet present, aggregate to a ~500m grid instead and say so).
4. Crime incidents (Chicago data portal), 24 months, Ward 44, by type.
5. Active Traffic Authority / CDOT infrastructure: bike lanes, speed humps, 4550-night parking — whatever the portal exposes for the ward.
6. Building permits, 24 months, Ward 44.
7. Cook County Assessor parcel data for the ward: building class mix (single-family / multi / commercial), assessed values.

### C. Ward institutional layer
8. List of active neighborhood associations / block clubs in Ward 44 with URLs (Lakeview Citizens' Council branches etc.) — names + URLs + one-line description only, from their own sites.

## Method
- curl against Socrata endpoints (data.cityofchicago.org/resource/<id>.csv?$where=...). If a dataset id is unknown, search the portal's catalog API: https://api.us.socrata.com/api/catalog/v1?domains=data.cityofchicago.org&q=<query>
- Python (~/miniconda/bin/python) with pandas available for any aggregation; keep joins simple and documented.
- Label every derived figure `ESTIMATE: <method>` and every measured figure with its source file + row count. Never backfill a missing number.

## Acceptance (self-check before close)
- [ ] raw/ contains downloaded artifacts for each attempted item, or dated GAP entries with search trail
- [ ] S2-demographics.md: per item — source URL, retrieval date, sha256, row count, and ESTIMATE/MEASURED label on every figure
- [ ] No vote-behavior modeling, no messaging recommendations — data layer only

## Close
Append `S2-OK` as the last line of S2-demographics.md only when complete.
