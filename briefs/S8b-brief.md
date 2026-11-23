# BRIEF — STAGE 8b: CLASS TRANSLATION + REVISED PROTOTYPES

## Task 1 — Official class-code translation table (load-bearing, verify first)
- Retrieve the official Cook County Assessor property-class-code documentation
  (assessor's site or data dictionary; find the page/PDF listing R5 class codes
  200-series residential, 300 commercial, 500 industrial, EX, etc.).
  Record URL + sha256 of the doc/text in the census. NO memory-based mapping.
- Build tables/class_translation.csv: code, official_description, bucket
  (single_family | flat_2_6 | condominium | multifamily_7plus | commercial_mixed |
  vacant_special | institutional_exempt | special_unclear).
  ALL 54 codes observed in tables/w44_parcels_stage8.csv must map; codes not in
  the doc -> special_unclear (declared in census).
- Multifamily-vs-condo boundary and the 211/299 assignments MUST come from the
  doc, not inference. If the doc is ambiguous for a top-5 class, mark the whole
  bucket assignment AMBIGUOUS in the census and use the doc's nearest definition.

## Task 2 — Value-per-sqft
- Compute lot area from parcel polygons (projected CRS, report CRS + method);
  tables/w44_parcels_stage8.csv gains: lot_area_m2, value_per_m2 (assessed_value/lot_area,
  where assessed_value>0 and area>0). Counts of non-computable rows declared.

## Task 3 — Revised prototype statics (44003, 44017, 44019, 44002)
- SINGLE PANEL per precinct: parcels filled by BUCKET (6-8 colors, colorblind-safe,
  special_unclear/exempt = grey); bucket legend with plain-English names + counts.
- Keep: streets (class-weighted), signals/crossings, civic anchors, transit overlay,
  precinct boundary, vintage footnotes, no polling overlay.
- NO assessed-value panel. The value story moves to: (a) interactive popups, (b) one
  optional ward-wide map: maps/f8_value_per_m2.png (parcel-level value per sq meter,
  log ramp, clipped p1-p99; ward-wide, single purpose).
- File names: maps/p8b_<precinct>_static.png (keep originals for comparison).

## Task 4 — Interactive update
- Rebuild maps/prototype_interactive.html: bucket-colored parcels, popups with
  PIN10, plain-English class bucket + original code, assessed value, value/m2,
  lot area, condo units; layer toggles as before.

## Deliverable
deliverables/S8b-census.md: doc URL+sha, full 54-code mapping table, AMBIGUOUS
declarations, area-method + coverage counts, render shas. Close `S8B-OK`.
Max ~70 turns. ~/miniconda/bin/python. No cleanup.
