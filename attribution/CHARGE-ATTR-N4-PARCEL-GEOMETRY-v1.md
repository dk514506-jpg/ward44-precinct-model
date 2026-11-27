---
charge_id: CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the full
  parcel-geometry capture ("physical land parcels not tax parcels").
addressee seat: one capture seat (Cook County parcel-geometry source;
  network to the named public-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/

## PRIMARY OBJECTIVE
Capture the Cook County parcel-boundary geometry for ward 44 and derive
the physical-land-parcel count the estate lacks: (deliverable 1) the
parcel polygon/geometry set intersecting the ward boundary, by PIN;
(deliverable 2) the tax-PIN vs physical-parcel dedup readout — how many
of the 5,133 assessor PINs collapse onto how many distinct land
parcels, overall and per precinct; (deliverable 3) the capture close
under estate chunk-log conventions.

## SOURCE LADDER (pre-registered; probe before bulk)
- PRIMARY: Cook County GIS Open Data parcel boundary layer (county
  open-data portal parcel polygon download; full-county file or
  ward-clipped extract as offered). Verify the layer carries a PIN
  field joinable to assessor PIN10s BEFORE the bulk download; a layer
  without PIN joinability is NOT-DONE-SOURCE, reported, not worked
  around.
- FALLBACK 1: Chicago/Cook County assessor parcel export (shapefile or
  geodatabase) as published by the Assessor's open-data page.
- FALLBACK 2: Cook County clerk/recorded parcel index geometry.
- SOURCE PROBE PRECEDES BULK: the FIRST deliverable is
  n4-source-probe.md — the resolved route (host, dataset id/URL, file
  format, size, license/attribution line), the PIN-join field verified
  on a sample, and the sha256 of the downloaded source file(s). Bulk
  download only after the probe receipt; the probe receipt is
  byte-stable thereafter (sample-precedes-fetch law).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/t13-demolition/t13-precinct-universe.csv
   sha256 86b8d74c1c4f7b0dad5b1e29f0289bb91a4cdf625eae9a9bbb559bdcfea65476
3. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
4. attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
   sha256 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b

## ANALYSIS (pre-registration)
Under captures/parcel-geometry-v1/:
1. n4-source-probe.md (first; byte-stable after write).
2. n4-parcels-ward44.geojson (or the source-native format + a converted
   geojson): parcel polygons intersecting the ward boundary, with the
   source PIN field carried per feature; row/feature census stated.
3. n4-taxpin-vs-physical.csv: per PIN10 — whether present in the
   geometry layer, its polygon id, and its dedup group (the physical
   parcel key = the source's own parcel identifier where the layer
   distinguishes parcels from PINs; where the layer is PIN-grained,
   dedup = identical polygon geometry after topology cleanup, declared
   method, never guessed). Census: PINs matched / unmatched (with
   reason), physical-parcel count ward-wide.
4. n4-physical-parcels-by-precinct.csv: physical parcel count per
   precinct (spatial join to the 2025 precinct geometry
   verified/stage-1/M2-precincts-2025.zip if resolvable, else the
   t13-precinct-universe denominators as the label set), reconciled
   against the tax-PIN counts (5,144 universe table / 5,133 axis) with
   the delta enumerated per precinct.
5. close-N4-parcel-geometry.md (skeleton first, marker last): source
   provenance, feature census, join census, dedup method + result,
   per-precinct table, chunk-log sha, `usage.costUsd`.
- NO-FETCH LAW does NOT bind this seat (it is a capture seat); the
  FETCH LAW does: only the source-ladder host(s) named in the probe
  receipt; any other host = gate FAIL. chunk-log.csv one row per
  fetch, per T13D convention.

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk and is byte-stable after; FALSIFIER: source
      route changed after probe without a dated in-close amendment.
- [ ] PIN join verified on sample before bulk; FALSIFIER: bulk download
      on an unverified join.
- [ ] Feature census reconciles: every ward-44 intersecting parcel
      appears once; FALSIFIER: duplicate features or a count gap vs the
      layer's own metadata.
- [ ] Dedup census: every one of the 5,133 axis PINs is accounted
      matched-or-unmatched-with-reason; FALSIFIER: any silent PIN.
- [ ] Per-precinct physical counts sum to the ward physical total and
      the tax-PIN delta is enumerated per precinct; FALSIFIER: any
      unexplained gap.
- [ ] Determinism byte-identical re-runs of the derived CSVs.
      FALSIFIER: sha drift.
- [ ] chunk-log sha recorded in the close and unchanged at gate
      re-check. FALSIFIER: sha drift; any non-source-ladder host event.

## NON-GOALS
No narrative claims; no corridor re-cut (a later charge may join
geometry to the axis); no building-footprint capture (named OPEN);
no historical parcel fabric (named OPEN — today's boundaries only).

## DEFECT LEDGER
1. County parcel layers can lag the assessor universe (new
   subdivisions/platting); the PIN-match census IS the lag measure —
   unmatched PINs are reported with reason, never forced.
2. Geometry-dedup (identical polygons) is a proxy for physical parcels
   where the layer lacks a separate parcel-id field; the method and
   its collapse count are declared in the close.
3. Multi-lot and remnant parcels (multiland/tieback in e13) may dedupe
   differently than polygons suggest; the readout cross-references
   e13's tieback census as a secondary view, labeled.
4. Source licensing/attribution is recorded in the probe receipt; use
   of the layer is attribution-compliant or NOT-DONE-SOURCE.
5. 2026 assessor universe vs capture-year geometry vintage mismatch is
   a basis caveat carried in the close (a 2023-vintage layer counted
   against a 2026 PIN universe inflates unmatched counts).

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 150 (download-heavy; sized per the download law). Session
persisted; costUsd measured. Tiering: flash tier.
