# JUDGE VERDICT — CHARGE-ATTR-CLUSTER-PORTFOLIO-v1

STATUS: pre-dispatch judgment (disk-only; NO network; ≤5 spot-verifies).
Judge date: 2026-11-25.
Charge under review: `attribution/analysis/CHARGE-ATTR-CLUSTER-PORTFOLIO-v1.md`
sha256 = `6b2634b1721d6fe9e5ae6f8d6081f845e4486d0687fe4235b43f8b061932fabe` — **MATCH** to pinned value.
First byte of charge: `#` (non-`---`) — **PASS** as declared.

## MANDATORY DATA-ACCESS TABLE — verified at disk

Every input path was opened and measured. Verdict: **all four inputs exist, all four sha256 match the pinned values, all row counts match after header subtraction, and every column each rule needs is present.**

| input | exists | sha256 | matches pin | measured data rows | claimed rows | needed columns present |
|---|---|---|---|---|---|---|
| `attribution/captures/e1-mailing-address-supplement.csv` | yes | `e1269fca…348af` | ✅ | 457,565 (wc 457,566−1; csv 457,565) | 457,565 | pin10✅ year✅ mail_address_full✅ mail_address_city_name✅ mail_address_zipcode_1✅ owner_address_full✅ |
| `dossier-2e/dossier-work/d-ownership/owner_year.csv` | yes | `ba217009…c3392` | ✅ | 407,797 | 407,797 | pin10✅ year✅ owner_name✅ owner_name_status✅ |
| `dossier-2e/dossier-work/d-ownership/appeal_reductions.csv` | yes | `525c5ef3…4e691` | ✅ | 405,582 | 405,582 | pin10✅ year✅ stage✅ reduction_dollars✅ reduction_events✅ |
| `attribution/analysis/top20-reductions-v2/artifact-register.csv` | yes | `f355e8b9…df805` | ✅ | 7 | 7 | pin10✅ year✅ |

Corroborating disk measurements (proper RFC-csv parse, not `-F,`; several fields are quoted and contain commas):
- E1: distinct pin10 = **5,133**; years 1999–2026; 6,429 rows with empty `mail_address_full`.
- owner_year: status counts **PRESENT 407,774 / BLANK 23**; **0** BLANK rows carry an owner, **0** non-BLANK rows carry an empty owner_name (R4 semantics hold); 39,209 distinct non-BLANK owner_name values.
- appeal_reductions: stages **MAILED 135,194 / CERTIFIED 135,194 / BOARD 135,194** (= 405,582 exactly, 3 rows per pin-year); **0** (pin10,year) with >1 CERTIFIED row.
- artifact-register: 7 rows = both Clark 2023 pins, VICTORIAN PL TH ASSOC 2024, EDDY HOMEOWNERS ASSN 2026, BROADWAY AND HARBOR LL 2022, DM REAL ESTATE HOLDING 2024, WELLINGTON MANOR CONDO 2024 — matches the charge's named rows; all 7 pin10s are inside the 5,133 universe and all 7 pin-years carry a CERTIFIED row.
- `|` never appears in any address field (0 rows) → R1's `|` concatenation key cannot collide.

---

## L1 — EXECUTABILITY (cap 35; chunked/stream processing): **PASS WITH REQUIRED AMENDMENT**

- Volume: actual input ≈ **1.271M data rows** (~161 MB across the three big files), not "~800k". Still comfortably streamable/two-pass in Python within a 35-turn cap; multiple passes for max-year then latest-key are cheap. No executability blocker from size.
- **R1 "latest-year row" is genuinely under-specified — material.** E1 is NOT one row per pin10-year: it runs up to **656 rows for a single (pin10, year)** (pin10 aggregates pin14 sub-rows). Consequently **1,034 pins carry ≥2 DISTINCT address keys inside their own latest year**. For those pins "its LATEST-year row" names no unique row; two implementers (or an implementer at different times) can select different latest-year keys and produce different `cluster_id`s, different cluster composition, and a different CLUSTERED-vs-SOLO census split. The charge must pin a deterministic tiebreak (e.g., modal key, then lexicographic min, or first-in-file — stated explicitly). 1,034/5,133 ≈ **20% of pins**, so this is not cosmetic.
- **R2 class definitions incomplete at the empty-key boundary.** 221 pins have an entirely empty latest-year key (`'||'`), of which only **165** are "all rows empty" (NO-ADDRESS by the letter of R2). The residual **56** pins are latest-empty but historically non-empty. Under R2's wording they neither satisfy NO-ADDRESS nor cleanly "SOLO-ADDRESS (unique key, non-empty)" — `'||'` is a non-empty string but an empty address. The rule set must state precedence (NO-ADDRESS before key-matching) and how these 56 are keyed.
- R2's "SUm to 5,133" is well-posed and reachable because the three classes do partition the 5,133 pins regardless of the above; the **count of each class** is what R1/R2 ambiguity perturbs, not the total.

*(continues below)*

## L2 — ACCEPTANCE INTEGRITY: **PASS (both acceptance checks mechanically checkable and robust)**

- **Class census (sum to 5,133, zero unclassified): mechanically checkable and robust.** Distinct pin10 is 5,133 in E1 and identically 5,133 in owner_year and appeal_reductions (set difference = 0 both directions). CLUSTERED ∪ SOLO-ADDRESS ∪ NO-ADDRESS partitions those pins, so "sum = 5,133, zero unclassified" is a pure deliverable arithmetic check. Caveat: the *split* between CLUSTERED and SOLO depends on L1's R1 tiebreak, but the *sum* does not.
- **Reduction reconciliation (delta 0): mechanically checkable and — importantly — INVARIANT to clustering.** Recomputed from disk: citywide CERTIFIED `reduction_dollars` = **914,693,536.00** over 135,194 pin-years; the 7 artifact **pin-YEARS** sum to **253,569,119.00**; reconcile target = **661,124,417.00**. Because every pin lands in exactly one cluster and each pin-year's certified dollars are summed exactly once, `sum(cluster totals)` must equal 661,124,417.00 no matter how pins are grouped. Delta-0 is therefore safely checkable from `cluster_portfolio.csv` + an independent recompute.
  - **Precision trap (watch-point, not a defect):** exclusion is at **pin10-YEAR**, as R5 states. Excluding the artifact **whole pins** (all years) instead yields 660,029,228.00 — a **1,095,189.00** error that would fire a spurious `RECONCILIATION-DELTA-STOP`. The seat must exclude exactly the 7 named pin-years.
- **"Deterministic re-run byte-identical" is well-defined** operationally, per project precedent (`close-top20-reductions-v2.md`, gate item 4: build re-executed to a clean scratch dir → outputs byte-identical). Note the nuance: byte-identical re-run of the *same* script is trivially well-defined even though R1 is under-specified; determinism-the-check will pass while the underlying cluster *choice* remains arbitrary. That is an L1 ambiguity, not an L2 defect.

## L3 — ATTRIBUTION / DATA SAFETY: **PASS with one false structural assumption flagged**

- All four input shas are pinned in the charge and independently confirmed at disk (see table). No retrieval is called for; the FIRST ACTION ("verify all four sha256 … STOP-and-report on mismatch") is sound and matches practice.
- The "one CERTIFIED row per pin10-year" claim is not merely trusted — the charge makes it a runtime **STOP-and-report** condition under R5. Independently verified: **0** duplicate CERTIFIED rows, 135,194 distinct CERTIFIED pin-years. Correct handling.
- `owner_year` BLANK semantics confirmed: 23 BLANK rows, all with empty owner_name; no BLANK row carries an owner. R4's `status != 'BLANK'` filter is safe.
- **Unpinned-and-false structural assumption:** the charge's "its LATEST-year row" presumes one E1 row per pin10-year. The data has up to 656 rows per pin10-year, and 1,034 pins have divergent keys within a single year (see L1). This assumption must be made explicit and resolved, not left implicit — otherwise the seat silently bakes an arbitrary choice into `cluster_id`.
- The 7 artifact pin-years are frozen and present in the certified universe, so the exclusion actually subtracts value (253.6M of 914.7M — a large but pinned concentration; not an error).

*(continues below)*

## L4 — BOUNDARY (R7 no-interpretation wall): **PASS with one boundary specification needed**

- The wall is sound in construction: clustering by **byte-exact** address key (no normalization/case-fold; `|` verified absent from fields), owner strings carried **exact and never resolved**, dedup only **within** a cluster, no cross-cluster variant merges, and an explicit "no beneficial-owner inference / no characterization" clause. All numbers-only, no editorial layer — consistent with R7.
- **R6 false-positive control is present and correct** and matches the skill precedent: the `^\d+ [NSEW ]` street-address-as-owner class is flagged (not filtered, not merged) and ranked alongside; independently measured 4,423 owner_name rows / 478 distinct match the pattern. This is the same address-derived-false-positive class the precedent close records ("substring CLARK" trap); the exact-string rule here is the right one.
- **A0 baseline present:** "First action (A0 baseline)" records full git HEAD + `git status --short` as the first file action — present.
- **Boundary gap to close:** the empty-key (`'||'`) group (56 non-NO-ADDRESS pins, carrying 3,837,595 non-artifact certified dollars; plus the 165 NO-ADDRESS pins at 311,005) would surface as a semantically-empty "address" cluster if left to the generic key rule. R7 should state that empty-key pins are *reported as empty/NO-ADDRESS*, never rendered as a real street-address cluster, and confirm all such pins still receive a `cluster_id` so no certified dollars fall out of the reconciliation.

## L5 — COORDINATION: **PASS**

- Single compute seat; GOAT-billed `cmd` lane; session persisted with `--no-session` prohibited; turn cap 35 stated. Consistent with the exempt/compute-only pattern.
- Outputs confined to their own directory `attribution/analysis/cluster-portfolio/` — verified this directory does **not** pre-exist → no collision with live artifacts. The R0 register and `top20-reductions-v2/` precedent exist and are untouched.
- Charge first byte is `#` (non-`---`) as declared. Repo-relative input paths resolve from repo root; the working-directory binding is implicit rather than an explicit `cd`/pwd assertion — minor, acceptable.
- Write-first checkpoint cadence and T1 burn-rate stop rule present; source-manifest note required. No git commits, no deletions, no network — all stated.

---

## AMENDMENTS REQUIRED (to reach a clean dispatch)

A1. **R1 tiebreak:** define the deterministic selection among multiple E1 rows in the latest year (and among ≥2 distinct latest-year keys, affecting 1,034 pins): e.g., "modal latest-year key; ties broken lexicographically ascending; full algorithm restated" — so `cluster_id` is uniquely determined by the charge, not by implementation choice.
A2. **R2/R3 empty-key + within-year handling:** state (a) class precedence (NO-ADDRESS before key-matching), (b) how the 56 latest-empty-but-not-all pins are keyed/classified, (c) whether within-year multiple keys count toward `multi_address_flag` (R3 currently says "across years" only), and (d) that every pin — including NO-ADDRESS — receives a `cluster_id` so the reconciliation cannot leak dollars.
A3. **Artifact exclusion granularity (precision):** reaffirm in R5 that exclusion is per **pin10-YEAR** (the 7 named rows, 253,569,119.00), never whole-pin (which would inject a 1,095,189.00 delta and a false STOP).

## FINAL VERDICT

Data-access table fully verified; all four shas and row counts exact; every needed column present; census sum and delta-0 reconciliation are mechanically checkable and robust; determinism is operationally well-defined. The blockers are specification-level (R1 tiebreak, empty-key class handling, artifact-exclusion precision), not data or feasibility — all correctable in-charge before dispatch.

DISPATCH-READY-WITH-AMENDMENTS
