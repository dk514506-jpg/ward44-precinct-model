# S7 FOLD CENSUS — canonical precinct model assembly

Manifest: `manifests/stage-7-manifest.md` (locked 2026-11-23).
Run date: 2026-11-23. Tooling: `~/miniconda/bin/python` (pandas, geopandas, matplotlib Agg).
Network: none used. This census is append-only: skeleton first, one section per fold output,
close marker `S7-OK` last.

## Status board

| output | file | status |
|---|---|---|
| F1 | `tables/w44_precinct_master.csv` | **DONE** — 21 rows × 92 cols |
| F2 | `tables/w44_acs_precincts.csv` | **DONE** — 21 rows × 24 cols |
| F3 | `tables/w44_signals_precincts.csv` | **DONE** — 21 rows × 16 cols |
| F4 | `tables/w44_institutions.csv` | **DONE** — 42 rows × 8 cols |
| F5 | `maps/render_map.py` + 5 PNGs | **DONE** — 5 PNGs + test render, PIL-verified |

## Inputs consumed (pinned)

| item | path | role |
|---|---|---|
| M1 | `verified/stage-1/M1-precincts-2023-2024.zip` | 2023/24-era precinct geometry |
| M2 | `verified/stage-1/M2-precincts-2025.zip` | 2026-era precinct geometry |
| M4 | `verified/stage-1/M4-ward44-boundary.geojson` | ward outline |
| M5 | `verified/stage-1/M5-census-blocks-2020.csv` | block substrate for BG polygons |
| crosswalk | `tables/crosswalk_legacy_to_2023.csv` | legacy 2019 allocation |
| E1/E2/E3/E4/E6/E7 | `verified/stage-2/` | election returns |
| BCH | `tables/bch_2024_w44_post.csv` | 2024 BCH precinct Yes/No |
| 2026 | `tables/referenda_2026_wide.csv`, `schoolboard_2026_precincts.csv`, `turnout_2026_precincts.csv` | 2026 results/turnout |
| ACS | `tables/acs_2024_blockgroups.csv` | 53 block groups |
| signals | `verified/stage-5/R1..R7` | municipal signals |
| institutions | `deliverables/S6-scout.md` | boundary descriptions |
| swing | `tables/swing_bch_to_surcharge.csv` | BCH→surcharge swing |

## Method rules applied

- Join key throughout: `ward_precinct` (integer `ward*1000 + precinct`; 44001–44021 for W44).
- Legacy 2019 joins ONLY through `tables/crosswalk_legacy_to_2023.csv` weights; every legacy column flagged.
- M1 geometry for 2023/24-era columns; M2 geometry for 2026-era columns; recut flag on 44004/44008.
- Apportioned values labeled `_est` (ESTIMATE); measured values `_measured` or unlabeled-but-sourced in the
  per-column source table below.
- Row counts and unmatched keys reported at every join; unmatched is a finding, never a fix.

---

## F1 — `tables/w44_precinct_master.csv` (21 rows × 92 cols)

### Method

One row per current precinct `44001`–`44021`, key `ward_precinct = ward*1000 + precinct`.
The row key is the 2026-era M2 precinct set; 2023/24-era election columns are measured on M1
(the geometry generation is recorded per column-group below). Legacy 2019 columns are allocated
through `tables/crosswalk_legacy_to_2023.csv` only. Percent columns are computed from the
displayed vote counts (two-way where the column name says so); no votes are imputed.

### Joins and counts

| join | input rows | W44 rows | matched | unmatched | result |
|---|---:|---:|---:|---:|---|
| precinct set M2 | 1,291 | 21 | 21 | 0 | 21/21 keys 44001–44021 |
| crosswalk → current receivers | 73 pairs / 41 legacy | 73 → 24 current | 24/24 current | 0 W44 | all 21 W44 current precincts receive legacy mass |
| E1 2023 aldermanic | 22 lines | 21 | 21/21 | 0 | unopposed; Lawson 100% |
| E2 2023 mayoral runoff | 1,292 lines | 21 | 21/21 | 0 | no aldermanic runoff in W44 |
| E4 2024 GE summary (`EISContestID=0`) | 503,131 lines | 21 | 21/21 | 0 | ballots + registration |
| E4 president (`120`) | 126 W44 rows | 21 | 21/21 | 0 | Harris / Trump |
| E4 US Congress (`290`) | 84 W44 rows | 21 | 21/21 | 0 | Quigley / Hanson (5th) |
| E4 state representative (`1480/1490/1500`) | 71 W44 rows | 21 | 21/21 | 0 | 2 precincts (44012, 44016) report two contests; higher-valid-vote contest used |
| BCH 2024 POST | 21 | 21 | 21/21 | 0 | Yes/No |
| 2026 turnout | 1,291 | 21 | 21/21 | 0 | registered/ballots |
| 2026 referenda wide | 1,291 | 21 | 21/21 | 0 | six measures |
| 2026 school-board President (`121`) | 7,921 candidate-rows | 84 rows / 21 precincts | 21/21 | 0 | 4 candidates per precinct |
| E6 2019 aldermanic (LEGACY) | 41 legacy | 41 legacy | 41/41 via crosswalk | 0 | allocated, flagged |
| E7 2019 mayor (LEGACY) | 2,069 citywide; 41 W44 legacy | 41 legacy | 41/41 via crosswalk | 0 | allocated, flagged |

All joins are 1:1 or many-to-one on `ward_precinct`; no key is dropped. Row count is 21,
0 duplicate keys, 0 unmatched W44 keys.

### Legacy 2019 allocation

For each current precinct *p*: `alloc_votes_c = Σ_l weight(l→p) × votes_c(l)`;
`alloc_total_p = Σ_l weight(l→p) × total(l)`; share `= alloc_votes_c / alloc_total_p`.
This is an area-weight vote allocation, **ESTIMATE(crosswalk area weights, legacy geography)**.

| quantity | value |
|---|---:|
| E6 legacy W44 total (41 precincts) | 15,105 |
| E6 allocated mass into current W44 precincts | 14,088.856 (93.27%) |
| E7 legacy W44 total (41 precincts) | 15,352 |
| E7 allocated mass into current W44 precincts | 14,324.939 (93.31%) |

The shortfall is the remap, not a join failure: legacy `44002` maps 100% to current `32005`
(ward 32); parts of legacy `44016/44025/44030` map to `46009/47022` (wards 46/47) — all
recorded in S1b-census D1. No W44 legacy precinct allocates zero mass.

### Column source attribution (all 92 columns)

| columns | source / derivation |
|---|---|
| `ward_precinct`, `ward`, `precinct` | derived precinct key; M1 and M2 both carry 44001–44021, 21/21 |
| `geom_gen_2023_24` | constant `M1` (2023-24 precinct shapefile) |
| `geom_gen_2026` | constant `M2` (2025- precinct shapefile) |
| `legacy_flag_2019` | constant `Y` (all 2019 columns are legacy-allocated) |
| `reg_2024_primary`, `ballots_2024_primary` | `tables/bch_2024_w44_post.csv` `registered`,`ballots` (March 2024 primary; S2d shows these reproduce E3 21/21) |
| `reg_2024_general`, `ballots_2024_general` | E4 `EISContestID=0` summary rows: `Registration`,`VoteCount` |
| `reg_2026`, `ballots_2026` | `tables/turnout_2026_precincts.csv` |
| `ald_2023_ballots` | E1 `total` (ballots on the aldermanic contest) |
| `ald_2023_lawson_votes` | E1 `BENNETT R. LAWSON` |
| `ald_2023_lawson_pct` | computed `lawson/total` |
| `runoff_2023_ballots` | E2 `total` (May 2023 mayoral runoff) |
| `runoff_2023_johnson`, `runoff_2023_vallas` | E2 `BRANDON JOHNSON`,`PAUL VALLAS` |
| `runoff_2023_johnson_pct`, `runoff_2023_vallas_pct` | computed `candidate/total` |
| `ge_2024_president_harris`, `..._trump`, `..._pct` | E4 contest `120`; pct = two-way share |
| `ge_2024_usrep_quigley`, `..._hanson`, `..._pct` | E4 contest `290` (5th Congress); pct = two-way share |
| `ge_2024_state_rep_contest` | E4 contest id (`1480`/`1490`/`1500`) chosen per precinct |
| `ge_2024_state_rep_winner`, `..._winner_pct` | top candidate in that contest; pct of valid candidate votes (under/over excluded) |
| `bch_2024_yes`, `bch_2024_no`, `bch_2024_yes_pct`, `bch_2024_no_pct` | `tables/bch_2024_w44_post.csv`; pct of Yes+No |
| `m203_*` … `m208_*` (24 cols: yes,no,yes_pct,no_pct each) | `tables/referenda_2026_wide.csv` `yes_203/no_203` … `yes_208/no_208`; pct of Yes+No; **UNOFFICIAL** |
| `sbp_2026_dominguez`, `..._biggs`, `..._revuluri`, `..._henderson` (+ `_pct`) | `tables/schoolboard_2026_precincts.csv` contest `121`; pct of total candidate votes |
| `sbp_2026_total_candidate_votes` | sum of the four candidate votes |
| `legacy_2019_ald_total_est` | E6 totals × crosswalk weights (ESTIMATE) |
| `legacy_2019_ald_{tunney,baidas,shydlowski}_pct_est` | E6 allocated candidate shares (ESTIMATE) |
| `legacy_2019_mayor_total_est` | E7 totals × crosswalk weights (ESTIMATE) |
| `legacy_2019_mayor_{joyce,vallas,wilson,preckwinkle,daley,mccarthy,chico,mendoza,enyia,ford,sales_griffin,lightfoot,fioretti,kozl}_pct_est` | E7 allocated candidate shares (14 candidates; ESTIMATE) |
| `flag_recut_2025` | `Y` for 44004/44008 only (M1↔M2 bbox change, S1-census) |
| `flag_44008_reg_ballots_anomaly` | `Y` for 44008 only (2026 registration 736 vs ballots 1,220) |
| `flag_2026_ballots_gt_registered` | computed from `reg_2026`/`ballots_2026` (`Y` for 44008 only) |
| `flag_2024ge_ballots_gt_registered` | computed from `reg_2024_general`/`ballots_2024_general` (`Y` for 44006, 44014, 44020, 44021) |
| `flag_2024primary_ballots_gt_registered` | computed from BCH registered/ballots (`Y` for none) |

### F1 aggregate checks (pooled, not mean of shares)

| quantity | value |
|---|---:|
| 2023 aldermanic ballots (E1) | 12,667 |
| 2023 mayoral runoff ballots (E2) | 18,319 |
| 2024 GE ballots (E4) | 31,253 |
| 2024 primary ballots (BCH table) | 11,562 |
| BCH 2024 Yes / No | 5,484 / 5,207 (51.30% Yes) |
| 2024 GE President Harris / Trump | 26,437 / 3,706 |
| 2024 GE US Congress Quigley / Hanson | 25,791 / 4,172 |
| 2026 registered / ballots | 31,844 / 24,096 |
| 2026 measure 203 Yes/No | 17,540 / 5,579 (75.87%) |
| 2026 measure 204 Yes/No | 14,592 / 8,156 (64.15%) |
| 2026 measure 205 Yes/No | 13,692 / 8,933 (60.52%) |
| 2026 measure 206 Yes/No | 20,464 / 2,671 (88.45%) |
| 2026 measure 207 Yes/No | 17,782 / 5,146 (77.56%) |
| 2026 measure 208 Yes/No | 18,468 / 4,475 (80.50%) |
| 2026 school-board President candidate votes | 19,883 |

### F1 findings (reported, not adjusted)

1. **2024 general ballots > registration in 4 precincts** (input condition in E4, not a fold
   error): 44006 1,295/1,282; 44014 1,665/1,626; 44020 1,047/1,017; 44021 1,768/1,721.
   Flagged in `flag_2024ge_ballots_gt_registered`; percentages use vote counts only.
2. **44008 registration anomaly**: 2026 registered 736 vs ballots 1,220 (ratio 1.658),
   flagged; 2024 registration was 1,483 and the 2025 recut moved territory *into* pct 8, so
   the registration slot is unreliable (S-swing census §5). No percentage depends on it.
3. **Recut**: 44004 and 44008 changed geometry between M1 and M2; their 2023/24 columns are
   M1-measured and 2026 columns M2-measured. Flagged; not adjusted.
4. **E1 2023 aldermanic is unopposed** (Lawson 12,667/12,667); the ballot column is still a
   valid ballot base. E2 is the **mayoral** runoff — there was no W44 aldermanic runoff.
5. **State-representative contest split**: 44012 and 44016 each report two state-rep
   contests in E4; the higher-valid-vote contest is used and the contest id is carried in
   `ge_2024_state_rep_contest`.
6. **2019 shares are ESTIMATE**, not measured on current ground; legacy territory that left
   W44 is excluded (see allocation table). Every legacy column ends `_est`.

### F1 sha256

```
56bf77016501732aba70ebbc5c921cc43713d8d575724baceb6827ff101e5778  tables/w44_precinct_master.csv
```

---

## F2 — `tables/w44_acs_precincts.csv` (21 rows × 24 cols)

### Method (Stage 1b area-overlap, BG version)

1. `M5-census-blocks-2020.csv` (38,784 blocks) → `block group = block_full[:12]`; dissolve
   blocks by BG into **2,172** BG polygons (no invalid geometry).
2. The 53 ACS BGs (`tables/acs_2024_blockgroups.csv`) all match an M5 BG: **53/53 matched,
   0 unmatched**.
3. Project BGs, M1 W44 precincts, and M4 ward to **EPSG:32616**.
4. For each BG: `ward_share = area(BG ∩ M4)/area(BG)`. For each M1 precinct *j*:
   `a_j = area(BG ∩ precinct_j)`; normalized weight `w_j = a_j / Σ_j a_j`.
   **Allocated value = BG value × ward_share × w_j.**
5. Derived counts/tenure/education/units are sums of the allocated BGs. Medians are
   **area-weighted medians of BG medians** (sentinels excluded), not true precinct medians.
6. Every apportioned/derived column carries the `_est` suffix; `geom_gen = M1`.

### Weights and mass conservation

| check | result |
|---|---|
| BGs touching ward | 51 / 53 |
| BGs with zero ward area | 2 — `170310604003`, `170318319002` (retained, zero weight) |
| BGs materially straddling (ward_share < 0.999) | 9 (matches S4-scout §2b) |
| BGs with any fractional share at 1e-12 | 21 (12 are floating-point edge slivers) |
| max precincts per BG | 7 (matches scout's measured max 7) |
| per-BG normalized weight sum | 1.0 exactly (max deviation 0.0) |
| per-BG mass checks (non-null count vars) | 742 |
| **max per-BG mass conservation deviation** | **4.37e-16** (requirement ≤1e-6) |
| BG∩M4 area union | 4.385355 km² vs M4 4.410298 km² = **99.434%** coverage |
| population 53-BG total | 66,065 |
| population apportioned to precincts | 57,491.552 (expected 57,491.552; dev 6.3e-9 = output rounding) |
| households apportioned | 34,222.277 |
| units apportioned | 36,380.046 |
| pooled renter share / bachelor+ share | 0.6797 / 0.7675 |

**Geometry residual (finding, not tuned).** Σ precinct intersections can differ from
`BG ∩ M4` where M1 precinct polygons and the M4 ward line do not coincide. Worst BG
`170310633032`: +9.887% (precinct intersections exceed BG∩M4); next `170310633023` −0.725%.
Normalization redistributes this residual within the BG and preserves the per-BG total
exactly; the residual is declared, not hidden.

### Columns (24)

`ward_precinct`, `geom_gen`, `acs_bg_count`, `population_est`, `households_est`,
`owner_households_est`, `renter_households_est`, `renter_share_est`, `edu_25plus_est`,
`bachelor_plus_est`, `bachelor_plus_share_est`, `median_hh_income_est`,
`median_gross_rent_est`, `units_total_est`, and ten `unit_share_*_est` columns
(1-detached, 1-attached, 2 units, 3–4, 5–9, 10–19, 20–49, 50+, mobile, boat/RV/other).
All `_est` columns are ESTIMATE; no column is presented as a measured count.

### Sentinel handling

ACS NA sentinels (`-666666666`) are excluded from the weighted medians, not summed. Affected:
income in 3 BGs (`170310619024`, `170310632001`, `170310633013`), rent in 2
(`170310605001`, `170310619024`). No precinct ends with a missing median. The zero-population
BG `170310619024` keeps zero counts and contributes no median.

### F2 sha256

```
2b0836ce72ab3c9ac8f4dbbd70502e571b4020ae30506de6eb9b7e26527cf3fb  tables/w44_acs_precincts.csv
```

---

## F3 — `tables/w44_signals_precincts.csv` (21 rows × 16 cols)

### Method

- Points: R1 311 (29,470), R2 crimes (7,684), R3 permits (1,310), all W44-tagged.
- **Date-split generation**: records dated `< 2025-01-01` assigned with **M1**; records dated
  `>= 2025-01-01` with **M2**. The row column `geom_generation` records the split, and each
  count is broken out by `_M1` / `_M2`.
- Point-in-polygon: lon/lat → EPSG:32616 → `sjoin(predicate='within')` against the 21 W44
  precinct polygons. `within` is strict: boundary/lake points are unmatched and reported.
- Rates: `count / population_est × 1000`, using F2 population (ESTIMATE denominator).
- Bike routes: R4 13 MultiLineStrings → EPSG:32616 → intersect with M4 (ward clip) and with
  each M2 precinct; lengths in metres.

### Point reconciliation (raw = matched + unmatched + null-coordinate)

| dataset | raw | null coord | M1 gen | M2 gen | matched M1 | matched M2 | matched | unmatched | in-ward sliver | outside ward | reconciles |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| R1 311 | 29,470 | 0 | 747 | 28,723 | 744 | 28,706 | **29,450** | 20 | 5 | 15 | yes |
| R2 crime | 7,684 | 33 | 422 | 7,229 | 401 | 6,935 | **7,336** | 315 | 36 | 279 | yes |
| R3 permit | 1,310 | 5 | 44 | 1,261 | 44 | 1,259 | **1,303** | 2 | 0 | 2 | yes |

Crime reconciles as 7,336 matched + 315 unmatched + 33 null = 7,684 (the gate value). The
315 unmatched are **declared, not dropped**: 36 fall inside the M4 ward outline but outside
every M1/M2 precinct polygon (coverage slivers), 279 fall outside the ward polygon entirely
(lake/other-ward geocodes despite `ward=44`). 311: 5 in-ward sliver / 15 outside. Permits:
2 outside.

### Bike-route clipping

| quantity | value |
|---|---:|
| features | 13 |
| raw bbox length | 8,143.524 m |
| clipped to M4 ward | 6,850.521 m |
| outside ward (declared) | 1,293.002 m |
| sum over M2 precincts | 6,893.022 m |
| precinct sum − ward clip | +42.501 m (M2 precinct union vs M4 line mismatch) |

### Columns (16)

`ward_precinct`, `geom_generation`, `population_est`, `s311_count_M1`, `s311_count_M2`,
`s311_count_total`, `crime_count_M1`, `crime_count_M2`, `crime_count_total`,
`permit_count_M1`, `permit_count_M2`, `permit_count_total`, `bike_route_m`,
`s311_rate_per_1000`, `crime_rate_per_1000`, `permit_rate_per_1000`.

Counts are MEASURED(point-in-polygon); rates are ESTIMATE(F2 population denominator);
`population_est` is the F2 ESTIMATE.

### F3 sha256

```
6e5f133fcb25e213a9cbcb915b7f18afa8ba89d66d17d1db03d69a38ea32c180  tables/w44_signals_precincts.csv
```

---

## F4 — `tables/w44_institutions.csv` (42 rows × 8 cols)

### Method

The 42 records of the S6 summary table are carried as: `org`, `category`, `status` (C/I/G),
`url`, `boundary_description_verbatim`, `mapped_precincts`, `mapping_method`,
`mapping_note`. Boundary text is quoted verbatim from `deliverables/S6-scout.md`
(street-line descriptions, not polygons).

**Mapping (ESTIMATE).** Where a published boundary is polygon-expressible, an approximate
street-grid polygon is built from named street lines (Diversey, Belmont, Addison, Irving
Park, Racine, Halsted, Ashland, Ravenswood, Clark, the lake, the river) using M1 precinct
centroids-in-polygon. This is an **ESTIMATE(street-grid approximation)** — no geocoder or
street-centreline layer exists in the pinned inputs; edges near a street line can be off by
one precinct. Corridor-only, ward-list-only, citywide, address-only, and GAP records are left
unmapped rather than guessed.

### Coverage

| item | count |
|---|---:|
| records | 42 |
| status C / I / G | 30 / 3 / 9 |
| Residential / Anchor / Issue / Business / Ward | 13 / 12 / 7 / 6 / 4 |
| rows with a mapped precinct list | 15 |
| rows with no mapped precinct list | 27 (25 no polygon boundary + 2 polygon with zero ward overlap) |
| precincts covered by at least one mapped org | all 21 |

| mapped org | precincts |
|---|---:|
| Lake View Citizens' Council (umbrella; ward-clipped) | 21 |
| Lakeview East Chamber | 19 |
| East Lake View Neighbors | 10 |
| South East Lake View Neighbors | 7 |
| Southport Neighbors Association | 3 |
| Central Lake View Neighbors | 2 |
| West Lakeview Neighbors | 2 |
| Lakeview Roscoe Village Chamber | 2 |
| 44th Ward Office / SSAC / P&Z / 19th Police District Council | 21 each |

Zero-overlap mappable records (declared): **South Lakeview Neighbors** (boundary is west of
Racine; W44 has no territory there), **Hamlin Park Neighbors** (North Center / Ward 32).
Belmont Harbor, Hawthorne, Triangle, Sheil Park are GAP/absorbed and inherit the successor
boundary with a note; West DePaul and the non-existent Central Lake View Chamber, Southport
business alliance, Wrigleyville residents association, Guenther/Lake View Park have no
boundary. Lakeview Urbanists publishes only a ward list; citywide issue orgs and address-only
anchors are unmapped.

### F4 sha256

```
a89ca175cfee844c9101cbaa0028f52e563c4e664540672f069bf41a7055b37c  tables/w44_institutions.csv
```

---

## F5 — `maps/render_map.py` + five first renders

### Renderer

`maps/render_map.py` is the single reusable script (Agg backend, no display). CLI:
`--table --column --geometry {M1,M2} --output --title --cmap --label [--center] [--dpi]`.
It reads the pinned `verified/stage-1/` shapefile zips directly, merges the requested table on
`ward_precinct`, draws precinct fills + the M4 ward outline, adds a colorbar, and writes PNG.
It asserts 21 W44 precincts and exits non-zero on a bad column. Reuse was exercised on six
different table/column pairs and both geometry generations (five required + one test).

### Renders

| panel | file | geometry | column | range |
|---|---|---|---|---:|
| (a) BCH Yes% 2024 | `maps/f5a_bch_yes_pct_2024.png` | M1 | `bch_2024_yes_pct` | 34.83–64.69 |
| (b) Surcharge Yes% 2026 | `maps/f5b_surcharge_yes_pct_2026.png` | M2 | `m207_yes_pct` | 68.53–84.19 |
| (c) Swing (207 − BCH) | `maps/f5c_swing_surcharge_minus_bch.png` | M2 | `swing_sur_minus_bch` | 7.97–39.05 |
| (d) Renter share | `maps/f5d_renter_share.png` | M1 | `renter_share_est` | 0.3755–0.8812 |
| (e) 311 rate / 1,000 | `maps/f5e_311_rate_per_1000.png` | M2 | `s311_rate_per_1000` | 164.4–947.4 |
| test | scratch `test_population_map.png` | M1 | `population_est` | 1,762–3,595 |

Swing uses `--center 0` (TwoSlopeNorm, `RdBu_r`); 44004/44008 are on M2 and remain the
recut-flagged approximate points from the swing table (not adjusted here).

### PIL verification (open + size + non-trivial content)

| PNG | bytes | pixels | distinct colours (80 px thumb) | PIL |
|---|---:|---|---:|---|
| f5a | 98,628 | 1333×1076 | 1,357 | open OK |
| f5b | 106,315 | 1333×1076 | 1,366 | open OK |
| f5c | 97,812 | 1333×1076 | 1,229 | open OK |
| f5d | 99,503 | 1334×1071 | 1,351 | open OK |
| f5e | 108,283 | 1333×1065 | 1,383 | open OK |

All five `Image.verify()` + reopen + RGB stat pass; none is blank or a single colour.

### F5 sha256

```
6073c43f91523e7e386f3e1759e59ee78c70a5b3bb2d65b2f501c3bd7fb720e4  maps/render_map.py
42b54b48b6ceaa847aec91fcda205fac09f077683a50919f44c1ebd9c9c87cc3  maps/f5a_bch_yes_pct_2024.png
be955fc84a436633b3532740eeab1eec61f138748338ef842068c37911e39708  maps/f5b_surcharge_yes_pct_2026.png
4d10a8d701be14b87493d0349d7a1aa2513ffbdf2c28a3b8db8978e8f5428f94  maps/f5c_swing_surcharge_minus_bch.png
dbd8c55bdb5ea3100461795f45e53859dbd46dbb580c2464c2f5eb3fa154c1cb  maps/f5d_renter_share.png
1468c983955372d1075e445181118b611e2492fc12d33fb30783ad8d40f7a1d4  maps/f5e_311_rate_per_1000.png
```

---

## Acceptance check

| criterion | result |
|---|---|
| F1: 21 rows, zero unmatched keys, every column source-attributed | **PASS** — 21×92, 0 unmatched, table above covers all columns |
| F2: weights documented; per-BG mass conservation ≤1e-6; ESTIMATE labels | **PASS** — max dev 4.37e-16; all apportioned/derived columns `_est` |
| F3: counts reconcile to Stage 5 raw totals; unmatched declared | **PASS** — 311 29,470; crime 7,684; permits 1,310; unmatched 20 / 315 / 2 declared |
| F5: five PNGs render and open; script reusable | **PASS** — 5/5 PIL-open; six renders across both generations |
| Census: per-output method, joins, counts, shas; close marker | **PASS** — this document; `S7-OK` last line |

## Declared limitations (not backfilled)

1. 2019 columns are area-weight ESTIMATES from legacy geography; they are not measured on
   current precinct lines, and the remap removed some legacy mass from W44.
2. ACS medians are area-weighted medians of block-group medians (ESTIMATE), not true
   precinct medians; ACS BG area covers 99.434% of the M4 ward area.
3. Signals are point-in-polygon counts; 315 crime points (4.1%) could not be assigned and
   are reported, not snapped. Rates use F2 population estimates.
4. F4 precinct mapping is a street-grid ESTIMATE; exact intersection requires a street
   centreline/geocoder layer that is not in the pinned manifest.
5. All 2026 figures remain **UNOFFICIAL** until the BoE proclamation posts.
6. No editorial content, no network access, no cleanup was performed.

S7-OK
