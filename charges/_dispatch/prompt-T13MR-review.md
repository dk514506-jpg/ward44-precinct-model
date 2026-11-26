You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat T13-MR (memo reviewer leg)
Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-T13M-MEMO-v1.md
Charge sha16 pin: 7adc8b8dc41a7abc — verify the full sha256 FIRST ACTION;
mismatch = STOP and report NOT-DONE.

Lane/billing (verbatim, record in your close): this seat runs on the cmd
(Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not
OpenRouter, not Xiaomi.

You are Seat R of the T13M charge: the independent REVIEWER leg. Subject
under review:
- /home/greenknight/ward44-model/attribution/memos/MEMO-T13M-demolition-readout.md
Gated artifacts you verify AGAINST (facts-only; do not modify):
- attribution/analysis/t13f-fold/t13f-precinct-year-demolition-union.csv
  sha256 33ec284efc56edada5d7589c2070c9a99d23554827429811781991616d0ca385
- attribution/analysis/t13f-fold/t13f-e19-contrast.csv
  sha256 2bc2f329fe931bc3d422fb2843a74b6f21fee13da5a04d077d81aa7cd5393520
- attribution/analysis/t13r-pin-placement/ censuses (wave-manifest rows)
- attribution/analysis/condition-transitions/e19-transition-event-timing.csv
- attribution/analysis/owner-donor-bridge/ census
- attribution/analysis/clark3839/ dossier
1. BLIND REVIEW: read the memo and the pinned artifacts only. Do NOT
   read the author's close (close-t13M-memo.md) or any sibling review
   file — your verdict is independent of the author's account.
2. Verify EVERY numeric claim in the memo's claim-trace appendix by
   recomputing it from the pinned artifact rows (each CSV may carry
   leading comment/CAVEAT lines before the header — skip them). Any
   claim that fails recomputation is a DISCREPANT row with the exact
   artifact row values vs the memo's values.
3. Sweep the GUARDRAILS over every claim: (a) situs-snapshot caveat
   attached to every bridge-derived figure; (b) denominator present on
   every share/rate; (c) no causal language beyond "consistent with";
   (d) C3839 cited only as a pattern instance with its single-case
   limitation; (e) no mixed-basis number. Each sweep is PASS or a named
   violation with the memo line.
4. Check the verdict discipline: each of the four expectation sections
   (E1 CONCENTRATION, E2 TIMING, E3 PRECEDENCE-WITH-DISTANCE, E4
   HONEST-NULL) ends PASS / FAIL / OPEN with evidence, and OPEN
   declarations name the capture that would resolve them.
5. Write your verdict at
   /home/greenknight/ward44-model/attribution/reviews/verdict-T13M.md:
   header table (N claims checked / N PASS / N DISCREPANT), per-claim
   evidence rows, guardrail sweep results, and a final line VERDICT:
   CLEAN or DISCREPANT with the list of discrepancies. Blind-declare at
   the top that you read no author close and no sibling review.
6. Reconcile the PINS section (cap 40): metering lines in the verdict,
   batching, session `usage.costUsd` recorded in the verdict.
7. When the verdict is written, reply DONE-T13MR and stop — no new
   audits, no memo edits, no remediation.
BRIEF-END
