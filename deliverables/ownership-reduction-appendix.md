# Ownership and Reduction Appendix — Ward 44 parcel clusters, 1999-2026 (facts-only)

- Charge: `CHARGE-2E-SEATD-OWNERSHIP-v1` (goals G1-G7); this file is goal G7.
- Produced by micro-seat D9 (author) on 2026-11-24. Every number below is **quoted** from an
  artifact certified by the mechanic chain (`verification-mechanic.md` C1-C4;
  `verification-reproduction.md` G0, (a)-(f)). Nothing here was recomputed, averaged, or re-derived.
  Each table names its source file inline.
- Facts-only: source strings, counts, dollars, years, and mechanism labels. No characterization of any
  person, firm, or government body. The charge's fixed-string guardrail was run against this file:
  zero hits.
- Non-additivity, inherited from D3 and restated in the tables where it bites: a `pin10` can sit in both
  a mail-mechanism and a name-mechanism cluster, so per-cluster dollars do not sum to a ward total; and an
  owner-string aggregate attributes a `pin10`-year only in years that string is on record there, while a
  cluster aggregate covers all years on its member pins. Both conventions are D3's and are not altered here.

## 0. Inputs, authoritative artifacts, and what is verified

| role | artifact (authoritative) | sha256 | size | verified by |
|---|---|---|---|---|
| owner-year table | `owner_year.csv` | `ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392` | 407,797 data rows | D2 C2; D8 (b) |
| ownership clusters | `ownership_clusters.csv` | `3828684ea4a04d4c87498eb14669b76e56e76e80a71b8aeb916bf9d6ba7d6467` | 5,086 data rows | D2 C2; D8 (c) |
| reduction history | `appeal_reductions.csv` | `525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691` | 405,582 data rows | D2 C2; D8 (a) |
| reduction by owner | `reduction_by_owner.csv` | `da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948` | 39,209 data rows | D2 C2 |
| reduction by cluster | `reduction_by_cluster.csv` | `5b13d2106615e15d48924dcf856fbd69fecb695bcaecea9e283fb659644a8283` | 5,086 data rows | D2 C2 |
| appeal decisions | `appeal_decisions-v2.csv` | `c61b888ccd4c879da10c2059bf175f2abcdf46ee5305e5273016ead91f3eb663` | 162,767 data rows | D2 C2; D7; D8 (d) |
| sale ratios | `sale_ratios-v2.csv` | `6622a07c94e196ec15b1572ec874f4431e6ea74b33f264082dec1ed70799870e` | 20,123 data rows | D5r; D7/D8 chain |
| class shifts | `class_shifts.csv` | `11b249c473f482f0c113d7d70c9341e42bf5ad837c95302f326d556654984343` | 239 data rows | D2 C2; D8 (f) |

Two artifacts in this directory are **PRESERVED-DEFECTIVE and are not quoted anywhere below**:
`appeal_decisions.csv` (Assessor leg one-column offset; superseded by `appeal_decisions-v2.csv`) and
`sale_ratios.csv` (summary-row payload offset one column right of header; superseded by
`sale_ratios-v2.csv`). Mechanism-verified status of every figure used here: D2 (handoff shas, 9/9 under two
implementations), D8 (independent own-code recomputation, 6 checks REPRODUCED incl. a cell-by-cell
28-year reduction history). The e-prime serialization defect that D8 found was adjudicated
(`adjudicator-verdict-eprime.md`) and remedied by D5r; `sale_ratios-v2.csv` is the aligned artifact.

Frozen-input verification at this seat's first action: **12 of 12 sha256 MATCH, 0 MISMATCH** (charge table
plus the two charge pins), so the corpus quoted below is byte-unchanged.

## 1. Ownership clusters — structure and census

Source for this section: `ownership_clusters.csv` (5,086 rows, 18 columns).

- Total clusters: **5,086** — **3,297** `CLUSTER-BY-MAIL` and **1,789** `CLUSTER-BY-NAME`. Every row
  carries exactly one of those two mechanism labels (0 unlabeled).
- Mechanisms, as defined by D2: `CLUSTER-BY-MAIL` = one exact normalized `mail_name` string shared by
  two or more member owner strings or by two or more `pin10`; `CLUSTER-BY-NAME` = one exact normalized
  `owner_name` string spanning two or more `pin10`. No street-address clustering and no similarity
  matching is used anywhere.
- Size distribution by `pin_count`: sum over all clusters **12,256**; maximum **263**; clusters with 10 or
  more PINs **71**; with 5 or more **229**; with exactly 2 **3,094**. Distinct `pin10` covered by at
  least one cluster: **2,990** of the 5,133-pin universe.
- Member-string distribution (`member_string_count`): 1 string **3,479** clusters; 2 strings **1,482**;
  3 **92**; 4 **12**; 5 **8**; 7 **2**; 8 **2**; 12 **1**; 14 **1**; 18 **1**; 23 **1**; 39 **2**; 48 **1**;
  68 **1**; 69 **1**. Clusters with two or more member strings: **1,607**.
- Assessment coverage in the latest year (2026): `assessed_value_stage` is `CERTIFIED` on **5,033**
  clusters and `NONE` on **53**; **102** clusters carry `assessed_total` = 0; **186** clusters have
  `pins_with_assessment` below `pin_count` (partial coverage). Inherited convention: 2026 board values are
  blank in the current-assessment file on every row, so certified is the reported latest-year stage, per
  `close-D2.md` §7 and `close-D3.md` §7.

### 1.1 Largest clusters by `pin_count` (quoted, `ownership_clusters.csv`)

| cluster_id | mechanism | exact key | pin_count | member strings | assessed_total (2026) | first-last year |
|---|---|---|---:|---:|---:|---|
| N-000001 | CLUSTER-BY-NAME | `EXEMPT` | 263 | 1 | 22,782,880 | 1999-2023 |
| M-000002 | CLUSTER-BY-MAIL | `TAXPAYER OF` | 241 | 18 | 198,326,908 | 1999-2026 |
| N-000003 | CLUSTER-BY-NAME | `TAXPAYER OF` | 236 | 1 | 202,770,373 | 1999-2026 |
| N-000004 | CLUSTER-BY-NAME | `CHICAGO TRANSIT AUTHOR` | 99 | 1 | 551,929 | 2016-2026 |
| M-000005 | CLUSTER-BY-MAIL | `CHICAGO TITLE LAND TRU` | 70 | 39 | 97,079,644 | 2006-2026 |
| N-000006 | CLUSTER-BY-NAME | `CHICAGO TITLE LAND TRU` | 44 | 1 | 59,856,452 | 1999-2026 |
| M-000007 | CLUSTER-BY-MAIL | `TAX PAYER OF` | 32 | 3 | 99,588,842 | 1999-2026 |
| M-000008 | CLUSTER-BY-MAIL | `ADVOCATE HEALTH` | 30 | 5 | 342,900 | 1999-2026 |
| N-000009 | CLUSTER-BY-NAME | `TAX PAYER OF` | 30 | 1 | 90,618,633 | 1999-2026 |
| M-000010 | CLUSTER-BY-MAIL | `ICM PROPERTIES INC` | 29 | 1 | 6,369,323 | 2005-2026 |

Several of these keys are generic record-keeping strings that appear verbatim in the assessor's owner field
(`EXEMPT`, `TAXPAYER OF`, `TAX PAYER OF`, `CURRENT OWNER`). They are retained as exact strings under D2's
labeling rule and carry no attribution; they are listed here because they are the largest clusters by size,
not because they identify an actor. Owner strings in this data are truncated to 20 characters by the
assessor (charge DEFECT LEDGER D2), which is visible in keys such as `CHICAGO TITLE LAND TRU`; exact-match
fragmentation is a declared limitation and clusters are not repaired.

### 1.2 Street-artifact exclusion (inherited rule, applied and counted)

Rule label written on every row: `EXCLUDED-STREET-ARTIFACT`. The test excludes a string beginning with a
1-5 digit house number (optionally a second number) followed by whitespace and containing a street-token
from a lexicon built from the frozen property-address field (token present on 5 or more distinct `pin10`;
53 lexicon tokens). D2 measured **589** distinct owner strings, **5,457** owner-year rows, and **798** mail
keys excluded; the D8 mechanic's independent re-implementation measured **590 / 5,465 / 798** and showed the
one-string difference changes **no emitted cluster, no `pin_count`, and no member-string set**
(`verification-reproduction.md` §3.3). Both measurements are stated; neither is corrected here.

## 2. Assessment-reduction history, 1999-2026

Source for this section: `appeal_reductions.csv` (405,582 data rows = 135,194 `pin10`-year-source groups x
3 stage rows), as certified by `close-D3.md` §4-§5 and independently reproduced in
`verification-reproduction.md` §1.1-§1.2 (168 per-year cells, 0 mismatches; plus a 606-cell group sample and
a full 28-year re-derivation of one parcel).

- Coverage: **135,194** `pin10`-year groups spanning **1999-2026** (all 28 years present, no gaps). Sources:
  `HISTVAL` 329,583 stage rows (1999-2021) and `R6` 75,999 stage rows (2022-2026). Row status: `OK`
  **400,549**; `BOARD_ABSENT` **5,033** (exactly the 2026 in-universe groups, whose board value is blank in
  the source). The two value sources' year sets are disjoint, so there is no overlap year and no
  both-values conflict row.
- Stage convention (D3, inherited): certified-stage delta = mailed minus certified; board-stage delta =
  certified minus board; cumulative = mailed minus board. Reduction dollars are the sum of positive
  deltas; increases are carried in separate columns and are never called reductions. Percent denominators
  require a positive prior-stage base, so no reduction is computed against a zero or missing baseline.

### 2.1 Stage totals (quoted, `appeal_reductions.csv`; as recorded in `close-D3.md` §5)

| stage | rows | summed value (dollars) | reduction dollars | reduction events | increase dollars | increase events | largest single reduction | zero-baseline pin14s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MAILED (baseline) | 135,194 | 25,600,910,034 | — | — | — | — | — | — |
| CERTIFIED (vs mailed) | 135,194 | 24,721,808,052 | 914,693,536 | 55,315 | 35,591,554 | 305 | 141,083,786 | 5,940 |
| BOARD (vs certified) | 135,194 | 22,782,039,018 | 660,431,417 | 81,562 | 3,743,056 | 507 | 8,416,456 | 5,732 |

Mailed-to-board cumulative reduction over board-present groups: **1,564,272,314** dollars. Largest single
cumulative reduction at one `pin10`-year: **141,282,304** dollars at `pin10` 1420104007, year 2023, source
R6 (`close-D3.md` §5; full 28-year history for that parcel reproduced cell-by-cell in
`verification-reproduction.md` §1.4). 2026 carries a BOARD row with blank value and status `BOARD_ABSENT` on
all 5,033 in-universe groups; no certified value is substituted as a board value, and the 2026 board-stage
reduction is 0 by that convention, not by measurement of a zero.

### 2.2 Per-year figures (quoted, `appeal_reductions.csv`; table as printed in `close-D3.md` §5 and
re-derived cell-for-cell in `verification-reproduction.md` §1.2)

Columns: `groups` = `pin10`-year groups that year; `red mc` / `ev mc` = mailed-to-certified reduction dollars
and events; `red cb` / `ev cb` = certified-to-board reduction dollars and events; `red mb` = mailed-to-board
cumulative dollars.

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

Note on 2023: the 249,546,488 mailed-to-certified figure for that year is dominated by a small number of
large deltas; the single largest is the 141,282,304 cumulative reduction at `pin10` 1420104007 named in
§2.1. The table reports dollars and events as recorded, with no attribution and no characterization.

## 3. Per-cluster reduction table

Source: `reduction_by_cluster.csv` (5,086 rows, one per D2 cluster, inheriting `cluster_id`, `mechanism`,
`cluster_key` and `member_pins` verbatim; 0 unlabeled). Reductions on a cluster are summed over its member
pins across all years and both value sources.

**Non-additivity (inherited, D3 §6):** the same `pin10` can belong to a mail-key cluster and a name-key
cluster, so these dollars must not be summed down the column. Rows that share an identical member-pin set
(e.g. a mail cluster and a name cluster covering the same two PINs) therefore carry identical figures — that
is a duplicate reading of one parcel pair, not a second reduction event.

| cluster_id | mechanism | exact key | member pins | assessed_total (2026) | total reduced, all stages | mailed-to-board | events | largest single |
|---|---|---|---:|---:|---:|---:|---:|---:|
| M-000912 | CLUSTER-BY-MAIL | `ANTONIO FS BALAIS` | 2 | 193,315 | 244,187,209 | 244,187,209 | 9 | 141,282,304 |
| M-001113 | CLUSTER-BY-MAIL | `CLARK APTS LLC` | 2 | 193,315 | 244,187,209 | 244,187,209 | 9 | 141,282,304 |
| N-002578 | CLUSTER-BY-NAME | `ANTONIO FS BALAIS` | 2 | 193,315 | 244,187,209 | 244,187,209 | 9 | 141,282,304 |
| N-002739 | CLUSTER-BY-NAME | `CLARK APTS LLC` | 2 | 193,315 | 244,187,209 | 244,187,209 | 9 | 141,282,304 |
| N-000003 | CLUSTER-BY-NAME | `TAXPAYER OF` | 236 | 202,770,373 | 145,169,687 | 144,391,205 | 66,192 | 680,667 |
| M-000002 | CLUSTER-BY-MAIL | `TAXPAYER OF` | 241 | 198,326,908 | 132,485,223 | 131,706,741 | 64,269 | 680,667 |
| M-000005 | CLUSTER-BY-MAIL | `CHICAGO TITLE LAND TRU` | 70 | 97,079,644 | 81,668,521 | 81,605,039 | 36,392 | 834,569 |
| M-000007 | CLUSTER-BY-MAIL | `TAX PAYER OF` | 32 | 99,588,842 | 71,347,262 | 71,347,262 | 35,649 | 1,554,045 |
| N-000009 | CLUSTER-BY-NAME | `TAX PAYER OF` | 30 | 90,618,633 | 67,540,857 | 67,540,857 | 33,914 | 1,554,045 |
| N-000006 | CLUSTER-BY-NAME | `CHICAGO TITLE LAND TRU` | 44 | 59,856,452 | 57,985,350 | 57,933,868 | 21,591 | 834,569 |
| M-000012 | CLUSTER-BY-MAIL | `CURRENT OWNER` | 27 | 51,851,117 | 47,269,970 | 47,269,970 | 22,569 | 179,820 |
| M-000425 | CLUSTER-BY-MAIL | `BROADWAY AND HARBOR LL` | 3 | 5,866,801 | 39,182,036 | 39,182,036 | 48 | 9,818,055 |

Reading notes for this table, all from the same CSV: the four top rows are two parcels (`1420104006`,
`1420104007`) reached by two strings and two mechanisms, so their identical figures are one parcel pair.
`M-000425` covers `1421304011`, `1421304012`, `1421304032` and carries the largest single reduction in the
table after the parcel pair (9,818,055). The `TAXPAYER OF`, `TAX PAYER OF` and `CURRENT OWNER` rows are the
generic record-keeping strings described in §1.1.

### 3.1 Per-owner reduction aggregates (selected, quoted, `reduction_by_owner.csv`)

Owner aggregates attribute a `pin10`-year's reduction once to each non-blank owner string recorded at that
`pin10`-year (D3 §6), so they are non-additive across owners and differ from cluster aggregates, which cover
all years on the member pins. Top rows by `total_dollars_reduced_all_stages`:

| owner_name (exact, normalized) | pins | pin10-years | first-last | total reduced | mailed-to-board | events | largest single |
|---|---:|---:|---|---:|---:|---:|---:|
| `CLARK APTS LLC` | 2 | 24 | 2015-2026 | 244,178,785 | 244,178,785 | 8 | 141,282,304 |
| `TAXPAYER OF` | 236 | 2,229 | 1999-2026 | 63,463,505 | 63,452,285 | 40,024 | 223,639 |
| `BROADWAY AND HARBOR LL` | 3 | 24 | 2019-2026 | 37,705,863 | 37,705,863 | 15 | 9,818,055 |
| `WRIGLEY FIELD HOLDINGS` | 3 | 31 | 2016-2026 | 21,700,711 | 21,353,786 | 11 | 8,416,456 |
| `FORMAN REALTY CORP` | 6 | 144 | 1999-2026 | 20,744,249 | 19,879,710 | 64 | 3,199,086 |
| `BROADWAY AT SURF LESSE` | 5 | 45 | 2018-2026 | 18,899,685 | 18,899,685 | 45 | 3,662,400 |
| `TAX PAYER OF` | 30 | 176 | 1999-2016 | 16,854,892 | 16,854,892 | 9,887 | 458,226 |
| `BAI CENTURY LLC` | 19 | 209 | 2016-2026 | 16,599,118 | 16,599,118 | 113 | 1,524,301 |

`reduction_by_owner.csv` holds 39,209 rows; the sum of `contribution_count` is 407,774, i.e. the 407,797
owner-year rows less the 23 whose owner name is blank (D3 §6).

## 4. Per-cluster sale-ratio table, 2022-2026

Source: `sale_ratios-v2.csv`, `record_type` = `CLUSTER_SUMMARY` rows, read **header-keyed** (the artifact is
the adjudicator-remedied v2: 39-field header; the constant `derived:sale_ratios.csv` at field index 39 is an
unheadered provenance tag and is not a column value; summary `source_file` is empty by the remedy spec).
File census: 20,123 data rows = 4,830 `SALE` + 11,635 `OWNER_SUMMARY` + 3,658 `CLUSTER_SUMMARY`.

Inherited conventions for these rows (D5/D5r, D8 §5): a ratio is sale price divided by the same-year
assessment sum for the `pin10`; ratios exist only where a same-year assessment counterpart exists — the
independently recounted exclusion count is **0** of 4,830 detail rows (0 rows carry an `assessment_status`
other than `MATCHED`), and 1999-2021 sales are outside scope by the charge, not excluded. 2026 board is
blank in the source, so `primary_ratio_stage` is certified there and board cells are empty. Summary counts
are marked non-additive per row (`FULL_EVENT_COUNT_PER_CLUSTER_NONADDITIVE`).

| cluster_id | exact key | sale events | mailed cells / mean / median | certified cells / mean / median | board cells / mean / median |
|---|---|---:|---|---|---|
| N-000003 | `TAXPAYER OF` | 1,788 | 1,788 / 0.438990 / 0.070804 | 1,788 / 0.440494 / 0.071916 | 1,602 / 0.440498 / 0.073370 |
| M-000002 | `TAXPAYER OF` | 1,714 | 1,714 / 0.468867 / 0.077906 | 1,714 / 0.470450 / 0.077906 | 1,532 / 0.472682 / 0.079682 |
| M-000005 | `CHICAGO TITLE LAND TRU` | 858 | 858 / 0.358216 / 0.047817 | 858 / 0.359051 / 0.047817 | 757 / 0.355517 / 0.046824 |
| M-000007 | `TAX PAYER OF` | 877 | 877 / 0.092334 / 0.047327 | 877 / 0.092371 / 0.047327 | 781 / 0.095172 / 0.047072 |
| N-000009 | `TAX PAYER OF` | 811 | 811 / 0.091379 / 0.046824 | 811 / 0.091415 / 0.046824 | 721 / 0.093930 / 0.045639 |
| N-000006 | `CHICAGO TITLE LAND TRU` | 542 | 542 / 0.183181 / 0.049281 | 542 / 0.183327 / 0.049281 | 471 / 0.186198 / 0.049201 |
| M-000012 | `CURRENT OWNER` | 521 | 521 / 0.121275 / 0.048101 | 521 / 0.121672 / 0.048101 | 468 / 0.126461 / 0.048101 |
| M-000145 | `PEAK PROPERTIES` | 1 | 1 / 9.292929 / 9.292929 | 1 / 12.997288 / 12.997288 | 0 / (empty) / (empty) |
| N-000160 | `PEAK PROPERTIES` | 1 | 1 / 9.292929 / 9.292929 | 1 / 12.997288 / 12.997288 | 0 / (empty) / (empty) |
| M-000179 | `DLG MANAGEMENT` | 1 | 1 / 52.115477 / 52.115477 | 1 / 52.115477 / 52.115477 | 1 / 52.115477 / 52.115477 |
| N-000213 | `DLG MANAGEMENT` | 1 | 1 / 52.115477 / 52.115477 | 1 / 52.115477 / 52.115477 | 1 / 52.115477 / 52.115477 |

Four clusters named in §3 (`M-000912`, `M-001113`, `N-002578`, `N-002739`, and `M-000425`) have **no**
`CLUSTER_SUMMARY` row in `sale_ratios-v2.csv`: no 2022-2026 sale event falls on their member pins. That is
recorded as absence, not as a zero.

Extremes in the same file, for scale (all `CLUSTER_SUMMARY`, header-keyed): highest certified mean ratio with
5 or more events is 842.082849 (median 175.986543) and the lowest is 0.016712 (median 0.014803); the low
values sit on large-assessed parcels where sale price is a small fraction of assessment, and the high values
on parcels where assessment is a small fraction of sale price. Ratios are arithmetic outputs of two recorded
values, not a valuation judgment.

## 5. Per-cluster class-shift table

Source: `class_shifts.csv` (239 data rows, 36 columns; uniform 36 fields on all rows, 0 ragged — the "33"
in `close-D5.md` was an orchestrator miscount, corrected). Each shift cites the R6 file lines it derives
from in `from_year_r6_lines` / `to_year_r6_lines`; the D7/D8 chain resolved all 480 citation tokens with
matching `pin10` and year, 0 mismatches.

Global census of the file: **239** shifts on **207** distinct `pin10`. Shift-year pairs: 2022→2023 **44**,
2023→2024 **100**, 2024→2025 **51**, 2025→2026 **44**. `tax_relevance`: `TAX_RELEVANT` **186**,
`NOT_TAX_RELEVANT` **27**, `UNDETERMINED` **26**. `observed_direction`: `INCREASE` **147**, `DECREASE` **66**,
`FLAT` **26**. Cross-tabulation of predicted against observed direction with the relevance flag:

| predicted | observed | tax_relevance | shifts |
|---|---|---|---:|
| INCREASE | INCREASE | TAX_RELEVANT | 132 |
| DECREASE | DECREASE | TAX_RELEVANT | 54 |
| INCREASE | DECREASE | NOT_TAX_RELEVANT | 12 |
| DECREASE | INCREASE | NOT_TAX_RELEVANT | 15 |
| INCREASE | FLAT | UNDETERMINED | 20 |
| DECREASE | FLAT | UNDETERMINED | 6 |

The rule behind the flag is the charge's measured-direction test: a shift is marked tax-relevant only where
the assessed value moved in the direction the class change predicts, measured from the same parcel's own
values around the shift year. `FLAT` observations are `UNDETERMINED` rather than asserted one way; one shift,
`CLS-000015` (`pin10` 1420117012, 2024→2025, class 200→100), is `UNDETERMINED` because class 200 is absent
from the class-translation reference table and its description is recorded as `NOT_IN_CLASS_TABLE` — declared,
not guessed.

Shifts landing on member pins of the clusters tabulated in §3 (same file; `verified` deltas are certified-stage):

| shift_id | cluster | pin10 | from year/class | to year/class | predicted | observed | certified delta | tax_relevance |
|---|---|---|---|---:|---|---|---:|---|
| CLS-000159 | N-000003 | 1428107046 | 2025 / 211 | 2026 / 315 | INCREASE | INCREASE | 125,344.000000 | TAX_RELEVANT |
| CLS-000192 | N-000003 | 1429204042 | 2025 / 299 | 2026 / 211 | INCREASE | INCREASE | 70,638.000000 | TAX_RELEVANT |
| CLS-000184 | M-000005 | 1429202025 | 2024 / 100 | 2025 / 208 | INCREASE | INCREASE | 50,598.000000 | TAX_RELEVANT |
| CLS-000185 | M-000005 | 1429202026 | 2023 / 203 | 2024 / 100 | DECREASE | DECREASE | −32,943.000000 | TAX_RELEVANT |
| CLS-000186 | M-000005 | 1429202026 | 2024 / 100 | 2025 / 208 | INCREASE | INCREASE | 50,598.000000 | TAX_RELEVANT |
| CLS-000226 | M-000005 | 1429223013 | 2023 / 211 | 2024 / 278 | INCREASE | INCREASE | 61,709.000000 | TAX_RELEVANT |
| CLS-000011 | M-000007 | 1420110039 | 2023 / 318 | 2024 / 236 | INCREASE | INCREASE | 149,839.000000 | TAX_RELEVANT |
| CLS-000151 | M-000007 | 1428102001 | 2024 / 527 | 2025 / 318 | DECREASE | DECREASE | −287,654.000000 | TAX_RELEVANT |
| CLS-000004 | M-000010 | 1420108013 | 2024 / 212 | 2025 / 211 | DECREASE | FLAT | 0.000000 | UNDETERMINED |

No shift falls on the member pins of `M-000912`, `M-001113`, `N-002578`, `N-002739`, `M-000145`, `N-000160`,
`M-000179`, `N-000213`, or `M-000425` — recorded as absence of a shift in `class_shifts.csv`, not as a
finding about those parcels.

## 6. Appeal-decision facts

Source: `appeal_decisions-v2.csv` (162,767 data rows, 43 columns; 0 ragged). Container: **120,697** BOR-leg
rows and **42,070** Assessor-leg rows; `practitioner_layer_label` carries exactly two values,
`BOR_APPELLANT_AND_ATTORNEY_FIELDS` (120,697) and `ASSESSOR_AGENT_FIELDS` (42,070), with no person name in
that field. Coverage: **4,692** distinct `pin10`, decision years **1999-2026**. Per-leg year census as
measured on disk (source-specific, not a gap): BOR leg **2010-2025**, every year present, ranging from 3,698
rows (2020) to 14,316 rows (2018); Assessor leg **1999** 265, **2000** 7,241, **2003** 3, **2004** 1,
**2020** 1, **2021** 10,642, **2022** 3,832, **2023** 2,203, **2024** 13,055, **2025** 3,288, **2026** 1,539
— i.e. substantive in 2000 and 2021-2026, with single-digit or single-row years in the source rows. BOR-leg outcome as recorded:
`No Change` 66,570, `Decrease` 53,746, `Increase` 381. Outcomes are reported exactly as filed; no
characterization is added and no owner attribution is made from a decision row.

Practitioner names are recorded verbatim from the source and ride only on their own decision rows (D8 §4.4
compared all 162,767 rows against the frozen sources with 0 mismatches). Per-cluster counts and the most
frequent names as filed, for the pins of the clusters whose keys matched §7:

| cluster | key | decision rows | BOR / Assessor | years | BOR outcomes (as filed) |
|---|---|---:|---|---|---|
| M-000145 / N-000160 | `PEAK PROPERTIES` | 79 | 61 / 18 | 2010-2026 | No Change 35, Decrease 26 |
| M-000179 / N-000213 | `DLG MANAGEMENT` | 55 | 39 / 16 | 1999-2025 | No Change 24, Decrease 15 |
| M-000010 | `ICM PROPERTIES INC` | 461 | 339 / 122 | 1999-2026 | No Change 230, Decrease 109 |

Names as filed on those decision rows (verbatim strings from `appeal_decisions-v2.csv`; a name may appear
because it is the appellant of record or the representative of record on that row — the fields do not
distinguish beyond what they state, per charge DEFECT LEDGER D4):

- `PEAK PROPERTIES` pins — attorney firm names as filed: `RICHARD SHAPIRO, ATTORNEY` 13, `FIELD & GOLDBERG, LLC` 8, `REVELIOTIS LAW` 6, `ROBERT H ROSENFELD & ASSOCIATES LLC` 5, `MUCH SHELIST, P.C.` 5. Appellant strings as filed: `DAVID JUSTIN KLING` 13, `JOHN DAVIDOFF` 9, `1230 W GRACE LLC` 6, `JAMES DEPREE` 6. Assessor agent names as filed: `ROBERT H ROSENFELD` 5, `JAMES A. FIELD` 4, `ERIC FELDMAN` 3, `RICHARD SHAPIRO` 3.
- `DLG MANAGEMENT` pins — attorney firm names as filed: `RAILA & ASSOCIATES PC` 24, `RAILA & ASSOCIATES` 15. Appellant strings as filed: `DLG MANAGEMENT` 24, `DAVID GASSMAN` 15. Assessor agent name as filed: `PAULA RAILA` 11.
- `ICM PROPERTIES INC` pins — attorney firm names as filed: `FIELD & GOLDBERG, LLC` 129, `SARNOFF & BACCASH` 90, `SKIDELSKY & ASSOCIATES` 76, `SIEGEL & CALLAHAN PC` 11, `GORDON & PIKARSKI` 9. Appellant strings as filed: `SOUTHPORT PROPERTIES,` 65, `ICM PROPERTIES INC` 52, `SAWBILL PROPERTIES, LL` 32, `SOUTHPORT PROPERTIES` 23. Assessor agent names as filed: `JAMES A. FIELD` 56, `JAMES SARNOFF` 17, `ROBERT M SARNOFF` 16, `ROBERT H ROSENFELD` 4.

These are counts of strings on decision rows for parcels in those clusters. They are not a statement about
who the decision rows concern beyond the fields as filed, and they establish no relationship between any
named firm or person and any other named party.

## 7. Dossier overlap — exact roster-string and cluster-member matches only

Method (as mandated by the G7 text and the 2026-11-24 AMENDMENT): the **full 95-row** donor entity roster
(`donor_entity_roster.csv`, sha `b278f69b45ab15ad9b6d922181602928ea4dcf88c393e801e248f24f583bd643`) is
tested as one uniform set against this appendix's own artifacts — no entity receives attention, ordering, or
prominence from any source other than an exact string equality. The test is exact normalized equality
(inherited convention: strip, collapse internal whitespace, uppercase; no punctuation removal, no token
reordering, no similarity) of a roster `entity` or `variant` string against (a) the normalized `owner_name`
and `mail_name` values in `owner_year.csv` and (b) cluster keys and cluster member strings in
`ownership_clusters.csv`.

Measurement: the 95 roster rows reduce to **94 distinct normalized strings**. **5 roster rows** match an
exact string; those rows carry **4 distinct strings**. **90 roster rows** have no exact match and are not
named here — under the AMENDMENT, a roster entity appears in this appendix only when an exact match exists.
No cluster in `ownership_clusters.csv` contains two or more distinct roster entities (measured 0).

| roster row | roster entity | type | donor | matched exact string | mechanism | PINs | cluster(s) |
|---|---|---|---|---|---|---:|---|
| R0024 | `DLG Management` | EMPLOYER | Gassman, David | `DLG MANAGEMENT` | exact owner-string + exact mail-string | 5 | `M-000179` (CLUSTER-BY-MAIL), `N-000213` (CLUSTER-BY-NAME) |
| R0074 | `Peak Properties` | ORGANIZATION | Peak Properties | `PEAK PROPERTIES` | exact owner-string + exact mail-string | 6 | `M-000145` (CLUSTER-BY-MAIL), `N-000160` (CLUSTER-BY-NAME) |
| R0094 | `Peak Properties` | ORGANIZATION | Peak | `PEAK PROPERTIES` | same string as R0074 | 6 | `M-000145`, `N-000160` |
| R0005 | `GB Property Management` | EMPLOYER | Berkowitz, Greg | `GB PROPERTY MANAGEMENT` | exact owner-string + exact mail-string | 1 | none (single PIN, below the two-PIN name-cluster threshold) |
| R0034 | `Jennifer Koehler` | LOBBYIST | Jennifer Koehler | `JENNIFER KOEHLER` | exact owner-string + exact mail-string | 1 | none (single PIN) |

R0074 and R0094 are two roster rows carrying the same entity string; they are reported as two rows because
the roster holds two rows, and they resolve to one string and one parcel set. That is a roster deduplication
fact, not a second match.

### 7.1 Per-matched-string facts, each from its own source file

**`DLG MANAGEMENT`** — `ownership_clusters.csv`: `M-000179` and `N-000213`, member strings `DLG MANAGEMENT`
(exactly one member string, `member_string_count` = 1), `pin_count` 5, `first_year` 2007, `last_year` 2026,
`assessed_total` 771,281 (`CERTIFIED`; `mailed_total` 771,281, `board_total` 0 — the 2026 board-absent
convention of §1). `reduction_by_cluster.csv`: total reduced all stages 1,382,902; mailed-to-board
1,310,827; events 53; largest single 99,934. `reduction_by_owner.csv` (owner-string attribution, years in
which the string is on record at those pins): total 831,520; mailed-to-board 759,445; events 27; largest
single 97,876. `sale_ratios-v2.csv` `CLUSTER_SUMMARY`: 1 sale event; certified mean ratio 52.115477.
`class_shifts.csv`: no shift on the member pins.

Because the two clusters each carry exactly one member string — the key itself — there is no second owner
string in either cluster. There is therefore no co-mailing companion to report for this string.

**`PEAK PROPERTIES`** — `ownership_clusters.csv`: `M-000145` and `N-000160`, member strings `PEAK PROPERTIES`
(one member string, `member_string_count` = 1), `pin_count` 6, `first_year` 2000, `last_year` 2017,
`assessed_total` 929,649 (`CERTIFIED`; `mailed_total` 989,260, `board_total` 0). `reduction_by_cluster.csv`:
total reduced all stages 974,949; mailed-to-board 915,338; events 56; largest single 84,875.
`reduction_by_owner.csv`: total 47,468; mailed-to-board 47,468; events 6; largest single 18,007.
`sale_ratios-v2.csv` `CLUSTER_SUMMARY`: 1 sale event, certified mean ratio 12.997288. `class_shifts.csv`: no
shift on the member pins. Member strings: one — no co-mailing companion.

**`GB PROPERTY MANAGEMENT`** — exact match in `owner_year.csv` only; not a cluster key (its string spans one
`pin10`, `1428111050`, below the two-PIN name-cluster threshold and outside the two-member-string mail
threshold). `owner_year.csv`: 12 owner-year rows, years 2015-2026, one PIN; the string is both the
`owner_name` and the `mail_name` on those rows. `reduction_by_owner.csv`: total 253,972; mailed-to-board
253,972; events 6; largest single 86,561. No `CLUSTER_SUMMARY` row (no cluster); no class shift.

**`JENNIFER KOEHLER`** — exact match in `owner_year.csv` only; one `pin10`, `1420215046`, 3 owner-year rows,
years 2004-2006; string is both the `owner_name` and the `mail_name` on those rows. `reduction_by_owner.csv`:
total 0; mailed-to-board 0; events 0. No cluster; no `CLUSTER_SUMMARY` row; no class shift. The three rows
correspond to a short holding window, which is why no reduction event is recorded against the string.

### 7.2 Co-mailing statement (mechanism-labeled)

The G7 text names co-mailing as the fact a mail-mechanism cluster can establish. For the four matched
strings: each mail cluster that contains a matched string contains **only** that string as its member set
(`member_string_count` = 1 in `M-000145` and `M-000179`), so no co-mailing companion is recorded for any
matched entity in this inventory. In `ownership_clusters.csv` as a whole, 1,607 clusters do carry two or
more member strings (§1); none of them contains a roster entity, measured directly. The co-mailing fact
therefore does not attach to any donor-roster entity here, and none is asserted.

### 7.3 What this section does not do

It does not attribute a reduction, a ratio, or a class shift to a donor. It does not treat a near-identical
string as a match: the inherited normalization removes no punctuation, so a roster string that differs from a
recorded owner string by punctuation is **not** the same string and is not carried forward (count of such
roster rows is declared in `close-report-d.md` under AMBIGUITIES, with names withheld for the same reason the
90 unmatched rows are withheld). It does not prioritize any entity: the table is ordered by roster id, which
is the roster's own order, and every fact in §7.1 is read from the same files in the same way for all four
strings.

## 8. Traceability and guardrail

- Every figure above is a quoted cell or a quoted aggregate from the named CSV, and every CSV is a
  mechanic-verified artifact whose sha reproduces (D2 C2 9/9; D8 independent recomputation). Five
  spot-checks of the acceptance falsifier, all resolving to file rows: §2.1 largest cumulative reduction
  141,282,304 (D8 §1.4, full 28-year history) ; §3 `M-000425` largest single 9,818,055
  (`reduction_by_cluster.csv`); §4 `N-000003` certified mean 0.440494 (`sale_ratios-v2.csv`
  `CLUSTER_SUMMARY`, header-keyed); §5 `CLS-000040` certified delta 117,149.000000
  (`class_shifts.csv`; D8 §6.1 recompute exact); §6 `DLG MANAGEMENT` assessor agent `PAULA RAILA` 11
  (`appeal_decisions-v2.csv`, `agent_name_as_filed` on the member pins).
- Facts-only fixed-string guardrail (the charge-inline list): **0 hits** in this file.
- No cost figure appears in this file. No source file was edited. No git operation was run.
