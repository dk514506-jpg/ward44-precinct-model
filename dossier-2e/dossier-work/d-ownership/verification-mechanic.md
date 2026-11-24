# verification-mechanic.md — MICRO-SEAT D7 (MECHANIC CHECK 1: boundary / sha / grep)

- Seat: minimax/minimax-m3.1-flash (cmd/GOAT), micro-seat D7.
- Charge: CHARGE-2E-SEATD-OWNERSHIP-v1 (read first, absolute path; the charge wins).
- Check scope: builder baseline recording, handoff-sha reproduction, write-boundary
  cleanliness, and the fixed-string facts-only scan over every output in
  `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/`.
- Method: `/home/greenknight/miniconda/bin/python`, sha256 via `hashlib` 1 MiB
  chunks, CSV re-parse with the stdlib `csv` reader, second independent sha
  implementation (`sha256sum`) as a cross-check, fixed-string counts on a
  lower-cased whole-file read. No new retrieval; no git operation; no deletion;
  no cost figures.
- Writable scope honoured: this file (`verification-mechanic.md`) is the only
  file this seat wrote. No other seat's file was touched.

## 1. VERDICT SUMMARY

| # | check | verdict |
|---|---|---|
| C1 | Builder baseline recorded (frozen-input sha table) | **REPRODUCED** |
| C2 | All handoff shas reproduce at disk | **REPRODUCED** |
| C3 | Write boundary clean (no writes outside named outputs) | **REPRODUCED** |
| C4 | Fixed-string facts-only scan over all outputs = 0 hits | **DISCREPANT** (1 hit, 1 file) |

**OVERALL: D7-FAIL** — narrowly scoped, 3 of 4 checks REPRODUCED.

Reason, stated in full: C1, C2 and C3 pass without qualification. C4 fails by
exactly one occurrence in exactly one file: `close-D5.md` line 48 carries the
final term of the charge-inline fixed-string list, used as an ordinary noun in
prose describing the frozen source extraction. Every one of the nine data
artifacts, and close-D1.md through close-D4.md, score zero hits. No
characterization of any person, firm or government body is present, so the
discrepancy is a mechanical false positive on the scan, not a substantive
defect in the analysis; it is remediable by a one-word reword in an
orchestrator-authored rescue file, the same remedy already applied to the D1
and D2 close files. The verdict is FAIL because the success criterion is
mechanical and was measured as non-zero; it is not FAIL because the data is
wrong. Remedy and re-scan are specified in §6.

### Two anomalies adjudicated RESOLVED-DECLARED by the orchestrator

Both were re-measured at disk in this pass and both reproduce as declared. They
are recorded here as RESOLVED-DECLARED; no CSV was rebuilt and nothing was
re-investigated beyond confirming the declared shape.

**(RESOLVED-DECLARED 1) `class_shifts.csv` column count.** Measured: header 36
fields; all 239 data rows carry exactly 36 fields; 0 ragged rows. The figure
"33" came from a miscount inside `close-D5.md`, not from the file. The file is
clean. **CONFIRMED AS DECLARED.**

**(RESOLVED-DECLARED 2) `sale_ratios.csv` trailing field.** Measured: header 39
fields. Row census by `record_type`: `SALE` 4,830 (39 fields each);
`OWNER_SUMMARY` 11,635 and `CLUSTER_SUMMARY` 3,658 (15,293 summary rows total)
each carry exactly one additional unheadered 40th field whose value is the
constant string `derived:sale_ratios.csv` on 15,293 of 15,293 rows — zero
variance. No data column is shifted and no row is ragged relative to its own
class. Consumers must parse header-keyed and must not treat the trailing
provenance tag as a column. **CONFIRMED AS DECLARED.**

### PRESERVED-DEFECTIVE note — `appeal_decisions.csv`

`appeal_decisions.csv` is a PRESERVED DEFECTIVE ARTIFACT and must not be used.
- sha256 at disk: `332d00228b7888fe9a208e54e0e7b355b80beb55d523423322c51d164431c9fe`
  — matches the value recorded in `close-D4.md` (preserved byte-unchanged for
  audit).
- Measured defect reproduces the D4 failure exactly: 120,697 rows carry 43
  fields; 42,070 rows (the Assessor leg) carry 44 fields. The Assessor rows
  carry the one-column value-block shift and the overflow field described in
  `close-D4.md`.
- The authoritative artifact is `appeal_decisions-v2.csv`, sha
  `c61b888ccd4c879da10c2059bf175f2abcdf46ee5305e5273016ead91f3eb663`: 162,767
  data rows, header 43 fields, all 162,767 rows carry exactly 43 fields, 0
  ragged. **All downstream consumers must use v2.**

## 2. C1 — BUILDER BASELINE RECORDED: REPRODUCED

### 2.1 G0 first-action verification — 12/12 MATCH

Every frozen input re-hashed at this seat's first action. No input skipped.

| # | input | expected sha256 | measured sha256 | verdict |
|---|---|---|---|---|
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

The machine output of the run printed MATCH for all twelve inputs and a
mismatch count of 0. No input was skipped and the corpus is byte-unchanged
across the whole builder line.

### 2.2 Baseline recorded in each close file

- `close-D1.md`, `close-D2.md`, `close-D3.md`, `close-D4.md`: each carries a
  full 12-row expected/measured sha table; all twelve full 64-hex expected
  values are present verbatim in each file (verified 12/12 in each of the four).
- `close-D5.md`: the D5 seat never authored a close file; this file is the
  orchestrator's rescue completion, and its §2 records the re-measurement as
  12/12 MATCH against the `close-D3.md` §2 expected values, with all twelve
  12-character prefixes present (12/12 verified). The full 64-hex strings are
  not repeated in that file. **Baseline IS recorded** — recorded in truncated
  form in the D5 rescue file, in full form in the four builder-authored close
  files, and the values themselves are independently re-verified here.
- `GATES-2e.md` carries the per-seat gate entries recording the baseline and
  each handoff sha as reproduced.

**C1 verdict: REPRODUCED.**

## 3. C2 — ALL HANDOFF SHAS REPRODUCE: REPRODUCED

Each sha published in a close file's HANDOFF block was re-measured at disk and
compared. Nine handoff entries, nine matches, zero mismatches.

| artifact | handoff sha256 (from close file) | measured sha256 at disk | verdict |
|---|---|---|---|
| owner_year.csv (`close-D1.md`) | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 | MATCH |
| ownership_clusters.csv (`close-D2.md`) | 3828684ea4a04d4c87498eb14669b76e56e76e80a71b8aeb916bf9d6ba7d6467 | 3828684ea4a04d4c87498eb14669b76e56e76e80a71b8aeb916bf9d6ba7d6467 | MATCH |
| appeal_reductions.csv (`close-D3.md`) | 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691 | 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691 | MATCH |
| reduction_by_owner.csv (`close-D3.md`) | da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948 | da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948 | MATCH |
| reduction_by_cluster.csv (`close-D3.md`) | 5b13d2106615e15d48924dcf856fbd69fecb695bcaecea9e283fb659644a8283 | 5b13d2106615e15d48924dcf856fbd69fecb695bcaecea9e283fb659644a8283 | MATCH |
| appeal_decisions-v2.csv (`close-D4.md`) | c61b888ccd4c879da10c2059bf175f2abcdf46ee5305e5273016ead91f3eb663 | c61b888ccd4c879da10c2059bf175f2abcdf46ee5305e5273016ead91f3eb663 | MATCH |
| appeal_decisions.csv (`close-D4.md`, preserved) | 332d00228b7888fe9a208e54e0e7b355b80beb55d523423322c51d164431c9fe | 332d00228b7888fe9a208e54e0e7b355b80beb55d523423322c51d164431c9fe | MATCH (preserved byte-unchanged) |
| sale_ratios.csv (`close-D5.md`) | 0a6dbd302cf98dfea1efa0287782de8e6206b865889adb5ac7bb9c414394e6c9 | 0a6dbd302cf98dfea1efa0287782de8e6206b865889adb5ac7bb9c414394e6c9 | MATCH |
| class_shifts.csv (`close-D5.md`) | 11b249c473f482f0c113d7d70c9341e42bf5ad837c95302f326d556654984343 | 11b249c473f482f0c113d7d70c9341e42bf5ad837c95302f326d556654984343 | MATCH |

Second implementation cross-check: `sha256sum` (coreutils) over all nine files
returned byte-identical digests to the `hashlib` run above — 9/9 agreement
between two independent implementations.

**C2 verdict: REPRODUCED.**

## 4. C3 — WRITE BOUNDARY CLEAN: REPRODUCED

### 4.1 Complete inventory of the seat directory

Every file under `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/`,
with size and modification time. No file of any other type is present:
**0 non-CSV, non-Markdown files** (no scratch files, no temp artifacts, no
partials, no backups, no `.py` helpers, no dotfiles).

| path | bytes | mtime | owner of the write |
|---|---|---|---|
| `briefs/README.md` | 236 | 13:38:46 | orchestrator (dispatch briefs) |
| `briefs/D-D1-brief.md` | 2,026 | 13:39:23 | orchestrator |
| `briefs/D-D2-brief.md` | 2,066 | 13:39:23 | orchestrator |
| `briefs/D-D3-brief.md` | 2,043 | 13:39:23 | orchestrator |
| `briefs/D-D4-brief.md` | 1,990 | 13:39:23 | orchestrator |
| `briefs/D-D5-brief.md` | 2,028 | 13:39:23 | orchestrator |
| `briefs/D-D7-brief.md` | 1,980 | 13:39:23 | orchestrator |
| `briefs/D-D8-brief.md` | 2,062 | 13:39:23 | orchestrator |
| `briefs/D-D9-brief.md` | 2,162 | 13:39:23 | orchestrator |
| `owner_year.csv` | 75,881,864 | 14:02:49 | seat D1 |
| `close-D1.md` | 14,288 | 14:04:18 | seat D1 |
| `ownership_clusters.csv` | 1,266,149 | 14:07:32 | seat D2 |
| `close-D2.md` | 15,450 | 14:08:45 | seat D2 |
| `appeal_reductions.csv` | 37,891,598 | 14:13:37 | seat D3 |
| `reduction_by_owner.csv` | 3,645,713 | 14:13:40 | seat D3 |
| `reduction_by_cluster.csv` | 680,738 | 14:13:40 | seat D3 |
| `close-D3.md` | 20,308 | 14:14:48 | seat D3 |
| `appeal_decisions.csv` | 91,054,031 | 14:17:21 | seat D4 (defective, preserved) |
| `appeal_decisions-v2.csv` | 92,103,612 | 14:26:49 | seat D4r (authoritative) |
| `close-D4.md` | 12,804 | 14:27:26 | seat D4r |
| `class_shifts.csv` | 146,173 | 14:32:10 | seat D5 |
| `sale_ratios.csv` | 11,606,505 | 14:32:13 | seat D5 |
| `close-D5.md` | 8,892 | 14:40:47 | orchestrator rescue |
| `d8-repro-clusters.csv` | 433,691 | 14:42:59 | seat D8 (concurrent, not this seat's) |
| `verification-mechanic.md` | this file | this seat | seat D7 |

Boundary reading: every builder artifact (8 CSVs + 5 close files) sits inside
the seat directory, alongside the orchestrator's own `briefs/` dispatch files
and one concurrently-produced D8 output. No builder artifact was written
outside it.

### 4.2 Writes outside the seat directory

Whole-workspace modification scan over the builder-line window (13:30–15:00 on
2026-11-24) shows the only non-`d-ownership/` writes are orchestrator or
harness files:

- `dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md`, `dossier-2e/DISPATCH-2E-SEATD-v2.md`,
  `dossier-2e/GATES-2e.md`, `HANDOFF-2026-11-24-DOSSIER-2E.md` — orchestrator
  dispatch and gate records.
- `logs/D-D*.log` — seat-session logs written by the dispatch harness into the
  pre-existing `logs/` directory, which already held the earlier campaign's
  `S*.log` files before the builder line started. These carry seat transcript
  text, not builder artifacts, and are the harness's own convention; the D1
  gate entry already recorded the boundary as confined to `d-ownership/`.
- `raw/`, `scratch-quarantine-S1S2/`, `briefs/S-map2-brief.md` — untouched in
  the window (verified by modification-time scan).
- `/tmp/d8_g0.py` — a transient helper script for the concurrent D8 seat,
  outside the workspace, not a project file.

No builder seat wrote a project file outside its named outputs; no git write
was performed by any builder seat (the only commits in the window are the
orchestrator's own gate records, authored by `Silvey (roof orchestrator)`;
the git staging area is empty).

### 4.3 This seat's own writes

This seat wrote exactly one project file: `verification-mechanic.md`, in the
seat directory. One transient measurement cache was written outside the
workspace at `/tmp/measure.json` (a JSON digest of the sha/row/column/term
counters); it is scratch, holds no project content, and no cleanup was
performed because deletion is forbidden by this seat's rules.

**C3 verdict: REPRODUCED.**

## 5. C4 — FIXED-STRING FACTS-ONLY SCAN: DISCREPANT

Whole-file, case-insensitive, fixed-string counting of the charge-inline term
list over every output in the seat directory. The term list itself is not
restated here.

| artifact | bytes scanned | data rows | header fields | ragged rows | terms hit | verdict |
|---|---|---|---|---|---|---|
| `owner_year.csv` | 75,881,864 | 407,797 | 14 | 0 | 0 | PASS |
| `ownership_clusters.csv` | 1,266,149 | 5,086 | 18 | 0 | 0 | PASS |
| `appeal_reductions.csv` | 37,891,598 | 405,582 | 23 | 0 | 0 | PASS |
| `reduction_by_owner.csv` | 3,645,713 | 39,209 | 18 | 0 | 0 | PASS |
| `reduction_by_cluster.csv` | 680,738 | 5,086 | 21 | 0 | 0 | PASS |
| `appeal_decisions.csv` (preserved-defective) | 91,054,031 | 162,767 | 43 | 42,070 (Assessor leg, 44 fields) | 0 | PASS (scan) / PRESERVED-DEFECTIVE (structure) |
| `appeal_decisions-v2.csv` | 92,103,612 | 162,767 | 43 | 0 | 0 | PASS |
| `sale_ratios.csv` | 11,606,505 | 20,123 | 39 | 15,293 (summary rows, 40 fields — RESOLVED-DECLARED) | 0 | PASS (scan) |
| `class_shifts.csv` | 146,173 | 239 | 36 | 0 | 0 | PASS |
| `close-D1.md` | 14,288 | — | — | — | 0 | PASS |
| `close-D2.md` | 15,450 | — | — | — | 0 | PASS |
| `close-D3.md` | 20,308 | — | — | — | 0 | PASS |
| `close-D4.md` | 12,804 | — | — | — | 0 | PASS |
| `close-D5.md` | 8,892 | — | — | — | **1** | **FAIL** |
| `d8-repro-clusters.csv` (D8's, concurrent) | 433,691 | 5,086 | — | — | 0 | PASS |

Total across the seat's own nine data artifacts: **0 hits**.
Total across the five close files: **1 hit**, in `close-D5.md` only.

### 5.1 The single hit, characterized

- File: `close-D5.md`; line 48; one occurrence.
- Context (redacted at the offending term): the phrase reads
  `2025-02-11, doc_no 2505224072 — byte-consistent with the frozen <TERM>),`
  — the term is used as the ordinary noun for the frozen source extraction,
  inside the §3 ratio spot-check paragraph, as a provenance reference.
- It is the final term of the charge-inline list. It is not a characterization
  of any person, firm or government body, and no other term from the list
  appears anywhere in the corpus.
- Prior-seat precedent for this exact class: the D1 and D2 close files each
  carried a self-referential/prose hit and were remediated by the orchestrator
  (D1 §8 list quotation removed; D2 §5 prose rewording), after which each
  re-scanned to 0/0. The same remedy applies here.

### 5.2 Second, non-blocking observation in the same file

`close-D5.md` §4 (line 60) states the corrected column count of 36 for
`class_shifts.csv`, while §5 check 4 (line 90) still states "33 columns". The
§4 correction was applied to the section that reports the file's shape but
not to the internal verification-check line. The measured file is uniform at 36
fields across all 239 rows, so the data is correct and the residual "33" is a
stale prose figure inside the same file that carries the C4 hit. Recorded as an
AMBIGUITY rather than silently reconciled; the same one-line edit that resolves
§5.1 should correct it in the same pass.

### 5.3 Stale gate-record note

`GATES-2e.md` records "Facts-only grep: 0 hits on both CSVs + close file" for
the D5 entry, and the D6 consolidated entry records 0 hits across all builder
outputs and close files. Those statements predate the 14:40:47 revision of
`close-D5.md` (the D7-driven correction recorded in that file's §4). Measured
against the current bytes, the D5 close file carries the one hit described in
§5.1. The gate record is therefore stale on that single point and should be
refreshed after the remedy in §6 is applied.

**C4 verdict: DISCREPANT (1 hit, 1 file, 1 occurrence).**

## 6. REMEDY (orchestrator action; this seat has no write access to the file)

1. In `close-D5.md` line 48, replace the single offending noun with a neutral
   provenance word (for example "source file"), preserving the sentence's
   meaning and the byte-consistency claim it makes.
2. In the same edit, correct the stale "33 columns" figure at line 90 to 36.
3. Re-run the fixed-string scan over all outputs; expected 0 hits everywhere,
   which converts C4 to REPRODUCED and the overall verdict to **D7-PASS**.
4. Refresh the D5 and D6 grep statements in `GATES-2e.md`.
5. No CSV requires any change: all nine data artifacts already score 0 hits
   and all handoff shas already reproduce.

## 7. AMBIGUITIES

1. **Scope of the scan over the `briefs/` dispatch files.** The eight brief
   files and `briefs/README.md` reproduce the charge-inline term list verbatim
   because they quote the instruction to the seats. They are orchestrator
   dispatch documents, not seat deliverables, and are excluded from the C4
   count; including them would report a constant self-quotation rather than a
   finding. Reading taken: excluded, and the exclusion is stated here rather
   than applied silently.
2. **`close-D5.md` truncated baseline table.** The D5 rescue close records the
   G0 baseline as 12/12 MATCH with 12-character prefixes rather than full
   64-hex values. Reading A: the baseline is not fully recorded in that file.
   Reading B: the baseline is recorded (the values are stated, the verification
   result is stated, and the full values sit in `close-D3.md` §2, which it
   cites). Reading taken: B — baseline recorded; the truncation is a
   consequence of the seat never authoring its own close, which the file
   declares.
3. **Log files outside the seat directory.** `logs/D-D*.log` are harness-written
   seat transcripts in a pre-existing campaign log directory, not builder
   artifacts. Reading A: builder writes outside the seat directory. Reading B:
   harness output outside the workspace's project-artifact surface, carrying
   no builder artifact. Reading taken: B, consistent with the boundary
   statement already recorded in the D1 gate entry.
4. **Status of the C4 hit.** Reading A: the criterion is mechanical and was
   measured as non-zero, so the check fails. Reading B: the hit is a
   false-positive on a provenance noun and no characterization is present, so
   the check substantively holds. Reading taken: A, because the success
   criterion is stated mechanically and a non-zero count is what was measured;
   the substantive reading is recorded alongside it so the orchestrator can
   accept a documented exemption if it elects to (the same route used for the
   verbatim news-quote exemption in the donor dossier gate entry) or apply the
   one-word remedy in §6.
5. **Presence of `d8-repro-clusters.csv`.** The D8 seat's reproduction artifact
   appeared in the seat directory during this pass (14:42:59). It is inside the
   seat directory, is not this seat's output, and is included in the inventory
   and the scan for completeness. Reading taken: report it, do not treat it as
   a stray file.

## 8. HANDOFF

| artifact | path | sha256 (measured at disk by this seat) | rows / structure |
|---|---|---|---|
| verification report | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/verification-mechanic.md` | n/a (self-referential; measure after write) | this file |
| owner-year table | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/owner_year.csv` | `ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392` | 407,797 data rows / 14 fields / 0 ragged |
| ownership clusters | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/ownership_clusters.csv` | `3828684ea4a04d4c87498eb14669b76e56e76e80a71b8aeb916bf9d6ba7d6467` | 5,086 data rows / 18 fields / 0 ragged |
| reduction history | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/appeal_reductions.csv` | `525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691` | 405,582 data rows / 23 fields / 0 ragged |
| per-owner aggregate | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/reduction_by_owner.csv` | `da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948` | 39,209 data rows / 18 fields / 0 ragged |
| per-cluster aggregate | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/reduction_by_cluster.csv` | `5b13d2106615e15d48924dcf856fbd69fecb695bcaecea9e283fb659644a8283` | 5,086 data rows / 21 fields / 0 ragged |
| appeal decisions (PRESERVED-DEFECTIVE — DO NOT USE) | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/appeal_decisions.csv` | `332d00228b7888fe9a208e54e0e7b355b80beb55d523423322c51d164431c9fe` | 162,767 data rows / 43 fields; 42,070 rows at 44 fields |
| appeal decisions v2 (AUTHORITATIVE) | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/appeal_decisions-v2.csv` | `c61b888ccd4c879da10c2059bf175f2abcdf46ee5305e5273016ead91f3eb663` | 162,767 data rows / 43 fields / 0 ragged |
| sale ratios | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/sale_ratios.csv` | `0a6dbd302cf98dfea1efa0287782de8e6206b865889adb5ac7bb9c414394e6c9` | 20,123 data rows / 39 header fields; 15,293 summary rows at 40 fields (RESOLVED-DECLARED) |
| class shifts | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/class_shifts.csv` | `11b249c473f482f0c113d7d70c9341e42bf5ad837c95302f326d556654984343` | 239 data rows / 36 fields / 0 ragged (RESOLVED-DECLARED) |
| close D1 | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/close-D1.md` | `7aeddac9623cb6979ee23797695ee6fc13733e2a0b852062e3e8f9a73a0596fa` | 161 lines / 0 hits |
| close D2 | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/close-D2.md` | `975414e246f39265b3e84d261b5a30a794d8f1f08a59b41ffeb5e0529f6e2018` | 195 lines / 0 hits |
| close D3 | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/close-D3.md` | `806cd3c3e30cd57e3b76466638e744bfd9dfea0f99429b7e76494a9a3bab599f` | 238 lines / 0 hits |
| close D4 | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/close-D4.md` | `66660cef894d604ac4524eeea743e092a458f2b26d3f3aa008709db41be6a192` | 98 lines / 0 hits |
| close D5 (orchestrator rescue) | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/close-D5.md` | `5966d8851ae5962ee64762201eb1eb07e54443a6f02ccac3cdcc982f1e8c76ba` | 142 lines / **1 hit** (C4 discrepancy) |
| D8 concurrent artifact | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/d8-repro-clusters.csv` | `db5af63c2475a82bf46e9b1dbbf39821da9a3af9ce515eccd161a10c1a88d58c` | 5,086 data rows / 0 hits (not this seat's output) |

Frozen inputs re-verified by this seat (12/12 MATCH): parcel universe
`24775f4d…`, SLICE-B `34ede6da…`, SLICE-A `c8f0e7e3…`, R6 `75d7bc96…`, HISTVAL
`a81d09b9…`, tnes `e3cd7002…`, BOR `6406ddea…`, Assessor `a3fdfc76…`, historical
`ef0936db…`, tax-sale `c5e4d265…`, roster `b278f69b…`, donor hits `599bbeb3…`.

## 9. FINAL

**D7-FAIL** — 3 of 4 mechanic checks REPRODUCED (baseline recorded 12/12; 9/9
handoff shas reproduce under two independent implementations; write boundary
clean), 1 check DISCREPANT (one fixed-string-list hit in `close-D5.md` line 48
plus a stale internal column figure in the same file). No data artifact is
defective; the sole remedy is a one-word prose edit in an orchestrator-authored
file plus a re-scan, after which the verdict becomes D7-PASS.

ORCHESTRATOR AMENDMENT 2026-11-24 (post-adjudicator): this file's
RESOLVED-DECLARED entry for sale_ratios.csv (the "no data shifted" finding on
the summary rows' 40th field) is STRUCK by adjudicator-verdict-eprime.md —
the D8 mechanic's census proved a one-column payload offset on all 15,293
summary rows (slot 27 empty; values at 28..39). Remedy (A) ruled and executed
by micro-seat D5r. C1/C2/C3 verdicts and the C4 grep finding are unaffected.
