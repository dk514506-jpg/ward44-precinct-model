# BRIEF — W44 STAGE 5 SCOUT (READ-ONLY, DOWNLOADS NOTHING)

You are a discovery scout for municipal administrative signals covering Ward 44
(Chicago). Download no data. Write only to
/home/greenknight/ward44-model/deliverables/S5-scout.md.

## Context
- Ward 44 = Lakeview; precinct geometry pinned (M1 2023-24 / M2 2025-); ward boundary M4.
- Chicago Open Data = Socrata: data.cityofchicago.org; catalog search works via
  https://api.us.socrata.com/api/catalog/v1?domains=data.cityofchicago.org&q=<q>
- Cook County: datacatalog.cookcountyil.gov (same catalog API, other domain).

## Scout targets — for each, find the exact Socrata resource id, verify 200 with
## a $limit=2 probe filtered to the ward if the dataset carries a ward field,
## and record: id, endpoint URL, ward-filter syntax, schema (first fields), date coverage
1. 311 Service Requests (the big 311 dataset and/or per-category datasets): ward filter,
   created-date field, 24-month window feasibility ($where + $limit paging rules).
2. Crimes 2001-Present: ward filter, primary type field.
3. Building permits: ward or latitude/longitude filter; which permit types exist.
4. CDOT/bike infrastructure: bike lanes/routes, speed humps, traffic circles,
   curb bump-outs — find whichever exist; note geometry vs point data.
5. Cook County Assessor parcel data on the county portal: parcel-level attributes
   for residential property class / assessed value; check ward or community-area
   filterability; note the 2024/2025 reassessment cycle status for Lake View township
   if visible in metadata.
6. Affordable housing / development pipeline datasets if any exist on the portal
   (report only).

## Deliverable
Per target: CONFIRMED (id + URL + probe evidence) or GAP (trail). Off-list finds:
one line each, never fetched. Close: last line `S5-SCOUT-OK`. Max ~45 turns. No cleanup.
