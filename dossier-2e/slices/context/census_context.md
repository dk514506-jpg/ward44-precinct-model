# CENSUS + INTEGRITY — CHARGE-2E-SLICES-CONTEXT-v1

Seat: retrieval (context leg), workspace `dossier-2e/slices/context/`
Census run: 2026-11-24

## Manifest ↔ disk reproduction

| slice | rows | manifest row_count | sha256 reproduces | header == manifest fields |
|---|---:|---:|:---:|:---:|
| SLICE-E | 2,010 | 2,010 | YES | YES |
| SLICE-G | 46,739 | 46,739 | YES | YES |
| SLICE-I-TIF-BOUNDARIES | 5 | 5 | YES | YES |
| SLICE-I-TIF-PROJECTS | 18 | 18 | YES | YES |
| SLICE-J | 209 | 209 | YES | YES |

All capture files are written verbatim from the Socrata CSV endpoint with an explicit
`$select`; each file's header equals the manifest `fields` list in order.

## Per-capture integrity

| slice | dataset | sha256 | rows | key metric |
|---|---|---|---:|---|
| SLICE-E | ydr8-5enu | `d91cae594c5e3607…` | 2,010 | distinct id=2,010; distinct pin_list (verbatim, non-blank)=9; blank pin_list rows=2,001 |
| SLICE-G | 85ca-t3if | `57661a9a82503a35…` | 46,739 | blank lat/lon rows in capture=0 (bbox filter excludes nulls); dataset-wide null-geometry rows=8,769 of 1,116,142 |
| SLICE-I-TIF-BOUNDARIES | jkpc-3pjb | `abb89b94bee7a8b6…` | 5 | distinct ref=5; distinct name=5 |
| SLICE-I-TIF-PROJECTS | v3a3-hhqn | `3ce7a1e78ef3b6fa…` | 18 | distinct id=18; distinct tif_district=5; districts outside boundary set=0 |
| SLICE-J | 55ju-2fs9 | `c5e4d2652e69f911…` | 209 | distinct pin=194; distinct pin10=139; rows with pin10 outside ward universe=0; blank pin rows=0 |

## EMPTY slots (no capture file)

| slice | row_count | blocker |
|---|---:|---|
| SLICE-F | 0 | DECLARED GAP: no eviction dataset on the Cook County open-data domain; catalog hits are federated NYC/Maryland/Fulton/Connecticut; 'Cook County Evictions 6z8x-wfk4' is a NYC DOI dataset. Not probed (pre-measured 2026-11-24). |
| SLICE-H | 0 | ATTEMPT (<=3 bounded, 2026-11-24) — no machine-readable aldermanic-menu file located. Trail in slice-h-aldermanic-menu-attempts.txt. A1 HTTPError 404 | A2 200 application/json;charset=utf-8 | A3 200 application/json;charset=utf-8 |

## SLICE-G blank-geometry measurement (defect D5)

- Rows in the bbox-scoped capture with blank latitude or longitude: **0**.
  (The bbox predicate `latitude > … AND longitude < …` necessarily excludes nulls, so
  this is 0 by construction — measured, not assumed.)
- Dataset-wide rows with null latitude or longitude: **8,769** of
  **1,116,142** total crash rows. These rows carry no coordinates and
  therefore cannot be attributed to any bbox or ward; they are reported here as a
  measured fact and are **not** geocoded, imputed, or added to the capture (D5).

## SLICE-J PIN-key integrity (defect D10: PIN-subset falsifier applies here)

- 14-digit `pin` values: 209; distinct: 194.
- Derived pin10 (`replace(pin,'-','')[:10]`): distinct 139.
- Rows whose pin10 is **outside** the 5,137-PIN ward universe: **0**.

## SLICE-E / SLICE-I notes

- SLICE-E `pin_list` is captured verbatim and **never parsed** (multi-PIN, dash-separated).
  2,001 of 2,010 demolition rows carry a blank `pin_list`;
  those blanks are preserved, not filled.
- SLICE-I geospatial captures are bbox-scoped, not PIN-scoped (D10). Their `wards`
  values include wards other than 44 by design; no PIN-subset check applies.
- TIF projects reference 5 district names; 0 are outside the intersecting-boundary set (none).

## Measured baseline: Ward 44 tract universe

- Re-derived from `tables/acs_2024_blockgroups.csv` (the 53 block-group retrieval
  set inside the M4-geometry-correct tracts): **23 distinct tracts**.
- This matches the Stage 4 scout's geometry-correct count of **23** exactly
  (`deliverables/S4-scout.md` §2b), and the 53 block-group rows match its retrieval
  row count. No difference to report.

## Scope check

- Every manifest row carries `scope=CONTEXT`.
- No donor-slice dataset (`wvhk-k5uv`, `3723-97qp`, `it54-y4c6`, `4f2q-h3b7`) appears
  in any `query_template`.
- No Census API call was made in this seat.

