# CLOSE — CHARGE-ATTR-PORTFOLIO-GEOGRAPHY-v1

Compute-only precinct/practitioner geography over gated artifacts. No network, no
retrieval, no characterization, no git commits, no deletions, no cleanup of inputs.

Charge file: `attribution/analysis/CHARGE-ATTR-PORTFOLIO-GEOGRAPHY-v1.md` (AMENDMENT-1
folded: A-GEO, A-BASE, A-DETERM, A-CRS, A-MANIFEST; D3 withdrawn, A-D3-INPUTS/A-CROSSWALK
recorded-not-folded).

## A0 BASELINE (first file action)

git HEAD (full sha): `05aed1f049403673e865391af609ea03de9f7803`

git status --short (verbatim at dispatch):

```
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/captures/isbe-d2-close.md
?? attribution/captures/isbe-d2-text/
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-D2EXTRACT.log
?? logs/CAP-D2EXTRACTb.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

## PRECONDITION SHA VERIFICATION (at disk, before build)

| input | measured sha256 | pinned (source) | rows | expected | result |
|---|---|---|---|---|---|
| attribution/analysis/cluster-portfolio/cluster_portfolio.csv | b76b51ee9494a260916b1a62fabd35df0731e3035bccc226e70ab2a570be21d4 | b76b51ee…21d4 (close-cluster-portfolio.md) | 4,042 | 4,042 | MATCH |
| attribution/analysis/cluster-portfolio/pin10_cluster_map.csv | e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce | e0186d2c…80ce (close-cluster-portfolio.md census) | 5,133 | 5,133 | MATCH |
| attribution/captures/geocache-cluster-addresses.csv | 82c1808ccd6999de3051fdea3f4d28dc7085d69279a3d4069725385d86dbfd1e | 82c1808c…fd1e (geocache-close.md) | 4,041 | 4,041 | MATCH |
| attribution/captures/geocache-unmatched.csv | 57f026e4148ce3752a8c355973e4c27d81f1ddac0fc0b59b5f345fdf2274d372 | 57f026e4…d372 (geocache-close.md) | 108 | — | MATCH |
| dossier-2e/dossier-work/d-ownership/owner_year.csv | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 | ba217009…3392 (close-report-d.md / verification-mechanic.md) | 407,797 | 407,797 | MATCH |
| dossier-2e/dossier-work/d-ownership/appeal_reductions.csv | 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691 | 525c5ef3…e691 (close-D3.md / close-report-d.md) | 405,582 | 405,582 | MATCH |
| attribution/behavior/practitioner_by_owner.csv | 51239c051109b96079b772bea29b9b7b95b59281dd14ad8ea7def72a8ae2a180 | 51239c05…a180 (close-report-attr-behavior.md G3) | 96,901 | 96,901 | MATCH |
| attribution/behavior/practitioner_overlap.csv | e18dcfb9e05875197ecf33b01ef0368c2a1d11b0ff943297fd122af22ace32d9 | e18dcfb9…32d9 (close-report-attr-behavior.md G4) | 401 | 401 | MATCH |

Geometry sources (the ONLY geometry inputs; never downloaded/substituted):

| input | measured sha256 | role |
|---|---|---|
| verified/stage-1/M2-precincts-2025.zip | 32eb5cfd5709902e84ae20339d4c5929865175ec48bee31d0d33068e820628fd | 2025 precinct polygons (ESRI shapefile in zip) |
| verified/stage-1/M4-ward44-boundary.geojson | cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56 | Ward 44 boundary (MultiPolygon, EPSG:4326) |

All eight gated non-geometry inputs and both geometry sources hash to their pinned /
recorded values. No mismatch → **no PRECONDITION-FAIL-STOP**. Proceeding.

## A0 ENVIRONMENT PROBE (A-GEO fold)

`~/miniconda/bin/python` — Python 3.13.13.

| lib | version | import |
|---|---|---|
| geopandas | 1.2.0 | OK |
| shapely | 2.2.0 | OK |
| pyproj | 3.8.0 | OK |

The charge's parenthetical ("geopandas available there") is now VERIFIED, not assumed.
A-GEO's shapely-only fallback lane is therefore unnecessary; the full geopandas lane runs.

---

# AMENDMENT-2 CONTINUATION (2026-11-25) — seat 2, resume after cap-kill at 30

## A0-B PRE-VERIFIED (cited, not re-probed per AMENDMENT-2)

Per AMENDMENT-2, the eight precondition sha verifications and the geopandas
1.2.0 / shapely 2.2.0 / pyproj 3.8.0 probe recorded above at this same HEAD
(`05aed1f…` → now `8e85610`, see note) stand and are CITED, not re-run. Geometry
sources unchanged (M2 zip `32eb5cfd…28fd`, M4 `cccea265…9f56`). No sha mismatch:
**no PRECONDITION-FAIL-STOP**.

> HEAD note: this continuation seat runs at `8e85610a38d030e4bc79dab9804aa48003560848`
> (the D2-EXTRACT gate commit landed after the seat-1 A0 at `05aed1f`). The eight
> input artifacts are unmodified by that commit; the seat-1 sha table remains the
> binding verification (inputs are content-addressed, not HEAD-addressed).
> `git status --short` at this seat is the workspace snapshot in the top-level
> context (`??` on the untracked analysis tree + logs; no tracked-file changes).

Working-tree additions at this seat (no tracked modifications):
`attribution/analysis/portfolio-geography/` (build script + deliverables),
`logs/CAP-PORTGEO{d,e}.log`, scratchpad. No input touched.

## D1 RESUME — PIP REBUILD (no build script survived seat-1 cap-kill)

`build_geography.py` written fresh (deterministic; stdlib + geopandas/shapely/
pyproj/matplotlib; no network). PIP run reproduced the seat-1 numbers exactly.

- Precinct geometry: 1,291 polygons (`ward_preci`,`ward`,`precinct`), EPSG:4326,
  total_bounds `[-87.940097, 41.644286, -87.524174, 42.023054]`. This extent is
  **the Chicago/Cook bounding box** used for the bbox gate (derived only from the
  gated M2 source — no external bbox assumption). Union area 598.4498 km²; sum-of-
  parts − union = 1.3e-6 km² (clean partition; no sliver/double-line artifact).
- **Axis-swap guard: 0 suspect rows** (a swapped pair would put lat in [-90,-85]
  while lon in [40,43]; count = 0). No assignment is axis-swapped.
- Bbox: matched-with-coords 3,902 → in-bbox **3,372**, out-of-bbox **530**.
  Out-of-bbox broken down by address ZIP: IL 303, **out-of-state 220**, unclassified 7
  (reconciliation note below). No out-of-bbox row forced to a precinct (R2).
- PIP in EPSG:4326 (`contains`), assignment to smallest-area containing polygon;
  distance-to-containing-boundary measured in **EPSG:26916** (A-CRS), tolerance 10.0 m.

PIP result counts (all 4,042 clusters accounted for; R2 flag-not-filter):

| pip_status | count |
|---|---|
| ASSIGNED (>10 m) | 2,345 |
| APPROX-BOUNDARY (≤10 m) | **939** |
| NOT-ASSIGNED | 758 |
| — OUT-OF-BBOX | 530 |
| — NO-GEOMATCH (108 No_Match + 31 Tie) | 139 |
| — OUTSIDE-ALL-PRECINCTS (in-bbox suburb) | 88 |
| — NO-ADDRESS (never geocoded) | 1 |

## FIRST DELIVERABLE — THE 939-WITHIN-10 m ADJUDICATION

`pip_audit.csv` written **before any other deliverable**; all 939 APPROX rows carry a
`distance_ruling` column note verbatim (RULING string, machine-checked: 939/939 non-empty).

### Full distance distribution (assigned points, n = 3,284, metres, EPSG:26916)

Deciles (quantile → m):

| p0 | p10 | p20 | p30 | p40 | p50 | p60 | p70 | p80 | p90 | p95 | p99 | p100 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.518 | 6.363 | 6.384 | 19.729 | 48.863 | 69.789 | 89.556 | 98.626 | 109.229 | 137.226 | 159.712 | 207.373 | 381.614 |

Binned counts (m):

| ≤1 | 1–2 | 2–5 | 5–10 | 10–20 | 20–50 | 50–100 | 100–250 | 250–500 | 500–1000 | >1000 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 3 | **936** | 50 | 340 | 1,000 | 949 | 6 | 0 | 0 |

Within-10 m total = **3 + 936 = 939**. Fine structure inside the ≤10 m band
(0.5 m bins): **zero** points below 4.5 m; 919 points in the 6.0–6.5 m bin;
mean of that cluster **6.374 m, std 0.013 m** (min 6.279, max 6.495), spread over
**152 distinct precincts**. Offset vectors are exactly perpendicular to the local
boundary segment (Chicago street grid → axis-aligned ±x/±y), magnitude constant.

### The two readings, stated

- **(a) Projection slip.** Would show as distances in degrees (≈1e5× too large),
  a lon/lat swap, or a wrong-units CRS. **Refuted:** distances computed in
  EPSG:26916 metres, decile curve 4.5 → 381 m is physically coherent, precinct
  union area 598.45 km² matches Chicago's land area, and the axis-swap guard
  returned 0. No CRS/units/axis defect exists in the computation.
- **(b) Genuine urban density.** Would show as a smooth, broad near-boundary
  distribution. A uniform-random control inside the precinct union (n = 83,080)
  gives **3.19 %** of points <5 m and **3.15 %** in 5–10 m (6.34 % ≤10 m). The
  observed set instead has **0.09 % <5 m** and a delta-spike: 919 points at
  6.374 ± 0.013 m. That 5-mm spread is not a density curve.

### Ruling (A-CRS mechanism: EPSG:26916, fixed 10.0 m tolerance)

**NOT a projection slip, and not random density — a rigid systematic offset.**
The 939 is real coordinate geometry: geocoded address points sit at a near-constant
**~6.37 m perpendicular offset** from the nearest precinct-boundary line (street
centerline), i.e. the address-point layer vs the boundary layer differ by a fixed
≈street-half-width offset. This is bounded, systematic, and fully inside the 10.0 m
A-CRS tolerance. Consequences applied, no re-projection or rescaling:

1. All 939 remain **assigned to their containing polygon** (the offset is toward the
   parcel side, so the containing side is the correct side) **and are FLAGGED
   APPROX-BOUNDARY** — never silently accepted as exact (charge + A-CRS).
2. The 10.0 m tolerance is **retained**; distance is reported per row in metres.
3. None is dropped: the flag is a counted column (`approx_boundary`, `pip_status`),
   and `distance_ruling` carries this ruling verbatim on every one of the 939 rows.

### Bbox reconciliation vs the gate appendix (off-manifest observation, REPORTED not acted on)

Gate appendix states "270 matched rows fall outside Chicago bounds." Measured here
with the M2-extent bbox: **530** matched rows out of bbox = 303 IL-ZIP + **220
out-of-state ZIP** + 7 unclassified. The out-of-state subset (220+7 = 227) is the
nearest analogue to the appendix's 270; the residual is IL-ZIP mailings that lie
outside the rectangular M2 extent (suburbs — Evanston, Skokie, Northbrook, …) and
outside the Chicago precinct polygons, correctly excluded from a Chicago-precinct
PIP. The figure is recorded, not reconciled away, and the bbox-exclusion lane is a
counted column (`in_bbox=FALSE`, 530 rows), never a silent drop.

## CHECKPOINT — first deliverable (adjudication + pip_audit.csv)

- `pip_audit.csv` — 4,042 data rows × 11 columns: `cluster_id, match_status, in_bbox,
  precinct_id, pip_status, not_assigned_reason, distance_to_boundary_m,
  approx_boundary, distance_ruling, lon, lat`. All 4,042 clusters present (no drop);
  939 approx rows carry the ruling verbatim; 3,284 precinct assignments.
- `build_geography.py` — written (deterministic; phase `pip` produced only pip_audit.csv).
- usage-turns: 14 / cap 60. usage-estimate: ~150k tokens. burn-rate: within cap; no
  CAP-BREACH-STOP. Proceeding to rollup + choropleths + D2.

## D1 DELIVERABLE — PRECINCT ROLLUP + CHOROPLETHS

`precinct_rollup.csv` — **1,291 rows** (one per 2025 precinct; the whole universe, so
absence is reported not dropped, R6). Columns: `precinct_id, pin10_count,
cluster_count, reduction_certified_dollars, owner_string_count, in_ward44, data_status`.
A-BASE fold: `in_ward44` = TRUE when the precinct polygon intersects
M4-ward44-boundary.geojson (area > 0); **36 precincts** are in Ward 44.

- `data_status`: **DATA 271 / NO-DATA 1,020** (1,020 precincts carry 0 assigned
  owner-mailing addresses — grey on the choropleths; first-class NOT-DATA, never
  improvised).
- Additive reconciliation (exact, R2/R5):
  - Σ `reduction_certified_dollars` over precincts = **$461,887,549.00** =
    the assigned-cluster subset.
  - Citywide cluster sum = **$661,124,417.00** (matches the cluster-portfolio close).
  - Unassigned (OUT-OF-BBOX + OUTSIDE-ALL-PRECINCTS + NO-GEOMATCH) = **$199,236,868.00**;
    reported, never forced into a precinct.
  - Σ `cluster_count` = **3,284** (= PIP assigned); Σ `pin10_count` = **3,909**.
- `owner_string_count` is the **distinct union** of exact owner strings across the
  precinct's clusters (not a sum of per-cluster `owner_name_count`, which would
  double-count cross-cluster owners).
- `pin10_count` and `reduction_certified_dollars` are additive across clusters (each
  pin/dollar belongs to exactly one address cluster); the **non-additivity is in the
  co-owner aggregate** (`owner_name_count`, R4) and is handled as a distinct union.
- Geography caveat carried verbatim (R1): the precinct is that of the **owner's
  mailing address**, not the parcel/property.

Choropleths (2025 precincts, rendered in EPSG:4326, distance logic in EPSG:26916):

- `precinct_choropleth_reduction.png` — `reduction_certified_dollars`; NO-DATA grey;
  colorbar legend $; title denominator "assigned subset $461,887,549.00 across 271
  precincts; grey = NO-DATA (1,020 precincts)".
- `precinct_choropleth_owner_count.png` — distinct owner strings; NO-DATA grey;
  colorbar legend; denominator "31,294 owner-string-per-precinct occurrences across
  271 precincts".
- **VISION-CHECKED (both files opened and inspected):** colorbar + units present on
  each; grey NO-DATA legible as a distinct category; precinct boundary lines legible
  across the city; title/denominator readable. File-size checks were NOT used.

### CHECKPOINT — D1 deliverables

- `precinct_rollup.csv` — 1,291 data rows × 7 columns; reconciles exactly
  (Σ$ = $461,887,549.00; Σclusters = 3,284; Σpins = 3,909; DATA/NO-DATA = 271/1,020).
- Two PNGs written and vision-checked.
- usage-turns: 19 / cap 60. usage-estimate: ~200k tokens. burn-rate < cap; no
  CAP-BREACH-STOP at the D2 boundary.

## D2 DELIVERABLE — PRACTITIONER GEOGRAPHY

`practitioner_geography.csv` — **528 rows** = **401 IN-OVERLAP** (all
`practitioner_overlap.csv` keys) **+ 127 BY-OWNER-ONLY** (present in
`practitioner_by_owner.csv`, absent from overlap), counted separately by the `cohort`
column, never merged into the 401. (401 + 127 = 528 distinct `practitioner_key`.)

Join method (D2.1): every one of the **27,818** distinct `owner_name` in
`practitioner_by_owner.csv` matches a cluster `owner_names` member **exactly**
(27,818/27,818; 0 unmatched). A practitioner's geography = union over its owner
strings of those owners' clusters. Columns: `practitioner_key, cohort,
attorney_lastname_as_filed, attorney_firmname_as_filed, agent_name_as_filed,
role_class, distinct_owner_strings, distinct_pin10s, distinct_clusters,
distinct_clusters_not_assigned, distinct_precincts, owner_row_count,
decision_row_count_nonadditive, win_count_nonadditive, flat_count_nonadditive,
loss_count_nonadditive, nonadditive_note`.

- `distinct_owner_strings` reproduces the overlap file exactly (e.g. JACOBS 4,708;
  FIELD & GOLDBERG 4,133).
- `distinct_pin10s` / `distinct_clusters` are **cluster-membership** counts (all pins
  in the union of the owners' clusters, including co-owned pins). They therefore
  exceed the overlap file's direct-owner pin count (JACOBS 675 vs overlap 195) by
  design — that is what "union of their owners' clusters" means. Recorded, not a
  defect.
- Decision columns are **NON-ADDITIVE** and named with the `_nonadditive` suffix; the
  verbatim `nonadditive_note` ("...owner-sum 18508615 pairs vs 162767 distinct
  decisions") is carried on every row. A co-owner figure is never presented as a
  person's total (R4).

### Concentration census (counts only)

- Practitioners operating in **≥2 precincts: 389 / 528** (73.7%).
- **Max spread overall = 139 precincts** — key `' | '` (attorney lastname and firm
  both blank as filed; 12,419 by-owner rows; 10,691 owner strings; BY-OWNER-ONLY
  cohort). This is the blank-name bucket, carried verbatim and flagged as such; its
  owner list (10,691 strings) is written to `maxspread_owner_list.txt` (verbatim).
- **Max spread among named practitioners = 100 precincts** — `MORAN | SCHMIDT SALZMAN
  & MORAN, LTD.` (631 owner strings; IN-OVERLAP). Its owner list is also in
  `maxspread_owner_list.txt` (verbatim).
- Both are reported; R1 — no characterization of either beyond the filed strings.

### CHECKPOINT — D2 deliverable

- `practitioner_geography.csv` — 528 data rows × 17 columns (401 IN-OVERLAP + 127
  BY-OWNER-ONLY); `maxspread_owner_list.txt` — 11,326 lines (verbatim owner lists).
- usage-turns: 21 / cap 60. usage-estimate: ~225k tokens. burn-rate < cap; no
  CAP-BREACH-STOP at the census/determinism boundary.

## CENSUS

### sha256 of deliverables (run 1 == clean-dir run 2, byte-identical)

| deliverable | sha256 | data rows |
|---|---|---|
| pip_audit.csv | 0cddeea38ef22e5df8d20e40fb8585691c41b4504fc45a8b0673d7f61831d9ae | 4,042 |
| precinct_rollup.csv | 6e3e0c235a7479a1ee69d671cf6fbc11e35a8e58a06e13703c8c9449cd1e480c | 1,291 |
| practitioner_geography.csv | ee8361283590b80fd7903d885728c7128dc75e3b6a94d023a5bb7af4a2601ede | 528 |
| maxspread_owner_list.txt | af1f0610b4cf83dba77ee021d0cfa7fd1f58420e971e52464c46f956a319d9c9 | 11,326 lines |
| precinct_choropleth_reduction.png | 7d13ce15dfa30858de16bdcefc05c86241eb143fecba70bc4c3e1528504b813f | — |
| precinct_choropleth_owner_count.png | 7f086cb397a4679b25aa59ca2bf051fe31746af186387b36f30319ab18b41e40 | — |
| build_geography.py | b74bfa4226de73650635bd75973b0680e3c363e17d8084f5995b65729f330d83 | — |

### PIP audit counts (machine-checked from pip_audit.csv)

| bucket | count |
|---|---|
| total clusters | 4,042 |
| ASSIGNED (>10 m) | 2,345 |
| APPROX-BOUNDARY (≤10 m) | 939 |
| NOT-ASSIGNED total | 758 |
| — OUT-OF-BBOX | 530 |
| — NO-GEOMATCH (No_Match 108 + Tie 31) | 139 |
| — OUTSIDE-ALL-PRECINCTS (in-bbox, no city polygon) | 88 |
| — NO-ADDRESS (never geocoded) | 1 |
| axis-swap-suspect rows | 0 |

match_status: Match 3,902 / No_Match 108 / Tie 31 / NOT-GEOCODED 1 (sum 4,042).

### Determinism (A-DETERM)

Re-ran the full build to a **clean** output directory with a fresh geometry extract.
Result: **all four text outputs byte-identical** (`cmp` IDENTICAL: pip_audit.csv,
precinct_rollup.csv, practitioner_geography.csv, maxspread_owner_list.txt) **and both
PNGs byte-identical** (sha equal, matplotlib metadata suppressed via
`metadata={'Software': None, 'Creation Time': None}`). No metadata-vs-pixel residual,
no data non-determinism.

## SOURCE MANIFEST (A-MANIFEST fold)

Appended **7 rows** with slice_id `PORTGEO-CAP` to `dossier-2e/slices/source_manifest.csv`
(one per output file + the build script) at 2026-11-25T18:10:55Z, schema per that file
(`slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count`);
scope `GEO`, dataset `compute-only`. Append-only; no other file outside the output tree
was touched.

## FINAL CHECKPOINT — burn / cap

- All six charge deliverables present under `attribution/analysis/portfolio-geography/`
  plus build script, max-spread owner list, and this close.
- Inputs unmodified: all eight gated inputs + both geometry sources consumed read-only;
  the only write outside the tree is the mandated manifest append.
- usage-turns: 22 / cap 60. usage-estimate: ~230k tokens. burn-rate < cap; **no
  CAP-BREACH-STOP**.
- No network. No git commits. No deletions. No off-manifest findings acted on (the bbox
  270→530 discrepancy is REPORTED above, not acted on).

## VERDICT

**GEOGRAPHY-CLEAN** — preconditions sha-verified (cited from seat-1 A0, no mismatch);
every one of 1,291 precinct rows carries a value or explicit NO-DATA; PIP audit complete
and counted (4,042 clusters, 0 axis-swap); the 939-within-10 m question adjudicated to a
rigid ~6.37 m offset (not a projection slip) and the ruling carried verbatim on all 939
`pip_audit.csv` rows; both PNGs vision-checked; determinism pass (CSV byte-identical,
PNG byte-identical).
