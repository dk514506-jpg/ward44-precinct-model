# N4 source probe — Cook County ward-44 parcel geometry (REUSE-FIRST resolution)

Written first, before any bulk operation. Byte-stable thereafter (no post-write edits).

## Gate verification (FIRST ACTION, before this file)
- Charge: `attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md` — sha256
  `fb7c84d7010a2629a4e6a39dd5ace1788ee60f73440312dff856209ea593d39f`
  (sha16 pin `fb7c84d7010a2629` MATCH).
- All 6 frozen inputs + 2 spatial dependencies sha-verified at gate, 0 mismatch:
  M4 `cccea265…29ff56`; t13 `86b8d74c…fea65476`; axis `bd462753…588a79`;
  addresses `95be4f54…6532397b`; e13 `84c6c79b…cd16d662`;
  P1-ward `ad5624e6…5e69c74`; P1-parent `ee9c1a74…3463dd5`;
  M2 `32eb5cfd…0828fd`.

## Resolved route: REUSE (P1 layer resolves at gate; NO bulk fetch)
- **Decision:** the pinned stage-8 P1 ward extract resolves byte-for-byte at
  disk. Per the charge's REUSE-FIRST clause, NO network fetch is performed,
  the ladder is not entered, and this receipt records the reuse route.
- **Inert provenance citation (NOT fetched, NOT resolved this session):**
  host `datacatalog.cookcountyil.gov`; dataset id `77tz-riq7`;
  resource URL `https://datacatalog.cookcountyil.gov/resource/77tz-riq7.geojson`;
  charge's pinned query: `$select=pin10,pinu,parceltype,the_geom` with
  `within_box(the_geom,41.97,-87.67,41.92,-87.63)` (ward-clipped only; the
  unconditional full-county file is forbidden).
- **Resolved local artifact:** `raw/stage-8/P1-parcels-2021-ward.geojson`
  (5,230 polygon features / 5,137 distinct `pin10`), sha256
  `ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74`
  (= pinned P1 reuse sha). Parent `raw/stage-8/P1-parcels-2021.geojson`
  (16,923 features), sha256
  `ee9c1a7457db4c599b748426dc4bb44882956eb24176473ae0c9a5e962463dd5`.
- **Format:** GeoJSON `FeatureCollection`, geometries `MultiPolygon`,
  geographic CRS (CRS84 / EPSG:4326-compatible). All metric operations in
  this seat are done after reprojection to EPSG:6454 (NAD83(2011) Illinois
  East, metres).
- **Size anchors (declared before any bulk step; none taken):** P1 ward
  extract = 2,986,128 bytes / 5,230 features; within_box parent = 7,281,356
  bytes / 16,923 features. A fetch an order of magnitude above these would
  be the forbidden full-county file.
- **License / attribution line:** Cook County Assessor's Office parcel
  boundary data, published through the Cook County Data Catalog; public-sector
  open data used with attribution to the Cook County Assessor's Office. This
  line is carried from the frozen stage-8 provenance; NO live license page
  was fetched on the reuse route (declared, not papered over).
- **Vintage caveat:** the P1 layer is 2021-vintage geometry counted against a
  2026 assessor PIN universe; the close records which vintage governs.

## PIN-join field verified on sample (before any bulk step)
- Join field: P1 property `pin10` (10-digit land-parcel key) ↔ frozen
  assessor address file column `pin10`; the address file's PIN14 column is
  named `pin` (PIN14 = `pin10` + 4-digit unit suffix).
- Sample (first 20 P1 features, read locally): `pin10` join hit **20/20**;
  whole layer **5,133/5,137** distinct `pin10` present in the address
  universe. The 4 absent are exactly the aggregate/remnant pins
  `1420999001`, `1421999001`, `1428999001`, `1429999001` — reported, not
  absorbed.
- PIN14 grain check: first-20 sample `pin14` exact match to an address `pin`
  = 13/20 (the address file carries multiple PIN14 units per PIN10; the
  unit count is therefore computed per PIN10 from the full address file).
- Axis cross-check: axis = 5,133 distinct `pin10`; axis − P1-geometry = ∅;
  P1-geometry − axis = the same 4 aggregate pins. 17 P1 `pin14` values are
  malformed (`pin10` + literal `None`), enumerated in the join census.
- Verdict: the layer carries a PIN field joinable to assessor PIN10s.
  PIN joinability is VERIFIED; no NOT-DONE-SOURCE condition arises.

## Fetch posture
- ZERO network fetches on this route (no HTTP/curl/web_fetch/web_search tool
  event). The only host string in any output is the inert citation above.
- `chunk-log.csv` records the reuse resolution as a NON-FETCH row and
  declares 0 fetch events; bounded-retry clause (3 then declared) is
  therefore never exercised.
