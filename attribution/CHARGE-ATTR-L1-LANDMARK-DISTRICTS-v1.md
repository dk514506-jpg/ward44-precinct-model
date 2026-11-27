---
charge_id: CHARGE-ATTR-L1-LANDMARK-DISTRICTS-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the remaining
  named gap captures as listed.
addressee seat: one capture seat (City of Chicago / Commission on Chicago Landmarks host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: attribution/captures/landmark-districts-v1/

## PRIMARY OBJECTIVE
Capture landmark and historic-district geometry intersecting ward 44
(Chicago Landmark districts, National Register districts where
published), with designation dates and the per-parcel membership join
— the regulatory layer that shapes which parcels can be torn down or
facades altered.

## SOURCE LADDER (probe before bulk)
- PRIMARY: City of Chicago Data Portal — Landmark districts
  (individual landmarks + districts); National Register boundary
  layers where public (state historic preservation office).
- Individual landmark buildings are captured as points/polygons with
  designation dates.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79

## ANALYSIS (pre-registration)
Under captures/landmark-districts-v1/:
1. l1-source-probe.md (first; byte-stable).
2. l1-landmarks-ward44.geojson: districts + individual landmarks,
   designation dates carried.
3. l1-landmark-parcels.csv: PIN → district/individual membership
   (majority-area rule declared); census reconciles. FALSIFIER: count
   gap.
4. close-L1-landmarks.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Conservation census: every expected unit accounted or reasoned.
      FALSIFIER: any silent unit or count gap.
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.

## NON-GOALS
No narrative; no eligibility judgments; designation dates as
published only.

## DEFECT LEDGER
1. National Register boundaries are approximate by nature; the
   source's own precision statement is carried.
2. Designation date vs boundary revision date can differ; both carried
   when published.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 80.