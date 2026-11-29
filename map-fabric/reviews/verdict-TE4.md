# Verdict TE4 — engineer seat, pairwise-on-TA4, review of CHARGE-MAP-WARD-FABRIC-v1

Lane/billing (verbatim): opencode lane via OpenRouter, model xiaomi/mimo-v2.6-pro (principal-named, live-resolved; DB model field is billing truth). Not commandcode/GOAT, not Nous, not Xiaomi local CLI.

## Gate record

| Check | Expected | Measured | Result |
|---|---|---|---|
| `CHARGE-MAP-FABRIC-QA-PANEL-v1.md` sha256 | pin in header | `bdcad391aa8574682408e13ec2768a4f8c5fd037cf586391ad284f6388eb657f` | MATCH |
| `CHARGE-MAP-WARD-FABRIC-v1.md` sha16 `238724b5e50f3766` | subject pin | `238724b5e50f376685fdc2489298bb9ae524c5191549b12d2cd9e755afb1a602` | MATCH |
| `reviews/verdict-TA4.md` complete | `DONE-TA4` marker | present at line 191 | PASS |
| Skeleton write-first | before measurement | written; marker last | PASS |

## Declared absences

- NO-FETCH honored: zero network calls except approved streets metadata checks (S1 Socrata API, S2 ArcGIS Online item metadata) below. No bulk geometry download.
- `ccao-classdict.csv` at `raw/stage-8b/` is a dead file (API error response "Not found", 7 JSONL lines). Not usable as a class dictionary. The real dictionary is `tables/class_translation.csv` (54 rows).

## §R — Re-measurement of base-estate inventory claims

All measured on disk this session with batched `python3` counters.

| # | Charge claim | Measured | Verdict |
|---|---|---|---|
| 1 | n4: 5,230 parcels, MultiPolygon, pin10/pin14/pid/precinct/area | 5,230 features, all MultiPolygon, props `poly_id/pin10/pinu/parceltype/pin14/pid/ward_precinct/n_parts/area_m2` | CONFIRMED (charge lists 5 of 9 props; omits `poly_id/pinu/parceltype/n_parts`; says "precinct" for `ward_precinct`) |
| 2 | b1: 6,917 footprints (area_m2, height_m, stories, year_built, cent_pin10, join_status) | 6,917 features, props confirmed + 7 extras (`area_ft2/bldg_id/bldg_sq_fo/bldg_statu/height_note/no_stories/shape_area`) | CONFIRMED |
| 3 | stage8: 5,230 rows, 12 cols | 5,230 data rows, 12 cols exactly as listed + `pin_lot_area_m2` extra | CONFIRMED |
| 4 | e15: 8,714 rows, geocoded, dated (2009→) | 8,713 data rows (8,714 lines incl. header); 21 cols; 8,710 geocoded (3 missing lat/lon); dates 2000-04-11 → 2026-09-15 | OFF-BY-ONE (8,713≠8,714); date range starts 2000 not 2009 (1,266 rows pre-2009) |
| 5 | assessor PIN↔address | 18,187 rows, 5,133 distinct pin10, cols `pin/pin10/tax_year/property_address/property_city/property_state/property_zip` | CONFIRMED |
| 6 | crs-deeds corridor subsets | corridor-baseline 324 rows, wrecking-wave1 841 rows | CONFIRMED |
| 7 | w44_institutions.csv | 42 rows, cols `org/category/status/url/boundary_description_verbatim/mapped_precincts/mapping_method/mapping_note` | CONFIRMED (no address/PIN/coord columns) |

---

## Pairwise pass on TA4 (concur / dissent / extend per item)

### TA4 F1 — pin10 not unique: 5,230 rows → 5,137 distinct pin10, 49 dups, max 24 parts
**CONCUR — exact match.** Measured: n4 5,230 features / 5,137 distinct pin10, 49 pins with >1 feature, 93 excess features, max `1420999001` with 24 parts. Stage8 identical: 5,230 rows / 5,137 distinct pin10, 49 dups. `poly_id` is the true unique key (5,230 distinct). The charge's Acceptance clause "1 row per physical parcel (5,230), pin10 unique" is self-contradictory — exactly one of {row-per-polygon, pin10-unique} can hold.

### TA4 F2 — unit_count sparsity: 0.0 on 4,029/5,230 (77%); 157 blank r6+unit
**CONCUR with precision note.** Measured: exactly-"0.0" = 4,029 (77.0%); blank = 157; nonzero = 1,044. TA4's headline "77%" counts only the exactly-0.0 rows. The full zero-or-blank rate is 4,186/5,230 (80.0%). The 157 blank-r6 rows are all `property_class='NO-R5'` — confirmed. Single-family classes 211/206/212/295/315/391 + 278/210 all have `unit_count='0.0'` on 100% of rows — confirmed exactly. All 1,039 class-299 rows have nonzero unit_count (range 2.0–654.0, 84 distinct values) — confirmed. **The dual-signal design has no second signal for the 4,186 zero/blank rows and exactly one signal (unit_count) for the 1,039 299-rows.**

### TA4 F3 — e15 has no pin10; address join 53%; 3 rows no coords; 539 rows 2020+
**CONCUR.** Measured: e15 columns contain zero pin fields. Exact address match against assessor addresses = 4,637/8,713 (53.2%) — TA4 reported 4,634 (53%); 3-row delta from normalization edge cases, same rate. Normalised match (suffix folding) = 4,637 (identical — the 53% ceiling is structural, not a normalisation artifact). 3 rows missing lat/lon — confirmed. 539 rows survive `violation_date >= 2020-01-01` — confirmed. 2020+ dispositions: Non-Suit 304, Default 95, Liable 92, Continuance 22, Not Liable 11, blank 11, Adj-Performance 4 — exact match. Nonzero fines 2020+: 191/539 — confirmed.

### TA4 F4 — both geojsons carry no CRS member
**CONCUR.** Measured: n4 top-level keys `['type','name','features']`, b1 `['b1_metadata','features','type']`. Neither has a `crs` key. Coordinates are WGS84 lon/lat (n4 `[-87.6489, 41.9401]`, b1 `[-87.6619, 41.9541]`). CRS is convention-only.

### TA4 F5 — b1 vintage 2015; stories='0' 48%; year_built 0/empty 43%
**CONCUR.** Measured: stories='0' on 3,323/6,917 (48.0%) — exact. year_built 0/empty on 2,957/6,917 (42.7%) — exact. b1_metadata confirms `height_column: 'ABSENT'`, `source_dataset: 'syp8-uezg'`, `rowsUpdatedAt` implies 2015 vintage. Footprint-inferred bands rest on ≤52% of footprints having a stories value.

### TA4 F6 — no 78x classes; institutions unkeyed
**CONCUR.** Measured: r6_class 78x = 0, property_class 78x = 0. Institutions: 42 rows, no address/PIN/coord columns. School-parcel overlay yields ∅.

### TA4 F7 — assessed_value zeros: 395/5,230 (7.6%)
**CONCUR.** Measured: 395 rows with assessed_value in {0, 0.0, blank} = 7.6%.

### TA4 S1-1 — e15 off-by-one (8,714 vs 8,713)
**CONCUR.** Measured: 8,713 data rows. Charge and panel charge both say 8,714. A6 re-pin is correct.

### TA4 S1-2 — "1 row per physical parcel, pin10 unique" unsatisfiable
**CONCUR.** See F1 above. Blocking confirmed.

### TA4 S1-3 — r6→band mapping unnamed for 44 of 50 classes
**DISSENT — partially.** The class dictionary EXISTS on disk at `tables/class_translation.csv` (54 rows, one per r6_class value). It maps every class to `official_code`, `official_description`, `bucket`, and `ambiguous` flag. TA4's claim that "the charge publishes no semantic table" is true — the CHARGE does not — but the DATA ESTATE does. The dictionary provides 8 buckets: `single_family` (11 classes), `flat_2_6` (2), `condominium` (3), `multifamily_7plus` (7), `commercial_mixed` (19), `institutional_exempt` (4), `vacant_special` (5), `special_unclear` (3). However, the bucket taxonomy does NOT map 1:1 to the charge's 8-band ladder (single family / duplex / three-flat / 4-6 / 7-12 / 13-30 / 31-50 / 51+). Residual gap: `flat_2_6` must split into 2/3/4-6; `multifamily_7plus` must split into 7-12/13-30/31-50/51+; `condominium` has no band analog. TA4's blocking severity is correct for the CHARGE text but the amendment should cite the existing dictionary, not ask MSD to write one from scratch. **Downgrade S1-3 from "unnamed for 44 of 50" to "dictionary exists on disk but bucket→band mapping is absent."**

### TA4 S1-3 factual error — class 211 is NOT single-family
**DISSENT — measured figure.** TA4 states "211 is the single-family workhorse (1,484, parceltype 1, unit 0)." The CCAO official description for class 211 is **"Apartment building with 2 to 6 units, any age"** (bucket `flat_2_6`). This is the single most common class (1,484 rows, 28.4%) and TA4 assigns it to the wrong band family. Similarly, class 299 is **"Residential condominium"** (bucket `condominium`), not "multi-flat" as TA4 states. The 1,039 299-rows with unit_count 2–654 represent condominium units, not rental flats. These two corrections affect 2,523/5,230 rows (48.2%) and change the band derivation substantially: 211 → 4-6 band (not single family), 299 → condominium/UNKNOWN (not multi-flat-by-count).

### TA4 S1-4 — UNKNOWN null-space unoperationalised
**CONCUR.** Measured: 157 blank-r6 (NO-R5) + 241 EX + all zero-unit non-299 classes = floor of ~8% UNKNOWN by class absence alone, larger with footprint-inferred. The charge sets no threshold, no per-band-source reporting shape, no numeric falsifier. S1-4 blocking confirmed.

### TA4 S1-5 — parceltype dictionary provenance void
**CONCUR.** The N4 close doc does not contain a parceltype meaning table. Defect-ledger 4's provenance is void. A4 is correct.

### TA4 S2-1 — e15→PIN join unspecified/unexecutable
**CONCUR.** Measured: no pin fields in e15; exact address match 53.2% ceiling (normalisation adds zero matches); 3 rows lack coords; 539 rows survive the date filter. The charge's "overlays joined by pin10" + "per-PIN aggregation from e15 filter" is unexecutable for e15 without a PIN-resolution rule. A5's two-primary-join + unresolved bucket is the right shape.

### TA4 S2-2 — disposition/fine semantics unspecified
**CONCUR.** Measured 2020+ dispositions exactly as TA4 reports. Non-Suit (304, 56% of 2020+ rows) means *not liable* — counting these as "violations per PIN" produces a map of dismissed cases. The charge's Acceptance demands "open-case flag, fine total per PIN" with no disposition whitelist. Blocking confirmed.

### TA4 S2-3 — value overlay zeros
**CONCUR.** Measured: 395 zero/blank assessed values (7.6%); deed overlay covers 203 distinct pins (3.9% of 5,137) — see extension E4 below.

### TA4 S3-1 — school overlay dead rule
**CONCUR.** Zero 78x classes. Institutions unkeyed. Overlay yields ∅.

### TA4 S3-2 — business proximity undefined
**CONCUR with correction.** Measured: r6_class 3xx = 507 rows (TA4 said 507 — confirmed). But per `class_translation.csv`, class 315 (243 rows) is `multifamily_7plus` and 391 (128 rows) is `multifamily_7plus` — these are RESIDENTIAL, not business. The actual `commercial_mixed` bucket is 19 classes totalling ~570 rows (517/318/597/592/590/591/529/530/522/531/593/523/527/528/580/236/501/516 + 212). The charge's "3xx classes" rule captures 315/391 as business when the CCAO dictionary says they are apartments. TA4 flags the collision but doesn't identify that 3xx ≠ business per the class dictionary.

### TA4 S3-3 — streets fallback metric/bbox unnamed
**CONCUR.** No completeness metric, no bbox in charge, no schema-map. A9 is correct.

### TA4 S4-1 — map "print resolution" unenforceable
**CONCUR.** No DPI, no pixel size, no projection, no legend rule. A10 is correct.

### TA4 S4-2 — CRS gate charge-silent
**CONCUR.** Both geojsons CRS-less. N4 close mandates EPSG:6454 for metrics. Charge's "no CRS drift" check is unperformable without a named target. A10 is correct.

### TA4 S5-2/3 — MVR strata; MCA calibration
**CONCUR.** Both advisory items correctly identified.

### TA4 M2-5 — NO-FETCH unenforceable
**CONCUR.** No allowlist log, no sandbox, no fetch ledger. A13 is correct.

---

## M1 — Charge quality (engineer pass)

### E1 BLOCKING — class 211 / 299 band-family misassignment (new, extends S1-3)
Per `class_translation.csv` (measured on disk): class 211 = "Apartment building with 2 to 6 units" (bucket `flat_2_6`), 1,484 rows. Class 299 = "Residential condominium" (bucket `condominium`), 1,039 rows. The charge's band ladder has no `flat_2_6` or `condominium` band. TA4's analysis assigns 211→single-family and 299→multi-flat-by-count — both wrong per CCAO semantics. The band derivation must be redone from the dictionary, not from TA4's assumptions. **2,523/5,230 rows (48.2%) are affected.**

### E2 BLOCKING — class_translation.csv bucket→band mapping gap (reframes S1-3)
The dictionary provides 8 buckets. The charge demands 8 bands. The mapping between them is:
- `single_family` (11 classes, ~2,472 rows) → "single family" band: direct
- `flat_2_6` (2 classes, 1,488 rows) → must split into "duplex"/"three-flat"/"4-6" using unit_count (but unit_count is 0.0 on 100% of 211/218 rows — so this is UNRESOLVABLE without footprint inference)
- `condominium` (3 classes, 1,050 rows) → no band analog; must map to UNKNOWN or a new band
- `multifamily_7plus` (7 classes, ~421 rows) → must split into "7-12"/"13-30"/"31-50"/"51+" using unit_count (only 391/315/313/397/314/997/991; all have unit_count 0.0 except 391's 128 rows which are 0.0 — unresolvable)
- `commercial_mixed` (19 classes) → business-parcel designation, NOT unit bands
- `institutional_exempt` (4 classes) → EX/UNKNOWN
- `vacant_special` (5 classes) → no band (vacant)
- `special_unclear` (3 classes) → UNKNOWN

**Net effect: 2,973/5,230 rows (56.8%) cannot receive a unit band from class identity alone, and the count signal is silent on 80% of those.** The charge's "R6-class rules × unit_count × footprint stories/area" has no stated precedence and the class dictionary reveals that the class limb is far weaker than assumed.

### E3 ADVISORY — e15 date range is 2000→ not 2009→
Charge says "dated (2009→)". Measured: 1,266 rows (14.5%) predate 2009 (earliest 2000-04-11). The year distribution: 2007 (272), 2008 (987), 2009 (1,131). The charge's inventory misstates the temporal scope.

### E4 ADVISORY — deeds coverage is 203 pins, not 1,165
Charge says "corridor deed/sale-value subsets". Measured: corridor-baseline 324 rows → 81 distinct pin10; wrecking-wave1 841 rows → 122 distinct pin10; **overlap = 0**; union = 203 distinct pin10 (3.9% of 5,137). The value overlay covers under 4% of parcels. TA4 flagged this as "sparse and zero-inflated" but didn't quantify the union. The charge's GAP declaration ("corridor subsets — GAP-declared elsewhere") is honest but the coverage floor should be stated as 203/5,137.

### E5 BLOCKING — b1 contains 2,758 out-of-ward footprints (39.9%)
b1_metadata `outside_m4: 2758` of 6,917 total features. The charge describes b1 as "building footprints of Ward 44" but 39.9% of features fall outside the M4 ward boundary. The source bbox query returned 9,675 rows; 6,917 were retained; 2,758 of those are outside the ward. **The b1 file is NOT a clean ward-44 extract.** Any ward-level aggregation (footprint density, stories distribution, band inference) will be inflated by out-of-ward buildings unless filtered. The charge does not acknowledge this.

### E6 ADVISORY — property_class vs r6_class disagreement is 206 rows, not "≥14+"
TA4 claims "≥14+ rows". Measured: 206 rows (28 distinct disagree pairs). The non-NO-R5 disagreements (49 rows) include semantically meaningful conflicts: `(206,211)`×10, `(210,295)`×10, `(297,100)`×3, `(315,211)`×2, `(209,100)`×2. These are rows where the two class columns assign different band families. The charge must declare which column is authoritative — TA4's A3 says `property_class`, but the `class_translation.csv` maps `r6_class` values, so the dictionary is keyed to the wrong column if `property_class` wins.

### E7 ADVISORY — r6_class inventory is 54 distinct values, not 50
TA4 says "50 distinct values". Measured: 54 (including blank). TA4's listed top-20 covers the long tail but undercounts by 4. Minor but affects any completeness check on the class table.

---

## M2 — Token & cost efficiency (mechanical forms)

1. **Streaming rule for geojson reads (mechanical).** Form: forbid `json.load()` on the 5.2 MB b1 / 2.8 MB n4 files in derivation loops; mandate chunked `json.JSONDecoder.raw_decode` or line-scan. Counters must reproduce 5,230/6,917. Quality: N4/B1 close-docs pin counts; MVR re-checks. **Concur with TA4 M2-1.**

2. **Build checkpoint gates at MSD 120 (mechanical).** Form: 4 × 30-turn gates with on-disk artifacts (`wc -l`, UNKNOWN census, coverage %). **Concur with TA4 M2-2.**

3. **Map-render cost bounding (mechanical).** Form: 5 PNGs @ 300dpi 3000×2400, render once from parcel-master. **Concur with TA4 M2-3 + A10.**

4. **e15 read scoping (mechanical).** Full-file read is fine (8.7k rows). Single-pass filter on `violation_date >= '2020-01-01'` (string-compare ISO-safe) + `ward == 44` (all-rows-true). MVR reconciles filter-stage counts (8,713 → 539). **Concur with TA4 M2-4.**

5. **NO-FETCH enforceability (mechanical).** Form: (a) streets provenance-first artifact; (b) "network disabled" line in MSD/MVR/MNJ briefs; (c) opencode-DB network-part extract in closes. **Concur with TA4 M2-5 + A13.** Additional enforcement: the class dictionary (`class_translation.csv`) eliminates the temptation to fetch a class semantics page — it's already on disk. This reduces the NO-FETCH violation risk materially.

---

## M3 — Improvements (own findings, Sx-Ay, blocking/advisory)

### Sx-Ay table (TE4)

| ID | Severity | Short title | Disposition vs TA4 |
|---|---|---|---|
| E1 | SX | class 211/299 band-family misassignment (48.2% of rows) | NEW (dissent to S1-3 analysis) |
| E2 | SX | bucket→band mapping gap (56.8% of rows unresolvable from class alone) | REFRAMES S1-3 |
| E3 | AY | e15 date range 2000→ not 2009→ (1,266 rows pre-2009) | NEW |
| E4 | AY | deeds coverage = 203/5,137 pins (3.9%), overlap = 0 | EXTENDS S2-3 |
| E5 | SX | b1 contains 2,758 out-of-ward footprints (39.9%) | NEW |
| E6 | AY | property_class ≠ r6_class on 206 rows (not "≥14+") | CORRECTS S1-4 |
| E7 | AY | r6_class inventory = 54 distinct (not 50) | CORRECTS S1-3 |

### Disposition of TA4's blocking set

| TA4 ID | TE4 disposition | Note |
|---|---|---|
| A1 (grain) | CONCUR blocking | Unchanged |
| A2 (r6→band table) | CONCUR blocking, AMEND: cite `class_translation.csv` as source, fix 211/299 semantics | Dictionary exists; 211≠single-family, 299≠multi-flat |
| A3 (UNKNOWN) | CONCUR blocking | Unchanged |
| A4 (parceltype) | CONCUR advisory | Unchanged |
| A5 (violations join) | CONCUR blocking | Unchanged |
| A6 (re-pin 8,713) | CONCUR advisory | Unchanged |
| A7 (value zeros) | CONCUR advisory, AMEND: coverage floor = 203/5,137 | Deeds overlap = 0 |
| A8 (school/business) | CONCUR blocking, AMEND: 3xx includes residential 315/391 per dictionary | Business set should use `commercial_mixed` bucket |
| A9 (streets fallback) | CONCUR advisory | Unchanged |
| A10 (map contract) | CONCUR blocking-core | Unchanged |
| A11 (MVR strata) | CONCUR advisory | Unchanged |
| A12 (efficiency gates) | CONCUR advisory | Unchanged |
| A13 (NO-FETCH) | CONCUR advisory | Class dictionary on disk reduces fetch temptation |
| A14 (caps) | CONCUR advisory | Unchanged |

### Additional amendment (TE4)

- **A15 (b1 ward filter; BLOCKING).** Before any ward-level aggregation, filter b1 to `outside_m4 == 0` (or spatial join against M4 boundary). The charge's "building footprints of Ward 44" claim is false for 2,758/6,917 features. MVR must verify post-filter count. If the intent is bbox-level coverage, the charge must say so.

- **A16 (class dictionary citation; BLOCKING-adjacent to A2).** `tables/class_translation.csv` (54 rows) is the authoritative class semantics source. Amendment A2 must cite it, not ask MSD to write a new table. The `bucket` column provides the first-pass classification; the `ambiguous` flag (4 classes: 315, 314, 213, 599) identifies rows requiring manual adjudication. Class 211 → `flat_2_6` (not single family); class 299 → `condominium` (not multi-flat).

---

## Amendment appendix (TE4 — patch-ready, applies on principal ratification)

- **E1/A2-amend:** In A2's class table, replace "211→single" with "211→flat_2_6 (2-6 units; unit_count is 0.0 on all rows → band requires footprint inference or UNKNOWN)". Replace "299→nearest-by-footprints" with "299→condominium (unit_count 2–654 is condo units, not rental flats; band analog undefined → UNKNOWN or condominium-band)". Add: "class_translation.csv is the pinned class semantics source; `bucket` column is the first-pass classifier."

- **E2/A2-amend:** Add bucket→band resolution rule: `single_family`→"single family" (direct); `flat_2_6`→"duplex"/"three-flat"/"4-6" ONLY where unit_count ≥2 (else UNKNOWN); `multifamily_7plus`→"7-12"/"13-30"/"31-50"/"51+" ONLY where unit_count ≥7 (else UNKNOWN); `condominium`→UNKNOWN; `commercial_mixed`→business-parcel (not unit band); `institutional_exempt`→UNKNOWN; `vacant_special`→no band; `special_unclear`→UNKNOWN.

- **E3:** Re-pin e15 temporal scope as "2000-04-11 → 2026-09-15" in the inventory. The 2020+ filter is unaffected (539 rows).

- **E4/A7-amend:** Deed coverage floor stated as "203/5,137 pins (3.9%), overlap between corridor-baseline and wrecking-wave1 = 0". GAP line quantified.

- **E5/A15:** b1 ward filter mandated pre-aggregation. MVR verifies post-filter count.

- **E6/A3-amend:** property_class vs r6_class disagreement census = 206 rows (28 pairs). The 49 non-NO-R5 disagreements listed in run-record. `class_translation.csv` is keyed to r6_class values — if property_class is declared authoritative, the dictionary must be re-keyed or a crosswalk added.

- **E7/A2-amend:** r6_class inventory = 54 distinct values (including blank). Class table covers all 54.

---

## Streets metadata checks (approved scope: metadata endpoints only, NO bulk fetch)

### S1 — Chicago Data Portal street centerlines
- **Dataset ID:** `6imu-meau`
- **Name:** "Street Center Lines"
- **Category:** Transportation
- **Attribution:** City of Chicago
- **Record count:** 56,338 (via `$select=count(1)` on `data.cityofchicago.org/resource/6imu-meau.json`)
- **License:** No explicit license in metadata (`license: null`). Portal Terms of Use apply.
- **Data updated:** 2021-06-11 (rowsUpdatedAt 1623448549)
- **Status:** Dataset exists and is active. Confirmed for MCA capture.

### S2 — Cook County GIS street centerlines
- **Dataset:** "Street Centerlines - Cook County" (ArcGIS Online item `9c5e833fcdd040519cda97a06c34af98`)
- **Owner:** LCFCAGIS
- **Service URL:** `https://gis.cookcountyil.gov/traditional/rest/services/planimetry/MapServer/5`
- **Type:** Feature Service (Feature Layer)
- **Extent:** `[-88.266, 41.4673] → [-87.4824, 42.1574]` (Cook County)
- **Tags:** street, centerlines
- **Record count:** NOT retrieved (REST `returnCountOnly` query timed out at 15s — server slow or rate-limited)
- **License:** No explicit license (`licenseInfo: null`)
- **Metadata accessibility:** The portal `gis-cookcountyil.opendata.arcgis.com` does NOT expose standard DCAT/data.json feeds (all 404). Metadata is only accessible via ArcGIS Online sharing REST (`arcgis.com/sharing/rest`). This is a friction point for MCA provenance capture.
- **Status:** Dataset exists. Record count and schema must be verified at capture time via the REST endpoint. The timeout suggests the service may be slow — MCA should set a generous timeout and record the retrieval attempt in provenance.

### Streets findings (Sx-Ay)
| ID | Severity | Finding |
|---|---|---|
| ST-1 | AY | S2 metadata not accessible via standard open-data feeds; only ArcGIS Online sharing REST works. MCA provenance capture must use that endpoint. |
| ST-2 | AY | S2 REST count query timed out (15s). Service responsiveness is a capture risk. MCA should set timeout ≥60s and record failure mode. |
| ST-3 | AY | Neither S1 nor S2 carries an explicit license field. "License + provenance pinned" Acceptance requires MCA to record "no explicit license; portal Terms of Use apply" for both. |

---

## Metering (measured from opencode DB)

- Sessions (title SEAT-TE4-or): `ses_ddab76df4ffehxCz9BAIseFEP0` ($0.0114789432) + `ses_ddab619e3ffez88TRD2KUzBRhJ` ($0.0125407026) + `ses_ddab43520ffeJOdMbYesZqfAfp` ($0.033487566) + `ses_ddab2d461ffeP7SstGGRALMR5a` (this review, $0.0660563382 at snapshot).
- Warmup/probe excluded as non-seat: `ses_ddab785d8ffet0hysL19BVM6aP` (SEAT-TE4-warmup, $0.0036888), `ses_ddab63cf6ffeoPgRVa5qBVWtqh` (SEAT-TE4-probe2, $0.0001547712), `ses_ddab45a8bffeIuMDovjXerlfI8` (SEAT-TE4-warmup2, $0.0010374084).
- usage.costUsd (close-snapshot sum, DB USD): **$0.125270037** measured. This close-snapshot will drift by final-turn deltas; DB-at-fold authoritative.
- Tokens (all SEAT-TE4-or sessions): in 189,997 / out 26,336.

## Ledger

- `ledger.md` row appended at close (see repo ledger, 2026-11-29 TE4 line).

DONE-TE4
