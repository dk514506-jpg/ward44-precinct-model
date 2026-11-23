# S1 SCOUT — Candidate data sources for Stage 1 (Ward 44 geography skeleton)

Scout mode: READ-ONLY. No data file was downloaded. All verification below is
via metadata endpoint, `$limit` probes, `$select=count(*)`, or GeoJSON filtered to
Ward 44. No full dataset was fetched; therefore **no file sizes are recorded** —
that is a Stage 1 retrieval obligation, not a scout finding.

Retrieval date of all probes: 2026-11-23.
Portal: `data.cityofchicago.org` (Socrata). Catalog API host: `api.us.socrata.com`.

---

## 0. Catalog search endpoint — CONFIRMED

Brief URL, probed verbatim:

```
curl -sS -o /tmp/cat-exact.json -w 'HTTP %{http_code} bytes=%{size_download} ctype=%{content_type}\n' \
  'https://api.us.socrata.com/api/catalog/v1?domains=data.cityofchicago.org&q=precincts'
```

Observed: `HTTP 200 bytes=135031 ctype=application/json;charset=utf-8`,
`resultSetSize: 22`.

```json
{"resultSetSize": 22, "results": [
  {"resource": {"id": "uvpq-qeeq", "name": "Boundaries - Ward Precincts (2013-2022) - Map"}},
  {"resource": {"id": "6piy-vbxa", "name": "Boundaries - Ward Precincts (2023-2024)"}},
  {"resource": {"id": "sgsc-bb4n", "name": "Boundaries - Ward Precincts (2011)"}},
  {"resource": {"id": "i8fv-xe4b", "name": "Boundaries - Ward Precincts (2025-)"}},
  {"resource": {"id": "3cpd-5xpf", "name": "Liquor Moratorium Districts - Dry Precincts - Historical"}}
]}
```

Endpoint works. Also used successfully: `&q=ward%20boundaries`, `&q=redistricting`,
`&q=elections`, `&q=census%20block`, and the same host with
`domains=datacatalog.cookcountyil.gov`.

---

## 1. Precinct boundaries (2022 remap) — CONFIRMED, but the "2022 remap" is THREE datasets

**This is the most important finding of the scout pass.** The 2022 remap did not
produce one precinct file. The Chicago Board of Elections approved the 1290-precinct
map on 2022-08-02, then changed it twice. Each file's own description states which
elections it governs. All three are needed depending on the election being joined.

### 1a. `ruvz-nczq` — Boundaries - Ward Precincts (2022) — CONFIRMED

- Rows: **1290** (`$select=count(*)` → `1290`)
- Ward 44 rows: **21**
- Columns: `the_geom, ward_precinct, ward, precinct, shape_length, shape_area`
- Coverage per its description: *"The first, and only, election to which this
  dataset applies was the November 8, 2022 General election."*

Endpoints:
- CSV: `https://data.cityofchicago.org/resource/ruvz-nczq.csv`
- CSV, tabular only (no geometry): `https://data.cityofchicago.org/resource/ruvz-nczq.csv?$select=ward_precinct,ward,precinct`
- GeoJSON: `https://data.cityofchicago.org/resource/ruvz-nczq.geojson`
- Shapefile: `https://data.cityofchicago.org/api/geospatial/ruvz-nczq?method=export&format=Shapefile`
- Metadata: `https://data.cityofchicago.org/api/views/ruvz-nczq.json`
- Human page: `https://data.cityofchicago.org/Facilities-Geographic-Boundaries/Boundaries-Ward-Precincts-2022-/ruvz-nczq`

Probe evidence:
```
resource/ruvz-nczq.csv?$limit=2
  HTTP 200 ctype=text/csv; charset=UTF-8
  "the_geom","ward_precinct","ward","precinct","shape_length","shape_area"
  "MULTIPOLYGON (((-87.70493800018852 41.92756000019392, ...",...
api/geospatial/ruvz-nczq?method=export&format=Shapefile
  HTTP 200 ctype=application/zip cd=attachment; filename="Boundaries - Ward Precincts (2022).zip" first=b'PK\x03\x04'
```

### 1b. `6piy-vbxa` — Boundaries - Ward Precincts (2023-2024) — CONFIRMED ★ likely primary for Stage 1

- Rows: **1291** (one added: W24 pct 16 split into 16 + 20, 2023-01-10)
- Ward 44 rows: **21** (unchanged from 1a)
- Columns: `the_geom, shape_leng, shape_area, ward_precinct, ward, precinct`
- Coverage per its description: *"The first election to which this dataset applies
  was the Feb 28, 2023 Municipal General election. The last election to which this
  dataset applies was the November 5, 2024 General election."*
- **This is the geometry that governs the 2023 aldermanic/mayoral general, the 2023
  runoff, and the March 2024 Bring Chicago Home referendum.** For Stage 1's stated
  purpose (join key for 2023–2024 returns and the BCH measures) this is the correct
  file, not `ruvz-nczq`.

Endpoints:
- CSV: `https://data.cityofchicago.org/resource/6piy-vbxa.csv`
- CSV, tabular only: `https://data.cityofchicago.org/resource/6piy-vbxa.csv?$select=ward_precinct,ward,precinct`
- CSV, Ward 44 only: `https://data.cityofchicago.org/resource/6piy-vbxa.csv?$select=ward_precinct,ward,precinct&$where=ward=%2744%27`
- GeoJSON: `https://data.cityofchicago.org/resource/6piy-vbxa.geojson`
- GeoJSON, Ward 44 only: `https://data.cityofchicago.org/resource/6piy-vbxa.geojson?$where=ward=%2744%27`
- Shapefile: `https://data.cityofchicago.org/api/geospatial/6piy-vbxa?method=export&format=Shapefile`
- Metadata: `https://data.cityofchicago.org/api/views/6piy-vbxa.json`

Probe evidence:
```
resource/6piy-vbxa.csv?$limit=2
  HTTP 200 ctype=text/csv; charset=UTF-8
  "the_geom","shape_leng","shape_area","ward_precinct","ward","precinct"
resource/6piy-vbxa.geojson?$where=ward=%2744%27&$limit=1
  HTTP 200 ctype=application/vnd.geo+json; charset=UTF-8
  {"type":"FeatureCollection","features":[{"type":"Feature","geometry":{"type":"MultiPolygon",...
  properties keys in file: shape_area, ward_precinct, shape_leng, precinct, ward
api/geospatial/6piy-vbxa?method=export&format=Shapefile
  HTTP 200 ctype=application/zip cd=attachment; filename="Boundaries - Ward Precincts (2023-2024).zip"
```

### 1c. `i8fv-xe4b` — Boundaries - Ward Precincts (2025-) — CONFIRMED ★ required for the 2026 measures

- Rows: **1291**
- Ward 44 rows: **21**
- Columns: `the_geom, ward_precinct, ward, precinct`
- Coverage per its description: *"This version of the precincts layout was approved
  by the Chicago Board of Election Commissioners on December 9, 2025. The first
  election using this configuration of precincts is the March 17, 2026 General
  Primary."*
- **⚠ WARD 44 CHANGES IN THIS FILE:** *"Ward 44, precincts 4 and 8 exchange some
  territories between them."* The precinct **keys are unchanged** (44004, 44008 both
  still exist) but their **boundaries are not identical** to 1a/1b. The five Nov 2026
  ballot measures in Stage 3 must be joined to *this* file, and 2023/2024 returns must
  not be silently joined to it.

Endpoints:
- CSV: `https://data.cityofchicago.org/resource/i8fv-xe4b.csv`
- CSV, tabular only: `https://data.cityofchicago.org/resource/i8fv-xe4b.csv?$select=ward_precinct,ward,precinct`
- GeoJSON: `https://data.cityofchicago.org/resource/i8fv-xe4b.geojson`
- Shapefile: `https://data.cityofchicago.org/api/geospatial/i8fv-xe4b?method=export&format=Shapefile`
- Metadata: `https://data.cityofchicago.org/api/views/i8fv-xe4b.json`

Probe evidence:
```
resource/i8fv-xe4b.csv?$limit=2
  HTTP 200 ctype=text/csv; charset=UTF-8
  "the_geom","ward_precinct","ward","precinct"
api/geospatial/i8fv-xe4b?method=export&format=Shapefile
  HTTP 200 ctype=application/zip cd=attachment; filename="Boundaries - Ward Precincts (2025-).zip"
```

### 1d. `nvke-umup` — Boundaries - Ward Precincts (2013-2022) — CONFIRMED (legacy, needed for 2019/2020)

- Rows: **2069**; Ward 44 rows: **41**
- Columns: `the_geom, ward, precinct, full_text, shape_area, shape_len`
- Note the **different key column**: `full_text` (e.g. `"44011"`), not `ward_precinct`.
  `ward` and `precinct` are unpadded strings (`"44"`, `"11"`).
- Covers *"The first election... March 18, 2014 General Primary. The last election..."*
  → this is the geography for the 2019 municipal, 2020 general.

Endpoints:
- CSV: `https://data.cityofchicago.org/resource/nvke-umup.csv`
- CSV, Ward 44 only: `https://data.cityofchicago.org/resource/nvke-umup.csv?$select=ward,precinct,full_text&$where=ward=%2744%27`
- Shapefile: `https://data.cityofchicago.org/api/geospatial/nvke-umup?method=export&format=Shapefile`

Probe evidence:
```
resource/nvke-umup.json?$select=count(*)&$where=ward='44'
  HTTP 200 [{'count': '41'}]
resource/nvke-umup.json?$select=ward,precinct,full_text&$where=ward='44'&$limit=3
  HTTP 200 [{'ward':'44','precinct':'11','full_text':'44011'}, ...]
```

### 1e. Ward 44 precinct key inventory (verified, all four generations)

| Generation | n | Keys |
|---|---|---|
| `nvke-umup` 2013-2022 (legacy) | 41 | 44001–44041 |
| `ruvz-nczq` 2022 | 21 | 44001–44021 |
| `6piy-vbxa` 2023-2024 | 21 | 44001–44021 |
| `i8fv-xe4b` 2025- | 21 | 44001–44021 |

Confirmed by list-comparison probe. **Same key set ≠ same geometry** for 1c —
see the W44 pct 4/8 recut note above. Stage 1 must record a geometry hash per
generation, not just the key set.

---

## 2. Ward boundaries (2023 wards) — CONFIRMED

### `p293-wvbd` — Boundaries - Wards (2023-)

- Rows: **50** (one per ward; `72b6-8fe8` returning 53 is the 2003–2015 set, not this)
- Columns: `ward, the_geom, objectid, edit_date, ward_id, globalid, st_area_sh, st_length_`
- Ward 44 feature properties observed: `ward_id=44, ward=44, edit_date=2022-06-01T00:00:00.000, objectid=94`
- Description: *"Ward boundaries in Chicago from May 2023 onward..."*

Endpoints:
- CSV: `https://data.cityofchicago.org/resource/p293-wvbd.csv`
- GeoJSON, Ward 44 only: `https://data.cityofchicago.org/resource/p293-wvbd.geojson?$where=ward=%2744%27`
- Shapefile: `https://data.cityofchicago.org/api/geospatial/p293-wvbd?method=export&format=Shapefile`
- Metadata: `https://data.cityofchicago.org/api/views/p293-wvbd.json`
- Map view: `https://data.cityofchicago.org/d/cdf7-bgn3`

Probe evidence:
```
resource/p293-wvbd.json?$select=count(*)          → HTTP 200 [{'count': '50'}]
resource/p293-wvbd.csv?$limit=2
  HTTP 200 "ward","the_geom","objectid","edit_date","ward_id","globalid","st_area_sh","st_length_"
resource/p293-wvbd.geojson?$where=ward='44'&$limit=1
  HTTP 200 FeatureCollection, 1 feature, props {'ward_id':'44','ward':'44','objectid':'94',...}
api/geospatial/p293-wvbd?method=export&format=Shapefile
  HTTP 200 ctype=application/zip cd=attachment; filename="Boundaries - Wards (2023-).zip"
```

---

## 3. Old-precinct → new-precinct crosswalk (2022 remap) — **GAP**

No published crosswalk exists. Search trail, all executed 2026-11-23:

| Where searched | Query | Result |
|---|---|---|
| Socrata catalog, Chicago domain | `q=precinct%20crosswalk` | `resultSetSize: 0` |
| Socrata catalog, Chicago domain | `q=precinct%20change` | 10 hits, all precinct boundary files + a units-change notice; no crosswalk |
| Socrata catalog, Chicago domain | `q=redistricting` | 1 hit — `ruvz-nczq` only |
| Socrata catalog, Chicago domain | `q=elections` | 35 hits — boundary files, ward survey PDFs; no crosswalk |
| Socrata catalog, global (no domain) | `q=chicago%20precinct%20crosswalk` | `resultSetSize: 0` |
| Socrata catalog, Cook County domain | `q=crosswalk` | `resultSetSize: 0` |
| Socrata catalog, Cook County domain | `q=precinct` | 11 hits, all **suburban Cook** precincts (`k7sw-w3b8`, `2jm7-izpg`, …) — do not cover city precincts |
| BoE `b256-p53y` "Change Notice: Ward Precincts - 11/22/2024" | metadata read | *"Change to the units used in two columns."* — a units fix, **not** a crosswalk |
| BoE press release PDF, 2022-08 | `pdftotext -layout` | Contains a **ward-by-ward count** table only (W44: 21 new / 41 old / −20). No precinct-to-precinct mapping. |

Source found and verified but non-substitutable:
`https://chicagoelections.gov/sites/default/files/documents/Chicago-Board-of-Elections-Releases-New-Ward-and-Precinct-Maps-for-the-City-of-Chicago.pdf`
→ `HTTP 200 bytes=258652 ctype=application/pdf`. Counts only.

**Access note for Stage 1:** `chicagoelections.gov` returns **HTTP 403** to curl on
all HTML pages (`/districts-maps`, `/districts-maps/ward-maps-electeds`,
`/districts-maps/district-precinct-schedules`, sitemap). Static document paths and
the asset blob host do work:

- BoE documents: `https://chicagoelections.gov/sites/default/files/documents/<file>.pdf` → **200**
- BoE asset blob: `https://cboeprod.blob.core.usgovcloudapi.net/prod/<yyyy-mm>/Ward%2044%20Precincts.pdf` → **200, 4,748,296 bytes, application/pdf**
  (also `.../Ward%2044.pdf` → 200, 1,557,411 bytes). Cartographic PDFs of precinct
  maps — **not** machine-readable geometry or a crosswalk.
- BoE HTML pages are reachable via Wayback (`web.archive.org`), which is how the
  asset-host paths above were found. Container listing on the blob host is
  `ResourceNotFound` (HTTP 404) — no enumeration possible.

**Verdict: GAP — no public old→new precinct crosswalk.** Stage 1 must derive it.
Feasible derivation path (reported, not executed): precincts are built from census
blocks per every dataset description, and the portal publishes
`3aji-w8h2` Boundaries - Census Blocks - 2020 (38,784 rows, columns include
`block_full, tract_fips, tract_ce, tractblock, block_ce, ward, commarea, zip,
census_tract`) and `bt9m-d2mf` Boundaries - Census Blocks - 2010. A geometric
overlay of `nvke-umup` against `6piy-vbxa` (area-intersection weights) is the
straightforward route and is fully supported by the published geometry. This is a
Stage 1 task, not a source to download.

---

## Off-list resources found (reported, NOT fetched)

| id | name | one line |
|---|---|---|
| `i8fv-xe4b` | Boundaries - Ward Precincts (2025-) | Promoted to item 1c above — required for the Nov 2026 measures; W44 pct 4/8 recut. |
| `nvke-umup` | Boundaries - Ward Precincts (2013-2022) | Promoted to item 1d above — the legacy geography for 2019/2020 returns. |
| `3aji-w8h2` | Boundaries - Census Blocks - 2020 | 38,784 rows; `block_full`, `ward`, `commarea`, `zip` — the derive-the-crosswalk substrate. |
| `bt9m-d2mf` | Boundaries - Census Blocks - 2010 | 2010 blocks; the legacy-side counterpart for a 2010-block-based overlay. |
| `sp34-6z76` | Boundaries - Wards (2015-2023) | Pre-2022 ward lines; needed only if a legacy-geography map is rendered. |
| `72b6-8fe8` | Wards | 53 rows — 2003–2015 ward lines. Not the 2023 map; avoid by id. |
| `2d4k-r48m` | Precincts2010 | 2010-vintage precincts with `ward_preci` key; deeper legacy than Stage 1 needs. |
| `b256-p53y` | Change Notice: Ward Precincts - 11/22/2024 | Units-only correction to two columns; read it before trusting numeric columns. |
| `k7sw-w3b8` | Suburban Cook Election Precincts - Current | Cook County portal; **suburban only**, does not cover city precincts. |

---

## Join-key warnings for Stage 1 (measured, from probes)

1. **Key column name is not stable across generations.** `ward_precinct` in
   `ruvz-nczq` / `6piy-vbxa` / `i8fv-xe4b`; `full_text` in `nvke-umup`.
2. **`ward` is typed differently.** `nvke-umup` returns `"44"`; `6piy-vbxa` returns
   `"44.0"` in JSON. A naive string join on ward will silently drop rows.
3. **CSV exports inline geometry by default** in the `the_geom` column (multi-KB
   WKT per row). Use `$select=` to get tabular-only CSVs.
4. **`$where=ward='44'` works**, and `within_box(the_geom, 41.96, -87.68, 41.92, -87.63)`
   also works (returns mixed wards, as expected) — both probed 200.
5. **Do not assume 2022 == 2023-2024 == 2025 geometry.** W44 4/8 moved in the 2025
   file while keeping their keys. Stage 1 needs a per-generation geometry hash.

---

## Status summary

| Item | Resource id | Status |
|---|---|---|
| 1. Precinct boundaries, post-remap | `ruvz-nczq` (2022, Nov-2022 only) / `6piy-vbxa` (2023-2024) / `i8fv-xe4b` (2025-) | **CONFIRMED** — three files, not one |
| 2. Ward boundaries (2023) | `p293-wvbd` | **CONFIRMED** |
| 3. Old→new precinct crosswalk | — | **GAP** — no public crosswalk; derivable from published geometry |
| 4. Socrata catalog endpoint | `api.us.socrata.com/api/catalog/v1` | **CONFIRMED** (HTTP 200, 135,031 bytes) |

S1-SCOUT-OK
