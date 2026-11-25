# MANIFEST-CANDIDATES-VIOL — CHARGE-ATTR-SCOUT-VIOL-v1 (read-only scout)

**Seat:** SCOUT-VIOL. **Probe date:** 2026-11-25 (session clock). **Status:** COMPLETE,
verdict SCOUT-CLEAN with two SCOUT-EMPTY families. No downloads, no CSV captures,
no API writes, no git writes, no deletions. Every id below entered only after a
`$select=count(*)` probe **and** a `$limit=1` shape row. Read-only probes only.

**Portal host:** `data.cityofchicago.org` (Socrata). Catalog:
`api.us.socrata.com/api/catalog/v1` with `domains=data.cityofchicago.org`.
Browser User-Agent required from this host (S5 census method note, line 31).

## A0 baseline (first action, recorded verbatim)

- `git rev-parse HEAD` = `8aebbf0aa957d6140a5adeb044fc84d95c7a6d9f`
- `git status --short`:
  ` M dossier-2e/slices/source_manifest.csv`
  `?? $COMMANDCODE_SCRATCHPAD/`
  `?? attribution/captures/.e6-recordnumbers.json`, `.e6e7-census.json`, `.manifest-check.json`
  `?? attribution/reviews/judge-prompt-cap-e1.md`, `judge-verdict-cap-e1.md`
  `?? logs/ATTR-JUDGE.log`, `ATTR-JUDGEb.log`, `ATTR-JUDGEc.log`, `ATTR-JUDGEc2.log`, `ATTR-PACK.log`,
  `ATTR-SCOUT-A.log`, `ATTR-SCOUT-Ac.log`, `ATTR-SCOUT-B.log`, `ATTR-SCOUT-Bc.log`, `ATTR-SCOUT-C.log`,
  `ATTR-SCOUT-JUDGE.log`, `CAP-D2EXTRACT.log`, `CAP-D2EXTRACTb.log`, `CAP-E13E14.log`, `CAP-E8.log`,
  `CAP-ISBE.log`, `CAP-PORTGEO.log`, `CAP-PORTGEOb.log`, `CAP-PORTGEOd.log`, `CAP-PORTGEOe.log`,
  `JUDGE-CAP-E1.log`, `JUDGE-CAP-E1b.log`, `SCOUT-VIOL.log`
- Nothing in the baseline was tidied, staged, committed, or deleted.

## Id recovery (311 resource)

Stage-5 manifest line 6 names the 311 resource as "311 resource per scout
(6mkv or scout id)". `6mkv` is **not** a dataset id — it is the Socrata computed
region `:@computed_region_6mkv_f3dw` (Zip Codes) in the dataset's own column
list (M4 below). The exact id was recovered from `deliverables/S5-census.md`
line 46: **Resource `v6vf-nfxy` (scout-confirmed)**, URL
`https://data.cityofchicago.org/resource/v6vf-nfxy.csv`, `$select=created_date,ward,sr_type,community_area,latitude,longitude`,
`$where=ward=44 AND created_date>='2024-11-23T00:00:00'`.

---

## SECTION 1 — known 311 baseline (v6vf-nfxy), re-measured

Endpoint: `https://data.cityofchicago.org/resource/v6vf-nfxy.json`
Metadata: `https://data.cityofchicago.org/api/views/v6vf-nfxy.json`

**Counts (measured):** citywide `count(*)` = **15,035,414** (P1); ward 44 all-time
= **93,768** (P2). Ward 44 `Building Violation`: all-time **2,063** (P6);
rolling 24 months from 2024-11-25 = **652** (P7); gated R1 window
2024-11-23..2026-11-23 = **652** (P7b). The gated figure reproduces the
A-311BASE baseline (`verified/stage-5/R1-311.csv`, 652 rows). My own 24-month
group-by ranks `Building Violation` **12th** (P8) where the judge record says
rank 11 of 29,470 — same measured count, different group-by scope/window edge;
recorded as ambiguity A-V3, not as a contradiction of the count.

**Ward-44 24-month SR classes of building relevance (P8/P9, exact counts):**

| sr_type | ward44 24mo | ward44 all-time (P5) |
|---|---:|---:|
| Building Violation | 652 | 2,063 |
| No Building Permit and Construction Violation | 164 | 631 |
| Buildings - Plumbing Violation | 163 | 547 |
| Vacant/Abandoned Building Complaint | 13 | 78 |
| (Abandoned Vehicle Complaint — not building) | 547 | 1,745 |
| (Sanitation Code Violation — not building) | 527 | 1,620 |

`owner_department` for all four building classes, citywide = **DOB - Buildings**
only (321,127 rows; P10). **SCOUT-EMPTY:** no ward-44 SR type containing
`DANGEROUS` exists (P5/P9 keyword group-by returned no such class); the
`upper(sr_type) like '%ABANDON%'` family resolves to Vacant/Abandoned Building
Complaint (13) and Abandoned Vehicle Complaint (547), the latter non-building.

**Ward-44 Building Violation shape row (P11):** `sr_number=SR22-00504758`,
`sr_type=Building Violation`, `sr_short_code=BBA`, `owner_department=DOB - Buildings`,
`created_date=2022-03-28T19:08:30`, `street_address=2827 N CLARK ST`,
`ward=44`, `community_area=6`, `latitude=41.93363046099127`,
`longitude=-87.64529292442934`, `duplicate=true`, `parent_sr_number=SR22-00504749`.

**Field list verbatim (P4, 48 columns, `fieldName | dataType`):**
`sr_number|text`, `sr_type|text`, `sr_short_code|text`, `created_department|text`,
`owner_department|text`, `status|text`, `origin|text`, `created_date|calendar_date`,
`last_modified_date|calendar_date`, `closed_date|calendar_date`, `street_address|text`,
`city|text`, `state|text`, `zip_code|text`, `street_number|text`, `street_direction|text`,
`street_name|text`, `street_type|text`, `duplicate|checkbox`, `legacy_record|checkbox`,
`legacy_sr_number|text`, `parent_sr_number|text`, `community_area|number`, `ward|number`,
`electrical_district|text`, `electricity_grid|text`, `police_sector|text`,
`police_district|text`, `police_beat|text`, `precinct|text`, `sanitation_division_days|text`,
`created_hour|number`, `created_day_of_week|number`, `created_month|number`,
`x_coordinate|number`, `y_coordinate|number`, `latitude|number`, `longitude|number`,
`location|location`, `:@computed_region_rpca_8um6|number`,
`:@computed_region_vrxf_vc4k|number`, `:@computed_region_6mkv_f3dw|number`,
`:@computed_region_bdys_3d7i|number`, `:@computed_region_43wa_7qmu|number`,
`:@computed_region_du4m_ji7t|number`.

**Filter path:** native numeric `ward` column + exact `sr_type` + `created_date`.
No geocode join needed. **Time depth:** gated R1 measured range
`2024-11-23T00:05:47` → `2026-11-22T19:45:25` (S5 census line 55); all-time
ward depth established by the 93,768 / 2,063 counts; citywide earliest not
separately probed. **Cadence:** `rowsUpdatedAt` = 2026-11-25 17:56 UTC,
`viewLastModified` = 2026-06-15 21:48 UTC — continuously refreshed.
**Disposition:** already gated (`verified/stage-5/R1-311.csv`); no re-capture
proposed. This is the BASELINE that Buildings candidates are ranked against.

---

## SECTION 2 — VERIFIED candidate manifest (ranked)

### RANK 1 — `6br9-quuz` "Ordinance Violations" — RECOMMENDED retrieval source

- **Endpoint:** `https://data.cityofchicago.org/resource/6br9-quuz.json` (`.csv` for capture)
- **Verification:** `count(*) = 825,531` citywide (V3); `$limit=1` shape row
  `id=f0abd036…`, `ward=16`, `issuing_department=Buildings`,
  `violation_description="Remove work performed without permit… (13-32-130, 13-32-290)"`,
  `respondents=DANIELITO VALENTIN`, `violation_date=2025-05-16T09:00:00` (V3).
- **Ward counts (W1/W2/W3):** ward 44 all-time **8,713**; 24-month
  (`violation_date >= 2024-11-25`) **102**; 100% of ward-44 rows carry
  `issuing_department='Buildings'` (group-by, single row).
- **Filter path:** native numeric `ward=44` (works; quoted `ward='44'` not needed).
  No geocode join. Optional department narrowing `issuing_department='Buildings'`.
- **Time depth (W4):** `min(violation_date)=2000-04-11T09:00:00`,
  `max(violation_date)=2026-09-15T09:00:00` — ~2-month publication tail.
- **Cadence:** `rowsUpdatedAt` = 2026-11-25 13:00 UTC (daily refresh).
- **Field list verbatim (M3, 24 native + 5 computed):**
  `id`, `docket_number`, `nov_number`, `address`, `street_number`,
  `street_direction`, `street_name`, `street_type`, `ward`, `issuing_department`,
  `hearing_date`, `case_disposition`, `imposed_fine`, `admin_costs`,
  `last_modified_date`, `violation_date`, `violation_code`,
  `violation_description`, `respondents`, `latitude`, `longitude`, `location`,
  `:@computed_region_awaf_s7ux`, `:@computed_region_6mkv_f3dw`,
  `:@computed_region_vrxf_vc4k`, `:@computed_region_bdys_3d7i`,
  `:@computed_region_43wa_7qmu`.
- **Why rank 1:** only Buildings-department source with a native ward column,
  named respondents, violation code/description, and daily cadence. Gives
  *issued violations* (102 in 24mo) against the 311 *complaint* baseline (652).

### RANK 2 — `22u3-xenr` "Building Violations" — VERIFIED, GEOMETRY JOIN REQUIRED

- **Endpoint:** `https://data.cityofchicago.org/resource/22u3-xenr.json`
- **Verification:** `count(*) = 2,038,228` citywide (V1); `$limit=1` shape row
  `id=7572650`, `violation_code=EL0020`, `violation_status=OPEN`,
  `violation_description="SUPPORT FIXTURES"`, `department_bureau=CONSERVATION`,
  `address=6838 S JEFFERY BLVD`, `violation_date=2026-11-24` (V1).
- **Ward counts (B1/B2):** **NO `ward` column** (`no-such-column` on direct
  select, E4). Ward-44 bbox `within_box(location, 41.93262443439, -87.666490899749,
  41.954394844908, -87.631834025188)` (bbox derived from the named
  `verified/stage-5/R1-311.csv`, 29,470 ward-44 lat/lon rows): all-time **34,503**,
  24-month (`violation_date >= 2024-11-25`) **1,335**. Bbox is an approximation
  of the ward polygon; an exact ward-44 geometry join must precede any capture.
- **Filter path:** address + `latitude`/`longitude`/`location` only →
  **FLAGGED: geocode/spatial join required**. Computed regions exist
  (`:@computed_region_43wa_7qmu`, `:@computed_region_awaf_s7ux`) but their values
  are boundary row ids, not ward numbers (sample in ward-44 bbox: `25` / `38`
  for `1032 W OAKDALE AVE`, E5) — no direct ward predicate.
- **Time depth (B1):** `min(violation_date)=2006-01-01`,
  `max(violation_date)=2026-11-23`.
- **Cadence:** `rowsUpdatedAt` = 2026-11-25 08:11 UTC (daily refresh).
- **Field list verbatim (M1, 23 native + 6 computed):**
  `id`, `violation_last_modified_date`, `violation_date`, `violation_code`,
  `violation_status`, `violation_status_date`, `violation_description`,
  `violation_location`, `violation_inspector_comments`, `violation_ordinance`,
  `inspector_id`, `inspection_number`, `inspection_status`, `inspection_waived`,
  `inspection_category`, `department_bureau`, `address`, `street_number`,
  `street_direction`, `street_name`, `street_type`, `property_group`, `ssa`,
  `latitude`, `longitude`, `location`, `:@computed_region_vrxf_vc4k`,
  `:@computed_region_6mkv_f3dw`, `:@computed_region_rpca_8um6`,
  `:@computed_region_bdys_3d7i`, `:@computed_region_43wa_7qmu`,
  `:@computed_region_awaf_s7ux`.
- **Why rank 2:** richest violation-level detail (ordinance text, inspector
  comments, status history) but spatial-only ward path and 34,503 bbox rows.

### RANK 3 — `7nii-7srd` "311 SRs - Vacant and Abandoned Buildings Reported - Historical"

- **Endpoint:** `https://data.cityofchicago.org/resource/7nii-7srd.json`
- **Verification:** `count(*) = 65,119` citywide (V6); `$limit=1` shape row
  `service_request_type=Vacant/Abandoned Building`, `ward=7`,
  `date_service_request_was_received=2018-12-17`, `is_building_open_or_boarded_=Open`
  (V6).
- **Ward counts / depth (W5):** ward 44 **90** rows,
  `2010-04-07` → `2018-04-01`; native numeric `ward` (no join).
- **Cadence:** historical/frozen (last catalog update 2026-03-20; data ends 2018).
- **Field list (M2, native):** `service_request_type`, `service_request_number`,
  `date_service_request_was_received`, `location_of_building_on_the_lot_if_garage_change_type_code_to_bgd_`,
  `is_building_open_or_boarded_`, `is_the_building_currently_vacant_or_occupied_`,
  `is_the_building_vacant_due_to_fire_`, `any_people_using_property_homeless_childen_gangs_`,
  `address_street_number`, `address_street_direction`, `address_street_name`,
  `address_street_suffix`, `zip_code`, `x_coordinate`, `y_coordinate`, `ward`,
  `police_district`, `community_area`, `latitude`, `longitude`, `location`,
  plus 5 `:@computed_region_*` columns.
- **Why rank 3:** measured but stale (8-year-old tail); historical cross-check
  only, not a current retrieval source.

---

## SECTION 3 — REJECTED / ZERO-RELEVANCE (evidence attached; none entered as candidates)

| id / label | evidence | reason |
|---|---|---|
| `6mkv` (stage-5 manifest's alternative id) | `GET /resource/6mkv.json?$select=count(*)` → **HTTP 404**, `{"code":"dataset.missing","error":true,"message":"Not found"}` (R1) | not a dataset; a computed-region field code in `v6vf-nfxy` |
| `ezdy-f2qs` ("Vacant and Abandoned Buildings Violations Change - 6/28/2021", catalog type `story`) | `GET /resource/ezdy-f2qs.json?$select=count(*)` → **HTTP 403**, `"no row or column access to non-tabular tables"` (R2) | non-tabular story resource |
| `awqx-tuwv` ("Ordinance Violations (Buildings)", catalog type `filter`) | `GET /resource/awqx-tuwv.json?$select=count(*)` → HTTP 200, **825,531** — identical to `6br9-quuz` (R3) | saved filter alias of `6br9-quuz`, not a distinct dataset; reported, not entered |
| `kc9i-wq85` "Vacant and Abandoned Buildings - Violations" | verified id: `count(*)=5,012`, valid `$limit=1` row (V2); ward-44 bbox all-time **0** and 24mo **0** (B3/B4); `violation_date` probe → `query.soql.no-such-column` (E2; correct column is `issued_date`) | verified but **zero ward-44 relevance**; last rows 2025-10-08 |
| `crg5-4zyp` "Building Code Scofflaw List" | verified id: `count(*)=701`, valid shape row (V4); numeric `ward=44` → `query.soql.type-mismatch` (E1); quoted `ward='44'` → **0** (W6); `ward like '%44%'` → `[]` (E6); top wards 7/8/6/16/28… | verified but **zero ward-44 rows**; list of chronic offenders, not violation events |
| `ujwc-724r` "Micro-Market Recovery Program - Violations and Inspections" | verified id: `count(*)=275,854`, valid shape row (V5); `ward=44` → **0** (W7/W8); `ward like '%44%'` → type-mismatch (numeric ward, E7); top wards 20/8/16/27/37/17/3/31 | verified but **zero ward-44 rows**; MMRP target zones exclude ward 44 |

**SCOUT-EMPTY families (measured, not unattempted):** (a) no `DANGEROUS` SR class
in ward 44; (b) three verified datasets have zero ward-44 rows; (c) catalog
`q=unsafe building` → `resultSetSize: 0` (C3).

**Probe author errors, disclosed (all retried successfully, no data fetched):**
E3 — stray `where_arg` on first bbox calls → `"Unrecognized arguments [where_arg]"`;
E4 — `22u3-xenr` computed-region sample selected nonexistent `ward`;
E2/E1/E7 — column/type mismatches listed above.

---

## SECTION 4 — proposed retrieval manifest sketch (FOR ORCHESTRATOR LOCK; not executed)

**RETR-0 — 311 baseline (no action):** `v6vf-nfxy`, already gated as
`verified/stage-5/R1-311.csv`; 652 Building Violation rows / 29,470 rows.

**RETR-1 — primary Buildings-department retrieval:**
- endpoint: `https://data.cityofchicago.org/resource/6br9-quuz.csv`
- filter: `$where=ward=44` (optional `AND issuing_department='Buildings'`,
  measured redundant) + `$select=id,docket_number,nov_number,address,ward,issuing_department,hearing_date,case_disposition,imposed_fine,admin_costs,last_modified_date,violation_date,violation_code,violation_description,respondents,latitude,longitude`
- expected count: **8,713 all-time**; **102** with
  `AND violation_date>='2024-11-25T00:00:00'`; 24mo slice is the campaign-relevant one.
- size gate: 16 columns × ≤8,713 rows — small; full all-time capture feasible.
- join: native ward; address/lat-lon available for PIN/parcel join.

**RETR-2 — secondary rich-detail retrieval (geometry gate first):**
- endpoint: `https://data.cityofchicago.org/resource/22u3-xenr.csv`
- filter: exact ward-44 polygon spatial join on `location` (NOT the bbox alone);
  provisional bbox predicate `within_box(location, 41.93262443439, -87.666490899749, 41.954394844908, -87.631834025188)`
- expected count: **34,503 all-time bbox** / **1,335 bbox 24mo** — bbox figures are
  upper-bound approximations until the polygon join is measured.
- field list: the 26 native fields listed in Rank 2; flag geocode join in manifest.
- orchestrator must lock whether the polygon join is in-scope before any retrieval charge.

**RETR-3 — historical (optional, low value):** `7nii-7srd`, `$where=ward=44`,
expected 90 rows, 2010–2018; not recommended for current-state claims.

## SECTION 5 — probe ledger (all read-only)

| id | URL / query | result |
|---|---|---|
| P1 | `v6vf-nfxy.json?$select=count(*)` | 15,035,414 |
| P2 | `v6vf-nfxy.json?$select=count(*)&$where=ward=44` | 93,768 |
| P3 | `v6vf-nfxy.json?$limit=1` | shape row SR26-02356297 |
| P4 | `api/views/v6vf-nfxy.json` | 48 columns, name/epochs |
| P5 | `v6vf-nfxy.json?$select=sr_type,count(*)&$where=ward=44 AND (upper(sr_type) like '%BUILDING%' OR … )&$group=sr_type` | 8 classes, no DANGEROUS |
| P6 | exact `sr_type='Building Violation'` ward44 | 2,063 |
| P7 | + `created_date>='2024-11-25T00:00:00'` | 652 |
| P7b | + gated window bounds | 652 |
| P8 | ward44 24mo group-by top 20 | Building Violation rank 12 |
| P9 | ward44 24mo building-class group-by | 652/547/527/164/163/59/13/13 |
| P10 | building classes group-by owner_department | DOB - Buildings 321,127 |
| P11 | ward44 Building Violation `$limit=1` | SR22-00504758 |
| C1–C5 | catalog q = `building violations`(18), `dangerous building`(3), `unsafe building`(0), `vacant abandoned building`(4), `building code`(66) | dataset ids listed above |
| M1–M5 | `api/views/<id>.json` for 22u3-xenr, kc9i-wq85, 6br9-quuz, crg5-4zyp, ujwc-724r | field lists + cadence epochs |
| V1–V6 | count + limit=1 for all six shortlisted ids | all non-zero, valid shapes |
| W1–W8 | ward-filtered counts/depth/quoted retries | values in Sections 2–3 |
| B1–B4 | ward44 bbox counts for 22u3-xenr / kc9i-wq85 | 34,503 / 1,335 / 0 / 0 |
| R1–R3 | invalid/non-tabular/alias id probes | 404 / 403 / alias count |
| E1–E7 | failed probes (type/column/author error) | verbatim messages above |

**Acceptance:** SCOUT-CLEAN — every entered id has count + shape evidence and
the manifest separates VERIFIED / REJECTED. SCOUT-EMPTY — dangerous-building
class family and three verified datasets' ward-44 relevance are measured zeros.
No id entered unverified. No downloads, no captures, no git writes.
