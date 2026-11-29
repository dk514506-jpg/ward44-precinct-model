# SENSITIVITY REPORT — Integrated Target-Sheet Model (SEAT TSY)

Seed 20271103. Surface and local sensitivities are hand-rolled in
`build_model.py` (§AXIOMIZE item 5 declared choice), over the P10 5-component
instrument vector. Full per-precinct values are in
`exports/sensitivity-surface.json`; this report summarises. No target, plank,
bloc, or precinct is ranked. Allocations are keyed by precinct id in fixed
roster order and are non-ordinal.

## 1. Vectors (non-collinear by construction)

| vector | planks (w1..w5) | λ | κ | share cap | α |
|---|---|---|---|---|---|
| V0 baseline | .20 .20 .20 .20 .20 | 0.5 | 0.5 | 0.5 | 0.10 |
| V1 λ-low | equal | 0.0 | 0.5 | 0.5 | 0.10 |
| V2 λ-high | equal | 1.5 | 0.5 | 0.5 | 0.10 |
| V3 κ-inactive | equal | 0.5 | 0.0 | 0.5 | 0.10 |
| V4 κ-active | equal | 0.5 | 0.9 | 0.5 | 0.10 |
| V5 plank-1 emphasis | .40 .15 .15 .15 .15 | 0.5 | 0.5 | 0.5 | 0.10 |
| V6 plank-5 emphasis | .15 .15 .15 .15 .40 | 0.5 | 0.5 | 0.5 | 0.10 |
| V7 tight cap | equal | 0.5 | 0.5 | 0.2 | 0.10 |

V1/V2 vary λ, V3/V4 vary κ from inactive to active, V5/V6 rotate plank
emphasis, V7 exercises the intermediation ceiling. No vector is a scalar
multiple of another.

## 2. Surface (hours; scalars are reporting indices, not scores of targets)

| vector | durability-adjusted J | CVaR lower | min share | max share | total hours |
|---|---|---|---|---|---|
| V0 | 532.126 | 295.553 | 0.04201 | 0.05919 | 837.019 |
| V1 | 704.029 | 387.043 | 0.04312 | 0.05071 | 837.019 |
| V2 | 345.466 | 198.462 | 0.03906 | 0.08156 | 837.019 |
| V3 | 541.829 | 300.043 | 0.03640 | 0.07075 | 837.019 |
| V4 | 524.363 | 291.961 | 0.04650 | 0.04993 | 837.019 |
| V5 | 532.203 | 295.645 | 0.04192 | 0.05918 | 837.019 |
| V6 | 532.355 | 295.699 | 0.04194 | 0.05917 | 837.019 |
| V7 | 544.762 | 302.571 | 0.04201 | 0.05919 | 837.019 |

Reading: raising λ from 0 to 1.5 moves J from 704 to 345 and reshapes the
allocation (max share 0.051 → 0.082), because durability pricing penalises
precincts with thin institutional coverage. Removing the κ floor (V3) widens
the share range (0.036–0.071); a near-full floor (V4) compresses it
(0.047–0.050) at a J cost of about 8.0. Plank rotation (V5/V6) moves J by less
than 0.3 because the declared plank affinity is a second-order gain over the
reach/demand base; it still changes per-precinct allocation, so plank weights
are not inert. A tighter intermediation cap (V7) raises J slightly by
reducing the declared coordination overhead. Capacity is exactly conserved in
every vector (837.019 h).

## 3. Local sensitivity (one-at-a-time at baseline)

| perturbation | ΔJ | ΔCVaR | Δ min share | Δ max share |
|---|---|---|---|---|
| λ +0.1 | −30.868 | −16.330 | +0.0004 | +0.0018 |
| λ −0.1 | +30.868 | +16.330 | −0.0004 | −0.0018 |
| κ +0.1 | −2.048 | −0.948 | +0.0011 | −0.0023 |
| κ −0.1 | +2.048 | +0.948 | −0.0011 | +0.0023 |
| cap +0.1 | +0.000 | +0.000 | 0.0000 | 0.0000 |
| cap −0.1 | +0.000 | +0.000 | 0.0000 | 0.0000 |
| plank-1 rotate | +0.038 | +0.046 | −0.00004 | −0.00000 |

Signs are stable around the baseline: λ is the dominant instrument for the
durability-adjusted objective, κ is the distributional control, and plank
weights act at the margin. The cap term is piecewise (it binds only below the
declared routed share), which is why ±0.1 at 0.5 is exactly flat.

## 4. Capacity conservation under sweep

Every vector satisfies Σ allocated hours = Σ committed hours = B = 837.019 h,
double-spend = 0. The sweep therefore does not create a parallel spend pool.

## 5. Use

The principal supplies weights; this report shows how quantities respond. It
does not recommend a vector, and no ordinal target is emitted.
