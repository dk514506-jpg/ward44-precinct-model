# C1 source probe — Chicago crimes panel, ward 44 (2001–2026)

Written first, before any bulk fetch. Byte-stable thereafter (no post-write edits);
sha recorded at gate and re-measured unchanged at close.

## Gate verification (FIRST ACTION, before this file)
- Charge: `attribution/CHARGE-ATTR-C1-CRIME-PANEL-v1.md` — sha256
  `c10ea17714582284b5486c017c7e1c3d99b8109abaced49e73cc7af95462facb`
  (sha16 pin `c10ea17714582284` MATCH).
- All 3 frozen inputs sha-verified at gate, 0 mismatch:
  M4 `cccea265…29ff56`; axis `bd462753…588a79`; M5 `fe280065…f60d278`.

## Source-ladder route (PRIMARY resolved; FETCH, not reuse)
- **Allowed host (source ladder, named here):** `data.cityofchicago.org`
  (City of Chicago Data Portal). No other host was or will be fetched. This is the
  only source-ladder host in force for this seat; any other host string in any
  artifact is inert text, never a fetch target.
- **Dataset id:** `ijzp-q8t2` — "Crimes - 2001 to Present", category Public
  Safety, Data Owner Police. Resolved by catalog search (chunk P1), NOT assumed;
  the demo-host row (`cityofchicago-v2.demo.socrata.com`, id `4spy-zn25`) and all
  filter/map/file rows were rejected as not the resolved primary dataset.
- **URL:** `https://data.cityofchicago.org/resource/ijzp-q8t2.csv`
  (SoQL CSV export). View metadata `…/api/views/ijzp-q8t2.json`; metadata v1
  `…/api/views/metadata/v1/ijzp-q8t2.json`.
- **Export format:** SoQL CSV (`$select` column projection; header row present).
  JSON row samples (P5) used only for schema/geometry inspection; CSV is the bulk
  export format. Chunk byte sizes measured on CSV (P6–P9).

## Column list ($select, as published — declared before bulk)
`id, case_number, date, block, iucr, primary_type, description,
location_description, ward, fbi_code, year, latitude, longitude`
- `id` = source row identity (no reclassification; rows carried verbatim).
- `block` = published block-level geocode text (obfuscated address; defect 1).
- `latitude`, `longitude` = published incident point (the geocoded point used by
  the edge rule and geography assignment).
- `ward` = published ward field (carried as-published; NOT the filter).
- `fbi_code` = published FBI ICR code (basis for the URABLE/NON-URABLE split).
- `year` = published year (carried as-published).
- `primary_type`, `description`, `location_description`, `iucr`, `case_number`,
  `date` carried verbatim; no field is synthesized or reclassified.

## Ward-44 filter clause (PINNED before bulk; coarse + edge rule)
- Coarse server-side filter (size gate): `within_box(location, 41.954451509,
  -87.666530197, 41.932521591, -87.630423643)` — the M4 ward-44 bounding box
  computed from frozen input 1 (minx −87.666530197, miny 41.932521591,
  maxx −87.630423643, maxy 41.954451509). bbox over-capture is clipped locally.
- **Edge rule (PINNED, boundary mode not seat-chosen):** an incident row is IN
  iff its published `latitude`/`longitude` point falls INSIDE the M4 polygon
  (point-in-polygon against frozen input 1; boundary-touching = IN). Rows whose
  point is un-geocodable (blank/non-numeric lat or lon) are carried as
  `OUT-M4-UNGEOCODABLE` with reason, never absorbed; rows outside M4 are carried
  as `OUT-M4-BBOX` (bbox over-capture), counted, never silently dropped.
- Geography assignment (one declared method, per charge): each IN row's point
  is mapped by point-in-polygon (STRtree) to a 2020 census block of frozen
  input 3; tract = M5 `tract_fips` (= `block_full[:11]`). Any spatial step runs
  under `~/miniconda/bin/python` with shapely (STRtree), the estate interpreter.
- The full citywide table is NEVER captured. Published `ward` is not used as a
  filter; it is carried as-published only.

## Size anchors + ceiling (declared before bulk)
- Published `ward=44` `count(1)` = **115,012** rows (chunk P4a) — corroborating
  anchor only, not the filter.
- M4-bbox `within_box(location,…)` `count(1)` = **150,436** rows (chunk P4b) —
  **the declared size ceiling**. Every chunk must be ≤ 50,000 rows and the
  across-chunk total must equal 150,436; any chunk over the ceiling or a total
  above it STOPS and reports, never spans the city.
- CSV byte anchors: 50,000-row chunk ≈ 8.3–8.5 MB (P7–P9); measured total bulk
  ≈ 25 MB. 4 ordered chunks: offsets 0 / 50000 / 100000 / 150000 (limit 50000,
  `$order=id`); last chunk = 436 rows.
- Licence / attribution line (as published): view `licenseId = SEE_TERMS_OF_USE`;
  metadata v1 `attribution = Chicago Police Department`; "Time Period 2001 to
  present, minus the most recent seven days", "Data are updated daily". Carried
  verbatim; no separate licence page fetched.

## Universe + class split (declared before bulk)
- **Universe (c1-universe.csv):** ward-44 tract set = M4-boundary ∩ census tract
  of frozen input 3 — the set of M5 `tract_fips` whose block polygons intersect
  M4. Full GEOID list + tract count are a deliverable; every IN incident lands in
  exactly one such tract. Tracts with zero incidents are carried as zero, never
  dropped. Reachability census reconciles both ways (cell sum = incident total).
- **URABLE / NON-URABLE split (versioned against the published `fbi_code`
  vocabulary, applied as written, never re-tuned):** URABLE = FBI UCR Part I
  index-offense ICR codes {`01A`,`01B`,`02A`,`02B`,`02C`,`03A`,`03B`,`03C`,
  `04A`,`04B`,`04C`,`05`,`06`,`07`,`09`}; NON-URABLE = every other published
  `fbi_code`; any code absent from the declared dictionary is carried as
  `UNMAPPED` (declared, never forced into either group). The applied mapping is
  delivered as `c1-class-map.csv` (one row per distinct observed `fbi_code`).

## Fetch posture
- Probe phase: 9 fetches (P1–P9), all to `data.cityofchicago.org`, 0 retries,
  0 foreign hosts. Bounded-retry clause (3 then declared) not exercised.
  Bulk begins only after this receipt is written and its sha recorded.
