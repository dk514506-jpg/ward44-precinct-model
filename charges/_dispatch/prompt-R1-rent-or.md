You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat R1 (rent readout leg)
Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-R1-RENT-READOUT-v1.md
Charge sha16 pin: d23a8c148c8fcdda — verify the full sha256 FIRST ACTION;
mismatch = STOP and report NOT-DONE.

Lane/billing (verbatim, record in your close): this seat runs on the
opencode lane via OpenRouter, model openrouter/tencent/hy4-flash.
Not commandcode/GOAT, not Nous, not Xiaomi.

You are the R1 seat: the corridor-grain rent readout. Verify the charge
sha and every frozen-input sha FIRST; STOP on any mismatch.

1. NO-FETCH LAW is absolute: zero network requests. PROBE-FETCH is a
   gate FAIL (the session ledger is audited at the gate).
2. Execute the charge's ANALYSIS section exactly under
   /home/greenknight/ward44-model/attribution/analysis/r1-rent/
   (crosswalk first, then leg A, then leg B, then the summary;
   write-first skeleton, marker last). Apply the pre-registered
   conventions as written, never re-tuned. Reuse the e22 build's
   block-assignment method VERBATIM for the crosswalk.
3. Conservation is binding: leg A e14 rows reconcile; paired pools
   disjoint; leg B reconciles to the panel; crosswalk coverage sums to
   5,133 axis pins with the tolerance census vs e22's n_parcels.
4. Determinism byte-identical re-runs (falsifier: sha drift).
5. Facts only — R-B3 binds (e14 owner/taxpayer columns counted, never
   quoted). Parent artifacts byte-unchanged. Close at
   analysis/r1-rent/close-R1-rent.md. Append a ledger.md row;
   wave-manifest rows for each output.
6. When the close is written, reply DONE-R1 and stop — no new audits.
BRIEF-END
