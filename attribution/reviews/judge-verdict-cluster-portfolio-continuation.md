# JUDGE CONTINUATION VERDICT — CHARGE-ATTR-CLUSTER-PORTFOLIO-v1 (AMENDMENT-1 fold)

STATUS: continuation / pre-dispatch fold verification (disk-only; NO network; 3/3 spot-verifies used).
Judge date: 2026-11-25.
Prior verdict: `attribution/reviews/judge-verdict-cluster-portfolio.md` — DISPATCH-READY-WITH-AMENDMENTS (A1, A2, A3 required).
Reviewed text: `attribution/analysis/CHARGE-ATTR-CLUSTER-PORTFOLIO-v1.md`, measured sha256 = `dc2ee333e0b22440e97162b784035f3eeea7df4f304ad746655b9ee48ee6ba1e` — **MATCH** to the pinned superseded-text sha. (The prior verdict measured this path at `6b2634b1…`; the shift to `dc2ee333…` is consistent with AMENDMENT-1 having been folded into the same file.)
Repo HEAD at verification: `5163080f60b6ad12fcbfa798740ba52801bcc631`.

## Fold dispositions (one line per amendment)

- A1 — FOLDED-VERIFIED: AMENDMENT-1 A1 pins the R1 tiebreak exactly as required — latest year = max `year`; address key = MODAL key among that year's rows (most frequent); ties broken lexicographically ascending; "This algorithm is the only cluster_id determinant — no implementation choice." Basis reproduces on disk: 1,034/5,133 pins carry ≥2 distinct latest-year keys (measured 1,034), so the tiebreak is load-bearing and now uniquely fixes cluster_id.
- A2 — FOLDED-VERIFIED: AMENDMENT-1 A2 carries all five required folds verbatim — (a) class precedence NO-ADDRESS first (all-rows-empty `mail_address_full` → cluster_id `'NO-ADDRESS'`, carried into the reconciliation, never dropped); (b) a pin whose latest year is entirely empty-keyed falls back to the modal key of its latest NON-EMPTY year, and an empty key is NEVER rendered as a street-address cluster; (c) `multi_address_flag` counts DISTINCT keys across ALL of the pin's E1 rows (any year), printed as `address_key_count`; (d) every pin — including NO-ADDRESS — receives a `cluster_id`. Basis reproduces on disk: 165 all-empty (NO-ADDRESS), 221 entirely-empty-latest, 56 residual latest-empty-not-all; and of the 8 pins with mixed empty/non-empty latest-year rows, 0 have an empty modal key (measured), so A1's modal rule never emits `'||'` in a mixed latest year and A2(b)'s no-empty-street-cluster guarantee is operationally unconflicted.
- A3 — FOLDED-VERIFIED: AMENDMENT-1 A3 reaffirms exclusion at pin10-YEAR granularity — exactly the 7 named pin-year rows totalling 253,569,119.00; whole-pin exclusion injects a 1,095,189.00 error and a false RECONCILIATION-DELTA-STOP; "Exclusion is never whole-pin." Basis reproduces on disk: artifact pin-year sum 253,569,119.00; whole-pin sum 254,664,308.00; delta 1,095,189.00; citywide CERTIFIED 914,693,536.00; reconcile target 661,124,417.00; all 7 artifact pin-years present as CERTIFIED.

## Evidence (spot-verify budget: 3/3 used)

- SV1 (identity): `sha256sum attribution/analysis/CHARGE-ATTR-CLUSTER-PORTFOLIO-v1.md` = `dc2ee333…6ba1e`; AMENDMENT-1 section present with A1/A2/A3 text verbatim.
- SV2 (E1 structural counts, A1/A2 basis): rows 457,565; empty `mail_address_full` rows 6,429; distinct pin10 5,133; years 1999–2026 (28); all-empty-full pins 165; entirely-empty-latest pins 221; residual latest-empty-not-all 56; divergent latest keys ≥2 = 1,034; mixed empty/non-empty latest-year pins 8; mixed-with-empty-modal 0.
- SV3 (reduction/artifact totals, A3 basis): CERTIFIED rows 135,194; duplicate CERTIFIED pin-years 0; citywide CERTIFIED total 914,693,536.00; artifact rows 7; artifact pin-year sum 253,569,119.00; artifact whole-pin sum 254,664,308.00; whole-pin error 1,095,189.00; reconcile target 661,124,417.00.

## Mutual consistency

- A1 ↔ A2(a): A2(a) states explicit precedence ("NO-ADDRESS first"), so the all-empty pins take cluster_id `'NO-ADDRESS'` before A1's key selection — no conflict.
- A1 ↔ A2(b): A2(b) is the ordered carve-out for an entirely-empty latest year; the modal + lexicographic-ascending rule extends deterministically to the fallback year's modal selection. Deterministic, no implementation latitude.
- A2(b) global guarantee ↔ A1 modal: 0 measured pins have an empty modal key in a non-entirely-empty latest year (8 mixed, 0 modal-empty), so "empty key is NEVER rendered as a street-address cluster" is satisfiable and unconflicted.
- A2(c) ↔ R3 wording: R3 in the body says "across years"; AMENDMENT-1 A2(c) explicitly broadens to "across ALL of the pin's E1 rows (any year)". The operative amendment governs; no residual ambiguity.
- A3 ↔ R5: A3 reaffirms R5's pin10-YEAR exclusion with matching amounts; no conflict.
- A2(d) ↔ reconciliation: every pin (incl. NO-ADDRESS) receives a `cluster_id`, so every certified dollar lands in exactly one group and the delta-0 invariant is preserved.

All three folds land verbatim in the superseded text and are mutually consistent; every factual premise behind A1/A2/A3 reproduced exactly at disk within the 3-verify budget. No OPEN item remains.

DISPATCH-READY
