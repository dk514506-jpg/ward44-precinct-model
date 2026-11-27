---
charge_id: CHARGE-ATTR-D1-DISTRICT-BOUNDARIES-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage SSA + TIF
  district boundary capture.
addressee seat: one capture seat (City of Chicago / Cook County open-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/district-boundaries-v1/

## PRIMARY OBJECTIVE
Capture the special-district polygons that govern the corridors:
(1) SSA (Special Service Area) boundaries intersecting ward 44, with
SSA number/name and (where published) the levy rate year; (2) TIF
district boundaries intersecting the ward, with TIF name, designation
year, and (where published) expiration. Corridor-tagged against the
axis; the base governance layer for the commercial-corridor narrative.

## SOURCE LADDER (probe before bulk)
- PRIMARY: City of Chicago Data Portal — SSA boundaries dataset; TIF
  district boundaries dataset (current layer + designation attribute).
- FALLBACK: City of Chicago DSS / TIF published maps (cited, not
  quantified).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
3. attribution/captures/tif-pdfs/tif-pdfs-pins.csv
   (already captured — REUSE FIRST: the TIF pin list on disk is the
   cross-check for the polygon join; sha pinned in the close at first
   read)

## ANALYSIS (pre-registration)
Under captures/district-boundaries-v1/:
1. d1-source-probe.md (first; byte-stable).
2. d1-ssa-ward44.geojson + d1-tif-ward44.geojson: intersecting
   districts, attributes carried; per-district parcel count via
   majority-area spatial join to axis pins (rule declared).
3. d1-district-parcels.csv: PIN → SSA(s) / TIF(s) membership, multi-
   district parcels counted once per district; census sums reconcile
   per district. FALSIFIER: any count gap.
4. TIF cross-check vs tif-pdfs-pins.csv: matched/unmatched enumerated
   bidirectionally (PDF-derived pin set vs polygon-derived set) — the
   delta is a finding, never absorbed.
5. close-D1-districts.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Membership census reconciles per district and overall.
      FALSIFIER: any count gap.
- [ ] TIF cross-check deltas enumerated bidirectionally. FALSIFIER:
      absorbed delta.
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.

## NON-GOALS
No levy computations (rates recorded as-published only); no narrative;
no landmark/historic-district capture (named OPEN, separable charge).

## DEFECT LEDGER
1. TIF boundaries change (redesignations/expirations); the layer's
   vintage is recorded; historical TIF geometry is a named OPEN.
2. SSAs overlap TIFs; multi-membership is expected and counted per
   district, never deduped away.
3. Majority-area join misassigns sliver parcels; ambiguous count
   reported.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 80.