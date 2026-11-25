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
