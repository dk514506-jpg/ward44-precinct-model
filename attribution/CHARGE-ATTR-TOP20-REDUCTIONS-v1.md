---
charge_id: CHARGE-ATTR-TOP20-REDUCTIONS-v1
subject: Principal ad-hoc question — top 20 largest certified-stage
  assessment reductions, mechanical ranking over frozen tables
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal), chat request 2026-11-25 "top 20 largest
  reductions in property tax assessments"
addressee: one micro-seat, compute-only (cmd -p --yolo --tools-all, GOAT lane)
status: STAGED — dispatch awaits the principal's explicit order naming this
  launch. Judge review: light form (single lens pass over acceptance) may
  fold into the same dispatch order at the principal's discretion; this is
  an analysis charge over frozen artifacts, so the DATA-ACCESS TABLE is
  mandatory in any judge pass.
stage: /home/greenknight/ward44-model/attribution/analysis/top20-reductions/
model: deepseek/deepseek-v4.1-flash
cap: 12 turns
scope: ATTR-TOP20
compute_basis: RANKING OVER FROZEN TABLES ONLY — never re-derived from raw
  sources; a pinned table answers, the seat does not re-aggregate the
  decision capture.

## PRIMARY OBJECTIVE
Produce a mechanical, unfiltered top-20 ranking of certified-stage
assessment-reduction dollars from the frozen per-owner reduction table, with
the cluster-collapsed companion view and the provenance/mechanism columns
that make the ranking auditable. Facts only; the juxtaposition speaks.

## FROZEN INPUTS (verify sha FIRST ACTION; mismatch = STOP, report NOT-DONE)
| input | path | sha256 |
|---|---|---|
| reduction by owner | dossier-2e/dossier-work/d-ownership/reduction_by_owner.csv | da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948 |

Orchestrator-measured at disk 2026-11-25: reduction_by_owner.csv = 39,209
rows; literal headers include `owner_name`, `pin10_count`,
`reduction_mailed_to_certified_dollars`,
`reduction_mailed_to_board_dollars`, `total_dollars_reduced_all_stages`,
`largest_single_reduction_dollars`, `reduction_events_total`. The seat cites
these headers verbatim; no other columns exist.

## METHOD (printed mechanical rule — no judgment calls)
- R1 PRIMARY RANKING: sort reduction_by_owner.csv by
  `reduction_mailed_to_certified_dollars` DESC (numeric; ties broken by
  `owner_name` ASC byte order). Take rows 1-20. CERTIFIED-STAGE is the
  defined referent (mailed-minus-certified convention, NOT final board
  outcome — stated on every output row's companion note).
- R2 SECONDARY COLUMNS on every ranked row: `pin10_count`,
  `reduction_events_total`, `largest_single_reduction_dollars`,
  `first_year`, `last_year` — verbatim from the frozen row, never recomputed.
- R3 CLUSTER FLAG: a ranked owner string is flagged CLUSTER-MEMBER if any
  OTHER owner_name string in the same table carries byte-identical values
  across ALL FIVE of {`pin10_count`, `pin10_year_count`, `mailed_value_sum`,
  `reduction_mailed_to_certified_dollars`, `reduction_events_total`} (the
  co-owner-cluster-in-disguise signature recorded in
  PROGRESS-2026-11-25-ATTRIBUTION-WAVE.md and
  JOURNAL-2026-11-25-ATTRIBUTION-WAVE.md at the repo root — AMENDMENT A1
  per judge-verdict-attr-top20-v1.md: the original citation to
  close-report-attr-behavior.md was verified WRONG at disk, 0 grep hits).
  Each flagged row names its byte-identical siblings verbatim.
- R4 CLUSTER-COLLAPSED COMPANION VIEW: collapse flagged siblings to one row
  (keep the lexicographically-first owner_name, list the others), re-rank,
  and print the collapsed top-20. Both views ship; neither replaces the other.
- R5 ADDRESS-DERIVED FALSE-POSITIVE SCREEN: for every ranked owner_name,
  print VALUE_COUNTS-STYLE note of whether the string matches a Chicago
  street-name pattern ('<N> <DIRECTION> <STREET> ...' embedded in the name,
  e.g. '624 W SURF LLC'-class). Flagged strings get an
  ADDRESS-DERIVED-POSSIBLE note. No name is altered or excluded.
- R6 UNIVERSE: the ranking ranges over ALL 39,209 owner strings in the
  frozen table. Grep falsifier: the charge's own principal-attention
  context must not appear as a filter — if the output row set was produced
  by any WHERE beyond "top 20", the gate FAILS.

## DELIVERABLES (stage directory)
1. `top20_certified_stage_by_owner.csv` — R1/R2/R3/R5 columns, 20 rows.
2. `top20_cluster_collapsed.csv` — R4, 20 rows.
3. `close-top20-reductions.md` — sha of both inputs re-verified, method
   echoed verbatim (R1-R6), the two top-20 tables in markdown, and a
   DECLARED-CONSTRAINTS block: certified-stage convention; NON-ADDITIVE
   sums (owner strings are not beneficial owners and are not summed);
   coverage limit of the 1999-2026 capture; UNATTRIBUTED rows absent from
   this table by construction (the table is per-owner-string already).
4. Checkpoint cadence: stub close first; each ranking appended on completion.

## ACCEPTANCE (each with falsifier)
- A1: both CSVs exist with sha256 recorded in the close; falsifier —
  recomputed sha differs.
- A2: primary CSV has exactly 20 data rows; falsifier — row count ≠ 20.
- A3: the #1 row's `reduction_mailed_to_certified_dollars` equals the MAX of
  that column over the frozen table, recomputed independently at the gate;
  falsifier — any mismatch.
- A4: every ranked row's secondary columns byte-match the frozen source row
  by `owner_name`; falsifier — any divergent cell.
- A5: cluster flags: for each CLUSTER-MEMBER row, at least one named sibling
  exists in the frozen table with byte-identical values on all five R3
  columns; falsifier — a named sibling absent or non-identical.
- A6: facts-only grep (charge-inline zero-hit list inherited from
  CHARGE-ATTR-APPEAL-BEHAVIOR-v2) runs over BOTH deliverables AND the close;
  falsifier — any hit (a close-file quotation hit is rescue-fixable per
  standing rule; a hit inside the CSVs is FAIL).
- A7: close carries the DECLARED-CONSTRAINTS block; falsifier — absent.

## NON-GOALS
- No address-level clustering (awaits E1 capture leg 1), no beneficial-owner
  inference, no per-parcel or per-decision re-aggregation from the decision
  capture, no characterization language, no dollar total across owners.

## RULING CONTEXT (do not reopen)
- Certified-stage dollars are mailed-minus-certified, NOT board-final — the
  principal's question is answered in that convention and labeled as such;
  `reduction_mailed_to_board_dollars` ships as a secondary sanity column in
  the close only (one line: the two referents' top-1 values) so the
  convention choice is visible, not buried.
- Mirror rule: named entities earn no special place; ranking is full-universe.
- Staging law: authored, not launched.
