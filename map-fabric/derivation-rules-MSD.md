# MSD derivation rules — written before execution (write-first)

Seat: MSD. Charge: `map-fabric/CHARGE-MAP-WARD-FABRIC-v1.md`
sha256 (first action, verbatim): `ec5270f0f04b106866ca99799abf220086e1913b73ece57f9d898996086822b5`
Binding spec: FOLDED AMENDMENTS B1–B12, executed exactly. UNKNOWN is a legal band value; no value is invented.

## R0 — grain and keys
- `parcel_master.csv` grain = one row per n4 polygon (`poly_id` unique, 5,230 rows).
- `pin10` is NOT unique (5,137 distinct; 49 duplicated pin10s, 93 excess polygons). `pin10_dup` flag + `pin10-collision-register.csv` (49 rows).
- Join of n4 geometry ↔ `tables/w44_parcels_stage8.csv` on `pid` (assert 5,230 = 5,230, identical pid/pin14 sets). Precinct = `ward_precinct` from n4/stage8 (assert equal).

## R1 — authoritative class field and dictionary
- `class_code = r6_class` when non-blank, else `property_class` (157 rows with blank r6_class carry `NO-R5`). The other 49 rows where both are present but differ are logged in `class_field_collision` (never silently resolved).
- Class → bucket comes ONLY from `tables/class_translation.csv` (54 official CCAO classes, 8 buckets). No pattern inference from data.
- `class_ambiguous` carried from the dictionary `ambiguous` column (YES → flag).

## R2 — band ladder and bucket→band resolution
Bands (8 rental + UNKNOWN): `single family | duplex | three-flat | 4-6 | 7-12 | 13-30 | 31-50 | 51+ | UNKNOWN`.
- `single_family` bucket → `single family` (band_source `class`).
- `flat_2_6` bucket → `duplex`(2) / `three-flat`(3) / `4-6`(4–6) by numeric unit_count; no numeric count → fall to R3 third signal, else UNKNOWN.
- `multifamily_7plus` bucket → `7-12`/`13-30`/`31-50`/`51+` by numeric unit_count bands; no numeric count → R3, else UNKNOWN.
- `condominium` bucket → designation `condominium=1`; NOT a rental band. `commercial_mixed` → `business=1`; `institutional_exempt` → `institutional=1`. Their `unit_band` is UNKNOWN by design (designation, not band).
- `vacant_special` / `special_unclear` (incl. NO-R5) → UNKNOWN + `special_flag`; ambiguous classes → UNKNOWN + `class_ambiguous` when no numeric count.

## R3 — signal precedence and collisions
1. Numeric `unit_count > 0` → band by count (`1`→single family, `2`→duplex, `3`→three-flat, `4–6`→4-6, `7–12`→7-12, `13–30`→13-30, `31–50`→31-50, `≥51`→51+); `band_source=count`.
2. Else class bucket (R2); `band_source=class`.
3. Else footprint (`b1`, third signal): max non-zero `stories` per `cent_pin10`; `1`→single family, `2`→duplex, `3`→three-flat, `4–6`→4-6; `≥7`→UNKNOWN (stories cannot resolve 7-12/13-30/31-50/51+); `band_source=footprint-inferred`, `footprint_vintage` stamped on every such row.
4. Else `unit_band=UNKNOWN`, `band_source=UNKNOWN`.
- `signal_collision` records row-level disagreements between count-implied band and class-bucket band (including designation-class rows). Collisions are counted, never suppressed.
- `unit_count` blank/zero is NOT imputed. 0.0 (4,029 rows), blank (157 rows), zero-or-blank (4,186 = 80.0%) are reported as deliverables.
- `band_rule` carries the exact rule id applied per row (reproducibility).

## R4 — designations
- Business: `commercial_mixed` bucket ONLY (19 classes). No proximity rule (B9).
- School: B8 — no 78x class on disk, institution rows carry no PIN/address. Rule: take school names from the `CPS:` Anchor row of `tables/w44_institutions.csv`, match by name-similarity to `raw/stage-8/P4-cps-schools-ward.csv` (already-captured on-disk school address table), then normalized-address match to `assessor-parcel-addresses-v1/parcel-addresses-stage8.csv` → pin10. Yield may be ∅; ∅ is a declared GAP, not a failure. Evidence recorded per matched row.
- Condominium: `condominium` bucket (incl. 299/297/599). Institutional: `institutional_exempt` bucket.
- Address normalization: uppercase, punctuation → space, whitespace collapse, suffix canonicalisation (STREET→ST, AVENUE→AVE, PARKWAY→PKWY, etc.). Ambiguous address→multiple pin10 is NOT force-assigned.

## R5 — assessment and property value
- `assessed_value` from stage8; `assessment_unknown=1` when blank or 0 (395 rows, 7.6%); never imputed.
- `deed_consideration` / `deed_coverage`: corridor-subset only from the two captured CCAO deed CSVs (consideration parsed from `$` text, latest recorded date per pin10). Citywide FMV = declared GAP.

## R6 — violations overlay (B4/B5)
- Slice: `violation_date >= 2020-01-01` (all rows ward 44): 539 data rows, 191 nonzero-fine (reconcile, no drift).
- Method 1: normalized e15 `address` exact match to assessor normalized address → unique pin10 (address match wins when both methods hit).
- Method 2 (PRINCIPAL-APPROVED): point-in-polygon of e15 lat/lon into n4 polygons via STRtree; if multiple polygons contain the point, smallest-area polygon wins (N4 tie rule) and the collision is logged.
- Unmatched (including ambiguous addresses and missing geocodes) are counted and listed in `violations-unmatched-2020p.csv`, never dropped or guessed.
- `join_method` per e15 row: `address` / `pip` / `unmatched`; per parcel aggregate: `address` / `pip` / `mixed(address+pip)` / `none`.
- Open case: disposition in {Non-Suit, Default, blank, Continuance}; resolved: {Liable, Not Liable, Adj-Performance, Adjudication Performance / Other} (the last mapped to Adj-Performance semantics, flagged in close).
- `viol_count_2020p`, `viol_fine_total_2020p` = Σ(imposed_fine + admin_costs) over matched rows, `viol_open_case` = any open.

## R7 — geometry / CRS (B6)
- Source GeoJSONs carry no CRS member (convention-only WGS84 lon/lat). Acceptance = assert every n4 and b1 coordinate lies inside the padded ward bbox from close-MCA: W=-87.668216, S=41.931295, E=-87.628660, N=41.956046. Out-of-bbox coordinates are counted and reported, never trimmed.
- Metric distances computed after explicit reprojection to EPSG:32616 (metres); outputs declare CRS strings.

## R8 — streets join
- Nearest street = min distance from parcel polygon to street centerline in EPSG:32616 via STRtree; carry `nearest_street`, `nearest_street_type`, `nearest_street_distance_m`. Source: `map-fabric/streets-v1/streets.geojson` (767 features, S1 pr57-gg9e, MCA).

## R9 — parceltype dictionary (defect-ledger 4)
- The N4 close does NOT contain the promised 1/2/3/5/6 meaning table (verified: `parceltype` appears only in the provenance query string). No meaning is invented: `parceltype_meaning` carries the Cook County convention label ONLY as a declared, unverified convention with the measured cross-tab reported in the close; the raw `parceltype` code is always carried.

## R10 — metering
- Session title `SEAT-MSD-or`; `usage.costUsd` reported from opencode DB `session.cost` (billing truth; no literal `usage.costUsd` column). DB model field recorded verbatim.

## Streaming rule
All three GeoJSON inputs are read with a chunked feature-streaming generator (one feature yielded at a time); feature counts are stream-verified at run time. No file >100 MB is loaded blindly; none of these files exceeds 6 MB.
