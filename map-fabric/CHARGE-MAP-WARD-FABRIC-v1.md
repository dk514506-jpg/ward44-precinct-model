---
charge_id: CHARGE-MAP-WARD-FABRIC-v1
issued: 2026-11-29
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-29 order: "let's plan out a map and
  model of the ward and all of its precincts" — parcels, buildings, tax
  parcels, streets, schools, business parcels, unit-band designations
  (single family / duplex / three-flat / 4-6 / 7-12 / 13-30 / 31-50 / 51+),
  with overlays for property value, tax assessment, and building-code
  violations since 2020.
status: STAGED — NOT DISPATCHED (principal order required)
stage: map-fabric/
lane: opencode via OpenRouter, flash tier. NO-FETCH for derivations from
  disk; the streets layer requires ONE bounded capture (open-data source),
  approval-gated below.

## EXISTING BASE (inventory verified on disk 2026-11-29 — build on, never re-capture)
1. attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson —
   5,230 physical parcels, MultiPolygon, pin10/pin14/pid/precinct/area
2. attribution/captures/building-footprints-v1/b1-footprints-ward44.geojson —
   6,917 footprints (area_m2, height_m, stories, year_built, cent_pin10,
   join_status)
3. tables/w44_parcels_stage8.csv — 5,230 rows: pin14/pin10,
   ward_precinct, parceltype, property_class/r6_class, assessed_value,
   unit_count, lot_area_m2, value_per_m2
4. attribution/captures/e15-ordinance-violations-ward44.csv — 8,713
   data rows [B10: corrected from 8,714 — header line was counted],
   geocoded (8,710/8,713 with lat/lon), dated (2009→), violation
   codes + descriptions + dispositions + fines
5. attribution/captures/assessor-parcel-addresses-v1/ — PIN↔address
6. attribution/captures/crs-deeds-* — corridor deed/sale-value subsets
7. Institution graph: tables/w44_institutions.csv (schools, chambers,
   ward office as mapped orgs)

## OBJECTIVE
One integrated ward-fabric model: every physical parcel and building
footprint of Ward 44, keyed to precinct, classified by unit band, with
three overlays (property value, tax assessment, code violations since
2020) and the missing base layers (streets, school parcels, business
parcels). Deliverable includes a rendered map product and a
parcel-master table the target-sheet model can join on pin10/precinct.

## TASKS (four bodies)
- MCA capture (bounded): streets network layer for Ward 44 bounding box.
  PRINCIPAL-APPROVED SOURCES (2026-11-29): (S1) Chicago Data Portal
  street centerlines (data.cityofchicago.org — Transportation/
  Street Centerlines or equivalent active dataset), (S2) Cook County
  GIS street centerlines (gis-cookcountyil.opendata.arcgis.com).
  Both approved; MCA tries S1 first, S2 as fallback if S1 geometry
  coverage of the ward bounding box is incomplete, and records which
  was used and why. Everything else derives from disk. Capture close
  with dataset id/pin, license note, row/geometry counts, and the
  bounding-box clause recorded verbatim.
- MSD derivation+build (opencode, flash tier): build
  map-fabric/parcel-master.csv keyed pin10 × precinct:
  (a) UNIT-BAND designation per building parcel: single family / duplex /
      three-flat / 4-6 / 7-12 / 13-30 / 31-50 / 51+ — derived by
      R6-class rules × unit_count × footprint stories/area, with every
      derivation rule written down and each row carrying its
      band_source (class / count / footprint-inferred / UNKNOWN);
      UNKNOWN is a legal value, never guessed;
  (b) business-parcel designation (3xx classes + chamber/business
      institution proximity);
  (c) school-parcel overlay (class 781/782 or institution-matched);
  (d) overlays joined by pin10: assessed_value (present),
      property-value where deed data exists (corridor subsets —
      GAP-declared elsewhere), violations since 2020-01-01 (count,
      open-case flag, fine total per PIN, from e15 filter);
  (e) street-segment join: nearest-street distance + street name per
      frontage where derivable from the captured layer;
  (f) WARD FABRIC MAP: rendered product (matplotlib/plotly from
      miniconda — no new deps) — parcel polygons colored by unit band,
      overlays as choropleth layers, streets drawn, schools + business
      parcels marked, one PNG per overlay + one combined plate, at
      print resolution.
- MVR verifier: re-derive unit bands for a 200-parcel stratified
  sample; check band rule application, UNKNOWN honesty, overlay join
  rates (coverage % per overlay, GAP-declared), geometry validity
  (parcel count 5,230 preserved, no CRS drift), violations filter
  (date >= 2020-01-01, ward==44), and that NO band value is invented.
- MNJ adjudicator (nemotron): verdict on completeness vs this charge's
  spec, honesty of GAP lines, sample re-derivation agreement,
  metering. SOUND / SOUND-WITH-AMENDMENTS / NOT-DISPATCHABLE-AS-BUILT.

## ACCEPTANCE (falsifier each)
- [ ] parcel-master.csv: grain = row-per-polygon (poly_id, 5,230
      rows), pin10-collision register for the 49 duplicate pin10s
      (93 excess features), precinct join rate 100%.
      FALSIFIER: row drift or unresolved joins without GAP lines.
      [B1 — replaces "pin10 unique", unsatisfiable: 5,137 distinct]
- [ ] Every unit band carries band_source; UNKNOWN count reported
      honestly. FALSIFIER: any band without source or any invented
      band.
- [ ] Violations overlay: date-filtered >= 2020-01-01, ward==44,
      per-PIN aggregation reconciles to the source file row count.
      FALSIFIER: filter drift.
- [ ] Map product: all four base layers + three overlays rendered,
      print-resolution PNGs committed. FALSIFIER: any missing plate.
- [ ] Streets capture: only with principal-approved source; license +
      provenance pinned. FALSIFIER: any unapproved fetch.
- [ ] NO-FETCH for all other derivations (disk only). FALSIFIER: any
      network call outside the approved streets capture.
- [ ] Metering measured (opencode DB); ledger + manifest rows.

## NON-GOALS
No voter data, no target ranking, no campaign scoring on this layer —
this is the physical fabric model; the campaign layer consumes it later
via pin10/precinct joins. No zoning-change prediction. No new assessor
scrape (stage8 is the baseline; FMV citywide is a declared GAP).

## DEFECT LEDGER (known, declared)
1. Unit counts sparse on stage8 rows — bands will be UNKNOWN or
   footprint-inferred for a material minority; that count is a
   deliverable, not a defect to hide.
2. Property-value overlay is corridor-subset only (deeds captured for
   corridor); citywide FMV = declared GAP pending a capture decision.
3. Streets capture is the single network dependency — gated on
   principal source approval.
4. Parceltype code dictionary (1/2/3/5/6) — meaning table to be
   written into the close from the N4 close doc, not re-derived.
5. e15 includes dispositions of "Default" — open-vs-closed inference
   is declared, never treated as settled.

## FOLDED AMENDMENTS (QA panel B1–B12, PRINCIPAL-RATIFIED 2026-11-29
## — "recommendations approved please fold in amendments"; fold record:
## map-fabric/reviews/FOLD-MAP-FABRIC-QA.md)
- B2/B3 — UNIT-BAND DERIVATION (rewritten): the class→band map is built
  FROM the on-disk official CCAO dictionary `tables/class_translation.csv`
  (54 classes, 8 buckets, ambiguity flags) — NEVER re-derived from data
  patterns. Bucket→band resolution: single_family→single family;
  flat_2_6→{duplex, three-flat, 4-6} BY unit_count where numeric (2=duplex,
  3=three-flat, 4-6=4-6) else UNKNOWN; multifamily_7plus→{7-12, 13-30,
  31-50, 51+} by unit_count bands else UNKNOWN; condominium→designation
  "condominium" (NOT a rental band — per CCAO, 299 = Residential
  condominium; TE4 correction adopted: TA4's pattern-guesses on 48.2% of
  parcels were wrong); commercial_mixed→business designation;
  institutional_exempt→institutional; vacant_special/special_unclear→
  UNKNOWN with flag. SIGNAL PRECEDENCE: unit_count (numeric) > official
  class bucket > footprint stories/area (THIRD signal — stories present
  on only 52.0%, year_built on 57.3%, vintage ~2015 [B12: stamped on
  every footprint-inferred band]); collisions logged per row. Every
  band row carries band_source; UNKNOWN counts reported per band and
  per source (80.0% of rows have zero/blank unit_count — the count is
  a deliverable, no threshold gate).
- B4 — VIOLATIONS JOIN (specified; principal approved the spatial
  fallback): method 1 = normalized-address exact match vs
  assessor-parcel-addresses (measured ceiling 53.2%, structural);
  method 2 = point-in-polygon of e15 lat/lon (8,710/8,713 geocoded)
  against n4 parcel polygons — APPROVED BY PRINCIPAL; rows matching
  both methods take the address match; method recorded per row
  (band_source convention: join_method column). Unmatched rows are
  UNMATCHED: counted, listed, never dropped or guessed.
- B5 — VIOLATIONS SEMANTICS: open-case = disposition in {Non-Suit,
  Default, blank, Continuance} (unresolved-until-evidence);
  resolved = {Liable, Not Liable, Adj-Performance}. fine_total =
  imposed_fine + admin_costs per PIN. 2020+ slice: 539 rows, 191
  nonzero-fine (must reconcile).
- B6 — CRS: neither geojson declares CRS (convention-only WGS84) —
  acceptance = assert every feature's lon/lat within the ward bbox;
  any reprojection writes explicit CRS strings into outputs.
- B7 — UNKNOWN reporting: per-band × per-source count table is a
  required deliverable (see B2/B3 numbers: 4,029 exactly-0.0, 157
  blank [all NO-R5], 4,186 zero-or-blank = 80.0%).
- B8 — SCHOOL OVERLAY (rewritten, was unexecutable): no 78x classes on
  disk, institution rows carry no PIN/address — match by normalized
  address vs assessor addresses + name-similarity vs the institution
  graph; expected yield small; ∅ is a declared GAP, not a failure.
- B9 — BUSINESS PARCELS: 3xx classes via dictionary bucket
  commercial_mixed (19 classes). PROXIMITY RULE DROPPED per principal
  approval of recommendation (adds fuzz, little signal).
- B11 — assessed_value: 395 rows (7.6%) zero/blank →
  assessment-UNKNOWN, never imputed.
- B12 — Footprint vintage ~2015 (syp8-uezg, height column ABSENT)
  stamped on every footprint-inferred band row.

## PINS
Verify shas FIRST ACTION. Caps: MSD 120, MCA 60, MVR 80, MNJ 60.
Write-first, marker last. Dispatch prompts with profiles written fresh
at dispatch. Staging dirs pre-created. Metering from opencode DB.
