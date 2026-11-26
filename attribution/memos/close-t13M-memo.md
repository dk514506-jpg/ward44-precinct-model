# SEAT T13-M (memo author) — CLOSE

Status: COMPLETE (skeleton written first; sections appended; marker last).

## Charge and pins

- Charge: `attribution/CHARGE-ATTR-T13M-MEMO-v1.md`, sha256 `7adc8b8dc41a7abca5e36e7f5e120c0e30e14265413c40522a05e9b669969c15`; sha16 pin `7adc8b8dc41a7abc` verified by `sha256sum` as the FIRST ACTION — match.
- Frozen input 1 `attribution/analysis/t13f-fold/t13f-precinct-year-demolition-union.csv` sha256 `33ec284efc56edada5d7589c2070c9a99d23554827429811781991616d0ca385` — match (525 data rows).
- Frozen input 2 `attribution/analysis/t13f-fold/t13f-e19-contrast.csv` sha256 `2bc2f329fe931bc3d422fb2843a74b6f21fee13da5a04d077d81aa7cd5393520` — match (308 data rows).
- Reference inputs read as-is (not re-fetched, not recomputed): `t13r-match-census-wrecking-tokenless.csv`, `t13r-match-census-keyword-slice.csv`, `owner-donor-bridge/e20-match-census.csv`, `condition-transitions/e19-transition-event-timing.csv`, `clark3839/dossier-clark3839.md`, and the T13F close for join definitions. Parent artifacts byte-unchanged (`git status` clean on `attribution/analysis/t13f-fold/` and `t13r-pin-placement/`).

## Lane and billing

Lane/billing (verbatim from brief): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## Meter

- `T1 turns=31/70 proj=34` at close-authoring snapshot (assistant-message count read from the persisted session ledger; 70 is the charge's author-seat cap). Peak projection 34 < 70; no breach, no forced write-first cutoff, no scope expansion.

## Deliverable

- `attribution/memos/MEMO-T13M-demolition-readout.md` (97 lines, ≤ ~2 pages, decision-oriented). sha256 `b9d298fd9530d18e85077e52bcfb5bd9698e4476c35f8472f732ce883ba03582`.
- Structure: binding question + short answer; basis/caveats; match census; four pre-registered expectation sections (E1–E4) each ending PASS/FAIL/OPEN with evidence; owner-cluster lens; what one more capture would buy; C3839 single-case instance; claim-trace appendix (C1–C19) mapping every numeric claim to artifact + row key; completion marker.
- No new tabular CSV produced; the claim-trace appendix is a Markdown table in the memo, so no wave-manifest tabular rows are emitted (see PINS 4).

## Expectation verdicts

1. CONCENTRATION — **PASS** (precinct + time); owner-cluster lens **OPEN**. 44016 = 75/512 (14.7%) and 44002 = 74/512 (14.5%) dominate as the delta-table expected (~74 each) [SS]; top-5 = 309/512 (60.4%); top-2 is 3.1× the 9.5% uniform share. Time: 2006–2008 = 130/512 (25.4%), 2012–2015 = 148/512 (28.9%), median year 2014 [SS]. Owner-cluster named OPEN because no gated table carries demolition-permit ownership.
2. TIMING — **PASS** on quantification; directional precedence **OPEN**. Transition pins on placed wrecking 59/97 (60.8%) vs first-yes pins 54/600 (9.0%), 6.8× across all years [SS, E19 basis]; union basis 64/97 vs 70/600. Precedence OPEN because the crossing counts are pin-set membership, not signed time order (verified in `build_t13f_fold.py` lines 405–425).
3. PRECEDENCE-WITH-DISTANCE — **OPEN**. No gated table carries a signed wrecking→transition lag; the E19 timing table carries distance to nearest any-permit / owner-change year only. Named capture: pin-level signed-lag join of `t13r-placed-wrecking-address-bridge.csv` issue_year to `e19-renovation-onsets.csv`, reported median + GT1-style buckets.
4. HONEST-NULL — **PASS**. Each claim states its own refutation: precinct skew is not separable from parcel/permit-mix on these tables (44002 rate 74/373 = 19.8% vs 44010 57/338 = 16.9% show rate≠count); the E19 contrast is equally consistent with corridor co-location as with precedence; both null checks fail to restore uniformity, refuting "scattered decline."

## Guardrail reconciliation

- CAVEAT INHERITANCE: the situs-snapshot caveat [SS] is attached inline to every bridge-derived figure (509 of 512 placed rows are bridge-derived); the basis section states the 2026-snapshot rule before any number.
- DENOMINATOR HONESTY: every share states X of Y (512-basis, 653 all-wreck, 600 first-yes, 97 transition, 18,336 corpus, 150-donor E20). No bare count dressed as a rate.
- NO CAUSAL LANGUAGE: only "consistent with" throughout; C3839 cited as a single-case pattern instance with the single-case limitation stated in-line.
- MIXED-BASIS BAN: placement figures are 512-basis only; 653 and 18,336 appear only with explicit labels; E19 figures carry their own basis.
- FACTS/SEATS SEPARATION: read gated artifacts only; all derived values are arithmetic on pinned cells (ratios/percentages/median), no new join or corpus computation. The signed-lag and owner-cluster computations were declared OPEN, not improvised.

## PINS reconciliation

1. METERING — `T1 turns=31/70 proj=34`; no silent breach.
2. READ-ORDERING — charge + pins hashed first; index/support files (censuses, E19 timing, E20, dossier, T13F close join definitions) read before drafting; no corpus re-read.
3. BATCHING — gate hashes, CSV shape reads, per-precinct sums, E19 totals, cost/meter reads each bundled into single batched calls.
4. WRITE-FIRST — memo skeleton on disk before any section prose; sections appended in order; claim-trace appendix and `DONE-T13M` marker last. Close skeleton likewise written first, marker appended last. No tabular output was produced, so no memo/appendix wave-manifest rows were emitted (the appendix is an in-document Markdown table, not a CSV).
5. TIERING — cmd/GOAT lane; no router, no Nous.
6. COST ACCOUNTING — session persisted; measured `usage.costUsd` recorded below; not estimated.
7. CONTINUATION OVER RE-DISPATCH — no cap death; no re-dispatch.

## Cost accounting

- Session `8d106853-ff3e-4134-88f3-f38b97e4b052` persisted at `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/8d106853-ff3e-4134-88f3-f38b97e4b052.jsonl`: `usage.costUsd` **29 records, sum $0.037220172**, last $0.000387660 (snapshot at close-authoring time). Assistant turns 31. Measured, not estimated.

## Completion marker

DONE-T13M
