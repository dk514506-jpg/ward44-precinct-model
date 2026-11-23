# STAGE 8 MANIFEST — prototype precinct-detail maps (locked 2026-11-23)
# Polling overlay: RULED OUT for now (principal 2026-11-23, no current public layer;
# declared gap with named unblock: campaign-supplied list or FOIA).

## Retrieval items (fetch once, spatial-clip to M4 locally)
P1  PARCEL POLYGONS  GeoJSON  77tz-riq7 (2021 parcel layer)
    https://datacatalog.cookcountyil.gov/resource/77tz-riq7.geojson?$select=pin10,pinu,parceltype,the_geom&$where=within_box(the_geom,41.97,-87.67,41.92,-87.63)&$limit=20000
    expect ~16,923 features, ~7.3MB; clip to M4 -> ~5,230 in-ward
P2  OSM STREET NETWORK  Overpass JSON  (UA + backoff per stage-7c conventions)
    way[highway~"^(residential|primary|secondary|tertiary|living_street|service|pedestrian|unclassified)$"](41.92,-87.67,41.97,-87.63); out geom;
    expect several hundred ways in-ward
P3  OSM SIGNALS + CROSSINGS  same session
    node[highway=traffic_signals](bbox); node[highway=crossing](bbox); out;
    expect ~167 signals (scout-verified)
P4  CPS SCHOOLS  CSV  pb6d-zzuh (SY2526): $where=within_box(the_geom,...) -> 17
P5  LIBRARIES  CSV  x8fc-8rcq: bbox -> 3 (clip to M4)
P6  PARKS  ArcGIS FeatureServer layer 2 (CPD_Boundaries): bbox envelope query -> 30
    https://services.arcgis.com/F7DSX1DSNSiWmOqh/arcgis/rest/services/CPD_Boundaries/FeatureServer/2/query?geometry=-87.67,41.92,-87.63,41.97&geometryType=esriGeometryEnvelope&inSR=4326&outFields=label&f=geojson
P7  OSM WORSHIP + COMMUNITY CENTRES  same Overpass session
    (amenity=place_of_worship ~50; amenity=community_centre ~9; out center)

## Join rules (from scout, binding)
- Aggregate R5 attributes to pin10 (sum assessed values? NO — for base parcels use
  the parcel's own class/value from R5's pin10-level rollup; condo units aggregate:
  unit count + summed assessed value per building; document the aggregation).
- never trust chicagoward; spatial clip only. Parcels=2021 vintage label; parks=2016.

## Prototype renders (4 precincts: 44003 A, 44017 B, 44019 E, 44002 F)
- STATIC PNG per precinct (~150dpi): precinct boundary; parcel polygons filled by
  building class (R5 property_class rollup, legend included), assessed-value-per-lot
  as a second panel OR graduated border — BOTH encodings in the prototype round;
  streets as centerlines (class-weighted line width); signals/crossings points;
  schools/libraries/parks/worship/community_centre anchors (distinct markers, labeled);
  transit overlay (f5f convention); title + vintage footnote.
- INTERACTIVE: maps/prototype_interactive.html — folium, ward-wide but zoomable,
  with layer toggles (parcels / streets / anchors / transit), precinct-boundary
  click highlighting the 4 prototypes; parcel popups: PIN10, class, assessed value.
- deliverables/S8-census.md: per-item URL/sha/count, join stats, method, shas of outputs.
- Close: last line `S8-OK`. Max ~90 turns (fetches + 8 statics + html). No cleanup.
