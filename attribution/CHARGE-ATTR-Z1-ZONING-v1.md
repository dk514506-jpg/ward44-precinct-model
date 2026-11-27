---
charge_id: CHARGE-ATTR-Z1-ZONING-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage zoning +
  rezoning-history capture as the top-gap policy layer.
addressee seat: one capture seat (Chicago/Cook County open-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/zoning-v1/

## PRIMARY OBJECTIVE
Capture current zoning polygons for ward 44 AND the rezoning history
the gentrification narrative turns on: (1) current zoning district
polygons intersecting the ward, joined to PIN; (2) the record of zoning
map amendments / Planned Developments affecting ward-44 parcels
1990-2026 (ordinance numbers, dates, subject area, action) — the
policy timeline against which the demolition bands (2006-08, 2012-15)
and corridor redevelopment can later be aligned.

## SOURCE LADDER (probe before bulk)
- REUSE FIRST: attribution/captures/e7-zoning-docket.csv (already
  captured) — check it for ward-44 zoning events BEFORE any fetch;
  record the overlap, never double-extract.
- PRIMARY: City of Chicago Data Portal — current zoning polygons;
  City Council legislation record for zoning map amendments (1990-2026
  ward-44 filter) at cite-and-count grain (historical polygon
  re-capture is a named OPEN).
- FALLBACK: Cook County / Chicago alternate zoning exports; DPD
  published maps (cited, not quantified).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
3. attribution/captures/e7-zoning-docket.csv
   sha256 (verify at gate; sha-pinned into the close at first read)
4. attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
   sha256 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b

## ANALYSIS (pre-registration)
Under captures/zoning-v1/:
1. z1-source-probe.md (first; byte-stable).
2. z1-zoning-ward44.geojson: current zoning polygons intersecting the
   ward; district-class census (area and PIN-count shares via spatial
   join to axis pins).
3. z1-rezoning-record.csv: ward-44 zoning map amendments + PDs
   1990-2026 — ordinance number, date, subject address/area, action
   (upzone/downzone/PD), one row per event, completeness label per row
   (VERIFIED-FULL / RECORD-PARTIAL), never inferred.
4. z1-pd-parcels.csv: parcels under PD districts by PIN, corridor-
   tagged via the axis; containment rule (majority-area) declared.
5. close-Z1-zoning.md (skeleton first, marker last): provenance,
   censuses, the 1990-2026 timeline summary, chunk-log sha,
   `usage.costUsd`.

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: route change without
      dated in-close amendment.
- [ ] Zoning census: every intersecting polygon once; every axis PIN
      matched-or-unmatched-with-reason. FALSIFIER: silent PIN/gap.
- [ ] Rezoning record: every row carries a citation (ordinance number
      or journal reference). FALSIFIER: an uncited event row.
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no host outside
      the probe receipt. FALSIFIER: drift/foreign event.

## NON-GOALS
No narrative or causal upzone→teardown inference (timeline supplied for
a LATER analysis charge); no historical polygon re-capture (named OPEN).

## DEFECT LEDGER
1. Current zoning is a snapshot; the amendment record is the time
   dimension and varies in completeness by era — labels carry this.
2. PD partial-parcel containment: majority-area rule declared, count
   of partial cases reported.
3. Council-record extraction is text-mining of legislative prose;
   ambiguous dates/actions carry RECORD-PARTIAL, never modernized.
4. e7 docket overlap recorded; double-extraction is a defect.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 120 (download + record-mining). Session persisted; costUsd
measured. Tiering: flash tier.