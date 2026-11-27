---
charge_id: CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage building
  footprints (structure-level geometry).
addressee seat: one capture seat (Cook County/Chicago open-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/building-footprints-v1/

## PRIMARY OBJECTIVE
Capture building-footprint polygons for ward 44: footprint census per
tax PIN, a built-area readout cross-checked against the assessor's
recorded building areas, and the base layer separating land parcels
(N4) from structures. Corridor-density requires N4 gated (dependency
guard).

## SOURCE LADDER (probe before bulk)
- PRIMARY: Cook County / Chicago open-data building footprint layer
  (height/year fields carried where published; absence declared).
- FALLBACK: OpenBuildings-style global extracts clipped to the ward
  (license + vintage recorded).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
3. attribution/captures/e13-reschar-ward-universe.csv
   sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662

## ANALYSIS (pre-registration)
Under captures/building-footprints-v1/:
1. b1-source-probe.md (first; byte-stable).
2. b1-footprints-ward44.geojson: intersecting footprints; feature
   census; height/year columns as-published (absence declared).
3. b1-footprint-by-pin.csv: PIN → structure count, total footprint
   area; join rule declared (centroid-in-parcel; ambiguous count
   reported). Cross-check vs e13 char_bldg_sf on the residential
   universe: delta census enumerated, never absorbed (assessor-
   recorded area is the CROSS-CHECK, not the truth standard — deltas
   go both ways).
4. b1-density-by-corridor.csv: built-area / parcel-area ratio per
   corridor class. DEPENDENCY GUARD: requires the N4 parcel layer
   GATED; if N4 is not gated, deliver PIN-level only and mark this
   table PENDING-N4 (declared).
5. close-B1-building-footprints.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Footprint census: every intersecting feature once; every axis PIN
      matched-or-unmatched-with-reason. FALSIFIER: silent PIN/gap.
- [ ] Area cross-check deltas enumerated at declared tolerance.
      FALSIFIER: absorbed drift.
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.

## NON-GOALS
No height/vintage modeling (fields as-published); no narrative; no
parcel-boundary capture (N4 owns it).

## DEFECT LEDGER
1. Footprint-layer vintage/completeness varies; the layer's metadata
   year is a basis caveat carried in the close.
2. Multi-structure parcels stress the spatial join; rule declared,
   ambiguous count reported.
3. License/attribution recorded; non-compliant use = NOT-DONE-SOURCE.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 120. Session persisted; costUsd measured. Tiering: flash tier.