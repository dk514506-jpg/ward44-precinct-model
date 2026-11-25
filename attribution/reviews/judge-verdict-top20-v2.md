# JUDGE VERDICT — CHARGE-ATTR-TOP20-REDUCTIONS-v2 (light pass, incremental)

Judge: independent seat (non-deepseek family), per attribution/reviews/brief-judge-top20-v2.md.
Charge under review: attribution/CHARGE-ATTR-TOP20-REDUCTIONS-v2.md (134 lines, read in full).
Prior-gate context: attribution/analysis/top20-reductions/close-top20-reductions.md (112 lines, read in full).
Verdict vocabulary: DISPATCH-READY / DISPATCH-READY-WITH-AMENDMENTS / NOT-READY.
Spot-verify budget: 3 (declared below as SV1-SV3, one disk pass each; all other
author-precomputed facts trusted per brief line 12).
Status: charge is STAGED (commit a269415); this review gates DISPATCH. No v2
stage directory or outputs exist yet; A1-A7 are judged as SPECIFIED falsifiers,
not executed gates.

## SPOT-VERIFIES (declared plan, executed incrementally below)
- SV1: sha256 of both frozen inputs vs charge table (charge L37-L40).
- SV2: R0 screen reproduction on appeal_reductions.csv, exact printed
  predicate (charge L51-L58); readouts: total rows, R0 count, the R0 rows
  with full stage values, and whether any R0 row has blank certified AND
  blank board (edge-case probe of the "blanks read 0" rule).
- SV3: Clark attribution join — CLARK APTS LLC pin10-years from
  owner_year.csv joined to appeal_reductions.csv rows (all stages), the
  A2 derivation basis (charge L107-L111).

## SV1 — FROZEN-INPUT SHAS: PASS
sha256sum, run 2026-11-25:
- appeal_reductions.csv = 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691
  — MATCHES charge L39 pin.
- owner_year.csv = ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392
  — MATCHES charge L40 pin.
The STOP-on-mismatch precondition (charge L36) is satisfiable as written.

## SV2 — R0 SCREEN REPRODUCTION: DISCREPANCY (the headline finding)
Exact printed predicate (charge L51-L53: source != 'HISTVAL' AND
mailed_value_sum > 10 * max(certified_value_sum, board_value_sum), blanks
read 0), run over all of appeal_reductions.csv, 2026-11-25:
- TOTAL_ROWS: 405,582 — MATCHES author measurement (charge L43). Same file,
  same parse; the discrepancy below is predicate-vs-enumeration, not parse.
- Printed-predicate result: **54 file rows = 18 distinct pin10-years** (each
  pin10-year appears as 3 stage rows: MAILED/CERTIFIED/BOARD — file grain is
  pin10-year-source-stage, charge L43-L44 confirms). NOT 7.
- The author's 7 is exactly the subset of those 18 with
  max(certified_value_sum, board_value_sum) > 0: 1420104006/2023,
  1420104007/2023, 1420323068/2024, 1420401038/2026, 1421304011/2022,
  1428101031/2024, 1428113034/2024.
- The 11 pin10-years the printed predicate fires on but the author's 7
  omits ALL have certified_value_sum = '0' AND board_value_sum = '0'
  (literal zeros, not blanks): 1420406045/2025 (mailed 310,576) and
  1429211019/2023, 1429211020/2023, 1429211021/2023, 1429211022/2023,
  1429211023/2023, 1429211024/2023, 1429211025/2023, 1429211037/2023,
  1429211041/2022, 1429211042/2022 (mailed 26,708–67,958; a contiguous
  condo run in the 1429211 block). Their CERTIFIED-stage reduction_dollars
  equal the full mailed value — i.e., mailed-to-zero reductions, a
  substantively DIFFERENT class from the mailed-spike artifact (no
  post-review anchor exists at all; a 100% reduction to zero reads as an
  exemption/reclassification event, not an erroneous mailed value).
- Both named Clark rows reproduce exactly: 1420104007/2023 source R6,
  mailed 141,370,479 / certified 286,693 / board 88,175 (charge L22-L23);
  1420104006/2023 mailed 102,371,809 (charge L24). ✓
- Blank-edge probe: 0 non-HISTVAL rows have blank cert AND blank board
  with mailed > 0 — the "blanks read 0" clause is empirically inert on
  this file; the live ambiguity is literal zeros, which the clause does
  not address.
CONSEQUENCE: a seat implementing the PRINTED rule faithfully gets 18
pin10-years (54 file rows), fails A1 ("count differs", charge L104-L105)
and the "close must reproduce 7" requirement (charge L58) — or is pushed
toward fudging results to match the precomputed 7. The printed rule and
the enumeration must be reconciled before dispatch.

## SV3 — CLARK ATTRIBUTION JOIN (A2 BASIS): CLAIM FALSE, DERIVATION RECOVERABLE
owner_year.csv, owner_name = 'CLARK APTS LLC' (exact): 24 pin10-years, 2
distinct pins (1420104006, 1420104007), continuous 2015-2026. No near-name
variant is the subject string (top CLARK-containing strings are unrelated
entities, e.g. NORTH CLARK STREET LLC ×116).
appeal_reductions.csv rows on those 24 pin10-years — CERTIFIED-stage rows
with nonzero reduction_dollars: FIVE, not two:
- 1420104007 2016 HISTVAL CERTIFIED: 2,868
- 1420104006 2022 R6 CERTIFIED: 363,665 (mailed 422,294 vs cert 58,629 = 7.20x — BELOW the 10x screen)
- 1420104007 2022 R6 CERTIFIED: 353,685 (mailed 434,534 vs cert 80,849 = 5.37x — BELOW the 10x screen)
- 1420104006 2023 R6 CERTIFIED: 102,164,121 (artifact row, R0-fires)
- 1420104007 2023 R6 CERTIFIED: 141,083,786 (artifact row, R0-fires)
- 2019 $8,310: confirmed BOARD-stage on pin 1420104007 (BOARD row
  reduction 8,310; same pin10-year CERTIFIED row = 0) — A2's board-leg
  sub-claim (charge L109-L110) VERIFIED ✓.
DERIVATION: Clark sanitized certified-stage sum = 2,868 + 363,665 + 353,685
= **720,218**, NOT 0. artifact_rows_excluded = 2 ✓ (both 2023 pin10-years
are Clark-owned). Cross-check that closes the loop: 720,218 + (102,164,121
+ 141,083,786 = 243,247,907) = 243,968,125 = v1's #1 value EXACTLY
(close-top20-reductions.md L58/L66) — v1's aggregate reconciles to the
cent; its #1 was 99.7% artifact, 0.3% legitimate reduction.
CONSEQUENCE: A2's claim text (charge L107 "sanitized certified-stage sum
is 0") is FALSE against the frozen tables, and R6's printed expectation
"(expect CLARK APTS LLC here" as a full drop-out, charge L77-L78) is also
false — Clark keeps 720,218 and exits the top-20 by RANK (720,218 < v1
#20 = 7,549,924, close L85), not by zeroing out.

## L1 MECHANICALITY
- Is R0 executable with zero judgment calls? NO, as printed. The printed
  predicate (charge L51-L53) is deterministic but disagrees with the
  charge's own enumeration (SV2: 18 pin10-years vs the required 7); the
  missing anchor-present condition is a judgment the author made in the
  script and did not print. A mechanical executor cannot reproduce 7 from
  the printed text. Fixed by Amendment 1 below, after which R0 IS
  zero-judgment (the anchor clause is a stated numeric test, not a call).
- Does EXCLUDE-AND-CARRY avoid inventing data? YES. R1 (charge L59-L65)
  excludes from sums, counts `artifact_rows_excluded` per owner, and
  carries observed (mailed, certified, board) into the register — no
  imputation, no re-valuation, no silent drops. R8 is note-only (charge
  L83-L89). With Amendment 1 the carried register is the author's own 7.
- R2-R5 inherit v1's gate-proven mechanics verbatim (charge L66-L74;
  close L11-L17, L41-L47).
- Grain wording defect (minor): "exactly 7 pin10-year rows" (charge L27,
  L58, L94) conflates grain — at file grain the register holds 7
  pin10-years = 21 stage-rows. A1's falsifier should name the grain.

## L2 ACCEPTANCE
- A1: workable AFTER Amendment 1 (SV2 is literally this falsifier firing
  against the current text — the spec fails its own acceptance today).
- A2: claim FALSE (SV3: 720,218 ≠ 0). The falsifier as written ("any
  nonzero ... sum without a printed derivation", charge L111) is
  evadable — a seat could print any derivation and pass. Amendment 2
  replaces the claim with the derived 720,218 + basis and a hard
  mismatch falsifier.
- A3: workable (independent max-of-sanitized-sums recompute at gate).
- A4: workable (byte-match vs frozen inputs; method proven in the v1
  gate incl. its parse-pitfall note, close L34-L37).
- A5: workable (union of v1-close tables + v2 CSV is enumerable).
- A6: workable (14-term list inlined at charge L118-L121; grep-able).
- A7: workable (marker + declared cap-kill rescue carve-out, charge
  L122-L123; precedent: v1 close L1-L9, rescue passed all gates).

## L3 BOUNDARY
- Non-goals wall off the adjacent contested areas: no behavior-line
  re-run (R8 note-only), no raw-source retrieval, no board-leg
  reconvention (BOARD_ABSENT deferred as a separate ruled change), no
  cluster expansion (charge L125-L129). Adequate.
- R6 keeps excluded owners visible (counted, not hidden, charge L75-L79)
  — the MECHANISM is right; its printed Clark example is wrong
  (Amendment 2). Post-amendment R6 stays neutral: derive drop-outs, don't
  assume them.
- Ruling context respected: amendments touch the input-screen mechanics
  and acceptance text only — the certified-stage referent (charge
  L131-L133) and v1-retained provenance are untouched.

## L4 EXECUTABILITY
- 14 turns for 7 artifacts (4 CSVs + delta + defect note + close, charge
  L91-L101): tight. Base rate concern is real — the v1 seat cap-hit at 12
  on a smaller deliverable set (close L3-L6). Mitigations already in the
  charge: compute-only GOAT lane with frozen inputs and printed rules,
  stub-first checkpoint cadence (charge L97-L98), and the A7 rescue
  carve-out (charge L122-L123) whose v1 precedent passed every gate.
- RULING: accept cap 14 as staged. Cap-kill risk is priced in by the
  declared rescue path; raising the cap on a light pass adds latency
  without changing the outcome distribution.

## AMENDMENTS (blocking; apply before dispatch)
1. R0 ANCHOR CLAUSE — ARTIFACT-EXCLUDED iff `source != 'HISTVAL'` AND
   `max(certified_value_sum, board_value_sum) > 0` AND
   `mailed_value_sum > 10 * max(certified_value_sum, board_value_sum)`
   (blanks read 0). Reproduces exactly the author's 7 (SV2). Printed
   rationale: the screen targets mailed values 10x above EXISTING
   post-review anchors; zero-anchor pin10-years (certified = board = 0 —
   e.g. the 1429211-block condo run and 1420406045/2025) are
   mailed-to-zero outcomes, a different class, and remain IN the sums.
   State register/A1 grain: 7 pin10-years = 21 file rows.
2. A2/R6 CLARK CORRECTION — sanitized certified-stage sum = 720,218
   (2,868 2016-HISTVAL pin 1420104007 + 363,665 2022 pin 1420104006 +
   353,685 2022 pin 1420104007), artifact_rows_excluded = 2; Clark does
   NOT drop out of the universe — it leaves the top-20 by rank, recorded
   in R7's delta with reason. R6's drop-out expectation becomes neutral
   (derive; do not name an expected owner). Falsifier for A2: recomputed
   sum != 720,218 or any component row unverifiable at disk.
   Cross-check to print in the close: 720,218 + 243,247,907 =
   243,968,125 (v1 #1, exact).

## VERDICT: DISPATCH-READY-WITH-AMENDMENTS
The frozen inputs verify exactly (SV1), the exclusion-and-carry
mechanics, acceptance machinery, boundary walls, and rescue path are
sound, and both defects are surgical text amendments — but the charge as
staged cannot pass its own A1 with a faithful implementation (SV2) and
asserts a false A2 value (SV3). Do NOT dispatch the current text; stage
the two amendments (no frozen input, path, or deliverable changes) and
dispatch the amended charge.

JUDGE VERDICT COMPLETE
