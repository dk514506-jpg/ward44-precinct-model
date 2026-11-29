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
| R1 | Rent readout (e14 commercial rent/SF 2021/2024 paired delta; e22 gross rent by block group) | d23a8c148c8fcdda | 70 | **DONE-R1** gate pass 2026-11-27 (19/19) |
| V1 | Commercial value + tax basis (e14 FMV paired deltas; appeal-reduction measure relabeled per V1-A2) | 44f5cd816e611eda | 60 | **DONE-V1** gate pass 2026-11-27 (21/21) |
| V2 | Vacant land / parking inventory (class-anchored vacancy rule; teardown-lot cohort vs demolition bands) | ccb0921d4f478553 | 60 | **DONE-V2** gate pass 2026-11-27 (41/41) |
| Z4 | Policy timeline assembly: ZONING-RELATED series 2010-2026 per tenure from the Z3 index (ENACTED/PENDING split, FA-anchor discipline; pre-2010 EMPTY:PRE-ELMS-GAP; classifier reproduction) | 896e30c63889b470 | 60 | Z3 gated |
| P1 | Construction/renovation value series from e5 permits (declared permit-class mapping; 9-value census + OTHER-CHANNEL class per PA5-S4-A2, folded per principal order) | a70c5252dab0ce4e | 60 | none — STAGED, pending principal dispatch |
| Z2P | PROBE: policy-timeline feasibility (pinned ELMS seeds + roster enumeration 1990-2026; FEASIBLE/FEASIBLE-WINDOWED/INFEASIBLE verdict; pre-2010 ladder ≤12 sub-budget; text-layer test; amended per FOLD-Z2P-panel) | 3c905359a93e5369 | 40 | none (precedes any policy-timeline capture) |
| Z3 | ELMS timeline capture: Tunney + Lawson sponsor-scoped matters (filter of record pinned verbatim sponsors/any + filing-sponsor dual route; FA-NULL detail trigger 98/367; MATTER-KEY dedup on legacyRecordNumber; FIXED ≤60 budget with SPLIT-leg rule; amended per FOLD-Z3-panel) | 602217668318be0e | 150 | Z2P receipt (gated) |

## Completed & gated (for reference)
T13DC deed-chain (DIFFUSE), T13F2 flippers (DIFFUSE both sides),
N2 corridor axis + re-cuts (5,133-pin axis), N1 narrative skeleton
(4-phase spine + 8 OPENs), N3 corridor-baseline capture (128 parcels,
324 deeds, 1983-2026, 87 in the 1990s bucket).

## Target-sheet lane (principal-gated)
| id | subject | pin | cap | deps |
|---|---|---|---|---|
| TGT-REPS | PANEL of 4 ideation seats (TDS deepseek/deepseek-v4.1-flash-1017 · THY tencent/hy4-flash · TMM minimax/minimax-m3.1-flash · TMU meta/muse-ember) + fifth AUTHOR-BLIND fold judge TNE nvidia/nemotron-3.5-super-vl — ≥4 novel candidate representations of the "ideal target" each; hypothesis-testing stance; QA amendments B1–B4 + advisories FOLDED (principal ratification 2026-11-28); four on-record dossiers materialized sha-pinned; coherent per-seat profiles in dispatch prompts; coverage matrix published | 4f108e241668327d | 60/seat | **STAGED — DISPATCH-READY** (principal order required to fire) |
| TGT-REPS-QA | Three-body QA review of TGT-REPS charge (TA2 muse-ember architect-first · TE2 hy4-flash engineer-pairwise · TJ2 muse-spark-1.3-contributor judge-blind): M1 quality / M2 mechanical token-cost efficiency without quality harm / M3 charge-element improvements; fold → blocking sets → principal ratification → re-pin → dispatch TGT-REPS | fc3eb855e1454c06 | 80/seat | **DISPATCHED** on principal order 2026-11-28 |

## Pending non-charge threads
1. ~~RV-fold amendments~~ RESOLVED — R1/V1 amended, dispatched, DONE
   (gate pass 2026-11-27).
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

| TGT-MODEL | Synthesis-and-modeling charge: integrate the four ratified layers (TMM allocation spine / TDS robust-recourse commitment / THY measurement graph / TMU durability-priced objective) into ONE axiomize Model IR policy object; weights in → allocations+sensitivity+uncertainty out; NO ranked target list. TSY deepseek-v4.1-flash-1017 build (cap 150) · TVR hy4-flash independent verify (80) · TNJ nemotron-3.5-super-vl adjudicate (60); axiomize CLI v1.15.0 substrate; staged per principal order | db683929980c903d | 150/80/60 | STAGED — DISPATCH-READY (B1-B9 folded per principal ratification; STOCHASTIC family elected per B8; 56-hypothesis inventory frozen) |
| TGT-MODEL-QA | Three-body QA review of TGT-MODEL charge (TA3 muse-ember architect-first · TE3 mimo-v2.6-pro engineer-pairwise, principal-named via OpenRouter · TJ3 muse-spark-1.3-contributor judge-blind): M1 layer-composition + axiomize discipline / M2 mechanical efficiency / M3 improvements incl. compositional-circularity risks; fold → blocking sets → ratification → re-pin → dispatch TGT-MODEL | ee9fc27f373574f9 | 80/seat | **DISPATCHED** on principal order 2026-11-28 |
| TGT-MODEL | Synthesis-and-modeling build: TSY deepseek-v4.1-flash-1017 (cap 150) → TVR hy4-flash verify (80) → TNJ nemotron-3.5-super-vl adjudicate (60); charge sha256 $FULLSHA | db683929980c903d | 150/80/60 | **COMPLETE** 2026-11-29 — all gates PASS, blocking ∅, $0.119464 measured |
| MAP-FABRIC | Ward physical-fabric model: 5,230-parcel master keyed pin10×precinct, unit-band designation (SF/2/3/4-6/7-12/13-30/31-50/51+ w/ band_source + UNKNOWN honesty), business + school overlays, property-value/assessment/violations-since-2020 overlays, streets capture (sources approved: Chicago Data Portal S1 + Cook County GIS S2 fallback), rendered map plates. MCA capture (60) · MSD derive+build (120) · MVR verify (80) · MNJ adjudicate (60). Builds on n4 parcels + b1 footprints + stage8 + e15 — nothing re-captured | ec5270f0f04b1068 | 60/120/80/60 | **DISPATCHED** 2026-11-29 — B1-B12 folded per principal ratification (point-in-polygon IN, proximity dropped); MCA+MSD on hy4-flash per principal order; MVR/MNJ queued |
| MAP-FABRIC-QA | Three-body QA review of MAP-FABRIC charge (TA4 muse-ember architect-first · TE4 mimo-v2.6-pro engineer-pairwise · TJ4 muse-spark-1.3-contributor judge-blind; precedent roster): M1 derivation/join soundness incl. R6-class→band mapping + e15 address-to-PIN join method / M2 mechanical efficiency incl. geojson streaming + render cost / M3 improvements. Sources folded in before review (S1 Chicago Data Portal primary, S2 Cook County GIS fallback). Fold → blocking sets → ratification → re-pin → dispatch MAP-FABRIC | bdcad391aa857468 | 80/seat | **DISPATCHED** on principal order 2026-11-29 |
