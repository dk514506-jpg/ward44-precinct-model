# CLOSE — CHARGE-ATTR-LAWSON-RECORD-v1 (LABELED RESCUE close; orchestrator-gated)

STATUS: GATE PASS — RECORD-ANALYSIS-CLEAN. Seat cap-killed at turn 35 while
collecting shas for this close file; ALL 12 deliverables were already at disk
(checkpoint cadence held). Close completed by the orchestrator per the
budget-kill triage rule; every gate figure below independently re-derived at
disk, not taken from the seat.

## Deliverables (sha256, gate-recomputed)
| file | sha256 |
|---|---|
| build_lawson_record.py | 989661f31796b9d45762b6a5229a6133bebcf82e50debf3134429b019c993fbb |
| dealings_map.csv | dfe432ed09bc043a6b42ecd9adc8b7f44bb56d129e27f9bbe98efecb192ba5f4 |
| dealings_by_year.csv | ccb02246f524a73004e3c92c6584c65f1030adc3d83f3503b7d613feb78040a5 |
| committee_profile.csv | 4371721bea8f3ff610dc24af7f27d6cf7c25e53e6b552049359aa5d523bb16f6 |
| matters_by_body.csv | b410b561c1f3c856ec8f2157dd3a1746095c49fbc2a0d099d5fdc80fe04db630 |
| filed_by_year.csv | 8d054cffadf434ac4efcfa5b21e0b1bed5ca6ec56885065213b297afcf9c8c6a |
| recipient_gifts.csv | 50f4e0064076755b3432f7037b45a0a081b9e26962a90733334cc02a9b1bb7f9 |
| lawson_gift_summary.csv | 37a71e6e522bcece2037e604abdc5a58e0a96bd2d290ea28e4883d7dd33dd697 |
| gift_window_flags.csv | 756c07623edd03625984429d5b8393b585c7389e88337f96477483ce1575e8bc |
| entity_edges.csv | 9e84a79947f55e0d38a318e39b2cb8b3e45cf37524aae9d277ce1fd6b6a4c694 |
| license_census.csv | fc19c5952d209e1c6ce1cf6ed34e9fff80274b21b8f1f8217be397e3ce53af76 |
| licenses_by_year.csv | 087a5a0d80e536d194febba520b8f80ab1a7e838e33ca453435955a958a25c04 |

## Gate results (independent)
1. Row counts vs gated values: dealings_map 367 ✓; recipient_gifts 9,315 ✓;
   committee_profile 19 ✓ (expected 19); zoning/other inputs consumed as
   gated. PASS.
2. D1 census: is_tif_agreement = **0** — adjudicated GENUINE at the gate:
   E6 ∩ E7-sponsored recordNumber intersection = 0 with matching ID shapes
   (O/SO forms both sides); 8 sponsored titles mention TIF in other
   legislative forms. A measured finding, not a defect.
   address_parse_ok = 18/367 (parse ran over ALL sponsored matters, per the
   charge; the 213/318 scout figure was TIF-agreements-only — not a
   comparable basis). PASS with basis note.
3. D3 census: RECIPIENT-LAWSON flagged rows = 85 across 5 spelling variants
   ('ALD. BENNETT LAWSON', 'ALDERMAN BENETT LAWSON', 'ALDERMAN BENNET
   LAWSON', 'ALDERMAN BENNETT LAWSON', 'BENNETT LAWSON' — variants carried
   separately per R6, never merged). gift_window_flags = 13,218 rows
   (within_90 = 3,586; within_365 = 13,218). Full universe shipped
   unfiltered. PASS.
4. D4: exactly ONE entity edge — NAME-EXACT-WEAK, owner string 'chicago park
   district' × E6 title entity in matter SO2018-3195, evidence_row_id
   present. Edge rows point target_value at the E6 matter recordNumber
   (auditable via evidence_row_id). Empty-edge three-way rule not triggered.
   PASS. A-SPONSORCOL: 42 distinct filingSponsor values, Lawson 137/367 —
   matches the judge's independent measure. PASS.
5. Determinism: clean-copy re-run → all 11 output CSVs byte-IDENTICAL. PASS.
6. Facts-only scan (gate-run): 11 CSVs scanned, hit count **0**. PASS.
7. Implementation latitude RECORDED: the seat's E6-TITLE-ENTITY extraction
   (documented in build docstring) is a more general mechanical rule than
   the charge's sketch — deterministic, facts-only, and disclosed; the gate
   records it as an implementation choice, not a defect.

Rescue note: no data loss; only the close file was missing. Cost: seat ledger
(persisted session) — GOAT lane.

## Close marker
CLOSE-lawson-record COMPLETE 2026-11-25 (orchestrator rescue close).
