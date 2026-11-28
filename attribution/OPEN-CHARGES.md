# OPEN CHARGES — ward44-model attribution program

Maintained: 2026-11-27. Status: STAGED (authored, sha-pinned, not
dispatched) unless noted. Dispatch requires explicit principal order.
Pins are sha16 of the charge file at staging; re-pin after any
amendment. Gates: every dispatched charge's return is orchestrator-
re-verified at disk before commit.

## Capture charges (network seats)
| id | subject | pin | cap | deps |
|---|---|---|---|---|
| N4 | Parcel geometry REUSE-FIRST (P1 2021 layer, all shas pinned) + tax-PIN vs physical dedup on tieback key; per-precinct on M2 base | fb7c84d7010a2629 | 150 | none |
| Z1 | Current zoning polygons only (ward-clipped; rezoning-record leg REMOVED per principal no-citywide directive — ward-44 rezoning history named OPEN for a ward-scoped later charge) | 9370b61ab5e91fa7 | 120 | none |
| B1 | Building footprints; per-PIN census + e13 per-card cross-check (per-PIN-latest-year rule); items 3 AND 4 gated on N4 | 8dd5149d1f0f0fb8 | 120 | none raw; PIN join + density gated on N4 |
| T1 | CTA lines/stations; 5,133-PIN distances in EPSG:6454 from P1 representative points; radius-R station set with roster | 025c33ba81835b70 | 80 | none |
| D1 | SSA + TIF district boundaries; majority-area PIN membership; tif-pdfs-pins bidirectional cross-check | c42ae332c06b3270 | 80 | none |
| VP1 | Value panel (amended per FOLD-VP1-panel): market value per PIN (E14 refresh) + sales per transfer; certified-value leg HARD-STOP (no per-PIN certified surface at disk — probe resolves before bulk); universe pinned 5,133; raw+distinct cross-check denominators; e22 authority pinned | bbc3e95138dc27fa | 150 | none |
| G1 | Demographic panel: population/income/race/tenure/vacancy/education, 1990-2026, boundary-vintage handling declared | a3901541a413433d | 100 | none |
| C1 | Crime incident panel 2001-2026, ward-filtered, tract-year counts; counts/rates only | 345bf1c63ec8e976 | 100 | none |
| L1 | Landmark/historic-district geometry + designation dates | 8f990994765f5b49 | 80 | none |
| X1 | Tax-delinquency + scavenger-sale records (R-B3 binds on purchaser names) | 26ae214aeaceaff1 | 100 | none |
| O1 | Amenity geometry: parks, schools (+ attendance boundaries), libraries; PIN distance census | 16d7d146d4fda3f7 | 80 | none |
| M1 | Aldermanic menu / capital-program infrastructure record 2010-2026 | dd867162398fc5aa | 100 | none |

## Analysis charges (NO-FETCH seats)
| id | subject | pin | cap | deps |
|---|---|---|---|---|
| R1 | Rent readout (e14 commercial rent/SF 2021/2024 paired delta; e22 gross rent by block group) | 1fa92f3f63ef557b ⚠ | 70 | **NOT DISPATCHABLE**: RV-fold amendments (FOLD-RV-panel) unapplied; re-pin required |
| V1 | Commercial value + tax basis (e14 FMV paired deltas; appeal-reduction measure relabeled per V1-A2) | 13467eac11347745 ⚠ | 60 | **NOT DISPATCHABLE**: RV-fold amendments unapplied + gated R1 crosswalk (block-GROUP grain per fold F1) |
| V2 | Vacant land / parking inventory (class-anchored vacancy rule; teardown-lot cohort vs demolition bands) | ccb0921d4f478553 | 60 | STOP-guard: N4 AND B1 must be gated first |
| Z4 | Policy timeline assembly: ZONING-RELATED series 2010-2026 per tenure from the Z3 index (ENACTED/PENDING split, FA-anchor discipline; pre-2010 EMPTY:PRE-ELMS-GAP; classifier reproduction) | 896e30c63889b470 | 60 | Z3 gated |
| P1 | Construction/renovation value series from e5 permits (declared permit-class mapping) | 371e24a4862d8df9 | 60 | none |
| Z2P | PROBE: policy-timeline feasibility (pinned ELMS seeds + roster enumeration 1990-2026; FEASIBLE/FEASIBLE-WINDOWED/INFEASIBLE verdict; pre-2010 ladder ≤12 sub-budget; text-layer test; amended per FOLD-Z2P-panel) | 3c905359a93e5369 | 40 | none (precedes any policy-timeline capture) |
| Z3 | ELMS timeline capture: Tunney + Lawson sponsor-scoped matters (filter of record pinned verbatim sponsors/any + filing-sponsor dual route; FA-NULL detail trigger 98/367; MATTER-KEY dedup on legacyRecordNumber; FIXED ≤60 budget with SPLIT-leg rule; amended per FOLD-Z3-panel) | 602217668318be0e | 150 | Z2P receipt (gated) |

## Completed & gated (for reference)
T13DC deed-chain (DIFFUSE), T13F2 flippers (DIFFUSE both sides),
N2 corridor axis + re-cuts (5,133-pin axis), N1 narrative skeleton
(4-phase spine + 8 OPENs), N3 corridor-baseline capture (128 parcels,
324 deeds, 1983-2026, 87 in the 1990s bucket).

## Pending non-charge threads
1. RV-fold amendments to R1 + V1 unapplied (fold 866ed0c) — apply,
   re-pin, then both dispatchable.
2. N1 memo needs an independent reviewer seat (author-seat only so far).
3. Baseline-contrast charge (wave-1 vs N3 control deeds, same-decade
   comparison) — designed in conversation, not yet authored.
4. Panel over N4/Z1/B1/T1 — principal ordered, then stopped, then
   profile-correction applied (briefs for R1/V1 panel exist; a fresh
   brief set for N4/Z1/B1/T1 is required).
5. Appreciation analysis charge (needs VP1 gated).
6. Tax-bill series capture (Treasurer) — named in V1's gap statement,
   not yet authored.
7. Narrative assembly charge (grand memo) — awaits gated evidence
   base; principal-gated by design.
