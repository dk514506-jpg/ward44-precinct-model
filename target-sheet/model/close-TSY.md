# CLOSE — SEAT TSY (synthesis-architect + builder)

Charge: `CHARGE-TGT-MODEL-SYNTHESIS-v1.md`, sha16 `db683929980c903d`
(full sha256 `db683929980c903dfbdde5d6bfa2609517e0ef18f884185faf6fe0e7fc382d53`);
Gate A FIRST ACTION `sha256sum` MATCH.

Lane/billing (verbatim): this seat runs on the opencode lane via OpenRouter,
model `deepseek/deepseek-v4.1-flash-1017` (live-resolved 2026-11-28). Not
commandcode/GOAT, not Nous, not Xiaomi local CLI.

Session title: `SEAT-TSY-or` (opencode DB session
`ses_ddb5faabaffeyYsN8FxZ8Zy5U0`, provider openrouter).

## DELIVERED

Under `target-sheet/model/`: `model-spec.md`, `model-ir.json`,
`build_model.py`, `sensitivity-report.md`, `uncertainty-report.md`,
`run-record/` (run record, determinism receipt, CLI invocation log, requests),
`exports/` (json export, portable-bundle-v1, sensitivity surface, uncertainty
intervals, manifest), this close. `DONE-TSY` is the last line.

## ARCHITECTURE

P1 register: all 8 objects present, each mapped to explicit IR components in
both directions (L1a SEED-CASCADE, L1b INSTITUTION-CAPACITY-SET, L2
ROBUST-RECOURSE, L3a DAG-ID, L3b RIRD, L3c PELM, L4a DURABILITY-PRICING, L4b
INTERMEDIATION-CAP). P2 interface DAG: L3→L2→L1→L4, reporting-only L4, with a
topological acyclicity witness. IR family elected **STOCHASTIC**, schema 1.0,
per B8, keeping `--action uncertainty` reachable. One volunteer-hour budget
B = 837.019 h; allocated = committed = 837.019 h; double-spend = 0.

## EVIDENCE

- `--action validate`: **PASS** (170 checks; 2 objective equations UNVERIFIED by
  design because an objective has no unit; no FAIL).
- `--action uncertainty`: **PASS**, 200/200 samples, 0 failed, seed 20271103,
  HDI95 for all 21 precincts. P8 prior-widening monotone: 1.530 ≤ 3.027 ≤ 4.610
  ≤ 6.154.
- `--action numerical-verify`: **PASS**, tolerance 1e-6, same-seed replay error
  0.0.
- `--action export`: json and portable-bundle-v1 both **PASS**.
- Determinism: two build-only rebuilds byte-identical; `model-ir.json` SHA-256
  `e5b6d6e71899298d3bcb5a094f35edb0de17e1b97760a3eeef658b81095091b9`.
- Inventory: 58/58 TESTABLE marks mapped (TMM 20 / TDS 12 / THY 12 / TMU 12 + 2
  alternatives); dimensionless audit 21/21 symbols.
- Sensitivity: 8 non-collinear vectors span λ low/high, κ inactive/active,
  plank rotation, tight cap; full per-precinct surface in `exports/`.
- Heavy gate: exactly 2 `--approve-heavy` invocations on the delivered IR
  (uncertainty, numerical-verify), each justified in `run-record/run-record.json`.
  Two additional pre-build contract probes ran on a throwaway 1-state scratch
  fixture, not on the delivered IR; recorded as `interface_probes`.
- Read discipline: 6 declared MAY-READ estate files, receipts with row counts
  and hashes; `vp1-assessed-panel.csv` never read; 0 FORBIDDEN reads; NO-FETCH
  absolute (0 network events); axiomize used only as local subprocess.
- No-ranking: allocation keyed by precinct id in fixed roster order; no
  ordinal-reduction token over allocation keys in the build; output is
  non-ordinal. R-B3 holds (no person/voter named).

## CARRIED LIMITS

Ecological risk at precinct grain; faction taxonomy is an accepted strawman;
network edges and org capacities are declared priors (G1/G2); volunteer-hour
coefficients are estimates (G3); 2026 figures provisional (G6); latent/proxy
objects are priors with declared unblock routes; prior-widening propagation is
hand-rolled with a TVR re-sweep line. The model is an instrument, not a verdict.

## METERING (opencode DB, MEASURED — DB-at-fold authoritative)

- session: `ses_ddb5faabaffeyYsN8FxZ8Zy5U0`; title `SEAT-TSY-or`;
  model `deepseek/deepseek-v4.1-flash-1017`; provider `openrouter`.
- usage.costUsd: **0.078622116** (`session.cost`, measured; not estimated).
- tokens: input 111,318 / output 36,474 / reasoning 32,846 /
  cache_read 6,777,472 / cache_write 0.
- Close snapshot taken 2026-11-29 00:13:38 UTC; post-close drift is expected and
  re-trued at fold, never guessed at close-authoring alone.
- Deliverable hashes are in `exports/manifest.json`; the close hash is
  non-circular and recorded at fold.

<!-- COMPLETION MARKER — LAST LINE — -->
DONE-TSY
