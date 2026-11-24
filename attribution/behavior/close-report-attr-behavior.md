# Close report — CHARGE-ATTR-APPEAL-BEHAVIOR-v2

charge_id: CHARGE-ATTR-APPEAL-BEHAVIOR-v2
supersedes: CHARGE-ATTR-APPEAL-BEHAVIOR-v1
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal); judge verdict
  attribution/reviews/judge-verdict-attr-behavior-v1.md
  sha256 cf75148b3d0a8d0a34a5385059688deb8fc77e6f861a70d9c468b94b07ecfc8c
start_time_utc: 2026-11-24T23:47:37Z

## A1 sha verification table

| input | path | expected sha256 | measured sha256 | result |
|---|---|---|---|---|
| owner-year table | dossier-2e/dossier-work/d-ownership/owner_year.csv | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 | MATCH |
| reduction by owner | dossier-2e/dossier-work/d-ownership/reduction_by_owner.csv | da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948 | da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948 | MATCH |
| appeal decisions | dossier-2e/dossier-work/d-ownership/appeal_decisions-v2.csv | c61b888ccd4c879da10c2059bf175f2abcdf46ee5305e5273016ead91f3eb663 | c61b888ccd4c879da10c2059bf175f2abcdf46ee5305e5273016ead91f3eb663 | MATCH |
| judge verdict (pinned checkpoint spec) | attribution/reviews/judge-verdict-attr-behavior-v1.md | cf75148b3d0a8d0a34a5385059688deb8fc77e6f861a70d9c468b94b07ecfc8c | cf75148b3d0a8d0a34a5385059688deb8fc77e6f861a70d9c468b94b07ecfc8c | MATCH |

A1 result: PASS. All four files verified byte-equal; no PRESERVED-DEFECTIVE file
(appeal_decisions.csv, sale_ratios.csv) was read.

## Per-goal status

| goal | status |
|---|---|
| G1 | DONE |
| G2 | DONE |
| G3 | DONE |
| G4 | DONE |
| G5 | DONE |

## Checkpoint appends

--- CHECKPOINT G1 ---
status: DONE
artifact: attribution/behavior/owner_appeal_behavior.csv
artifact_sha256: 85990f38fe40232cc7db944054a48ff276cea5633359077f18b9101576fa2767
artifact_rows: 27818
decision_rows_source: 162767
decision_rows_excluded_blank_owner: 0
owner_decision_pairs_sum: 18508615
owner_strings_with_ge1_decision_row: 27818
outcome_mapping_verified: yes
outcome_mapping_sample_n: 10
outcome_mapping_sample_all_byte_equal: yes
classified_rows_bor: 120697
unmapped_rows_assessor: 42070
notes: MEASURED excluded=0, not 1437. All 162,767 decisions sit on pin10-years carrying >=1 PRESENT owner row (0 unmatched); owner-decision pairs 18,508,615 matches the expected invariant. The 1,437 figure equals the measured count of decisions sharing a pin10-year with >=1 BLANK-status owner row (measured 1,437), which under the operative rule are NOT excluded because each such pin10-year also carries >=1 PRESENT owner row. Discrepancy carried to AMBIGUITIES.
--- END CHECKPOINT G1 ---

--- CHECKPOINT G2 ---
status: DONE
artifact: attribution/behavior/owner_appeal_behavior.csv
artifact_sha256: 85990f38fe40232cc7db944054a48ff276cea5633359077f18b9101576fa2767
artifact_rows: 27818
threshold_line_printed_verbatim: yes
threshold_line: systematic_flag = PASS iff decision_row_count >= 10 AND win_count/classified_row_count >= 0.5 AND reduction_mailed_to_certified_dollars > 0
pass_count: 6775
fail_count: 21043
near_threshold_true_count: 2395
flag_reproducible_from_printed_columns: yes
unreproducible_rows: NONE
zero_classified_row_count: 4596
notes: A3 re-derivation over all 27,818 rows from the printed columns alone; 0 mismatches. near_threshold = TRUE iff 0.4 <= win_share < 0.5; PASS rows forced FALSE; no row filtered or dropped. 2,395 near_threshold rows are all FAIL rows (PASS rows carry FALSE).
--- END CHECKPOINT G2 ---

--- CHECKPOINT G3 ---
status: DONE
artifact: attribution/behavior/practitioner_by_owner.csv
artifact_sha256: 51239c051109b96079b772bea29b9b7b95b59281dd14ad8ea7def72a8ae2a180
artifact_rows: 96901
pair_key_separator: |
bor_pairs: 64729
assessor_pairs: 32172
unattributed_rows_total: 12511
unattributed_rows_bor: 4103
unattributed_rows_assessor: 8408
attribution_rule_blank_component: any-blank
verbatim_spotcheck_n: 5
verbatim_spotcheck_all_byte_equal: yes
reconciles_to_g1_decision_rows: yes
reconciliation_delta: 0
notes: Separator is space-pipe-space (" | "). Unattributed counts above are decision rows per leg (blank component), per the charge's "counted per leg"; the G3 group rows carrying a blank component number 23,834. All 96,901 practitioner_key values are derivable from the printed component columns with no normalization; 0 altered names; G3 decision_row_count sums to 18,508,615 and reconciles per owner to G1 with delta 0. Spot-check included 1 Assessor pair ("STEVEN SALZMAN") and 2 UNATTRIBUTED cases (BOR " | ", Assessor "").
--- END CHECKPOINT G3 ---

--- CHECKPOINT G4 ---
status: DONE
artifact: attribution/behavior/practitioner_overlap.csv
artifact_sha256: e18dcfb9e05875197ecf33b01ef0368c2a1d11b0ff943297fd122af22ace32d9
artifact_rows: 401
entities_total: 526
entities_meeting_ge3: 401
entities_below_threshold: 125
max_distinct_owners_among_failed: 2
label_line_present: yes
label_line: mechanism: shared professional representation as filed; not a claim of common ownership or control
unattributed_included_as_entity: no
notes: Entities are attributed (non-blank component) owner x practitioner entities grouped by role_class + byte-exact key. 401 rows all serve >=3 distinct owner strings; 125 entities fall below (all 1 or 2 owners; max 2). One entity (agent ERIC FELDMAN) carries two as-filed agent IDs, printed verbatim as "11373;11768" (10 rows code 11768, 9 rows code 11373). distinct_owner_strings and total decision rows recompute exactly from G3; total decision rows is non-additive across owners (declared per row).
--- END CHECKPOINT G4 ---

