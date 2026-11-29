# UNCERTAINTY REPORT — Integrated Target-Sheet Model (SEAT TSY)

Seed 20271103; 200 samples; 50 temporal points; quantiles q0.025 / q0.5 /
q0.975. Source: axiomize `--action uncertainty` (STOCHASTIC family), 200/200
successful samples, 0 failed. Full machine-readable output in
`exports/uncertainty-intervals.json`.

## 1. Declared distributions

Parameter uncertainty is declared on the 21 first-stage commitment targets
`target_h_<precinct>` as independent Normal(mean = baseline hours,
std = 2% of the mean, bounded at 0), propagated through the
conservation-preserving commitment dynamics. The resulting HDI95 is over the
terminal allocation per precinct. The scenario/ambiguity dimension is carried
separately by `s_ambiguity` (diffusion 0.02); it does not move the hours
budget. Numerical error is kept separate (same-seed replay, tolerance 1e-6,
error 0.0) and is not folded into these intervals.

## 2. HDI95 per precinct (hours)

| precinct | lo95 | median | hi95 | width |
|---|---|---|---|---|
| 44001 | 38.615 | 39.873 | 41.058 | 2.443 |
| 44002 | 35.520 | 36.751 | 37.974 | 2.454 |
| 44003 | 34.707 | 35.828 | 37.228 | 2.521 |
| 44004 | 36.313 | 37.450 | 38.696 | 2.383 |
| 44005 | 39.097 | 40.188 | 41.448 | 2.351 |
| 44006 | 37.084 | 38.348 | 39.457 | 2.373 |
| 44007 | 37.821 | 39.010 | 40.188 | 2.368 |
| 44008 | 37.259 | 38.643 | 39.920 | 2.661 |
| 44009 | 35.821 | 37.053 | 38.287 | 2.466 |
| 44010 | 36.924 | 38.358 | 39.612 | 2.688 |
| 44011 | 45.456 | 46.956 | 48.271 | 2.814 |
| 44012 | 38.432 | 39.737 | 41.028 | 2.595 |
| 44013 | 38.437 | 39.763 | 40.821 | 2.384 |
| 44014 | 37.123 | 38.367 | 39.727 | 2.604 |
| 44015 | 38.635 | 40.148 | 41.506 | 2.871 |
| 44016 | 45.239 | 46.683 | 48.254 | 3.014 |
| 44017 | 37.862 | 39.139 | 40.272 | 2.410 |
| 44018 | 36.705 | 38.122 | 39.194 | 2.489 |
| 44019 | 46.855 | 48.322 | 49.939 | 3.084 |
| 44020 | 37.248 | 38.735 | 39.730 | 2.482 |
| 44021 | 38.711 | 39.958 | 41.136 | 2.425 |

All 21 intervals are bounded, non-degenerate, and sum-compatible with the single
volunteer-hour budget in expectation; the interval is a decision aid, never a
score of a person or bloc. `44008` carries the estate's registered/ballots
anomaly flag and `44004`/`44008` the 2025-recut APPROX flag in the scenario
prior; these are carried, not smoothed.

## 3. P8 prior-widening test (±1 footprint merge/split)

Declared hand-rolled correlated check (the CLI correlated surface is not
assumed): E_prior support is perturbed from one merge (−1) through baseline,
to one and two splits (+1, +2). Each level re-derives the allocation and
re-propagates 400 seeded draws. Intervals must widen monotonically or the
propagation is decorative.

| level | prior mode | support factor | mean interval width |
|---|---|---|---|
| merge_minus1 | merge two footprints | 0.5 | 1.530 |
| baseline | declared E_prior | 1.0 | 3.027 |
| split_plus1 | split one footprint | 1.5 | 4.610 |
| split_plus2 | split two footprints | 2.0 | 6.154 |

Monotone widening: **PASS** (1.530 ≤ 3.027 ≤ 4.610 ≤ 6.154). TVR re-sweep
line: re-run `build_model.prior_widening` with the same seed and compare the
four widths; any non-monotone result is a FAIL.

## 4. Separation and limits

Parameter (this report) / numerical (0.0 replay error) / aleatoric
(`s_ambiguity`) / model-structural and data components are reported separately
by the engine. The intervals are conditional on the declared priors (G1, G3,
G4, G5); they do not assert measured voter response, and they do not turn any
interval into a ranking.
