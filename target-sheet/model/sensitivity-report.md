# SENSITIVITY REPORT — Integrated Target-Sheet Model (regenerated 2026-11-29)

Regenerated after a PRINCIPAL INSTRUMENT CHANGE to the institution category
priors: Residential 18→6, Ward 15→8 (declared priors, not measured — the
principal repriced residential associations and the incumbent ward office).
Seed 20271103. Full per-precinct values in `exports/sensitivity-surface.json`.
No ranking: allocations keyed by precinct id in roster order, non-ordinal.

## 1. Surface (hours; scalars are reporting indices, not scores of targets)

| vector | durability-adjusted J | CVaR lower | min share | max share | total hours |
|---|---|---|---|---|---|
| V0-baseline | 549.071 | 305.049 | 0.04254 | 0.05800 | 837.019 |
| V1-lambda-low | 729.141 | 400.992 | 0.04365 | 0.04976 | 837.019 |
| V2-lambda-high | 352.018 | 202.346 | 0.03959 | 0.07989 | 837.019 |
| V3-kappa-inactive | 557.181 | 308.813 | 0.03746 | 0.06838 | 837.019 |
| V4-kappa-active | 542.583 | 302.038 | 0.04660 | 0.04970 | 837.019 |
| V5-plank1-emphasis | 549.156 | 305.146 | 0.04245 | 0.05799 | 837.019 |
| V6-plank5-emphasis | 549.307 | 305.199 | 0.04247 | 0.05799 | 837.019 |
| V7-cap-tight | 562.110 | 312.293 | 0.04254 | 0.05800 | 837.019 |

## 2. Local sensitivity (one-at-a-time at baseline)

| perturbation | ΔJ | Δ CVaR lower |
|---|---|---|
| cap_minus_0p1 | +0.000 | +0.000 |
| cap_plus_0p1 | +0.000 | +0.000 |
| kappa_minus_0p1 | +1.622 | +0.753 |
| kappa_plus_0p1 | -1.622 | -0.753 |
| lambda_minus_0p1 | +30.686 | +16.255 |
| lambda_plus_0p1 | -28.326 | -14.961 |
| plank1_rotate | +0.042 | +0.048 |

Reading: baseline J 549.1; lambda 0→1.5 moves J 729→352 (52% cost); the discount direction is unchanged by the repricing. Total hours conserved at 837.0.
