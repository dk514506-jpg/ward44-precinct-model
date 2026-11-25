---
charge_id: CHARGE-ATTR-TOP20-REDUCTIONS-v2
supersedes: CHARGE-ATTR-TOP20-REDUCTIONS-v1 (gated PASS at commit 275a751
  lineage; v2 exists because the v1 gate itself surfaced a SOURCE-data
  defect class — see DEFECT BASIS below. v1 and its close are retained as
  provenance.)
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal), chat 2026-11-25 "Stage the top 20 correction"
addressee: one micro-seat, compute-only (cmd -p --yolo --tools-all, GOAT lane)
status: STAGED — dispatch awaits the principal's explicit order naming this
  launch.
stage: /home/greenknight/ward44-model/attribution/analysis/top20-reductions-v2/
model: deepseek/deepseek-v4.1-flash
cap: 14 turns
scope: ATTR-TOP20

## DEFECT BASIS (why v1's ranking is superseded — verified at disk 2026-11-25)
The v1 primary ranking ran on reduction_by_owner.csv, whose
`reduction_mailed_to_certified_dollars` inherits the Assessor's erroneous
2023 mailed values. Verified in appeal_reductions.csv: pin 1420104007
2023 mailed 141,370,479 vs certified 286,693 / board 88,175 (Assessor
appeal case 23-73-922300, reason 3A "factual change in your property
records"); pin 1420104006 2023 mailed 102,371,809. v1's #1 entry
(CLARK APTS LLC, $243,968,125) is an artifact of these two source rows.
The artifact class is ENUMERATED: exactly 7 pin10-year rows in
appeal_reductions.csv satisfy the printed screen R0 below.

## PRIMARY OBJECTIVE
Re-issue the top-20 certified-stage reduction ranking over a mechanically
sanitized reduction series: pin10-years whose mailed value fails the
artifact screen are EXCLUDED from owner sums and CARRIED as flagged rows —
never silently dropped, never re-valued by invention. Produce the v1→v2
delta record and the behavior-line defect note.

## FROZEN INPUTS (verify sha FIRST ACTION; mismatch = STOP, report NOT-DONE)
| input | path | sha256 |
|---|---|---|
| per-pin-year reductions | dossier-2e/dossier-work/d-ownership/appeal_reductions.csv | 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691 |
| owner attribution | dossier-2e/dossier-work/d-ownership/owner_year.csv | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 |
| v1 close (delta reference) | attribution/analysis/top20-reductions/close-top20-reductions.md | (read-only; no sha pin needed — compare to its recorded tables) |

Author-measured at disk 2026-11-25: appeal_reductions.csv = 405,582 rows;
per-pin10-year-source-stage grain; literal headers include `pin10`, `year`,
`source`, `stage`, `mailed_value_sum`, `certified_value_sum`,
`board_value_sum`, `reduction_dollars`, `reduction_events`. owner_year.csv
= 407,797 rows, headers include `pin10`, `year`, `owner_name`,
`owner_name_status`.

## METHOD (printed mechanical rules — no judgment calls)
- R0 ARTIFACT SCREEN (the only new rule): a pin10-year row with `source`
  != 'HISTVAL' is ARTIFACT-EXCLUDED if
  `mailed_value_sum > 10 * max(certified_value_sum, board_value_sum)`
  (numeric; blanks read 0). Rationale printed in the close: a mailed value
  10x above BOTH certified and board cannot be a live valuation dispute —
  certified/board are post-review numbers; the Assessor's own 3A reason
  code ("factual change in property records") is the record's name for
  this class. Enumerated at authoring: 7 rows (close must reproduce 7).
- R1 SANITIZED OWNER SUMS: attribute each pin10-year's
  `reduction_dollars` (CERTIFIED stage rows) to each non-blank owner
  string on that pin10-year per owner_year.csv (D3 §6 convention). Exclude
  ARTIFACT-EXCLUDED pin10-years from sums; count them per owner as
  `artifact_rows_excluded` and carry their (mailed, certified, board)
  values in the artifact register — never dropped silently, never
  re-valued.
- R2 RANK: sum sanitized reductions per owner string DESC; ties by
  owner_name ASC; take rows 1-20. Secondary columns (pin10_count,
  reduction_events_total, first_year, last_year) recomputed over the same
  sanitized basis and labeled as such.
- R3 CLUSTER FLAG + R4 COLLAPSED VIEW: identical rules to v1
  (five-column byte-identity on {pin10_count, pin10_year_count,
  mailed_value_sum, reduction_mailed_to_certified_dollars,
  reduction_events_total} of the SANITIZED sums; lexicographic collapse).
- R5 STREET-PATTERN NOTE: identical to v1 (flag-only).
- R6 UNIVERSE: all 39,209 owner strings of reduction_by_owner.csv remain
  the universe frame; owners whose ENTIRE reduction came from
  artifact-excluded rows drop out with `artifact_rows_excluded` >= 1 and
  sanitized sum 0 — counted, not hidden (AMENDMENT-1: the earlier
  "expect CLARK APTS LLC" expectation was falsified; Clark's sanitized
  sum is 720,218 and exits by rank, per A2).
- R7 DELTA RECORD: v1 rank/owner/value vs v2 for every owner appearing in
  either top-20; each moved row states WHY (artifact exclusion of named
  pin10-years).
- R8 BEHAVIOR-LINE DEFECT NOTE: one file
  `defect-note-behavior-line.md` — defect class (Assessor mailed-value
  errors inherit into mailed-minus-certified aggregates), blast radius
  (enumerated 7 pin10-years + the owner strings on them), falsifier
  (re-run R0 reproduces 7), and the recommendation that the behavior
  line's certified-stage convention carry an R0 screen in its next
  amendment. No re-run of the behavior line in this charge.

## DELIVERABLES (stage directory)
1. top20_certified_stage_by_owner_v2.csv (R1-R3, R5 columns + artifact flag)
2. top20_cluster_collapsed_v2.csv (R4)
3. artifact-register.csv (the 7 rows, full stage values + owner attribution)
4. delta-v1-to-v2.md (R7)
5. defect-note-behavior-line.md (R8)
6. close-top20-reductions-v2.md — checkpoint cadence (stub first, append
   per deliverable), shas of inputs re-verified, method echoed verbatim,
   DECLARED-CONSTRAINTS block (certified-stage convention, non-additivity,
   1999-2026 coverage, UNATTRIBUTED absent by construction, R0 screen
   stated as the correction of a SOURCE defect with v1 retained).

## ACCEPTANCE (each with falsifier)
- A1: R0 reproduces exactly 7 ARTIFACT-EXCLUDED rows, one of which is
  pin10 1420104007 year 2023; falsifier — count differs or a named row
  missing.
- A2: CLARK APTS LLC's sanitized certified-stage sum is 720,218
  (judge-corrected; author-verified at disk: 2016 HISTVAL 2,868 + 2022
  363,665 + 2022 353,685 — the 2022 corrections pass R0 at 5.4x/7.2x, and
  720,218 + 243,247,907 (the two excluded artifact rows) reconciles
  exactly to v1's 243,968,125); falsifier — recomputed sanitized sum
  differs from 720,218 or the reconciliation fails.
- A3: v2 #1 row's value equals the max of the sanitized owner sums,
  independently recomputed at the gate; falsifier — mismatch.
- A4: every secondary column byte-matches a recomputation from the frozen
  inputs under R1-R2; falsifier — any divergent cell.
- A5: delta record covers every owner in either top-20; falsifier — an
  owner present in v1 or v2 absent from delta-v1-to-v2.md.
- A6: facts-only grep (charge-inline list: gentrif, corrupt, pay-to-play,
  kickback, upscale, displac, speculat, patronage, shady, scheme, "tied
  to", "linked to", "bought the") = zero hits across all deliverables;
  falsifier — any hit.
- A7: close marker "TOP20-V2 COMPLETE" last line; falsifier — absent
  (cap-killed seat: orchestrator completes as LABELED RESCUE).

AMENDMENT RECORD: AMENDMENT-1 (2026-11-25, judge glm-5.3-flash verdict
DISPATCH-READY-WITH-AMENDMENTS, verdict at
attribution/reviews/judge-verdict-top20-v2.md): A2/R6 corrected — the
charge's original claim that Clark's sanitized sum would be 0 was
FALSIFIED at disk (the 2022 corrections pass the 10x screen); Clark exits
the top-20 BY RANK (sanitized 720,218), not by zeroing. R6's "expect
CLARK APTS LLC here" drop-out expectation is struck; R6 now reads: owners
whose ENTIRE reduction came from artifact-excluded rows drop out with
artifact_rows_excluded >= 1 and sanitized sum 0 — count, not hide.

## NON-GOALS
- No re-run of the behavior line's full pipeline (R8 is a note, not a
  remediation), no raw-source retrieval, no board-leg re-convention of the
  whole table (board columns carry BOARD_ABSENT years — a separate ruled
  change), no owner-cluster expansion beyond v1's rules.

## RULING CONTEXT (do not reopen)
- Certified-stage remains the ranking referent (principal-approved v1);
  v2 corrects its INPUT, not its convention.
- Mirror rule and staging law as in v1.
