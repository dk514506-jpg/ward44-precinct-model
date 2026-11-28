# D1 source probe — SSA & TIF district boundaries intersecting ward 44 (FETCH, PRIMARY resolved)

Written first, before any bulk fetch. Byte-stable thereafter (no post-write edits); sha recorded at gate and re-measured unchanged at close.

## Gate verification (FIRST ACTION, before this file)
- Charge `CHARGE-ATTR-D1-DISTRICT-BOUNDARIES-v1.md` full sha256 `c42ae332c06b32706b266b04756c1713bbc42093c12a9f8e386d1556f4c345ec`; sha16 `c42ae332c06b3270` = pinned sha16; MATCH.
- Frozen input 1 `verified/stage-1/M4-ward44-boundary.geojson` sha256 `cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56`; MATCH.
- Frozen input 2 `attribution/analysis/n2-corridor/n2-corridor-axis.csv` sha256 `bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79`; MATCH.
- Frozen input 3: charge names `attribution/captures/tif-pdfs/tif-pdfs-pins.csv`; the on-disk file is `attribution/captures/tif-pdfs-pins.csv` (the `tif-pdfs/` subdirectory is empty). Charge specifies "sha pinned in the close at first read" (no pre-pinned sha), so no mismatch STOP condition arises. First-read pin: 50 bytes, header-only (`recordNumber,file,match_verbatim,normalized_pin14`), zero data rows, sha256 `0b0374e27e1bb34d530eed95348e07465c29fc5597129662c68bf313c27f0018`. Path discrepancy recorded as a finding; the on-disk file is the cross-check input.
- 0 pinned shas mismatched. Stage path `attribution/captures/district-boundaries-v1/`. Parent artifacts read-only.

## Source-ladder route (PRIMARY resolved; FETCH, not reuse)
**Allowed host (source ladder, named here):** `data.cityofchicago.org` (City of Chicago Data Portal). This is the ONLY host fetched or to be fetched by this seat; no other host appears in any fetch row. The `https://www.chicago.gov` attributionLink recorded below is an inert license line, not a fetch target.
- PRIMARY dataset id `cmr6-dn8c` — "Boundaries - Special Service Areas" (current tabular polygon layer; map view `kjav-iyuj` and deprecated layers `uhab-t2hm`, `i35c-ftqu`, `uvpn-q65m`, `9fit-fndz`, `dbvs-iaa4`, … not fetched).
- PRIMARY dataset id `eejr-xtfb` — "Boundaries - Tax Increment Financing Districts" (current tabular polygon layer; map view `jkpc-3pjb` and deprecated layers `ydkj-v5qm`, `qs94-jhf4`, `k89j-m7yz`, `haky-byup`, `di8g-4wjz`, … not fetched).
- Map assets (`kjav-iyuj`, `jkpc-3pjb`) were resolved via catalog but NOT fetched; the field-name-bearing tabular layers are the source.

**URLs (all on the pinned host):**
- SSA catalog search: `https://data.cityofchicago.org/api/catalog/v1?q=special%20service%20area&search_context=data.cityofchicago.org&limit=20`
- TIF catalog search: `https://data.cityofchicago.org/api/catalog/v1?q=tif%20district&search_context=data.cityofchicago.org&limit=20`
- SSA view/column metadata: `https://data.cityofchicago.org/api/views/cmr6-dn8c.json`, `https://data.cityofchicago.org/api/views/metadata/v1/cmr6-dn8c.json`
- TIF view/column metadata: `https://data.cityofchicago.org/api/views/eejr-xtfb.json`, `https://data.cityofchicago.org/api/views/metadata/v1/eejr-xtfb.json`
- SSA bulk route: `https://data.cityofchicago.org/resource/cmr6-dn8c.geojson`
- TIF bulk route: `https://data.cityofchicago.org/resource/eejr-xtfb.geojson`
- Ward predicate (REQUIRED, pinned here): `intersects(the_geom,'POLYGON((-87.66653019704539 41.932521590563546,-87.66653019704539 41.954451508803714,-87.63042364347358 41.954451508803714,-87.63042364347358 41.932521590563546,-87.66653019704539 41.932521590563546))')` — M4 bbox WKT (N,W,S,E from the frozen boundary). Local clip `polygon intersects M4` applied after fetch. No unconditional citywide download is taken.

**Predicate choice (declared, with diagnosis):** on these multipolygon layers `within_box` has CONTAINMENT semantics — SSA `within_box` count 1 vs SSA `intersects(WKT)` count 5; TIF `within_box` count 0 vs TIF `intersects(WKT)` count 1. Containment would drop districts that overlap ward 44 but extend beyond the ward bbox; the pinned `intersects(the_geom, WKT)` predicate is the true-overlap route and is used for bulk.

**Format:** SoQL GeoJSON `FeatureCollection`, `the_geom` GeoJSON `MultiPolygon`, CRS `urn:ogc:def:crs:OGC:1.3:CRS84` (lon/lat). All metric work (intersection areas, majority-area assignment) is after reprojection to EPSG:6454 (NAD83(2011) Illinois East, metres); degrees-based area is forbidden. Tabular `.json` variant used for probe counts/samples.

## Size anchors (declared before bulk)
- SSA ward-bbox `intersects` `count(1)` = **5** (probe row P11, `[{"count_1":"5"}]`); SSA ward-bbox `within_box` `count(1)` = **1** (P9).
- TIF ward-bbox `intersects` `count(1)` = **1** (probe row P12, `[{"count_1":"1"}]`); TIF ward-bbox `within_box` `count(1)` = **0** (P10).
- SSA intersects sample = 5 features / 145,426 bytes (P15); TIF intersects sample = 1 feature / 91,624 bytes (P16).
- Bulk source byte sizes and shas are recorded at bulk in `chunk-log.csv` and the close (not guessed here).

## License / attribution line
As published on the pinned host: `licenseId = SEE_TERMS_OF_USE`; metadata `license = "See Terms of Use"`, `attribution = "City of Chicago"`, `attributionLink = https://www.chicago.gov`, `provenance = official` (TIF metadata: `OFFICIAL`), category Community & Economic Development (SSA) / Facilities & Geographic Boundaries (TIF). Vintage: SSA `dataUpdatedAt = 2025-12-08T19:38:21+0000`, `rowsUpdatedAt = 1765222701`; TIF `dataUpdatedAt = 2026-09-29T17:35:43+0000`, `rowsUpdatedAt = 1790703343`. City of Chicago open-data portal; use with attribution to the City of Chicago. No separate license page was fetched. Defect ledger 1 applies: TIF layer vintage is recorded; historical TIF geometry is a named OPEN. No NOT-DONE-SOURCE condition arises.

## Join field verified on sample (before any bulk)
- SSA: `ref_no` present 5/5 (`SSA#23`, `SSA# 8`, `SSA#18`, `SSA#17-2025`, `SSA#27`), `name` present 5/5 (`Lincoln Park/Clark St`, `Lake View East`, `North Halsted`, `CentLakeview/Wrigleyville`, `West Lakeview`), `status = Active` 5/5, `ward_2023` present 5/5 (`43,44`; `44,46`; `44,46`; `43,44,46`; `32,44,46,47`). SSA number = `ref_no`, SSA name = `name`. No levy-rate or levy-year field exists in this layer; per the charge ("where published") levy rate/year is recorded as NOT PUBLISHED IN LAYER and no levy computation is attempted (NON-GOAL).
- TIF: `name` present 1/1 (`Red and Purple Modernization Phase One Project`), `ref` = `T-180`, `name_trim` present 1/1, `type = Existing`, `ind = Transportation`, `use = Transit Facilities`, `wards = 2,27,32,43,44,46-48`, `approval_d = 2016-11-30` (designation/approval date), `expiration = 2052-12-31` (published expiration). TIF name = `name`, designation year = year(`approval_d`), expiration = `expiration`, as-published.
- PIN join is spatial, not keyed: each axis pin (`n2-corridor-axis.csv`, `pin10`) is covered by an N4 parcel polygon (`attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson`, sha `2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2`, verified locally before bulk). Assignment is by MAJORITY of the pin's parcel area in EPSG:6454, with sliver/ambiguous pins counted and reported (defect ledger 3). No PIN string is claimed as a district key.

## Downloaded-source sha256 (probe downloads; full sha256, raw bytes as served)
- `probe/catalog-ssa.json` (94,553 B): `a5cd6a10def9ca4ab0ee5fe3ce348a1c267f58c37d2afdac199dd085eb7129cb`
- `probe/catalog-tif.json` (121,266 B): `97fc5717483599fc8bb4a2e4d44b9b2386945fd26aa70c452c5a738fbb563418`
- `probe/catalog-tif-bounds.json` (106,254 B): `c70a04f3dbc1b605e5d207bb098701638d79a0a56336c4a5db845550c61e9296`
- `probe/catalog-tif-bounds2.json` (85,724 B): `087b6e99034b8cb3faad3452738b800e011e9e7b5e68acf684ad4c53c7026670`
- `probe/view-metadata-ssa.json` (29,332 B): `77b197697d2757ed93be3e9e77d8ac2cc8b43bc675375b3d07f8e6dd28d0ac8c`
- `probe/column-metadata-ssa.json` (2,529 B): `f384bc01bcdc7d6891084934bfa1c38c07dd79b21aaa0c46f6cd36b4db0536f2`
- `probe/view-metadata-tif.json` (26,661 B): `9210e6255a87aa3b77e76c242592951061ba21a7e41cdf1d153eb791956052ea`
- `probe/column-metadata-tif.json` (2,073 B): `b4c9e6fa05b6e33018a65ddbc4cb3d9c9c54a0837bf86a4c44acadd1a6af89e7`
- `probe/ssa-box-count.json` (18 B): `6184dc1d37672cf8b397ca34debc75ff1bb88d9c352ae9dc2c1d0618e5f8d9f4`
- `probe/tif-box-count.json` (18 B): `966ea222943e005297e08f367c90a7b722371d3cda81c231493431c8cab8d495`
- `probe/ssa-intersects-count.json` (18 B): `5f09ba6f787088cbe9983d2574d7fb0618af6b1cef06e231b8c28ee9ee6b444e`
- `probe/tif-intersects-count.json` (18 B): `6184dc1d37672cf8b397ca34debc75ff1bb88d9c352ae9dc2c1d0618e5f8d9f4`
- `probe/ssa-box-sample.json` (13,377 B): `825a1eec0eaef71d4c76d0255954f76fb77e15064188d78facd929add77e09d6`
- `probe/tif-box-sample.json` (3 B, empty): `37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570`
- `probe/ssa-intersects-sample.json` (145,426 B): `8e768aac4c412843d52f62849833ada2cb3493397000e2a1919af94d65dd3ad2`
- `probe/tif-intersects-sample.json` (91,624 B): `f34d260ccebe698984ac59514a7e209728457bc7ab20ce89ed54963c99a0021e`
- Bulk source sha256 recorded in `chunk-log.csv` at bulk.

## Fetch posture / chunk-log
Chunk-log path named here: `attribution/captures/district-boundaries-v1/chunk-log.csv`, header `row_id,event,host,resource,purpose,status,http_code,bytes,source_sha256,retry_count,note`, one row per fetch. Gate sha at receipt write: `54dcace6ccfca6b8e041b7c67a7e352485fd932edb759a76f22886ff92e0c35f` (16 rows: P1–P16). Probe phase: 16 fetch events, all to `data.cityofchicago.org`, all CAPTURED (HTTP 200), 0 FAILED, 0 foreign hosts, 0 citywide full download. Bounded retry = 3 per fetch, declared. Bulk begins only after this receipt is written; this file is not edited thereafter.
