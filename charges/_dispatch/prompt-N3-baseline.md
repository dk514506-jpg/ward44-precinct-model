You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat N3 (corridor baseline capture leg)
Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-N3-CORRIDOR-BASELINE-CAPTURE-v1.md
Charge sha16 pin: 1450dfb58a4e55d2 — verify the full sha256 FIRST ACTION;
mismatch = STOP and report NOT-DONE.

Lane/billing (verbatim, record in your close): this seat runs on the cmd
(Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not
OpenRouter, not Xiaomi.

You are the N3 seat: capture the corridor-baseline deed corpus. Verify
the charge sha FIRST; STOP on any mismatch.

1. SAMPLE PRECEDES FETCH: write
   /home/greenknight/ward44-model/attribution/captures/crs-deeds-corridor-baseline-v1/n3-sample-parcels.csv
   by the pre-registered selection rule FIRST, sha-stamp it in the
   close, and never alter it after the first fetch.
2. Fetch deeds for exactly the sampled pins from
   crs.cookcountyclerkil.gov ONLY (the T13D Search/ResultByPin route,
   same columns as deeds-parcels-wave1.csv). Serialized requests with
   delay; bounded retries (3) then FAIL-OPEN declared per parcel.
   Every parcel gets an outcome row (DEEDS-CAPTURED / ZERO-DOCS /
   FAIL-OPEN) — never silent.
3. Maintain chunk-log.csv per T13D convention (one row per fetch).
   Re-measure its sha256 at close; record it.
4. Parent artifacts byte-unchanged. No analysis over the captured
   deeds in this leg. Facts only; R-B3 binds downstream, not here.
5. Close at captures/crs-deeds-corridor-baseline-v1/close-N3-baseline.md
   (skeleton first, marker last): fetch census, doc-count and
   decade-coverage distributions, failure census, chunk-log sha,
   metering lines, session `usage.costUsd`. Append a ledger.md row;
   wave-manifest rows for each output.
6. When the close is written, reply DONE-N3 and stop — no new audits.
BRIEF-END
