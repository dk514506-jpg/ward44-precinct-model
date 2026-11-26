# Close — T13-B analysis leg (demolition)

status: COMPLETE (header corrected by orchestrator 2026-11-26; completion
section written by the seat; gate PASS)
seat: T13-B (analysis)
charge: attribution/CHARGE-ATTR-T13-DEMOLITION-v1.md
charge_sha256: 68fb5d1a63db93e11613fa4a0a6e1b58f5832e0e65b1605de02aa630a496c233
charge_sha16_pin: 68fb5d1a63db93e1 (MATCH)
lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## Gate verification
- gated capture: attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv
  sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329 (MATCH, 18,336 rows per Seat A).
- charge sha16 pin 68fb5d1a63db93e1 (MATCH).

## Deliverables (completed)
- [x] precinct/year demolition share — `t13-precinct-year-demolition.csv` (525 rows)
- [x] reported_cost distribution — `t13-cost-distribution.csv` (36 rows)
- [x] operator/contact census (T8 lane census only) — `t13-contact-census.csv` (13,188 rows)
- [x] permit type/status vocabularies counted, never merged — `t13-vocabulary-census.csv` (102 rows)
- [x] demolition vs renovation contrast vs E19 condition transitions — `t13-year-contrast.csv` (28 rows), `t13-pin-overlap.csv` (9 rows)
- [x] data-quality wall (pre-2000, blank status counted) — `t13-data-quality.csv` (39 rows)
- [x] determinism re-runs (byte-identical) — two full builds, 9/9 CSV shas equal
- [x] ledger.md row; 10 `T13B-*` rows in `attribution/analysis/wave-manifest.csv`
- [x] metering, read-ordering, batching, cost accounting

Build harness: `build_t13_analysis.py` (sha256 e53175d93579cc5fea5b2a0505e1b85e716bcf672dcea9826469cb72934019ea).

## Method and placement facts
- Year = `issue_date[:4]`; blank would be `UNKNOWN-YEAR` (0 measured). 653 rows carry verbatim `permit_type = PERMIT - WRECKING/DEMOLITION`; 849 rows carry a `demoli|wreck` case-insensitive match in `work_description` (648 in both, 5 type-only, 201 keyword-only). No merging of fields or vocabularies.
- Precinct placement uses exact 10-digit `pin_list` tokens joined to `tables/w44_parcels_stage8.csv` `pin10 -> ward_precinct` (single distinct precinct only). Current precinct universe = 21 W44 rows from `verified/stage-2/E1-2023-aldermanic-w44.csv`; 2019 legacy universe = 41 rows from `E6-2019-aldermanic-w44-LEGACY.csv`; all 73 `tables/crosswalk_legacy_to_2023.csv` rows are carried per current precinct in `t13-precinct-universe.csv` with verbatim weight sum. Legacy rows are never joined directly to current precincts.
- Placement census (all 18,336 permits reconciled): 7,696 single-precinct, 2 UNPLACED-MULTI-PRECINCT, 1,736 UNPLACED-PIN10-NOT-IN-STAGE8, 8,902 UNPLACED-NO-PIN10-TOKEN, 0 ambiguous parcel. Of the 653 wrecking permits, 650 have no PIN10 token and 3 are placed; the shares table reports those 3 inside precinct-year rows and the other 650 in UNPLACED rows. No coordinate or address inference was used to place an unplaced row.
- Contact census reads `contact_1_name` / `contact_2_name` verbatim, blank as `BLANK`, with `in_register_index` from the 67,539 `name_verbatim` keys of `register-index.csv`. `register.csv` was never read; no T8 suite was built.
- E19 contrast is standalone: 600 `FIRST-YES-PIN` rows and 97 `TRANSITION` rows from `e19-transition-event-timing.csv`; 1 first-yes pin has a wrecking-permit PIN token, 17 have a description-demolition PIN token. `WRECKING-PERMIT-PINS = 3`; 650 wrecking permits have no PIN token.

## Data-quality wall (counted, not dropped)
- `issue_date` min 2006, max 2026; pre-2000 issue rows = 0 (explicit zero row in the CSV); blank issue year = 0.
- Blank `permit_status` = 7,466; blank `reported_cost` = 752; blank `application_start_date` = 3; non-ward-44 rows = 0; distinct `permit_` = 18,336.
- Wrecking rows with blank status = 0; wrecking rows with blank reported cost = 1; wrecking rows with pre-2000 issue year = 0.
- One row carries a non-10-digit `pin_list` token; it is counted and ignored for placement.

## Reconciliation and determinism
- Independent pandas pass: distinct single-precinct wrecking permits grouped by `(precinct, issue year)` = 2 groups / 3 permits; merged against the build table gave 0 mismatches and 0 missing rows; build-table placed wrecking sum = 3.
- Two complete runs of `build_t13_analysis.py` from the same pinned inputs produced byte-identical CSVs (`diff` of sha256 lists empty). Falsifier sha drift = 0.

| output | sha256 | data rows |
|---|---|---|
| `t13-precinct-year-demolition.csv` | 22a1be46c5a81072f2940023ed6bad74c11c1e3576398955a4a86890897d8c92 | 525 |
| `t13-cost-distribution.csv` | fca5c5e9420dfbc7a0fa46199d40cb7e0ffd902b4617cb7e88751c4bde887f85 | 36 |
| `t13-contact-census.csv` | 17067643af939edab9c88d9f21177df1765db018df7e7f52d0624beeaedccc83 | 13,188 |
| `t13-vocabulary-census.csv` | 7421e0cfda31c6cf798a469a9e1f48a666d6a3e778b8fc388dfb7960709390d8 | 102 |
| `t13-placement-census.csv` | c3edbd6c84fef5db2144553d53bd9064367309f0743707d31d7ff5a2e1820300 | 24 |
| `t13-precinct-universe.csv` | 86b8d74c1c4f7b0dad5b1e29f0289bb91a4cdf625eae9a9bbb559bdcfea65476 | 24 |
| `t13-year-contrast.csv` | 0b2901080b296ddca1013999bf6c6ebed740329d9f9a570f6d105aee4008aa16 | 28 |
| `t13-pin-overlap.csv` | c4dd1ea2e6534f12936219eea7961eb3e2c7a6b9848eeee5eb4e951a96296ca1 | 9 |
| `t13-data-quality.csv` | 0dd9904c2149af107def653357b0d26ea2a0bb361f6d0bac8337733235938909 | 39 |

## PINS reconciliation
- Metering (cap 70, standing flash-tier seat cap): T1 turns=4/70 proj=12 (post-index, pre-build); T1 turns=11/70 proj=20 (build script written); T1 turns=14/70 proj=24 (first build + independent reconciliation); T1 turns=19/70 proj=30 (manifest/ledger appended); T1 turns=21/70 proj=32 (close). Peak projection 32 < 70; no forced write-first cutoff and no silent breach.
- Read-ordering: charge, cost pins, Seat A close, E19 close, wave-manifest and register-index read before permit/stage-2/crosswalk corpora; no corpus re-read; `register.csv` never full-read.
- Batching: hashes, vocab probes, build + double-run + shas, independent pass + cost discovery, and final hash/cost census each ran as batched commands.
- Write-first: this close skeleton was written before any corpus read; sections appended as completed; completion marker written last.
- Tiering/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
- Cost accounting: session persisted (no `--no-session`); `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/c4db9a9d-321c-4700-861a-7aba298b9319.jsonl`, 22 `usage.costUsd` records, sum `0.017564876` USD, last `0.0009159` USD. No estimated cost.
- Continuation: not needed; no cap death.

## Completion
ANALYSIS-CLEAN — DONE-T13B
