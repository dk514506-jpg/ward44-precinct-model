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
1. attribution/captures/parcel-geometry-v1/ (N4 outputs; sha pinned in
   the close at first read)
2. attribution/captures/building-footprints-v1/ (B1 outputs; sha
   pinned in the close at first read)
3. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
4. attribution/captures/e13-reschar-ward-universe.csv
   sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662
   (class codes as the assessor's own vacancy signal)

## ANALYSIS (pre-registration)
Under analysis/v2-vacant-land/:
1. v2-vacant-parcels.csv: PIN, area, footprint presence (none /
   present), class code, corridor, precinct — VACANT iff no footprint
   polygon AND assessor class in the vacant-compatible set (declared
   list from the class census), never inferred from footprint absence
   alone.
2. v2-parking-parcels.csv: parcels whose footprint ratio < declared
   threshold with parking-indicative class or e14 parking fields —
   labeled PARKING-SUSPECT (proxy, declared).
3. v2-summary.md: vacant/parking counts ward-wide, per corridor, per
   precinct; cross-tab vs the demolition bands (placed wrecking pins
   now vacant = the teardown-lot cohort, counted, no causal language);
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