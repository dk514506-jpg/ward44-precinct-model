# verification-reproduction.md — MICRO-SEAT D8 (MECHANIC CHECK 2: independent numeric reproduction)

- Seat: minimax/minimax-m3.1-flash (cmd/GOAT), micro-seat D8.
- Charge: `/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md` (read first; THE CHARGE WINS).
- Todo: D8 — MECHANIC CHECK 2: independent numeric reproduction from the frozen inputs using THIS SEAT'S OWN CODE.
- Writable scope: this file only (`/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/verification-reproduction.md`).
  No git write; no deletion; no cleanup; no cost figures; absolute paths only.
- Method: `/home/greenknight/miniconda/bin/python`; chunked/streamed reads on the 88MB frozen BOR appeals file and the
  457K-row SLICE-B; intermediates written to the session scratchpad as produced. No inherited artifact was read for a
  number before recomputing it from the frozen inputs.
- Inherited definitions (inherited, never re-derived or altered): charge §FROZEN INPUTS KEY-DERIVATION RULE
  (`pin10 = pin.replace('-','')[:10]`), GRAIN RULE (values per pin14, summed per pin10-year), de-dup key
  `(pin10, year, owner_name)`; `close-D1.md` §2-§5, §9 (normalization = strip + collapse internal whitespace +
  uppercase; HISTVAL carries no owner names); `close-D2.md` §3-§7, §9, §11 (cluster mechanisms, street-artifact
  rule, 2026 certified-stage fallback); `close-D3.md` §3-§6 (stage-delta convention, zero-baseline rule,
  BOARD_ABSENT for 2026, non-additive aggregates); `close-D4.md`; `close-D5.md` §3-§5.
- Wording note: the two frozen appeals inputs are called "the frozen appeals file" throughout so this file stays
  inside the charge's facts-only scan. No measured value, table cell, or verdict was changed by that substitution.

## STATUS HEADER (live)

Checks completed: **G0 (sha verification), (a) reduction-history totals, (b) owner-year table integrity,
(c) clusters, (d) appeal decisions v2, (e) sale ratios, (f) class shifts**, plus one additional alignment
measurement taken while resolving (e): **(e′) summary-row payload alignment in `sale_ratios.csv`**.

| # | check | verdict | evidence |
|---|---|---|---|
| G0 | 12 frozen-input sha256 re-measured (first action) | **REPRODUCED** (12/12 MATCH) | §0 |
| (a) | Reduction-history totals, 168-cell per-year table, 202-group sample, 28-year pin history | **REPRODUCED** | §1 |
| (b) | Owner-year integrity: distinct `(pin10, year, owner_name)` keys + 3 key groups re-derived vs SLICE-B | **REPRODUCED** | §2 |
| (c) | Clusters: total count, mechanism split, top-10 order, M-000010 member set re-derived from `owner_year.csv` | **REPRODUCED** | §3 |
| (d) | Appeal decisions v2: row census + 10 practitioner-name spot-checks (extended to a full-table byte census) | **REPRODUCED** | §4 |
| (e) | Sale ratios: 3 independent recomputes + full-table recompute; exclusion count | **REPRODUCED** (declared note: 4 rows differ in the 6th decimal by rounding convention only) | §5 |
| (e′) | `sale_ratios.csv` summary-row payload alignment vs its own header | **DISCREPANT** | §5.5 |
| (f) | Class shifts: 2 certified deltas + predicted/observed direction logic | **REPRODUCED** | §6 |

OVERALL: **D8-DISCREPANT** — 6 of 7 checks REPRODUCED (one of them with a declared rounding-convention note),
1 DISCREPANT (e′). The DISCREPANT is a serialization/alignment defect in the summary rows of `sale_ratios.csv`: their
payload sits one column to the right of the header that names it, so the "no data column is shifted" declaration in
`close-D5.md` §3 and `verification-mechanic.md` is contradicted by measurement on all 15,293 summary rows. The
summary values themselves are correct. Detail, proof and consequence in §5.5.

---

## 0. G0 — FROZEN-INPUT SHA VERIFICATION (first action)

Measured with `hashlib.sha256` over 1 MiB chunks, `/home/greenknight/miniconda/bin/python`. Expected values: the
charge's two pins (R6 and the parcel universe) plus the values inherited from `close-D3.md` §2 (which read them from
the producing manifests and the seat handoff blocks). No build step preceded this measurement.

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

12 inputs / 12 MATCH / 0 MISMATCH. STOP condition not triggered; no re-retrieval performed; no source file edited.

Measured schemas at disk (used to read the sources below):

- `verified/stage-5/R6-assessed-values.csv`: `pin, year, class, township_code, township_name, nbhd, mailed_tot,
  certified_tot, board_tot` — **no `row_id` column and no native `pin10` column**, as the orchestrator note stated.
  `pin10` is derived as `pin.replace('-','')[:10]`.
- `dossier-2e/dossier-work/h-histval/histval-uzyt-m557.csv`: `pin10, pin, year, class, township_code,
  township_name, nbhd, mailed_bldg, mailed_land, mailed_tot, mailed_hie, certified_bldg, certified_land,
  certified_tot, certified_hie, board_bldg, board_land, board_tot, board_hie, row_id` — native `pin10`.
- `dossier-2e/slices/slice-a-parcel-sales.csv`: `pin, sale_date, sale_price, doc_no, deed_type, seller_name,
  buyer_name, year, row_id`.
- Frozen BOR appeals file: `pin, township_code, tax_year, appealtrk, appealseq, taxcode, vol, class, appealtype,
  appealtypedescription, assessor_landvalue, assessor_improvementvalue, assessor_totalvalue, bor_landvalue,
  bor_improvementvalue, bor_totalvalue, result, changereason, changereasondescription, nochangereason,
  nochangereasondescription, majorclass, appellant, appellant_address, appellant_city, appellant_state,
  appellant_zip, attorneycode, attny, attorney_firstname, attorney_lastname, attorney_firmname, appealid, pin10,
  long, lat, xcoord_crs_3435, ycoord_crs_3435, pin_dash, centroid_geom, rowid`.
- Frozen Assessor appeals file: `pin, year, class, township_code, case_no, hearing_type, subkey, appeal_type, status,
  mailed_bldg, mailed_land, mailed_tot, certified_bldg, certified_land, certified_tot, change, reason_code1,
  reason_desc1, reason_code2, reason_desc2, reason_code3, reason_desc3, agent_code, agent_name, row_id`.

**G0 verdict: REPRODUCED.**

## 1. CHECK (a) — REDUCTION HISTORY: REPRODUCED

**Method (this seat's own code).** Value sources read directly from the frozen inputs: HISTVAL
`dossier-2e/dossier-work/h-histval/histval-uzyt-m557.csv` (1999-2021, native `pin10`) and R6
`verified/stage-5/R6-assessed-values.csv` (2022-2026, `pin10 = pin.replace('-','')[:10]` per the charge's
KEY-DERIVATION RULE). Both filtered to the 5,137-pin10 universe from `tables/w44_parcels_stage8.csv` BEFORE any
computation: HISTVAL 367,868/367,868 rows in universe; R6 89,697 of 503,941 rows in universe (414,244
out-of-universe rows excluded — R6 is county-wide). Inherited GRAIN RULE applied: stage deltas computed per pin14,
then summed per pin10-year. Inherited D3 stage-delta convention: certified-stage delta = `mailed_tot - certified_tot`,
board-stage delta = `certified_tot - board_tot`, cumulative = `mailed_tot - board_tot`; reduction dollars = sum of
POSITIVE pin14 deltas; events = count of pin14s with a positive delta. 2026 R6 `board_tot` is blank on all 17,771
in-universe rows; those rows contribute no board value and no board-stage reduction (the D3 BOARD_ABSENT
convention), with no substitute and no averaging.

### 1.1 Headline stage figures vs `close-D3.md` §5

| quantity | close-D3.md §5 | this seat's recomputation | verdict |
|---|---:|---:|---|
| pin10-year-source groups | 135,194 | 135,194 | MATCH |
| MAILED summed value | 25,600,910,034 | 25,600,910,034 | MATCH |
| CERTIFIED summed value | 24,721,808,052 | 24,721,808,052 | MATCH |
| BOARD summed value | 22,782,039,018 | 22,782,039,018 | MATCH |
| certified-stage reduction dollars | 914,693,536 | 914,693,536 | MATCH |
| certified-stage reduction events | 55,315 | 55,315 | MATCH |
| board-stage reduction dollars | 660,431,417 | 660,431,417 | MATCH |
| board-stage reduction events | 81,562 | 81,562 | MATCH |
| mailed-to-board cumulative reduction (board-present groups) | 1,564,272,314 | 1,564,272,314 | MATCH |
| largest single cumulative reduction (one pin10-year) | 141,282,304 (`1420104007`, 2023, R6) | 141,282,304 (`1420104007`, 2023, R6) | MATCH |
| largest single certified-stage reduction | 141,083,786 | 141,083,786 | MATCH |
| largest single board-stage reduction | 8,416,456 | 8,416,456 | MATCH |
| zero-baseline pin14s, certified stage | 5,940 | 5,940 | MATCH |
| zero-baseline pin14s, board stage | 5,732 | 5,732 (board-present rows) | MATCH |
| 2026 board blanks (in-universe R6 rows) | 17,771 / 5,033 groups | 17,771 / 5,033 groups | MATCH |

### 1.2 Full 28-year per-year table vs `close-D3.md` §5

The per-year table in `close-D3.md` §5 was parsed out of the close file and compared cell-by-cell against this
seat's recomputation: **28 year rows x 5 numeric columns (groups, red mc, ev mc, red cb, ev cb) + red mb =
168 comparisons, 0 mismatches.** Measured values (red mc / ev mc / red cb / ev cb / red mb):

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

### 1.3 Sample cross-check against the builder artifact `appeal_reductions.csv`

Beyond recomputing from the frozen inputs, this seat's group values were compared cell-by-cell against the
builder artifact rows for a fixed random sample: **200 random pin10-year groups (seed 20261124) + the 2 largest
single reductions named in `close-D3.md` §5** (`1420104007`/2023 and `1429216002`/2015) = 202 groups x 3 stage
rows = **606 (group, stage) cells checked, 0 mismatches** on `value_sum`, `reduction_dollars` and
`reduction_events`. Sample scope and size are stated here so the check is auditable.

### 1.4 One full pin10 reduction history, 1999-2026 coverage

`1420104007` — 4,151 pin10s have full 28-year coverage in the union window; this one was taken because
`close-D3.md` §5 names it as the largest single cumulative reduction and because it spans both value sources
(23 HISTVAL years, 5 R6 years). Recomputed from the frozen inputs, per pin14 then summed per pin10-year:

| year | source | mailed | certified | board | red mc | red cb | red mb |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1999 | HISTVAL | 27,934 | 27,934 | 27,934 | 0 | 0 | 0 |
| 2000 | HISTVAL | 43,203 | 43,203 | 43,203 | 0 | 0 | 0 |
| 2001 | HISTVAL | 43,203 | 43,203 | 43,203 | 0 | 0 | 0 |
| 2002 | HISTVAL | 43,203 | 43,203 | 43,203 | 0 | 0 | 0 |
| 2003 | HISTVAL | 55,941 | 55,941 | 55,941 | 0 | 0 | 0 |
| 2004 | HISTVAL | 55,941 | 55,941 | 55,941 | 0 | 0 | 0 |
| 2005 | HISTVAL | 55,941 | 55,941 | 55,941 | 0 | 0 | 0 |
| 2006 | HISTVAL | 71,841 | 71,841 | 71,841 | 0 | 0 | 0 |
| 2007 | HISTVAL | 71,841 | 71,841 | 71,841 | 0 | 0 | 0 |
| 2008 | HISTVAL | 71,841 | 71,841 | 71,841 | 0 | 0 | 0 |
| 2009 | HISTVAL | 70,754 | 70,754 | 70,754 | 0 | 0 | 0 |
| 2010 | HISTVAL | 70,754 | 70,754 | 62,330 | 0 | 8,424 | 8,424 |
| 2011 | HISTVAL | 62,330 | 62,330 | 62,330 | 0 | 0 | 0 |
| 2012 | HISTVAL | 51,883 | 51,883 | 51,883 | 0 | 0 | 0 |
| 2013 | HISTVAL | 51,883 | 51,883 | 51,883 | 0 | 0 | 0 |
| 2014 | HISTVAL | 51,883 | 51,883 | 51,883 | 0 | 0 | 0 |
| 2015 | HISTVAL | 60,259 | 60,259 | 60,259 | 0 | 0 | 0 |
| 2016 | HISTVAL | 60,259 | 57,391 | 57,391 | 2,868 | 0 | 2,868 |
| 2017 | HISTVAL | 57,391 | 57,391 | 53,559 | 0 | 3,832 | 3,832 |
| 2018 | HISTVAL | 66,895 | 66,895 | 66,895 | 0 | 0 | 0 |
| 2019 | HISTVAL | 66,895 | 66,895 | 58,585 | 0 | 8,310 | 8,310 |
| 2020 | HISTVAL | 19,059 | 19,059 | 19,059 | 0 | 0 | 0 |
| 2021 | HISTVAL | 44,670 | 44,670 | 44,670 | 0 | 0 | 0 |
| 2022 | R6 | 434,534 | 80,849 | 80,849 | 353,685 | 0 | 353,685 |
| 2023 | R6 | 141,370,479 | 286,693 | 88,175 | 141,083,786 | 198,518 | 141,282,304 |
| 2024 | R6 | 151,242 | 151,242 | 151,242 | 0 | 0 | 0 |
| 2025 | R6 | 151,242 | 151,242 | 151,242 | 0 | 0 | 0 |
| 2026 | R6 | 114,810 | 114,810 | (blank — board stage absent) | 0 | 0 | 0 |

Cross-reference to the two orchestrator-named spots: `1420104007`/2023 mailed **141,370,479**, certified
**286,693** — reproduced exactly. `1429216002`/2015 (HISTVAL) **65,246 / 65,246 / 55,862** with certified-to-board
9,384 — reproduced exactly; the builder artifact's `value_sum` for that group reads 65,246 in all three stage rows,
matching.

**Check (a) verdict: REPRODUCED.**

## 2. CHECK (b) — OWNER-YEAR TABLE INTEGRITY: REPRODUCED

**Method (this seat's own code).** `owner_year.csv` re-read end-to-end with the stdlib `csv` module (407,797 data
rows, 14 columns). Distinct keys counted on the full `(pin10, year, owner_name)` tuple in the file's normalized
`owner_name` form. SLICE-B (`dossier-2e/slices/slice-b-parcel-addresses.csv`, 457,565 source rows) re-read
independently for each sampled key group, applying the inherited normalization (strip + collapse internal whitespace
+ uppercase) to the raw source bytes.

### 2.1 Distinct-key census vs the 407,797 claim

| quantity | `close-D1.md` §3 claim | this seat's recomputation | verdict |
|---|---:|---:|---|
| data rows | 407,797 | 407,797 | MATCH |
| distinct `(pin10, year, owner_name)` keys | 407,797 (declared de-dup key) | 407,797 | MATCH |
| duplicate keys present | 0 | 0 | MATCH |
| distinct pin10 | 5,133 | 5,133 | MATCH |
| distinct years | 28 (1999-2026, no gaps) | 28 (min 1999, max 2026) | MATCH |
| columns | 14 | 14 | MATCH |

Rows = keys exactly, so the declared de-dup on `(pin10, year, owner_name)` is complete: no co-owner was collapsed
and no key was duplicated.

### 2.2 Sample key groups re-derived from SLICE-B

Three `(pin10, year)` groups re-read from SLICE-B and compared with the corresponding `owner_year.csv` rows
(sample sizes stated; the groups were fixed in advance: the charge's named co-owner example, the file's first row,
and two multi-unit rows):

| # | pin10 | year | owner_year rows | SLICE-B source rows for that pin10/year | distinct normalized owner names in SLICE-B | verdict |
|---:|---|---:|---:|---:|---:|---|
| 1 | 1420104001 | 1999 | 1 | 1 | 1 (`EXEMPT`) | MATCH |
| 2 | 1420118044 | 2018 | 24 | 24 | 24 | MATCH |
| 3 | 1420104024 | 2006 | 1 | 3 | 1 (`FAHERTY BUILDERS, INC`) | MATCH |
| 4 | 1420104024 | 2007 | 2 | 3 | 2 | MATCH |
| 5 | 1420104025 | 2020 | 1 | 3 | 1 (`3828 N RACINE LLC`) | MATCH |

Sample 2 is the charge's own worked example (`1420118044`/2018 "carries many distinct owner strings"): the charge
and `close-D1.md` §4 both state **24** owner rows are retained; this seat's re-read of SLICE-B finds **24** distinct
normalized owner names for that pin10-year, and the 24 `owner_year.csv` owner names are a **24/24 subset** of them —
no co-owner lost, none invented. Each sampled row's `owner_name_raw` matches the raw source bytes of exactly one
SLICE-B row, and `source_rows` equals the SLICE-B multiplicity for that owner name (1 for samples 1-2; 3 and 2 for
samples 3-4; 3 for sample 5) — the condo-unit grain is carried correctly, and `pin14_count` matches the distinct
pin14 count under the key.

**Check (b) verdict: REPRODUCED.**

## 3. CHECK (c) — OWNERSHIP CLUSTERS: REPRODUCED

**Method (this seat's own code).** Clusters re-derived from `owner_year.csv` alone — the artifact
`ownership_clusters.csv` was read only for comparison, never as an input to the derivation.

1. **Street-artifact rule re-implemented from `close-D2.md` §5**: street-token lexicon built from the frozen
   `property_address` field (the token immediately before a street-type word, present on >= 5 distinct pin10;
   directional and street-type words excluded) — measured lexicon **53 tokens**, the same count `close-D2.md` §5
   declares. Exclusion test = a leading 1-5 digit house number (optionally a second number) followed by whitespace,
   plus at least one lexicon token as a whole word.
2. **CLUSTER-BY-NAME**: one exact normalized `owner_name` spanning >= 2 distinct pin10.
3. **CLUSTER-BY-MAIL**: one exact normalized `mail_name` whose member set has >= 2 distinct owner strings or
   >= 2 distinct pin10; artifact owner strings removed from membership and artifact mail keys not used as keys.
4. **Cluster ids**: pin count descending, then mechanism, then exact key.

### 3.1 Cluster census vs the claim

| quantity | `close-D2.md` §3-§4 claim | this seat's recomputation | verdict |
|---|---:|---:|---|
| CLUSTER-BY-MAIL | 3,297 | 3,297 | MATCH |
| CLUSTER-BY-NAME | 1,789 | 1,789 | MATCH |
| **total clusters** | **5,086** | **5,086** | MATCH |
| rows in `ownership_clusters.csv` | 5,086 | 5,086 | MATCH |
| `(mechanism, cluster_key)` pairs only in this recomputation | — | 0 | MATCH |
| `(mechanism, cluster_key)` pairs only in the file | — | 0 | MATCH |
| `pin_count` mismatches over the 5,086 matched clusters | — | 0 | MATCH |
| member-string-set mismatches over the 5,086 matched clusters | — | 0 | MATCH |

The top-10 by pin count re-derived independently reproduces the file's order and cluster ids exactly
(N-000001 `EXEMPT` 263 pins; M-000002 `TAXPAYER OF` 241; N-000003 `TAXPAYER OF` 236; N-000004 `CHICAGO TRANSIT
AUTHOR` 99; M-000005 `CHICAGO TITLE LAND TRU` 70; N-000006 `CHICAGO TITLE LAND TRU` 44; M-000007 `TAX PAYER OF` 32;
M-000008 `ADVOCATE HEALTH` 30; N-000009 `TAX PAYER OF` 30; M-000010 `ICM PROPERTIES INC` 29).

### 3.2 M-000010 member set re-derived from `owner_year.csv`

`ICM PROPERTIES INC` is one of only two exact keys that supports both mechanisms, so both rows were re-derived:

| item | file (`ownership_clusters.csv`) | this seat's recomputation from `owner_year.csv` | verdict |
|---|---|---|---|
| M-000010 mechanism / key | CLUSTER-BY-MAIL / `ICM PROPERTIES INC` | CLUSTER-BY-MAIL / `ICM PROPERTIES INC` | MATCH |
| M-000010 member strings | 1 (`ICM PROPERTIES INC`) | 1 (`ICM PROPERTIES INC`) | MATCH |
| M-000010 member pins | 29 | 29 | MATCH |
| M-000010 member-pins set | 29 pins | identical set, pin-for-pin | MATCH |
| M-000010 `source_rows` | 309 | 309 owner-year rows whose representative `mail_name` is that key | MATCH |
| M-000010 first_year / last_year | 2005 / 2026 | 2005 / 2026 | MATCH |
| N-000011 (same key, CLUSTER-BY-NAME) pins / source_rows | 29 / 310 | 29 / 310 owner-year rows whose `owner_name` is that key | MATCH |

The two member-pin sets (mail-mechanism and name-mechanism) are identical; the one owner-year row that carries the
key as `owner_name` but has a different representative mail name accounts for the 310 vs 309 difference.

### 3.3 Artifact-rule counts (declared difference, immaterial)

| quantity | `close-D2.md` §5 | this seat's recomputation |
|---|---:|---:|
| distinct artifact owner strings | 589 | 590 |
| owner-year rows excluded | 5,457 | 5,465 |
| artifact mail keys | 798 | 798 |
| street lexicon tokens | 53 | 53 |

A four-variant sensitivity sweep (single-number vs two-number house prefix; token-set vs regex whole-word match;
minimum token length) returned **590 / 5,465 / 798 in every variant**, so the delta is a rule-boundary difference at
the 1-string / 8-row level, not an unstable measurement. Materiality: **0** of the 590 artifact owner strings
belongs to a multi-PIN name group, so the emitted cluster set, every `pin_count` and every member-string set are
unchanged — as the 0-mismatch comparison in §3.1 shows. Declared, not corrected: this seat did not edit the D2
artifact.

**Check (c) verdict: REPRODUCED** (with the declared artifact-count difference in §3.3, which has no effect on any
emitted cluster).

## 4. CHECK (d) — APPEAL DECISIONS v2: REPRODUCED

**Method (this seat's own code).** `appeal_decisions-v2.csv` re-read end-to-end (162,767 data rows, 43 columns);
both frozen appeals files re-read and joined independently: the Assessor file on `pin` + `year` + `case_no`, the BOR
file on `pin10` + `tax_year` (`pin10 = pin.replace('-','')[:10]`).

### 4.1 Row and label census

| quantity | `close-D4.md` §3 claim | this seat's recomputation | verdict |
|---|---:|---:|---|
| data rows | 162,767 | 162,767 | MATCH |
| BOR rows (`source_file` census) | 120,697 | 120,697 | MATCH |
| Assessor rows (`source_file` census) | 42,070 | 42,070 | MATCH |
| columns per row | 43 | 43 (census: 43 on 162,767 of 162,767) | MATCH |
| `practitioner_layer_label` = `BOR_APPELLANT_AND_ATTORNEY_FIELDS` | 120,697 | 120,697 | MATCH |
| `practitioner_layer_label` = `ASSESSOR_AGENT_FIELDS` | 42,070 | 42,070 | MATCH |
| distinct label values / blanks | 2 / 0 | 2 / 0 | MATCH |

Join keys re-measured on the frozen inputs: the Assessor file has 42,070 rows and 42,070 distinct
`(pin, year, case_no)` keys (multiplicity 1); the BOR file has 120,697 rows, and its native `pin10` equals the
derived `pin[:10]` on every row.

### 4.2 Five Assessor spot-checks (join: `pin14_as_filed` + `year` + `case_no` = `appeal_id_as_filed`)

Seed 20261124, drawn from the rows with a non-blank `agent_name_as_filed` (33,662 such rows). Byte comparison of
the table value against the frozen source value:

| pin14 / year / case_no | table `agent_name_as_filed` | source `agent_name` | byte-equal | table / source `agent_code` | byte-equal |
|---|---|---|---|---|---|
| 14213070611293 / 2026 / 26-73-2284821 | `DANIEL G PIKARSKI` | `DANIEL G PIKARSKI` | YES (17 bytes = 17) | `3901` | YES |
| 14201090170000 / 2021 / 21-73-484521 | `THOMAS J THORSON` | `THOMAS J THORSON` | YES (16 = 16) | `1466` | YES |
| 14203220200000 / 2021 / 21-73-464272 | `RICHARD WORSEK` | `RICHARD WORSEK` | YES (14 = 14) | `418` | YES |
| 14213070471103 / 2023 / 23-73-913545 | `MICHAEL J.  ELLIOTT` | `MICHAEL J.  ELLIOTT` | YES (19 = 19) | `2276` | YES |
| 14282060051283 / 2024 / 24-73-1256194 | `MICHAEL J.  ELLIOTT` | `MICHAEL J.  ELLIOTT` | YES (19 = 19) | `2276` | YES |

**5/5 PASS** (byte length and byte content both equal on every row; the double space inside `MICHAEL J.  ELLIOTT` is
preserved exactly).

### 4.3 Five BOR spot-checks (join: `pin10` + `year`)

Seed 20261124, drawn from the 30,480 table rows whose `(pin10, year)` has a **unique** counterpart in the frozen BOR
file, so the join is unambiguous. All five practitioner fields compared byte-for-byte:

| pin10 / year | appellant | attorney code | first name | last name | firm | verdict |
|---|---|---|---|---|---|---|
| 1428124010 / 2025 | `Jessica Bleyzer` | `Attorney` | `TIMOTHY E.` | `MORAN` | `SCHMIDT SALZMAN & MORAN, LTD.` | 5/5 byte-equal |
| 1420219035 / 2022 | `PATRICK GIBBONS` | `Attorney` | `PATRICK J` | `CULLERTON` | `THOMPSON COBURN LLP` | 5/5 byte-equal |
| 1428111035 / 2017 | `SMITH & COLAMONICI` | `Attorney` | `HOWARD W` | `MELTON` | `RAILA & ASSOCIATES PC` | 5/5 byte-equal |
| 1420114007 / 2021 | `JAY HAUSLER` | `Attorney` | `ARNOLD G` | `SIEGEL` | `SIEGEL & CALLAHAN PC` | 5/5 byte-equal |
| 1420115010 / 2015 | `MBT SERVICES CORP` | `Attorney` | `THOMAS J.` | `MCNULTY` | `NEAL GERBER & EISENBERG, LLP` | 5/5 byte-equal |

**5/5 PASS.** Every value above is the frozen file's own bytes (the `Attorney` code is the source's
`attorneycode` field as filed).

### 4.4 Extension to a full-table byte census

The 10 spot-checks were extended to the whole table, since the joins are mechanical: **all 120,697 BOR rows**
compared on `appellant`, `attorneycode`, `attorney_firstname`, `attorney_lastname`, `attorney_firmname` against the
frozen BOR file joined on `pin10` + `year` (rows whose `(pin10, year)` repeats are matched on `appealid` first) —
**0 mismatches**; **all 42,070 Assessor rows** compared on `agent_name` and `agent_code` against the frozen Assessor
file joined on `pin` + `year` + `case_no` — **0 mismatches**. No practitioner name is attributed to an owner: names
ride only on their own decision rows.

**Check (d) verdict: REPRODUCED.**

## 5. CHECK (e) — SALE RATIOS AND THE EXCLUSION COUNT: REPRODUCED (declared note)

**Method (this seat's own code).** SLICE-A (35,985 rows) and R6 (503,941 rows) re-read independently. Year
normalization: SLICE-A year strings are a mix of integer and float forms — measured **26,598 `INT4`** and
**9,387 `FLOAT_INT`**, with **0** unparseable and **0** non-integer year strings; the integer form is used and the
raw string is retained (`year_raw` / `year` / `year_form` on the detail rows). R6 values summed per pin14 and then
per pin10-year (GRAIN RULE), restricted to the 5,137-pin10 universe, 2022-2026.

### 5.1 Three independent ratio recomputes from SLICE-A + R6

| pin10 / year | SLICE-A sale price (doc_no, date) | R6 pin14-summed mailed / certified / board | ratio stage | table | recomputed | verdict |
|---|---|---|---|---|---|---|
| 1420104012 / 2023 | 872,500 (2323013347, 2023-08-11) | 79,000 / 79,000 / 79,000 | mailed | 11.044304 | 11.044304 | MATCH |
| | | | certified | 11.044304 | 11.044304 | MATCH |
| | | | board | 11.044304 | 11.044304 | MATCH |
| 1420104013 / 2026 | 610,000 (2615222076, 2026-04-23) | 69,427 / 69,427 / blank board | mailed | 8.786207 | 8.786207 | MATCH |
| | | | certified | 8.786207 | 8.786207 | MATCH |
| | | | board | (empty) | (empty) | MATCH |
| 1420104016 / 2022 | 1,050,000 (2300646179, 2022-09-14; `year_raw` `2022.0`) | 135,000 / 135,000 / 135,000 | mailed | 7.777778 | 7.777778 | MATCH |
| | | | certified | 7.777778 | 7.777778 | MATCH |
| | | | board | 7.777778 | 7.777778 | MATCH |

The 2026 row carries `board_status=BOARD_ABSENT` (R6 2026 board is blank on every row) and `primary_ratio_stage
=CERTIFIED`; no board ratio and no substitute value.

### 5.2 Full-table recompute of the 4,830 detail rows

| quantity | measured | verdict |
|---|---:|---|
| SALE detail rows | 4,830 | MATCH (`close-D5.md` §3) |
| `mailed_tot` vs the recomputed R6 pin14-sum | 0 mismatches of 4,830 | MATCH |
| `certified_tot` vs the recomputed R6 pin14-sum | 0 mismatches of 4,830 | MATCH |
| `board_tot` vs the recomputed R6 pin14-sum | 0 mismatches of 4,830 | MATCH |
| `ratio_mailed` / `ratio_certified` / `ratio_board` vs the independent recompute | 4,826 rows byte-identical; 4 rows differ in the 6th decimal only | MATCH with declared note |

The 4 differing rows are a rounding-convention difference at an exact half, not an arithmetic error:

| pin10 / year | sale price | certified base | exact quotient | table (6 dp) | half-up | half-even |
|---|---|---:|---:|---|---|---|
| 1420305022 / 2022 | 1,225,000 | 128,000 | 9.5703125 | 9.570313 | 9.570313 | 9.570312 |
| 1420319051 / 2022 | 529,000 | 128,000 | 4.1328125 | 4.132813 | 4.132813 | 4.132812 |
| 1420408055 / 2022 | 612,500 | 320,000 | 1.9140625 | 1.914063 | 1.914063 | 1.914062 |
| 1428104089 / 2023 | 690,000 | 256,000 | 2.6953125 | 2.695313 | 2.695313 | 2.695312 |

The table rounds half-up at an exact `.5`; this seat's formatter rounds half-even. The table's value is the
arithmetically correct half-up rounding of the exact quotient. Declared note on check (e).

Five detail rows carry a present-but-zero board value (R6 `board_tot` = `0.0` on EX-class parcels `1420208002`/2025,
`1420406045`/2024, `1428124016`/2025, `1428124017`/2025, `1428124018`/2025): the table prints `0.000000`, sets
`board_status=BOARD_PRESENT` and leaves `ratio_board` empty (no ratio against a zero base). This seat's recompute
agrees; no discrepancy.

### 5.3 Exclusion count — resolved

| quantity | measured | source of the figure |
|---|---:|---|
| SLICE-A sale rows, 2022-2026 | 5,775 | this seat's recount of SLICE-A |
| distinct `(pin10, year)` sale groups, 2022-2026 | 2,624 | this seat's recount of SLICE-A |
| groups WITH a same-year R6 assessment counterpart | 2,624 (100%) | this seat's recount of SLICE-A + R6 |
| **groups WITHOUT a same-year R6 assessment counterpart (EXCLUDED)** | **0** | this seat's recount, universe filter applied |
| same recount with the universe filter removed | 0 excluded | this seat's recount |
| table rows with `assessment_status` != `MATCHED` | 0 of 4,830 | `sale_ratios.csv` census |
| `close-D5.md` §3 | no numeral printed; it states that sales with no counterpart are carried as detail rows with `assessment_status`, and that the printed exclusion count "rides on the summary rows" | close file |

**The independently recounted exclusion count is 0, and the table's own `assessment_status` census is also 0 — the two
agree.** The apparent difference flagged in this seat's earlier truncated run (5,775 SLICE-A rows vs 4,830 detail
rows, a gap of 945) is a **row-grain definition difference, not an arithmetic error and not an exclusion**:

- the detail-row grain is `(pin10, year, sale_price, doc_no)` — one row per sale event; condominium units sold under
  one deed at one price are aggregated into a single row and their count is carried in `source_rows`;
- verified: SLICE-A distinct `(pin10, year, price, doc_no)` keys = **4,830**; the table's distinct keys = **4,830**;
  **symmetric difference 0**; every table row's `source_row_count` equals the number of SLICE-A rows under that key
  (**0 mismatches of 4,830**); `sum(source_row_count)` = **5,775** = the entire 2022-2026 SLICE-A sale population, so
  **no sale row was dropped**; 249 groups carry a multi-unit event and 464 detail rows carry `source_row_count` > 1;
- example of the aggregation: pin10 `1420108044`, 2025 — SLICE-A units `14201080441005` and `14201080441006`, both
  price 599,000 under doc_no 2532118075 — one detail row, `source_row_count=2`, `sale_row_ids=7785406;7785407`.

Scope note: 1999-2021 sales have no assessment counterpart on disk (30,210 SLICE-A rows); the charge declares them
not computed, so they are outside the 2022-2026 ratio scope and are not counted as exclusions here.

**Check (e) verdict: REPRODUCED**, with the declared rounding-convention note in §5.2 (4 of 4,830 rows) and the
declared row-grain definition in §5.3.

### 5.5 CHECK (e′) — SUMMARY-ROW PAYLOAD ALIGNMENT IN `sale_ratios.csv`: DISCREPANT

**Finding.** `sale_ratios.csv` has 39 header names and 20,123 data rows: 4,830 `SALE` rows with 39 fields and 15,293
summary rows (`OWNER_SUMMARY` 11,635 + `CLUSTER_SUMMARY` 3,658) with 40 fields. The summary rows carry their payload
**one column to the right of the header that names it**: field index 27 (`summary_sale_events`) is empty on all
15,293 rows, and the 12 payload values sit at indices 28..39 against the header slots 27..38.

**Proof 1 — independent recompute of one owner.** Owner `1000 W DIVERSEY LLC`, recomputed from the table's own SALE
detail rows: 5 sale events; mailed 5 cells / mean 0.408231 / median 0.372120; certified 5 / 0.408231 / 0.372120;
board 4 / 0.401092 / 0.366804. The file's indices 28..37 read exactly `5, 5, 0.408231, 0.372120, 5, 0.408231,
0.372120, 4, 0.401092, 0.366804` — the +1 reading. Under header-keyed parsing the same row reads
`cells_mailed=5, mean_mailed=5, median_mailed=0.408231, cells_certified=0.372120, mean_certified=5,
median_certified=0.408231, cells_board=0.372120, mean_board=4, median_board=0.401092` — i.e. a cell count presented
as a mean, a mean presented as a median, and a **non-integer** presented as a cell count.

**Proof 2 — second owner, same reading.** Owner `MRS BEANS LLC`: independent recompute gives 1 event; mailed
1 cell / 8.786207 / 8.786207; board 0 cells with empty means. The file's indices 28..37 read
`1, 1, 8.786207, 8.786207, 1, 8.786207, 8.786207, 0, '', ''` — exact.

**Proof 3 — mechanical census.** **15,293 of 15,293** summary rows satisfy the +1 pattern (index 27 empty; indices
28, 29, 32, 35 integer; index 38 = `FULL_EVENT_COUNT_PER_…`; index 39 = `derived:sale_ratios.csv`); **0** exceptions.
Under header-keyed parsing, `summary_sale_events` is **empty on 15,293 of 15,293 rows**, and `summary_mean_ratio_mailed`
holds an **integer on 15,293 of 15,293 rows** (a mean cannot be a cell count while the adjacent median holds the mean).

**What is not wrong.** The payload's own values are correct. Eight `CLUSTER_SUMMARY` rows were re-derived
independently from the SALE rows: 7 exact on cells/mean/median for all three stages; 1 (`M-000002`) differs only in
the 6th decimal of a median at an exact `.5` boundary (0.077906 vs 0.077905) — the same rounding-convention note as
§5.2, not a different figure.

**Why this is a DISCREPANT.** `close-D5.md` §3 states that the summary rows carry "one CONSTANT unheadered trailing
field … (15,293 rows, all identical value, **no data shifted** … consumers must use header-keyed parsing)", and
`verification-mechanic.md` records the D7 mechanic check's "**No data column is shifted** and no row is ragged
relative to its own class. **CONFIRMED AS DECLARED.**" Measurement contradicts that on every summary row: the
trailing constant is the visible symptom of a one-column payload offset that starts at `summary_sale_events`.
Consequences: a consumer that follows the mandated header-keyed parsing reads the sale-event count as the cell
count, the cell count as the mean, the mean as the median, and reads an **empty** slot where the sale-event count
belongs — and the values it reads as counts are the ones the D7 declaration certifies as unshifted. The defect is in
the serialization against the header, not in the computed statistics.

**Check (e′) verdict: DISCREPANT** (alignment defect; the summary values are correct). This seat did not edit
`sale_ratios.csv` (writable scope is this file only); the correction available to the owning seat is to re-emit the
summary rows with the payload moved one column left, or to re-name the header slots to match the payload.

## 6. CHECK (f) — CLASS SHIFTS: REPRODUCED

**Method (this seat's own code).** `class_shifts.csv` re-read (239 data rows, 36 columns). Both certified sums were
recomputed from R6 directly (per-pin14 values summed per pin10-year, universe-filtered, 2022-2026), and the direction
logic was checked against `tables/class_translation.csv` (54 rows; columns `code, official_code,
official_description, bucket, ambiguous, parcels`).

### 6.1 The two certified deltas

| shift | pin10 | years | class from → to | table certified delta | this seat's recomputation (from → to certified) | verdict |
|---|---|---|---|---:|---|---|
| CLS-000084 | 1420405013 | 2025→2026 | 211 → 315 | +679.000000 | 164,422.000000 → 165,101.000000 = **+679.000000** | MATCH |
| CLS-000040 | 1420225024 | 2025→2026 | 100 → 211 | +117,149.000000 | 58,125.000000 → 175,274.000000 = **+117,149.000000** | MATCH |

Both deltas are exact to the printed precision, on the `CERTIFIED` stage that the table's
`value_stage_for_direction=CERTIFIED` field names.

### 6.2 Direction logic confirmed on CLS-000084 via `class_translation.csv`

| field | measured from `class_translation.csv` | table row CLS-000084 | verdict |
|---|---|---|---|
| from-class 211 | official_code `2-11`, description `Apartment building with 2 to 6 units, any age`, bucket `flat_2_6`, ambiguous blank | `from_class_description` / `from_class_bucket` identical | MATCH |
| to-class 315 | official_code `3-15`, description `Two-or-three story, non-fireproof corridor apartments or California type apartments, interior entrance`, bucket `multifamily_7plus`, `ambiguous=YES` | `to_class_description` / `to_class_bucket` identical | MATCH |
| predicted direction | from `flat_2_6` to `multifamily_7plus` — a move to a class that carries more assessed value | `INCREASE` | consistent |
| observed direction | certified sum 164,422 → 165,101, i.e. **INCREASE** | `INCREASE` | MATCH |
| tax relevance | predicted == observed | `TAX_RELEVANT` | consistent |

The reference table flags class `315` as `ambiguous=YES`; the table carries that flag forward and still marks the
shift `TAX_RELEVANT` because the observed direction was measured, not assumed. The second shift (CLS-000040,
`100` `Vacant Land` bucket `vacant_special` → `211` bucket `flat_2_6`, 58,125 → 175,274) follows the same logic:
predicted `INCREASE`, observed `INCREASE`, `TAX_RELEVANT`.

**Check (f) verdict: REPRODUCED.**

---

## OVERALL VERDICT

**D8-DISCREPANT.** Six of seven checks are REPRODUCED on independent recomputation from the frozen inputs with this
seat's own code — G0 (12/12 sha MATCH), (a) reduction history (168 per-year cells, 606 sample cells, the 28-year
`1420104007` history), (b) owner-year integrity (407,797 rows = 407,797 distinct keys, 5 key groups re-derived vs
SLICE-B), (c) clusters (5,086 = 3,297 MAIL + 1,789 NAME, 0 key / pin-count / member mismatches, M-000010's 29-pin
member set re-derived pin-for-pin), (d) appeal decisions v2 (120,697 BOR + 42,070 Assessor, 10/10 spot-checks and a
0-mismatch full-table byte census on 162,767 rows), (e) sale ratios (3/3 named recomputes exact; 4,826 of 4,830
detail rows byte-identical, 4 differing by rounding convention only; exclusion count 0 = 0), and (f) class shifts
(both certified deltas exact; direction logic confirmed against the reference table). One check is DISCREPANT:
**(e′)**, the one-column payload offset in all 15,293 summary rows of `sale_ratios.csv`, which contradicts the
"no data column is shifted" declaration in `close-D5.md` §3 and `verification-mechanic.md`.

Two differences were resolved as definition differences rather than arithmetic errors, and are declared rather than
corrected: the artifact-rule counts in §3.3 (1 string / 8 rows, no effect on any emitted cluster) and the
sale-detail row grain in §5.3 (5,775 sale rows → 4,830 event rows, 0 sales dropped).

## AMBIGUITIES (both readings + reading taken)

1. **Street-artifact rule boundary.** Reading A: the D2 count (589 strings / 5,457 rows) is exact and this seat's
   590 / 5,465 over-counts by one string. Reading B: the rule as written in `close-D2.md` §5 yields 590 / 5,465, and
   the 1-string delta is a rule-boundary difference at an exact `.5`-like boundary. Reading taken: B, declared —
   because all four rule variants agree at 590 / 5,465 / 798 and the delta changes no emitted cluster.
2. **Sale-detail row grain.** Reading A: one detail row per SLICE-A sale row (5,775 rows in scope). Reading B: one
   detail row per sale event keyed `(pin10, year, sale_price, doc_no)`, with condominium units under one deed and
   price aggregated and counted in `source_row_count`. Reading taken: B (the seat's), which is why 5,775 vs 4,830 is
   a definition difference and not an exclusion; the exclusion count is 0 under either reading.
3. **Ratio rounding at 6 decimals.** Reading A: round half-even. Reading B: round half-up at an exact `.5`. Reading
   taken: B, the table's convention — the table's value is the arithmetically correct half-up rounding of the exact
   quotient, and this seat's 4 differing rows are an artifact of its own formatter.
4. **Summary-row alignment.** Reading A: the header names the payload, and the trailing constant is an isolated
   extra field with no shift. Reading B: the payload is offset one column right of the header. Reading taken: B,
   proven by independent recompute of two owners and by a 15,293/15,293 mechanical census; the header side is the
   defective one, since the payload values are correct as computed.
5. **Carrier of the exclusion count.** Reading A: an explicit count column in the table. Reading B: derivable from
   the `assessment_status` census. Reading taken: B, count = 0 (0 of 4,830 rows carry a status other than
   `MATCHED`); `close-D5.md` prints no numeral for it, so the figure is stated here instead.
6. **Board value present as zero.** Reading A: R6 `board_tot` on those five EX parcels is absent, so the table's
   `0.000000` is a substituted value. Reading B: R6 carries `board_tot` = `0.0` (present), so the table prints the
   source value and merely suppresses a ratio against a zero base. Reading taken: B — measured directly on R6.
7. **Cluster assessed-value stage.** Reading A: board value for the latest year. Reading B: certified value where
   2026 board is blank (inherited from `close-D2.md` §7). Reading taken: B, inherited and not re-derived here; the
   2026 board blanks are the same D3 BOARD_ABSENT convention verified in §1.

## HANDOFF

- File: `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/verification-reproduction.md`
  (this file; writable scope for this seat).
- Every number in §1-§6 was recomputed from the frozen inputs with this seat's own code (`/home/greenknight/miniconda/bin/python`,
  streamed/chunked reads on the 88MB frozen BOR appeals file and the 457,565-row SLICE-B). No inherited artifact was
  written, edited, moved or deleted; no git operation was run; no cost figures appear here.
- Sample sizes stated so each check is auditable: (a) 168 per-year cells + 606 (group, stage) cells over 202 groups +
  1 full 28-year pin history; (b) 3 key groups (5 rows total) re-derived vs SLICE-B plus a full 407,797-row
  distinct-key census; (c) 5,086 clusters compared on key, pin count and member strings, 1 member set re-derived
  (29 pins) and 4 rule variants; (d) 10 spot-checks (5 Assessor, 5 BOR) plus a full-table byte census over 162,767
  rows; (e) 3 named ratios plus a full-table recompute over 4,830 detail rows, an exclusion recount over 5,775
  sale rows in 2,624 groups, and a 15,293-row alignment census; (f) 2 certified deltas and 1 direction confirmation
  via the reference table.
- Verified artifacts (sha256 re-measured by this seat at verification time; all match the owning close files):

| artifact | path | sha256 | rows |
|---|---|---|---|
| owner-year table | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/owner_year.csv` | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 | 407,797 data rows |
| ownership clusters | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/ownership_clusters.csv` | 3828684ea4a04d4c87498eb14669b76e56e76e80a71b8aeb916bf9d6ba7d6467 | 5,086 data rows |
| appeal decisions v2 | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/appeal_decisions-v2.csv` | c61b888ccd4c879da10c2059bf175f2abcdf46ee5305e5273016ead91f3eb663 | 162,767 data rows |
| sale ratios | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/sale_ratios.csv` | 0a6dbd302cf98dfea1efa0287782de8e6206b865889adb5ac7bb9c414394e6c9 | 20,123 data rows (39-column header; summary rows 40 fields, payload offset +1 — §5.5) |
| class shifts | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/class_shifts.csv` | 11b249c473f482f0c113d7d70c9341e42bf5ad837c95302f326d556654984343 | 239 data rows |
| this close file | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/verification-reproduction.md` | (this file; gate recomputes) | n/a |

- Open item for the owning seat (D5) and the G7 assembly seat: the 15,293 summary rows of `sale_ratios.csv` need their
  payload shifted one column left (or the header slots renamed) before any owner/cluster ratio summary is read from
  that file with header-keyed parsing; the underlying statistics are correct and need no recomputation.
