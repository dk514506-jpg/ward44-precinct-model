# CLOSE REPORT — CHARGE-2E-SLICES-CONTEXT-v1

- Charge: `/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SLICES-CONTEXT-v1.md`
- Seat: retrieval (context leg), `deepseek/deepseek-v4.1-flash`, `cmd -p --yolo`
- Date: 2026-11-24
- Writable scope used: `/home/greenknight/ward44-model/dossier-2e/slices/context/` only
  (captures, manifest, census, chunk log, helper scripts under `work/`).
  No git commands were run. No deliverable was deleted.
- Cost is not recorded here (orchestrator reads the session ledger).

---

## Goal status

| Goal | Status | Evidence |
|---|---|---|
| **G1 SOURCE MANIFEST** | **DONE** | `source_manifest_context.csv` — 12 rows (5 pre-lock probes + 5 substantive captures + 2 EMPTY slots), written before the first capture and finalized with sha256/row_count after each capture. Every row carries `scope=CONTEXT`. |
| **G2 CONTEXT CAPTURES** | **DONE (with 2 declared EMPTY)** | E, G, I (boundaries + projects), J captured; F and H are EMPTY with named blockers (§4). |
| **G3 CENSUS + INTEGRITY** | **DONE** | `census_context.md` — per-capture sha/row_count reproduction, distinct-key counts, SLICE-G blank-geometry measurement, 23-tract baseline re-derivation. |
| **G4 CLOSE REPORT** | **DONE** | this file. |

---

## Acceptance status

| id | status | note |
|---|---|---|
| **A1** every capture carries sha256 + row_count in the manifest and a census line, reproducible at gate | **PASS** | 5 capture files; all five sha256 values recomputed from disk match the manifest; all five row counts match; census table lists each. |
| **A2** EMPTY stays EMPTY with named blockers | **PASS** | SLICE-F and SLICE-H are the only EMPTY slots; `row_count=0`, no file, blocker named in manifest and §4. No value was substituted. |
| **A3** separation gate | **PASS** | all 12 manifest rows have `scope=CONTEXT`; fixed-string scan for `wvhk-k5uv`, `3723-97qp`, `it54-y4c6`, `4f2q-h3b7` over the manifest returns **0 hits**; no context file was written outside `slices/context/`. |
| **A4** no donor capture / no donor analysis / no Census API call | **PASS** | no sales/address/PTAX/roster capture, no join, no characterization; no `api.census.gov` request was made. |

---

## Captures (manifest-listed, sha-verified)

| slice | source | rows | key metric | sha256 (first 16) |
|---|---|---:|---|---|
| SLICE-E demolitions | `ydr8-5enu` | 2,010 | distinct id=2,010; distinct non-blank `pin_list`=9; blank `pin_list` rows=2,001 | `d91cae594c5e3607` |
| SLICE-G crashes | `85ca-t3if` | 46,739 | blank lat/lon in capture=0; dataset-wide null geometry=8,769 / 1,116,142 | `57661a9a82503a35` |
| SLICE-I TIF boundaries | `jkpc-3pjb` → `eejr-xtfb` | 5 | 5 districts intersect the bbox; 5 distinct `ref` | `abb89b94bee7a8b6` |
| SLICE-I TIF projects | `v3a3-hhqn` → `mex4-ppfc` | 18 | 18 distinct `id`; 5 districts, 0 outside the boundary set | `3ce7a1e78ef3b6fa` |
| SLICE-J tax-sale buyers | `55ju-2fs9` | 209 | distinct `pin`=194; distinct pin10=139; 0 outside universe | `c5e4d2652e69f911` |

Full 64-character hashes, chunk counts, and query templates are in
`source_manifest_context.csv`; the per-request trail is in `chunk-log-context.csv`.

**Geometry filters (cited, not re-derived).** Bbox `41.92,-87.67` to `41.97,-87.63`
per the stage-8 manifest convention. SLICE-E/G use explicit numeric comparisons on
`latitude`/`longitude`; SLICE-I boundaries use `intersects(the_geom, POLYGON(...))`.

**SLICE-J chunking.** 5,137-PIN universe → 500 PINs/chunk × 11 chunks (last chunk 137).
The 11 chunk query sets partition the universe exactly once; 209 rows total.

---

## Declared gaps / EMPTY slots

1. **SLICE-F EVICTIONS — EMPTY (pre-measured).** Named blocker: no eviction dataset
   exists on the Cook County open-data domain. Catalog hits are federated results from
   NYC/Maryland/Fulton/Connecticut portals; the `Cook County Evictions 6z8x-wfk4` id is a
   NYC DOI dataset. Ward-level eviction filings are not publicly machine-readable.
   Not probed further and no county-level substitute was captured (D9).
2. **SLICE-H ALDERMANIC MENU — EMPTY (attempted, ≤3 calls).** Named blocker: no
   machine-readable aldermanic-menu file located. Trail in
   `slice-h-aldermanic-menu-attempts.txt`:
   - A1 `chicago.gov/city/en/depts/obm/supp_info/aldermanic_menu.html` → **HTTP 404**.
   - A2 Socrata catalog `domains=data.cityofchicago.org&q=aldermanic menu` → **0 results**.
   - A3 Socrata catalog `...&q=menu` → unrelated top hit (Life Safety Evaluations);
     nothing matching an aldermanic menu.

---

## Ambiguities encountered (recorded, not silently resolved)

1. **TIF dataset ids are map visualizations, not data layers.** `jkpc-3pjb` and
   `v3a3-hhqn` are `assetType=map` / `displayType=visualization_canvas_map`; their
   `/resource/*.json` and `.geojson` endpoints return `[{}]` with no columns. I followed
   each view's `modifyingViewUid` to the backing tabular datasets and captured those:
   `jkpc-3pjb → eejr-xtfb` (Boundaries - TIF Districts) and
   `v3a3-hhqn → mex4-ppfc` (TIF Funded RDA and IGA Projects). The manifest keeps the
   requested map id in `dataset_id` and the resolved backing endpoint in `endpoint`, with
   the resolution stated in `query_template`. This is a substitution of representation,
   not of subject matter; it is flagged here for the orchestrator to accept or reject.
2. **"Clipped to the ward bbox" implemented as spatial intersection.** Socrata
   `within_box` tests containment and returned only 1 district. I used
   `intersects(the_geom, POLYGON(bbox))`, which returns the 5 districts that overlap the
   bbox. Geometry is captured whole (not cut at the bbox boundary), so rows can extend
   beyond the bbox; this is the "intersecting districts" reading of the charge.
3. **TIF projects have no district id.** `mex4-ppfc` carries `tif_district` as a district
   *name*, not the boundary `ref` (`T-###`). Projects were filtered by exact district
   name drawn from the captured boundary set, not by an id join.
4. **SLICE-G blank-geometry semantics.** The bbox predicate necessarily excludes rows
   with null coordinates, so blank lat/lon in the capture is 0 by construction. To honor
   D5 I also measured the dataset-wide null-geometry count (8,769 of 1,116,142) and
   recorded it in `census_context.md`. Those rows cannot be attributed to any bbox or
   ward, so they are neither geocoded nor added to the capture.
5. **`pin_list` is mostly blank in SLICE-E.** 2,001 of 2,010 demolition rows carry no
   `pin_list`. Captured verbatim and never parsed; blanks are source facts, not capture
   failures.
6. **Tax-sale `township_name` is noisy relative to the PIN prefix** (`14-` appears with
   NORTH CHICAGO, WEST CHICAGO, and LAKE VIEW). The filter is an exact 10-digit PIN match
   after removing dashes, so township labels do not affect membership. All 209 captured
   rows have a pin10 inside the ward universe (0 outside).
7. **Pre-lock probe call count exceeded the nominal ≤2 per dataset for the TIF sources.**
   Resolving map-view → backing dataset required metadata (`/api/views/...`) and catalog
   calls in addition to the `$limit=1` header probe. No bulk capture preceded the
   manifest; the manifest was on disk before the first substantive capture (probe rows
   timestamp 15:17:44Z, captures from 15:18Z).
8. **Bbox captures include parcels/crashes in wards other than 44.** This is expected
   under D10 (geospatial slices are bbox-scoped, not ward- or PIN-scoped); no PIN-subset
   falsifier is applied to E, G, or I.

---

## Measured baseline

- **Ward 44 tract universe:** re-derived from `tables/acs_2024_blockgroups.csv` (the
  53 block-group retrieval set): **23 distinct tracts**, matching the Stage 4 scout's
  geometry-correct count of 23 exactly. No difference to report.
- **PIN universe:** 5,230 rows / 5,137 distinct `pin10`, all 10-digit, 11 chunks of 500
  (last 137), partition exact — matches the donor-seat baseline.

---

## Files written (all inside `dossier-2e/slices/context/`)

| file | purpose |
|---|---|
| `source_manifest_context.csv` | G1 manifest: 5 probes, 5 captures, 2 EMPTY slots, all `scope=CONTEXT` |
| `slice-e-demolitions.csv` | SLICE-E capture (2,010 rows) |
| `slice-g-traffic-crashes.csv` | SLICE-G capture (46,739 rows) |
| `slice-i-tif-boundaries.csv` | SLICE-I boundaries (5 intersecting districts) |
| `slice-i-tif-projects.csv` | SLICE-I projects (18 rows) |
| `slice-j-tax-sale-buyers.csv` | SLICE-J tax-sale capture (209 rows) |
| `slice-h-aldermanic-menu-attempts.txt` | SLICE-H bounded-attempt trail |
| `census_context.md` | G3 census/integrity report |
| `chunk-log-context.csv` | per-request trail (slice, chunk, offset, rows, HTTP status) |
| `seat-context.log` | seat run transcript |
| `work/01_manifest.py` | universe derivation + probe + manifest skeleton |
| `work/02_capture.py` | capture engine |
| `work/03_census.py` | census/integrity verifier |
| `work/universe.json` | derived PIN universe + chunk sets (audit aid) |

## Explicitly not done

No donor parcel sales/addresses/PTAX, no historical recorder set, no Census API calls,
no eviction probing, no joins to donors, no characterization of names, no CRS
recordings-portal queries, no git operations, no writes outside `slices/context/`.
