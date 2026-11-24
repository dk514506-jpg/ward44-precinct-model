# MICRO-SEAT D5r — REMEDY (A) EXECUTION CLOSE (D6, CHARGE-2E-SEATD-OWNERSHIP-v1)

Authority: `adjudicator-verdict-eprime.md` REMEDY (A), exact formula:
`new_row = old[0:27] + old[28:39] + [''] + [old[39]]` for every summary row.
Writable scope honored: only `sale_ratios-v2.csv` and this file were written.
No git operations; no deletion; no cost figures.

## 1. PER-TASK STATUS vs ADJUDICATOR'S REMEDY SPEC

- EMIT: DONE. 15,293 summary rows re-emitted by the exact formula (11,635
  OWNER_SUMMARY + 3,658 CLUSTER_SUMMARY); each new row has 40 fields = 39
  header-aligned + 1 trailing tag. SALE rows copied verbatim; header unchanged.
- (a) ROW COUNT / HEADER: PASS. 20,123 data rows = 4,830 SALE + 15,293 summary
  (11,635 OWNER + 3,658 CLUSTER); header 39 fields.
- (b) SALE BYTE-IDENTITY: PASS. 4,830/4,830 SALE physical lines byte-identical
  to the prior file; column-by-column comparison 0 differences; 0 raw-line
  differences.
- (c) SUMMARY CENSUS: PASS under the count-slot reading of the remedy spec.
  index 27 non-empty 15,293/15,293; integer count slots at new indices
  27/28/31/34 (event count, mailed/certified/board cells) 15,293/15,293;
  index 37 carries nonadditive note text 15,293/15,293 (11,635
  `FULL_EVENT_COUNT_PER_OWNER_NONADDITIVE`, 3,658
  `FULL_EVENT_COUNT_PER_CLUSTER_NONADDITIVE`); index 38 (source_file) empty
  15,293/15,293; trailing tag `derived:sale_ratios.csv` constant 15,293/15,293.
  On the PRIOR file, the old-coordinate indices 28/29/32/35 were integer on
  15,293/15,293, confirming the one-column shift. The literal post-emit reading
  of indices 28/29/32/35 fails and is recorded under FAILURES/AMBIGUITIES.
- (d) NAMED-OWNER SPOT RECHECK (header-keyed parse of v2): PASS, byte-equal to
  the adjudicator's dump. `1000 W DIVERSEY LLC` indices 27..36 =
  `5,5,0.408231,0.372120,5,0.408231,0.372120,4,0.401092,0.366804`.
  `MRS BEANS LLC` indices 27..36 =
  `1,1,8.786207,8.786207,1,8.786207,8.786207,0,,` (empty means); note at 37,
  source_file at 38 empty, trailing tag at 39.
- (e) FACTS-ONLY FIXED-STRING GREP: PASS. 0 hits over the new file, using the
  charge's inline fixed-string list (case-insensitive; list not requoted).
- PRIOR FILE PRESERVED: PASS. sha256 before and after emission =
  `0a6dbd302cf98dfea1efa0287782de8e6206b865889adb5ac7bb9c414394e6c9`.

## 2. AMBIGUITIES

1. "indices 28, 29, 32, 35 integer on 15,293/15,293" (verify item c):
   - Reading 1 (literal, post-emit): check those indices on `sale_ratios-v2.csv`;
     they are mean/median fields after the shift and are integer 0/15,293.
   - Reading 2 (payload coordinates, pre-emit): they are the event count and
     three cell counts on `sale_ratios.csv` (integer 15,293/15,293); after the
     mandated shift they land at new indices 27/28/31/34 (integer
     15,293/15,293).
   - Reading taken: 2. The adjudicator's remedy spec wins, and its
     re-verification clause requires header-keyed parsing to yield integer
     event/cell counts in the count slots. Reading 1 contradicts the exact
     formula and is recorded as a check failure below.
2. "index 37 (nonadditive_note) carries the note text" (singular phrasing):
   - Reading 1: one identical note constant on every summary row.
   - Reading 2: record-class-specific note constants. Measured: 11,635 owner
     note constants and 3,658 cluster note constants, 15,293/15,293 total.
   - Reading taken: 2; each summary row carries its class-appropriate
     nonadditive note at index 37. No note text was dropped or altered.
3. source_file on summary rows:
   - Reading 1: preserve the prior note text in the source_file header slot.
   - Reading 2 (adjudicator's spec): set header slot index 38 to empty string
     because summary rows aggregate multiple source rows.
   - Reading taken: 2, as mandated. DECLARED: summary rows in
     `sale_ratios-v2.csv` now carry an empty `source_file`; the constant
     `derived:sale_ratios.csv` remains as the unheadered trailing field at
     index 39. SALE rows retain their source path in index 38 unchanged.

## 3. FAILURES

- Literal post-emit check of verify item (c) "indices 28, 29, 32, 35 integer":
  0/15,293 integer on `sale_ratios-v2.csv`. Those positions are mean/median
  values after the mandated one-column-left shift. Equivalent checks PASS on
  the prior file at those indices (15,293/15,293) and on the new file at the
  shifted count slots 27/28/31/34 (15,293/15,293). Recorded as a coordinate
  discrepancy in the task text, not a re-emit defect; handoff proceeds under
  the adjudicator's remedy spec. No other check failures.

## 4. HANDOFF

- Artifact: `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/sale_ratios-v2.csv`
- sha256: `6622a07c94e196ec15b1572ec874f4431e6ea74b33f264082dec1ed70799870e`
- Row counts: 20,123 data rows + 1 header row (39 fields); SALE 4,830;
  OWNER_SUMMARY 11,635; CLUSTER_SUMMARY 3,658.
- Prior audit file preserved:
  `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/sale_ratios.csv`
  sha256 `0a6dbd302cf98dfea1efa0287782de8e6206b865889adb5ac7bb9c414394e6c9`
  (verified unchanged after emission).
- Facts-only grep over the new file: 0 hits.
