---
charge_id: CHARGE-ATTR-APPEAL-BEHAVIOR-v2
supersedes: CHARGE-ATTR-APPEAL-BEHAVIOR-v1 (judge-reviewed; the v1 AMENDMENT
  RECORD and the judge verdict are retained as provenance; v1 is superseded,
  not deleted)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal); judge verdict
  attribution/reviews/judge-verdict-attr-behavior-v1.md sha
  cf75148b3d0a8d0a34a5385059688deb8fc77e6f861a70d9c468b94b07ecfc8c — verdict
  DISPATCH-READY-WITH-AMENDMENTS; this v2 integrates every prescribed edit
  (R1-R4, B1-B8, C1-C6, D1-D7, E1-E4, F1-F4). Status: STAGED — dispatch
  awaits the principal's explicit order.
stage: /home/greenknight/ward44-model/attribution/behavior/
model: deepseek/deepseek-v4.1-flash, cmd -p --yolo --tools-all (GOAT lane)
cap: 40 turns (judge-prescribed F1)

## FROZEN INPUTS (verify every sha FIRST ACTION; mismatch = STOP, report
NOT-DONE. Paths relative to /home/greenknight/ward44-model. THREE inputs —
the judge's M8/R1 removed ownership_clusters.csv and appeal_reductions.csv
as consumed-by-no-goal.)

| input | path | sha256 |
|---|---|---|
| owner-year table | dossier-2e/dossier-work/d-ownership/owner_year.csv | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 |
| reduction by owner | dossier-2e/dossier-work/d-ownership/reduction_by_owner.csv | da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948 |
| appeal decisions | dossier-2e/dossier-work/d-ownership/appeal_decisions-v2.csv | c61b888ccd4c879da10c2059bf175f2abcdf46ee5305e5273016ead91f3eb663 |

PRESERVED-DEFECTIVE READ PROHIBITION (A1-class falsifier on breach):
dossier-2e/dossier-work/d-ownership/appeal_decisions.csv and sale_ratios.csv
are superseded by their -v2 files and must never be read.

## INHERITED RULES (do not re-derive; STRUCK phrases are struck)
- Owner attribution convention (D3 §6): a pin10-year's outcome attributes to
  EACH non-blank owner string on record at that pin10-year; the 23
  BLANK-status owner rows are excluded AND counted; 1,437 decision rows sit
  on pin10-years whose only owner rows are BLANK (judge-measured) and drop
  out of G1-G3 — G1 carries `decisions_excluded_blank_owner` so
  decision_row_count reconciles: 162,767 source − 1,437 excluded = 161,330
  distinct decisions attributable to >=1 non-blank owner; the owner-level
  decision_row_count sums to 18,508,615 owner-decision pairs and is
  NON-ADDITIVE across owners (declared on every aggregate output, G1/G3/G4).
- Outcome mapping (BOR leg ONLY, closed over three source strings, no
  normalization): outcome_result_as_filed 'Decrease'->WIN, 'No Change'->FLAT,
  'Increase'->LOSS; the literal UNMAPPED label applies to every Assessor-leg
  row (42,070; the v2 capture carries no change value — judge-verified) and
  to any BOR row whose string is not one of the three (measured: 0).
- Practitioner entity key is BYTE-EXACT (no normalization, no casing change,
  no whitespace collapse; no output string altered): BOR = the verbatim pair
  (attorney_lastname_as_filed, attorney_firmname_as_filed) joined by the
  separator ' | ' into `practitioner_key`, with BOTH component columns
  printed in G3/G4; Assessor = agent_name_as_filed alone. Any blank
  component in the entity pair => the row is UNATTRIBUTED (any-blank rule):
  UNATTRIBUTED rows are CARRIED in G3 with their decision-row counts,
  counted per leg in the close report, and EXCLUDED from the G4 entity set.
  The as-filed role code (attorney_code_as_filed: Attorney /
  Individual/Pro Se / Exempt) rides verbatim as its own column.
- Facts-only grep list (charge-inline, zero hits, never requoted in
  outputs): [gentrif, corrupt, pay-to-play, kickback, upscale, displac,
  speculat, patronage, shady, scheme, "tied to", "linked to", "bought the
  alderman", capture]. No characterization of any person, firm, or
  government body — including the Assessor and BOR. The ONLY win/loss
  vocabulary permitted in any output is the three outcome_class values
  (WIN/FLAT/LOSS); the words "win" and "loss" elsewhere in this charge are
  references to that label set, not a second vocabulary.

## GOALS
- G1 → owner_appeal_behavior.csv, one row per owner string with >=1 decision
  row (join on pin10+year). Literal columns: owner_name; decision_row_count;
  win_count; flat_count; loss_count; classified_row_count (= WIN+FLAT+LOSS,
  BOR-leg classified rows only); unmapped_count; assessor_rows_unmapped;
  bor_row_count; assessor_row_count; decisions_excluded_blank_owner
  (constant); reduction_mailed_to_certified_dollars;
  reduction_events_total; reduction_mailed_to_board_dollars;
  systematic_flag; near_threshold; first_year; last_year. Sorted by
  reduction_mailed_to_certified_dollars descending. FULL table — no
  threshold filtering.
- G2 → systematic_flag and near_threshold columns on the same file. The
  threshold line, printed verbatim in the close report AND carried as the
  rule text: systematic_flag = PASS iff decision_row_count >= 10 (tested on
  ALL-leg owner decision rows) AND win_count/classified_row_count >= 0.5
  (denominator = BOR-leg classified rows only) AND
  reduction_mailed_to_certified_dollars > 0. An owner with
  classified_row_count = 0 has an undefined share, fails the >= 0.5 test,
  and is counted FAIL. near_threshold is a boolean column on every row,
  TRUE iff 0.4 <= win_share < 0.5; PASS rows carry near_threshold FALSE;
  the column filters nothing and drops no row. Re-derive every flag from
  the printed columns alone before G3 (A3 reproducibility check).
- G3 → practitioner_by_owner.csv, one row per owner string x practitioner
  entity (per the byte-exact key above). Literal columns: owner_name;
  source_dataset; attorney_lastname_as_filed; attorney_firmname_as_filed;
  attorney_code_as_filed; agent_name_as_filed; practitioner_key;
  role_class (BOR->attorney layer / ASSESSOR->agent layer, as filed);
  decision_row_count; win_count; flat_count; loss_count; unmapped_count;
  classified_row_count. NO shares printed. UNATTRIBUTED rows carried and
  reconciled per owner against G1.
- G4 → practitioner_overlap.csv, one row per practitioner entity serving
  >= 3 DISTINCT owner strings. Literal columns: practitioner_key;
  attorney_lastname_as_filed; attorney_firmname_as_filed;
  agent_name_as_filed; role_class; role_code_as_filed (verbatim, including
  Individual/Pro Se and Exempt); distinct_owner_strings; total decision
  rows; distinct pin10s; label_line (constant, below). ALSO reported in the
  close report: the count of entities BELOW the >=3 threshold and the
  largest distinct-owner count among failed entities. REQUIRED LABEL LINE,
  carried in the artifact and the close report verbatim:
  mechanism: shared professional representation as filed; not a claim of
  common ownership or control
- G5 → close-report-attr-behavior.md: per-goal DONE/NOT-DONE, declared
  gaps, AMBIGUITIES (both readings + reading taken), HANDOFF block (paths +
  sha256 + row counts). WRITTEN INCREMENTALLY per the CHECKPOINTS below.

## MANDATORY PER-GOAL APPEND CHECKPOINTS (judge F2/F3, binding)
FIRST FILE ACTION: write a stub close report (charge id, start time, A1 sha
placeholder, five goals marked NOT-STARTED) so a cap-hit always leaves state
at disk. Then append the CHECKPOINT blocks after each goal, exactly as
specified (path, section, and block text are pinned):

| checkpoint | pinned spec (read and follow verbatim) |
|---|---|
| G1 owner join + outcome mapping | attribution/reviews/judge-verdict-attr-behavior-v1.md, Lens 5, CHECKPOINT G1 block |
| G2 flag computation | same file, CHECKPOINT G2 block |
| G3 practitioner pairs | same file, CHECKPOINT G3 block |
| G4 overlap counts | same file, CHECKPOINT G4 block |
| G5 incremental close sections | same file, CHECKPOINT G5 block (one section per append, never assemble-and-write-once) |

The pinned file's sha is stated in the header above; a mismatched sha
STOPs the charge. Each checkpoint reports status/artifact/sha/rows plus the
block's own census fields; expected values are printed in the blocks
(decisions_excluded_blank_owner expected 1,437; unmapped_rows_assessor
expected 42,070 — report measured values, never tuned).

## ACCEPTANCE (each with falsifier)
- A1 sha verification table printed for all 3 inputs; STOP on mismatch.
  FALSIFIER: an input skipped; any sha not byte-equal to the table; any
  read of a PRESERVED-DEFECTIVE file.
- A2 every mapped string is byte-equal to a source value, AND every BOR-leg
  row carrying an exact mappable string is mapped, AND every Assessor-leg
  row is UNMAPPED. Spot-check 10 rows drawn from BOR-leg rows carrying an
  exact mappable string (byte-equal); print the count showing all 42,070
  Assessor rows UNMAPPED. FALSIFIER: any mapped string not byte-equal to a
  source value; any unmapped mappable BOR row; any classified Assessor row.
- A3 systematic_flag reproducible from the printed columns alone.
  FALSIFIER: a PASS row failing the printed rule; a FAIL row satisfying
  it; a filtered-out row; a near_threshold TRUE row outside 0.4-0.5.
- A4 practitioner names verbatim (spot-check 5 pairs byte-equal to capture
  rows, including at least one Assessor pair and one UNATTRIBUTED case).
  FALSIFIER: any altered or normalized name; any dropped name; any
  practitioner_key not derivable from the printed component columns.
- A5 non-additivity declared on G1, G3 AND G4 outputs. FALSIFIER: a total
  presented as additive; a missing declaration on any of the three sheets.
- A6 facts-only grep zero hits on all outputs, RUN ONLY after every
  expected output file exists and is non-empty (removes the empty-output
  vacuous pass). FALSIFIER: any hit; a grep run over a missing/empty file.
- A7 boundary with check procedure: at close, print a scoped listing of
  attribution/behavior/ (names, byte sizes, sha256) and state that no file
  outside it was created or modified; the dispatcher's log redirection to
  logs/ is outside the seat's write scope and not a violation; prohibited
  git writes are add/commit/push/checkout/switch/restore/reset/stash/clean/
  rm/config mutation, while read-only inspection (git status --porcelain,
  git diff) is permitted and is the recommended boundary evidence;
  create-but-do-not-modify-or-delete for pre-existing files; only the five
  named output paths may be written; no scratch or temporary file in the
  stage directory (intermediates live in /tmp); this charge file is
  read-only to the seat — contradictions are reported in the close report's
  AMBIGUITIES section, never corrected on disk. FALSIFIER: any file outside
  scope; any prohibited git write; any scratch file in the stage directory.

## NON-GOALS
No retrieval; no new captures; no messaging or characterization; no edits to
any existing artifact; no cost figures.

## DISPATCH NOTE
Staged. Awaits the principal's explicit dispatch order (standing law
2026-11-24). On dispatch: `cd ~/ward44-model && cmd -p --yolo --tools-all
--max-turns 40 -m deepseek/deepseek-v4.1-flash "$(cat
attribution/CHARGE-ATTR-APPEAL-BEHAVIOR-v2.md)" > logs/ATTR-BEHAVIOR.log`,
then gate at disk (including the checkpoint blocks' expected values and
A7's scoped listing) before any downstream use.
