# S8b CENSUS (ORCHESTRATOR-COMPLETED RESCUE CLOSE, 2026-11-23)

Provenance: the 8b seat completed Tasks 1-4 (translation table, value/m2, four revised
statics, ward-wide wealth map, interactive rebuild) but died on its turn budget while
attempting a headless-Chrome verification of the interactive HTML (unnecessary step).
This census is the orchestrator rescue close; all substantive artifacts are seat work.

## Task 1 — translation (verified by orchestrator)
- Source doc retrieved + hashed by seat (see logs/S8b.log for URL + sha).
- tables/class_translation.csv: all 54 observed codes mapped, 0 unmapped (verified:
  observed set minus mapped set = empty). Official descriptions carried per code
  (e.g. 211 = "Apartment building with 2 to 6 units, any age" -> flat_2_6; 299 =
  "Residential condominium" -> condominium).
- Bucket distribution (code->bucket rows): flat_2_6 2, condominium 3, single_family 11,
  multifamily_7plus 7, commercial_mixed 19, vacant_special 5, institutional_exempt 4,
  special_unclear 3.

## Task 2 — value per sqm
- lot_area_m2 + value_per_m2 added to tables/w44_parcels_stage8.csv (seat log has CRS +
  coverage; declared non-computable rows in seat log).

## Task 3/4 — renders (orchestrator PIL + vision verified)
- p8b_{44003,44017,44019,44002}_static.png: single-panel, 8-entry plain-English legend
  with per-bucket counts (vision-verified on 44002: single-family 164, flat 124, condo 49,
  commercial 41, apt7+ 8, vacant 10, exempt 7, no-class-record 14), streets/anchors/transit
  present, originals retained for comparison.
- f8_value_per_m2.png: ward-wide parcel value density (log ramp).
- prototype_interactive.html rebuilt (3,334,069 bytes): bucket-colored parcels, popups with
  PIN/bucket/original code/assessed value/value-per-m2/lot area; verified structurally
  (bucket wiring present in HTML source). Headless-Chrome visual check NOT performed
  (seat died there; declared as verification gap — structural check only).

## Caveats
1. Interactive HTML visual verification = structural only (no browser render check).
2. "No class record (join gap)" bucket covers the 81 R5 base parcels without 2021
   polygons (scout S8 §1) — declared, grey, not fabricated.
3. 2026 UNOFFICIAL n/a here; vintages footnoted on maps.
f5aa9b50e64c3e8c5c93944c88da453d1a398bca694bca12e187e2f3c71e71b3  maps/p8b_44002_static.png
85019a5ba075d48a5d20d318e0a3914ecbc76ccaf16b052eeaae97c296dd414f  maps/p8b_44003_static.png
da6b8b2a020ebd3681809cfcb1b74c8837b9f811baa186737b2f58d907e1d0bf  maps/p8b_44017_static.png
9e1dc7c02c221fca7ffc048eb621b5d77569bda4e34e51cd610ae746440c0f07  maps/p8b_44019_static.png
f358cc923a1c35c16de219522f8279a4e018528ab8705155b64befe5f6dd8b15  maps/f8_value_per_m2.png
ccebb3acf0d4c30d3fe6d64149e1e5001ba35359965bae86b243de1dc88b7cbf  maps/prototype_interactive.html
5632f8893e36d6df72ae92abbd3e1dd667f8929254c3e24d15a257bf0aa7daba  tables/class_translation.csv
