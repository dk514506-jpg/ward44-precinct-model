You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat SG-B (analysis leg)
Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-SERVICETOGIVE-SWEEP-v1.md
Charge sha16 pin: 0a00a3e108d6be8a — verify full sha256 FIRST ACTION; mismatch
= STOP and report NOT-DONE.

Lane/billing (verbatim, record in your close): this seat runs on the cmd
(Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not
OpenRouter, not Xiaomi.

You are Seat B of the SERVICETOGIVE-SWEEP charge: the ANALYSIS leg. Seat A
(capture) GATED:
- Donor corpus: attribution/captures/isbe-d2-receipts-v2/ (17 periods, 856
  receipt rows, $708,066.67 all-in; text extracts under text/). ALSO read
  the frozen pre-existing corpus
  dossier-2e/dossier-work/a-census/work/txt/*.txt + 
  attribution/captures/isbe-d2-text/*.txt — but CAUTION (Seat A's verified
  finding): the 15 new PDFs are content-identical to the dossier-2e corpus;
  count donors ONCE per period, not twice. Corpus census at A0 was 17
  distinct 38699 D-2 periods total.
- CHARGE PREMISE CORRECTION (gated, binding): the filing index is 365
  physical LINES = 1 header + 364 DATA rows; census = 17 captured / 0
  failed / 97 on-paper / 250 outside-window. Do not try to reach 365
  filings.
1. Execute the charge's SEAT B — ANALYSIS LEG section exactly:
   donor universe parse (PIN the parse rule in the close; name variants
   carried separately, RECIPIENT-LAWSON precedent); service universes (e5
   contacts slots 1-2; e3 license names; e6 developers; e7
   sponsors/applicants); EXACT-normalized matching only, surname-only hits
   labeled SURNAME-LEVEL-UNRESOLVED never merged; date-ordering test with
   the fixed outcome vocabulary; out-of-ward flag via parcels crosswalk;
   baseline contrast in captured other-committee corpora (e.g. 18257) with
   LAWSON-SPECIFIC / NOT-LAWSON-SPECIFIC / INSUFFICIENT-COVERAGE.
2. POSITIVE CONTROL FIRST: reproduce MANGAN JOHN + MANGAN ROBERT (both are
   known donors AND known permit contacts — expected exact match) and the
   2022/2026 donation sequence from the parsed receipts; if the control
   fails, STOP and report, no new-lead output.
3. ORCHESTRATOR BASELINE TO BEAT (measured 2026-11-25 over the then-captured
   corpus): 241 distinct individual donor name lines / 23 corporate-entity
   donor lines / 9 exact donor↔permit-contact matches (Mangan ×2,
   Dufresne, Gold, Loukas, McCoy, McLinden, Miller, Raffety). Your parse
   rules may differ — a DIFFERENCE is reported as a DEFINITION difference
   with both counts, never reconciled by tuning. You are expected to
   extend the service universes (e3/e6/e7 were NOT in the baseline probe).
4. PINS: metering `T1 turns=<n>/<cap> proj=<peak>`; read-ordering;
   batching; write-first skeleton; cost accounting (session
   usage.costUsd); determinism byte-identical for every csv output.
5. Output under /home/greenknight/ward44-model/attribution/analysis/servicetogive/:
   servicetogive-crosswalk.csv (all charge columns incl. service row ref,
   donation row refs, outcome class, out-of-ward flag, baseline class) +
   one-lead-only rows as their own class + close-report with the pinned
   parse rule and the census. Wave-manifest rows. Ledger row.
6. Facts only; describe forbidden-string stems, never quote them.
7. Reply DONE-SGB and stop when the close is written.

BRIEF-END
