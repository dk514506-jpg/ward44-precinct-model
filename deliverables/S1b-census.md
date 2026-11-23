# S1b CENSUS — legacy→current precinct crosswalk derivation

Seat: Stage 1b derivation. Manifest: `manifests/stage-1b-manifest.md` (locked 2026-11-23).
Run date: 2026-11-23. No network access was used or needed; all inputs read from the pinned
`verified/stage-1/` copies.

## Inputs (pinned, verified at read)

| Item | File | sha256 (prefix / full checked) |
|------|------|--------------------------------|
| M3 legacy precincts | `M3-precincts-2013-2022-LEGACY.zip` | `6059cfda3bd81d8d…` ✓ |
| M1 current precincts | `M1-precincts-2023-2024.zip` | `989f6930ae4fed30…` ✓ |
| M5 census blocks 2020 | `M5-census-blocks-2020.csv` | `fe280065fec35e65…` ✓ |

Full sha256 values recorded in `deliverables/S1-census.md`; all match the manifest prefixes.
Tooling: `~/miniconda/bin/python` — geopandas 1.2.0, shapely 2.2.0, pandas 2.3.3, pyproj 3.8.0.
Scratch: `raw/stage-1b-scratch/` (unzipped M1/M3, `derive_crosswalk.py`, `results.json`); not cleaned.

## Method (as executed)

1. **Unzip.** M1 and M3 extracted into `raw/stage-1b-scratch/m1/` and `.../m3/` (5 shapefile
   parts each; complete sets).
2. **Load + CRS.** `geopandas.read_file`. M3 = EPSG:4326, M1 = EPSG:4326 — **identical**, so no
   alignment reprojection was performed.
3. **Ward 44 selection.** Legacy: filter `ward==44` AND `full_text` startswith `'44'` → **41**
   features (`44001`–`44041`), each key distinct. Current: see **Deviation D1** — the destination
   layer is the full citywide M1 layer (1,291 features), not a ward-44-only subset.
4. **Equal-area overlay.** Both layers reprojected to **EPSG:32616** (UTM zone 16N; central
   meridian 87°W, Chicago ≈ 87.65°W, so scale distortion is negligible). Pairwise polygon
   intersection areas computed for every legacy×current pair with non-empty intersection:
   192 raw pairs. `raw_weight = overlap_area_m2 / legacy area` (legacy area measured from the
   projected geometry, not from the DBF `shape_area`). Pairs with `raw_weight > 0.001` kept:
   **73 kept**, 119 dropped (11 with exactly zero area). **Dropped mass = 124.43 m²
   = 0.0027% of the legacy W44 union area (4,588,536.6 m²).**
5. **Normalization.** Weights renormalized per legacy precinct to sum to 1.0.
   Max |sum−1| **before** normalization = **0.055824** (all of it precinct 44003, see D4);
   **after** normalization = **1.11e-16** (machine zero); CSV round-trip = 4.5e-13.
6. **Sanity checks.** (a), (b), (c) below.
7. **Output.** `tables/crosswalk_legacy_to_2023.csv`, columns exactly
   `legacy_full_text,new_ward_precinct,overlap_area_m2,weight,rank`; 73 rows; 41 legacy
   precincts; rank = weight rank within legacy precinct, 1 = largest. `overlap_area_m2` is the
   raw projected intersection area (not renormalized); `weight` is the normalized share.

## Deviations

**D1 — destination layer not restricted to Ward 44 (method step 3).**
The literal instruction ("clip both to Ward 44") makes the manifest's own acceptance criteria
unsatisfiable because the 2022 remap moved territory **out of** Ward 44. Under a W44-only current
layer, measured directly:
- legacy 44002 has **100.000%** of its area outside the current W44 precinct union (it is now
  current precinct **32005, ward 32**); it would produce **no output row**;
- coverage would fall to 37.9% (44030), 46.5% (44016), 59.2% (44025), 91.2% (union);
- only 40 of 41 legacy precincts could appear.

Since the acceptance gate requires all 41 legacy precincts present with weights ~1 and ≥99%
area assignment, the current M1 layer is used **citywide** as the destination, while the legacy
M3 side **is** restricted to W44. Consequence: **5 output rows (of 73) point to non-W44 current
precincts**, for 4 legacy precincts:

| legacy_full_text | new_ward_precinct | overlap_area_m2 | weight | rank |
|---|---|---|---|---|
| 44002 | 32005 | 144,684.97 | 1.000000 | 1 |
| 44016 | 47022 | 81,358.19 | 0.534875 | 1 |
| 44025 | 46009 | 48,245.99 | 0.356973 | 2 |
| 44025 | 47022 | 6,937.68 | 0.051332 | 3 |
| 44030 | 47022 | 101,093.08 | 0.621008 | 1 |

All other 37 legacy precincts map only to W44 current precincts. Destination wards present in
the output: **32, 44, 46, 47**. This is the remap, not a join error; flagged here per standing
rule 3.

**D2 — invalid geometry repair.** M1 contains 2 invalid geometries (`41001`, `41004`, both
ward 41, outside W44); repaired with `shapely.make_valid` before overlay. M3 has 0 invalid
geometries. No W44 geometry was altered.

**D3 — block cross-check assignment domain.** M5 `ward==44` blocks are assigned by
`representative_point()`; 43 of 367 points fall outside the legacy W44 union (see (c)). This is
a property of block/ward assignment, not a filter: the 367 M5 ward-44 blocks total 5.48 km² of
block area versus 4.59 km² of legacy W44, i.e. blocks are assigned to ward 44 while extending
beyond it. Not tuned.

**D4 — M1 coverage slivers (finding, not a method change).** The pinned current M1 layer leaves
**20,914 m²** uncovered inside the legacy W44 footprint — four slivers at
(-87.63584, 41.94518), (-87.63367, 41.93947), (-87.63050, 41.93362) and one 1.7 m² fragment,
all in community area 6 (Lake View, ZIP 60657), inside the M4 ward boundary (99.94%). Sampled
hole points are contained by **no** M1 precinct; nearest precincts are 5–8 m away, i.e. narrow
gaps between precinct polygons. 19,485 m² of this lies under legacy **44003**, which is the sole
reason check (a) is not met there (94.42% assigned). Excluding the uncovered sliver, 44003 is
100% assigned. No filling, snapping, or tuning was applied.

## Sanity checks (measured, not tuned)

### (a) Every legacy precinct assigns ≥99% of its area
**FAIL for 1 of 41.** Assigned fraction = sum of kept intersection areas / legacy projected area:

- 44003: **0.944176** (19,485 m² of its area falls in the M1 coverage slivers, D4)
- All other 40: ≥ 0.993603 (min non-failing = 44007 at 0.993603; next 44025 0.999501,
  44023 0.999603, 44019 0.999816)
- Minimum = 0.944176; the threshold-drop itself removed only 124 m² (0.0027% of union), so the
  44003 shortfall is **not** a threshold artifact.

### (b) Every current precinct receives mass from ≥1 legacy precinct
**PASS for Ward 44; documented extension outside it.**
- 24 current precincts receive kept mass: **all 21 W44 current precincts** (`44001`–`44021`) plus
  `32005`, `46009`, `47022` (receivers required by D1). Missing W44 receivers: **none**.
- Non-receiving current precincts are the remaining 1,267 citywide precincts, which have no
  legacy-W44 territory; they are out of scope by construction.

### (c) Block-level cross-check (M5, `ward==44`)
Method: each block's representative point assigned to a legacy precinct and a current precinct
(`sjoin`, `within`); per legacy precinct compare the **area-dominant** new precinct (rank 1)
with the **block-count-dominant** new precinct.

- Blocks in scope: **367**; assigned to a legacy precinct: **324** (43 unassigned, D3);
  assigned to a current precinct: **367** (0 unassigned).
- Legacy precincts compared: **41** (all have ≥1 assigned block).
- **Agreement: 36 / 41 = 87.8%.**

Disagreements (chosen margin visible):

| legacy | area-dominant (weight, blocks) | block-dominant (weight, blocks) | note |
|---|---|---|---|
| 44003 | 44003 (0.5013, 4) | 44012 (0.4987, 5) | near-tie split, 50.1/49.9 |
| 44005 | 44017 (0.5009, 1) | 44006 (0.4991, 2) | near-tie split, 50.1/49.9 |
| 44015 | 44015 (0.9314, 2) | 44012 (0.0686, 2) | block counts tied 2–2; sort tie-break, not real disagreement |
| 44016 | 47022 (0.5349, 4) | 44016 (0.4651, 8) | remap split, block mass concentrates in-W44 |
| 44030 | 47022 (0.6210, 4) | 44016 (0.3790, 7) | remap split, mirror of 44016 |

Interpretation: all five are split legacy precincts (or a 2–2 tie); none indicates a geometry
join failure. The check was reported as measured and not used to change any weight.

## Output

- Path: `tables/crosswalk_legacy_to_2023.csv`
- Rows: **73** data rows (+ header). Columns exactly: `legacy_full_text`, `new_ward_precinct`,
  `overlap_area_m2`, `weight`, `rank`.
- Legacy precincts: **41/41** present; every weight column sums to 1.0 (max deviation after
  normalization 1.1e-16; CSV round-trip 4.5e-13).
- No duplicate (legacy, current) pairs; ranks contiguous 1..n and ordered by descending weight.
- Destination ward composition: 68 rows to W44 precincts, 5 rows to wards 32/46/47 (D1).
- sha256:

```
eb4a1f0083c82996eebf7a3edd2894a3ede7bef0c7a51baf2fd15c1414740cf9  tables/crosswalk_legacy_to_2023.csv
```

## Declared gaps / limitations (never backfilled)

1. Legacy area outside the current M1 precinct coverage (20,914 m², D4) has no destination and is
   renormalized away. One legacy precinct (44003) therefore falls below 99% in check (a).
2. `rank` is defined by area weight; in near-tie splits (44003, 44005) rank 1 vs 2 is decided by
   <0.3% of area and should not be read as a hard boundary.
3. M5 block `ward` vintage is not asserted here; block points that fall outside the legacy union
   are dropped from check (c) rather than reassigned.
4. No mapping of legacy precinct *votes* onto current precincts was performed — this is a
   geographic crosswalk only, as specified.

S1B-OK
