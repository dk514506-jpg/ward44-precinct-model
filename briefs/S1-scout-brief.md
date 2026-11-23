# BRIEF — W44 STAGE 1 SCOUT (READ-ONLY, DOWNLOADS NOTHING)

You are a discovery scout. Your ONLY job is to locate and verify candidate
data sources and report them. You MUST NOT download any data file. Do not
write outside /home/greenknight/ward44-model/deliverables/.

## Objective
Find exact, working URLs/endpoints for:
1. Chicago 2022-remap PRECINCT boundaries shapefile/GeoJSON (data.cityofchicago.org — find the exact Socrata resource id; report both the CSV/GeoJSON export endpoint and metadata).
2. Ward boundaries (2023 wards) resource id, same format.
3. An old-precinct -> new-precinct crosswalk for Chicago (2022 remap), if one exists publicly (Chicago Board of Elections, data portal, or county). Report findings or GAP.
4. Confirm the Socrata catalog search endpoint works: https://api.us.socrata.com/api/catalog/v1?domains=data.cityofchicago.org&q=precincts

## Method
- Use curl for HEAD/small GET probes only. To verify a data endpoint WITHOUT
  downloading the full dataset: curl with '?$limit=2' or GeoJSON with a
  bounding-box filter, and print the first rows/schema only.
- Batch your probes into few shell invocations. Budget: max ~30 tool turns.
- Verify each candidate endpoint returns a 200 and plausible schema. Record
  the exact probe you ran (URL + truncation) as evidence.

## Deliverable
/home/greenknight/ward44-model/deliverables/S1-scout.md — for each item:
resource id, exact download URL, observed schema (first field names), probe
evidence, and CONFIRMED / GAP status. Any interesting resource found off-list:
report its id + one line, DO NOT fetch its data.

## Close
Last line of the deliverable: `S1-SCOUT-OK`. Do not clean up anything.
