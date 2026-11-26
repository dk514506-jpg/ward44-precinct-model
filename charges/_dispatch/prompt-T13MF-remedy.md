You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat T13-MF (D1 remedy micro-seat)
Adjudication: attribution/reviews/verdict-T13M.md § ADJUDICATION — D1
(Seat T13-MA). Ruling: value 17 CORRECT; defect is trace-provenance
only; remedy = 3 mechanical edits to the memo, NO strike, NO other
change. Verify the adjudication section exists (grep ADJUDICATION-COMPLETE)
FIRST ACTION; missing = STOP and report NOT-DONE.

Lane/billing (verbatim, record in your output): this seat runs on the cmd
(Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not
OpenRouter, not Xiaomi.

Execute EXACTLY these three edits on
/home/greenknight/ward44-model/attribution/memos/MEMO-T13M-demolition-readout.md:

1. INSERT new appendix row C20 immediately after the C19 row (the row
   beginning "| C19 |"), as a new table line directly following it:
| C20 | §E4 line 46: "17 pins appear in both the transition and first-yes sets" | attribution/analysis/condition-transitions/e19-transition-event-timing.csv (sha256 6a6bbc79ca6c0d089ac70000d501771e2a69d8bc9cb4c5820cf7dab6c209d040) + attribution/analysis/condition-transitions/e19-renovation-onsets.csv (sha256 2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126) | distinct pin10 where record_type=TRANSITION (95 pins) intersected with distinct pin10 where record_type=FIRST-YES-PIN (600 pins) = 17 |

2. REPLACE the exact substring
   `17 pins appear in both the transition and first-yes sets.`
   with
   `17 distinct pins appear in both the transition and first-yes sets (a set count the memo derives across the two gated E19 pin tables; C20).`
   (occurs once, in the §E4 corridor-co-location bullet)

3. APPEND to the derived-values note (the sentence beginning "Derived
   values not tabulated above"), after "no statistic outside these
   tables is introduced.":
   ` C20 is a distinct-pin10 set intersection across the two E19 pin tables named therein; it is a set-cardinality count, not a rate or estimate.`

FORBIDDEN: any other edit; striking the disputed clause; touching any
other file; recomputing anything (the adjudicator's derivation is
governing; the orchestrator has independently confirmed 17).

After the edits: verify with greps that (a) `| C20 |` exists exactly
once, (b) the amended §E4 sentence contains "(a set count the memo
derives across the two gated E19 pin tables; C20)", (c) the derived-
values note contains "set-cardinality count". Then write a 10-line
remedy receipt at
/home/greenknight/ward44-model/attribution/reviews/remedy-T13MF-D1.md
(what was edited, verification grep results, lane/billing verbatim,
`usage.costUsd` from your persisted session ledger, metering line
`T1 turns=<n>/25`). Reply DONE-T13MF and stop.
BRIEF-END
