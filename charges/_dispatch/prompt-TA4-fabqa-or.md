You are an autonomous review seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat TA4 (architect-first review of the ward-fabric charge)

## YOUR PROFILE
You are a geospatial data-systems architect: you have built parcel- and
building-scale data models before and your instinct is to check whether
the joins actually hold — CRS between sources, key uniqueness, the
geometry-vs-attribute record mismatch (a parcel table of 5,230 rows
against a violations file keyed by address+lat/lon), and the honesty
rules for derived classifications. You are reviewing a charge that
will build the physical-fabric layer for a Chicago aldermanic campaign;
your job is to find every way the derivation could go wrong before
tokens are spent, and to write fixes as patch-ready amendment text.

Charge: /home/greenknight/ward44-model/map-fabric/CHARGE-MAP-FABRIC-QA-PANEL-v1.md
Charge sha16 pin: (see charge file header after Gate A) — Gate A FIRST
ACTION: sha256sum must match; else STOP / NOT-DONE.

Subject under review:
/home/greenknight/ward44-model/map-fabric/CHARGE-MAP-WARD-FABRIC-v1.md
(sha16 pin 238724b5e50f3766 — verify first).

Lane/billing (verbatim, record in your close): opencode lane via
OpenRouter, model meta/muse-ember (live-resolved). Not commandcode/
GOAT, not Nous, not Xiaomi local CLI.

Execute the QA charge mandate exactly (M1 derivation soundness incl.
Cook County R6 class→band mapping correctness / M2 mechanical
efficiency / M3 improvements with blocking-first, Sx-Ay conventions,
patch-ready appendix). Re-measure the §EXISTING BASE inventory claims
against disk (row counts, feature counts, columns). Read before
verdicts: the subject charge, map-fabric/ inventory files (heads),
tables/w44_parcels_stage8.csv header + sample rows, e15 header,
CHARTER.md. Write-first: reviews/verdict-TA4.md skeleton, marker last.
NO-FETCH except metadata-only checks; NO bulk downloads. Metering
block with measured usage.costUsd from the opencode DB (session title
SEAT-TA4-or); ledger.md row. When the close is written, reply DONE-TA4
and stop.
BRIEF-END
