# VERIFY — SEAT TVR (independent verifier, integrated target-sheet model)

Charge: `target-sheet/CHARGE-TGT-MODEL-SYNTHESIS-v1.md`, sha16 `db683929980c903d`
(full `db683929980c903dfbdde5d6bfa2609517e0ef18f884185faf6fe0e7fc382d53`).
Gate A FIRST ACTION `sha256sum` MATCH (this seat re-ran it before any other action).

Lane/billing (verbatim, recorded here as instructed): this seat runs on the
opencode lane via OpenRouter, model `tencent/hy4-flash` (live-resolved at
dispatch; DB model field is billing truth). Not commandcode/GOAT, not Nous,
not Xiaomi local CLI.

## 1. DEPENDENCY GUARD (P11a precondition)

`target-sheet/model/close-TSY.md` exists and is complete; last line is the
completion marker `DONE-TSY`. Guard PASS — did not STOP.

## 2. TAINT RECEIPT (P11a — TNJ checks this)

- Re-derivation of P1 object register and P2 interface DAG from SOURCE files
  only (`FOLD-DEANON.md`, the four SELECTED candidates `representations-{TDS,
  THY,TMM,TMU}.md`, `CHARTER.md`), before opening ANY TSY artifact:
  **ts = 2026-11-29T00:16:28Z** (epoch 1795911388).
- First TSY artifact read (`close-TSY.md`, after the re-derivation above):
  **ts = 2026-11-29T00:16:41Z** (epoch 1795911401).
- Order: re-derivation (00:16:28Z) STRICTLY BEFORE first TSY read (00:16:41Z),
  gap 13 s. No TSY artifact was read before the re-derivation.

Independent re-derivation (from source, not copied from any builder artifact):

P1 register (8 objects): L1a SEED-CASCADE (TMM C1, graph diffusion), L1b
INSTITUTION-CAPACITY-SET (TMM C2, submodular set), L2 ROBUST-RECOURSE-PROGRAM
(TDS C1, two-stage stochastic program), L3a DAG-ID (THY C2, causal estimand
graph), L3b RIRD (THY C1, response-effect distribution), L3c PELM (THY C3,
proxy-error latent posterior), L4a DURABILITY-PRICING (objective term,
COALITION-DURABILITY lineage), L4b INTERMEDIATION-CAP (constraint, TMU C3
"no single intermediary may carry more than a declared share").

P2 DAG: composition L3 (measurement) → L2 (commitment) → L1 (spine) → L4
(critique, REPORTING-ONLY within a run). L4 weights are principal INPUT, never
re-fit from L2 costs; L2 ambiguity set frozen before sensitivity sweep.
Acyclic (topological witness L3a,L3b,L3c,L2,L1a,L1b,L4a,L4b).

## 3. RE-RUN RESULTS (all against the delivered IR, sha `e5b6d6e7…`)

`verify-model.py` (375 lines, 1,499 words, 16,233 bytes, sha256
`394746d04cf7e2b5d787e38d5ffcc792a04f78c965ee40d50256090f005aa786`)
re-runs every check locally; result: **47 / 47 checks PASS, 0 FAIL**.

- **P1 register ↔ IR bidirectional**: all 8 re-derived rows match
  `metadata.object_register` by id/object/frame; every row carries ≥1 IR
  component; each substantive IR symbol (cascade_reach, theta_floor,
  lambda_durability, share_cap, cvar_alpha, tau_halfwidth, pelm_reliability,
  adjustment_set_size, cascade_reach_prior, backdoor_admissible,
  intermediation_ceiling, causal_identification) is mapped.
- **P2 DAG acyclicity**: Kahn topological sort over the declared 8-node /
  8-edge graph completes with all 8 nodes; composition order
  L3→L2→L1→L4; L4a/L4b reporting-only with zero outgoing edges; witness equals
  recomputed order.
- **`--action validate` re-run** (local CLI subprocess, NO-FETCH): exit 0,
  status **PASS**, 170 checks = 168 PASS + 2 UNVERIFIED (the two objective
  equations, no declared unit — by design) + 0 FAIL. No suppressed check.
- **Determinism**: in-memory recompute of `make_ir` reproduces the delivered
  `model-ir.json` byte-for-byte (`e5b6d6e71899298d3bcb5a094f35edb0de17e1b977
  60a3eeef658b81095091b9`); two build-only rebuilds were byte-identical to
  that value (≤2 builds cap respected; determinism.json builds=2).
  Canonical bytes: JSON `sort_keys` + 10-digit float repr + `allow_nan=False`;
  seed 20271103 pinned.
- **58-mark TESTABLE inventory**: `build_inventory()` asserts 58; per-source
  TMM 20 / TDS 12 / THY 12 / TMU 12 + 2 declared TESTABLE alternatives = 58;
  all 58 have non-empty `maps_to` and all 58 mark ids appear as mapping rows
  in `model-spec.md` §8 (quantity → IR quantity, gap → declared gap).
- **Sensitivity, 3 pinned instrument vectors** (recomputed via `allocate`):
  V1 λ-low J=704.029 (report 704.029), V4 κ-active J=524.363 (report 524.363),
  V5 plank-1 emphasis J=532.203 (report 532.203); V0/V1/V4/V5 are pairwise
  non-collinear (no scalar multiples, distinct zero patterns) and give 4
  distinct outputs; Σ hours = 837.019 conserved per vector. Axes spanned:
  λ low/high, κ inactive/active, plank-emphasis rotation.
- **P10 output schema / no ranking**: build source contains none of
  `sorted(`, `argsort`, `argmax`, `rank(`, `sort_values`, `.order(`,
  `nlargest`; `policy_object.ordinal_output=false`, allocation keyed by
  `precinct_id_fixed_roster_order`; outputs = allocation / sensitivity_surface
  / uncertainty_intervals over the 5-component instrument vector.
- **R-B3**: every allocation table key set equals the 21 precinct ids
  (`44001…44021`, regex `440\d{2}`), fixed roster order; no voter/person name
  token in any allocation table.
- **Unit audit**: grep of symbol units = 21 dimensionless symbols (1 state
  `s_ambiguity` + 20 parameters) = 21 `dimensionless_audit` rows with
  non-empty reasons; equality PASS.
- **Capacity-conservation falsifier**: ONE budget B = 837.019 h;
  Σ L1 = Σ committed = 837.019 h, double-spend = 0; per-precinct allocated
  hours ≤ cap_share×B (0.15 B); all three falsifier conditions false.
- **Hand-rolled correlated propagation re-sweep (P8)**: re-ran
  `build_model.prior_widening` with seed 20271103; monotonic widening
  1.5304 ≤ 3.0272 ≤ 4.6100 ≤ 6.1543 reproduces the reported widths
  (merge−1 → baseline → split+1 → split+2); `monotone_widening = True`.
  Correlated propagation is declared hand-rolled; TVR re-sweep line present.

NO-FETCH absolute: zero network requests by this seat; axiomize used only as
a local subprocess (`~/tools/axiomize-venv/bin/axiomize`).

## 4. VERDICT

Independent re-derivation (pre-TSY-read) and full re-run concur with the
delivered model on every checked axis: register↔IR bidirectional match, DAG
acyclicity, validate/units/sensitivity/inventory/determinism/export evidence,
capacity conservation, R-B3, and structural no-ranking. No blocking finding.
Concur: **SOUND-WITH-AMENDMENTS** (carried limits as in TSY close — ecological
inference, faction strawman, declared priors, provisional 2026,
estimate-priced volunteer hours, hand-rolled prior-widening).

## 5. METERING (opencode DB, MEASURED — DB-at-fold authoritative)

- session id: `ses_ddb57e4ebffeq6BkC6cPhuQyR2`; title `SEAT-TVR-or`;
  model `tencent/hy4-flash` (DB model field = billing truth); provider
  `openrouter`.
- usage.costUsd: **0.010150559499999996** (`session.cost`, MEASURED from
  opencode DB — never estimated).
- tokens: input 96,182 / output 10,376 / reasoning 13,867 /
  cache_read 2,252,032 / cache_write 0.
- close snapshot: 2026-11-29T00:23:00Z. DB-at-fold figure is authoritative;
  post-close drift is expected and re-trued at fold, never guessed here.
- `verify-model.py` and this close hash is non-circular and recorded at fold.

<!-- COMPLETION MARKER — LAST LINE — -->
DONE-TVR
