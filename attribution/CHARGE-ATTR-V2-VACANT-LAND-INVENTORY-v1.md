---
charge_id: CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the vacant
  land / parking-lot inventory.
addressee seat: one analysis seat (single station; NO network fetches)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/v2-vacant-land/

## PRIMARY OBJECTIVE
Derive the vacant-lot / parking-lot inventory from gated geometry:
parcels with NO building footprint (vacant) and parcels whose dominant
use is parking (footprint ratio near zero with parking-relevant class
codes), ward-wide and per corridor — the teardown-to-surface-lot lens.

## DEPENDENCY GUARDS (declared; STOP if unmet at dispatch)
- N4 parcel-geometry layer GATED (parcel areas).
- B1 building-footprint layer GATED (footprint presence).
If either is ungated: STOP and report NOT-DONE-DEPENDENCY (never
partial-run).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson
   sha256 2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2
   attribution/captures/parcel-geometry-v1/n4-taxpin-vs-physical.csv
   sha256 f4dc9147f288327bb0f08fc4ea42f8c327ae89a6fb6a6f03fd949b9d5f1c40ec
   (the N4 outputs, FROZEN and DEPENDENT; measured at dispatch by the
   orchestrator; STOP on mismatch or absence. Container invariant = the
   two named files by sha, not "the directory"; the close's gate lines
   are corroboration, never the pin.)
2. attribution/captures/building-footprints-v1/b1-footprint-by-pin.csv
   sha256 8ab05abe7ae21a04d408aa3893fc4d4f7ed3b7c42e23c0b2db07a94aee7e2e84
   attribution/captures/building-footprints-v1/b1-footprints-ward44.geojson
   sha256 26d77ebf36ca59c17a87771fa533290d08a969740211c6ddd7538937c0595d90
   (the B1 outputs, FROZEN and DEPENDENT; measured at dispatch; STOP on
   mismatch or absence. Container invariant = the two named files by
   sha, not "the directory"; the close's gate lines are corroboration,
   never the pin.)
3. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
4. attribution/captures/e13-reschar-ward-universe.csv
   sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662
   (assessor class per PIN-year). MEASURED COVERAGE (STOP-RELEVANT):
   its distinct class values are 202–297 only — RESIDENTIAL codes, with
   NO 1xx vacant-land class present (measured at dispatch: 21 distinct
   values, all 202–297). The VACANT rule's class-anchored leg therefore
   CANNOT be satisfied from this input alone. No source carrying
   vacant-land class codes for the ward-44 axis PINs is reachable at
   disk (e13 is the only assessor-class surface frozen here; e14's
   class_es is a commercial-income vocabulary, not a vacant-land class
   universe). DECLARED ALTERNATIVE BASIS: the class-anchored vacancy
   leg is EMPTY: no-vacant-class-source — no PIN is labeled VACANT on
   the class leg; the deliverable reports the footprint-absence
   universe as a PROXY cohort only, with the class anchor declared
   absent and every such PIN counted, never labeled VACANT. The rule
   is never weakened to "footprint absence = vacant".
5. attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
   sha256 b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697
   (the placed wrecking-pin surface: pin10 + wrecking_permits)
6. attribution/analysis/t13-demolition/t13-year-contrast.csv
   sha256 0b2901080b296ddca1013999bf6c6ebed740329d9f9a570f6d105aee4008aa16
   (the demolition-band year series: year × wrecking/demolition counts)

## ANALYSIS (pre-registration)
Under analysis/v2-vacant-land/:
1. v2-vacant-parcels.csv: PIN, area, footprint presence (none /
   present), class code, corridor, precinct — VACANT iff no footprint
   polygon AND assessor class in the vacant-compatible set — where the
   set is drawn ONLY from a source measured to carry vacant-land class
   codes (PA5-S5-A2; e13-reschar's 202–297 residential classes are NOT
   a vacant-compatible set). If no vacant-land class source is
   reachable, the class-anchored VACANT leg is
   EMPTY: no-vacant-class-source and no PIN is labeled VACANT; the
   rule is never inferred from footprint absence alone.
2. v2-parking-parcels.csv: parcels whose FOOTPRINT RATIO — defined as
   (B1 footprint-area sum per pin10 from
   b1-footprint-by-pin.csv) ÷ (N4 parcel area per pin10; the B1 house
   convention is footprint_projection_m2 / N4 area_m2, EPSG:6454,
   GROUND-COVERAGE, NOT GFA/parcel; area field and EPSG declared in
   the N4 close) — is below the declared threshold, with
   parking-indicative class or e14 parking fields —
   labeled PARKING-SUSPECT (proxy, declared).
3. v2-summary.md: vacant/parking counts ward-wide, per corridor, per
   precinct; cross-tab vs the demolition bands ONLY over frozen inputs
   5–6 (teardown-lot cohort = pin10s with a wrecking placement per
   deeds-parcels-wave1.csv that appear as VACANT in
   v2-vacant-parcels.csv; band years from t13-year-contrast.csv),
   counted, no causal language; if inputs 5–6 are not frozen at
   dispatch this clause is EMPTY: unfrozen-input and the cohort is NOT
   computed — never computed from an unfrozen source;
   every OPEN named.

## ACCEPTANCE (falsifier each)
- [ ] Every axis PIN appears exactly once as BUILT / VACANT /
      PARKING-SUSPECT, or is declared UNRESOLVED with reason.
      FALSIFIER: any silent PIN.
- [ ] Vacancy rule is class-anchored (footprint absence alone never
      sufficient). FALSIFIER: a footprint-absent non-vacant-class PIN
      labeled VACANT.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Zero network fetches; chunk-log sha unchanged. FALSIFIER: any
      fetch event or sha change.

## NON-GOALS
No use-improvement or market judgments; no narrative; R-B3 binds.

## DEFECT LEDGER
1. Footprint layers have vintage gaps — a missing footprint on a
   built-class parcel is a layer artifact; the class-anchored rule
   absorbs this only partially; residual ambiguity is counted.
2. Parking-suspect is a proxy (no land-use layer); label carries it.
3. Vacant-class tax status can lag actual use; cross-tab with e19
   condition onsets is a named secondary view, not computed here.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 60.