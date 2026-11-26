You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat GT1 (giving-timeline analysis)
Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-GIVING-TIMELINE-v1.md
Charge sha16 pin: verify by sha256sum FIRST ACTION; pin a5f026fe4af5143a (first 16 hex of the
full sha256); mismatch = STOP and report NOT-DONE.

Lane/billing (verbatim, record in your close): this seat runs on the cmd
(Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not
OpenRouter, not Xiaomi.

You are the single analysis seat. Execute the charge exactly:
1. Verify the two frozen crosswalk shas (258d68282ffd770b servicetogive-
   crosswalk.csv, 63acba3aad803e5c donor-universe.csv) plus the charge pin.
2. Run analyses 1-7 of the charge under
   /home/greenknight/ward44-model/attribution/analysis/giving-timeline/:
   per-donor timeline table, latency distribution, before/after structure,
   amount behavior, same-quarter coincidences, the two-leg vs no-service
   cohort contrast, and the Mangan anchor reproduction.
3. EXCLUDE the 272 SURNAME-LEVEL-UNRESOLVED rows from every aggregate
   (count the exclusion, never merge).
4. PINS per the charge: metering `T1 turns=<n>/<cap> proj=<peak>`,
   read-ordering, batching, write-first skeleton, session usage.costUsd
   in the close, byte-identical determinism re-run.
5. Close at /home/greenknight/ward44-model/attribution/analysis/giving-timeline/close-giving-timeline.md
   (skeleton first, marker last). Wave-manifest + ledger.md rows.
6. Facts only; ordering facts and cohort contrasts; no causal verbs.
7. Reply DONE-GT1 and stop when the close is written.

BRIEF-END
