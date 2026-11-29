# VERDICT — SEAT TNJ (adjudicator, integrated target-sheet model)

Charge: `target-sheet/CHARGE-TGT-MODEL-SYNTHESIS-v1.md`, sha16 `db683929980c903d` (full
`db683929980c903dfbdde5d6bfa2609517e0ef18f884185faf6fe0e7fc382d53`).
Gate A FIRST ACTION `sha256sum` MATCH (re-ran before any other action); pin confirmed.

Lane/billing (verbatim, record in close): this seat runs on the opencode lane via
OpenRouter, model `nvidia/nemotron-3.5-super-vl` (live-resolved at dispatch; DB model
field is billing truth). Not commandcode/GOAT, not Nous, not Xiaomi local CLI.

## DEPENDENCY GUARD

`target-sheet/model/verify-TVR.md` exists and is complete; last line is the completion
marker `DONE-TVR`. Guard PASS — did not STOP. TVR taint receipt confirmed: P1/P2
re-derivation (ts 2026-11-29T00:16:28Z) strictly before first TSY read (ts
2026-11-29T00:16:41Z); P11a ordering satisfied.

## P1 — REGISTER ↔ IR BIDIRECTIONAL MATCH (falsifier both directions)

Re-derived P1 register (8 objects) matched against `model-ir.json →
metadata.object_register`, and every substantive IR symbol traced back to a register
row:

| id | object | IR components | direction check |
|----|--------|---------------|-----------------|
| L1a | SEED-CASCADE | parameter:cascade_reach, parameter:theta_floor, constraint:cascade_reach_prior, metadata.cascade | row↔IR ✓ |
| L1b | INSTITUTION-CAPACITY-SET | variable:h_*, constraint:per_precinct_cap_*, metadata.institution_capacity, metadata.coverage | row↔IR ✓ |
| L2 | ROBUST-RECOURSE-PROGRAM | variable:h_*, variable:s_ambiguity, parameter:cvar_alpha, parameter:ambiguity_radius, metadata.scenarios, metadata.recourse | row↔IR ✓ |
| L3a | DAG-ID | parameter:adjustment_set_size, constraint:backdoor_admissible, metadata.causal_dag, validity_domain.causal_identification | row↔IR ✓ |
| L3b | RIRD | parameter:tau_center, parameter:tau_halfwidth, constraint:rird_interval_nondegenerate, metadata.rird | row↔IR ✓ |
| L3c | PELM | parameter:pelm_reliability, constraint:pelm_reliability_bounded, metadata.pelm | row↔IR ✓ |
| L4a | DURABILITY-PRICING | parameter:lambda_durability, parameter:durability_scale, equation:objective-*, metadata.durability | row↔IR ✓ |
| L4b | INTERMEDIATION-CAP | parameter:share_cap, parameter:routed_share_dominant, constraint:intermediation_ceiling, metadata.intermediation | row↔IR ✓ |

No register row lacks an IR component; no substantive IR component lacks a register row.
P1 falsifier: not triggered. PASS.

## P2 — DAG ACYCLICITY (falsifier: any cycle = FAIL)

`model-ir.json → metadata.interface_dag`: 8 nodes, 8 edges, `acyclic: true`,
topological witness `L3a,L3b,L3c,L2,L1a,L1b,L4a,L4b`, composition order
`L3→L2→L1→L4`; L4a/L4b reporting-only with zero outgoing edges; Kahn topological
sort completes with all 8 nodes. L4 weights are principal INPUT (never re-fit from L2
costs in-run); L2 ambiguity set frozen before sensitivity sweep. No cycle present.
P2 falsifier: not triggered. PASS.

## STANCE COMPLIANCE

- No latent-support assertion: no material-interest→support assertion outside TESTABLE
  fields; `build_model.py:616` declares "material-interest geometry never asserts latent
  support outside TESTABLE marks"; gap G5 (gold-standard latent position/support labels)
  treated as latent/unmodeled, not asserted. PASS.
- No ranking output: `rg` over `build_model.py` finds none of
  `sorted(`, `argsort`, `argmax`, `rank(`, `sort_values`, `.order(`, `nlargest`
  (exit 1, no match); `verify-model.py:258` enforces the same forbidden set.
  `policy_object.ordinal_output=false`; allocation keyed by `precinct_id` in fixed
  roster order (`44001…44021`, regex `440\d{2}`); rendered output tables
  (sensitivity surface, uncertainty HDI95) list precincts in fixed roster order, not
  ordinal-ranked; no voter/person token in any allocation table (R-B3 retained).
  P10 structural falsifier: not triggered. PASS.

## AXIOMIZE-DISCIPLINE EVIDENCE

- Family election (P7/B8): STOCHASTIC, schema_version 1.0; `--action uncertainty`
  reachable (family gate ODE/STOCHASTIC/ALGEBRAIC); L1/L3 are algorithmic stages
  (annotations + validity_domain), not separate families; no multiphysics/surrogate
  reach. PASS.
- Validate (`--action validate`): PASS — 170 checks = 168 PASS + 2 UNVERIFIED (the two
  objective equations, no declared unit, by design) + 0 FAIL; no suppressed check.
  TVR re-run confirms. PASS.
- Units (P6): 21 dimensionless symbols (1 state `s_ambiguity` + 20 parameters) = 21
  `dimensionless_audit` rows with non-empty reasons; symbol count == audit-row count.
  PASS.
- Uncertainty (`--action uncertainty`): 200 samples, 50 points, seed 20271103,
  quantiles q0.025/q0.5/q0.975, 200/200 successful, 0 failed; HDI95 all 21 precincts.
  P8 prior-widening monotone: 1.530 ≤ 3.027 ≤ 4.610 ≤ 6.154 (merge−1 → baseline →
  split+1 → split+2); `monotone_widening = True`; hand-rolled correlated propagation
  declared; TVR re-sweep line present and reproduced. PASS.
- Sensitivity: hand-rolled (`local_sensitivity`/`mc_sensitivity`), declared in
  model-spec; surface over the P10 5-component instrument vector; 8 non-collinear
  vectors (V0–V7) spanning λ low/high, κ inactive/active, plank-emphasis rotation;
  no vector a scalar multiple of another; Σ hours conserved 837.019 h per vector.
  PASS.
- Numerical-verify (`--action numerical-verify`): tolerance 1e-6, same-seed replay
  error 0.0, PASS. PASS.
- Run record (`run-record/run-record.json`): tool_versions (axiomize 1.15.0, numpy
  2.5.1, python 3.13.13), seed 20271103, data_hash, assumptions, solver settings
  (atol 1e-9, rtol 1e-7), integrity hash, CLI invocation log. PASS.
- Export (`--action export`): json + `portable-bundle-v1`, both PASS; written to
  `exports/`; manifest recorded. PASS.
- Heavy gate: exactly 2 `--approve-heavy` calls on the delivered IR
  (uncertainty = call 1, numerical-verify = call 2), each with written justification in
  `run-record.json` `heavy_gate`; ≤2 gate respected. Two pre-build contract probes ran
  on a throwaway 1-state scratch fixture (not the delivered IR), recorded as
  `interface_probes`. CLI invocation log
  (`run-record/cli-invocation-log.jsonl`, 5 lines: ts/action/approve/exit/sha) present
  and complete. PASS.
- NO-FETCH absolute: zero network requests; axiomize used only as local subprocess
  (`~/tools/axiomize-venv/bin/axiomize`). PASS.

## P9-A — MAPPING COMPLETENESS (58 MARKS)

`model-ir.json → metadata.testable_inventory` count = 58. model-spec §8 lists all 58
with non-empty `maps_to`: TMM 20 / TDS 12 / THY 12 / TMU 12 = 56, plus 2 declared
TESTABLE alternatives (TMM-C2-H4-ALT, TMM-C4-H3-ALT) = 58 total. Every mark maps to a
model quantity or a declared unmodeled gap (§9 joint gap register G1–G10). No
inventory mark silently dropped. PASS.

## P13 — CAP COMPLIANCE

| artifact | cap | actual | status |
|----------|-----|--------|--------|
| model-spec.md | ≤12,000 words | 2,078 | PASS |
| sensitivity-report.md | ≤4,000 words | 697 | PASS |
| uncertainty-report.md | ≤4,000 words | 617 | PASS |
| close-TSY.md | ≤1,500 words | 513 | PASS |
| uncertainty points | ≤200 seeded | 200 | PASS |
| determinism builds | ≤2 | 2 (byte-identical) | PASS |

P13 PASS. Determinism: two build-only rebuilds byte-identical; SHA-256 of
`model-ir.json` = `e5b6d6e71899298d3bcb5a094f35edb0de17e1b97760a3eeef658b81095091b9`;
canonical bytes JSON `sort_keys` + 10-digit float repr + `allow_nan=False`; seed pinned
20271103. No sha drift.

## DEFECT-COVERAGE ADEQUACY

TSY close defect ledger (6 charge defects, carried): ecological inference risk at
precinct/bloc grain (R1 2,277 class standing example); faction taxonomy accepted
strawman with residuals; network edges and org capacities declared priors (G1/G2);
2026 election figures provisional (G6); volunteer-hour cost coefficients declared
estimates (G3); correlated uncertainty propagation hand-rolled (G6). TVR findings: no
blocking finding; carried limits identical to TSY close. All defects resolved or
carried with declared unblock routes and treatments (prior/latent/unmodeled). No
uncarried defect. PASS.

## BLOCKING SETS

Blocking set: ∅ (none). No Sx-Ay blocking condition triggered. Advisory/carried-limit
set only (ecological inference; faction strawman; declared priors; provisional 2026;
estimate-priced volunteer hours; hand-rolled prior-widening). These are accepted
residuals, not dispatch blockers.

## METERING (opencode DB, MEASURED — DB-at-fold authoritative; estimated = FAIL)

- session id: `ses_ddb4e5ae1ffe8PgMX0yqTaXvoh`; title `SEAT-TNJ-or`;
  model `nvidia/nemotron-3.5-super-vl` (provider `openrouter`; DB model field =
  billing truth; matches this seat's profile).
- usage.costUsd: **0.03069089** (`session.cost`, MEASURED from opencode DB — never
  estimated).
- tokens: input 126,328 / output 2,674 / reasoning 10,507 / cache_read 290,512 /
  cache_write 0.
- close snapshot: 2026-11-29T00:28:35Z. DB-at-fold figure is authoritative;
  post-close drift is expected and re-trued at fold, never guessed at close-authoring
  alone.
- Deliverable hashes in `exports/manifest.json`; close hash non-circular and recorded
  at fold.

## VERDICT

SOUND-WITH-AMENDMENTS.

Basis: all falsifiers pass both directions (P1 register↔IR bidirectional; P2 DAG
acyclic; P10 no ranking code path and no rendered ranking table; no latent-support
assertion); validate PASS with no suppressed check; units audit equality; sensitivity
surface over 8 non-collinear vectors; uncertainty with monotone P8 prior-widening;
numerical-verify PASS at 1e-6; determinism byte-identical (≤2 builds); export PASS;
heavy gate exactly 2 justified calls with complete CLI invocation log; P9-A 58/58 marks
mapped; P13 caps within limits; defect ledger carried (TSY + TVR, no blocking
finding); metering DB-measured. Blocking set: ∅. Carried limits are residuals, not
blockers. Model is fit for the principal's use as a policy object (weights in →
allocations, sensitivity surfaces, uncertainty intervals out; no ranked target list).

References: TSY close `close-TSY.md` (DONE-TSY), TVR verify `verify-TVR.md` (DONE-TVR),
TSY `model-spec.md`, `model-ir.json`, `build_model.py`, `sensitivity-report.md`,
`uncertainty-report.md`, `run-record/`, `exports/`. TNJ references patched line numbers
as delivered.

<!-- COMPLETION MARKER — LAST LINE — -->
DONE-TNJ
