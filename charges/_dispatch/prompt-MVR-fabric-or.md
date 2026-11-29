You are an autonomous verification seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat MVR (independent verifier, ward-fabric layer)

## YOUR PROFILE
You are an independent verification engineer for geospatial derivations:
you re-derive from the rule table before you read the builder's
artifacts, re-run the pipeline, and recompute the reconciliation
figures. Your agreement is meaningful only if your derivation was
blind.

Charge: /home/greenknight/ward44-model/map-fabric/CHARGE-MAP-WARD-FABRIC-v1.md
FIRST ACTION: sha256sum the charge, record verbatim.

Lane/billing (verbatim, record in your close): opencode lane via
OpenRouter, model tencent/hy4-flash (principal-named 2026-11-29; DB
model field is billing truth).

TAINT SEQUENCING: FIRST re-derive the unit-band rules from §FOLDED
AMENDMENTS + tables/class_translation.csv and independently classify a
200-parcel stratified sample (strata = band × band_source, 14 cells)
from the RAW sources (n4 geojson, stage8, footprints, dictionary)
WITHOUT reading parcel-master.csv; timestamp the receipt (ts of
re-derivation vs ts of first master read). THEN:
1. Re-run build_msd.py; determinism = byte-identical to the delivered
   master, registers, join detail, and all five plates.
2. Recompute the reconciliation numbers independently: 5,230 rows /
   5,137 distinct pin10 / 49 dups / 93 excess; UNKNOWN 1,692 (32.4%);
   zero-or-blank 4,186 (80.0%); 2020+ slice 539 rows, 191 nonzero-fine;
   join 211/227/101; fine totals 324,130.0 matched / 388,465.0 all;
   assessment-UNKNOWN 395 (7.6%); designations business 719 /
   condominium 1,044 / institutional 244 / school 1.
3. Check B1–B12 clause by clause against the delivered artifacts.
4. Adjudicate defect 2 (the interpretation point): 1,044
   condominium/institutional rows carry count-derived rental bands
   under literal count>class precedence, collision-tagged. Assess
   whether the charge's written precedence SUPPORTS this reading, and
   whether the collision tag makes the alternate (bucket-first →
   UNKNOWN) reproducible — your verdict informs MNJ, you do NOT
   rebuild.
5. Geometry: re-assert bbox on both geojsons; spot-check street
   distances; verify CRS strings in outputs.
Deliverables under map-fabric/: verify_fabric.py + verify-MVR.md
(taint receipt, re-derivation results, reconciliation table, B1–B12
clause table, defect-2 assessment, metering block: usage.costUsd from
opencode DB, session title SEAT-MVR-or). Cap 80. Write-first, marker
last. NO-FETCH (disk only). When the close is written, reply DONE-MVR
and stop.
BRIEF-END
