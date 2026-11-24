# MANIFEST-LOCK — CHARGE-2E-HISTVAL-v1

Locked before any substantive capture. All capture parameters below are fixed
at this point; only the actual sha256 / row_count / year_coverage cells of
`source_manifest_histval.csv` are filled as captures complete.

## Universe (re-derived at disk, 2026-11-24)

- Input: `/home/greenknight/ward44-model/tables/w44_parcels_stage8.csv`
- Data rows: 5,230 ; distinct pin10: 5,137 ; duplicate rows: 93 across 49 PINs
- pin14[:10] == pin10 for all 5,230 rows (0 mismatches)
- pin10 length set: {10}
- Written to `universe_pin10.csv` ; sha256 =
  `6f1b1b2ec9a513714d9bcd35a6bb41498d9cbcd862849ab61d23097b73f6b85c`
- Matches measured baseline (5,137) exactly.

4-digit pin10 prefixes in universe (partition, sum = 5137):
`1420`=2814, `1429`=1000, `1428`=872, `1421`=451.

## Selected datasets (host-verified via /api/views/<id>.json)

### Primary: uzyt-m557 "Assessor - Assessed Values"
- Host: datacatalog.cookcountyil.gov (attribution: Cook County Assessor's Office)
- Year coverage probed 1999-2026 (28 groups); pre-2022 = 1999-2021 all present.
- API fieldName for year is `year` (display name "tax_year").
- pin = PLAIN 14-char; 0 dashed rows; 0 duplicate pin+year keys (probe).
- Fields captured (18):
  pin,year,class,township_code,township_name,nbhd,mailed_bldg,mailed_land,
  mailed_tot,mailed_hie,certified_bldg,certified_land,certified_tot,
  certified_hie,board_bldg,board_land,board_tot,board_hie,row_id
  (row_id kept; 18 value+id fields total)
- Normalization: pin10 = pin[:10] (plain 14-char).

### Secondary: tnes-dgyi "Assessor [Archived 05-11-2022] - Cook County Property Assessments"
- Host: datacatalog.cookcountyil.gov (attribution: Cook County Assessor's Office)
- Year coverage probed: 2010-2020 (11 years) only.
- pin = DASHED 14-char (e.g. `14-20-100-001-0000`); pin10 = dashes stripped, first 10.
- Carries explicit APPEAL-STAGE columns the primary lacks:
  first_pass / ccao_certified / bor_result + ccao_appealed / ccao_num_reviewed /
  ccao_changed / bor_appealed / bor_changed.
- Fields captured (15):
  pin,year,class,town,town_name,nbhd,tax_code,first_pass,ccao_certified,
  bor_result,ccao_appealed,ccao_num_reviewed,ccao_changed,bor_appealed,bor_changed
- Selected because it adds appeal-flag evidence for 2010-2020, directly serving
  the "extend the appeal-reduction window" objective.

### Probed and EXCLUDED: nj4t-kc8j "Assessor - Parcel Universe (Historical)"
- Host: datacatalog.cookcountyil.gov (verified).
- Schema carries pin/pin10/year/class/geography/census/tax/* but NO
  assessed-value columns (no mailed/certified/board/first_pass/bor_result).
- Excluded: no value series to capture. Evidence in probe_nj4t_views.json.

## Chunking scheme (method note — see close report AMBIGUITIES)

The charge prescribes pin-list slicing of <=500 values/chunk. Measured on this
endpoint, a 500-pin `substring(pin,1,10) IN (...)` call takes ~85 s (forces a
scan). An index-friendly pin RANGE call returns in ~0.5-2 s. To honor the
concurrency-courtesy rule (fewer calls, smaller load), captures use pin14
PREFIX RANGES that partition the universe exactly once per year:

- uzyt (plain): 2 chunks/year
    C1: pin >= '14200000000000' AND pin <= '14219999999999'  (prefixes 1420,1421)
    C2: pin >= '14280000000000' AND pin <= '14299999999999'  (prefixes 1428,1429)
- tnes (dashed): 2 chunks/year
    C1: pin >= '14-20-000-000-0000' AND pin <= '14-21-999-999-9999'
    C2: pin >= '14-28-000-000-0000' AND pin <= '14-29-999-999-9999'

Partition proof: every universe pin10 begins with 1420/1421/1428/1429; each
maps to exactly one chunk. C1+C2 = {all pin14 whose pin10 prefix is in the
universe}. Measured payloads at worst year (2021): C1=20,361 rows, C2=22,598
rows — both far below the 50,000 Socrata cap. A 50,000-row ceiling assertion
guards each call.

A4 compliance: chunk INPUT sets cover the in-ward universe exactly once per
year; no universe pin10 falls in two chunks.

## Call discipline
- sequential, >=2 s sleep between every endpoint call (courtesy, shared with the
  concurrent appeals-scout seat)
- a failed chunk retried once; on saturation (>=50,000 rows) split to one
  prefix per call
- no parallel bursts
