# S1 CENSUS — Stage 1 Retrieval (geography skeleton)

Seat: retrieval (W44 Stage 1). Manifest: `manifests/stage-1-manifest.md` (locked 2026-11-23).
Retrieval date: **2026-11-23** (America/Chicago; downloads 08:45:50–08:48:16 CST).
Workspace: `/home/greenknight/ward44-model/raw/stage-1/`.
Method note: downloaded with `curl -L --fail`; M5 paginated with `$limit`/`$offset` 10,000-row
chunks and concatenated (see M5). Tooling present: pandas 2.3.3, shapely. Tooling ABSENT:
`ogrinfo` (GDAL CLI), `geopandas`, `pyshp`/`fiona`/`pyogrio`. Feature counts were therefore
measured by direct DBF record parsing (dBase header record count + per-record decode, helper
`dbf_stats.py`) and by SHP record walking for geometry checks. No packages installed.

---

## M1 — 6piy-vbxa · Boundaries - Ward Precincts (2023-2024) · SHAPEFILE

- Source URL: https://data.cityofchicago.org/api/geospatial/6piy-vbxa?method=export&format=Shapefile
- Local file: `M1-precincts-2023-2024.zip`
- sha256: `989f6930ae4fed30e51b2eae6401be35dcdb15d0485f00e40f090b969ec4b873`
- Size: 1,146,795 bytes (1.09 MiB)
- Archive contents: `.dbf` 499,810 B · `.cpg` 5 B · `.shp` 2,124,736 B · `.shx` 10,428 B ·
  `.prj` 235 B (5 files; shapefile set complete)
- CRS: EPSG:4326 (WGS 84, geographic, degrees) from `.prj`
- **Feature count MEASURED: 1,291** (DBF record count; SHP record count agrees 1,291)
- **Ward 44 features MEASURED: 21** (precincts 1–21; key `ward_preci` 44001–44021, all distinct)
- Schema: `shape_leng` (N), `shape_area` (N), `ward_preci` (C, 254), `ward` (N), `precinct` (N)
- Anomaly: DBF numeric fields are zero-padded decimal strings
  (`"44.000000000000000000000000000000"`), not integers — parsers must cast via float.
  1,291 distinct `ward_preci` across 50 wards; no duplicate keys.

## M2 — i8fv-xe4b · Boundaries - Ward Precincts (2025-) · SHAPEFILE

- Source URL: https://data.cityofchicago.org/api/geospatial/i8fv-xe4b?method=export&format=Shapefile
- Local file: `M2-precincts-2025.zip`
- sha256: `32eb5cfd5709902e84ae20339d4c5929865175ec48bee31d0d33068e820628fd`
- Size: 1,121,271 bytes (1.07 MiB)
- Archive contents: `.dbf` 414,540 B · `.cpg` 5 B · `.shp` 2,125,072 B · `.shx` 10,428 B ·
  `.prj` 235 B (5 files; complete)
- CRS: EPSG:4326 (WGS 84) from `.prj`
- **Feature count MEASURED: 1,291** (DBF and SHP agree)
- **Ward 44 features MEASURED: 21** (precincts 1–21; `ward_preci` 44001–44021, all distinct)
- Schema: `ward_preci` (C, 254), `ward` (N), `precinct` (N) — **no `shape_leng`/`shape_area`**
  (present in M1). Schema drift M1→M2 declared.
- **Recut verified MEASURED:** comparing per-record SHP bounding boxes keyed by `ward_preci`,
  **12 precincts change geometry** between M1 and M2: 02025, 09026, 16015, 19013, 20005,
  21021, 32016, 32017, **44004, 44008**, 50011, 50012. W44 pct 4 bbox
  (-87.63943, 41.93273, -87.63053, 41.93684) → (-87.64186, 41.93430, -87.63676, 41.93662);
  W44 pct 8 bbox (-87.64186, 41.93287, -87.63933, 41.93659) → (-87.64139, 41.93273, -87.63053, 41.93684).
  Confirms the manifest's "W44 pct 4/8 recut" note. Distinct keys remain 1,291.

## M3 — nvke-umup · Boundaries - Ward Precincts (2013-2022) [LEGACY] · SHAPEFILE

- Source URL: https://data.cityofchicago.org/api/geospatial/nvke-umup?method=export&format=Shapefile
- Local file: `M3-precincts-2013-2022-LEGACY.zip`
- sha256: `6059cfda3bd81d8ddd0a817ae323c0712a6ddc78087e323db2466ff863e4b31d`
- Size: 1,676,012 bytes (1.60 MiB)
- Archive contents: `.dbf` 800,896 B · `.cpg` 5 B · `.shp` 2,902,856 B · `.shx` 16,652 B ·
  `.prj` 235 B (5 files; complete)
- CRS: EPSG:4326 (WGS 84) from `.prj`
- **Feature count MEASURED: 2,069** (DBF and SHP agree)
- **Ward 44 features MEASURED: 41** (precincts 1–41; key `full_text` = 44001–44041)
- Schema: `ward` (N), `precinct` (N), `full_text` (C, 254), `shape_area` (N), `shape_len` (N)
- Key check: 2,069 distinct `full_text` values; `full_text` confirmed as key column per manifest.
- **LEGACY flag:** pre-2022 remap geography; must never be joined to M1/M2 keys. Noted in filename.

## M4 — p293-wvbd · Boundaries - Wards (2023-) · GEOJSON

- Source URL: https://data.cityofchicago.org/resource/p293-wvbd.geojson?$where=ward='44'
- Local file: `M4-ward44-boundary.geojson`
- sha256: `cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56`
- Size: 36,505 bytes
- **Feature count MEASURED: 1** — `FeatureCollection`, geometry `MultiPolygon` (1 polygon),
  properties: `ward`=44, `ward_id`=44, `objectid`=94, `edit_date`=2022-06-01,
  `st_area_sh`=47507846.1801, `st_length_`=36707.4234347, `globalid` present.
- Anomaly: CRS is implicit (GeoJSON RFC 7946 = WGS 84 / EPSG:4326); `st_area_sh`/`st_length_`
  carry no unit label in the payload — unit not asserted here.

## M5 — 3aji-w8h2 · Boundaries - Census Blocks - 2020 · CSV

- Source URL: https://data.cityofchicago.org/resource/3aji-w8h2.csv?$select=the_geom,block_full,tract_fips,ward,commarea,zip
- Paging: 4 requests — `$limit=10000` with `$offset=0,10000,20000,30000`
  (offsets 0/10k/20k returned 10,000 data rows each; offset 30k returned 8,784).
  `$order=block_full` added for deterministic page boundaries (only addition to manifest URL;
  `$select` unchanged). Headers from page 1 only; pages 2–4 header-stripped and concatenated.
- Local file: `M5-census-blocks-2020.csv`
- sha256: `fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278`
- Size: 50,018,301 bytes (47.70 MiB) — well under the 200 MB paging threshold at this size
- **Row count MEASURED: 38,784 data rows** (csv module parse; `wc -l` = 38,785 incl. header).
  Matches `$select=count(*)` API value 38,784. Zero malformed-width rows.
- Columns (all 6 as selected): `the_geom`, `block_full`, `tract_fips`, `ward`, `commarea`, `zip`
- Key check: 38,784 distinct `block_full`; 0 nulls. **Ward 44 rows MEASURED: 367.**
  Distinct wards: 50.
- Anomaly: `the_geom` is WKT `MULTIPOLYGON (...)` text (Socrata type `multipolygon`), not GeoJSON;
  geometry is included as required for overlay. Socrata reported data last modified
  2026-09-23 (X-SODA2-Truth-Last-Modified).

## M6 — b256-p53y · Change Notice: Ward Precincts - 11/22/2024 · METADATA

- Source URL: https://data.cityofchicago.org/api/views/b256-p53y.json
- Local file: `M6-change-notice.json`
- sha256: `f7c30b8efde57e1984c384bdcc3f752c97c4eaea8f2ef2ac53ca96a106e494de`
- Size: 3,072 bytes
- Asset: `assetType`/`viewType` = **"story"**; owner Jonathan Levy (DoTI); approved, public,
  category "Facilities & Geographic Boundaries"; tags include `change notice`, `boundaries`, `gis`, `elections`.
- **Description (full):** "Change to the units used in two columns."
- Dates: createdAt/rowsUpdatedAt = 2024-11-22T19:02:10Z (epoch 1732302130); published 2024-11-22T19:16:43Z.
- Anomaly/GAP: the JSON envelope contains a one-line description only — it does **not** carry the
  story body naming *which* two columns changed units (the `columns` array is empty for a story).
  Resolving the two column names would require the story HTML/page, which is **off-manifest**;
  not fetched per standing rule. Trail: `metadata.isStorytellerAsset`=true,
  `metadata.tileConfig.description` duplicates the same sentence, `query`={}, `columns`=[].
  Classification stands as a units-only correction note, per manifest.

---

## Manifest conformance

Manifest items M1–M6 downloaded, **exactly**:

| Item | Resource | Local file | Present |
|------|----------|-----------|---------|
| M1 | 6piy-vbxa | M1-precincts-2023-2024.zip | yes |
| M2 | i8fv-xe4b | M2-precincts-2025.zip | yes |
| M3 | nvke-umup | M3-precincts-2013-2022-LEGACY.zip | yes |
| M4 | p293-wvbd | M4-ward44-boundary.geojson | yes |
| M5 | 3aji-w8h2 | M5-census-blocks-2020.csv | yes |
| M6 | b256-p53y | M6-change-notice.json | yes |

- `raw/stage-1/` contents: the six files above and nothing else (verified by `ls -la`).
- No off-manifest downloads. No extra resources fetched.
- Counts vs manifest bounds: M1 1,291/~1,291 ✓ W44 21 ✓; M2 1,291/~1,291 ✓ W44 21 ✓;
  M3 2,069/~2,069 ✓ W44 41 ✓; M4 exactly 1 feature ✓; M5 38,784 rows (~38,784) ✓;
  M6 JSON read ✓.
- Scratch work (unzipped shapefiles, M5 page chunks, helper script) was kept outside `raw/`
  in the session scratchpad; `raw/` was not contaminated.
- Environment deviations: `ogrinfo` not on PATH and `geopandas`/`pyshp` absent; counts obtained
  by direct DBF/SHP parsing instead. This is a method note, not a data gap.

### Declared gaps (never backfilled)
1. M6 story body — which two columns changed units is not in the manifest artifact; not fetched.
2. M4 `st_area_sh`/`st_length_` units — not labeled in payload; no conversion asserted.
3. M2 has no `shape_leng`/`shape_area`; area comparisons M1↔M2 must be computed from geometry.

S1-OK
