# Z1 source probe — current zoning district polygons, ward 44 (FETCH, PRIMARY resolved)

Written first, before any bulk fetch. Byte-stable thereafter (no post-write edits); sha recorded at gate and re-measured unchanged at close.

## Gate verification (FIRST ACTION, before this file)
- Charge `CHARGE-ATTR-Z1-ZONING-v1.md` full sha256 `9370b61ab5e91fa74f7bde517d425c88afe6d582769ddfe27af75407402a4ba0`; sha16 `9370b61ab5e91fa7` = pinned sha16; MATCH.
- Frozen input 1 `verified/stage-1/M4-ward44-boundary.geojson` sha256 `cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56`; MATCH.
- Frozen input 2 `attribution/analysis/n2-corridor/n2-corridor-axis.csv` sha256 `bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79`; MATCH.
- Frozen input 3 `attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv` sha256 `95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b`; MATCH.
- 0 shas mismatched. Stage path `attribution/captures/zoning-v1/`. All parent artifacts read-only.

## Source-ladder route (PRIMARY resolved; FETCH, not reuse)
**Allowed host (source ladder, named here):** `data.cityofchicago.org` (City of Chicago Data Portal). This is the ONLY host fetched or to be fetched by this seat; no other host appears in any fetch row. The `http://www.cityofchicago.org` attribution link recorded below is an inert license line, not a fetch target.

**Dataset id:** `dj47-wfun` — "Boundaries - Zoning Districts (current)", category Community & Economic Development, provenance OFFICIAL, attribution `City of Chicago`, `licenseId = SEE_TERMS_OF_USE`. This is the current tabular polygon layer, resolved by probe (see dead-end note below).

**Dead end recorded, not hidden:** catalog search first surfaced `7cve-jgbp` ("Boundaries - Zoning Districts (current) - Map"), whose `assetType = map` and whose resource endpoint returns `[{}]` / an empty FeatureCollection. Two SoQL queries against it (`probe/events.json` rows P4, P5) returned HTTP 400 and were declared `FAILED-AFTER-3` under the bounded-3-retry rule. The catalog entry and that view's metadata name `dj47-wfun` as the current dataset; `dj47-wfun` is the pinned dataset in this receipt. No route change occurs after this receipt; any later route change requires a dated in-close amendment.

**URLs (all on the pinned host):**
- Catalog search: `https://data.cityofchicago.org/api/catalog/v1?q=zoning%20districts&limit=20`
- View metadata: `https://data.cityofchicago.org/api/views/dj47-wfun.json`
- Column metadata: `https://data.cityofchicago.org/api/views/metadata/v1/dj47-wfun.json`
- Resource (bulk route): `https://data.cityofchicago.org/resource/dj47-wfun.geojson`
- Ward-clipped predicate (REQUIRED): `within_box(the_geom,41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358)` — north, west, south, east from the M4 bbox computed from the frozen boundary; locally refined to `polygon intersects M4` in metric space. An unconditional citywide download of this layer is NOT taken.

**Format:** SoQL GeoJSON `FeatureCollection`, `the_geom` GeoJSON `MultiPolygon`, CRS `urn:ogc:def:crs:OGC:1.3:CRS84` (lon/lat). All metric work (area shares, majority-area assignment) is after reprojection to EPSG:6454 (NAD83(2011) Illinois East, metres); degrees-based area is forbidden. Tabular `.json` variant also probed.

## Size anchors (declared before bulk)
- Ward-bbox `count(1)` = **408** zoning polygons (probe row P8, body `[{"count_1":"408"}]`). This is the layer's own in-ward-query feature count, pinned here as the census denominator check; every intersecting polygon must be counted exactly once against it.
- Probe sample = 5 features / 11,082 bytes (row P9); ward-bbox count response = 20 bytes (row P8).
- Bulk source byte size is recorded at bulk in `chunk-log.csv` and the close (it is not guessed here).

## License / attribution line
As published on the pinned host: `licenseId = SEE_TERMS_OF_USE`; metadata `license = "See Terms of Use"`, `attribution = "City of Chicago"`, `attributionLink = http://www.cityofchicago.org`, `provenance = OFFICIAL`, `dataUpdatedAt = 2026-11-04T17:50:14+0000`, `rowsUpdatedAt = 1793814614`. City of Chicago open-data portal; use with attribution to the City of Chicago. No separate license page was fetched. No NOT-DONE-SOURCE condition arises.

## Join field verified on sample (before any bulk)
- District-class join field `zone_class`: present on 5/5 sample features (`RS-3`, `C1-2`, `B2-2`, `B3-2`, `RT-4`); `zone_type` present 5/5. PD fields `pd_prefix` and `pd_num` present 5/5 (all sample values non-PD: `pd_num = 0`), so PD detection on bulk uses `zone_class` PD prefix together with `pd_prefix`/`pd_num`, never a missing-column assumption. Date/ordinance attributes `create_dat`, `edit_date`, `ordinance` present as-published (nulls carried as nulls).
- PIN join is spatial, not keyed: each of the 5,133 axis pins (`n2-corridor-axis.csv`, `pin10`) is covered by an N4 parcel polygon (`attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson`), verified locally 5,133/5,133 before bulk; assignment is by MAJORITY of the pin's parcel area in EPSG:6454, with sliver/ambiguous pins counted and reported. No PIN string is claimed as a district key.

## Downloaded-source sha256 (probe downloads; full sha256, raw bytes as served)
- `probe/catalog-search.json` (76,321 bytes): `5d396767d9f94569fc36ebcea2ad8ab5824037b70436c0cf0dd47b06dc597842`
- `probe/view-metadata.json` (8,731 bytes, 7cve-jgbp map asset): `cbe07acab830d6dc84a636d305f755d0b6ca0beba571de2861c39be6e9263492`
- `probe/view-metadata-dj47.json` (33,227 bytes): `64ed00d9dacb198d8ef984da723062589aa2b5492d6b2f90da1d979a6af514d4`
- `probe/column-metadata-dj47.json` (2,702 bytes): `ca314120637439dac5888e63a9d5b5387b59368f7a495b32f3d65cc0b2c422e9`
- `probe/ward-bbox-count-dj47.json` (20 bytes): `63087f0595e0766e1370e6e763febe5826f63cb22de3da65d0ae0d5de3f97e22`
- `probe/ward-sample-dj47.geojson` (11,082 bytes): `0659c63a9acbc63a62752782fb73f3904b73cdf88b9d4c94eadbdeca858785c1`
- Bulk source sha256 is recorded in `chunk-log.csv` at bulk.

## Fetch posture / chunk-log
Chunk-log path named here: `attribution/captures/zoning-v1/chunk-log.csv`, header `row_id,event,host,resource,purpose,status,http_code,bytes,source_sha256,retry_count,note`, one row per fetch. Gate sha at receipt write: `9d728c41892070548206e3bb74c66b404ef8b80713fd4d417ced8e97f39593d6` (9 rows: P1–P9). Probe phase: 9 fetch events, all to `data.cityofchicago.org`, 7 CAPTURED, 2 `FAILED-AFTER-3` (P4, P5; 400 on map asset, 3 bounded retries each), 0 foreign hosts, 0 citywide full download. Bulk begins only after this receipt is written; this file is not edited thereafter.
