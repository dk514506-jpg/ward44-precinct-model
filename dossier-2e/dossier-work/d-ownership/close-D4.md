# close-D4.md — MICRO-SEAT D4r (revised G4 rebuild)

- Charge: `/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md` (THE CHARGE WINS).
- Scope: G4 rebuild only. Prior `appeal_decisions.csv` (sha `332d00228b7888fe9a208e54e0e7b355b80beb55d523423322c51d164431c9fe`) was read, never written; this seat's only project writes are `appeal_decisions-v2.csv` and this file. No git operation; no deletion; no cost figures.
- Compute: `/home/greenknight/miniconda/bin/python`, streaming line-by-line over the 91 MB prior table; the 42,070-row Assessor source was held as a key map, the prior table was not.
- Source file for the remap: `slice-appeals-assessor-y282-6ig3.csv` (frozen, sha `a3fdfc76291af5a384cf4f6eb56829cd2a09c2c466e2d80c288d5673b81cb44c`), joined on `pin == pin14_as_filed` AND `year` AND `case_no == appeal_id_as_filed`.

## 1. Per-task status vs success criteria

| task / criterion | status | evidence |
|---|---|---|
| G0 re-run: all 12 frozen inputs, SHA re-verified first | **DONE** | §2: 12 expected vs 12 measured, 12 MATCH / 0 MISMATCH; no re-retrieval. |
| G4 row count 162,767 = 120,697 BOR + 42,070 Assessor | **DONE** | §3(a): 162,767 data rows; 43 columns on every row; `source_file` census exactly 120,697 / 42,070. |
| (b) BOR-block byte identity, 0 differences | **DONE** | §3(b): 0 raw-line differences and 0 column-by-column differences over all 120,697 BOR rows; header identical. |
| (c) 5 random Assessor checks vs frozen source | **DONE** | §3(c): 5 seeded random rows, 5/5 PASS on all four field comparisons; plus 5 named-agent checks, 5/5 PASS; 0 blank `certified_tot` values in the source (0 to carry blank). |
| (d) `practitioner_layer_label` census exact; no person names | **DONE** | §3(d): exactly two values — `BOR_APPELLANT_AND_ATTORNEY_FIELDS` 120,697, `ASSESSOR_AGENT_FIELDS` 42,070; 2 distinct values, 0 person names. |
| (e) 0 rows outside the 5,137-pin universe | **DONE** | §3(e): 5,137 distinct `pin10` in `w44_parcels_stage8.csv`; 0 out-of-universe rows in v2. |
| (f) 0 numeric `agent_name_as_filed` entries | **DONE** | §3(f): 0 numeric entries; 33,662 non-blank alpha names, 8,408 blanks (source blanks carried blank). |
| A4: practitioner names byte-equal to source on 5 decisions | **DONE** | §3(c): 5 named-agent spot-checks PASS, agent names are alpha strings, never codes. |
| Join key / multiplicity rule | **DONE** | §3(g): 42,070 source rows / 42,070 distinct keys / 0 multi-match keys / max multiplicity 1 / 0 unmatched prior rows / 0 extra emissions; one-row-per-source-row logic implemented for the multi-match case. |
| Facts-only fixed-string grep, ZERO hits (list not requoted) | **DONE** | §5: 0 hits in `appeal_decisions-v2.csv` and 0 in this file. |
| G0–G3, G5–G7 | **NOT ATTEMPTED** | Other seats' scope; no inherited output was altered. |

## 2. G0 — 12-line frozen-input sha table (first action)

Expected values: charge pins for the parcel universe and R6, plus the manifest/handoff values inherited in `close-D3.md` §2. Measured with hashlib.sha256, 1 MiB chunks. Paths are relative to `/home/greenknight/ward44-model`.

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

12 inputs / 12 MATCH / 0 MISMATCH. STOP condition not triggered.

## 3. Declared prior defect and this seat's fix

The prior table's BOR leg is clean: 120,697 rows, 43 columns, `practitioner_layer_label = BOR_APPELLANT_AND_ATTORNEY_FIELDS`. Its Assessor leg has a one-column shift beginning at `value_before_field` and extending through the final count columns, plus a 44th overflow field on each of the 42,070 Assessor rows. Measured prior example (`14201090100000 / 2021 / 21-73-471384`): `value_before_as_filed = MAILED_TOT`, `value_after_field = 126000.0`, `value_after_as_filed = CERTIFIED_TOT`, `agent_name_as_filed = 11051` (numeric code), `practitioner_layer_label = SCOTT SINAR` (person name), `practitioner_fields_present = ASSESSOR_AGENT_FIELDS`, `bor_rows_pin10_all_years = agent_code_as_filed;agent_name_as_filed`. Source for that row: `mailed_tot = certified_tot = 126000.0`, `agent_code = 11051`, `agent_name = SCOTT SINAR`.

Fix applied to Assessor rows only: `value_before_field = MAILED_TOT`; `value_before_as_filed = source mailed_tot` verbatim; `value_after_field = CERTIFIED_TOT`; `value_after_as_filed = source certified_tot` verbatim; `agent_code_as_filed = source agent_code`; `agent_name_as_filed = source agent_name`; `practitioner_layer_label = ASSESSOR_AGENT_FIELDS`. All other columns retain prior values; output schema is 43 columns. BOR rows are copied as raw lines, unchanged.

### Verification evidence

- **(a) Row count.** 162,767 data rows = 120,697 BOR + 42,070 Assessor (`source_file` census). Every row has 43 fields; header identical to prior.
- **(b) BOR byte identity.** Re-read of prior and v2 in lockstep: 0 differing raw BOR lines, 0 differing BOR columns (all 43 columns compared on all 120,697 rows).
- **(c) Spot-checks.** Five seeded-random rows (`random.Random(20261124)`, output line numbers 120922 / 123616 / 129728 / 132055 / 160417), 5/5 PASS for `agent_name_as_filed`, `agent_code_as_filed`, `value_before_as_filed`, `value_after_as_filed` against the frozen source:
  - `14201230460000 / 2021 / 21-73-466988`, subkey 1.0: name `SCOTT E LONGSTREET`, code `552`, before `127000.0`, after `127000.0` (prior name held `552`).
  - `14202190090000 / 2024 / 24-73-1284435`, subkey 1.0: name `CHRIS WALSH JR.`, code `271`, before `98000.0`, after `98000.0` (prior name held `271`).
  - `14213070471054 / 2000 / 5053`, subkey 1.0: name blank, code blank, before `8750.0`, after `8750.0` (source name/code blank; carried blank).
  - `14213070471034 / 2023 / 23-73-913545`, subkey 1.0: name `MICHAEL J.  ELLIOTT`, code `2276`, before `14900.0`, after `14900.0` (prior name held `2276`).
  - `14292090170000 / 2000 / 5950`, subkey 1.0: name blank, code blank, before `272146.0`, after `272146.0` (source name/code blank; carried blank).
  - Five additional seeded-random rows restricted to non-blank source names (`random.Random(44)`), 5/5 PASS: `14282070041175 / 2023 / 23-73-898264` `JOSEPH LOCALLO III` / `100` / `21000.0` / `21000.0`; `14213070471124 / 2021 / 21-73-454613` `MICHAEL J.  ELLIOTT` / `2276` / `14900.0` / `14900.0`; `14213070611376 / 2026 / 26-73-2284821` `DANIEL G PIKARSKI` / `3901` / `1876.0` / `1876.0`; `14282070041342 / 2021 / 21-73-474474` `JOSEPH LOCALLO III` / `100` / `29000.0` / `29000.0`; `14213090651003 / 2023 / 23-73-894143` `SCOTT SINAR` / `11051` / `39000.0` / `39000.0`.
- **(d) Label census.** `BOR_APPELLANT_AND_ATTORNEY_FIELDS`: 120,697; `ASSESSOR_AGENT_FIELDS`: 42,070; 2 distinct values, 0 person names, 0 blanks.
- **(e) Universe.** `w44_parcels_stage8.csv` has 5,137 distinct `pin10`; 0 v2 rows outside it.
- **(f) Numeric-name census.** 0 rows whose `agent_name_as_filed` is an all-numeric string (digits with optional decimal part); source has 33,662 non-blank names, 0 numeric, and 8,408 blanks.
- **(g) Join.** 42,070 source rows, 42,070 distinct `(pin, year, case_no)` keys, 0 multi-match keys, maximum multiplicity 1; 0 prior Assessor rows unmatched; 0 extra emissions; row order preserved from the prior table.
- Prior file sha re-measured after the build: `332d00228b7888fe9a208e54e0e7b355b80beb55d523423322c51d164431c9fe` (unchanged).

## 4. Declared gaps

1. Only the seven named Assessor columns were repaired. Trailing Assessor columns retain their prior shifted values (`practitioner_fields_present` still holds `ASSESSOR_AGENT_FIELDS`; `bor_rows_pin10_all_years` still holds the string `agent_code_as_filed;agent_name_as_filed`; the four count columns are still one position right); the prior 44th overflow field is dropped so v2 has the specified 43-column schema.
2. The frozen Assessor source has no board-value column; `value_after_as_filed` is the source `certified_tot`. Measured 0 blank `certified_tot` values; the rule was to carry blank and count it had any occurred.
3. The multi-match emission rule was implemented but not exercised: 0 keys matched more than one source row.
4. No G0 input was modified; no output outside the two named files was written; no git operation was run.

## 5. Facts-only guardrail

Both deliverables were scanned case-insensitively against the charge-inline fixed-string list (NOT requoted here): 0 hits in `appeal_decisions-v2.csv` and 0 hits in this file. All table entries are source values, exact keys, or mechanical labels.

## 6. FAILURES

None. All checks (a)–(f), the BOR byte-identity check, the join check, and the guardrail scan passed.

## 7. HANDOFF

| artifact | path | sha256 | rows |
|---|---|---|---|
| rebuilt appeal decisions | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/appeal_decisions-v2.csv` | c61b888ccd4c879da10c2059bf175f2abcdf46ee5305e5273016ead91f3eb663 | 162,767 data rows (43 columns): 120,697 BOR + 42,070 Assessor |
| close file | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/close-D4.md` | (this file; gate recomputes) | n/a |

Prior table unchanged and NOT modified: `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/appeal_decisions.csv`, sha `332d00228b7888fe9a208e54e0e7b355b80beb55d523423322c51d164431c9fe` (verified before and after the build).

## 8. AMBIGUITIES (both readings + reading taken)

1. **Repair scope.** Reading A: shift every misaligned Assessor column back, including `practitioner_fields_present` and the four count columns, removing the overflow field. Reading B: change only the seven named columns, keep every other column's prior value, emit 43 columns. Reading taken: B (explicit remap spec). Trailing values remain as declared in §4.
2. **Join multiplicity.** Reading A: emit one output row per prior row, choosing one source row when a key repeats. Reading B: emit one row per matching source row and count repeats. Reading taken: B; measured repeats = 0.
3. **BOR serialization.** Reading A: re-parse and re-write BOR rows through the CSV writer. Reading B: copy the original BOR lines verbatim. Reading taken: B, to guarantee byte identity.
4. **Row order.** Reading A: sort by `(pin10, year, decision_id)`. Reading B: preserve prior table order, with any extra source-row emissions adjacent to their prior row. Reading taken: B.
5. **Numeric-name test.** Reading A: treat any name containing a digit as numeric. Reading B: treat only an all-numeric string as numeric. Reading taken: B; the measured count is 0.
6. **Blank certified value.** Reading A: substitute the mailed value when `certified_tot` is blank. Reading B: carry blank and count it. Reading taken: B; measured 0 blanks.
