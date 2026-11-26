You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# EXECUTION DIRECTIVE (binding)
You are an autonomous work seat. You EXECUTE with tools — you never
summarize, describe, or acknowledge the brief. Your FINAL response is a
one-line completion receipt only. If any instruction is unclear, make the
reasonable interpretation and proceed. DO NOT reply with a restatement of
these instructions under any circumstance.

# BRIEF — Seat T13-A (capture leg)
Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-T13-DEMOLITION-v1.md
Charge sha16 pin: 68fb5d1a63db93e1 — verify the full sha256 of the charge
file FIRST ACTION (sha256sum); mismatch = STOP and report NOT-DONE.

Lane/billing (verbatim, record in your close): this seat runs on the cmd
(Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not
OpenRouter, not Xiaomi.

You are Seat A of the T13 charge: the CAPTURE leg only.
1. Execute the charge's CAPTURE SPEC exactly (ward-44-filtered
   ydr8-5enu capture, chunk log BEFORE each capture, two-source count,
   manifest rows).
2. Reconcile against e5-permits-ward44.csv per the charge (overlapping
   permit ids must match or the delta is DECLARED and diagnosed).
3. Reconcile the PINS section of the charge (metering, read-ordering,
   batching, write-first, cost accounting): your close MUST carry
   `T1 turns=<n>/<cap> proj=<peak>` metering lines and the session-ledger
   `usage.costUsd`.
4. DO NOT run the ANALYSIS section — it belongs to Seat B, dispatched after
   your gate. Do not author interpretive tables beyond the capture census
   (vocabulary counts ARE census, allowed).
5. Outputs (absolute): raw capture under
   /home/greenknight/ward44-model/attribution/captures/isbe-county-permits-v2/
   and close at
   /home/greenknight/ward44-model/attribution/captures/isbe-county-permits-v2/close-t13A-capture.md
   (write the skeleton first, append sections as completed, marker last).
   Append a row to /home/greenknight/ward44-model/ledger.md.
6. Facts only. When done writing the close, reply DONE-T13A and stop — no
   new audits, no follow-on work.

BRIEF-END
