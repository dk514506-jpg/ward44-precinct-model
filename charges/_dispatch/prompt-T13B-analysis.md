You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat T13-B (analysis leg)
Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-T13-DEMOLITION-v1.md
Charge sha16 pin: 68fb5d1a63db93e1 — verify the full sha256 FIRST ACTION;
mismatch = STOP and report NOT-DONE.

Lane/billing (verbatim, record in your close): this seat runs on the cmd
(Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not
OpenRouter, not Xiaomi.

You are Seat B of the T13 charge: the ANALYSIS leg. Seat A (capture) has
GATED:
- attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv
  sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329
  (18,336 rows, ward=44 only; close at close-t13A-capture.md). Verify its
  sha; STOP on mismatch.
1. Execute the charge's ANALYSIS section exactly under
   /home/greenknight/ward44-model/attribution/analysis/t13-demolition/:
   wrecking/demolition share per precinct per year; reported_cost
   distribution; operator/contact census (contact_1/2 names — joins the
   T8 register lane only as census, do not build the T8 suite); permit
   type/status vocabularies counted, never merged; demolition-vs-
   renovation contrast against E19 condition transitions
   (attribution/analysis/condition-transitions/) — standalone tables are
   allowed where the T1 wave has not gated; do not wait for T1.
   Precinct attribution: use tables/w44_parcels_stage8.csv /
   crosswalk_legacy_to_2023.csv / verified/stage-2 per the estate's
   established geographic join patterns; rows you cannot place are
   counted UNPLACED, never guessed.
   Data-quality wall per the charge: pre-2000 rows and blank-status rows
   counted, not dropped.
2. Reconcile the PINS section: metering `T1 turns=<n>/<cap> proj=<peak>`
   in the close, read-ordering (index/close files before raw corpora,
   never re-read, register.csv never full-read), batching, write-first
   skeleton, session `usage.costUsd` recorded in the close.
3. Determinism: byte-identical re-runs for every csv output (falsifier:
   sha drift).
4. Facts only — no inference language beyond demolition facts. Close at
   /home/greenknight/ward44-model/attribution/analysis/t13-demolition/close-t13B-analysis.md
   (skeleton first, append as completed, marker last). Append a ledger.md
   row. Wave-manifest rows for each output.
5. When the close is written, reply DONE-T13B and stop — no new audits.

BRIEF-END
