---
charge_id: CHARGE-ATTR-T13M-MEMO-v1
issued: 2026-11-26
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-26 principal reviewed and approved the
  memo definition ("Stage"); STAGED — NOT DISPATCHED. Dispatch awaits
  explicit principal order.
addressee seat: one memo-author seat + one independent reviewer seat
  (sequential pipeline; different model families)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/memos/

## PRIMARY OBJECTIVE
Author MEMO-T13M "Demolition & Disinvestment Readout": the inference-grade
readout of the folded demolition leg — does physical destruction in ward
44 concentrate (precinct, time, owner-cluster) and does demolition
precede renovation transitions (E19), consistent with a
buy-demolish-redevelop cycle rather than scattered decline.

## QUESTION (one sentence, binding)
Does physical destruction (wrecking/demolition permits, folded
512-permit placed basis) in ward 44 concentrate — by precinct, by time,
and by owner-cluster — and does demolition precede renovation
transitions (E19), consistent with a buy-demolish-redevelop cycle rather
than scattered decline?

## FROZEN INPUTS (facts-only; verify sha FIRST ACTION)
1. attribution/analysis/t13f-fold/t13f-precinct-year-demolition-union.csv
   sha256 33ec284efc56edada5d7589c2070c9a99d23554827429811781991616d0ca385
2. attribution/analysis/t13f-fold/t13f-e19-contrast.csv
   sha256 2bc2f329fe931bc3d422fb2843a74b6f21fee13da5a04d077d81aa7cd5393520
3. attribution/analysis/t13r-pin-placement/t13r-match-census-wrecking-tokenless.csv
   and t13r-match-census-keyword-slice.csv (match-rate + ambiguity facts)
4. attribution/analysis/clark3839/ dossier (single worked case:
   Mangan timeline; single-case limitation applies wherever cited)
5. attribution/analysis/owner-donor-bridge/ outputs if needed for the
   owner-cluster lens (E20; use as-is, no new computation)

## PRE-REGISTERED EXPECTATIONS (each section ends PASS / FAIL / OPEN)
1. CONCENTRATION — demolition is not uniform across the 21 precincts:
   state the top-precinct shares of placed wrecking on the 512 basis
   (delta-table expectation: 44002 and 44016 dominate, ~74 each), name
   the precincts, and give the share with denominator.
2. TIMING — demolition precedes renovation: quantify the E19 crossings
   across ALL years (transition∩wrecking vs first-yes∩wrecking), never
   a single example row.
3. PRECEDENCE-WITH-DISTANCE — where measurable, state
   demolition→renovation-transition lag as a distribution (median +
   buckets; GT1 precedent), not an anecdote. If the contrast tables do
   not carry timing, declare OPEN with what one more capture would buy.
4. HONEST-NULL — every claim states its own refutation: concentration
   within noise of uniform, or crossings explained by parcel-mix, must
   be said if true.

## GUARDRAILS (defect classes)
- CAVEAT INHERITANCE: every bridge-derived figure carries the
  situs-snapshot caveat inline; a claim that treats bridge placement as
  permit-time geography is an authoring defect.
- DENOMINATOR HONESTY: shares stated with denominators (X of 512
  placed, itself 78% of 653 total); never bare counts dressed as rates.
- NO CAUSAL LANGUAGE beyond "consistent with"; C3839 is a pattern
  instance, not proof of mechanism; single-case limitation stated at
  every citation.
- MIXED-BASIS BAN carries over: no number spans token-only and folded
  bases without a basis label.
- FACTS/SEATS SEPARATION: the memo seat reads gated artifacts only; no
  new computation beyond arithmetic on pinned tables; any derived
  statistic that does not exist is declared OPEN, not improvised.

## DELIVERABLE
attribution/memos/MEMO-T13M-demolition-readout.md — ≤ ~2 pages,
decision-oriented: what the data supports, what it cannot yet support,
what one more capture would buy.

## ACCEPTANCE (falsifier each)
- [ ] Every numeric claim traces to a pinned artifact row (line-cite
      spot-check). FALSIFIER: an unsourced number.
- [ ] Each pre-registered expectation section ends PASS / FAIL / OPEN
      with evidence. FALSIFIER: a section ending without a verdict or
      without evidence.
- [ ] Reviewer seat checks caveat-attachment and denominator usage on
      every claim. FALSIFIER: any claim missing its caveat or
      denominator that the reviewer catches.
- [ ] Model family separation: memo author ≠ memo reviewer.
- [ ] Memo length ≤ ~2 pages and decision-oriented. FALSIFIER: a
      survey-length document.

## PIPELINE
Seat M (author) writes the memo and its claim-trace appendix; Seat R
(reviewer, different model family) verifies claims-to-artifacts, caveat
attachment, denominators, and the verdict discipline; reviewer verdict
file at attribution/reviews/verdict-T13M.md; adjudication of any
DISCREPANT per the standing adjudicator cycle.

## PINS — token/cost discipline (standing, from TOKEN-COST-PINS.md)
1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1 (metering
`T1 turns=<n>/<cap> proj=<peak>`; read-ordering, indexes before corpora;
batching; write-first skeleton; flash-tier cmd lane for the author seat,
reviewer seat per family-separation rule, Nous barred from seats,
routers barred from attribution-gated seats; session persisted and
`usage.costUsd` recorded — never estimated; continuation over
re-dispatch). Caps: author 70, reviewer 40.

## NON-GOALS
No new capture; no new tabular computation beyond arithmetic on pinned
tables; no causal claims beyond "consistent with"; no edit to any
parent artifact.

## DEFECT LEDGER
1. INFERENCE-GRADE SEAT: this is the first memo-class artifact in the
   T13 line — the facts-only rule is replaced by the guardrail set
   above, and the reviewer seat exists precisely because author
   judgment is now load-bearing.
2. The situs-snapshot caveat attaches to every bridge-derived figure;
   the reviewer's caveat sweep is a gate, not a courtesy.
3. OPEN declarations are honest outcomes: an expectation declared OPEN
   with the named capture that would resolve it passes the gate; an
   expectation papered over FAILs it.
