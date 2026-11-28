# B1 source probe — City of Chicago building footprints, ward 44

Written first, before any bulk fetch. Byte-stable thereafter (no post-write edits);
sha recorded at gate and re-measured unchanged at close.

## Gate verification (FIRST ACTION, before this file)
- Charge: `attribution/CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1.md` — sha256
  `8dd5149d1f0f0fb8a7fbc1b958cc470358e54ac0764f41d69969c1e1b1bfeb8a`
  (sha16 pin `8dd5149d1f0f0fb8` MATCH).
- All 3 frozen inputs sha-verified at gate, 0 mismatch:
  M4 `cccea265…29ff56`; axis `bd462753…588a79`; e13 `84c6c79b…cd16d662`.
- N4 dependency GATED (parcel-geometry-v1 close STAGED→EXECUTED,
  `area_m2` in EPSG:6454 present) — items 3 and 4 are not deferred.

## Source-ladder route (PRIMARY resolved; FETCH, not reuse)
- **Allowed host (source ladder, named here):** `data.cityofchicago.org`
  (City of Chicago Data Portal). No other host was or will be fetched; the
  `datacatalog.cookcountyil.gov` line below is an inert provenance citation,
  not a fetch target.
- **Dataset id:** `syp8-uezg` — "Building Footprints", category Buildings,
  Data Owner "Buildings", attribution `City of Chicago`.
- **URL:** `https://data.cityofchicago.org/resource/syp8-uezg.json`
  (SoQL JSON with `the_geom` multipolygon); metadata at
  `https://data.cityofchicago.org/api/views/syp8-uezg.json` and
  `https://data.cityofchicago.org/api/views/metadata/v1/syp8-uezg.json`.
- **Ward-clipped query (REQUIRED; full-county unconditional file forbidden):**
  `within_box(the_geom,41.954451509,-87.666530197,41.932521591,-87.630423643)`
  — the M4 ward-44 bounding box computed from the frozen boundary
  (minx −87.666530197, miny 41.932521591, maxx −87.630423643,
  maxy 41.954451509). bbox over-capture is clipped locally to M4 at build time.
- **Format:** SoQL JSON, `the_geom` GeoJSON MultiPolygon (geographic CRS);
  all metric work reprojected to EPSG:6454 (NAD83(2011) Illinois East, metres).

## Size anchors (declared before bulk)
- Ward-bbox `count(1)` = **9,675** footprint features (chunk row P4; pinned
  as the layer's own in-ward query feature count). A whole-county
  unconditional download would be orders of magnitude larger and is forbidden.
- Probe sample = 5 rows (chunk row P5), 5,484 bytes.

## License / attribution line
- As published: `licenseId = SEE_TERMS_OF_USE`, metadata "See Terms of Use",
  `attribution = City of Chicago`. City of Chicago open-data portal; use with
  attribution to the City of Chicago is permitted. No non-compliant condition
  arises; defect-ledger 3 NOT-DONE-SOURCE is not triggered. This line is
  carried verbatim; no separate license page was fetched.

## Height / year columns as-published (absence declared)
- Year column `year_built` present; story columns `stories` and `no_stories`
  present. Both carried as-published, no modeling or unit conversion.
- **No explicit building-height column exists** in this layer — height
  absence is declared; no height is synthesized from stories.

## Join field verified on sample (before any bulk)
- Join rule: footprint `the_geom` centroid → N4 parcel whose polygon covers
  the centroid → N4 `pin10`.
- Sample (first 5 ward-bbox rows, chunk P5): 2/5 centroids lie inside M4 and
  both hit exactly one N4 `pin10` (`1420225015`, `1420424006`); the other 3
  are bbox over-capture outside M4 (correctly excluded by the M4 clip).
  PIN joinability is VERIFIED; no NOT-DONE-SOURCE condition arises.
- Duplicate-key field: `bldg_id` present on every row and used for the exact
  dedupe census at build time.

## Downloaded-source sha256 (probe download)
- Probe sample `probe/ward-sample.json` (5 rows, 5,484 bytes) sha256
  `5ad8c28404e95a512320fd0de37d58dfdda93fb89cc3cacbc06934df41bd69d5`
  (chunk row P5). The ward-bbox bulk source sha256 is recorded at bulk in
  `chunk-log.csv` and the close.

## Vintage caveat
- Metadata customFields: Time Period "Current as of August 2015",
  Frequency "Data are updated as needed". `rowsUpdatedAt` = 1439602534
  (2015-08-15). Footprint geometry is 2015-vintage against a 2021 N4 parcel
  layer and a 2026 PIN universe; the close carries this as a basis caveat
  (defect ledger 1).

## Fetch posture
- Probe phase: 5 fetches, all to `data.cityofchicago.org` (chunk rows P1–P5),
  0 retries, 0 foreign hosts. Bulk begins only after this receipt is written.
  Bounded-retry clause (3, then declared) has not been exercised.
