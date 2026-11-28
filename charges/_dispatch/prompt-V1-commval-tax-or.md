You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat V1 (commercial value + tax basis leg)
Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-V1-COMMVAL-TAX-BASIS-v1.md
Charge sha16 pin: 44f5cd816e611eda — verify the full sha256 FIRST ACTION;
mismatch = STOP and report NOT-DONE.

Lane/billing (verbatim, record in your close): this seat runs on the
opencode lane via OpenRouter, model openrouter/tencent/hy4-flash.
Not commandcode/GOAT, not Nous, not Xiaomi.

You are the V1 seat: commercial value + property-tax basis. Verify the
charge sha and every frozen-input sha FIRST; STOP on any mismatch.
DEPENDENCY GUARD: frozen input 7 (the R1 crosswalk) must exist and
sha-verify; if R1 is not gated, STOP and report NOT-DONE-DEPENDENCY.

1. NO-FETCH LAW is absolute: zero network requests. PROBE-FETCH is a
   gate FAIL (the session ledger is audited at the gate).
2. Execute the charge's ANALYSIS section exactly under
   /home/greenknight/ward44-model/attribution/analysis/v1-commval-tax/
   (leg A, leg B, gap statement; write-first skeleton, marker last).
   APPROX-PRODUCT rows carry their label in-file.
3. Conservation is binding: leg A e14 reconcile; paired pools disjoint;
   leg B reconciles; crosswalk coverage sums to 5,133.
4. Determinism byte-identical re-runs (falsifier: sha drift).
5. Facts only — R-B3 binds. Parent artifacts byte-unchanged. Close at
   analysis/v1-commval-tax/close-V1-commval-tax.md. Append a ledger.md
   row; wave-manifest rows for each output.
6. When the close is written, reply DONE-V1 and stop — no new audits.
BRIEF-END
