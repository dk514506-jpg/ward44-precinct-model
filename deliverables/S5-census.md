# S5 CENSUS — Stage 5 retrieval receipt

Manifest: `manifests/stage-5-manifest.md`
Manifest sha256: `07b6368789a9fe03f12e03e2abe0e7ae8b2432bd92e83d0d14c42ac9e2cad5c6`
Retrieval seat: cmd, w44-model seat, 2026-11-23 (UTC)
Portal: Socrata (`data.cityofchicago.org`, `datacatalog.cookcountyil.gov`)

Method: Socrata CSV export endpoints with `$select` per manifest trim, `$where`
filters per manifest/scout evidence, `$limit=50000` + `$offset` paging (R1/R2).
Every item recorded with URL, retrieval date, sha256, byte size, row count
(data rows, header excluded). Acceptance targets: R2 = 7684, R5 = 18003.

---

## Status board

| item | file | rows | status |
|---|---|---:|---|
| R1 | R1-311.csv | 29,470 | OK |
| R2 | R2-crimes.csv | 7,684 | OK — matches gate value 7684 |
| R3 | R3-permits.csv | 1,310 | OK |
| R4 | R4-bike-routes.geojson | 13 features | OK |
| R5 | R5-parcel-universe.csv | 18,003 | OK — matches gate value 18003 |
| R6 | R6-assessed-values.csv | 503,941 | OK (11 pages) |
| R7 | R7-affordable-housing.csv | 24 | OK — filter deviation, see R7 |

Total: 7/7 manifest items retrieved, 37,996,585 bytes in `raw/stage-5/`.

## Method notes

- **User-Agent**: `data.cityofchicago.org` returns TLS then hangs (0 bytes, timeout)
  for curl's default UA from this host; a browser UA (`Chrome/120`) returns 200
  immediately. All Chicago requests used the browser UA. Cook County portal did not
  require it. No query semantics differ.
- **Paging**: `$limit=50000` (Socrata ceiling) with `$offset` and a stable `$order`.
  Page count recorded per item where paging applies.
- **Counting**: rows counted with Python `csv` (header excluded, quoted multiline
  fields handled); column-count mismatches checked per item (all 0).
- **No off-manifest fetches.** All endpoints are manifest items or scout-confirmed
  ids for manifest items. Gaps are recorded below, not backfilled.

---

## R1 — 311 Service Requests, 24 months, Ward 44

- **Resource:** `v6vf-nfxy` (scout-confirmed; manifest allowed "6mkv or scout id")
- **File:** `raw/stage-5/R1-311.csv`
- **URL:** `https://data.cityofchicago.org/resource/v6vf-nfxy.csv`
- **Query:** `$select=created_date,ward,sr_type,community_area,latitude,longitude`
  · `$where=ward=44 AND created_date>='2024-11-23T00:00:00'`
  · `$order=created_date,sr_number` · `$limit=50000` · `$offset=0`
- **Retrieved:** 2026-11-23 16:17 UTC
- **Page count:** 1 (29,470 < 50,000; an `$offset=50000` page is beyond the row count)
- **Rows:** 29,470 — all `ward='44'`; 0 column-count mismatches
- **Measured `created_date` range:** `2024-11-23T00:05:47.000` → `2026-11-22T19:45:25.000`
- **Size:** 3,019,523 bytes
- **sha256:** `9911473fe183ef3453e340db02a3cfb1bbec7ae179971e50b1a77bdfb53c81c4`

## R2 — Crimes, 24 months, Ward 44

- **Resource:** `ijzp-q8t2`
- **File:** `raw/stage-5/R2-crimes.csv`
- **URL:** `https://data.cityofchicago.org/resource/ijzp-q8t2.csv`
- **Query:** `$select=date,ward,primary_type,description,latitude,longitude,community_area`
  · `$where=ward=44 AND date>'2024-11-23'`
  · `$order=date,id` · `$limit=50000` · `$offset=0`
- **Retrieved:** 2026-11-23 16:17 UTC
- **Page count:** 1 — `$offset=50000` re-probe returned header only, 0 data rows
- **Rows:** **7,684** — matches the gate-verified 7684 exactly; all `ward='44'`; 0 mismatches
- **Measured `date` range:** `2024-11-23T00:12:00.000` → `2026-11-14T13:15:00.000`
  (max trails portal last-update by the documented 7-day publication lag)
- **Size:** 740,962 bytes
- **sha256:** `0d46f69105cc8e9d928ade2b3cdbcacc9d15d6e0e9253e78a2177586e6b23582`

## R3 — Building permits, 24 months, Ward 44

- **Resource:** `ydr8-5enu`
- **File:** `raw/stage-5/R3-permits.csv`
- **URL:** `https://data.cityofchicago.org/resource/ydr8-5enu.csv`
- **Query:** `$select=issue_date,permit_type,ward,latitude,longitude`
  · `$where=ward=44 AND issue_date>='2024-11-23'`
  · `$order=issue_date,id` · `$limit=50000` · `$offset=0`
- **Retrieved:** 2026-11-23 16:18 UTC
- **Page count:** 1
- **Rows:** 1,310 — matches scout's measured 24-month count; all `ward='44'`; 0 mismatches
- **Measured `issue_date` range:** `2024-11-25` → `2026-11-20`
- **Size:** 136,179 bytes
- **sha256:** `2d0e50516af9bc0b729f8f9f25cbe53e4b3cc75514f778c1286f473506c6999c`
- Note: `permit_type` retains the agency's en-dash label on express permits; do not
  exact-match that string.

---

## R4 — Bike routes (geometry), Ward 44 bbox

- **Resource:** `hvv9-38ut` (line geometry, no ward field)
- **File:** `raw/stage-5/R4-bike-routes.geojson`
- **URL:** `https://data.cityofchicago.org/resource/hvv9-38ut.geojson`
- **Query:** `$where=within_box(the_geom, 41.954451508803714, -87.66653019704539, 41.932521590563546, -87.63042364347358)`
  · `$limit=50000` (bbox from pinned `verified/stage-1/M4-ward44-boundary.geojson`)
- **Retrieved:** 2026-11-23 16:18 UTC
- **Page count:** 1
- **Rows:** 13 features, all `MultiLineString` — reproduces the scout's 13-segment bbox count
- **Size:** 13,422 bytes
- **sha256:** `e5f92514f876949fffb9897640206fa9a49609059890585a7ffadbd672a824be`
- **Caveat (scout, carried forward):** bbox is a rectangle and is a superset of Ward 44.
  For a canonical ward figure, clip these 13 features with M4 (shapely/geopandas are
  present: shapely 2.2.0, geopandas 1.2.0). No facility-class field exists.

## R5 — Assessor parcel universe, Ward 44

- **Resource:** `pabr-t5kh`
- **File:** `raw/stage-5/R5-parcel-universe.csv`
- **URL:** `https://datacatalog.cookcountyil.gov/resource/pabr-t5kh.csv`
- **Query:** `$select=pin,year,class,township_code,township_name,ward_num,ward_chicago_data_year,lat,lon`
  · `$where=ward_num='44'` (text-typed per scout) · `$order=pin`
  · `$limit=50000` · `$offset=0`
- **Retrieved:** 2026-11-23 16:18 UTC
- **Page count:** 1
- **Rows:** **18,003** — matches the gate-verified 18003 exactly; 18,003 unique PINs;
  0 column-count mismatches
- **Sanity:** `year` = 2026 only; `ward_chicago_data_year` = 2023 for all rows (matches
  pinned M4 ward vintage); `township_code` 73 / Lake View present in the mix
- **Size:** 1,652,234 bytes
- **sha256:** `c889b51b536e93967d79537955417e8641744aa8134e291df7f91cc8c84e834c`
- **Schema note:** Parcel Universe carries no assessed-value columns (it is the PIN/ward
  bridge). Values come from R6, joined on zero-padded 14-digit `pin` + `year`.

## R6 — Assessor assessed values, Lake View (township 73), 2022–2026

- **Resource:** `uzyt-m557`
- **File:** `raw/stage-5/R6-assessed-values.csv`
- **URL:** `https://datacatalog.cookcountyil.gov/resource/uzyt-m557.csv`
- **Query:** `$select=pin,year,class,township_code,township_name,nbhd,mailed_tot,certified_tot,board_tot`
  · `$where=township_code='73' AND year>=2022` · `$order=year,pin`
  · `$limit=50000`, paged `$offset=0,50000,…,500000`
- **Retrieved:** 2026-11-23 16:19–16:20 UTC
- **Page count:** 11 (10 full × 50,000 + final 3,941)
- **Rows:** 503,941 — 0 column-count mismatches; all rows `township_code='73'` /
  `Lake View`; 101,947 unique PINs
- **Per-year rows (MEASURED, match scout's table):** 2022 100,885 · 2023 101,047 ·
  2024 100,868 · 2025 100,534 · 2026 100,607 (sum 503,941)
- **Size:** 32,431,610 bytes
- **sha256:** `75d7bc9653d631bac7aeed35c0e9b233ca7273c87f72dc4874ad823210c2fa48`
- **Scope note:** manifest says "recent years" without a bound; used `year>=2022` to
  align exactly with the scout's measured 2022–2026 table. Lake View is a superset of
  Ward 44 — ward membership requires the R5 PIN join (or M4 geometry), never township.

## R7 — Affordable rental housing, Community Area 6 (Lake View)

- **Resource:** `s6ha-ppgi` (no ward field; report-only source per scout §6a)
- **File:** `raw/stage-5/R7-affordable-housing.csv`
- **URL:** `https://data.cityofchicago.org/resource/s6ha-ppgi.csv`
- **Query:** `$select=community_area,community_area_number,property_type,property_name,address,zip_code,units,latitude,longitude`
  · `$where=community_area_number=6` · `$order=property_name` · `$limit=50000`
- **Retrieved:** 2026-11-23 16:18 UTC
- **Page count:** 1
- **Rows:** 24 properties, 523 units; all `community_area_number='6'`; 0 mismatches
- **Property types:** ARO 19 · Senior 2 · Supportive 1 · Senior Supportive Living 1 ·
  Senior LGBTQ 1
- **Size:** 2,655 bytes
- **sha256:** `60826a25475933a3a7aafbbd3e10fddeb17cb420c78c749511af3e0df9f6d009`
- **DEVIATION (declared):** the manifest's literal `$where=community_area='6'` returns
  **0 rows** — `community_area` is the text name ("Lake View"); the numeric field is
  `community_area_number`. Probes: `community_area='6'` → header only; 
  `community_area_number=6` → 2-row sample, then 24 rows full. Used the scout-confirmed
  numeric filter. This is the only filter changed from the manifest text, and it does
  not re-scope the item (still CA 6 / Lake View).

---

## Gaps (declared, not fetched)

- **Speed humps / traffic circles / curb bump-outs** — no Socrata layer publishes
  locations (scout §4b: 5 search trails; only performance-metric filters exist). A
  CDOT FOIA or aldermanic-office request would be required. Not substituted.
- **Development pipeline** — no single dataset; scout §6b lists proxies (ADU preapproval
  `j4h8-ug9m`, TIF projects `iekz-rtng`, zoning `nifi-zqag`/`dj47-wfun`, etc.).
  Reported, not fetched — outside manifest R1–R7.
- **R4 protected-vs-painted bike lane class** — no field in the layer.

## Acceptance check

- `raw/stage-5/` holds exactly R1–R7: `R1-311.csv`, `R2-crimes.csv`, `R3-permits.csv`,
  `R4-bike-routes.geojson`, `R5-parcel-universe.csv`, `R6-assessed-values.csv`,
  `R7-affordable-housing.csv` — no extra files.
- R2 = 7,684 (required) ✓ · R5 = 18,003 (required) ✓
- Every item has URL, retrieval date, sha256, size, row count.
- Columns trimmed via `$select` on every CSV item.
- One declared filter deviation (R7), from zero-row literal to scout-confirmed field.

S5-OK

