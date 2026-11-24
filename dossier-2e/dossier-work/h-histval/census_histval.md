# CENSUS — CHARGE-2E-HISTVAL-v1

Generated at disk from the capture files, 2026-11-24. All counts are facts read
from the delivered CSVs; the raw per-chunk JSON evidence is preserved under
`raw-chunks/` (68 files), and every fetch was reconciled against a server-side
`count(*)` (see §5).

## 0. Universe derivation (A2)

- Source: `/home/greenknight/ward44-model/tables/w44_parcels_stage8.csv`
- Data rows: **5,230** ; distinct pin10: **5,137** ; duplicate rows: **93**
  across **49** duplicated PINs — reproduces the measured baseline exactly.
- `pin14[:10] == pin10` for all 5,230 rows (0 mismatches); pin10 length ∈ {10}.
- Universe written to `universe_pin10.csv`, sha256
  `6f1b1b2ec9a513714d9bcd35a6bb41498d9cbcd862849ab61d23097b73f6b85c`.
- Normalization: both capture sources are pin14. `pin10` is derived by
  dash-stripping then taking the first 10 characters: `pin.replace("-","")[:10]`.
  For uzyt (plain 14-char) this is `pin[:10]`; verified pin14[:10]==pin10 on all
  stage8 rows. **Rows outside the 5,137 universe: 0 in both captures.**

## 1. Captures

| capture_id | dataset | file | sha256 | rows | distinct pin10 | years |
|---|---|---|---|---|---|---|
| H1 | uzyt-m557 | histval-uzyt-m557.csv | a81d09b939897676f88e8ef40fe1037eec335432d4b331840edb017d7c762385 | 367,868 | 5,133 | 1999-2021 |
| H2 | tnes-dgyi | histval-tnes-dgyi.csv | e3cd7002d22caf91de730ad0d101b7a093947a2c9c6eed71031cfa8aaedd87db | 195,723 | 5,121 | 2010-2020 |

## 2. YEAR-COVERAGE TABLE (all years 1999-2021, A3)

Primary capture (uzyt-m557), row counts and distinct pin10 per year: every year
1999-2021 is **CAPTURED**. `pins` = distinct in-ward pin10 with >=1 row that year
(a pin10 legitimately absent from a given year is a census FACT per A4).

| year | status | rows | distinct pin10 | evidence |
|---|---|---|---|---|
| 1999 | CAPTURED | 11,869 | 4,238 | histval-uzyt-m557.csv |
| 2000 | CAPTURED | 12,254 | 4,310 | histval-uzyt-m557.csv |
| 2001 | CAPTURED | 12,642 | 4,370 | histval-uzyt-m557.csv |
| 2002 | CAPTURED | 13,076 | 4,427 | histval-uzyt-m557.csv |
| 2003 | CAPTURED | 13,340 | 4,484 | histval-uzyt-m557.csv |
| 2004 | CAPTURED | 13,703 | 4,531 | histval-uzyt-m557.csv |
| 2005 | CAPTURED | 14,058 | 4,588 | histval-uzyt-m557.csv |
| 2006 | CAPTURED | 14,939 | 4,659 | histval-uzyt-m557.csv |
| 2007 | CAPTURED | 15,595 | 4,730 | histval-uzyt-m557.csv |
| 2008 | CAPTURED | 16,369 | 4,801 | histval-uzyt-m557.csv |
| 2009 | CAPTURED | 16,706 | 4,833 | histval-uzyt-m557.csv |
| 2010 | CAPTURED | 17,204 | 4,859 | histval-uzyt-m557.csv (+ tnes 17,379) |
| 2011 | CAPTURED | 17,339 | 4,884 | histval-uzyt-m557.csv (+ tnes 17,399) |
| 2012 | CAPTURED | 17,387 | 4,894 | histval-uzyt-m557.csv (+ tnes 17,432) |
| 2013 | CAPTURED | 17,587 | 4,922 | histval-uzyt-m557.csv (+ tnes 17,606) |
| 2014 | CAPTURED | 17,736 | 4,945 | histval-uzyt-m557.csv (+ tnes 17,745) |
| 2015 | CAPTURED | 17,803 | 4,966 | histval-uzyt-m557.csv (+ tnes 18,068) |
| 2016 | CAPTURED | 17,848 | 4,987 | histval-uzyt-m557.csv (+ tnes 17,868) |
| 2017 | CAPTURED | 17,940 | 5,020 | histval-uzyt-m557.csv (+ tnes 17,940) |
| 2018 | CAPTURED | 18,029 | 5,064 | histval-uzyt-m557.csv (+ tnes 18,029) |
| 2019 | CAPTURED | 18,107 | 5,103 | histval-uzyt-m557.csv (+ tnes 18,107) |
| 2020 | CAPTURED | 18,150 | 5,117 | histval-uzyt-m557.csv (+ tnes 18,150) |
| 2021 | CAPTURED | 18,187 | 5,129 | histval-uzyt-m557.csv |

- **ABSENT-FROM-SOURCE: none** in 1999-2021 (the source's pre-2022 span is
  continuous; probe: `$group=year` returned all 28 years 1999-2026 with
  non-zero counts, `probe_uzyt_years.json`).
- **FAILED: none.**

## 3. Pin10 present/absent facts per capture

- uzyt: 5,133 of 5,137 universe pin10 appear in >=1 pre-2022 year.
- tnes: 5,121 of 5,137 appear in >=1 of 2010-2020.
- Pin10 absent from uzyt entirely (4): `1420999001`, `1421999001`,
  `1428999001`, `1429999001`. These are `*999-001` placeholder rows in stage8
  (property_class `NO-R5`, blank assessed_value); a direct source probe for
  these pin10 in uzyt-m557 AND nj4t-kc8j returned **0 rows** in both. Legitimate
  absence from the source (probe evidence recorded in this session).
- Pin10 absent from tnes (16) is a superset of the same 4 plus 12 pins present
  only in post-2010 or non-2010-2020 spans; tnes covers only 2010-2020.

## 4. Duplicate-key analysis (A4)

Key = (pin10, year). Multiple pin14 can share one pin10 (condo units), so
pin10+year is NOT unique by construction. Reported both ways:

| capture | rows | pin14+year dupkeys | pin10+year dupkeys | multi-pin14 pin10-year keys |
|---|---|---|---|---|
| uzyt-m557 | 367,868 | **0** | 18,910 | 18,910 |
| tnes-dgyi | 195,723 | **584** | 10,832 | 10,695 |

- uzyt: pin14+year is perfectly unique. The 18,910 pin10+year collisions are
  entirely explained by ≥2 distinct pin14 (condo units) sharing a pin10 — a real
  source structure, not a capture defect.
- tnes: **584 pin14+year keys are duplicated IN THE SOURCE itself** (581 are
  byte-identical copies; 3 differ only in `ccao_num_reviewed`). Server-side
  `count(*)` vs `count(distinct pin)` confirms these extras exist upstream
  (e.g. 2010: n=42,666 vs distinct pin=42,364 → 302 extra rows). These are
  recorded as-is; per charge D3/D4 the capture never backfills or dedupes.
  tnes duplicates occur only in 2010-2016 (0 in 2017-2020).

## 5. Integrity reconciliation (fetch completeness)

For every (dataset, year) the number of rows returned across that year's chunks
was compared to the server's `count(*)` for the identical WHERE clause:

- uzyt-m557: 23/23 years **exact match** (e.g. 1999 fetched 29,905 = server 29,905).
- tnes-dgyi: 11/11 years **exact match** (e.g. 2010 fetched 42,666 = server 42,666).
- `reconcile_uzyt.json`, `reconcile_tnes.json` hold the server counts.
- No chunk hit the 50,000 cap (max chunk 23,173 rows) — no truncation.

**Cross-source corroboration (two independent datasets):**

1. Full prefix-range pull, township-73 geography, 2010-2020 — uzyt `count(*)`
   equals tnes `count(distinct pin)` to the row for every year
   (`reconcile_uzyt.json` vs `reconcile_tnes.json`; e.g. 2015 both 43,492).
2. In-ward delivered slice — the distinct pin10 SET per year is **identical**
   between the two captures for all 11 overlapping years (2010: both 4,859;
   2020: both 5,117; set equality true for every year).

This mutual agreement between two independently-published Assessor datasets is
strong evidence the ward slice is complete. Note the ROW counts differ
(uzyt 17,204 vs tnes 17,379 at 2010) despite identical pin10 sets — the two
schemas enumerate pin14 units differently. This is a per-capture census fact;
neither is normalized.

## 6. Chunk-input coverage (A4)

- uzyt: 2 prefix-range chunks/year partition the 5,137-pin universe exactly once
  (C1 = prefixes 1420,1421; C2 = prefixes 1428,1429; 2814+451+872+1000 = 5137).
- tnes: 2 dashed-prefix-range chunks/year, same partition, plus `town='73'`.
- No universe pin10 falls in two chunks of the same year; a pin10 appears under
  multiple pin14 only where the source itself publishes multiple units.
- Chunk call discipline: sequential, >=2 s spacing, 1 retry on failure. Raw log:
  `capture-call-log.tsv`.
