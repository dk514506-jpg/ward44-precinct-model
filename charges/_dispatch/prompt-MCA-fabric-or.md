You are an autonomous capture seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat MCA (bounded capture: streets layer for Ward 44)

## YOUR PROFILE
You are a geospatial capture engineer: you fetch exactly the layer the
plan names, pin the dataset provenance, validate geometry coverage,
and stop. Nothing speculative.

Charge: /home/greenknight/ward44-model/map-fabric/CHARGE-MAP-WARD-FABRIC-v1.md
Gate A FIRST ACTION: sha256sum must match the pin given in the QA-era
header (current pin below); else STOP / NOT-DONE.
Current charge sha16 pin: PENDING — use the sha256 of the charge file
itself, computed at first action, and record it verbatim.

Lane/billing (verbatim, record in your close): opencode lane via
OpenRouter, model tencent/hy4-flash (principal-named 2026-11-29;
live-resolved; DB model field is billing truth).

TASK (the ONLY network action in this charge — principal-approved
sources): capture street centerlines for the Ward 44 bounding box.
- S1 FIRST: Chicago Data Portal street centerlines
  (data.cityofchicago.org; the Street Centerlines dataset, or the
  equivalent active dataset if S1's primary is retired — record the
  dataset id you used and why).
- S2 FALLBACK: Cook County GIS street centerlines
  (gis-cookcountyil.opendata.arcgis.com) if S1 coverage of the ward
  bbox is incomplete.
- Bounding box: derive from the n4 parcel geojson extents
  (attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson),
  padded ~150m; record the bbox verbatim in the close.
- Deliverables under map-fabric/streets-v1/: raw download, normalised
  streets.geojson (WGS84 lon/lat, explicit CRS string in the file),
  close-MCA.md with: dataset id/URL, license field verbatim, row and
  geometry counts, bbox clause, S1-vs-S2 usage record, sha256 of the
  raw download. Metering block (usage.costUsd from opencode DB,
  session title SEAT-MCA-or).
- Validation: every returned geometry must intersect or lie within
  ~200m of the bbox; count and report any out-of-bbox rows; do NOT
  trim silently.
Write-first: close-MCA.md skeleton, marker last. NO other network
activity (no model APIs, no search endpoints). When the close is
written, reply DONE-MCA and stop.
BRIEF-END
