# WALL SCAN — CHARGE-ATTR-ANA-GRAPH-AUDIT-v1

Method: read-only exact-string membership comparison. Node keys = `nodes.csv`
`entity_string`; edge keys = `source_ref`, `target_ref` and each `|`-split
CLUSTER member token. Barred strings are loaded from the named source columns
and never emitted; only counts appear below. E15 full column census (8,713 rows)
and E5 all 15 contact-name columns (18,336 rows) are a superset of the required
sample; D2 both contributor files (187 + 0 donor rows) are scanned in full.
W-3 is a header-token + exact-value grep over the six deliverable CSVs; the
permitted `appeal_reductions` event dataset is excluded from the rate/success
annotation definition, as AMENDMENT-2 bars E22 rates and appeal-success annotations.

- E15 respondents: source_rows_scanned=8713; distinct_barred_strings=4325;
  node_key_matches=215; edge_key_matches=215; result=FAIL.
- E5 contact names: source_rows_scanned=18336; distinct_barred_strings=16718;
  node_key_matches=1018; edge_key_matches=970; result=FAIL.
- D2 donor strings: source_rows_scanned=187; distinct_barred_strings=150;
  node_key_matches=2; edge_key_matches=0; result=FAIL.
- W-3 E22/appeal-success annotation hits: headers+values=0; by_file={}; result=PASS.

W-1 total key matches = 2418 — FAIL
W-2 total key matches = 2 — FAIL
W-3 total annotation hits = 0 — PASS

Diagnostic breakdown (counts only; no barred string emitted):
- E15 respondents: 594 whole-field strings match OWNER node keys (594 also match edge keys);
  1,325 pipe-delimited tokens match OWNER node keys and edge keys.
- E5 contact-name columns: 2,125 source-row/column occurrences match node keys
  (LICENSE-NAME 115, OWNER 1,968, LOBBYIST 38, RECIPIENT 4 distinct-string attributions);
  1,974 match edge keys.
- D2 donors: 2 donor rows match LICENSE-NAME node keys; 0 match edge keys.
- W-1/W-2 figures above count distinct barred strings, so they are lower than the
  row-occurrence diagnostics; every figure is a membership count only.

WALL SCAN VERDICT: WALL-FAIL-STOP
