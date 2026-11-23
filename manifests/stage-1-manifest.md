# STAGE 1 RETRIEVAL MANIFEST (locked 2026-11-23)
# Sources verified by S1-scout (deliverables/S1-scout.md, gate PASS — orchestrator
# re-probed counts 21/21/41 and 2025 metadata 2026-11-23).
# The seat downloads EXACTLY these items to raw/stage-1/ and nothing else.
# Off-manifest findings are reported, never fetched.

M1  6piy-vbxa  SHAPEFILE  "Boundaries - Ward Precincts (2023-2024)"
    https://data.cityofchicago.org/api/geospatial/6piy-vbxa?method=export&format=Shapefile
    expect: zip, contains .shp/.dbf/.prj; ~1291 features; W44 = 21 features
    governs: 2023 municipal gen, 2023 runoff, 2024 gen + March 2024 referenda

M2  i8fv-xe4b  SHAPEFILE  "Boundaries - Ward Precincts (2025-)"
    https://data.cityofchicago.org/api/geospatial/i8fv-xe4b?method=export&format=Shapefile
    expect: zip; ~1291 features; W44 = 21 features; NOTE W44 pct 4/8 recut
    governs: 2026 primary onward incl. Nov 2026 ballot measures

M3  nvke-umup  SHAPEFILE  "Boundaries - Ward Precincts (2013-2022)"  [LEGACY]
    https://data.cityofchicago.org/api/geospatial/nvke-umup?method=export&format=Shapefile
    expect: zip; ~2069 features; W44 = 41 features; key column full_text
    governs: 2019 municipal, 2020 general. LEGACY — never join to M1/M2 keys.

M4  p293-wvbd  GEOJSON    "Boundaries - Wards (2023-)"
    https://data.cityofchicago.org/resource/p293-wvbd.geojson?$where=ward='44'
    expect: FeatureCollection, exactly 1 feature (ward 44)

M5  3aji-w8h2  CSV        "Boundaries - Census Blocks - 2020" (crosswalk substrate)
    https://data.cityofchicago.org/resource/3aji-w8h2.csv?$select=the_geom,block_full,tract_fips,ward,commarea,zip
    expect: ~38784 rows tabular (geometry included for overlay); if response
    exceeds 200MB use $limit/$offset paging in 10000-row chunks

M6  b256-p53y  METADATA   "Change Notice: Ward Precincts - 11/22/2024"
    https://data.cityofchicago.org/api/views/b256-p53y.json
    expect: JSON; read description fully; units-only correction note

## Acceptance (gate)
- raw/stage-1/ contains exactly M1-M6 (no extra downloads)
- sha256 for each file in deliverables/S1-census.md
- feature/row counts within expected bounds above
- census.md lists per item: URL, retrieval date, sha256, size, count
- gaps declared with search trail, never backfilled
