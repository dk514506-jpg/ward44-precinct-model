# FOLD — team panel over CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1

Date: 2026-11-27. Bodies: TA3 architect (deepseek-v4.1-flash, cmd/GOAT),
TE3 engineer (glm-5.3-flash, pairwise second, opencode/OpenRouter —
GOAT out of credits, principal-directed lane switch), TJ3 judge
(muse-spark-1.3-contributor, independent; run 1 died on the GOAT credit
wall, run 2 on OpenRouter). Charges byte-unchanged by all bodies.

## Verdicts (all three: SOUND-WITH-AMENDMENTS, NOT DISPATCHABLE as written)
- TA3: 13 amendments (TA3-1/TA3-2 BLOCKING; TA3-3/TA3-4 BLOCKING).
- TE3: full concurrence + 1 DISSENT-with-correction (TA3-6 evidence) +
  7 own amendments (TE3-1..7), two measured facts TA3 lacked.
- TJ3: 9 amendments (A1/A2/C1 BLOCKING).

## Convergent findings (all disk-verified; merged into the applied set)
- F1 (3/3 BLOCKING): the sponsor filter predicate is unnamed, the two
  on-disk templates diverge 2.8x (130 vs 367), the name form is wrong
  (e7-persons displayName 'Tunney, Thomas ' trailing space returns 0
  rows; list surface is 'Tunney, Thomas'), and startswith/contains are
  measured-rejected HTTP 400. APPLIED: filter of record pinned verbatim
  (sponsors/any(s: s/sponsorName eq ...)), dual-route with the
  filing-sponsor variant measured and reported, FILTER column on the
  index (TA3-1/9, TE3-1).
- F2 (3/3 BLOCKING): the <=60 budget was self-adjusting/decorative AND
  undecidable — Lawson alone is 367 rows. APPLIED: FIXED cap, planned-
  vs-actual table, SPLIT-leg stop rule if the decomposition exceeds 60
  (TA3-2), with the detail-trigger population keyed on FA-NULL
  (98/367 measured, 11 of them status-enacted — TA3's "null exactly
  when pending" gloss is false at disk; TE3-2), anchor falsifier pins
  the EMPTY:FA-NULL-LIST-SIDE lawful form (TE3-2/C-TE3-2).
- F3 (3/3 BLOCKING): EFFICIENCY LAW 1's diff base is a DISJOINT corpus
  (318/318 redevelopment-agreement records; 0 overlap with either
  sponsor's universe) — the diff saves 0 fetches and net-new = 100% is
  the expected correct result, not a defect. APPLIED restated (TA3-3,
  TE3-7 lawful-empty details dir).
- F4 (3/3 BLOCKING): list-carried field truth inverted —
  finalActionDate IS list-side (populated 270/367; null 98, including
  11 enacted rows); sponsors[]/actions[] empty 367/367; the detail
  trigger is FA-null-keyed, never status-keyed. APPLIED (TA3-4,
  TE3-2, B-TE3-1, C-TE3-3).
- F5 (2/3): dedup must key on MATTER-KEY = legacyRecordNumber-else-
  recordNumber (re-filed matters measured 2/8 = 25% recordNumber
  inflation; both rows kept, superseded marked REFIL-OF); fileYear is
  the ELMS ingestion year — windowing always on introductionDate
  (TA3-5, TA3-12).
- F6 (2/3): ZONING-RELATED classifier precedence corrected per TE3-3's
  dissent-with-correction (matterCategory structured first — '| Title
  17' on exactly 2/367 — then the Title-17/Chapter-17-/Section-17
  title limb that classifies the three plain-category amendments
  TA3's fallback missed).
- F7 (2/3): zero-GUID identity class = 7 rows (exactly reconciling
  137-vs-130 name/id divergence; phantom-gap hazard named);
  NULL-FILING-ID flag; carried verbatim, never coerced (TA3-11,
  TE3-4, C-TE3-1).
- F8 (2/3): filingOffice is a free-text filing-office string (Mayor x68,
  Traffic x20, Clerk x1, ward codes on third-party matters), NEVER a
  ward filter (TA3-13, TE3-5(b)).
- F9 (2/3): paging parameter is top=/skip= — $limit is an unprobed
  name (TE3-6).
- F10 (2/3): no-citywide/instrument/scope hardening — TIF+landmark out,
  PINS-by-reference pinned with STOP-on-mismatch (TA3-7, TA3-13,
  TA3-14), container invariant = file count 318 + per_file map (the
  aggregate dir sha recipe is not reproducible; per-file 318/318
  re-verified MATCH by BOTH bodies) (TA3-7).

## Dissent adjudication
TE3's single dissent (TA3-6 evidence figures) — UPHELD: TE3 measured
'AMENDMENT OF MUNICIPAL CODE' rows carry plain category on both
surfaces and TA3's own fallback regex misses them; TE3-3's corrected
classifier adopted.

## Fold verdict
Z3 NOT DISPATCHABLE as written; SOUND-WITH-AMENDMENTS after repair.
All items are text repairs; no route change. Amended charge authored
this commit; re-pinned; dispatchable on principal order.

## Admissions of record
- The orchestrator authored the EFFICIENCY LAW on assumption, not
  measurement — both load-bearing claims (diff savings, list-field
  map) were inverted at disk. Estate rule reinforced: efficiency
  claims are measured claims, gated like any other.
- The panel ran across TWO lanes (cmd/GOAT for TA3 until the credit
  wall; opencode/OpenRouter for TE3/TJ3 by principal-directed switch)
  — lane lines in every verdict record the true lane.

## Cost (measured)
TA3 cmd/GOAT ledger; TE3 + TJ3-r2 on OpenRouter via the opencode
session DB (session-level sums; r1 died on credits, $0). Panel ≈
$0.20-0.30 class.
