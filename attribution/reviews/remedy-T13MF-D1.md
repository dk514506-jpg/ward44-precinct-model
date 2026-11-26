# REMEDY RECEIPT — T13-MF (D1 micro-seat)
Seat T13-MF executed the three mechanical edits ordered by verdict-T13M.md § ADJUDICATION — D1 (ADJUDICATION-COMPLETE confirmed at line 177). No strike; no recomputation (adjudicator derivation governing, orchestrator independently confirmed 17).
EDIT 1: inserted appendix row C20 immediately after C19 in MEMO-T13M-demolition-readout.md, naming both E19 tables with shas (e19-transition-event-timing.csv 6a6bbc…, e19-renovation-onsets.csv 2aa629…) and the distinct-pin10 intersection derivation (95 ∩ 600 = 17).
EDIT 2: §E4 line 46 amended — "17 pins appear in both the transition and first-yes sets." → "17 distinct pins appear in both the transition and first-yes sets (a set count the memo derives across the two gated E19 pin tables; C20)."
EDIT 3: appended to derived-values note (line 94), after "no statistic outside these tables is introduced.": " C20 is a distinct-pin10 set intersection across the two E19 pin tables named therein; it is a set-cardinality count, not a rate or estimate."
VERIFICATION (greps): (a) `^| C20 |` = 1 ✓; (b) "(a set count the memo derives across the two gated E19 pin tables; C20)" = 1 ✓; (c) "set-cardinality count" = 1 ✓; original bare substring "17 pins appear in both the transition and first-yes sets." = 0 (gone) ✓; git diff --stat = 1 file, 3 insertions(+), 2 deletions(-).
LANE/BILLING (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
METERING: session ledger af5d59d6-0869-4375-b0b9-a874eb80c849.jsonl; `usage.costUsd` (sum of usage records at receipt-write read) = 0.00464193; T1 turns=7/25.
DONE-T13MF
