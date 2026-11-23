# S5 SCOUT — Ward 44 municipal administrative signals

Scout mode: READ-ONLY. No dataset rows were downloaded. Probes were limited to
catalog metadata, `$limit=2` resource probes, and aggregate `$select` counts.
Probe date: **2026-11-23**. Portal: Socrata.

Evidence labels: **CONFIRMED** = id observed in catalog + endpoint returned HTTP 200
with the stated filter; **MEASURED** = value returned by a probe; **GAP** = searched
and not found, trail recorded.

Pinned input used for geometry: `verified/stage-1/M4-ward44-boundary.geojson`
(MultiPolygon, 924 vertices). Its bounding box, MEASURED:
- longitude `-87.66653019704539` to `-87.63042364347358`
- latitude `41.932521590563546` to `41.954451508803714`

SoQL notes that apply to every Chicago target below:
- Filter values must be URL-encoded; `curl -G --data-urlencode` avoids the quoting errors.
- `$limit` / `$offset` paging verified: `$limit=2&$offset=2` returned the next 2 rows (HTTP 200).
- Socrata's per-request `$limit` ceiling is 50,000 rows. A paged pull needs a stable
  `$order` (e.g. `$order=created_date,sr_number`) because unordered `$offset` is not
  guaranteed stable. Bulk retrieval may instead use the CSV export endpoint.
- Ward fields are as-published by the agency. Where a dataset has no ward-vintage column,
  pre-2022 rows must be treated as legacy-ward and not silently joined to current lines.

---

## TARGET 1 — 311 Service Requests

### 1a. Resource — CONFIRMED

- **id:** `v6vf-nfxy`
- **name:** 311 Service Requests
- **endpoint:** `https://data.cityofchicago.org/resource/v6vf-nfxy.json`
- **ward filter:** `$where=ward=44` (numeric)
- **probe:** `GET ...?$limit=2&$where=ward=44` → **HTTP 200, 2 rows**; sample row ward `"44"`,
  community_area `"6"`, created_date `2019-07-16T20:27:03.000`, sr_type `Tree Removal Inspection`.
- Dataset metadata: created `2018-12-13`, rowsUpdated `2026-11-23`.

### 1b. Schema (first fields, MEASURED from `api/views/v6vf-nfxy.json`)

`sr_number:text, sr_type:text, sr_short_code:text, created_department:text,
owner_department:text, status:text, origin:text, created_date:calendar_date,
last_modified_date:calendar_date, closed_date:calendar_date, street_address:text,
city:text, state:text, zip_code:text, street_number:text, street_direction:text,
street_name:text, street_type:text, duplicate:checkbox, legacy_record:checkbox,
legacy_sr_number:text, parent_sr_number:text, community_area:number, ward:number,
electrical_district:text, electricity_grid:text, police_sector:text,
police_district:text, police_beat:text, precinct:text, sanitation_division_days:text,
created_hour:number, created_day_of_week:number, created_month:number,
x_coordinate:number, y_coordinate:number, latitude:number, longitude:number,
location:location` (+5 `:@computed_region_*` columns).

**Created-date field:** `created_date` (calendar_date). `legacy_record:checkbox`
flags records carried over from the pre-2018 system.

### 1c. Coverage and volume — MEASURED

- `$select=min(created_date),max(created_date)` → `2018-07-01T03:42:31.000` to
  `2026-11-23T04:14:25.000`. (Description says the new system launched 2018-12-18 and
  some earlier records are included; the measured minimum confirms that.)
- Ward 44 all-time: `$select=count(*) ... $where=ward=44` → **93,695**.
- Ward 44 trailing 24 months: `created_date >= '2024-11-23T00:00:00'` → **29,470**.
- 29,470 < 50,000, so the 24-month Ward 44 extract fits in a single Socrata page;
  no multi-page loop is required, though `$order` is still needed for reproducibility.

**24-month filter that works:**
```
?$where=ward=44 AND created_date>='2024-11-23T00:00:00'
&$order=created_date,sr_number
&$limit=50000
```

---

## TARGET 2 — Crimes 2001 to Present

### 2a. Resource — CONFIRMED

- **id:** `ijzp-q8t2`
- **endpoint:** `https://data.cityofchicago.org/resource/ijzp-q8t2.json`
- **ward filter:** `$where=ward=44` (numeric)
- **probe:** `$limit=2&$where=ward=44` → **HTTP 200, 2 rows**; sample ward `"44"`,
  primary_type `ROBBERY`, date `2023-09-07T18:20:00.000`.
- Metadata: rowsUpdated `2026-11-23`. Description states data runs 2001 to present,
  minus the most recent seven days.

### 2b. Schema (first fields, MEASURED)

`id:number, case_number:text, date:calendar_date, block:text, iucr:text,
primary_type:text, description:text, location_description:text, arrest:checkbox,
domestic:checkbox, beat:text, district:text, ward:number, community_area:text,
fbi_code:text, x_coordinate:number, y_coordinate:number, year:number,
updated_on:calendar_date, latitude:number, longitude:number, location:location`
(+9 computed-region columns).

**Primary-type field:** `primary_type` (text). `iucr` and `fbi_code` are available for
alternate classifications.

### 2c. Coverage and volume — MEASURED

- `date` min/max → `2001-01-01T00:00:00.000` to `2026-11-15T00:00:00.000`.
- Ward 44 all-time: **114,976**.
- Ward 44 trailing 24 months (`date >= '2024-11-23'`): **7,684**.

---

## TARGET 3 — Building Permits

### 3a. Resource — CONFIRMED

- **id:** `ydr8-5enu`
- **endpoint:** `https://data.cityofchicago.org/resource/ydr8-5enu.json`
- **ward filter:** `$where=ward=44` (numeric); latitude/longitude and a `location:point`
  are also present, so a bbox filter is possible if needed.
- **probe:** `$limit=2&$where=ward=44` → **HTTP 200, 2 rows**; sample permit_type
  `PERMIT - NEW CONSTRUCTION`, issue_date `2008-06-27`, ward `"44"`.
- Metadata: rowsUpdated `2026-11-23`; description says permits issued 2006 to present,
  excluding voided/revoked permits.

### 3b. Schema (first fields, MEASURED; 123 columns total)

`id:text, permit_:text, permit_status:text, permit_milestone:text, permit_type:text,
review_type:text, application_start_date:calendar_date, issue_date:calendar_date,
processing_time:number, street_number:number, street_direction:text, street_name:text,
work_type:text, work_description:text, permit_condition:text,
residential_unit_change:number, building_fee_paid:number, zoning_fee_paid:number,
other_fee_paid:number, subtotal_paid:number, ... contact_1_type ... ` and geographic
fields later in the schema: `community_area:number, ward:number, latitude:number,
longitude:number, location:point`.

**Date field:** `issue_date` (also `application_start_date`).

### 3c. Coverage, volume, permit types — MEASURED

- `issue_date` min/max → `2006-01-03` to `2026-11-22`.
- Ward 44 all-time: **18,336**.
- Ward 44 trailing 24 months (`issue_date >= '2024-11-23'`): **1,310**.
- Permit types present in Ward 44 (`$group=permit_type`, ordered by count):

| permit_type | n |
|---|---:|
| PERMIT – EXPRESS PERMIT PROGRAM | 5,456 |
| PERMIT - EASY PERMIT PROCESS | 4,395 |
| PERMIT - RENOVATION/ALTERATION | 3,786 |
| PERMIT - SIGNS | 1,945 |
| PERMIT - NEW CONSTRUCTION | 975 |
| PERMIT - WRECKING/DEMOLITION | 653 |
| PERMIT - ELEVATOR EQUIPMENT | 630 |
| PERMIT - SCAFFOLDING | 364 |
| PERMIT - REINSTATE REVOKED PMT | 132 |

Note: the express-permit label uses an **en dash** (`PERMIT – EXPRESS PERMIT PROGRAM`);
prefix matching is safer than exact equality. `residential_unit_change` (added 2026-10-27
per the dataset description) is the direct signal for housing-supply change.

---

## TARGET 4 — CDOT / bike and calming infrastructure

### 4a. Bike Routes — CONFIRMED (line geometry)

- **id:** `hvv9-38ut`
- **endpoint:** `https://data.cityofchicago.org/resource/hvv9-38ut.json`
- **geometry:** `the_geom:multiline` — **MultiLineString**, not points.
- **schema:** `the_geom:multiline, street:text, st_name:text, oneway_dir:text,
  f_street:text, t_street:text, displayrou:text, mi_ctrline:number,
  br_oneway:text, br_ow_dir:text, contraflow:text`.
- **no ward field.** Spatial filter required.
- **date coverage:** no date column. Dataset metadata updated `2025-12-16`; catalog lists
  deprecated snapshots (2014, 2016, 2018, 2020, 2021 Jan/Nov, 2022) — use the current id
  only.
- **probe (bbox from M4):**
```
?$limit=2
&$where=within_box(the_geom, 41.954451508803714, -87.66653019704539,
                   41.932521590563546, -87.63042364347358)
```
  → **HTTP 200, 2 rows** (sample street `HALSTED ST`, MultiLineString coordinates).
- **bbox aggregate:** `$select=count(*),sum(mi_ctrline)` with the same `within_box`
  → **13 segments, 5.0620916970626 centerline miles**.
- **Caveat:** `within_box` is a rectangle and includes segments outside Ward 44. The 13
  segments / 5.06 mi figure is a rectangle-level measurement, not a Ward 44 total. For a
  canonical figure, retrieve the bbox superset and clip with M4 (geopandas/shapely), or use
  `intersects(the_geom, 'POLYGON(...)')` with the M4 ring.
- **Limitation:** the layer records routes, not facility class — there is no
  protected-vs-painted lane field. `mi_ctrline` is the usable length measure.

### 4b. Speed humps, traffic circles, curb bump-outs — GAP

Catalog trails on `data.cityofchicago.org`:
- `q=humps` → 1 result, `cst9-38iy` *Performance Metrics - Transportation - Pavement Buckle
  or Speed Hump Repair* (a metric filter, **no locations**).
- `q=calming` → 1 result, `3mrj-q4nu` *Performance Metrics - Transportation - Traffic
  Calming* (metric only, no locations).
- `q=circle` → 2 results, both violence-reduction datasets; **no traffic-circle layer**.
- `q=bump` → **0 results**; no curb bump-out layer.
- `q=CDOT`, `q=construction`, `q=bikeway` → no calming-infrastructure inventory; results are
  permits, performance metrics, and construction moratoriums.

**Verdict:** no Socrata dataset publishes point/line locations for speed humps, traffic
circles, or curb bump-outs. A CDOT FOIA request or the aldermanic office would be the
route if these are needed. Do not substitute the performance-metric filters.

---

## TARGET 5 — Cook County Assessor parcel data

### 5a. Assessor - Assessed Values — CONFIRMED (values, no ward)

- **id:** `uzyt-m557`
- **endpoint:** `https://datacatalog.cookcountyil.gov/resource/uzyt-m557.json`
- **schema:** `pin:text, year:number, class:text, township_code:text,
  township_name:text, nbhd:text, mailed_bldg:number, mailed_land:number,
  mailed_tot:number, mailed_hie:number, certified_bldg:number, certified_land:number,
  certified_tot:number, certified_hie:number, board_bldg:number, board_land:number,
  board_tot:number, board_hie:number, row_id:text`.
- **geography:** parcel-level, **no ward and no community-area column**. Geography is
  `township_code/name` + `nbhd`. Ward 44 must be reached by a PIN join to the Parcel
  Universe, or by filtering `township_name='Lake View'`.
- **date coverage:** MEASURED `min(year)=1999`, `max(year)=2026`. Metadata temporal
  coverage "1999-Present"; values are **assessed, not market** (metadata note).
- **Lake View township:** `township_code='73'`, `township_name='Lake View'`;
  **2,647,864** parcel-year rows (all years).
- **Lake View year counts, 2022–2026 (MEASURED):**

| year | rows |
|---|---:|
| 2022 | 100,885 |
| 2023 | 101,047 |
| 2024 | 100,868 |
| 2025 | 100,534 |
| 2026 | 100,607 |

- **2024/2025 cycle status:** both years are present and fully populated. For Lake View,
  `count(certified_tot)` equals total rows in every year checked (2023–2026):
  101,047 / 100,868 / 100,534 / 100,607 respectively. The dataset metadata exposes **no
  explicit reassessment-cycle field** (custom fields are only temporal coverage, geographic
  coverage/unit, source system `iasWorld`, and bi-weekly publishing). So: 2024 and 2025
  certified values are in the data; the agency does not label the cycle in the metadata.

### 5b. Assessor - Parcel Universe (Current) — CONFIRMED (ward filter works)

- **id:** `pabr-t5kh`
- **endpoint:** `https://datacatalog.cookcountyil.gov/resource/pabr-t5kh.json`
- **ward filter:** `$where=ward_num='44'` — **text-typed**; unquoted `44` returns
  `query.soql.type-mismatch`. Quoted probe → **HTTP 200, 2 rows**.
- **schema (selected; 124 columns):** `pin:text, pin10:text, year:number, class:text,
  triad_name:text, triad_code:text, township_name:text, township_code:text,
  nbhd_code:text, tax_code:text, zip_code:text, lon:number, lat:number,
  x_3435:number, y_3435:number, census_block_group_geoid:text, census_block_geoid:text,
  census_tract_geoid:text, ward_num:text, ward_chicago_data_year:text,
  chicago_community_area_num:text, chicago_community_area_name:text, ...`
- **coverage:** `min(year)=max(year)=2026` — current-year universe only.
- **Ward 44 volume:** **18,003** parcels.
- **Ward vintage:** `ward_chicago_data_year='2023'` for all 18,003 rows — **matches pinned
  M4 (2023 wards)**. Safe to use the tag for current-year Ward 44.
- **Ward 44 class mix (MEASURED, top 10):** 299 → 13,884; 211 → 1,473; 206 → 275;
  315 → 247; EX → 242; 278 → 221; 212 → 220; 295 → 158; 391 → 132; 210 → 115.
  Residential classes dominate (299 is the condo class; 2xx are residential).
- **Use:** this is the ward/PIN bridge. Pull Ward 44 PINs here, then join
  `uzyt-m557` on zero-padded 14-digit `pin` and `year`.

### 5c. Assessor - Parcel Universe (Historical) — CONFIRMED, with a ward-vintage trap

- **id:** `nj4t-kc8j`
- **endpoint:** `https://datacatalog.cookcountyil.gov/resource/nj4t-kc8j.json`
- **ward filter:** `$where=ward_num='44'` (text) → HTTP 200.
- **coverage:** years 2003–2026. Ward 44 counts run 16,466 (2003) → peak 20,455 (2014) →
  18,003 (2026); full series returned by `$group=year`.
- **CRITICAL:** `ward_num` is **not one vintage**. For Ward 44 rows, the distribution is
  `ward_chicago_data_year='2003'` → 229,568 rows; `'2015'` → 155,884; `'2023'` → 72,456.
  A naive `ward_num='44'` across all years mixes three ward maps.
  **For current-ward analysis add `AND ward_chicago_data_year='2023'`.**

### 5d. Assessor residential characteristics — CONFIRMED (schema only)

- `x54s-btds` *Residential Single and Multi-Family Improvement Characteristics*
  (fewer than 7 units), annual 1999–present. Fields include `pin, year, card, class,
  township_code, char_yrblt, char_bldg_sf, char_land_sf, char_beds, char_rooms,
  char_fbath, char_hbath, char_frpl, char_type_resd, char_cnst_qlty, char_apts,
  char_bsmt, char_heat, char_gar1_*`.
- `3r7i-mrz4` *Residential Condominium Unit Characteristics* is the condo counterpart.
- Neither has a ward field; join by PIN. Not probed beyond metadata.

---

## TARGET 6 — Affordable housing / development pipeline (report only)

### 6a. Affordable Rental Housing Developments — CONFIRMED, no ward

- **id:** `s6ha-ppgi`
- **endpoint:** `https://data.cityofchicago.org/resource/s6ha-ppgi.json`
- **schema:** `community_area:text, community_area_number:number, property_type:text,
  property_name:text, address:text, zip_code:text, phone_number:text,
  management_company:text, units:number, x_coordinate:number, y_coordinate:number,
  latitude:number, longitude:number, location:location`.
- **ward filter does not exist** (`query.soql.no-such-column: ward`). Use
  `$where=community_area_number=6` for Lake View → **HTTP 200, 2 rows** (sample:
  Low-Line Commons, ARO, 8 units; Britton Bud Apts., Senior).
- Coverage: updated `2024-12-30`; point-level, no ward. Report only, not retrieved.

### 6b. Development-pipeline status

There is **no dataset named "development pipeline"** on either portal. Proxies that do
exist, reported only and not fetched:
- `j4h8-ug9m` Additional Dwelling Unit Preapproval Applications — closest published
  pipeline signal for small infill.
- `iekz-rtng` Financial Incentive Projects - (TIF-Funded) Economic Development.
- `nifi-zqag` Zoning and `dj47-wfun` Boundaries - Zoning Districts (current).
- `yvj4-y3fb` map Affordable Housing Units by Community Area — derived view, no new data.
- `yhcw-iu53` Foreclosed Rental Property.

---

## Off-list finds (one line each — reported, never fetched)

- `hec5-y4x5`, `uxic-zsuj`, `9ksk-na4q`, `3c9v-pnva`, `97t6-zrhs`, `me59-5fac`,
  `7as2-ds3y` — historical 311 per-category extracts; superseded by `v6vf-nfxy`.
- `hgdw-64h3` Bike Racks (point) — bike parking inventory, not routes.
- `85ca-t3if` Traffic Crashes - Crashes (point) with ward/community fields.
- `pubx-yq2d` Transportation Department Permits and `ndbz-vy4e` Roadway Construction
  Moratoriums — street-work context, not calming infrastructure.
- `wvhk-k5uv` Assessor - Parcel Sales; `y282-6ig3` Assessor - Appeals;
  `6yjf-dfxs` Assessor - Permits — possible value/appeal/permit trend joins.
- `qfyy-956j` Active Shared Housing Registrations; `7bzs-jsyj` House Share Prohibited
  Buildings List — housing-regulation context.
- `3ruk-9tc6`, `3mrj-q4nu`, `cst9-38iy` CDOT performance-metric filters — metrics only,
  no locations.

---

## Status summary

| # | Target | Id | Status |
|---|---|---|---|
| 1 | 311 Service Requests | `v6vf-nfxy` | **CONFIRMED** — ward 44; 93,695 all-time / 29,470 last 24 mo; created_date 2018-07-01→2026-11-23 |
| 2 | Crimes 2001–Present | `ijzp-q8t2` | **CONFIRMED** — ward 44; 114,976 all-time / 7,684 last 24 mo; `primary_type` |
| 3 | Building Permits | `ydr8-5enu` | **CONFIRMED** — ward 44; 18,336 all-time / 1,310 last 24 mo; 9 permit types |
| 4 | Bike Routes | `hvv9-38ut` | **CONFIRMED** — MultiLineString, no ward, `within_box` works; 13 seg / 5.06 mi in M4 bbox |
| 4 | Speed humps / traffic circles / curb bump-outs | — | **GAP** — metrics-only or absent; no location layer |
| 5 | Assessor - Assessed Values | `uzyt-m557` | **CONFIRMED** — parcel/year/class/value, 1999–2026, no ward; Lake View code 73 |
| 5 | Assessor - Parcel Universe (Current) | `pabr-t5kh` | **CONFIRMED** — `ward_num='44'`; 18,003 parcels; 2023 ward vintage |
| 5 | Assessor - Parcel Universe (Historical) | `nj4t-kc8j` | **CONFIRMED** — ward filter works but mixes 2003/2015/2023 vintages |
| 5 | 2024/2025 Lake View cycle | — | **PARTIAL** — both years populated/certified; no cycle label in metadata |
| 6 | Affordable Rental Housing | `s6ha-ppgi` | **CONFIRMED** — CA 6 filter; no ward |
| 6 | Development pipeline | — | **GAP** — no single dataset; proxies listed |

S5-SCOUT-OK
