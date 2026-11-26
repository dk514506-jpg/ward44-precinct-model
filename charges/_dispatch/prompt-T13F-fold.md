You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat T13-F (fold leg)
Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-T13F-FOLD-v1.md
Charge sha16 pin: 191225b93415d529 — verify the full sha256 FIRST ACTION;
mismatch = STOP and report NOT-DONE.

Lane/billing (verbatim, record in your close): this seat runs on the cmd
(Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not
OpenRouter, not Xiaomi.

You are Seat F of the T13F charge: the fold leg. All inputs have GATED:
- attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv
  sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329
  (18,336 rows). Verify; STOP on mismatch.
- attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv
  sha256 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a
  (509 bridge-placed wrecking rows). Verify; STOP on mismatch.
1. Execute the charge's ANALYSIS section exactly under
   /home/greenknight/ward44-model/attribution/analysis/t13f-fold/:
   the folded precinct-year demolition union (superset schema of
   t13-precinct-year-demolition.csv), the E19 contrast re-run on the
   folded 512-basis with per-count basis labels, and the delta-vs-T13B
   table. Placement basis law per the charge: 28 ambiguous + 113
   unplaced stay unplaced; the 580 census-only contradiction rows are
   NOT reclassified; the situs-snapshot caveat carried verbatim.
2. Reconcile the PINS section (cap 70): metering lines in the close,
   read-ordering, batching, write-first skeleton, session
   `usage.costUsd` in the close.
3. Determinism: byte-identical re-runs for every csv output (falsifier:
   sha drift).
4. Facts only. T13B and T13R outputs stay byte-unchanged and
   authoritative. Close at
   /home/greenknight/ward44-model/attribution/analysis/t13f-fold/close-t13F-fold.md
   (skeleton first, append as completed, marker last). Append a
   ledger.md row. Wave-manifest rows for each output.
5. When the close is written, reply DONE-T13F and stop — no new audits.
BRIEF-END
