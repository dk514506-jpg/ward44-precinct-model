# close-packaging.md — PACKAGING MICRO-SEAT (principal-directed convenience
# packaging; labeled ORCHESTRATOR RESCUE on the verification/close leg)

- Deliverable: attribution/ward44-ownership-reference.xlsx (sha256
  a9846a81d24581a74c1afbaf08568d08822d8023f3c3ae8ad53ccd75fce6da59, 4.29MB).
- Seat: tencent/hy4-flash, cap 14 — exit 8 AFTER the workbook was fully
  written; the verification leg died on an openpyxl read-only max_row quirk.
  The orchestrator completed the interrupted leg (its own gate duty) and
  authored this file. The workbook was NOT modified after the seat's write
  (sha measured before verification).
- Writable scope honored: only the xlsx under attribution/ (+ this rescue
  file). No git write by the seat; no deletions; no cost figures.

## Per-sheet status vs source (orchestrator verification, exact)

| sheet | source | rows sheet vs source | header match | spot-checks |
|---|---|---|---|---|
| README | authored (sources table) | 15 content rows | n/a | lists all 7 source shas + quorum statement |
| Reduction by Owner | reduction_by_owner.csv (da18bda6…) | 39,209 / 39,209 PASS | PASS (36/36? 18 cols exact) | first+last data row byte-equal vs CSV: PASS |
| Reduction by Cluster | reduction_by_cluster.csv (5b13d210…) | 5,086 / 5,086 PASS | PASS | — |
| Clusters | ownership_clusters.csv (3828684e…) | 5,086 / 5,086 PASS | PASS | — |
| Class Shifts | class_shifts.csv (11b249c4…) | 239 / 239 PASS | PASS | — |
| Roster | donor_entity_roster.csv (b278f69b…) | 95 / 95 PASS | PASS | — |
| Per-Year History | quoted, close-D3.md §5 verified table | 28 data rows + title/header | PASS (7 cols) | 1999/2000/2001 rows byte-equal to the gate table |
| Decision Outcomes | quoted, appendix §6 + close-D4 §7 | 14 data rows | PASS (8 cols) | every value row carries source_file + section + line |

## Verification method (rescue)
openpyxl read_only iteration for row counts; headers compared cell-for-cell
to the CSV headers; Reduction by Owner first/last data rows compared
field-for-field (string-normalized) against the CSV; quoted sheets read in
full. VERDICT: PASS on all 8 sheets.

## AMBIGUITIES (both readings + reading taken)
1. Sheet cell typing. Reading A: force numeric conversion on all numeric-
   looking cells. Reading B: write values as openpyxl received them from the
   verbatim copy pass. Reading taken: B (the seat wrote clean numerics as
   numbers where the CSV cell was numeric; verification compared as strings,
   which is the lossless comparison).
2. Decision Outcomes "quoted only" scope. Reading A: only the three BOR
   outcome counts. Reading B: also the Assessor-leg year-coverage lines with
   named gate-source rows. Reading taken: B — every row names its source
   file, section, and line, so nothing in the sheet is uncited.

## HANDOFF
- artifact: attribution/ward44-ownership-reference.xlsx
- sha256: a9846a81d24581a74c1afbaf08568d08822d8023f3c3ae8ad53ccd75fce6da59
- per-sheet data rows: README 15 | Reduction by Owner 39,209 |
  Reduction by Cluster 5,086 | Clusters 5,086 | Class Shifts 239 |
  Roster 95 | Per-Year History 28 | Decision Outcomes 14
- Sources all gate-verified artifacts, shas re-verified first action by the
  seat (its log carries the 7-line sha table, 7/7 MATCH).
- No derived figures: the only non-verbatim sheets are the two quoted-census
  sheets, each value carrying its source citation inline.
