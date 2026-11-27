---
charge_id: CHARGE-ATTR-C1-CRIME-PANEL-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the remaining
  named gap captures as listed.
addressee seat: one capture seat (City of Chicago Data Portal host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: attribution/captures/crime-panel-v1/

## PRIMARY OBJECTIVE
Capture the crime incident panel for the ward (or bounding tracts):
incident-level records 2001-2026 as published (date, type, block-level
geocode), aggregated in the readout to tract-year counts by FBI-urable
vs non-urable classes — a standard covariate and the safety axis of
the neighborhood-change narrative. Framing discipline: counts and
rates only, never characterizations of areas or populations.

## SOURCE LADDER (probe before bulk)
- PRIMARY: City of Chicago Data Portal crimes-2001-to-present
  (filterable export; geocoded blocks).
- BOUNDING: the ward boundary polygon is the filter; edge incidents
  georeferenced to the ward boundary polygon are included with the
  edge rule declared.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79

## ANALYSIS (pre-registration)
Under captures/crime-panel-v1/:
1. c1-source-probe.md (first; byte-stable).
2. c1-incidents-ward44.csv: incident rows as published (no
   reclassification), ward-filtered with the edge rule applied.
3. c1-tract-year-counts.csv: counts by year × class group ×
   tract/block-group; census reconciles to the incident row count.
   FALSIFIER: any count gap.
4. close-C1-crime-panel.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Conservation census: every expected unit accounted or reasoned.
      FALSIFIER: any silent unit or count gap.
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.

## NON-GOALS
No narrative or comparative claims; no demographic
cross-references in this capture (a later analysis charge owns any
join); the readout never characterizes populations.

## DEFECT LEDGER
1. Chicago crime data's geocoding is block-level (obfuscated
   addresses) — spatial joins are block-anchored, precision stated.
2. Reporting-practice changes across years are a basis caveat,
   recorded, not corrected.
3. The dataset is the CITY's record, not neighborhood experience;
   framing discipline (counts/rates only) is binding.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 100.