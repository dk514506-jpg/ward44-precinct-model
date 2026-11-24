# close-D3.md — MICRO-SEAT D3 (G3)

- Todo: D3 (verbatim brief at `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/briefs/D-D3-brief.md`).
- Contract: `/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md` (THE CHARGE WINS).
- Model: tencent/hy4-flash (cmd/GOAT). Date: 2026-11-24.
- Writable scope: only `appeal_reductions.csv`, `reduction_by_owner.csv`, `reduction_by_cluster.csv` and this file under
  `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/`. No git write; no deletion; no cleanup; no
  cost figures.
- Inherited definitions (not re-derived or altered): charge §FROZEN INPUTS (KEY-DERIVATION RULE, GRAIN RULE,
  de-dup key); `close-D1.md` §2-§5, §9 (normalized exact name = strip + collapse internal whitespace + uppercase;
  de-dup key `(pin10, year, owner_name)`; the two historical value files carry no owner names); `close-D2.md` §3-§7,
  §9, §11 (cluster mechanism labels, member pins, street-artifact rule, 2026 certified-stage fallback).

## 1. Per-task status vs success criteria

| task | status | evidence |
|---|---|---|
| G0 INVENTORY VERIFICATION — all 12 frozen inputs, first action (A0) | **DONE** | §2: 12-line table, 12 MATCH / 0 MISMATCH. No build step preceded it. |
| G3 reduction table covers every pin10-year in the two value sources (union, A3) | **DONE** | §4: 135,194 pin10-year-source groups, 1999-2026 no gaps; 405,582 stage rows; 0 dropped groups. |
| Values computed per pin14, summed per pin10-year (GRAIN RULE) | **DONE** | §3: per-pin14 accumulation then per pin10-year summation; 5 independent frozen-row spot-checks PASS (§8). |
| Mailed / certified / board values per year per stage | **DONE** | §5: stage sums and full 28-year table; 2026 board-blank rows labeled `BOARD_ABSENT`, never averaged. |
| Reduction dollars and % at each stage | **DONE** | §5: `reduction_dollars` / `reduction_pct` for certified-vs-mailed and board-vs-certified, plus mailed-to-board cumulative; 0 malformed pct cells. |
| Overlap-year conflict handling (record both, never average) | **DONE** (vacuous) | §4: measured year sets are disjoint (1999-2021 vs 2022-2026); 0 overlap years; `overlap_peer_source` blank on all rows. |
| Aggregate per owner string: event count, dollars, largest single reduction | **DONE** | §6: `reduction_by_owner.csv`, 39,209 rows. |
| Aggregate per cluster: event count, dollars, largest single reduction | **DONE** | §6: `reduction_by_cluster.csv`, 5,086 rows, all mechanism-labeled. |
| Reduction not computed against a missing baseline | **DONE** | §5: pct denominators require positive prior-stage sum; zero-baseline pin14s counted separately (5,940 / 5,732). |
| Facts-only grep (charge-inline fixed-string list, ZERO hits; list not requoted here) | **DONE** | §9: 0 hits in all three CSVs and 0 in this file. |
| G1, G2, G4-G7 | **NOT ATTEMPTED** | Other seats' scope (D1, D2, D4, D5, D9). |

## 2. G0 — 12-line frozen-input sha table (first action)

Expected values are the charge pins for the parcel universe and the current-assessment file, and the shas inherited
from `close-D1.md` §2 / `close-D2.md` §2 (which read them from the producing manifests and seat handoffs). Measured
with hashlib.sha256, 1 MiB chunks, `/home/greenknight/miniconda/bin/python`.

| # | input | expected sha256 | measured sha256 | verdict |
|---:|---|---|---|---|
| 1 | w44_parcels_stage8.csv | 24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3 | 24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3 | MATCH |
| 2 | slice-b-parcel-addresses.csv | 34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135 | 34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135 | MATCH |
| 3 | slice-a-parcel-sales.csv | c8f0e7e3d4f60baa484129fcbc27881a5f5448eae6fa45e751f80284d6427e8d | c8f0e7e3d4f60baa484129fcbc27881a5f5448eae6fa45e751f80284d6427e8d | MATCH |
| 4 | R6-assessed-values.csv | 75d7bc9653d631bac7aeed35c0e9b233ca7273c87f72dc4874ad823210c2fa48 | 75d7bc9653d631bac7aeed35c0e9b233ca7273c87f72dc4874ad823210c2fa48 | MATCH |
| 5 | histval-uzyt-m557.csv | a81d09b939897676f88e8ef40fe1037eec335432d4b331840edb017d7c762385 | a81d09b939897676f88e8ef40fe1037eec335432d4b331840edb017d7c762385 | MATCH |
| 6 | histval-tnes-dgyi.csv | e3cd7002d22caf91de730ad0d101b7a093947a2c9c6eed71031cfa8aaedd87db | e3cd7002d22caf91de730ad0d101b7a093947a2c9c6eed71031cfa8aaedd87db | MATCH |
| 7 | slice-appeals-bor-7pny-nedm.csv | 6406ddea358be9b5d52d87b338e83ab1fe2eccddef949c85cff69b992e1ab7e5 | 6406ddea358be9b5d52d87b338e83ab1fe2eccddef949c85cff69b992e1ab7e5 | MATCH |
| 8 | slice-appeals-assessor-y282-6ig3.csv | a3fdfc76291af5a384cf4f6eb56829cd2a09c2c466e2d80c288d5673b81cb44c | a3fdfc76291af5a384cf4f6eb56829cd2a09c2c466e2d80c288d5673b81cb44c | MATCH |
| 9 | slice-historical-4f2q-h3b7.csv | ef0936dbf2e46c7a6e815312cda386840089daf47faaf3b9b1f309b6033d816c | ef0936dbf2e46c7a6e815312cda386840089daf47faaf3b9b1f309b6033d816c | MATCH |
| 10 | slice-j-tax-sale-buyers.csv | c5e4d2652e69f9119790700ac7e113fd1d06cf8470e40fa57f34114851667cf6 | c5e4d2652e69f9119790700ac7e113fd1d06cf8470e40fa57f34114851667cf6 | MATCH |
| 11 | donor_entity_roster.csv | b278f69b45ab15ad9b6d922181602928ea4dcf88c393e801e248f24f583bd643 | b278f69b45ab15ad9b6d922181602928ea4dcf88c393e801e248f24f583bd643 | MATCH |
| 12 | donor_property_hits.csv | 599bbeb355d38af520707ebcc361ac65746b5fb38e8bde45ce990b1128989f60 | 599bbeb355d38af520707ebcc361ac65746b5fb38e8bde45ce990b1128989f60 | MATCH |

12 inputs / 12 MATCH / 0 MISMATCH. STOP condition not triggered; no re-retrieval performed.

## 3. Method (measured)

- Value sources: `dossier-2e/dossier-work/h-histval/histval-uzyt-m557.csv` (1999-2021) and
  `verified/stage-5/R6-assessed-values.csv` (2022-2026). Stage columns used: `mailed_tot`, `certified_tot`,
  `board_tot` (total assessed value at each stage). The tnes companion file is a decision-count series, not a
  value series, and was not used as a value source (declared in §7).
- Universe filter: 5,137 pin10 from `tables/w44_parcels_stage8.csv`. HISTVAL 367,868/367,868 rows in universe;
  R6 89,697 of 503,941 rows in universe (414,244 out-of-universe rows excluded — R6 is county-wide).
- Key: `pin10 = pin.replace('-','')[:10]` for R6 (no pin10 column); measured 0 derivation mismatches on all
  503,941 R6 rows and 0 on all 367,868 HISTVAL rows (which carry a native pin10 column).
- GRAIN RULE: for each source row (pin14 grain) compute the stage deltas, then sum values and deltas per
  `(pin10, year)`. No averaging, no synthetic substitution.
- Stage deltas per pin14: `mailed - certified` (certified stage), `certified - board` (board stage),
  `mailed - board` (cumulative). Positive deltas are reductions; negative deltas are recorded separately as
  increases in `increase_dollars` / `increase_events` and are never called reductions.
- Stage percent = 100 × (sum of positive deltas) / (sum of prior-stage values over pin14s whose prior value > 0).
  Pin14s with a zero prior value are counted in `zero_baseline_pin14_count` and contribute no percent denominator;
  no reduction is computed against a missing/zero baseline.
- Source row counts measured: HISTVAL 109,861 pin10-year groups; R6 25,333; union 135,194 (1999-2026, all 28
  years present). HISTVAL value cells: 0 blank / 0 non-numeric. R6: `mailed_tot` and `certified_tot` 0 blank;
  `board_tot` blank on all 100,607 year-2026 rows (all 5,033 in-universe 2026 groups). 502,816 R6 value cells use
  a trailing `.0` string form; all are integral (0 fractional cells), so integer conversion is exact.

## 4. Coverage and overlap

- `appeal_reductions.csv` has 405,582 data rows = 135,194 groups × 3 stage rows (MAILED / CERTIFIED / BOARD).
  0 duplicate `(pin10, year, source, stage)` keys; 0 groups missing any stage row.
- Status: 400,549 stage rows `OK`; 5,033 BOARD rows `BOARD_ABSENT` (exactly the 2026 in-universe groups).
- Year sets are disjoint: HISTVAL 1999-2021, R6 2022-2026. Overlap-year count = 0, so there is no year for which
  the two sources could disagree; no value was averaged and none was dropped. The `overlap_peer_source` column is
  present for schema continuity and is blank on all 405,582 rows.
- 32,435 of 135,194 pin10-year-source groups carry at least one positive stage reduction; the rest record
  stage values with zero reduction (including exempt/zero-value parcels).

## 5. Reduction figures by stage and year

Stage sums over all 135,194 pin10-year-source groups (aggregate values summed per pin14, then per pin10-year):

| stage | rows | summed value (dollars) | reduction dollars | reduction events | increase dollars | increase events | largest single reduction | zero-baseline pin14s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MAILED | 135,194 | 25,600,910,034 | — (baseline) | — | — | — | — | — |
| CERTIFIED (vs mailed) | 135,194 | 24,721,808,052 | 914,693,536 | 55,315 | 35,591,554 | 305 | 141,083,786 | 5,940 |
| BOARD (vs certified) | 135,194 | 22,782,039,018 | 660,431,417 | 81,562 | 3,743,056 | 507 | 8,416,456 | 5,732 |

Mailed-to-board cumulative reduction (board-present groups only): **1,564,272,314 dollars**. Largest single
cumulative reduction at one pin10-year: **141,282,304 dollars**, `pin10=1420104007`, year 2023, source R6;
the same figure is the largest single value in `reduction_by_owner.csv` (owner string `CLARK APTS LLC`).

Per-year figures (groups; mailed-to-certified dollars / events; certified-to-board dollars / events;
mailed-to-board dollars):

| year | groups | red mc | ev mc | red cb | ev cb | red mb |
|---:|---:|---:|---:|---:|---:|---:|
| 1999 | 4,238 | 0 | 0 | 1,002,851 | 106 | 1,002,851 |
| 2000 | 4,310 | 0 | 0 | 17,218,547 | 4,674 | 17,218,547 |
| 2001 | 4,370 | 4,914,483 | 151 | 3,767,340 | 370 | 8,681,823 |
| 2002 | 4,427 | 5,504,702 | 114 | 3,459,241 | 318 | 8,963,943 |
| 2003 | 4,484 | 68,971,346 | 952 | 49,488,130 | 4,524 | 118,363,529 |
| 2004 | 4,531 | 4,037,908 | 176 | 6,177,862 | 341 | 10,215,770 |
| 2005 | 4,588 | 3,250,303 | 62 | 2,370,700 | 127 | 5,621,003 |
| 2006 | 4,659 | 33,328,624 | 856 | 44,070,918 | 5,585 | 76,506,000 |
| 2007 | 4,730 | 6,520,209 | 145 | 8,640,559 | 1,750 | 15,160,768 |
| 2008 | 4,801 | 8,936,226 | 269 | 8,035,675 | 1,355 | 16,971,901 |
| 2009 | 4,833 | 34,652,444 | 1,803 | 85,554,628 | 8,676 | 120,042,699 |
| 2010 | 4,859 | 12,018,311 | 336 | 19,167,937 | 4,792 | 31,186,248 |
| 2011 | 4,884 | 15,338,585 | 1,176 | 13,364,617 | 2,780 | 28,703,202 |
| 2012 | 4,894 | 55,996,803 | 3,406 | 24,053,887 | 6,337 | 80,018,241 |
| 2013 | 4,922 | 17,228,065 | 1,490 | 12,851,344 | 3,639 | 30,078,636 |
| 2014 | 4,945 | 7,006,769 | 320 | 10,461,444 | 1,745 | 17,410,283 |
| 2015 | 4,966 | 51,248,353 | 5,301 | 42,171,188 | 9,570 | 93,268,343 |
| 2016 | 4,987 | 14,799,235 | 567 | 10,905,607 | 1,637 | 24,669,725 |
| 2017 | 5,020 | 12,897,959 | 532 | 7,077,641 | 720 | 19,975,600 |
| 2018 | 5,064 | 78,269,123 | 10,954 | 38,581,106 | 9,165 | 116,809,198 |
| 2019 | 5,103 | 6,533,284 | 601 | 22,104,287 | 858 | 28,637,571 |
| 2020 | 5,117 | 81,519,170 | 16,284 | 18,348,924 | 511 | 99,858,318 |
| 2021 | 5,129 | 50,171,549 | 4,204 | 72,908,961 | 2,785 | 122,555,644 |
| 2022 | 5,097 | 34,729,569 | 658 | 21,809,992 | 850 | 56,539,561 |
| 2023 | 5,084 | 249,546,488 | 309 | 20,449,710 | 556 | 269,924,776 |
| 2024 | 5,072 | 34,755,987 | 4,087 | 82,188,372 | 6,899 | 116,944,359 |
| 2025 | 5,047 | 15,260,639 | 311 | 14,199,949 | 892 | 28,943,775 |
| 2026 | 5,033 | 7,257,402 | 251 | 0 | 0 | 0 (board stage absent) |

## 6. Aggregations

- `reduction_by_owner.csv`: 39,209 rows, keyed by the D1 normalized exact `owner_name`. Join key `(pin10, year)`
  to the per-pin10-year-source reduction records; a pin10-year's reduction is attributed once to each non-blank
  owner string recorded at that pin10-year. 23 owner-year rows with `owner_name_status=BLANK` were excluded and
  counted (407,797 − 23 = 407,774 = sum of `contribution_count`). Headline column
  `total_dollars_reduced_all_stages` sums positive stage reductions (25,389,149,364 across all rows); it is
  **not additive across owners** because a pin10-year appears under each co-owner string. Per-stage and
  mailed-to-board columns are also carried. Top 5 by headline total: `CLARK APTS LLC` 244,178,785;
  `TAXPAYER OF` 63,463,505; `BROADWAY AND HARBOR LL` 37,705,863; `WRIGLEY FIELD HOLDINGS` 21,700,711;
  `FORMAN REALTY CORP` 20,744,249. Generic placeholder strings are exact source strings retained unchanged
  under the D2 labeling rule; no attribution is made.
- `reduction_by_cluster.csv`: 5,086 rows, one per D2 cluster, inheriting `cluster_id`, `mechanism`, `cluster_key`
  and `member_pins` verbatim; all rows carry a mechanism label. Reductions are summed over each cluster's member
  pins across all years/sources. All 5,086 clusters have >=1 matched pin with reduction data; 0 unlabeled;
  `contribution_count` sum 320,405; headline total 13,640,036,864, **not additive across clusters** because a
  pin10 may belong to both a mail-key and a name-key cluster. Top 5 by headline total: `M-000912`
  (`CLUSTER-BY-MAIL`, 2 pins, 244,187,209); `M-001113` (`CLUSTER-BY-MAIL`, 2 pins, 244,187,209); `N-002578`
  (`CLUSTER-BY-NAME`, 2 pins, 244,187,209); `N-002739` (`CLUSTER-BY-NAME`, 2 pins, 244,187,209);
  `N-000003` (`CLUSTER-BY-NAME`, 236 pins, 145,169,687).

## 7. Declared gaps / limits (not resolved silently)

1. 2026 board values are absent from the current-assessment file (all 100,607 source rows); 5,033 pin10-year
   groups carry a BOARD row with blank value and status `BOARD_ABSENT`, and 0 board-stage reduction dollars.
   No certified value was substituted as a board value here.
2. The tnes companion historical file carries decision counts, not mailed/certified/board value columns; it was
   not used as a reduction source.
3. Owner strings are truncated by the assessor (charge DEFECT LEDGER D2); exact-string owner aggregates may hold
   fragments of one real owner. Not repaired.
4. Four placeholder pin10 values absent from SLICE-B (D1 §3) have no owner strings; they still appear in
   `appeal_reductions.csv` because the value sources carry them, but contribute to no owner aggregate.
5. Reductions at both stages of one property are counted in both stage columns; `total_dollars_reduced_all_stages`
   is a gross stage sum, not a net mailed-to-final figure. The net mailed-to-board column is supplied separately.
6. No cost figures appear in any output.

## 8. Falsifier checks

- Independent re-read of `appeal_reductions.csv`: 405,582 rows, 0 duplicate keys, 135,194 groups each with all
  three stage rows, 0 malformed or negative percents, 0 percent cells with zero/missing reduction, 0 reduction
  dollars with a blank percent.
- Five seeded independent recomputations from frozen source rows (per pin14, summed per pin10-year), all PASS:
  `1420331047/2012/HISTVAL` (mailed 85,567, certified 85,567, board 85,567, no reduction);
  `1420108019/1999/HISTVAL` (40,028 / 40,028 / 40,028, no reduction);
  `1420122012/2025/R6` (121,213 / 121,213 / 121,213, no reduction);
  `1420318015/2025/R6` (59,055 / 59,055 / 59,055, no reduction);
  `1429216002/2015/HISTVAL` (65,246 / 65,246 / 55,862; certified-to-board 9,384; mailed-to-board 9,384).
- Column-width check: `reduction_by_owner.csv` 18 columns / 39,209 rows, `reduction_by_cluster.csv` 21 columns /
  5,086 rows, 0 rows of wrong width (a first build of the cluster file was found misaligned here and was rebuilt
  before handoff; the corrected sha is in §10). 0 unlabeled clusters; 0 implausible year fields.
- No source file edited; no file outside the four named outputs written; no git operation run.

## 9. Facts-only guardrail

All three outputs were scanned case-insensitively against the charge's fixed-string list (the charge-inline list,
NOT requoted here so this file stays clean): **0 hits** in `appeal_reductions.csv`, **0** in
`reduction_by_owner.csv`, **0** in `reduction_by_cluster.csv`, and **0** in this file. Every table entry is a
source value, a derived number, an exact key string, or a mechanical label; no characterization of any person,
firm or government body appears.

## 10. HANDOFF

| artifact | path | sha256 | rows |
|---|---|---|---|
| reduction history | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/appeal_reductions.csv` | 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691 | 405,582 data rows (23 columns) |
| per-owner aggregate | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/reduction_by_owner.csv` | da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948 | 39,209 data rows (18 columns) |
| per-cluster aggregate | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/reduction_by_cluster.csv` | 5b13d2106615e15d48924dcf856fbd69fecb695bcaecea9e283fb659644a8283 | 5,086 data rows (21 columns) |
| close file | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/close-D3.md` | (this file; gate recomputes) | n/a |

Inherited inputs (unchanged): `owner_year.csv` (D1 handoff sha
`ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392`, 407,797 rows) and `ownership_clusters.csv`
(D2 handoff sha `3828684ea4a04d4c87498eb14669b76e56e76e80a71b8aeb916bf9d6ba7d6467`, 5,086 rows).

## 11. AMBIGUITIES (both readings + reading taken)

1. **Output shape.** Reading A: one wide row per pin10-year. Reading B: long rows keyed by `(pin10, year, source,
   stage)` with the stage values repeated on each row. Reading taken: B, matching the charge's
   `(pin10, year, stage, values, deltas)` sketch and making every stage explicit.
2. **Meaning of "reduction dollars".** Reading A: signed delta (prior − current), netting increases. Reading B:
   positive deltas only, with increases in separate columns. Reading taken: B; net deltas remain derivable from
   the stage value sums, and increases are counted rather than silently discarded.
3. **Percent denominator.** Reading A: prior-stage sum over all pin14s. Reading B: prior-stage sum restricted to
   pin14s with a positive prior value. Reading taken: B, so no percent is computed against a zero/missing
   baseline; the excluded pin14s are counted in `zero_baseline_pin14_count`.
4. **2026 board blanks.** Reading A: omit 2026 BOARD rows entirely. Reading B: emit them with blank value and
   `BOARD_ABSENT` status. Reading taken: B, so coverage is explicit and no reduction is recorded for that stage.
5. **Overlap years.** Reading A: if the two value sources share a year, normalize or reconcile to one value.
   Reading B: record both values, never average. Reading taken: B (per the charge); measured overlap = 0 years,
   so no conflict row was required and the peer-source column is blank throughout.
6. **Universe scope for the current-assessment file.** Reading A: use all 34,578 derived pin10s. Reading B: filter
   to the 5,137 universe first. Reading taken: B, per the charge's binding filter; 414,244 rows excluded and
   counted.
7. **Owner-string attribution.** Reading A: split a pin10-year reduction across its co-owner strings. Reading B:
   attribute the full pin10-year reduction once to each owner string present there. Reading taken: B, with the
   non-additivity of owner totals declared in §6; 23 BLANK-status owner-year rows excluded and counted.
8. **Street-artifact rule on owner aggregates.** Reading A: reapply the D2 exclusion to `reduction_by_owner.csv`.
   Reading B: use D1's normalized exact owner strings; the D2 rule is a cluster rule inherited through cluster
   membership only. Reading taken: B, to avoid re-deriving another seat's exclusion rule; no owner string was
   silently dropped.
9. **Cluster attribution.** Reading A: count a pin only in its "primary" cluster. Reading B: count each member pin
   in every cluster that lists it. Reading taken: B (no primary cluster exists in D2's output), with cluster
   totals declared non-additive.
10. **Headline "total dollars reduced".** Reading A: mailed-to-board net only. Reading B: sum of positive stage
    reductions at both stages. Reading taken: B for `total_dollars_reduced_all_stages`, with the mailed-to-board
    net supplied as a separate column and the possible two-stage double count declared in §7.
