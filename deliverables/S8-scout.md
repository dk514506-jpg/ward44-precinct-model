# S8 SCOUT — read-only probe receipt (T1–T3)

Stage 8, deliverable `deliverables/S8-scout.md`. Method: Socrata catalog/SODA
(`api.us.socrata.com`, `datacatalog.cookcountyil.gov`, `data.cityofchicago.org`),
ArcGIS REST (parks fallback), Overpass (`overpass-api.de`). UA
`ward44-model/1.0 (research)`. No bulk downloads; every figure below is a bounded
probe. Pinned facts (M4, R5, S5, transit) cited, not re-derived.

Verdicts: **T1 CONFIRMED (with vintage caveats)** · **T2 GAP** · **T3 CONFIRMED
(parks via ArcGIS fallback; CPS/libraries via Socrata)**.

---

## T1 — Parcel polygons — CONFIRMED

**Resource:** `77tz-riq7` — *ccgisdata - Parcel 2021*, type `dataset`,
`rowsUpdatedAt` 2022-02-28 (`1646078891`), **1,429,690 rows** countywide.

**Geometry:** all in-ward features **`MultiPolygon`**, EPSG:4326 GeoJSON
(`.geojson` endpoint). Confirmed on the 5,880-feature ward-44 probe — no centroids,
no null geometries.

**PIN key:** the layer carries **component fields**, not a 14-digit string:
`pin10` (10-digit base PIN), `pina` (2), `pinb` (3), `pinp` (3), `pinu` (4-digit
unit). Reconstruct the R5 key as **`pin10 + pinu.zfill(4)`** — verified against R5:
`pin10='1420104001'`, `pinu='0'` → `14201040010000`, which is R5's first row. There
is also a text `chicagoward` field (see caveat).

**Extraction (bounded probes):**

| probe | method | result |
|---|---|---|
| `chicagoward='44'` | `$where` | **5,880 polygons**, 5,780 distinct `pin10` |
| ward bbox `(41.97,-87.67,41.92,-87.63)` | `within_box(the_geom,…)` | **16,923 polygons** (bbox ⊃ ward) |
| spatial clip (centroid in M4) | local geopandas on bbox pull | **5,230 polygons**, 5,137 distinct `pin10`/`pin14`, **all 21 precincts** |

**Response size / one-request test:**
- ward-44 attribute fetch, trimmed `$select=pin10,pinu,parceltype,the_geom`,
  `$limit=6000`: **5,880 feats, 2,370,707 bytes (2.26 MB), 1.9 s**, HTTP 200.
- full bbox fetch, same trim, `$limit=50000`: **16,923 feats, 7,281,356 bytes
  (7.28 MB), 11.1 s**, HTTP 200.
- untrimmed single-feature ~915 B → untrimmed bbox ≈ 14.8 MB; the trimmed projection
  is the sane fetch.

All well under Socrata's 50,000-row ceiling → **the whole ward/bbox comes back in ONE
bounded request; no per-precinct requests needed.** (`$select` trim is the lever;
`pin10,pinu,parceltype,the_geom` keeps it ~7 MB.)

**Join reality (important for render):**
- R5 is **condo-unit level**: 18,003 rows but only **5,114 distinct `pin10`**;
  13,962 rows have `pinu != 0000`.
- Polygon layer is **base-parcel level** in practice (5,137 distinct pin14 in-ward;
  only ~150 features carry a non-zero `pinu`).
- Base-PIN10 overlap: **5,033 of 5,114 R5 `pin10` matched (98.4%)**; 81 R5 base
  parcels have no 2021 polygon. 747 polygons tagged `chicagoward='44'` are not in R5
  (2021 ward geography + tax-exempt/no-PIN parcels).
- **Rule for Stage 8:** aggregate R5 `$select` to `pin10` before joining (or render
  R5 summed by PIN10). A unit-level join loses ~77% of R5 rows.

**Caveats (declared):**
1. **Vintage:** this is the *2021* parcel layer — the newest polygon layer on the
   portal. Searches for "Parcel 2022/2023/2024" and `ccgisdata parcel` return only
   ≤2021 (2020 `2yvh-uwrw`, 2019 `c5mi-ck9v`, …). No 2022+ polygons exist.
2. **`chicagoward` is 2021-vintage ward geography (pre-2022 remap)** → CHARTER rule 3
   applies. Do **not** trust `chicagoward` for current ward membership; fetch the bbox
   and **spatially clip to M4** (done above: 5,230 in-ward). `chicagoward='44'`
   alone is a 2021-era filter.
3. R5 (`pabr-t5kh`, 2026 `year`, `ward_chicago_data_year=2023`) and these 2021
   polygons are different vintages; PIN10 is the stable bridge, ~98% coverage.

---

## T2 — Polling places — GAP

**`data.cityofchicago.org`: no polling-place dataset exists.** Search trail (catalog
`q=`): `"polling place"` → 6 results, all *Ward Precinct boundary* maps/datasets
(`ruvz-nczq`, `6piy-vbxa`, `i8fv-xe4b`, `nvke-umup`, `tt8i-6jyx`, `2d4k-r48m`);
`"polling locations"` → 1 (a boundary layer); `"early voting"` → **0**;
`"polling"` → 6 (all boundaries); `"vote"` → 9 (all CPS LSC voting districts);
`"ballot drop"` → 0; `"Polling Places"` → 6 (all boundaries). No point/address
polling-place layer on the Chicago portal.

**Only polling-place datasets on Socrata are Cook County, and they are
suburban-only (not City of Chicago):**

| id | name | rows | schema |
|---|---|---:|---|
| `w4sq-4597` | Polling Place Locations — 2016 Nov 8 Presidential General | 1,599 | `location_name, accessible, precinct, address, township, precinct_number, location_1` |
| `r52m-fyu3` | Polling Place Locations — 2016 Mar 15 Presidential Primary | — | same family |
| `3qf7-xrf4` | Cook County Clerk — Polling Places — 2014 Nov 4 Gubernatorial | — | same family |
| `3jp5-q965` | Early Voting Locations — 2016 Nov 8 Presidential General | — | `location, hours_weekday/saturday/sunday, address, city, state, zip, location_1` |
| `mzmn-fvgv` | Early Voting & Grace Period — 2014 Nov 4 Gubernatorial | — | early-voting family |

- Provisional schema probe (`w4sq-4597`, `$limit=2`): keys as listed, `location_1`
  is a point (lat/lon + human_address). First row township `POSEN` — confirms
  **suburban Cook**, not the city. Description: *"Polling Place locations in
  suburban Cook County…"*. `precinct` there is a township-precinct code (e.g.
  `7200045`), not a Chicago ward-precinct.
- **Vintage: 2016 (and 2014).** All legacy; charter rule 3 applies. Not usable as
  current City polling places.

**Authoritative city source is not Socrata:** Chicago Board of Elections
(`chicagoelections.gov`) publishes polling/early-voting locations; probe returned
**HTTP 403** to our UA (blocked/robots), so it is **not** a Socrata manifest item.
→ Declared GAP: no current City-of-Chicago polling-place layer on either portal.
A Stage-8 polling overlay needs a CBEC page scrape/Flyers or FOIA, outside Socrata.

---

## T3 — Civic anchors — CONFIRMED

One `$limit=2` probe per Socrata layer; counts are inside the ward bbox
`(41.97,-87.67,41.92,-87.63)`.

### CPS schools — CONFIRMED

- **Current:** `pb6d-zzuh` — *Chicago Public Schools - School Locations SY2526*
  (updated 2025-09-29). Socrata **Point**; fields `grade_cat, school_id, long,
  short_name, address, lat`. **17 in bbox** (`within_box(the_geom,…)`).
- Older vintages also live: `mv87-m4mi` SY2324, `p83k-txqt` SY2021 (this one is the
  one S5-adjacent notes may remember; SY2526 supersedes it). Use `pb6d-zzuh`.
- Sample in-ward: Agassiz, Alcott, Blaine, Burley, Courtenay, Disney, Greeley,
  Hawthorne, Inter-American, Lake View HS, Lincoln, Mayer, Nettelhorst, Prescott,
  Uplift HS, YCCS-Truman, +1.

### Libraries — CONFIRMED

- `x8fc-8rcq` — *Libraries - Locations, Contact Information, and Usual Hours of
  Operation* (updated 2026-09-17). Socrata **Point** (`location`); fields
  `branch_, address, city, state, zip, phone, website, service_hours, location`.
- **3 in bbox**: Lincoln Park (1150 W. Fullerton), Merlo (644 W. Belmont),
  Uptown (929 W. Buena). (Bbox count; spatial clip to M4 would drop edge branches.)

### Parks — CONFIRMED via ArcGIS fallback (Socrata layer is a dead map)

- **Socrata `ej32-qgdr` — *Parks - Chicago Park District Park Boundaries (current)*
  is `assetType=map`, NOT a queryable dataset.** `.geojson` returns features with
  `geometry:null, properties:{}`; `rows.json` empty; columns `[]`; the same holds for
  `5yyk-qt9y` (Facilities) and `2eaw-bdhe` (deprecated). → **GAP on Socrata.**
- **Fallback (queryable):** ArcGIS FeatureServer
  `https://services.arcgis.com/F7DSX1DSNSiWmOqh/arcgis/rest/services/CPD_Boundaries/FeatureServer`,
  **layer `2` (`CPD Boundaries`, `esriGeometryPolygon`)**, vintage *"as of November 4,
  2016"*. Count in ward bbox (envelope `-87.67,41.92,-87.63,41.97`, inSR 4326):
  **30 polygons**. Fields include `label` (Park Name), `location`, `zip`. This is the
  same 2016 park fabric, but it is actually queryable.

### OSM civic POIs — CONFIRMED (counts only)

Overpass, ward bbox, single `nwr` per tag, `out count` (base timestamp
`2026-11-23T20:38Z`):

| tag | total | breakdown |
|---|---:|---|
| `amenity=place_of_worship` | **50** | 10 nodes, 40 ways |
| `amenity=community_centre` | **9** | 4 nodes, 5 ways |
| `highway=traffic_signals` | **167** | 167 nodes |

Note: bare `place_of_worship`/`community_centre` keys return 0 — they must be queried
as **`amenity=…`** (my first probes used the wrong key; corrected). Endpoint needed
the documented UA + backoff (a 502 storm cleared after ~20 s).

---

## Render architecture (recommendation, not implementation)

**Recommend both, same fold pipeline:**
1. **Static PNG** — extend `maps/render_map.py` (matplotlib + geopandas) for the
   print/atlas deliverables: 21-precinct choropleths, ward outline from M4, transit
   overlay already wired. Add a parcel layer drawn beneath precinct fills for the
   parcels plate.
2. **Folium HTML** — interactive parcel/anchor map. 5,230 in-ward polygons is
   comfortable for Folium; simplify geometry (~5e-6°) if file size matters. Static
   PNG is still the vision-verifiable gate artifact.

**Parcel fetch sizing — ONE request, no per-precinct loop:** the full ward set is
5,880 features / **2.26 MB** trimmed, and even the full bbox is 16,923 / **7.28 MB**
— both under the 50k ceiling. Fetch once (`$select=pin10,pinu,parceltype,the_geom`,
bbox or `chicagoward`), then **spatial-clip to M4** locally (yields 5,230; all 21
precincts covered: 44001…44021, per-precinct counts 40–541).

**Join guidance:** aggregate R5 to `pin10` before the parcel join (98.4% base-PIN10
coverage); do not attempt unit-level (`pin14`) joins — only ~150 polygons carry a
unit and you'd lose ~77% of R5's condo rows.

**Vintage flags to carry into the map legend/footnotes:** parcels = **2021**;
park boundaries = **2016**; any polling overlay = **2016 or absent** (T2 GAP).
These are legacy-geography layers (CHARTER rule 3) — label, never silently join.

S8-SCOUT-OK
