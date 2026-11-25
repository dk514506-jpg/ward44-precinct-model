# MANIFEST CANDIDATES — SCOUT-A (E1–E5)

Read-only discovery. Verdict vocabulary: PROBED / SCOUT-BLOCKED / DECLARED-GAP.
Field presence from `/api/views/<id>.json` metadata only; counts from one
`$select=count(*)`-style aggregate per item (no row fetch). No captures.

## ON-DISK CONTEXT CITED (never re-derived)
- `attribution/RETRIEVAL-SCOUT-TODO.md`: ward universe 5,137 distinct pin10
  (5,230 rows); stored owner-year/parcel-address source covers 5,133 of them
  (4 absent); sales 35,985 rows (buyer_name/seller_name); BOR 120,697 +
  Assessor 42,070 decision rows; TIF 5 boundaries + 18 projects; 5,086
  clusters; the mailing capture carries NAME strings only.
- `dossier-2e/slices/source_manifest.csv` rows PRE-LOCK-PROBE-B / SLICE-B:
  3723-97qp on `datacatalog.cookcountyil.gov`; captured select took only
  `pin,pin10,year,owner_address_name,mail_address_name,prop_address_full,row_id`;
  filter template `$where=substring(pin,1,10) IN ({chunk_pins})`.
- `dossier-2e/reviews/judge-slices-stderr.log`: full mailing street columns
  present on 3723-97qp (sample-row header, NOT used here for field presence).

## E1 — MAILING-ADDRESS SUPPLEMENT — PROBED
- Host verification: HTTP 200 on `https://datacatalog.cookcountyil.gov/api/views/3723-97qp.json`;
  id `3723-97qp`, name `Assessor - Parcel Addresses`, rowsUpdatedAt `1794745694`.
- Metadata field list (18 fields): `pin`, `pin10`, `year`, `prop_address_full`,
  `prop_address_city_name`, `prop_address_state`, `prop_address_zipcode_1`,
  `mail_address_name`, `mail_address_full`, `mail_address_city_name`,
  `mail_address_state`, `mail_address_zipcode_1`, `owner_address_name`,
  `owner_address_full`, `owner_address_city_name`, `owner_address_state`,
  `owner_address_zipcode_1`, `row_id`. All `text` except `year` (`number`).
  Confirms full street/city/state/ZIP columns for BOTH mail and owner address,
  beyond the `*_name` columns in the cited on-disk SLICE-B select.
- Hard count (single aggregate, no row fetch): `count(*) = 50,672,323`;
  `count(pin) = 50,672,323`; `count(pin10) = 50,672,323`;
  `count(mail_address_full) = 48,015,481`;
  `count(owner_address_full) = 48,505,372`; `count(year) = 50,672,323`.
- PIN/address key fields: `pin` (14-digit form; on-disk SLICE-B filter uses
  `substring(pin,1,10)`), `pin10` (10-digit form, directly present), plus
  `mail_address_full` / `owner_address_full` and their city/state/ZIP columns.
- Ward-scope filter path: `$where=substring(pin,1,10) IN ({chunk_pins})`
  (on-disk SLICE-B template, cited above); equivalent on the native `pin10`
  column: `$where=pin10 IN ({chunk_pins})`. Both key columns confirmed
  aggregable by the count query.
- Later-capture select list: `pin, pin10, year, mail_address_full,
  mail_address_city_name, mail_address_state, mail_address_zipcode_1,
  owner_address_full, owner_address_city_name, owner_address_state,
  owner_address_zipcode_1`.
- Capture-size estimate: on-disk SLICE-B is 47,926,968 B / 457,565 rows for
  7 selected columns (~105 B/row); 11 columns scale to ~165 B/row. Full
  county-wide 11-column select ≈ 50,672,323 × 165 B ≈ 8.4 GB. A repeat
  ward-scoped slice of ~457,565 rows ≈ 75 MB. Chunk by pin10 as before.

## E2 — LOBBYIST GIFTS — PROBED
- Host verification: HTTP 200 on `https://data.cityofchicago.org/api/views/p9p7-vfqc.json`;
  id `p9p7-vfqc`, name `Lobbyist Data - Contributions`, rowsUpdatedAt `1795515620`.
- Metadata field list (10 fields): `contribution_id` (number),
  `period_start` (calendar_date), `period_end` (calendar_date),
  `contribution_date` (calendar_date), `recipient` (text), `amount` (number),
  `lobbyist_id` (number), `lobbyist_first_name` (text),
  `lobbyist_last_name` (text), `created_date` (calendar_date).
  Recipient/amount/date-type fields confirmed. NO employer column exists in
  this view (measured from metadata): lobbyist identity is carried by
  `lobbyist_id` + first/last name only.
- Hard count (single aggregate, no row fetch): `count(*) = 9,315`;
  `count(recipient) = 9,315`; `count(amount) = 9,315`;
  `count(lobbyist_id) = 9,315`; `count(contribution_date) = 9,315`.
- PIN/address key fields: none in this view; it is a contributor–recipient
  table, not a parcel table.
- Ward/committee filter path: no `ward` column in metadata. Committee-side
  filtering is via the text field `recipient`; date-scope via
  `period_start` / `period_end` / `contribution_date`. No named-entity
  values probed.
- Capture-size estimate: 9,315 rows × 10 fields; at ~80–120 B/row ≈
  0.75–1.1 MB for a full 10-column capture. Small enough for one chunk.

## E3 — BUSINESS LICENSES — PROBED
- Host verification: HTTP 200 on `https://data.cityofchicago.org/api/views/uupf-x98q.json`;
  id `uupf-x98q`, name `Business Licenses - Current Active`,
  rowsUpdatedAt `1795517731`. Candidate id is CORRECT on the named host;
  no catalog search needed. Metadata names source view `modifyingViewUid =
  r5kz-chrr`, independently verified on the same host as `Business Licenses`
  (full dataset, 37 non-computed + 5 computed columns, same core schema).
  uupf-x98q is a filtered view: `expiration_date > 2026-11-24` AND
  `upper(license_status) = 'AAI'`.
- Metadata field list (37 fields): `id`, `license_id`, `account_number`,
  `site_number`, `legal_name`, `doing_business_as_name`, `address`, `city`,
  `state`, `zip_code`, `ward`, `precinct`, `ward_precinct`, `police_district`,
  `community_area`, `community_area_name`, `neighborhood`, `license_code`,
  `license_description`, `business_activity_id`, `business_activity`,
  `license_number`, `application_type`, `application_created_date`,
  `application_requirements_complete`, `payment_date`, `conditional_approval`,
  `license_start_date`, `expiration_date`, `license_approved_for_issuance`,
  `date_issued`, `license_status`, `license_status_change_date`, `ssa`,
  `latitude`, `longitude`, `location`.
  Legal entity: `legal_name` / `doing_business_as_name`. Address: `address`,
  `city`, `state`, `zip_code`, `latitude`/`longitude`/`location`. Status:
  `license_status`, `license_status_change_date`. NO separate license-holder
  INDIVIDUAL name column exists (measured from metadata on both views);
  `legal_name` and `doing_business_as_name` are the only name fields.
- Hard count (single aggregate, no row fetch, on the named candidate id):
  `count(*) = 52,998`; `count(legal_name) = 52,998`;
  `count(doing_business_as_name) = 52,998`; `count(address) = 52,998`;
  `count(ward) = 48,888`; `count(license_status) = 52,998`.
  Full source `r5kz-chrr` count NOT measured (one-aggregate-per-item rule);
  its filter-free corpus is larger than 52,998 by construction.
- PIN/address key fields: no PIN; address key is `address` + `city` + `state`
  + `zip_code` (+ `location` point).
- Ward filter path: `$where=ward = 44` (`ward` is a number field, 48,888
  non-null rows in the active view); finer path `$where=ward_precinct = '44...'`.
- Capture-size estimate: 52,998 rows × ~12 selected text/number fields at
  ~120 B/row ≈ 6.4 MB for the active view; full source will be larger in
  proportion to its unmeasured count. Ward=44 subset is a small fraction.

## E4 — ZONING DOCKETS — DECLARED-GAP
- Scope: Zoning Board of Appeals cases AND zoning change requests on
  `data.cityofchicago.org`, per the charge. All catalog queries were
  domain-restricted with `domains=data.cityofchicago.org`; federated hits on
  other portals would prove nothing and none were used.
- Bounded attempt trail (3 rounds, then stop):
  1. `q=zoning board of appeals` → `resultSetSize 0` (no dataset);
     `q=zoning change requests` → `resultSetSize 12`, but the dataset hits
     were unrelated (speed-camera, building permits, vaccination, etc.), no
     docket dataset.
  2. `q=zoning` → 97; `q=appeals` → 3; `q=zoning change` → 12;
     `q=zoning docket` → 0. Dataset hits were `nifi-zqag` (Zoning),
     `dj47-wfun` (Boundaries - Zoning Districts current), `u9xt-hiju`
     (Parking Permit Zones) and similar; no appeal case / change-request
     dataset appeared.
  3. `q=board of appeals` → 0; `q=ZBA` → 0; `q=zoning case` → 11
     (Micro-Market Recovery Program cases and other unrelated datasets);
     `q=petitioner` → 0; `q=zoning hearing` → 1 (Micro-Market cases). Stop.
- Candidate verified on the named host: GET
  `https://data.cityofchicago.org/api/views/nifi-zqag.json` → HTTP 200,
  name `Zoning`, rowsUpdatedAt `1412275333`; description says OUTDATED and
  points to `7cve-jgbp` for current zoning districts. Its 10 fields are
  `the_geom` (multipolygon), `zone_type`, `zone_class`, `edit_statu`,
  `edit_date`, `pd_prefix`, `pd_num`, `ordinance_`, `shape_leng`, `shape_area`:
  a boundary layer, with NO petitioner/applicant field, NO PIN/address key,
  NO status/outcome field. It cannot serve the docket item.
- Measured reason for gap: after three domain-filtered catalog rounds, the
  host exposes zoning BOUNDARY datasets only; no dataset on this domain
  serves ZBA cases or zoning change requests. No count(*), PIN key or ward
  filter is applicable because no serving dataset exists; this is a source
  incapacity (DECLARED-GAP), not a probe failure. No principal-named queries
  were issued.

## E5 — BUILDING PERMITS (full) — PROBED
- Candidate discovery: catalog `q=building permits`, restricted to
  `domains=data.cityofchicago.org`, returned dataset `ydr8-5enu` (Building
  Permits); story `dmcg-xwb8` ignored. Host verification: HTTP 200 on
  `https://data.cityofchicago.org/api/views/ydr8-5enu.json`, name
  `Building Permits`, rowsUpdatedAt `1795525761`.
- Metadata field list: 123 fields = 117 native + 6 computed region fields.
  Core: `id`, `permit_`, `permit_status`, `permit_milestone`, `permit_type`,
  `review_type`, `application_start_date`, `issue_date`, `processing_time`;
  address/work: `street_number`, `street_direction`, `street_name`,
  `work_type`, `work_description`, `permit_condition`,
  `residential_unit_change`; 16 fee columns (`building_fee_paid` …
  `total_fee`); 15 contact slots each with `contact_N_type`,
  `contact_N_name`, `contact_N_city`, `contact_N_state`,
  `contact_N_zipcode` for N=1..15; location/key: `reported_cost`,
  `pin_list`, `community_area`, `census_tract`, `ward`, `xcoordinate`,
  `ycoordinate`, `latitude`, `longitude`, `location` (point); computed:
  `:@computed_region_rpca_8um6` (ZIP Codes), `:@computed_region_vrxf_vc4k`
  (Community Areas), `:@computed_region_6mkv_f3dw` (Zip Codes),
  `:@computed_region_bdys_3d7i` (Census Tracts),
  `:@computed_region_43wa_7qmu` (Wards),
  `:@computed_region_awaf_s7ux` (Historical Wards 2003-2015).
- Permittee/applicant/owner name check (measured from metadata): there are
  NO columns literally named permittee, applicant or owner. Name-bearing
  columns are `contact_N_name` (N=1..15), each paired with a `contact_N_type`
  role column; a later capture must fetch the type columns to know which
  contact is owner/applicant/permittee.
- Hard count (single successful aggregate, no row fetch):
  `count(*) = 853,832`; `count(permit_) = 853,832`;
  `count(contact_1_name) = 851,747`; `count(contact_2_name) = 805,083`;
  `count(contact_1_type) = 851,747`; `count(pin_list) = 387,265`;
  `count(ward) = 781,420`; `count(street_name) = 853,781`.
- PIN/address key fields: `pin_list` (text, sparse: 387,265 non-null);
  `street_number` (number) + `street_direction` + `street_name`;
  `latitude`/`longitude`/`location` for bbox scoping.
- Ward-scope filter path: `$where=ward = 44` (`ward` is a number field,
  781,420 non-null rows). On-disk SLICE-E template (cited from
  `dossier-2e/CHARGE-2E-PARCEL-SLICES-v1.md` lines 65–66) uses
  `permit_type` = DEMOLITION plus a lat/lon ward bbox; both paths are
  available, but `pin_list` is too sparse to be the primary join key.
- Size gate anchored on the stored slice: `dossier-2e/slices/context/
  slice-e-demolitions.csv`, 2,010 rows / 580,243 B ≈ 289 B/row for its
  16 columns (sha256 `d91cae594c5e3607326ed3786937c1c3d25408a1a9df4cc04ebea10685e592e5`,
  recorded in `dossier-2e/dossier-work/judge-seatd-stderr.log` line 290 and
  2,010 rows in `dossier-2e/GATES-2e.md` line 46). County-wide full permits
  corpus = 853,832 rows; a comparable 16-column select ≈ 247 MB, a
  name-bearing select with three contact name/type pairs ≈ 0.3–0.4 GB.
  Recommend ward-scoped or permit_type-scoped chunking, not a full capture.
- Bounded attempt trail: (1) domain-filtered catalog search found the id;
  (2) metadata GET succeeded; (3) aggregate attempt 1 failed with
  `query.soql.no-such-column: address` (invalid column in my query — no
  rows fetched), aggregate attempt 2 succeeded with the counts above.
  Stop at 3.
