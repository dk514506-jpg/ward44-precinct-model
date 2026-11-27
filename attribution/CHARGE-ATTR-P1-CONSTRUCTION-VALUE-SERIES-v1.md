---
charge_id: CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the remaining
  named gap captures as listed.
addressee seat: one analysis seat (single station; NO network fetches)
status: STAGED — NOT DISPATCHED
stage: attribution/analysis/p1-construction-series/

## PRIMARY OBJECTIVE
Derive the construction/renovation value time series from the
already-captured e5 permit corpus: new-construction vs alteration vs
demolition permit counts and declared construction values by year and
corridor, 2006-2026 — the investment-side companion to the demolition
bands, from data already on disk.

## SOURCE LADDER (probe before bulk)
- N/A (analysis seat; NO-FETCH law binds absolutely).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/captures/e5-permits-ward44.csv
   sha256 554c8289ea13ba2d29d8f5af0caa0419b74fec782c7d7e5c8e15f0284897a66e
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
3. attribution/analysis/t13-demolition/t13-precinct-universe.csv
   sha256 86b8d74c1c4f7b0dad5b1e29f0289bb91a4cdf625eae9a9bbb559bdcfea65476

## ANALYSIS (pre-registration)
Under analysis/p1-construction-series/:
1. p1-permit-class-census.csv: the e5 permit-type vocabulary census
   (declared mapping of permit_type values to NEW-CONSTRUCTION /
   ALTERATION / DEMOLITION-ADJACENT / OTHER; the mapping table is a
   deliverable, applied as written, never re-tuned).
2. p1-value-series.csv: year × corridor × class — permit count and
   declared construction-value sum (present-n declared per cell;
   values as recorded, never imputed).
3. p1-summary.md: the series readout; the demolition-band years
   cross-referenced as counts only; every OPEN named.

## ACCEPTANCE (falsifier each)
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Zero network fetches; chunk-log sha unchanged. FALSIFIER: any fetch event or sha change.

## NON-GOALS
No cost-truth claims (declared values are applicant-stated);
no narrative; no cross-corpus joins beyond the axis.

## DEFECT LEDGER
1. Declared construction values are self-reported at application —
   a basis caveat carried in every cell.
2. Permit-class vocabulary drift across years is handled by the
   declared mapping table; unmapped types are declared, never forced.
3. Permit year = issue year; pipelining effects are named, not
   modeled.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 60.