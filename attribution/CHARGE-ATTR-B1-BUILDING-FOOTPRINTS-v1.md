---
charge_id: CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1 (amended per FOLD-T-panel)
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27; amendments per team panel fold.
addressee seat: one capture seat (City of Chicago / Cook County open-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/building-footprints-v1/

## PRIMARY OBJECTIVE
Capture building-footprint polygons for ward 44: footprint census,
per-PIN structure attribution via the N4 parcel layer (both deliverable 3
and deliverable 4 depend on N4), cross-checked against the assessor's
recorded areas on the residential universe — the base layer separating
land parcels (N4) from structures.

## SOURCE LADDER (probe before bulk)
- PRIMARY: the City of Chicago / Cook County open-data building-
  footprints dataset — dataset id, host, and byte size pinned in the
  probe receipt BEFORE bulk; the ward-clipped bbox query REQUIRED (a
  full-county unconditional download is forbidden); height/year columns
  carried as-published (absence declared).
- FALLBACK: OpenBuildings-style global extract, clipped to the ward,
  ONLY if the primary is unavailable — license and building-level
  completeness assessed in the probe, and NOT-DONE-SOURCE if the license
  does not permit the use (defect ledger 3).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
3. attribution/captures/e13-reschar-ward-universe.csv
   sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662
   (schema: pin is PIN14 (pin10 = first 10 chars); year, card,
   char_bldg_sf are float-strings — coerce before grouping)

## ANALYSIS (pre-registration)
Under captures/building-footprints-v1/:
1. b1-source-probe.md (first; byte-stable).
2. b1-footprints-ward44.geojson: intersecting footprints; feature
   census; height/year columns as-published (absence declared).
3. b1-footprint-by-pin.csv: footprint-centroid → PIN via the N4 parcel
   layer (DEPENDENCY GUARD: like item 4, this deliverable requires N4
   GATED — if N4 is not gated, this deliverable is also marked
   PENDING-N4 and only the raw footprint census (item 2) ships). Fields:
   PIN → structure count, summed footprint projection area (m²,
   EPSG:6454), and per-structure area. Cross-check vs e13 char_bldg_sf
   on the RESIDENTIAL UNIVERSE = the 2,925 e13 pin10 only; the 2,208 axis
   pins absent from e13 are OUT-OF-UNIVERSE (non-residential), never
   "unmatched" (the per-class breakdown of the 2,208 is NOT derivable
   from this charge's frozen inputs — any class attribution must name and
   pin its source file or be omitted from the record). Delta census
   enumerated, never absorbed; assessor area is the cross-check, not the
   truth (deltas both ways). e13 area is PER-CARD (measured: 206
   multi-card pins under the per-PIN rule, 200 with differing per-card
   char_bldg_sf — e.g. 14201080110000 = 3,619 + 960 sq ft); the PIN-level
   assessor total is the SUM of latest-year cards, never a single row.
   "Latest year" = each PIN's own latest tax year (per-PIN max of the
   e13 year column), NOT the global max year — measured: global-2026
   yields 198 multi-card pins / 194 with differing per-card values, and
   the example pin does not exist in the global reading; the pinned
   cross-check counts assume the per-PIN rule. char_bldg_sf is in SQUARE
   FEET; footprint projection area is reported in BOTH m² (EPSG:6454) and
   ft² (×10.7639) so the comparison is unit-explicit.
4. b1-density-by-corridor.csv: footprint-projection-area (m², EPSG:6454)
   / parcel-area (N4 area_m2, EPSG:6454) ratio per corridor class — this
   is a GROUND-COVERAGE ratio; it is NOT gross-floor-area/parcel-area
   (that would need char_bldg_sf summed across storeys and is a separate,
   labeled column if included). DEPENDENCY GUARD: requires the N4 parcel
   layer GATED with its area_m2 column; if N4 is not gated, deliver
   PIN-level only and mark PENDING-N4 (declared).
5. close-B1-building-footprints.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Footprint census: every intersecting footprint feature counted
      exactly once against the layer's own in-ward feature count (pinned
      in the probe); every one of the 2,925 e13 residential pins
      classified footprint-present / footprint-absent, and the 2,208
      non-e13 axis pins declared OUT-OF-UNIVERSE (counted, not
      "unmatched"). FALSIFIER: a duplicate footprint, a residential pin
      neither present nor absent, or a universe count that does not sum.
- [ ] Area cross-check (residential universe) enumerated at a declared
      tolerance: per-pin footprint-projection ft² vs summed latest-year
      char_bldg_sf ft², delta within ±20% (or the tolerance declared in
      the close with justification), deltas both ways enumerated and never
      absorbed; ground-coverage ratio computed only in m²/m² on N4
      area_m2. FALSIFIER: an absorbed delta, a mixed-unit subtraction, or
      a ratio mixing projection area with floor area.
- [ ] Determinism: derived CSVs re-built to byte-identical sha.
      FALSIFIER: sha drift.
- [ ] Fetch discipline: no web_fetch/web_search/curl/HTTP event except to
      the pinned footprint host; the chunk-log file (path named in the
      probe) sha recorded at gate and close and unchanged. FALSIFIER: any
      unpinned-host fetch, chunk-log sha drift, or derived-CSV sha drift.

## NON-GOALS
No height/vintage modeling (fields as-published); no narrative; no
parcel-boundary capture (N4 owns it).

## DEFECT LEDGER
1. Footprint-layer vintage/completeness varies; the layer's metadata
   year is a basis caveat carried in the close.
2. Multi-structure parcels stress the spatial join; rule declared,
   ambiguous count reported.
3. License/attribution recorded; non-compliant use = NOT-DONE-SOURCE.
4. e13 is a RESIDENTIAL-characteristic subset: 2,925 of 5,133 axis pins
   (43% absent — commercial/institutional/exempt pins). The cross-check
   is bounded to the residential universe; non-e13 pins are
   OUT-OF-UNIVERSE, not unmatched.
5. char_bldg_sf is PER-CARD and in ft²; per-PIN sums must add all
   latest-year cards (per-PIN rule pinned) or area is dropped, and
   ft²↔m² conversion is explicit.
6. Footprint projection area (roof ground coverage) ≠ assessor gross
   floor area (storeys summed); the density ratio uses projection area /
   parcel area, and any floor-area comparison is a separately labeled
   column.
7. N4 dependency binds item 3 (PIN join) as well as item 4; a missing N4
   defers both, never half-runs.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 120.