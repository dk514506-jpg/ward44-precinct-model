JUDGE REVIEW BRIEF — CHARGE-ATTR-TOP20-REDUCTIONS-v2 (light pass, compute-only re-issue)

You are an independent judge (different model family than the deepseek seat).
Verdict vocabulary: DISPATCH-READY / DISPATCH-READY-WITH-AMENDMENTS / NOT-READY.

CHARGE: attribution/CHARGE-ATTR-TOP20-REDUCTIONS-v2.md (read first; self-contained,
includes DEFECT BASIS). Prior context: v1 of this charge was judge-reviewed and
gated (attribution/analysis/top20-reductions/close-top20-reductions.md); v2
changes exactly one thing — the R0 artifact screen — plus the recompute from the
per-pin-year table.

AUTHOR-PRECOMPUTED FACTS (max 3 spot-verifies, then trust):
- appeal_reductions.csv sha 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691,
  405,582 rows, per-pin10-year-source-stage grain. R0 screen (mailed > 10x
  max(certified, board), source != HISTVAL) yields EXACTLY 7 rows (author-run
  2026-11-25), including pin10 1420104007 year 2023 (mailed 141,370,479 /
  certified 286,693 / board 88,175) and 1420104006 2023 (102,371,809).
- owner_year.csv sha ba217009..., 407,797 rows, pin10+year+owner_name keys.
- v1 outcome: CLARK APTS LLC #1 at 243,968,125 — an artifact of the two Clark
  2023 rows; its 2019 $8,310 decrease is BOARD-stage, not certified.

LENSES (incremental verdict file, append per lens; cap-killed judges leave
completed lenses at disk):
- L1 MECHANICALITY: is R0 executable with zero judgment calls? Does the
  EXCLUDE-AND-CARRY rule (never re-value) avoid inventing data?
- L2 ACCEPTANCE: A1-A7 falsifiers workable? Is A2 (Clark sanitized sum = 0)
  correctly derived from the frozen tables?
- L3 BOUNDARY: non-goals wall off a full behavior-line re-run and board-leg
  reconvention? Universe rule R6 keeps excluded owners visible?
- L4 EXECUTABILITY: 14 turns realistic for 4 CSVs + delta + defect note + close?

RULES: max 3 disk spot-verifies; every claim carries path+line or measurement;
last line "JUDGE VERDICT COMPLETE".

VERDICT FILE (write-first, absolute path):
/home/greenknight/ward44-model/attribution/reviews/judge-verdict-top20-v2.md
