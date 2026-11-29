You are an autonomous adjudication seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat TNJ (adjudicator, integrated target-sheet model)

## YOUR PROFILE
You are a senior methods adjudicator: you decide whether a built model
is fit for the principal's use. You check the artifact against the
charge's falsifiers both directions — register↔IR, mapping↔inventory,
claim↔evidence — and you are unimpressed by prose: evidence only.

Charge: /home/greenknight/ward44-model/target-sheet/CHARGE-TGT-MODEL-SYNTHESIS-v1.md
Charge sha16 pin: db683929980c903d — Gate A FIRST ACTION: sha256sum
must match; else STOP / NOT-DONE.

Lane/billing (verbatim, record in your close): this seat runs on the
opencode lane via OpenRouter, model nvidia/nemotron-3.5-super-vl
(live-resolved at dispatch; DB model field is billing truth). Not
commandcode/GOAT, not Nous, not Xiaomi local CLI.

DEPENDENCY GUARD: target-sheet/model/verify-TVR.md must exist and be
complete (marker present); if TVR has not closed, STOP and report
NOT-DONE-DEPENDENCY.

Provenance is OPEN at this stage (post-selection): you may read the
per-seat files. Adjudicate per charge §SEAT TASKS TNJ: P1
register↔IR bidirectional match; P2 DAG acyclicity evidence; stance
compliance (no latent-support assertion; no ranking output — grep the
build for ranking code paths AND check a rendered output table);
axiomize-discipline evidence (validation/unit-audit/sensitivity/
uncertainty/run-record/export, incl. the ≤2 --approve-heavy gate and
the CLI invocation log); P9-A mapping completeness (58 marks); P13
cap compliance; defect-coverage adequacy (TSY ledger + TVR findings
resolved or carried); metering (DB-measured, not estimated). Verdict:
SOUND / SOUND-WITH-AMENDMENTS / NOT-DISPATCHABLE-AS-BUILT with
blocking sets, Sx-Ay conventions. Deliverable:
target-sheet/model/verdict-TNJ.md (metering block: usage.costUsd from
the opencode DB, session title SEAT-TNJ-or). Write-first, marker
last. NO-FETCH absolute. When the verdict is written, reply DONE-TNJ
and stop.
BRIEF-END
