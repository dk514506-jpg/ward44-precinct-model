---
charge_id: CHARGE-ATTR-APPEAL-BEHAVIOR-v1
subject: Systematic-reduction analysis — which owner strings win reductions,
  and through which practitioners (scoped micro-seat over pinned tables,
  skill rule 5; no retrieval)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — "write that micro seat charge" 2026-11-24;
  authoring stages this charge, it does NOT launch it. Dispatch requires the
  principal's explicit order.
status: STAGED FOR DISPATCH
stage: /home/greenknight/ward44-model/attribution/behavior/
model: deepseek/deepseek-v4.1-flash, cmd -p --yolo --tools-all (GOAT lane,
  live-verified id); principal may amend the model assignment at dispatch.
cap: 30 turns, with MANDATORY incremental close-file writes (build → verify →
  append per section; a cap-killed seat must leave completed check evidence
  at disk, not a header-only shell).

## FROZEN INPUTS (verify every sha FIRST ACTION; mismatch = STOP, report NOT-DONE)
Paths relative to /home/greenknight/ward44-model.

| input | path | sha256 | role |
|---|---|---|---|
| owner-year table | dossier-2e/dossier-work/d-ownership/owner_year.csv | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 | owner attribution join |
| reduction by owner | dossier-2e/dossier-work/d-ownership/reduction_by_owner.csv | da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948 | reduction aggregates |
| appeal decisions | dossier-2e/dossier-work/d-ownership/appeal_decisions-v2.csv | c61b888ccd4c879da10c2059bf175f2abcdf46ee5305e5273016ead91f3eb663 | outcome rows + practitioner fields |
| clusters | dossier-2e/dossier-work/d-ownership/ownership_clusters.csv | 3828684ea4a04d4c87498eb14669b76e56e76e80a71b8aeb916bf9d6ba7d6467 | cluster joins |
| reduction history | dossier-2e/dossier-work/d-ownership/appeal_reductions.csv | 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691 | stage-level reduction detail |

PRESERVED-DEFECTIVE, never read: dossier-2e/dossier-work/d-ownership/
appeal_decisions.csv and sale_ratios.csv (superseded by the -v2 artifacts).

## INHERITED RULES (do not re-derive)
- Owner attribution convention (D3 §6): a pin10-year's outcome attributes to
  EACH non-blank owner string on record at that pin10-year; aggregates are
  NOT additive across owners. The 23 BLANK-status owner rows are excluded
  and counted.
- Outcome fields, verbatim as filed: **BOR leg only** — outcome_result_as_filed
  (No Change / Decrease / Increase) maps to
  {WIN=Decrease, FLAT=No Change, LOSS=Increase} by exact string.
  **AMENDMENT 2026-11-24 (pre-dispatch, from the judge seat's probe
  direction, author-verified at disk):** the v2 capture does NOT carry the
  Assessor leg's change value — measured census on all 42,070 Assessor rows:
  outcome_result_as_filed carries the hearing type ('Current year appeal'
  41,895 + variant 175), outcome_status_as_filed and outcome_change_as_filed
  are EMPTY on every row; the source `change` column ('change'/'no change')
  is not present in any v2 column. Therefore: Assessor decision rows count
  in decision_row_count but are outcome UNMAPPED (never classified by
  inference from reason codes); WIN-share denominators include BOR-leg
  classified rows only; an `assessor_rows_unmapped` column carries the
  count. The Assessor leg's reduction behavior still enters G1 through
  reduction_by_owner.csv certified-stage dollars (value-derived, not
  decision-derived).
- Facts-only grep list applies (charge-inline, zero hits, never requoted in
  outputs). No characterization of any person, firm, or government body —
  including the Assessor and BOR; win/loss vocabulary is confined to the
  mechanical column name `outcome_class` and its three labels.

## GOALS (single micro-seat, dependency order)
- G1 OWNER APPEAL BEHAVIOR TABLE → owner_appeal_behavior.csv: for every
  owner string with >=1 decision row (joined via pin10+year): decision_row
  count; outcome_class counts (WIN/FLAT/LOSS); BOR-leg vs Assessor-leg
  split; certified-stage reduction dollars and events (from
  reduction_by_owner.csv); mailed-to-board dollars. Sorted by certified-stage
  reduction dollars descending. Full table, no threshold filtering in the
  artifact.
- G2 SYSTEMATIC-WIN FLAG → same file, column `systematic_flag`: the flag is
  MECHANICAL, thresholds declared here and nowhere else: systematic_flag =
  PASS iff decision_row_count >= 10 AND WIN share >= 0.5 of classified rows
  AND certified-stage reduction dollars > 0. Print the threshold line verbatim
  in the close report; count PASS/FAIL; a borderline report (WIN share
  0.4-0.5) is carried in a `near_threshold` column, never dropped.
- G3 PRACTITIONER ATTRIBUTION → practitioner_by_owner.csv: per owner string
  x practitioner (attorney_lastname + attorney_firmname verbatim for BOR
  rows; agent_name for Assessor rows), with decision-row counts and the
  outcome_class mix for that pair. Names verbatim from capture; a practitioner
  name never attributes to an owner without its decision rows.
- G4 PRACTITIONER OVERLAP → practitioner_overlap.csv: practitioner entities
  serving >= 3 DISTINCT owner strings; columns: practitioner (verbatim),
  role-class (attorney/agent as filed), distinct owner strings served,
  total decision rows, distinct pin10s. Purpose: the shared-professional-
  representation layer (facts only).
- G5 CLOSE REPORT → close-report-attr-behavior.md: per-goal DONE/NOT-DONE,
  AMBIGUITIES (both readings + reading taken), HANDOFF block (paths + sha256
  + row counts). INCREMENTAL WRITES MANDATED. No cost figures.

## ACCEPTANCE (each with falsifier)
- A1 sha verification table printed for all 5 inputs; STOP on mismatch.
  FALSIFIER: an input skipped.
- A2 every outcome_class derives from an exact source string (spot-check 10
  rows byte-equal to appeal_decisions-v2). FALSIFIER: any mapped string not
  byte-equal to a source value.
- A3 the systematic threshold line is printed verbatim and the flag is
  reproducible from the printed columns alone. FALSIFIER: a PASS row failing
  the printed rule; a filtered-out row (artifact must be full).
- A4 practitioner names verbatim (spot-check 5 pairs against capture rows).
  FALSIFIER: any altered or normalized name.
- A5 non-additivity declared on every aggregate sheet. FALSIFIER: a total
  presented as additive.
- A6 facts-only grep zero hits on all outputs. FALSIFIER: any hit.
- A7 boundary: writes ONLY inside attribution/behavior/. FALSIFIER: any file
  outside, or any git write.

## AMENDMENT RECORD 2026-11-24 (post judge-lens-1; findings M1-M8 folded)
- M1 (wording correction): the amendment's "outcome_status_as_filed and
  outcome_change_as_filed are EMPTY on every row" is corrected — measured:
  outcome_status_as_filed empty on 100% of rows BOTH legs; outcome_change_as_filed
  empty on all 120,697 BOR rows but populated on 34,560 of 42,070 Assessor rows
  ('closed' 34,468, 'closed pending c of e' 92) with DISPOSITION strings that
  carry no change-value token. The operative rule stands: no change value
  exists on the Assessor leg; Assessor rows outcome UNMAPPED.
- M2 (reporting requirement): G1 additionally carries
  `decisions_excluded_blank_owner` — the count of decision rows whose
  pin10-year has ONLY BLANK-status owner rows (judge-measured: 1,437), so
  decision_row_count reconciles against the 162,767 source rows.
- M3 (column named): G1/G2's "certified-stage reduction dollars" = the exact
  column `reduction_mailed_to_certified_dollars` (the D3 convention: the
  certified-stage delta is mailed minus certified). No other reading.
- M4 (events column named): G1's events = `reduction_events_total`
  (all stages, as named in reduction_by_owner.csv); the phrase "certified-
  stage events" is struck; no appeal_reductions.csv dependency.
- M5 (literal names): G3/G4 use the v2 header names verbatim:
  attorney_lastname_as_filed, attorney_firmname_as_filed,
  agent_name_as_filed.
- M6 (entity key defined): the practitioner entity is (a) BOR: the verbatim
  pair (attorney_lastname_as_filed, attorney_firmname_as_filed), output as
  two columns + a concatenated `practitioner_key` string; (b) Assessor:
  agent_name_as_filed. G4's >=3 threshold counts DISTINCT owner strings
  served by that entity key.
- M7 (role-class vocabulary): role-class derives from source_dataset
  (BOR -> attorney layer; ASSESSOR -> agent layer); the as-filed role code
  (attorney_code_as_filed: Attorney / Individual/Pro Se / Exempt) rides as
  its own verbatim column; rows with a blank practitioner field are
  UNATTRIBUTED and counted, never dropped.
- M8 (input cleanup): ownership_clusters.csv and appeal_reductions.csv are
  REMOVED from FROZEN INPUTS and from A1 (now 3 inputs: owner_year,
  reduction_by_owner, appeal_decisions-v2) — no goal consumed them and the
  cluster file has no owner-keyed join path.

## AMENDED ACCEPTANCE NOTE
A1's sha table covers the 3 remaining inputs; all other acceptance items
unchanged. The systematic_flag rule is unchanged except M3's named column.

## DISPATCH NOTE
Staged. Awaits the principal's explicit dispatch order (standing law
2026-11-24). On dispatch: per the validated launch pattern,
`cd ~/ward44-model && cmd -p --yolo --tools-all --max-turns 30 -m
deepseek/deepseek-v4.1-flash "$(cat attribution/CHARGE-ATTR-APPEAL-BEHAVIOR-v1.md)"
> logs/ATTR-BEHAVIOR.log`, then gate at disk before any downstream use.
