# T1 source probe — CTA rail geometry (byte-stable; written before bulk)

Charge: CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1 (sha256 025c33ba81835b70da24903e907af0084e72f822f9264db846338eeaa7f0919f; sha16 pin 025c33ba81835b70 verified FIRST ACTION).
Stage: `attribution/captures/transit-v1/`. Written 2026-11-27. STATUS: PROBE-COMPLETE; bulk capture has not started at the time of this write.

## Host of record (FETCH LAW)
- ONLY host fetched: `data.cityofchicago.org` (City of Chicago Data Portal). No CTA developer-static host used; GTFS fallback NOT invoked.
- No geocoder, no other portal/mirror, no Wikipedia/OSM host, no file-host asset. Line identity comes from the pinned CTA tabular/geo datasets themselves, never from an unpinned external dependency.
- All fetch events are logged to `chunk-log.csv` (one row per fetch); discovery + 6 probe fetches precede this receipt.

## Datasets resolved
| role | dataset id | resource URL (all on host of record) | published format | full source count (pinned) | vintage |
|---|---|---|---|---|---|
| rail lines (Brown-Line labeling + nearest-Brown roster) | `xbyr-jnvx` | `https://data.cityofchicago.org/resource/xbyr-jnvx.json` | Socrata GeoJSON resource API; native published artifact = CTA - 'L' (Rail) Lines - Shapefile | 153 multiline features | 2024-07-23 (dataUpdatedAt) |
| rail station points | `3tzw-cg4m` | `https://data.cityofchicago.org/resource/3tzw-cg4m.json` | Socrata GeoJSON resource API; native published artifact = CTA - 'L' (Rail) Stations shapefile | 145 point features | 2024-08-16 (dataUpdatedAt) |

- Shapefile wording of the charge is honored as dataset provenance: the portal publishes these as the CTA 'L' lines/stations shapefile layers; this seat consumes the authoritative GeoJSON representation of the SAME pinned dataset ids via the Socrata resource API. No file-host asset and no geocoder is introduced. Recorded as a declared interpretation, not a substitution.
- Lines dataset is REQUIRED and is being captured: a station-points-only route is NOT-DONE-SOURCE for the Brown-Line deliverables.

## License / attribution line (verbatim from `/api/views/<id>.json`)
- `xbyr-jnvx`: license name "See Terms of Use"; attribution "City of Chicago"; customMetadata Data Owner "Chicago Transit Authority"; provenance OFFICIAL (from catalog metadata).
- `3tzw-cg4m`: license name "See Terms of Use"; attribution "City of Chicago"; customMetadata Data Owner "Chicago Transit Authority"; provenance OFFICIAL (from catalog metadata).

## Join field verified on a sample (5-row sample per dataset)
- Stations `3tzw-cg4m`: columns `the_geom` (point), `station_id` (STATION_ID, number), `longname` (LONGNAME, text), `lines` (LINES, text), `address`, `ada`, `pknrd`, `point_x`, `point_y`, `legend`. Join key = `station_id` / `longname`. Sample check: `station_id=970, longname='Cicero-Congress', lines='Blue Line (Congress)'`; `station_id=1700, longname='Washington/Wabash', lines='Brown, Orange, Pink,  Purple (Express), Green'`. Route attribution IS present in the source `lines` / `legend` fields (contrast the on-disk OSM payload whose `lines_served` is blank on all 442 rows).
- Lines `xbyr-jnvx`: columns `the_geom` (multiline), `lines` (LINES, text), `description`, `type`, `legend`, `shape_len`. Sample check: `lines='Brown, Orange, Pink, Purple (Express)', description='Tower 12 to Library', legend='ML'`; `lines='Brown, Purple', description='Subway Portal B to Sedgwick', legend='BR'`. Brown Line is labeled directly by `lines` containing `Brown`.
- Station names are matched to the charge roster by `longname` (exact, case-preserved); OSM/T2 reuse names are reconciled by name, with the source `station_id` carried as the authoritative id. No name is silently coerced (R-B3: facts only).

## Downloaded-source sha256 (probe bytes; all saved under `probe/`)
| saved sample | bytes | sha256 |
|---|---|---|
| `probe/stations-view.json` | 23591 | dd861619ed4dd5fd8c3cdd4799d11015cd6bc9f663a9a7f7751a4433867c8b6c |
| `probe/lines-view.json` | 10578 | 1e19fd3dc833a39c5f820c6036c4a7b81a4ea1396a3b3419db3826c730a2519e |
| `probe/stations-sample.json` | 2114 | ef5896d92506ec30a70906705bddbb9ec4f5af1f2d0706da433c7d89de7bc70a |
| `probe/lines-sample.json` | 7900 | c4c07a411f8b89c5d6111b1fca88e858cef88c2eaccbacc61518bfe6824c44ad |
| `probe/stations-count.json` | 20 | cdddc4293a2e9fe183e3a3bae6712e7d7f9699109ba84b4d67f975db3398aa10 |
| `probe/lines-count.json` | 20 | bf10dccb3a246243d8e6b23fa6bf50f9d80b8007ebe4e7978ff4e6069ef44e43 |
| discovery catalog (saved webfetch text conversion, tool-output) | 4435024 | eca5859399a7cac18659c8b25a978b52f16565cef3a509f68d0517ec80b66c40 |

Bulk source files are saved under `bulk/` after this receipt is byte-stable; their sha256 is recorded one-per-fetch in `chunk-log.csv` and summarized in the close. Nothing in this receipt is edited after write (byte-stability falsifier).

## Station → route roster declared explicitly (T1-A2 roster, pinned)
In-ward four (charge panel ruling):
- Addison = Red (in-ward Red-Line Addison, `longname` 'Addison')
- Belmont = Red / Brown / Purple
- Southport = Brown
- Wellington = Brown

Extended to the search radius R (outside-ward, from OSM/T2 reuse names, to be re-attributed from the CTA source `lines` field):
- Diversey = Brown / Purple (7 m outside the ward boundary; MUST surface in the radius set)
- Sheridan = Red / Brown / Purple
- Fullerton = Red / Brown / Purple
- Wilson = Red / Brown / Purple
- Lawrence = Red / Brown / Purple

Coverage facts to reconcile against the 145-row CTA source during the build (never silently omitted from the nearest-Brown computation):
- Paulina (Brown) — ABSENT from the OSM/T2 payload (S7c census); presence in the CTA source must be checked and recorded.
- Brown-Line Addison — DISTINCT from the in-ward Red-Line Addison; absent from the OSM/T2 payload; presence in the CTA source must be checked and recorded. The in-ward 'Addison' remains Red-only.
- The declared roster governs station identity/extent; the source `lines` field is used to verify line membership and to surface any additional Brown-Line stations within R. No roster entry is dropped for want of an OSM row.

## Radius rule and conservation basis
- Search set R = 3,000 m from ANY ward parcel (5,230 P1 polygons / 5,137 PIN10), measured in EPSG:6454 metres. A rectangular bbox is NOT the search set. The radius set must surface Diversey (7 m outside M4).
- Source universe pinned here: 145 station points, 153 line features (full counts from `$select=count(1)`). The within-R station count is computed deterministically from this pinned 145-row universe by the radius rule during the build and reported in the close; it is not guessed here. Every nearest-station answer must name a station from that computed within-R set.
- Ward boundary: `verified/stage-1/M4-ward44-boundary.geojson` sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56 (verified).
- PIN universe: `raw/stage-8/P1-parcels-2021-ward.geojson` sha256 ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74 (5,230 polygons / 5,137 PIN10; representative interior point per PIN).
- Axis universe: `attribution/analysis/n2-corridor/n2-corridor-axis.csv` sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79 (5,133 PIN; leading `#` comment skipped).

## Defects carried into outputs
Straight-line not network distance (header of every output); station-vs-entrances layer choice pinned here (stations, not entrances) and not switched after census; current-system vintage only (pre-2009 Brown Line expansion named OPEN); PIN point = P1 representative point, 10 ADDR-UNKNOWN pins flagged not dropped; line identity is a declared roster verified against source `lines`, not an OSM attribute; radius edge effect surfacing Diversey reported.
