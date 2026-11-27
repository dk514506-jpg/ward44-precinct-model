---
charge_id: CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the value
  panel (the largest named economic gap: appreciation is currently
  unassertable in the narrative).
addressee seat: one capture seat (Cook County Assessor / Clerk /
open-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/value-panel-v1/

## PRIMARY OBJECTIVE
Capture the per-parcel value time series for the ward-44 universe:
assessed (certified) value per PIN per year and recorded sale price per
PIN per transfer, 1990-2026 where the source offers it — the panel
that turns the narrative's turnover facts into appreciation facts.

## SOURCE LADDER (probe before bulk)
- PRIMARY: Cook County Assessor open-data assessed-value archive
  (multi-year PIN-level files); Cook County recorded sales file
  1990-2026.
- FALLBACK: Clerk recorded-documents sales extract; any third-party
  archive ONLY with license line recorded and principal-visible in the
  probe.
- GRAIN CHECK IN PROBE: PIN grain with YEAR coverage back to at least
  2000; if the deepest open series starts later, the probe declares
  the reachable window and bulk proceeds on that declared window
  (shallower depth remains a named OPEN, never silently narrowed).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
2. attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
   sha256 b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697
   (recorded consideration is the cross-check for captured sales)

## ANALYSIS (pre-registration)
Under captures/value-panel-v1/:
1. vp1-source-probe.md (first; byte-stable; declares the reachable
   year window).
2. vp1-assessed-panel.csv: PIN × year → certified/assessed value (as
   published, township-year basis noted), ward-44 universe only.
3. vp1-sales-panel.csv: PIN × transfer date → sale price, deed type,
   arms-length flag as published (multisale/quit-claim flags carried
   verbatim, never reclassified).
4. Cross-check: captured sales vs wave-1 consideration on the 122
   deed-corpus parcels (matched/unmatched/delta census, bidirectional).
5. close-VP1-value-panel.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; declares the year window;
      FALSIFIER: window changed post-hoc without dated amendment.
- [ ] Panel conservation: every axis PIN present for every year in the
      reachable window OR an unmatched reason; FALSIFIER: any silent
      PIN-year.
- [ ] Sales cross-check vs wave-1 consideration enumerated
      bidirectionally. FALSIFIER: absorbed delta.
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.

## NON-GOALS
No appreciation computation (a later analysis charge owns it); no tax
bills (Treasurer capture named separately); no narrative.

## DEFECT LEDGER
1. Assessed value ≠ market value; reassessment-cycle sawtooth is a
   basis fact carried into any later use.
2. Sales files carry non-arms-length transfers; published flags
   carried verbatim; no reclassification here.
3. Pre-digital sales coverage is era-limited; the reachable window is
   declared in the probe, and 1990s depth may be partial — carried,
   never papered.
4. PIN format drift across source years (8/10/14-digit) handled by an
   explicit normalization rule recorded in the close.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 150 (download-heavy).