# S4 SCOUT — Ward 44 demographic source discovery (ACS 5-year)

Scout mode: READ-ONLY. No demographic data downloaded. Only `$limit`-style / metadata
probes were made against `api.census.gov`; all geometry inspection was of PINNED Stage 1
files. Probe date: **2026-11-23**.

Evidence labels: **MEASURED** = observed in a probe or computed from a pinned file;
**GAP** = not demonstrated without a credentialed fetch.

Pinned inputs used:
- `verified/stage-1/M4-ward44-boundary.geojson` (1 feature, 2023- wards)
- `verified/stage-1/M1-precincts-2023-2024.zip` (1291 features; W44 = 21)
- `verified/stage-1/M3-precincts-2013-2022-LEGACY.zip` (2069 features; W44 = 41)
- `verified/stage-1/M5-census-blocks-2020.csv` (38,784 rows; 50,018,301 bytes)

---

## TARGET 1 — Census API: exact ACS 5-year block-group URLs for Ward 44

### 1a. Current vintage — CONFIRMED

- **2024 ACS 5-Year Detailed Tables (2020–2024) is the latest released vintage.**
- MEASURED: `GET https://api.census.gov/data/2024/acs/acs5/groups/B01003.json` → **HTTP 200, 199,994 bytes**.
- MEASURED: `GET https://api.census.gov/data/2025/acs/acs5/groups/B01003.json` → **HTTP 404** (no 2025 vintage yet).
- 2023 vintage also exists (HTTP 200, 199,414 bytes on same group path) but is **superseded** by 2024.
- Dataset metadata (`/data/2024/acs/acs5.json`, 18,948 bytes): `title="ACS 5-Year Detailed Tables"`,
  `c_vintage=2024`, `c_dataset=["acs","acs5"]`, `modified="2025-09-02"`.

Use **year token `2024`** in every URL below.

### 1b. Geography syntax for block groups — CONFIRMED (from official `examples.json`)

`GET /data/2024/acs/acs5/examples.json` → HTTP 200, 21,058 bytes. The `fips` array defines:
- `tract` (geoLevelDisplay **140**): `in` = state (required), county (wildcard allowed)
- `block group` (geoLevelDisplay **150**): `in` = state (required), county (wildcard), tract (wildcard)

Required `in`-clause order is **state → county → tract**; for `tract` inside Cook use the
6-digit tract suffix (drop the leading `17031`). Cookies/params must be URL-encoded
(`%20` for the spaces in `block group` and between `in` clauses).

### 1c. Exact URL template — CONFIRMED syntactically

Base: `https://api.census.gov/data/2024/acs/acs5`

```
https://api.census.gov/data/2024/acs/acs5
  ?get=NAME,B01003_001E,B25003_001E,B25003_002E,B25003_003E,B19013_001E,
        B15003_001E,...,B15003_025E,B08201_001E,...,B08201_030E,
        B25024_001E,...,B25024_011E,B25064_001E,B25031_001E,...,B25031_007E
  &for=block%20group:*
  &in=state:17%20county:031%20tract:060100
  &key=<API_KEY>
```

Concrete one-tract example (tract 060100 = GEOID 17031060100):

```
https://api.census.gov/data/2024/acs/acs5?get=NAME,B01003_001E,B25003_001E,B25003_002E,B25003_003E,B19013_001E&for=block%20group:*&in=state:17%20county:031%20tract:060100&key=KEY
```

Volume: enumerate the **23 geometry-correct Ward 44 tracts** (§2) → **~53 block-group rows**
(all BGs in those tracts; 51 of them actually intersect the ward). The 30-tract literal set
(§2) would return ~76 BG rows. Either way this is a trivial, single-batch fetch (one request
per tract, or one `tract:*` county request filtered locally). `tract:*` is legal per the
wildcard metadata.

### 1d. Variable availability — CONFIRMED (all 8 groups HTTP 200, keyless metadata)

| Table | Concept | # estimate vars | Key fields |
|---|---|---|---|
| B01003 | Total population | 2 | `B01003_001E` |
| B25003 | Tenure | 4 | `_001E` total, `_002E` owner, `_003E` renter |
| B19013 | Median household income | 2 | `B19013_001E` |
| B15003 | Educational attainment (25+) | 26 | `_001E` total … `_022E` bachelor's, `_023E` master's, `_025E` doctorate |
| B08201 | Household vehicles | 31 | `_001E` total, `_002E` no vehicle … `_006E` 4+ |
| B25024 | Units in structure | 12 | `_001E` total … `_009E` 50+, `_010E` mobile |
| B25064 | Median gross rent | 2 | `B25064_001E` |
| B25031 | Median gross rent by bedrooms | 8 | `_001E` total … `_007E` 5+ |

Margins of error are available as the matching `_NNNM` fields (append if desired; doubles
the column count). All eight are ACS detailed tables published at block-group level.

### 1e. API key — REQUIRED (this is the gating finding)

- MEASURED: any **data** query without a key → `HTTP 302`, `location:
  https://api.census.gov/data/missing_key.html`, header `x-datawebapi-keyerror: 1`.
  Reproduced for a state-level query (`for=state:17`) **and** for the block-group query,
  on **both** 2023 and 2024 vintages — so this is not a per-geography limit.
- MEASURED: a dummy key (`&key=DUMMY123`) → `HTTP 302` to `invalid_key.html`.
- MEASURED: **metadata endpoints are keyless** (`groups/*.json`, `examples.json`, `acs5.json`
  all returned 200 with no key).
- Key signup page: `https://api.census.gov/data/key_signup.html` → **HTTP 200**.

**Verdict: a valid API key is REQUIRED at these volumes (indeed for any volume).** The seat
cannot retrieve values until a key is provided by the principal/orchestrator.

### 1f. Status

- Vintage, geography syntax, variable availability, key requirement, key signup: **CONFIRMED**.
- **GAP:** an actual data response (values returned) could not be demonstrated without a key.
  Retrieval seat must supply `&key=`; expect 302→missing_key otherwise.

---

## TARGET 2 — Census tracts intersecting Ward 44

### 2a. Data-quirk first (MEASURED, must be recorded)

Two defects in the brief's stated method, both verified from the pinned CSV:

1. **`tract_fips` is NOT the tract.** Its value is `17031` (Cook County FIPS) on **all
   38,784 rows**. The real 11-digit tract GEOID is `block_full[:11]` and the block group is
   `block_full[:12]` (e.g., block `170310101001000` → tract `17031010100`, BG `170310101001`).
2. **The `ward` column is a STALE ward vintage — it does not match the pinned 2023 M4 boundary.**
   Of the 367 blocks tagged `ward==44`, only **306** lie inside M4; **61** lie entirely
   outside it. Separately **22** blocks tagged `ward==43` lie inside M4. (Containment checked
   by block-polygon area vs M4; block-level containment is essentially binary.) The tag
   tracks the legacy M3 union better (322/367 inside) than M4 (306/367), i.e. it is a
   pre-2023 ward vintage, but matches neither pinned set exactly.
   → **Do not filter Ward 44 by the M5 `ward` column.** Intersect block geometry with M4.

### 2b. Two tract sets

**A. Brief-literal method (`ward==44` tag): 30 tracts**
```
17031060100, 17031060400, 17031060500, 17031060900, 17031061000,
17031061100, 17031061200, 17031061500, 17031061800, 17031061901,
17031061902, 17031062000, 17031062100, 17031062200, 17031062300,
17031062400, 17031062700, 17031062800, 17031062900, 17031063000,
17031063100, 17031063200, 17031063301, 17031063302, 17031063303,
17031063400, 17031830700, 17031831900, 17031832000, 17031832100
```

**B. Geometry-correct (block centroid inside M4 2023; identical result using block
area-overlap >1 m²): 23 tracts**
```
17031060400, 17031060500, 17031061000, 17031061100, 17031061200,
17031061500, 17031061901, 17031061902, 17031062000, 17031062100,
17031062200, 17031062300, 17031062400, 17031062900, 17031063000,
17031063100, 17031063200, 17031063301, 17031063302, 17031063303,
17031063400, 17031831900, 17031832000
```

**Difference = 7 tracts in A but not B (zero overlap with the 2023 ward — stale tag):**
```
17031060100, 17031060900, 17031061800, 17031062700, 17031062800, 17031830700, 17031832100
```
(No tract is in B but not A: every in-ward block is tagged 44 or 43.)

**Recommended retrieval set = the 23-tract geometry set.** These are the tracts that
actually cover the pinned Ward 44 polygon; the 7 excluded tracts contribute zero area and
would apportion to zero. Fetching the 30-tract superset is harmless but unnecessary.

Counts (MEASURED): literal 30 tracts / 367 blocks / 59 touching BGs; geometry 23 tracts /
328 blocks / 51 touching BGs. Total BGs available inside the 23 tracts = 53 (retrieval rows).

Note: four tracts are in the special **8xxx** Census range
(`17031830700`, `17031831900`, `17031832000`, `17031832100`; two of them in the retained 23).
These are large/institutional/water-type tracts — sanity-check their ACS populations on
retrieval (they may be zero/small), but do not drop them without evidence.

---

## TARGET 3 — Fallbacks (note only, NOT fetched as data)

- **Census Reporter.** Root `https://censusreporter.org/` → HTTP 200 (0.14 s), but the API
  `https://api.censusreporter.org/1.0/data/show/latest?...` → **HTTP 000, timed out at 25 s,
  0 bytes**, on two attempts. **Not usable from this host as-is** (network/firewall).
- **NHGIS.** `https://www.nhgis.org/` → HTTP 200 (site reachable). No API probe attempted;
  NHGIS extraction is account-gated and ZIP-based. **Note only, no download.**
- Baseline hedge: all eight ACS tables can also be pulled table-by-table from
  `https://data.census.gov` CSV exports, but that is account/UI-driven; the API above is
  preferred once a key exists.

---

## TARGET 4 — Tract/block-group → precinct assignment feasibility

**Feasible, but only via area-overlap weighting (the Stage 1b method), not point assignment.**

MEASURED from pinned geometry (EPSG:26916):

- Ward 44 area = **4,410,298 m²**. M1 Ward 44 precinct union = 4,392,698 m²; union covers
  **99.42%** of the M4 polygon (a ~0.58% boundary sliver lies outside the precinct union —
  same class of edge artifact flagged in Stage 1b D4).
- **Block groups are not nested in precincts.** Of the 51 BGs touching Ward 44:
  - **50 of 51 overlap more than one precinct**, distribution = 1 precinct:1, 2:12, 3:18,
    4:11, 5:8, 7:1. Max **7 precincts per block group**.
  - Area-overlap weight sums per BG range 0.111–1.000 (the 0.111 is a BG only 11% inside
    the ward), so weights must be normalized per BG.
- **Block groups straddle the ward line too.** Using block geometry: **42 of 51** BGs are
  fully inside M4; **9 require apportionment** (inside-fraction):
  `170310624001` 0.111, `170310604001` 0.155, `170318319001` 0.379, `170310619011` 0.485,
  `170310610001` 0.598, `170310604002` 0.600, `170310605001` 0.805, `170310633032` 0.910,
  `170310619023` 0.966.
- At tract level, **8 of 23** tracts need apportionment; two are mostly outside
  (`170310624001` 0.111; `17031831900` 0.190).

**Complications to carry into Stage 4:**

1. **Use the M5 blocks as the weighting substrate, not BG centroids.** Block-group polygons
   are not published in M5, but dissolving its 2020 blocks by `bg`/`tract` reconstructs them
   exactly (2020 blocks are the building blocks of 2020 BGs/tracts — same vintage as ACS
   2020–2024, so **no tract-boundary bridging is needed**). This is exactly the Stage 1b
   area-intersection method.
2. **Many-to-many join.** BG↔precinct is not 1:1 (50/51 multi-precinct, up to 7). Build a
   weight matrix `w(bg, precinct) = area(bg ∩ precinct) / area(bg)` and apply it to each ACS
   estimate; sum weights per BG to 1.0 before applying.
3. **Ward-line straddling.** 9 BGs (and 8 tracts) span the M4 boundary; their ACS values must
   be multiplied by their in-ward area share, or better, apportioned block-by-block.
4. **Precinct generation.** Use **M1 (2023-2024)** for the 2023/2024-return era and **M2
   (2025-)** for the 2026 measures; the ward 44 boundary itself is unchanged, but M2 re-cut
   precincts 4 and 8 (same keys, different geometry) — never silently join 2023/24 returns to
   M2. Demographics are time-independent, so either precinct file yields the same ward total,
   but per-precinct splits must use the matching generation.
5. **Do not trust M5 `ward`.** Derive the ward membership from M4 geometry (see §2a).
6. **Geography vintage alignment is clean:** ACS 2024 5-year (2020–2024) uses 2020 census
   tracts/block groups; M5 is 2020 blocks. No 2010→2020 tract crosswalk required.

---

## Off-list finds (one line each — reported, never fetched)

- `data.census.gov` table exports — UI-driven CSV fallback for all 8 tables; account-free but not scriptable like the API.
- Census API **PUMS / subject / profile datasets** at `/data/2024/acs/acs5/{pums,subject,profile}` — richer, but block-group granularity is only on detailed tables; not needed here.
- Census API **CPS/CBP** (`/data/2024/cbp`) — establishment counts by block group, a possible Stage 5 municipal signal; not demographics.
- Census **TIGERweb** block-group shapefile service — BG polygons directly, but M5 dissolve already reproduces them, so not needed.
- M5 **`commarea`** (community area) and **`zip`** columns — already pinned; useful extra grouping keys, no fetch.
- M5 tract **8xxx special tracts** — institutional/water-type; verify population on retrieval.

---

## Status summary

| # | Item | Status |
|---|---|---|
| 1 | ACS 5-year latest vintage | **CONFIRMED** — 2024 (2020–2024); 2025 = 404 |
| 1 | Block-group URL syntax (state/county/tract) | **CONFIRMED** via official examples.json |
| 1 | All 8 requested tables at BG level | **CONFIRMED** (groups 200; var counts listed) |
| 1 | API key requirement | **CONFIRMED REQUIRED** (302 missing_key); signup 200 |
| 1 | Actual value response | **GAP** — needs `&key=` |
| 2 | Ward 44 tract list | **CONFIRMED** — 23 geometry-correct (30 by stale tag; 7 zero-overlap) |
| 3 | Census Reporter API | **GAP** — root 200, API timed out (HTTP 000) |
| 3 | NHGIS | note only (site 200), not probed |
| 4 | BG→precinct feasibility | **CONFIRMED feasible** via area-overlap; 50/51 multi-precinct, max 7 |
| 4 | Ward-line straddling | **CONFIRMED** — 9/51 BGs, 8/23 tracts partial |

S4-SCOUT-OK
