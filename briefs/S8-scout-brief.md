# BRIEF — STAGE 8 SCOUT (READ-ONLY, DOWNLOADS NOTHING)

Efficiency directive: every fact below is ALREADY VERIFIED — do not re-derive it.
Spend your turns ONLY on the three open questions in TARGETS.

## Already pinned / verified (cite, don't probe)
- Socrata catalog search: https://api.us.socrata.com/api/catalog/v1?domains=<domain>&q=<q>
  (domains: datacatalog.cookcountyil.gov, data.cityofchicago.org) — works.
- Overpass: https://overpass-api.de/api/interpreter + mirror overpass.kumi.systems;
  UA "ward44-model/1.0 (research)" REQUIRED (406 without); backoff 15/60/240s on 502/429.
  Proven query patterns from stage-7c (bus stops, rail) — extend, don't reinvent.
- Ward 44 bbox: (41.92,-87.67,41.97,-87.63). Ward polygon: verified/stage-1/M4.
- Parcel universe (attributes, PIN-keyed): verified/stage-5/R5-parcel-universe.csv,
  18,003 W44 rows, from pabr-t5kh, columns include property_class + assessed value cols
  (see deliverables/S5-census.md for exact column list — read it).
- Bike routes: verified/stage-5/R4; transit: tables/w44_transit_points.csv (in_ward flag).
- Python with geopandas available at ~/miniconda/bin/python.

## TARGETS (the only open questions — probe these)
T1. PARCEL POLYGON dataset on datacatalog.cookcountyil.gov: find the polygons layer
    (catalog query "parcels"). Verify: polygon or multipolygon geometry (not just
    centroid), PIN-keyed (which field matches R5's PIN format), extractability of
    ~18-21k features via $where/within_box on the ward bbox (record method +
    response size estimate from a bounded probe). Candidate names to check first:
    "Parcels", "Parcel Boundaries", gis taxonomy entries. Report exact resource id.
T2. POLLING PLACES on data.cityofchicago.org: catalog query "polling place" /
    "polling locations". Record id, schema (address/ward/precinct fields), and the
    election vintage it represents (check metadata description + date fields).
    Also check "Early Voting" sites as a separate dataset if present.
T3. CIVIC ANCHOR datasets, one query each, record ids only (verify with one $limit=2
    probe each): CPS schools (query "schools" or "Chicago Public Schools Locations"),
    parks (query "parks" — Chicago Park District boundaries), libraries (query
    "libraries"). For OSM civic POIs (place_of_worship, community_centre, and
    highway=traffic_signals) verify ONE Overpass probe per tag inside the ward bbox
    (counts suffice, no bulk download).

## Prototype precincts (for render planning, not your task — for the census notes)
44003 (A), 44017 (B), 44019 (E), 44002 (F).

## Deliverable
deliverables/S8-scout.md — T1-T3 with CONFIRMED/GAP + probe evidence; a short
"render architecture" section (static PNG + folium HTML recommendation; note whether
parcel polygons for all 21 precincts are fetchable in ONE bounded request or need
per-precinct requests). Close: last line `S8-SCOUT-OK`. Max ~35 turns. No cleanup.
