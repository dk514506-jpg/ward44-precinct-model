# E21 — machine scorecard close

## A0 baseline (first file action; recorded before any deliverable was written)

- `recorded_at`: 2026-11-25
- `charge_id`: CHARGE-ATTR-ANA-E21-MACHINE-SCORECARD-v1
- git HEAD: `19233d9636963fe1e45d4727a7c8cc09989dccdc`
- interpreter: `~/miniconda/bin/python`
- `git status --short` at A0 (verbatim):

```
?? $COMMANDCODE_SCRATCHPAD/
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ANA-E21.log
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-D2EXTRACT.log
?? logs/CAP-D2EXTRACTb.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/CAP-PORTGEOb.log
?? logs/CAP-PORTGEOd.log
?? logs/CAP-PORTGEOe.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

Input verification (SHA-256 full, row count, pin source):

| input | rows | sha256 | pin source |
|---|---:|---|---|
| `dossier-2e/dossier-work/d-ownership/appeal_reductions.csv` | 405,582 | `525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691` | charge `525c5ef3…`; E16 build script |
| `attribution/behavior/practitioner_by_owner.csv` | 96,901 | `51239c051109b96079b772bea29b9b7b95b59281dd14ad8ea7def72a8ae2a180` | charge `51239c05…`; E16 build script |
| `dossier-2e/dossier-work/d-ownership/owner_year.csv` | 407,797 | `ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392` | charge `ba217009…`; located here by full-hash search (see off-manifest findings) |
| `attribution/analysis/cluster-portfolio/pin10_cluster_map.csv` | 5,133 | `e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce` | charge row count 5,133 |
| `attribution/analysis/portfolio-geography/pip_audit.csv` | 4,042 | `0cddeea38ef22e5df8d20e40fb8585691c41b4504fc45a8b0673d7f61831d9ae` | `dossier-2e/slices/source_manifest.csv` `PORTGEO-CAP` |
| `attribution/analysis/portfolio-geography/precinct_rollup.csv` | 1,291 | `6e3e0c235a7479a1ee69d671cf6fbc11e35a8e58a06e13703c8c9449cd1e480c` | `source_manifest.csv` `PORTGEO-CAP`; gate ref `1691f89` is the GATE id, not a sha |
| `attribution/analysis/lawson-record/gift_window_flags.csv` | 13,218 | `756c07623edd03625984429d5b8393b585c7389e88337f96477483ce1575e8bc` | LAWSON-RECORD deliverable |
| `attribution/analysis/lawson-record/lawson_gift_summary.csv` | 24 | `37a71e6e522bcece2037e604abdc5a58e0a96bd2d290ea28e4883d7dd33dd697` | LAWSON-RECORD deliverable |

- No STOP condition fired. Analysis proceeds.

## Join keys (pinned chain)

- `owner_name` verbatim from `owner_year.csv` -> `(pin10, year)`; blank-status/blank owner strings are not classified.
- `practitioner_by_owner.csv`: `owner_name` -> `practitioner_key` (verbatim, including the empty key carried in E16).
- Appeal event key: `(pin10, year, source)` on the single `stage=CERTIFIED` row of `appeal_reductions.csv`; 405,582 rows = 135,194 events x 3 stages. Duplicate CERTIFIED key would have stopped the run.
- `pin10` -> `cluster_id` via `pin10_cluster_map.csv`; `cluster_id` -> `precinct_id` via `pip_audit.csv` BY `cluster_id` (`pip_audit.csv` has no `pin10` column; no direct pin-to-pip join was used). All 5,133 distinct certified pins are present in the cluster map; 103,101 certified events carry a `pip_audit` precinct assignment.
- `precinct_id` -> ward-44 status and `DATA`/`NO-DATA` from `precinct_rollup.csv`.
- Gated LAWSON-RECORD aggregates are cited, not joined: 3,586 rows with `within_90=1` and 13,218 with `within_365=1` (`close-lawson-record.md`); these counts were not recomputed.

## Counting rules

- Outcome (AMENDMENT-1 A2), on each CERTIFIED row: `certified_value_sum < mailed_value_sum` = WIN, equal = FLAT, greater = LOSS. No outcome-label column exists in the source.
- Certified reduction dollars: `reduction_dollars` on the CERTIFIED row, blank read as `0`, summed in `Decimal`. Mean and median are over event credits, rounded to 2 decimals; `n` is printed beside each figure.
- Client form (E16 rule, verbatim owner-string pattern only, precedence trust -> LLC-family -> individual -> other): trust `\bTRUST\b|\bTRUSTS\b|\bTRUSTEE\b`; LLC-family `\bLLC\b|\bLLC\.|\bL\.L\.C\.?\b|\bL L C\b`; individual `^[A-Z][A-Z'\-]*(?: [A-Z][A-Z'\-]*){1,3}$` with no whitespace-delimited token in the fixed E16 marker set; everything else `other`. No case folding, trimming, normalization, name inference, or external lookup. The scorecard's form mix credits an event once per distinct form among that practitioner's matched owner strings; those credits are nonadditive.
- TOTALS row sums practitioner-level credits: each event is credited once per matched `practitioner_key`; pins and precincts in TOTALS are distinct unions. Dollar sum `89,241,343,109.00` over 1,886,720 event credits also equals the E16 gated credit total.
- Precinct cross-cut: reduction dollars sum the CERTIFIED event once per `(pin10, year, source)` mapped to that precinct; top-3 practitioners rank by distinct pin count with `practitioner_key` ascending as tie-break. Blank keys are carried verbatim, not filtered.
- N/A-GATED rule (verbatim): "practitioner-matched only where the gated match table already exists — otherwise that column prints N/A-GATED, never recomputed". No gated practitioner-match table exists in `attribution/analysis/lawson-record/`; therefore `gift_window_donation_count` prints `N/A-GATED` on every row with basis `GATED-NO-PRACTITIONER-MATCH-TABLE`. No new pairing decision was made.

## Measured results

- Certified events: 135,194; events with at least one owner string: 135,179; events with a `pip_audit` precinct: 103,101.
- Practitioner keys with credited events: 529. Event credits: 1,886,720. Certified reduction dollars: `89,241,343,109.00` (n=1,886,720). Mean `47,299.73`, median `0.00`.
- Outcome credits: WIN 312,314; FLAT 1,572,710; LOSS 1,696 (n=1,886,720).
- Distinct credited pins: 4,957; distinct precincts across all assignments: 268.
- Form mix credits (nonadditive): trust 7,276; LLC-family 38,227; individual 266,220; other 479,913.
- `ALL_EVENTS` gradient rows are byte-field-identical to the gated `e16-client-form-gradient.csv` (trust 2,031 / LLC-family 12,676 / individual 90,013 / other 49,783 events). `PRACTITIONER_LINKED` gradient rows: trust 1,465 events / `35,299,659.00`; LLC-family 7,370 / `349,194,504.00`; individual 60,803 / `244,092,732.00`; other 29,240 / `236,961,029.00`.
- Precinct cross-cut: 36 ward-44 rows, of which 33 are `DATA` and 3 are `NO-DATA`; 33 carry positive reduction dollars; 5 have a nonblank top-ranked practitioner key.
- Aggregate rows in `e21-scorecard.csv`: 529 `PRACTITIONER` rows, 1 `TOTALS` row, 10 `TOP10_BY_DOLLARS` rows (540 data rows).

## Determinism note

Build command (no network, no git writes, idempotent manifest upsert):
`~/miniconda/bin/python attribution/analysis/machine-scorecard/build_machine_scorecard.py`.
Executed twice from disk after the final edit; both runs produced byte-identical outputs. Inputs re-hashed by the builder after each run: all eight remain MATCH to their A0 pins.

| file | run 1 sha256 | run 2 sha256 | verdict |
|---|---|---|---|
| `e21-scorecard.csv` | `eba84540816b77b930ed95fac36a3c673cc1b60fcbf52de3420e9e499a6d499c` | `eba84540816b77b930ed95fac36a3c673cc1b60fcbf52de3420e9e499a6d499c` | BYTE-IDENTICAL |
| `e21-client-form-gradient.csv` | `28d93e650b935b336b9374ea7fae953e0cb1c8aa82e9bbc25ecf368fd8259704` | `28d93e650b935b336b9374ea7fae953e0cb1c8aa82e9bbc25ecf368fd8259704` | BYTE-IDENTICAL |
| `e21-precinct-crosscut.csv` | `40269ed5b1decafb8d5de3a4df473142287d67175fe3e7b1e178dbd1d7166891` | `40269ed5b1decafb8d5de3a4df473142287d67175fe3e7b1e178dbd1d7166891` | BYTE-IDENTICAL |
| `attribution/analysis/wave-manifest.csv` | `25f5fdb6f37cbc04dee137c992e29c1e033970e08dfc1582468b7dac1e33f307` | `25f5fdb6f37cbc04dee137c992e29c1e033970e08dfc1582468b7dac1e33f307` | BYTE-IDENTICAL (row `E21-SCORECARD` present once) |

The manifest row was refreshed in place during the pre-final build and left untouched by both final runs; no row was deleted. Its `sha256` field is the hash of the final `e21-scorecard.csv`.

## Deliverables

| file | rows | sha256 |
|---|---:|---|
| `attribution/analysis/machine-scorecard/e21-scorecard.csv` | 540 | `eba84540816b77b930ed95fac36a3c673cc1b60fcbf52de3420e9e499a6d499c` |
| `attribution/analysis/machine-scorecard/e21-client-form-gradient.csv` | 8 | `28d93e650b935b336b9374ea7fae953e0cb1c8aa82e9bbc25ecf368fd8259704` |
| `attribution/analysis/machine-scorecard/e21-precinct-crosscut.csv` | 36 | `40269ed5b1decafb8d5de3a4df473142287d67175fe3e7b1e178dbd1d7166891` |
| `attribution/analysis/machine-scorecard/build_machine_scorecard.py` | — | generator; sole writer of the three CSVs and the manifest row |
| `attribution/analysis/machine-scorecard/e21-close.md` | — | this close |
| `attribution/analysis/wave-manifest.csv` | 6 | `25f5fdb6f37cbc04dee137c992e29c1e033970e08dfc1582468b7dac1e33f307` (row `E21-SCORECARD`) |

## Off-manifest findings (REPORTED, not acted on)

- The charge names `owner_year.csv` without a directory, and the literal path `attribution/behavior/owner_year.csv` does not exist. The file was located at `dossier-2e/dossier-work/d-ownership/owner_year.csv` with the exact pinned hash `ba217009…` and row count 407,797; that resolved path was used.
- The charge says "per ward-44 DATA precinct (36)", but `precinct_rollup.csv` has 36 `in_ward44=TRUE` precincts of which 33 are `DATA` and 3 are `NO-DATA` (`46002`, `46007`, `46010`). All 36 rows are emitted with `data_status` explicit; no row was dropped and no status was changed.
- No gated practitioner-match table exists in `attribution/analysis/lawson-record/`; the gift-window column is `N/A-GATED` throughout. The gated ±90d/±365d counts are cited only.
- 11,414 `practitioner_by_owner.csv` rows carry an empty `practitioner_key`; the empty key is carried verbatim as a row in the scorecard and can rank in the precinct top-3, matching E16's verbatim-key convention. No filtering or renaming was applied.
- Gate ref `1691f89` resolves in `attribution/reviews/judge-verdict-ana-suite.md` to a GATE id, not a SHA prefix; the pinned precinct-rollup SHA is `6e3e0c23…480c` and matches `source_manifest.csv`.

## Walls held (verbatim)

Facts only; no characterization of any person; gift-window linkage used ONLY as already gated (no new pairing decisions); owner strings verbatim; no git commits; no deletions; off-manifest findings REPORTED.

## Verdict

ANALYSIS-CLEAN (all CSVs; determinism byte-identical re-run).
