# Close — Seat MSD — ward-fabric layer (parcel master + map product)

Status: COMPLETE (DONE-MSD marker appended last, after verification).

## Gate — charge pin (first action)
- Charge: `map-fabric/CHARGE-MAP-WARD-FABRIC-v1.md`
- sha256 computed FIRST ACTION and recorded verbatim:
  `ec5270f0f04b106866ca99799abf220086e1913b73ece57f9d898996086822b5`
- Gate result: PASS (matches MCA's recorded pin).

## Dependency guard
- `map-fabric/streets-v1/close-MCA.md` exists, complete, marker `DONE-MCA` present. PASS.
- NO-FETCH honored: no network calls of any kind this seat. All derivations from disk; streets consumed from the already-captured `streets-v1/streets.geojson` (767 features, S1 `pr57-gg9e`).

## Lane / billing (verbatim)
- opencode lane via OpenRouter, model tencent/hy4-flash (principal-named 2026-11-29; live-resolved; DB model field is billing truth).

## Rules written before execution
Full rule table: `map-fabric/derivation-rules-MSD.md` (written before any build ran).
Implemented by `map-fabric/build_msd.py`; run log `map-fabric/build-msd-log.json`; stdout `map-fabric/build-msd-stdout.log`.

| Rule | Content (binding spec source) |
|---|---|
| R0 | Grain = row-per-polygon, `poly_id` unique (5,230). n4 ↔ stage8 joined on `pid` (sets identical, pin14 asserted). Precinct from `ward_precinct` (100%). 49 duplicate pin10s → collision register, `pin10_dup` flag. (B1) |
| R1 | Authoritative class = `r6_class` when non-blank else `property_class` (157 NO-R5 rows). Class→bucket ONLY from `tables/class_translation.csv` (54 classes, 8 buckets). 49 rows where both fields present but differ → `class_field_collision`, never silently resolved. (B2, defect note) |
| R2 | Bucket→band: `single_family`→single family; `flat_2_6`→duplex/three-flat/4-6 by count; `multifamily_7plus`→7-12/13-30/31-50/51+ by count; `condominium`→designation, not a rental band; `commercial_mixed`→business; `institutional_exempt`→institutional; `vacant_special`/`special_unclear`→UNKNOWN+flag. Ambiguous dictionary classes→UNKNOWN when no count, flag carried. (B2, B9) |
| R3 | Precedence: numeric unit_count>0 > class bucket > footprint stories (third signal). Count bands 1/2/3/4-6/7-12/13-30/31-50/51+. Footprint max stories 1→single family, 2→duplex, 3→three-flat, 4-6→4-6, ≥7→UNKNOWN; every inferred row stamped `syp8-uezg ~2015; height column ABSENT`. Collisions logged per row in `signal_collision`; 4 band_source values only (`count`/`class`/`footprint-inferred`/`UNKNOWN`). (B2, B3, B12) |
| R4 | School = institution-name match (CPS Anchor row) against on-disk `P4-cps-schools-ward.csv` names, then normalized-address match to assessor addresses → pin10; ∅ legal. No 78x classes on disk. Business = dictionary bucket only; proximity dropped. (B8, B9) |
| R5 | `assessed_value` carried raw; `assessment_unknown=1` for blank/zero (never imputed). `deed_consideration`/`deed_coverage` from captured corridor deed subsets only; citywide FMV declared GAP. (B11, charge defect 2) |
| R6 | Violations slice `violation_date >= 2020-01-01`, ward 44. Method 1 normalized-address exact match (unique pin10 only); method 2 PRINCIPAL-APPROVED point-in-polygon of e15 lat/lon into n4 polygons (smallest-area tie rule); address wins when both hit. Unmatched counted/listed. Open = {Non-Suit, Default, blank, Continuance}; `Adjudication Performance / Other` mapped to Adj-Performance semantics (declared). `fine_total` = imposed_fine + admin_costs. (B4, B5, B10) |
| R7 | No CRS in n4/b1 (convention-only WGS84). B6 acceptance = every coordinate inside padded ward bbox W=-87.668216, S=41.931295, E=-87.628660, N=41.956046; 0 out-of-bbox. Metric work in EPSG:32616; streets file declares `EPSG:4326 (WGS84 lon/lat; OGC:CRS84 axis order)`. (B6) |
| R8 | Nearest street = min polygon-to-centerline distance via STRtree in EPSG:32616; name/type/distance carried (100% coverage). |
| R9 | parceltype 1/2/3/5/6 meaning table promised "from N4 close" is VOID (N4 close has no such table). No meaning invented: raw code carried + `parceltype_meaning='UNVERIFIED-NO-N4-TABLE'`; measured cross-tab in `parceltype-cross-tab.csv`. (charge defect 4, advisory A4/A-J2) |
| R10 | Metering from opencode DB `session.cost`, session title `SEAT-MSD-or`. |

Streaming: all three GeoJSONs read with a chunked one-feature-at-a-time generator; stream-verified counts n4=5,230 / b1=6,917 / streets=767. No file >100 MB touched; largest input 5.4 MB.

## Deliverables
| Artifact | Rows / size | sha256 |
|---|---|---|
| `map-fabric/parcel-master.csv` | 5,230 rows × 47 cols | `255594f0534e2f9d7bf5871d8f68ba337032c6f92a61423fee568f44c1c62ba8` |
| `map-fabric/pin10-collision-register.csv` | 49 rows | `ef670eb332542d36f29988d4610bddfe4fc4b4d96cc9c11a3cd146ba7fc68da4` |
| `map-fabric/unknown-by-band-source.csv` | 14 rows | `85b9071072fae6b44c300280d921808c86e6ff0251d99fc6b2aa7a801f2c20cc` |
| `map-fabric/unit-count-census.csv` | 3 rows | `3b490076f5f0bbe59da776c5a3cca431d05c73092001894d090bf23fbf14fbd6` |
| `map-fabric/violations-join-detail-2020p.csv` | 539 rows | `4c3fb5bb71ea0dc828b6ac098e6433f1f611896fbf9431102f8fbc04570f4a13` |
| `map-fabric/violations-unmatched-2020p.csv` | 101 rows | `f2eb826d1333afe0fb106c3055ea632dccd7b61089db4f655cf5e2fe2ebfdea3` |
| `map-fabric/parceltype-cross-tab.csv` | 15 rows | in `map-fabric/` |
| `map-fabric/exports/plates/plate-unit-band.png` | 3600×2400, 200 dpi | `232ca975a2a3c8d4341e6e4e22a51a1bd448760fb224218836c44a9930b52875` |
| `map-fabric/exports/plates/plate-assessment.png` | 3600×2400, 200 dpi | `822ff08182eb940ac86bec94f092a30f12e2ba0c2f5c14ab53f494a5076f2c93` |
| `map-fabric/exports/plates/plate-violations-2020p.png` | 3600×2400, 200 dpi | `72a6a8db15cd3a08390a67d8a94f3398e3872dda6b88e995e55004181a24fd61` |
| `map-fabric/exports/plates/plate-designations.png` | 3600×2400, 200 dpi | `331904eeec5dd61d9c879704753328ad87fd2e0db6c5fa7453ea92488b26f147` |
| `map-fabric/exports/plates/plate-combined.png` | 3600×2400, 200 dpi | `f11bff031afb8ca87f959337b887595038785b2b4c9ecb3adc91a25591758850` |

Plates: parcel polygons colored by unit band in every plate; overlays per plate (assessment quintiles / violations 2020+ / designations); streets drawn from streets-v1; combined = bands + red violation outlines + school star + streets. All five visually inspected.

## Acceptance / falsifier reconciliation
| Acceptance item | Measurement | Falsifier result |
|---|---|---|
| Grain row-per-polygon | 5,230 rows = 5,230 distinct poly_ids; pid/pin14 sets identical to stage8 | PASS |
| 49 duplicate pin10s / 93 excess | register 49 rows, excess sum 93; 142 polygon rows flagged; size dist 42×2, 3×3, 1×4, 1×9, 1×12, 1×24 | PASS |
| Precinct join 100% | 5,230/5,230, 21 precincts | PASS |
| Every band carries band_source | 0 rows missing; only 4 legal source values | PASS |
| UNKNOWN count honest | 1,692/5,230 = 32.4% UNKNOWN band; per-band×source table full | PASS |
| Violations filter | 539 rows, min 2020-01-06, max 2026-09-15, newest pre-2020 2019-12-28; ward={44} | PASS |
| 191 nonzero-fine rows | measured 191 | PASS |
| Map product all plates | 5 PNGs at 3600×2400 | PASS |
| Geometry B6 | 40,186 n4 + 66,594 b1 coordinates; 0 out-of-bbox | PASS |
| NO-FETCH | no network activity | PASS |
| Metering | see block below | PASS |

## UNKNOWN / honesty tables
Per-band × per-source (`unknown-by-band-source.csv`, full 14-row table):

| unit_band | band_source | n_rows |
|---|---|---:|
| single family | class | 1,049 |
| single family | footprint-inferred | 21 |
| duplex | count | 29 |
| duplex | footprint-inferred | 613 |
| three-flat | count | 353 |
| three-flat | footprint-inferred | 749 |
| 4-6 | count | 337 |
| 4-6 | footprint-inferred | 62 |
| 7-12 | count | 144 |
| 13-30 | count | 110 |
| 31-50 | count | 24 |
| 51+ | count | 47 |
| UNKNOWN | class | 1,498 |
| UNKNOWN | UNKNOWN | 194 |
| **total** | | **5,230** |

Unit-count census: blank 157 / exactly 0.0 4,029 / positive 1,044; **zero-or-blank 4,186 = 80.0%** (B7 numbers reproduced exactly). No threshold gate applied.

Band totals: single family 1,070 · duplex 642 · three-flat 1,102 · 4-6 399 · 7-12 144 · 13-30 110 · 31-50 24 · 51+ 47 · UNKNOWN 1,692.

Assessment: 157 blank + 238 zero = **395 assessment-UNKNOWN (7.6%)**, never imputed; `value_per_m2` blank on exactly those 395.
Designations: business 719 · condominium 1,044 · institutional 244 · school 1 (Hawthorne, `N4P1835`/pin10 `1420415018`, address+name match) — no 78x classes on disk, ∅ would have been legal.
Property value: deed consideration on 198 distinct pin10s (201 polygon rows) from corridor subsets only; citywide FMV = declared GAP.

## Violations join-rate table (B4)
| Join method (e15 row level) | rows | share |
|---|---:|---:|
| method 1 — normalized address (unique) | 211 | 39.1% |
| method 2 — point-in-polygon (approved fallback) | 227 | 42.1% |
| unmatched (0 address candidates / no geocode hit) | 101 | 18.7% |
| **total 2020+** | **539** | **100%** |

- 6 of the 227 PIP rows had ambiguous (multi-pin) address candidates resolved spatially; 221 had no address candidate.
- 0 address+geometry collisions requiring override (address wins by rule); 0 PIP multi-polygon ties.
- 438 matched rows → 123 distinct pin10s; parcel-level join_method = `address`/`pip`/`mixed`/`none`.
- Fine reconciliation: matched detail Σ(imposed_fine+admin_costs) = **324,130.0** = parcel-master Σ`fine_total` exactly (438 counts reconcile); all 539 rows incl. unmatched = 388,465.0; unmatched 64,335.0 is NOT assigned to parcels.
- Open-case rows: 432/539 detail (Non-Suit 304, Default 95, Continuance 22, blank 11); 99 polygons flagged `viol_open_case=1` after pin aggregation.
- All-time normalization sanity: unique address matches 4,455/8,713 = 51.1%; including 182 multi-candidate rows = **4,637/8,713 = 53.2%**, reproducing the prior seat's measured structural ceiling. The 2020+ slice is lower because 101 addresses are absent from the assessor address file (e.g., `3537 N GREENVIEW AVE`, `3635 N ASHLAND AVE`) — gap, not normalization drift.

## Geometry / CRS
- n4 5,230 features, b1 6,917 features; all lon/lat inside padded bbox; 0 trimmed, 0 dropped.
- b1 `stories` present on 3,594 footprints (52.0%), `year_built` on 3,960 (57.3%), `height_m` absent (declared). 3,573 pin10s have ≥1 non-zero-story footprint.
- All 1,445 footprint-inferred bands carry the vintage stamp; 0 missing.
- Distances: EPSG:32616 metres; median 10.0 m, p95 16.9 m, max 184.4 m; 100% street-name coverage, 65 rows with blank street type (source has no type).

## Independent self-check
- 200-target stratified re-derivation (199 realized across 14 band×source strata), independently coded from the rule table → **0 disagreements** on band and band_source.

## Defects carried (declared, never hidden)
1. unit_count zero/blank on 4,186 rows (80.0%) — count is a deliverable, not a gate.
2. No flat_2_6 or multifamily_7plus row has a positive unit_count: all 1,044 positive counts sit on condominium (1,040) or institutional_exempt (4). Under the literal B2 precedence (count > class) those rows receive count-derived rental bands, each with `condominium=1`/`institutional=1` and a `count-vs-class` collision tag (1,044 rows). This is the documented interpretation point: a bucket-first reading would move those 1,044 rows to UNKNOWN; nothing is hidden and the alternate is reproducible from `signal_collision`.
3. parceltype meaning table provenance void (N4 close has none); no meaning invented.
4. Property value = corridor-subset only; citywide FMV declared GAP.
5. School yield = 1 (address+name intersection of the 6-name CPS institution row with the 4-row on-disk school address table); smaller names Blaine/Lake View HS have no address rows; ∅ legal.
6. 49 rows where r6_class ≠ property_class (both present) resolved by declared precedence (r6 first), flagged; dictionary's own `parcels` column differs from realized bucket counts by -16..+14 (vintage drift) — dictionary is authoritative for mapping, not counts.
7. 101 unmatched 2020+ violations listed in `violations-unmatched-2020p.csv`, never dropped or guessed.
8. Open-case semantics inferred from disposition per B5; `Adjudication Performance / Other` (4 rows) mapped to Adj-Performance family.
9. 14 deed records with $0 consideration carried as 0 (source value, not imputation); 65 blank nearest-street types.
10. Footprint stories is a weak third signal (52% coverage, ~2015 vintage, no height) — all such bands are source-tagged and vintage-stamped.
11. 5,230-row grain means pin10 is non-unique by construction; all pin10-level joins (violations, school, deed, b1) fan out to duplicate polygons, flagged in `pin10_dup`.

## Checkpoint — turn 60
`CHECKPOINT turn 60 — PASS. dependency guard DONE-MCA; charge sha pinned; B1–B12 rules written before build; parcel-master built (5,230 rows); 49-pin register/93 excess verified; UNKNOWN tables reconciled; e15 539/191 slice reconciled; join 211/227/101; 5 plates rendered and visually checked; bbox audit 0 out-of-bbox; 199-parcel re-derivation 0 disagreements. Remaining: close, metering, marker.`

## Checkpoint — turn 90
`CHECKPOINT turn 90 — PASS. close document written with rule/UNKNOWN/join-rate/defect/metering tables; all falsifier checks reconciled (verify_msd.py 29/29 PASS); deterministic rebuild produced byte-identical outputs; metering read from opencode DB at close time; marker pending as final action.`

## Final verification
- `map-fabric/verify_msd.py`: **29/29 falsifier checks PASS** (grain, keys, join rates, UNKNOWN tables, fine/count reconciliation, bbox, streaming counts, plate dimensions, open-case semantics, band/source legality).
- Determinism: a second full `build_msd.py` run produced byte-identical hashes for the master, registers, join detail and all five plates.
- No network calls; no files outside `map-fabric/` modified by this seat.

## Metering
- Session title (verbatim): `SEAT-MSD-or`; session id `ses_dda99162fffe0vjrTJooHXACBh`.
- `usage.costUsd` (opencode DB `session.cost`, the billing-truth field; no literal `usage.costUsd` column exists): **0.027014890999999996** (final read at marker time).
- Tokens: input 147,218 · output 35,961 · reasoning 32,992 · cache_read 8,116,243 · cache_write 0.
- DB model field (verbatim): `{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}`
- DB path: `~/.local/share/opencode/opencode.db`. Lane/billing restated verbatim above.

## Completion marker
DONE-MSD
