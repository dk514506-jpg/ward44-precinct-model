# ORCHESTRATOR GATE ADJUDICATION — GRAPH-AUDIT WALL-FAIL-STOP (2026-11-25)
Auditor verdict WALL-FAIL-STOP. Every FAIL re-verified independently at disk.
RESULT: verdict OVERTURNED — all failures are audit-method artifacts; wall scans PASS at provenance level.

## 1. W-1 "2,418 key matches" — METHOD ARTIFACT, PASS
The grep counts verbatim string coincidences; W-1 bars creating nodes/edges
KEYED ON respondent/contact fields. Provenance scan of all 43,767 nodes:
distinct source_datasets = {owner_year, e2, e3, e6} — ZERO nodes with e15/e5
provenance; node types exactly OWNER/LICENSE-NAME/LOBBYIST/RECIPIENT/E6-TITLE-ENTITY.
No node exists because of a respondent or contact field. The grep hits are
same-string coincidences (business names appearing in permit contact fields).

## 2. W-2 "2 donor-string matches" — OVERTURNED, PASS
The matched node is N0042767 "FRIENDS OF BENNETT LAWSON", node_type RECIPIENT,
source_datasets e2 — the campaign committee is the record principal of its own
E2 gift records, not a D2 donor string. Zero nodes sourced from D2. The donor
bar (D2 donor person strings as nodes) is intact.

## 3. W-3 — PASS as the auditor itself ruled (0 annotation hits).

## 4. pip_audit spot-check FAILs — AUDITOR COLUMN ERROR, figures CORRECT
Audit measured 0 because it read `match_status` (Match 3,902 / No_Match 108 /
Tie 31 / NOT-GEOCODED 1). The cited figures live in `pip_status`:
ASSIGNED 2,345 / APPROX-BOUNDARY 939 / NOT-ASSIGNED 758 — EXACT match to cited.

## 5. E19 "73.5%" — CITED FIGURE CORRECT, audit denominator wrong
Correct recompute: 61/83 transitions with permit_distance_years non-blank are
<=1yr = 73.5%. The audit's 61/97 used an unpadded denominator (97 includes
owner-distance rows). The audit seat caught its own column error in its final
turn (unfinished at cap-kill).

## 6. Stale spec sha pin (4b897601 vs d1e45024) — continuation-prompt artifact;
the auditor was handed the pre-AMENDMENT-3 pin. Not a charge defect.

## 7. PRACTITIONER-DYAD source_ref blank — ACCEPTED OBSERVATION, reported:
row-level provenance is carried by evidence_row_id (100,985/100,985 populated);
source_ref blankness on that edge type is a schema-shape note for any future
graph iteration. No action now.

FINAL: LINKAGE-CLEAN stands. GRAPH-AUDIT verdict overridden by provenance-level
re-verification; audit artifacts retained as-is (read-only discipline preserved).
