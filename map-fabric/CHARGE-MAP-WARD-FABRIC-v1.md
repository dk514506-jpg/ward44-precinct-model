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
4. attribution/captures/e15-ordinance-violations-ward44.csv — 8,714 rows,
   geocoded, dated (2009→), violation codes + descriptions + dispositions
   + fines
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
- [ ] parcel-master.csv: 1 row per physical parcel (5,230), pin10
      unique, precinct join rate 100%. FALSIFIER: row drift or
      unresolved joins without GAP lines.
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

## PINS
Verify shas FIRST ACTION. Caps: MSD 120, MCA 60, MVR 80, MNJ 60.
Write-first, marker last. Dispatch prompts with profiles written fresh
at dispatch. Staging dirs pre-created. Metering from opencode DB.
