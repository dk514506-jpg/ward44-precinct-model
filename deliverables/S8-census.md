# STAGE 8 CENSUS — precinct-detail prototype maps

Date: 2026-11-23. Seat: execution lane, manifest `manifests/stage-8-manifest.md`.
Retrieval: one fetch pass (P1–P7), local spatial clip to M4. Render: 4 two-panel
static PNGs + one ward-wide Folium HTML. No polling overlay (ruled out 2026-11-23;
no current public City layer — see S8 scout T2).

Method scripts (all reproducible):
`maps/fetch_stage8.py` → `maps/build_stage8.py` → `maps/render_stage8.py` and
`maps/render_stage8_interactive.py`.

---

## 1. Retrieval items (raw/stage-8)

Bbox for every query: N 41.97, W −87.67, S 41.92, E −87.63. UA
`ward44-model/1.0 (research)`. Socrata `.geojson/.csv`; Overpass POST; ArcGIS
FeatureServer GeoJSON.

| item | source / query | bbox result | in-ward clip | bytes | sha256 |
|---|---|---|---:|---:|---|
| P1 | `77tz-riq7.geojson`, `$select=pin10,pinu,parceltype,the_geom`, `within_box(the_geom,41.97,-87.67,41.92,-87.63)`, `$limit=20000` | 16,923 features | **5,230 polygons / 5,137 distinct pin10 / 21 precincts** | 7,281,356 | `ee9c1a7457db4c599b748426dc4bb44882956eb24176473ae0c9a5e962463dd5` |
| P2 | Overpass `way[highway~"^(residential\|primary\|secondary\|tertiary\|living_street\|service\|pedestrian\|unclassified)$"](41.92,-87.67,41.97,-87.63); out geom;` | 3,474 ways | **846 ways** (service 533, residential 152, secondary 118, tertiary 36, pedestrian 4, unclassified 2, primary 1) | 1,969,327 | `917f3282f030c3ed84c85a51da127c4c03cfd43a97005a337866237bb43a3c82` |
| P3 | Overpass `node[highway=traffic_signals]` + `node[highway=crossing]`, same bbox/session | 4,367 nodes (167 signals, 4,200 crossings) | **1,228 nodes** (40 signals, 1,188 crossings) | 701,918 | `35ec240c36bda3c338b685dbe54ba9df4125f48bcb5efffae5a47e49fdaba37d` |
| P4 | `pb6d-zzuh.csv`, `within_box(the_geom,…)` | 17 rows | **4 schools** | 2,144 | `fdd387f429a97b2363eabdba3f3c5483b1a2bc78314f1f0448ce2c34a8f089f8` |
| P5 | `x8fc-8rcq.csv`, `within_box(location,…)` | 3 rows | **1 library** | 877 | `287af453dcd3b0ca0df804fbd246934a50db93e3f2ecd367b1adbb318228fc2f` |
| P6 | ArcGIS `CPD_Boundaries/FeatureServer/2/query`, envelope, `outFields=*`, `f=geojson` | 30 polygons | **9 parks** | 242,840 | `f83a66e8a368cc5a36d50548a8dae42dcb4a8aaa3caee952f67543c2b4422013` |
| P7 | Overpass `nwr[amenity=place_of_worship]` + `nwr[amenity=community_centre]`, same bbox/session | 59 (50 worship, 9 community) | **18 (16 worship, 2 community)** | 65,581 | `a98a62ce5e5c711887164c4262b21fa56d01b860113b6cac01e163f0733ccbf9` |

P1 landed exactly at the scout sizing (16,923 features / 7,281,356 bytes) in one
bounded request. P3 bbox traffic-signal count is exactly the scout’s 167.

### Derived in-ward layers (same directory)

| file | count | sha256 |
|---|---:|---|
| `P1-parcels-2021-ward.geojson` | 5,230 features | `ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74` |
| `P2-osm-streets-ward.geojson` | 846 ways | `f38fe25a6c8325cf7174c0a79eaeadeb7697a57193cf435cc0715cf61ab15e51` |
| `P3-osm-signals-crossings-ward.csv` | 1,228 nodes | `9bff5f55eb2ae70f8cf548466e3db5c9cbe7a8760cd573407229eaf99bc27193` |
| `P4-cps-schools-ward.csv` | 4 schools | `6f0544c7269cf5b70eaf666f3e43b813679932c4bbe5d3b7cdf5c1d2828dea21` |
| `P5-libraries-ward.csv` | 1 library | `737b10e426e58cfdce2f89907eb8e6dc8897168f4881070a962b95be3c43260a` |
| `P6-parks-2016-ward.geojson` | 9 parks | `ddcec3e7a2be5f3fd9c418d96fd737eae91156b85cdd8e8a7a7b996b678c9b7a` |
| `P7-osm-worship-community-ward.csv` | 18 POIs | `0a84b9f92664e7fa072166c8ca7adc948d0320e9c2e2e430d032a285dec1a0a9` |

## 2. Clip and join method

- **Spatial clip:** parcel/point features kept when a representative interior point
  is within M4 (`verified/stage-1/M4-ward44-boundary.geojson`); this reproduces the
  scout’s 5,230 exactly (centroid and representative-point give the same 5,230).
  `chicagoward` is never trusted (2021 pre-remap geography). Streets, parks and
  lines are clipped to M4 geometry; points are point-in-polygon.
- **Multi-part PINs:** the 5,230 polygons resolve to 5,137 distinct PIN10. A PIN can
  contribute several polygons (e.g. `14209990010000`, 36 parts); attributes are
  repeated on each part. Building-level totals must use distinct PIN10.
- **Precinct assignment:** parcel representative points spatially joined to
  M1 ward-44 precincts (`ward_preci`), one row per polygon via a unique `pid`
  (prevents many-to-many inflation).

### Assessed value / class rollup (binding rule)

- **Class:** R5 `pabr-t5kh` (2026 file, `ward_chicago_data_year=2023`), 18,003 rows,
  5,114 distinct PIN10. Class = the `pinu='0000'` base-row class when present
  (4,041 PIN10); otherwise the modal class across that PIN10’s rows (1,073 PIN10,
  mostly condominiums with no base row). Result: 54 class codes in the ward.
- **Value:** R6 `uzyt-m557`, tax year **2025** `board_tot` (Board of Review final);
  18,005 rows, 5,114 PIN10, all 18,005 non-null. **2026 `board_tot` is 100%
  null** (18,003 rows, 0 non-null) and therefore not used.
- **Condo aggregation:** `unit_count` = number of R5 rows with `pinu != '0000'`;
  `assessed_value` = sum of R6 2025 `board_tot` over all unit PINs sharing the
  PIN10. On matched parcels: 1,040 condo buildings, 13,778 unit records.
- **Coverage:** 5,073 / 5,230 parcels have a 2025 value (4,835 > 0, 238 = 0);
  157 parcels (104 distinct PIN10) have no R5 class and are `NO-R5`. 81 R5 base
  PIN10 have no 2021 polygon (known 98.4% base-PIN10 match; not backfilled).

Canonical table: `tables/w44_parcels_stage8.csv` (5,230 rows; 5,137 distinct
PIN10; 21 precincts) — sha256
`37c4e2e6870b61283685c9207fe6e1a406739e04fbed1268a1ef04789a2ed979`, 308,254 bytes.

Prototype parcel counts: **44003 = 40**, **44017 = 135**, **44019 = 523**,
**44002 = 417**.

## 3. Static prototype outputs (maps/p8_<precinct>_static.png)

Every PNG is 2,687 × 1,646 px at 150 dpi, PIL-verified. Left panel = parcel fill by
building class (categorical, full legend); right panel = assessed value per lot
(R6 2025 `board_tot`, log scale clipped at $10k–$10M for legibility). Both panels:
class-weighted street centerlines; signal triangles and crossing dots; park
outlines; distinct labeled anchors; f5f transit convention (bus circles, rail
squares); precinct boundary; vintage footnote.

| precinct | prototype | file | bytes | sha256 |
|---|---|---|---|---|
| 44003 | A | `p8_44003_static.png` | 548,399 | `68aeb09a42d97e9e40fbf6dfc18515c73e39c995a290c31e267e172425c57771` |
| 44017 | B | `p8_44017_static.png` | 373,444 | `f059e2d569bfef65581e0620c9a506bc9256f07e8480c371ecd0547daea42797` |
| 44019 | E | `p8_44019_static.png` | 587,952 | `cfb5cfdb4bbbd3014b5590fd51920e3c60b4cf8f7f298083a425d0eabb1565f0` |
| 44002 | F | `p8_44002_static.png` | 572,664 | `84e719d8543446273d18a23ffd59c2ec284d879917e457a78b971cd2c451dc2a` |

In-precinct layer counts (explicitly printed on each map):

| precinct | schools | libraries | worship/community | parks | transit | signals | crossings |
|---|---:|---:|---:|---:|---:|---:|---:|
| 44003 | 0 | 0 | 0 | 1 (Lincoln) | 7 | 4 | 28 |
| 44017 | 0 | 0 | 0 | 0 | 6 | 1 | 26 |
| 44019 | 0 | 0 | 0 | 1 (Kelly/John) | 6 | 5 | 119 |
| 44002 | 0 | 0 | 0 | 1 (Donahue) | 3 | 0 | 81 |

**Finding, not a layer failure:** none of the four prototype precincts contains a
CPS school, library, or worship/community centre. The 4 in-ward CPS schools
(Tubman 44009, Hawthorne 44010, Inter-American 44013, Nettelhorst 44021), the Merlo
library (44021), and all 18 worship/community POIs fall in other precincts. Parks
appear in 3 of 4 prototypes; 44017 has none. The interactive map shows the full
ward anchor set, so the layer is demonstrably wired.

## 4. Interactive output (maps/prototype_interactive.html)

`ca27e8264d108d465888dbd781648d76d10e2a937957b8100aa58d0295c29279`, 2,376,412
bytes. Folium 1.0.0, OpenStreetMap tiles, ward fit, zoomable.

- Layer toggles: parcels (class fill), streets, anchors, transit, precinct
  boundaries.
- Parcel popups: **PIN10, property class, assessed value (TY2025), condo unit
  count** (unit row “—” when not a condo building).
- Precinct boundaries: prototype 44003/44017/44019/44002 permanently outlined
  (`#c62828`, weight 4); clicking any boundary toggles a yellow highlight
  (`#ffd600`, weight 9). Verified by headless Chrome event test:
  `#666666 → #ffd600`, weight 9, prototype styles `#c62828/4`.
- Anchors: CPS schools (blue), libraries (purple), parks (green polygons +
  markers), worship (dark red), community centres (orange), each labeled.
- Transit: 118 in-ward points (f5f convention); bus circles, rail markers.
- Footnote and scrollable class legend embedded in the page.

Verification: headless Chrome screenshot (map, legend, layer control, layers all
render), zero console/page errors, 6,256 interactive path elements, popup text
confirmed (`PIN10 1421313052 / class 517 / $291,500 / —`).

## 5. Declared limitations (no backfill)

1. **Polling overlay:** absent by ruling (no current City-of-Chicago polling layer
   on either portal; CBEC 403s). Not substituted.
2. **Vintages:** parcel polygons **2021** (newest available); parks **2016**
   (ArcGIS fallback; Socrata layer dead); 2026 election figures **UNOFFICIAL**
   (not used on these maps). R5 class roll is the 2026 file; R6 values are tax
   year 2025.
3. **Value scale:** static value panels clip the log scale at $10k–$10M; the
   colorbar states the clip. Grey = zero/NaN value or no R5 class.
4. **Condo geometry:** one 2021 base-parcel polygon per building; unit-level
   polygons are not in the 2021 layer. Unit count and summed value are attributed
   to that polygon.
5. **Multi-part PINs:** value/class attributes repeat across parts; do not sum the
   parcel CSV directly for building totals — use distinct PIN10.
6. **Anchor sparsity:** see §3; the four prototypes are residential/park
   precincts, not institutional ones.
7. **OSM variance:** streets/POIs are a 2026-11-23 snapshot; tagging gaps persist
   (e.g. Paulina Brown Line station absent per S7c). Not patched.
8. No synthetic values in measured slots; missing values are rendered grey and
   labeled.

## 6. File inventory (this stage)

Raw downloads: `P1-parcels-2021.geojson`, `P2-osm-streets.json`,
`P3-osm-signals-crossings.json`, `P4-cps-schools-sy2526.csv`,
`P5-libraries-2026.csv`, `P6-parks-2016.geojson`,
`P7-osm-worship-community.json`. Derived in-ward files listed in §1. Table:
`tables/w44_parcels_stage8.csv`. Maps: four `p8_*_static.png` +
`prototype_interactive.html`. Scripts: four `maps/*_stage8*.py`. Log:
`logs/S8.log`.

S8-OK
