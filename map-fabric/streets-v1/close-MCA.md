# Close — Seat MCA — streets-v1 (Ward 44)

Status: COMPLETE (marker appended last)

## Gate A — charge pin
- Charge file: map-fabric/CHARGE-MAP-WARD-FABRIC-v1.md
- Charge sha256 (computed at first action; QA-era header pin = PENDING, recorded verbatim):
  `ec5270f0f04b106866ca99799abf220086e1913b73ece57f9d898996086822b5`
- Gate A result: PASS (pin PENDING → computed sha recorded verbatim, no mismatch).

## Lane / billing (verbatim)
- opencode lane via OpenRouter, model tencent/hy4-flash (principal-named 2026-11-29; live-resolved; DB model field is billing truth).

## Bounding box (verbatim, derived from n4 parcel geojson extents, padded ~150 m)
- Source: attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson (5,230 MultiPolygon features).
- Raw extents (W,S,E,N): west=-87.66640411835834, south=41.93264508850271, east=-87.63047153009067, north=41.95469576225458.
- Pad ~150 m: 0.0013497462477054314 deg latitude, 0.0018115925952069524 deg longitude at center latitude 41.94367042537864.
- BBOX (W,S,E,N) verbatim: west=-87.668216, south=41.931295, east=-87.628660, north=41.956046.
- BBOX clause (verbatim from charge): "every returned geometry must intersect or lie within ~200m of the bbox; count and report any out-of-bbox rows; do NOT trim silently."

## Dataset / provenance
- Source tier: S1 — Chicago Data Portal (data.cityofchicago.org), Transportation / Street Centerlines.
- Dataset id used: `pr57-gg9e` (view name "transportation"; category "Transportation"; tags gis/kml/shapefiles/transportation/map_layer/streets).
- Why this id: the commonly cited primary id `t2k5-nwkv` returned HTTP 404 (retired/unavailable). `pr57-gg9e` returned HTTP 200, is active, and its description ("Street center lines in Chicago...") and column set (the_geom, trans_id, street_nam, street_typ, class, oneway_dir, length, shape_len, ...) match the Street Centerlines dataset. No other source consulted.
- Dataset page: https://data.cityofchicago.org/d/pr57-gg9e
- SODA download URL used (exact): https://data.cityofchicago.org/resource/pr57-gg9e.geojson?$where=intersects(the_geom,'POLYGON((-87.668216 41.931295,-87.628660 41.931295,-87.628660 41.956046,-87.668216 41.956046,-87.668216 41.931295))')&$limit=100000&$order=objectid
- Metadata pins: attribution "City of Chicago"; provenance "official"; rowsUpdatedAt 1623448549; viewLastModified 1712775979; dataset total rows 56,338; bbox-filtered count 767.
- Only approved network action performed: the S1 capture above (plus direct metadata/row-count queries on the same dataset host). No model APIs, no search endpoints, no other network activity.

## License field (verbatim)
- Socrata view metadata `license` field (verbatim): `null` (not populated on the view).
- `rights` (verbatim): `["read"]`
- `attribution` (verbatim): "City of Chicago"; `attributionLink`: "http://www.cityofchicago.org"; `provenance`: "official".
- Note: no explicit license string is published in the view metadata; the fields above are recorded verbatim rather than inferred.

## Counts
- Dataset total rows: 56,338. Rows matching the padded bbox query: 767.
- Raw download: 767 rows / 767 geometries, all MultiLineString.
- Normalised streets.geojson: 767 features / 767 geometries, all MultiLineString.
- Out-of-bbox rows: 0 (see Validation).

## S1 vs S2 usage record
- S1 (Chicago Data Portal, pr57-gg9e) used exclusively.
- S2 (Cook County GIS) NOT used: S1 coverage of the ward bbox is complete — all 767 returned geometries intersect the padded bbox, 0 out-of-bbox rows, no coverage gap detected. Fallback not triggered.

## Raw download sha256
- File: streets-v1/raw-street-centerlines-pr57-gg9e.geojson
- sha256: `a01fd26d03061d90af18be8733e9079df4460f073f52d44f5ea015105e78a5c3`
- Provenance note: an earlier unbounded 1000-row sample of the same dataset (sha256 914dda2944c861cdf63de42a0b2cf43192af9c3f9c98b52429a2e7f6eaadb3b1, rows near lat 41.78) did not cover the ward bbox and was replaced by the bbox-filtered capture recorded here.

## Normalised output
- File: streets-v1/streets.geojson
- sha256: `6d054f9f93c43f3dc02aaa2c681cc7eb602edd9f470b360dd84cdf884d0ad57b`
- CRS string in file (verbatim): `EPSG:4326 (WGS84 lon/lat; OGC:CRS84 axis order)`; GeoJSON `crs` member name: `urn:ogc:def:crs:OGC:1.3:CRS84`.
- Geometry/attributes preserved; no features trimmed or dropped (767 in → 767 out).

## Validation
- Method: shapely geometry vs padded bbox polygon; distance measured after transform to EPSG:32616 (metres); threshold ~200 m.
- Rows intersecting the bbox: 767 / 767.
- Rows within ~200 m of the bbox: 767 / 767.
- Out-of-bbox rows: 0. Maximum distance to bbox: 0.0 m.
- Geometry coordinate extents of returned features (W,S,E,N): -87.66904886038212, 41.92873082501303, -87.63188434926427, 41.957910421791226. Individual segments extend past the bbox because they cross it; they intersect the bbox, are retained, and are not trimmed.
- All coordinates are valid WGS84 lon/lat; no CRS drift.

## Metering
- Session title: SEAT-MCA-or; session id: ses_dda9affa7ffelCgsvyUsfwvToO (current close).
- usage.costUsd (opencode DB `session.cost`, the billing-truth field; no literal `usage.costUsd` column exists): 0.0053711769999999995
- Tokens at close time: input 45449, output 7333, reasoning 9806, cache_read 914955, cache_write 0.
- DB model field (verbatim): {"id": "tencent/hy4-flash", "providerID": "openrouter", "variant": "default"}
- Another session with the same title SEAT-MCA-or (prior attempt, not billed to this close): ses_dda9cc7aeffeJjEDm6AjJG47rz, cost 0.0027095785.
- DB path: ~/.local/share/opencode/opencode.db.

## Completion marker
DONE-MCA
