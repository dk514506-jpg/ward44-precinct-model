# S7c CENSUS — OSM transit points overlay

Manifest: `manifests/stage-7c-manifest.md` (locked 2026-11-23; sha256
`596b280e0128784a52f73b398df5cd5450d7e55c09b43104597fa54321193928`).
Run date: 2026-11-23. Network: Overpass only, two endpoints permitted by the manifest
(`overpass-api.de` primary; `overpass.kumi.systems` mirror). No other network.
This census is append-only; the close marker `S7C-OK` is the last line.

## Status board

| item | file | status |
|---|---|---|
| T1 bus stops | `raw/stage-7c/T1-bus-stops.json` | **DONE** — 433 elements; sha256 `9df45bf7b8b1fddb72ece79d43d36ed45d6347c69913162a8365a13e0937abcf` |
| T2 rail stations | `raw/stage-7c/T2-rail-stations.json` | **DONE** — 9 elements; sha256 `f7786ee7e9d0dbde8e7a2c21588046f7a3d7a42c52ab518a60c03366b106babe` |
| transit table | `tables/w44_transit_points.csv` | **DONE** — 442 rows; sha256 `9232082a64470c42acef695e13eab10a66ee315bf6da028e753d384437de0af3` |
| transit map | `maps/f5f_transit_points.png` | **DONE** — PIL-verified; sha256 `df09e5754bc23520abf2391c2d7f231040b85241c3c66b7a301b244d669f85ba` |
| census | `deliverables/S7c-census.md` | THIS FILE — close marker `S7C-OK` |

## Queries (verbatim from manifest)

T1 — bus stops:
```
[out:json][timeout:60];node["highway"="bus_stop"](41.92,-87.67,41.97,-87.63);out body;
```

T2 — rail stations (manifest `(...)` placeholder expanded to the same bbox):
```
[out:json][timeout:60];(node["railway"="station"](41.92,-87.67,41.97,-87.63);
node["railway"="halt"](41.92,-87.67,41.97,-87.63);way["railway"="station"](41.92,-87.67,41.97,-87.63););out center;
```

Endpoints: `https://overpass-api.de/api/interpreter` (primary),
`https://overpass.kumi.systems/api/interpreter` (mirror). UA `ward44-model/1.0 (research)`.
Backoff on 502/429: 15s, 60s, 240s; then mirror; then GAP. Requests were `POST` with
`data@queryfile` (`--data-urlencode`), `--max-time 90`, one item at a time (no parallel
hammering). Every attempt is logged to `logs/S7c.log`.

Bbox containment check: W44 M4 bounds lat 41.93252–41.95445, lon −87.66653–−87.63042;
the fixed query bbox (41.92, −87.67, 41.97, −87.63) fully contains the ward, so no
in-ward point is lost to bbox clipping.

## Retry trail

| tag | endpoint | UTC | HTTP | action |
|---|---|---|---|---|
| T1 | primary | 17:33:23 | — | POST attempt |
| T1 | primary | 17:34:07 | **200** | success, 213,344 bytes |
| T2 | primary | 17:34:10 | — | POST attempt |
| T2 | primary | 17:34:11 | **502** | capacity 502; backoff 15s |
| T2 | primary | 17:34:26 | **502** | capacity 502; backoff 60s |
| T2 | primary | 17:35:26 | **502** | capacity 502; backoff 240s |
| T2 | primary | 17:40:01 | **200** | success on 4th attempt, 7,005 bytes |

Notes: T1 succeeded on the first attempt. T2 hit the documented 502 storm — three
consecutive HTTP 502 responses whose body read "This Overpass API server is currently at
capacity … Retry your request using exponential backoff." The manifest ladder (15s, 60s,
240s) was honored exactly; the mirror was not needed because the fourth primary attempt
returned 200. No retries were improvised beyond the ladder.

## Method

1. **Retrieval.** Two Overpass `interpreter` POSTs (T1, T2 above), UA
   `ward44-model/1.0 (research)`, saved byte-for-byte to `raw/stage-7c/`. Only the two
   manifest endpoints were contacted.
2. **Parsing.** `json` → `elements`. T1: 433 `node` elements. T2: 9 `node` elements,
   0 `way` elements (the `way["railway"="station"]` branch returned nothing in this bbox;
   all 9 are `public_transport=station`, `railway=station`, `station=subway`, i.e. CTA 'L').
   Coordinates are node `lat`/`lon`; the script also accepts `center` for way elements
   (none present).
3. **Point-in-polygon.** `M4-ward44-boundary.geojson` (1 feature, `Polygon`) unioned via
   shapely; each point tested with `polygon.contains(Point(lon, lat))`. `in_ward` is the
   strict containment result and is carried as a boolean column; **all** elements in the
   bbox are retained in the CSV with their `in_ward` flag (filter reported, not silently
   dropped).
4. **Columns.** `osm_id, type(bus/rail), name, lines_served, lat, lon, in_ward`.
   `lines_served` is populated from `route_ref`/`line` tags where present; neither tag
   exists on any returned element, so the column is blank for all rows (declared below).
5. **Render.** `maps/f5f_transit_points.png` follows `maps/render_map.py` conventions:
   same `ROOT`/`GEOM` dict, M2 (2025) precinct outlines for ward 44 as the base, heavy M4
   ward outline, equal aspect, `dpi=150`, Agg backend, bounds from M4. Bus stops are one
   marker class (blue circles, n=114 in-ward); rail stations a distinct marker (red
   squares, n=4 in-ward) labeled with station name. Bus stops are unlabeled by design —
   114 labels would be illegible; rail labels are all legible.
6. **Verification.** PNG opened and `Image.verify()`-passed (PNG, 1327×870, RGBA); a
   visual inspection confirmed ward outline, precinct lines, four labeled rail stations,
   and the bus-stop field.

## Counts

| layer | pre-filter (bbox) | in-ward (point-in-polygon) | outside |
|---|---|---|---|
| bus stops | 433 | **114** | 319 |
| rail stations | 9 | **4** | 5 |
| **total rows in CSV** | **442** | **118** | 324 |

CSV row count: **442** (all bbox elements retained; 118 `in_ward=True`). No rows were
dropped between bbox and table; the ward filter is expressed as the `in_ward` column and
reported here.

## Rail sanity vs expectation

In-ward rail stations (4), named: **Addison** (Red), **Belmont** (Red/Brown/Purple),
**Southport** (Brown), **Wellington** (Brown). All are `station=subway` CTA 'L' nodes.

"In/near ward" (≤200 m of the M4 boundary): **6** — the four above plus
**Sheridan** (132 m outside, north edge) and **Diversey** (7 m outside, south edge).
This matches the manifest expectation of "~6 rail nodes in/near ward."

The fixed bbox returned 9 rail nodes total; the other 3 are Fullerton (829 m out),
Wilson (1,148 m out), Lawrence (1,656 m out). Declared discrepancies vs the manifest's
expectation list, not backfilled:
- **Sheridan** appears in the payload but is 132 m outside the M4 polygon; it is
  `in_ward=False` and shown as near-ward in this note, not in the map's in-ward set.
- **Paulina** (Brown) is absent from the T2 payload (no element named Paulina).
- A **second Addison** node (the Brown Line station) is absent; only one `Addison` node
  was returned. No separate Brown-Line Addison element appeared.
- No **Metra** station is tagged within the bbox; all returned rail is CTA.

## Deviations / declarations

1. **`lines_served` is blank for all rows.** No returned bus or rail element carries
   `route_ref`, `line`, or `lines` tags. Line identity is not invented; the column is
   present but empty by manifest design ("if tagged"). Station/stop names are retained.
2. **T2 502 storm.** Three consecutive 502s were absorbed by the manifest backoff ladder;
   the fourth primary attempt succeeded. Recorded above; mirror not used. This is a
   retry trail, not a GAP — data was retrieved.
3. **T2 way branch empty.** `way["railway"="station"]` returned 0 elements; the 9 nodes
   are sufficient for the expected CTA 'L' stations. No synthetic geometry added.
4. **Bbox vs ward.** The fixed bbox extends beyond the ward; 324 of 442 elements are
   outside. They are retained flagged `in_ward=False` so the filter is auditable.
5. **Map labeling.** Only rail stations are labeled; bus-stop labels are omitted for
   legibility (114 in-ward points). This is a rendering choice, not a data loss.

## Hashes

```
596b280e0128784a52f73b398df5cd5450d7e55c09b43104597fa54321193928  manifests/stage-7c-manifest.md
9df45bf7b8b1fddb72ece79d43d36ed45d6347c69913162a8365a13e0937abcf  raw/stage-7c/T1-bus-stops.json
f7786ee7e9d0dbde8e7a2c21588046f7a3d7a42c52ab518a60c03366b106babe  raw/stage-7c/T2-rail-stations.json
9232082a64470c42acef695e13eab10a66ee315bf6da028e753d384437de0af3  tables/w44_transit_points.csv
df09e5754bc23520abf2391c2d7f231040b85241c3c66b7a301b244d669f85ba  maps/f5f_transit_points.png
```

## Census close

S7C-OK
