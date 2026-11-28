# G1 source probe — demographic time panel, ward 44

Charge: `attribution/CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1.md` (full sha256
d6219dbf1a052b3abf6f79fccfef017581ce6db6591d4a3d9286018e345d5f91;
sha16 pin d6219dbf1a052b3a verified FIRST ACTION). Frozen inputs verified
FIRST ACTION: M4 boundary cccea265…6029ff56 MATCH; e22 panel
1c9dc8fc…389f52d9 MATCH. This receipt is written BEFORE any bulk fetch and
is byte-stable thereafter: no later edit. Every HTTP attempt (probe rounds
1–6 and bulk) is one row in `chunk-log.csv`; retries are bounded at 3 then
declared `FAILED-AFTER-3`. Probe window: 2026-11-28.

## 1. Host ladder and key handling

- PRIMARY host resolved and used: `api.census.gov` (Census Data API).
- `www2.census.gov` was probed (HTTP 200 landing) as the named FTP/release
  alternate rung; NO bulk fetch from it — all resolved API rungs answered
  the panel, so the FTP rung is carried as RESOLVED-BUT-UNUSED.
- No NHGIS/IPUMS host was resolved. Per the source ladder, that rung is
  EMPTY: unreachable (no licensed public host resolved in this probe).
- FOREIGN-HOST gate FAIL is enforced in `g1_fetch.py` before network I/O:
  any host outside {api.census.gov, www2.census.gov} is logged
  `FOREIGN-HOST-GATE-FAIL` and aborted. 0 foreign fetches in rounds 1–6.
- Census API key is read at call time from `~/.census_api_key` (outside the
  repo), passed only as a query parameter, never logged, never written to
  any repo file. Keyless probes returned the HTTP-200 "Missing Key" HTML
  body (chunk-log seq 16–20); those bodies were detected and superseded by
  keyed fetches. Key-error bodies are now treated as failures.

## 2. Ward-44 geography clause (pinned before bulk)

Derived from frozen input 2 (e22 panel, `WARD44_ONLY` / `INCLUDING_APPROX`
slice, 51 rows) and cross-checked against frozen input 1 (M4 ward-44
geojson, 23 geometry-correct tracts per the stage-4 finding):

- TRACT list (11-digit, 23): 17031060400, 17031060500, 17031061000,
  17031061100, 17031061200, 17031061500, 17031061901, 17031061902,
  17031062000, 17031062100, 17031062200, 17031062300, 17031062400,
  17031062900, 17031063000, 17031063100, 17031063200, 17031063301,
  17031063302, 17031063303, 17031063400, 17031831900, 17031832000.
- BLOCK-GROUP list (12-digit, 51): the e22 `WARD44_ONLY` 12-digit geoid set
  (170310604001 … 170318320001); exact list is the bulk script constant
  `BG_SET`, derived at build time from frozen input 2 and never widened.
- The full county/state/national table is NEVER pulled. Every data query is
  pinned to one of these geoids (2000: one 4-digit tract code per tract;
  2010/2020/ACS: `for=block group:*` within one pinned 6-digit tract, then
  intersected with BG_SET). Size ceiling per request: 50,000 rows / 5 MB;
  measured probe responses are far below this (max sample fuller 1,187 B).

## 3. Rung resolution (host / id / vintage / grain / variables / sample sha)

| rung | dataset id | vintage | grain | endpoint pattern | variables (pinned) | full-set sample bytes / sha256 |
|---|---|---|---|---|---|---|
| 2000 decennial SF1 | 2000/dec/sf1 | 2000 | TRACT | `?get=…&for=tract:{4-digit}&in=state:17 county:031` | P001001, P006002, P007002, P007003, P007005, P007008, H003001, H003003, H004002, H004003 | 210 / `sample-full-00-sf1.json` in chunk-log |
| 2000 decennial SF3 | 2000/dec/sf3 | 2000 | TRACT | same clause | P053001, P037001, P037015–018, P037032–035 | 206 / `sample-full-00-sf3.json` |
| 2010 decennial SF1 | 2010/dec/sf1 | 2010 | BLOCK-GROUP | `?get=…&for=block group:*&in=state:17 county:031 tract:{6-digit}` | P001001, P008003, P008004, P008006, P008009, P009002, H003001, H003003, H004002, H004003, H004004 | 417 / `sample-full-10-sf1.json` |
| 2020 decennial PL | 2020/dec/pl | 2020 | BLOCK-GROUP | same clause | P1_001N, P2_002N, P3_003N, P3_004N, P3_006N, P3_009N, H1_001N, H1_003N | 336 / `sample-full-20-pl.json` |
| ACS 5-year | 2019/acs/acs5, 2024/acs/acs5 | 2019, 2024 | BLOCK-GROUP | same clause | B01003_001, B19013_001, B02001_002/003/005/008, B03003_003, B25003_001/002/003, B25002_001/003, B15003_001/022/023/024/025 — E and M | 1,187 / `sample-full-acs23.json` (2023 diagnostic); 2019+2024 metadata 200 |

Format: JSON array-of-arrays, first row = variable names. Source tables and
every variable id are carried per row in the panel (`source_table`,
`estimate_variable`, `denominator_variable`).

## 4. Reachability verdicts (measured, never assumed)

- 1990 decennial: UNREACHABLE. `1990/dec/sf1.json` and `1990/dec/sf3.json`
  both HTTP 404 (3 attempts each, `FAILED-AFTER-3`); keyed data call to
  `1990/dec/sf3` also 404. Every 1990 cell is reason-coded
  `EMPTY:unreachable-1990`, never reconstructed or imputed (defect 3).
- 2000 decennial: REACHABLE at TRACT grain via the 4-digit tract code
  (`060400`→`0604`, derived as tract[2:6] of the 11-digit geoid). A 6-digit
  code returns HTTP 204; the 4-digit code returns 200 with data. Tracts
  17031831900 and 17031832000 return 204 at codes `8319`/`8320`: those
  cells are `EMPTY:unreachable-2000-tract-code-204`. This is a published-code
  reachability fact, not a boundary assertion.
- 2010 SF1 / 2020 PL / ACS: REACHABLE at BLOCK-GROUP grain (samples above).
  Metrics absent from a source's published tables are reason-coded, not
  borrowed: 2010 SF1 has no income or education table
  (`EMPTY:no-income-table-in-2010-sf1`, `EMPTY:no-education-table-in-2010-sf1`);
  2020 PL has no tenure, income or education table
  (`EMPTY:no-tenure-table-in-2020-pl`, etc.); 2000 SF1 has no income/education
  (SF3 supplies income+education at the same tract grain).

## 5. Boundary-vintage handling — ERA-SPLIT (PA5-S2-A3 satisfied)

DECLARATION: ERA-SPLIT panels, not a crosswalk. No published tract crosswalk
was resolved at probe; crosswalk rung is therefore EMPTY (unreachable).
Each era is keyed by its OWN published GEOID at its OWN pinned grain; 1990/
2000 rows are TRACT-level, 2010/2020/ACS rows are BLOCK-GROUP-level, and the
`geography_level` column marks every row. No era/level is silently spliced;
no tract-level aggregation above published grain is performed. A pinned BG
or tract absent in a given source vintage is carried as
`EMPTY:geography-absent-in-vintage`, never mapped by assumption.

## 6. Metric definitions and pinned denominators

| metric | estimate numerator | denominator (pinned) | denominator source |
|---|---|---|---|
| population_total | total population | — | B01003_001E / P001001 / P1_001N |
| median_household_income | median HH income | — | B19013_001E / SF3 P053001 |
| white_alone_share | White alone | total population | B02001_002E / P008003 / P007002 / P3_003N |
| black_alone_share | Black alone | total population | B02001_003E / P008004 / P007003 / P3_004N |
| asian_alone_share | Asian alone | total population | B02001_005E / P008006 / P007005 / P3_006N |
| two_or_more_races_share | Two or more races | total population | B02001_008E / P008009 / P007008 / P3_009N |
| hispanic_or_latino_share | Hispanic or Latino (any race) | total population | B03003_003E / P009002 / P006002 / P2_002N |
| owner_occupied_units | owner-occupied units | — | B25003_002E / H004002(+003) / H004002 |
| renter_occupied_units | renter-occupied units | — | B25003_003E / H004004 / H004003 |
| owner_occupied_share | owner-occupied units | occupied housing units | B25003_001E / H004001 / H004001 |
| vacancy_rate | vacant housing units | total housing units | B25002_003E / B25002_001E / H003003 / H003001 / H1_003N / H1_001N |
| bachelors_plus_share | BA+ (BA+MA+prof+doc; 2000 SF3 = male+female components) | population age 25+ | B15003_001E / P037001 |

Race numerators are "alone" categories over total population; the 2020 PL
P3 and ACS B02001 definitions are the one-race (alone, any Hispanic origin)
basis, pinned here. 2010 SF1 owner = H004002+H004003 (mortgaged + free and
clear), renter = H004004. ACS MOE columns (`estimate_moe`,
`denominator_moe`) ride every post-2009 estimate and are never dropped;
decennial rows carry blank MOE (not zero, not fabricated).

## 7. Income deflator — PINNED-DEFLATOR

Named deflator: **BLS CPI-U, U.S. city average, all urban consumers, annual
average, 1982-84=100**. Pinned index values (declared parameters; no fetch
from any host outside the ladder): 1990 130.7; 2000 172.2; 2010 218.056;
2019 255.657; 2023 304.702; 2024 313.689. Base year = **2023**.
`value_real_2023_usd = value_nominal_usd × 304.702 / CPI(year)`. Every
income row carries `deflator_name`, `deflator_index`, and both nominal and
real columns — a nominal-only cross-decade series is barred.

## 8. STOP-until-resolved status

All dispatchable rungs resolved before bulk: 2000 SF1/SF3, 2010 SF1, 2020
PL, ACS 2019/2024; scopes, grains, variable ids, denominators, MOE rule,
era-split and deflator pinned. Empty rungs: 1990 (404), NHGIS/IPUMS (no
public host resolved), crosswalk (no published crosswalk resolved). Bulk
fetch begins only after this file is on disk and byte-stable.
