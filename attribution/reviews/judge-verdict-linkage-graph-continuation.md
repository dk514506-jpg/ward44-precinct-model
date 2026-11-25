# JUDGE VERDICT — CHARGE-ATTR-LINKAGE-GRAPH-v1 CONTINUATION (AMENDMENT-1 fold verification)

Continuation seat: verifies the AMENDMENT-1 folds in the amended charge against the prior
verdict (attribution/reviews/judge-verdict-linkage-graph.md, DISPATCH-READY-WITH-AMENDMENTS).
This file is the ONLY artifact written by this review.

Mandate pin: amended text attribution/analysis/CHARGE-ATTR-LINKAGE-GRAPH-v1.md, sha256
ac097b4767ec22455cb473ad34ce2298b9c650b1e7a450a30efd2cc84412a5b5 — RECOMPUTED AT DISK,
MATCHES exactly (spot-verify 1/5). Amended text is 200 lines = the 164-line reviewed body
+ blank line + the 36-line AMENDMENT-1 section; body content matches every passage the
prior verdict quoted (R1–R6, census, acceptance, shared rules, cost gate all verbatim-intact).

Hard-rule ledger: NO new disk measurements beyond spot-verifies of prior findings.
1/5 used (the mandated sha256 recompute above). Two verification READS of already-cited
artifacts (no measurement): (a) gated close-cluster-portfolio.md — confirms precondition
linchpin discharged (below); (b) gated CHARGE-ATTR-LAWSON-RECORD-v1.md R2 — confirms the
A1 regex reference resolves (below). Budget 4/5 unspent. No git write, no deletion, no
charge/dispatch/manifest/capture artifact touched.

Fold-fidelity standard: every element of each prior pin carried, none changed in meaning;
fold-via-appended-amendment-section is the governing convention (body text intentionally
left intact).

## FOLD LINES (one per amendment)

- A1 (R2 ADDR-EXACT triple derivation): FOLDED-VERIFIED — all elements carried: E6 titles via LAWSON-RECORD R2's amended regex (reference RESOLVES against the gated LAWSON R2 AMENDMENT-1 A-REGEX: case-insensitive, separate street-name/suffix groups, printed suffix-normalization map applied both sides identically, failures counted never guessed); E3 `address` + owner_year `property_address` to the SAME (number, direction, street-name-token-excluding-type-suffix) shape, case-insensitive — parenthetical verbatim; per-row parse_ok flag; per-source failure counts in the census; failures counted, never guessed.
- A2 (R2 CLUSTER-CO-ADDRESS row shape): FOLDED-VERIFIED — verbatim: one row per cluster for ALL clusters (singletons included); source_ref = cluster_id; target_ref = member owner-string set (non-BLANK owner_year strings of member pins), deduped, sorted ascending, '|'-joined; evidence_row_id = cluster_id. Fits the pair-shaped edges.csv schema (edge_type,source_ref,target_ref,evidence_row_id); the '|'-join governs edges.csv only and does not conflict with cluster_portfolio.csv's own '; ' owner_names join (different deliverable, both pinned); non-BLANK/sorted-ascending matches the gated close's recorded owner_names definition.
- A3 (R3 event keying + R5 sequences): FOLDED-VERIFIED — all five sub-clauses carried: (a) E2 dual emission (LOBBYIST string AND RECIPIENT string); (b) E6 events attach to the row's own extracted title entity (introductionDate; split-failed rows counted, no event); (c) E7 events attach to node strings exactly matching `filingSponsor` (case-insensitive; non-matching rows counted, no events invented); (d) appeal_reductions events reach entity strings ONLY via the owner_year (pin10, year) join — one event per (owner string, reduction row) incidence, multiplicity carried, never resolved, event_row_id = composite (pin10, year, stage) — columns present per prior data-access table (pin10, year, stage; no id column — exactly the LENS 2 gap this closes); (e) R5 owner_sequence_change per pin10, year-ascending NON-BLANK sequence (BLANK rows excluded), counting adjacent-row string changes.
- A4 (Census parse-failure accounting): FOLDED-VERIFIED — parse-failure accounting added: E6 title split-failure count with the judge basis carried verbatim (276/318 titles match neither split marker) + ADDR-EXACT parse-failure counts for E3 and owner_year (both sources named). Recorded residual, judged non-material: the prior A4's auxiliary "+ marker counts" print item is not carried; the required figure (the failure count — the prior verdict's stated rationale) is pinned with its measured basis, marker values remain pinned in the prior verdict (41 ' to provide' / 1 ' for TIF' / 0 both / 276 neither / 0 blank), successes are implied (318 − 276 = 42 = the E6-TITLE-ENTITY node count the node census already checks), and no acceptance check references marker counts — no seat-level latitude remains.
- R-1 (split tie-break): FOLDED-VERIFIED — "earliest occurrence of either marker", moot-on-corpus basis carried (0 both-marker titles measured).
- R-2 (e1 role): FOLDED-VERIFIED — e1's role in the input table is provenance/source_datasets only; no deliverable consumes an e1 column (resolves the prior "state or drop" disjunction by stating).
- R-3 (E3/E5 lat/lon wording): FOLDED-VERIFIED — R4's wording is scope-only: E3 in this charge; E5 named for the map-pipeline follow-on (E5 not an input here).
- R-4 (close documents node_id + WEAK orientation): FOLDED-VERIFIED — close file documents node_id construction and NAME-EXACT-WEAK orientation: lexicographic by (node_type, entity_string) — prior suggestion adopted as the pinned orientation, giving the gate's sample-recompute its join key.
- R-5 (llc_suffix_flag): FOLDED-VERIFIED — case-insensitive, stated explicitly in the amendment (amendment-governs convention, same as R-3).

## MUTUAL CONSISTENCY

- One BLANK convention at three uses: A2's non-BLANK owner set ≡ A3(e)'s BLANK-excluded sequences ≡ gated cluster-portfolio owner_names definition (status!='BLANK'). Consistent.
- One triple derivation feeds R2 ADDR-EXACT, A4's ADDR-EXACT failure counts, and R4's geography table. Consistent.
- A3(d)'s composite (pin10, year, stage) event_row_id fills the prior LENS 2 "no id column" gap exactly as pinned; multiplicity-carried incidence keeps the gate's evidence-resolution a pure join.
- R3 body's event_date list (contribution_date / date_issued / introductionDate / year for reductions) covers every dataset A3 keys, including E7 (introductionDate + filingSponsor columns confirmed in the prior data-access table). Consistent.
- No fold contradicts the body text it amends; the amendment section explicitly dates and scopes itself (judge folds A1–A4 + R-1..R-5, 2026-11-25).

## PRECONDITION STATUS

The prior verdict verified the precondition MECHANISM with its linchpin pending ("the gated close WILL pin the shas"). Now discharged: close-cluster-portfolio.md on disk is GATED (VERDICT: CLUSTERS-CLEAN; GATE PASS commit 13974e2 in history) and its deliverable-sha table pins pin10_cluster_map.csv (e0186d2c…) and cluster_portfolio.csv (b76b51ee…) full-length — exactly the values the linkage charge's first-action sha check verifies against. DISPATCH IS NO LONGER BLOCKED by the precondition; the first-action verification remains the seat's own gate at launch.

## OVERALL

All nine folds (A1–A4, R-1..R-5) verified — every element of every prior pin carried, none altered in meaning, all mutually consistent, and both cross-references (LAWSON R2 amended regex; gated cluster-portfolio sha pins) resolve at disk. The charge dispatches on the principal's explicit order.

DISPATCH-READY
