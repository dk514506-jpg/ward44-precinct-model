JUDGE REVIEW BRIEF — CHARGE-ATTR-TOP20-REDUCTIONS-v1 (light pre-dispatch pass)

You are an independent judge on a DIFFERENT model family than the seat that
will execute this charge. Review the charge for dispatch-readiness. Verdict
vocabulary: DISPATCH-READY / DISPATCH-READY-WITH-AMENDMENTS / NOT-READY.

CHARGE UNDER REVIEW: attribution/CHARGE-ATTR-TOP20-REDUCTIONS-v1.md
(read it first; it is self-contained)

DATA-ACCESS TABLE (author-precomputed; spot-verify at most 3, then trust —
do NOT re-derive the rest; hard per-lens turn budget below):
- dossier-2e/dossier-work/d-ownership/reduction_by_owner.csv
  sha256 da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948
  39,209 rows. Headers (verbatim, author-measured at disk 2026-11-25):
  owner_name, pin10_count, pin10_year_count, first_year, last_year,
  source_count, mailed_value_sum, certified_value_sum, board_value_sum,
  total_dollars_reduced_all_stages, reduction_mailed_to_certified_dollars,
  reduction_certified_to_board_dollars, reduction_mailed_to_board_dollars,
  reduction_events_total, largest_single_reduction_dollars,
  increase_dollars_total, zero_baseline_pin14_total, contribution_count.
- dossier-2e/dossier-work/d-ownership/owner_year.csv
  sha256 ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392
  407,797 rows, 5,133 distinct pin10. Headers begin: pin10, year, owner_name,
  mail_name, owner_name_raw, mail_name_raw, owner_name_status,
  mail_name_status, pin14_count, source_rows, mail_name_variants, first_row_id.

REVIEW LENSES (in order; write the verdict file INCREMENTALLY — create it
with the header first, append each lens section on completion, so a cap or
signal death leaves completed lenses at disk):
- L1 ACCEPTANCE INTEGRITY: does every A-item have a workable falsifier? Is
  A3 (#1 row = column MAX) reproducible from the frozen table alone? Is A2
  (exactly 20 rows) compatible with tie-handling as specified?
- L2 METHOD MECHANICALITY: are R1-R6 executable with zero judgment calls?
  Specifically: (a) the R3 cluster signature uses five columns — is
  byte-identical across all five a sound proxy for the co-owner-cluster
  signature cited in attribution/behavior/close-report-attr-behavior.md
  (read that file's relevant section)? (b) is R5's street-pattern screen
  defined precisely enough to be mechanical?
- L3 BOUNDARY: does the charge avoid re-deriving from the decision capture
  and avoid address-clustering scope creep? Any non-goal leak?
- L4 DATA SAFETY: facts-only exposure — any characterization language risk
  in deliverable formats? Zero-hit grep list inheritance adequate?
- L5 EXECUTABILITY: turn cap 12 realistic for 2 CSVs + close + sha verify?

RULES: facts only in your verdict; every factual claim about files must
carry path+line or measurement; max 3 disk spot-verifies total beyond the
read of the charge and the close report; append-only verdict file; close
marker "JUDGE VERDICT COMPLETE" as the file's last line.

VERDICT FILE (write-first, absolute path):
/home/greenknight/ward44-model/attribution/reviews/judge-verdict-attr-top20-v1.md
