# S-map3 CENSUS — Map Bundle 3 (candidate support, transit-overlaid)

Status: COMPLETE. 2026 school-board figures are **UNOFFICIAL until proclamation**.
Run date: 2026-11-23. Close marker `MAP3-OK` is the last line.

## 0. Inputs (pinned)

| input | role | sha256 |
|---|---|---|
| `tables/schoolboard_2026_precincts.csv` | candidate votes, contests 121/128/129 | `0977e288ea3977bbaccd2e753b0b7c3b3afc3d7e4e2db9f3ec811ea0a60d36f9` |
| `tables/w44_transit_points.csv` | in-ward bus/rail overlay | `9232082a64470c42acef695e13eab10a66ee315bf6da028e753d384437de0af3` |
| `tables/w44_acs_precincts.csv` | renter share / median income (ESTIMATE) | `2b0836ce72ab3c9ac8f4dbbd70502e571b4020ae30506de6eb9b7e26527cf3fb` |
| `verified/stage-1/M1-precincts-2023-2024.zip` | precinct geometry | `989f6930ae4fed30e51b2eae6401be35dcdb15d0485f00e40f090b969ec4b873` |
| `verified/stage-1/M4-ward44-boundary.geojson` | ward outline | `cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56` |
| `tables/w44_support_map3.csv` | derived map input (this bundle) | `19f09d8bfd16da696839815c42823344c71e06ccd36f87dfde8385bf36bed4c7` |

`tables/w44_support_map3.csv` (21 rows) was derived from the two pinned tables:
votes and contest sums from the schoolboard file, renter/income from the ACS file.
No value was invented. `in_4a=N` rows carry blank 4A fields (never zero).

## 1. Contest resolution

- **Contest 121, President, Board of Education** — all 21 W44 precincts. W44 totals:
  Biggs **11,764**; Dominguez **5,375**; Henderson **2,282**; Revuluri **462**
  (contest total 19,883; Biggs 59.17%). Leader: **Biggs**.
- **Contest 128, Member, Board of Education, Subdistrict 4A** — 18 of 21 W44
  precincts: 1, 2, 4, 5, 6, 7, 8, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21.
  W44 totals: Zaccor **6,537**; Sherratt **6,740**; Alvarez **2,395**
  (contest total 15,672). Sherratt leads W44-wide by 203 votes; Zaccor leads in
  10 of the 18 precincts (4, 5, 7, 8, 13, 14, 18, 19, 20, 21), Sherratt in 8.
- **Contest 129, Subdistrict 4B** — touches 7 W44 precincts (2, 3, 4, 8, 9, 10, 12);
  Rosenfeld is unopposed (4,276). Not mapped; declared for context only.
- **Outside 4A (3 precincts): 3, 9, 12** — 4B-only. They are not in contest 128 at
  all, so their 4A values are NOT-DATA (grey hatch), never zero.

## 2. Denominators and scales

**Tally maps** (`g1`, `g3`, `g5`, `g7`) plot absolute `*_votes`; sequential YlOrRd.

**Share maps** (`g2`, `g4`, `g6`, `g8`):

    share % = 100 * candidate votes / per-precinct contest candidate-vote sum

- Contest 121 denominator = sum of the four candidate vote columns in that precinct.
- Contest 128 denominator = sum of the three candidate vote columns (Zaccor,
  Sherratt, Alvarez) in that precinct.

Choice and justification: the candidate-vote sum is the per-precinct proxy for
ballots cast in that contest. Every precinct's sum is **≤ turnout ballots**
(checked below), so no vote total exceeds the ballot denominator. Turnout ballots
were not used because they include undervotes and, in split precincts 2, 4, 8 and
10, ballots from both 4A and 4B; using them would mechanically depress 4A shares.

Observed contest-sum-to-turnout ranges (expected, not errors):
- contest 121: **79.80%–84.94%** of turnout ballots (21 precincts).
- contest 128: **17.13%–87.47%** (split precincts 2/4/8/10 are low by design).
- W44 sums: contest 121 = 19,883 votes vs 24,096 turnout ballots; contest 128 =
  15,672 vs 20,670.

## 3. Per-map record

| map | variable | domain | scale | denominator | observed range |
|---|---|---|---|---|---|
| `g1_biggs_tally.png` | Biggs votes | 21 precincts | sequential votes | — | 364–713 |
| `g2_biggs_pct.png` | Biggs share | 21 precincts | sequential % | contest-121 sum | 53.18–66.44% |
| `g3_dominguez_tally.png` | Dominguez votes | 21 precincts | sequential votes | — | 145–350 |
| `g4_dominguez_pct.png` | Dominguez share | 21 precincts | sequential % | contest-121 sum | 19.62–33.75% |
| `g5_zaccor_tally.png` | Zaccor votes | 18 4A precincts | sequential votes | — | 94–490 |
| `g6_zaccor_pct.png` | Zaccor share | 18 4A precincts | sequential % | contest-128 sum | 36.71–48.64% |
| `g7_sherratt_tally.png` | Sherratt votes | 18 4A precincts | sequential votes | — | 79–591 |
| `g8_sherratt_pct.png` | Sherratt share | 18 4A precincts | sequential % | contest-128 sum | 37.05–50.09% |
| `g9_zaccor_vs_renter.png` | Zaccor share x renter share | 18 4A precincts | 3x3 bivariate | contest-128 sum; ACS ESTIMATE | see §4 |
| `g10_zaccor_vs_income.png` | Zaccor votes x median income | 18 4A precincts | 3x3 bivariate | ACS ESTIMATE | see §4 |

Details:
- All maps: M1 (2023-2024) geometry, heavy M4 outline, `dpi=150`, Agg backend.
- 4A maps (`g5`–`g10`): the three non-4A precincts are `#c8c8c8` grey with `///`
  hatch and the in-polygon label "outside Subdistrict 4A"; 18 classified precincts.
- Tally scale YlOrRd; share scale YlGnBu. Colorbar labels state the measure; share
  colorbars state the contest denominator.
- Precinct numbers are annotated on the two bivariate maps; not-data labels are
  offset below the centroid so they do not hide the numbers.

## 4. Bivariate method (`g9`, `g10`)

Same fixed 3x3 scheme as f6a–f6c: each variable is split into rank terciles over
the 18 valid 4A precincts (6 per class; ties broken deterministically by value then
`ward_precinct`); each polygon gets the joint-class colour from the fixed nine-colour
palette (x = low→high left→right; y = low→high bottom→top). The three non-4A
precincts are grey hatched and excluded from classification.

Printed rank breaks:
- `g9`: x Zaccor share 36.71–39.18 / 39.18–44.98 / 44.98+ (%);
  y renter share 0.38–0.67 / 0.67–0.76 / 0.76+ (ACS ESTIMATE).
- `g10`: x Zaccor votes 94–340 / 340–431 / 431+;
  y median household income $74,003–96,250 / 96,250–123,456 / 123,456+ (ESTIMATE).

Joint-class counts (y-class, x-class):
- `g9`: (0,0)=2, (0,1)=3, (1,0)=1, (1,1)=2, (1,2)=3, (2,0)=3, (2,1)=1, (2,2)=3.
- `g10`: (0,0)=2, (0,1)=3, (0,2)=1, (1,0)=1, (1,1)=1, (1,2)=4, (2,0)=3, (2,1)=2,
  (2,2)=1.

Note: the palette's low/low cell is grey and the not-data hatch is also grey; the
hatch pattern (and the map note "grey hatch = no data (3 precincts)") distinguishes
them.

## 5. Transit overlay (all ten maps)

From the pinned transit table, in-ward only: **114 bus stops** (small blue circles)
and **4 rail stations** (red squares, labeled Addison, Belmont, Southport,
Wellington). The legend reads "transit" with entries "bus stops" and "rail", i.e.
the requested `transit: bus stops / rail` line. Convention matches
`maps/f5f_transit_points.png` and `deliverables/S7c-census.md`; the overlay sits
above precinct fills and is unchanged across all ten maps.

## 6. Discrepancies reported verbatim (not adjusted)

1. **Turnout anomaly, precinct 8 (44008):** `tables/turnout_2026_precincts.csv`
   reports **registered = 736, ballots = 1,220** — ballots exceed registered by 484
   (165.8%). The W44 master table already flags this
   (`flag_44008_reg_ballots_anomaly=Y`, `flag_2026_ballots_gt_registered=Y`). No
   correction was applied; shares for precinct 8 use the pinned contest sums.
2. **No votes-exceed-ballots condition.** For every W44 precinct, both contest-121
   and contest-128 candidate sums are ≤ that precinct's turnout ballots.
3. **Split precincts.** Precincts 2, 4, 8 and 10 host both 4A (128) and 4B (129)
   contests, so their 128 sums are partial (e.g. precinct 8: 209 of 1,220 ballots,
   17.1%). This is a jurisdictional split, declared rather than imputed.
4. **Estimates.** Renter share and median household income are ACS 2020–24
   apportioned ESTIMATEs, as labeled in `tables/w44_acs_precincts.csv`.
5. **Ecological denominator mismatch (bivariate maps only).** ACS variables are
   whole-precinct estimates, while the contest-128 share in split precincts 2, 4, 8
   and 10 covers only that precinct's 4A voters. `g9`/`g10` therefore show
   precinct-level association, not individual-level correlation; no adjustment was
   attempted.
6. **Unofficial.** All 2026 results are `# UNOFFICIAL until proclamation`.

## 7. Acceptance ledger

| criterion | verdict |
|---|---|
| 10 renders produced, all transit-overlaid | **PASS** (114 bus + 4 labeled rail each) |
| president maps cover all 21 precincts | **PASS** (`g1`–`g4`, n=21) |
| 4A maps cover 18 and mark 3 as not-data | **PASS** (`g5`–`g10`; 3, 9, 12 grey hatch + label) |
| share denominators stated | **PASS** (§2; contest sums in colorbars/census) |
| tally maps sequential on votes | **PASS** (§3) |
| discrepancies reported verbatim | **PASS** (§6) |
| PIL verification | **PASS** (all 10 decode; see §8) |
| README updated | **PASS** (`maps/README.md`, bundle-3 section) |
| bundle zip | **PASS** (13 files: 10 PNG + README + 2 scripts) |

## 8. Output hashes and sizes

All PNGs PIL-`verify()` passed. Dimensions: univariate 1333×1065/1076 RGBA;
bivariate 1470×1196 RGBA.

```
578b659519ec416bec2dfb18c28760d371418c0ec193d341c5ac76dce0b823e0  maps/g1_biggs_tally.png
eb1822dc788818396842dffa734dbced80a21ac23f11317e0ed5f342c2ad39c1  maps/g2_biggs_pct.png
d330c289b7fd3b9319d005a394c811ab530215245c6700047a4f12e83629d8dc  maps/g3_dominguez_tally.png
bcaba2c441d35f279f2a0c6a255ed678b8dc0022e7fc9098b3bb34ec34bf17d4  maps/g4_dominguez_pct.png
8e6d25af5d762a4d4a2d045d21e600ad3826c2a0a5d3584db789b5977339557f  maps/g5_zaccor_tally.png
ada4c75fdf8604f3ddd88feadfca43c5cbcc9cdd2027315b637283d59f47f5b0  maps/g6_zaccor_pct.png
6e810e3b3f561a1d27ccb73587ccbbb0ff9cb6388a06f595dd4ca0d7c7e106a7  maps/g7_sherratt_tally.png
0f085453c62d3fa29c82f9e48b360b19225a17a5b5a428edc1a4ee5abb6a862f  maps/g8_sherratt_pct.png
569a278b67efe821049d69b2a0c753bd65c1387849d506e80bd7cc32008d0734  maps/g9_zaccor_vs_renter.png
773a44bfee973359e9ae518f7177897df8db133314e71bdd501326b109edd41f  maps/g10_zaccor_vs_income.png
cdfcd314da83be9b9c5c54e10cb6bf45821bde46a460b8862dc02e92678f71fb  maps/render_map.py
9ae4ee3618f560080780d9f867f7e434b69a67db5169b44e143021b3255fb462  maps/render_bundle3.py
7c63317e760ebe343ba4018ee504c70c7c459ad35374f17d40be1e8948db4ad0  maps/README.md
d2204eeab66e80b5f5d2078e1c1eecfb55f10c273ce6d131e65cace16353b148  deliverables/ward44-maps-bundle-3-2026-11-23.zip
```

## 9. Bundle contents

`deliverables/ward44-maps-bundle-3-2026-11-23.zip` (flat; 13 files, 1,411,377
bytes uncompressed, 1,303,877-byte archive):

```
g1_biggs_tally.png          g6_zaccor_pct.png
g2_biggs_pct.png            g7_sherratt_tally.png
g3_dominguez_tally.png      g8_sherratt_pct.png
g4_dominguez_pct.png        g9_zaccor_vs_renter.png
g5_zaccor_tally.png         g10_zaccor_vs_income.png
README.md                   render_map.py        render_bundle3.py
```

The ten PNGs are also written individually in `maps/`. Renderer additions
(`--transit`, `--transit-table`, `--notdata-label`, `--notdata-color`,
`--bivar-missing-color`) are backward-compatible: without those flags the prior
f5/f6 behavior is unchanged.

MAP3-OK
