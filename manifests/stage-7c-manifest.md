# STAGE 7c MANIFEST — OSM transit points overlay (locked 2026-11-23)
# Endpoint verified by orchestrator 2026-11-23: overpass-api.de responds with proper
# User-Agent (406 without one); capacity-502s possible -> backoff mandatory.

T1  BUS STOPS — Overpass JSON
    POST https://overpass-api.de/api/interpreter (fallback mirror: https://overpass.kumi.systems/api/interpreter)
    UA: ward44-model/1.0 (research)
    query: [out:json][timeout:60];node["highway"="bus_stop"](41.92,-87.67,41.97,-87.63);out body;
    backoff: on 502/429 retry at 15s, 60s, 240s; then mirror; then GAP.
T2  RAIL STATIONS — same endpoint/UA/backoff
    query: [out:json][timeout:60];(node["railway"="station"](41.92,-87.67,41.97,-87.63);
    node["railway"="halt"](...);way["railway"="station"](...););out center;
    expect: CTA Red Line (Belmont, Addison, Sheridan) + Brown Line west edge
    (Addison, Southport, Paulina) + Metra if tagged.

## Processing (seat)
- Filter to inside M4 ward polygon (point-in-polygon, ~/miniconda geopandas);
  report counts before/after filter.
- Output tables/w44_transit_points.csv:
  osm_id, type(bus/rail), name, lines served (if tagged), lat, lon, in_ward
- Render maps/f5f_transit_points.png: ward precinct outline (from render_map.py
  base) + bus stops (one marker class) + rail stations (distinct marker), labeled
  with name where legible. Use existing maps/render_map.py conventions.

## Acceptance
- csv row count reported with pre/post ward filter counts
- rail stations named and count sanity vs expectation (~6 rail nodes in/near ward)
- PNG PIL-verified; render script unchanged in convention
- deliverables/S7c-census.md: queries verbatim, retry trail, sha256s; close `S7C-OK`
