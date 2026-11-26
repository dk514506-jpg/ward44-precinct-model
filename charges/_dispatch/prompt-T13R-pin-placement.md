You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat T13-R (placement-gap leg)
Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
Charge sha16 pin: ce477628f02a3011 — verify the full sha256 FIRST ACTION;
mismatch = STOP and report NOT-DONE.

Lane/billing (verbatim, record in your close): this seat runs on the cmd
(Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not
OpenRouter, not Xiaomi.

You are Seat R of the T13R charge: the placement-gap leg, executed as a
sequential pipeline (capture → analysis) under one seat or two seats per
the charge. Baseline already GATED:
- attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv
  sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329
  (18,336 rows, ward=44 only). Verify its sha; STOP on mismatch.
1. Execute the charge's CAPTURE SPEC exactly under
   attribution/captures/assessor-parcel-addresses-v1/ (pin10 IN stage-8
   universe, chunked, chunk log before each slice, two-source count),
   then the ANALYSIS section exactly under
   attribution/analysis/t13r-pin-placement/: declared normalization
   rules before any match; exact-normalized-address joins only (no
   fuzzy/geocode/coordinate inference); AMBIGUOUS and UNPLACED counted,
   never dropped; delta table vs the T13B 3-permit baseline; census-only
   pass over the 1,736 UNPLACED-PIN10-NOT-IN-STAGE8 class.
2. Reconcile the PINS section: metering `T1 turns=<n>/<cap> proj=<peak>`
   in the close, read-ordering (index/close files before raw corpora,
   never re-read, register.csv never full-read), batching, write-first
   skeleton, session `usage.costUsd` recorded in the close.
3. Determinism: byte-identical re-runs for every csv output (falsifier:
   sha drift).
4. Facts only — no inference language beyond placement facts. T13B
   outputs stay byte-unchanged and authoritative. Close at
   /home/greenknight/ward44-model/attribution/analysis/t13r-pin-placement/close-t13R-pin-placement.md
   (skeleton first, append as completed, marker last). Append a ledger.md
   row. Wave-manifest rows for each output.
5. When the close is written, reply DONE-T13R and stop — no new audits.
BRIEF-END
