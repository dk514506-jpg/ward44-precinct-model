# MODEL SPEC — Integrated Target-Sheet Model (SEAT TSY)

Charge: `target-sheet/CHARGE-TGT-MODEL-SYNTHESIS-v1.md`
Pin: sha16 `db683929980c903d` — full sha256
`db683929980c903dfbdde5d6bfa2609517e0ef18f884185faf6fe0e7fc382d53`.
Gate A: FIRST ACTION `sha256sum` MATCH, 2026-11-28.

Lane/billing (verbatim): this seat runs on the opencode lane via OpenRouter,
model `deepseek/deepseek-v4.1-flash-1017` (live-resolved 2026-11-28). Not
commandcode/GOAT, not Nous, not Xiaomi local CLI.

Role: policy object, never verdict. Principal weight vector in → allocation
quantities, sensitivity surfaces, uncertainty intervals out. No ranked target
list is produced, and no ordinal reduction over allocation keys exists.

## 1. READ DISCIPLINE RECORD (P12)

MUST-READ (all matched): this charge; `representations-panel/fold/FOLD-DEANON.md`;
`representations-{TDS,THY,TMM,TMU}.md`; `CHARTER.md`; KNOWLEDGE-MAP Layers A–B;
the QA fold (blocking set B1–B9) and the REPRESENTATIONS charge §DATA BINDING.

MAY-READ — 6 estate files, DECLARED BEFORE READING (skeleton written first):

| # | path | rows | bytes | sha256 (first 16) |
|---|---|---|---|---|
| 1 | tables/w44_precinct_master.csv | 21 | 11,419 | `56bf77016501732a` |
| 2 | tables/w44_institutions.csv | 42 | 10,601 | `a89ca175cfee844c` |
| 3 | tables/w44_acs_precincts.csv | 21 | 4,331 | `2b0836ce72ab3c9a` |
| 4 | tables/swing_bch_to_surcharge.csv | 21 | 1,170 | `c2734142ca1e7389` |
| 5 | tables/turnout_2026_precincts.csv | 1,291 city / 21 ward | 27,227 | `30833e4000aeb5da` |
| 6 | attribution/captures/transit-v1/t1-pin-station-distance.csv | 5,133 (streamed) | 1,333,443 | `3b9caf6ab3e09061` |

Measured deltas declared, not reconciled: institutions = 42 file rows (panel
prose says 41); t1 = 5,133 data rows after 4 comment lines (prose 5,137);
turnout = 1,291 city rows, 21 Ward-44 rows. `vp1-assessed-panel.csv` was never
read whole (not read at all). Zero FORBIDDEN candidate reads. Zero fetches.

## 2. P1 OBJECT REGISTER ↔ IR COMPONENT (8 objects, bidirectional)

| id | object | frame | IR components (v1.0) |
|---|---|---|---|
| L1a | SEED-CASCADE | graph diffusion | `parameter:cascade_reach`, `parameter:theta_floor`, `constraint:cascade_reach_prior`, `metadata.cascade` |
| L1b | INSTITUTION-CAPACITY-SET | submodular set | `variable:h_*`, `constraint:per_precinct_cap_*`, `metadata.institution_capacity`, `metadata.coverage` |
| L2 | ROBUST-RECOURSE-PROGRAM | two-stage stochastic program | `variable:h_*`, `variable:s_ambiguity`, `parameter:cvar_alpha`, `parameter:ambiguity_radius`, `metadata.scenarios`, `metadata.recourse` |
| L3a | DAG-ID | causal estimand graph | `parameter:adjustment_set_size`, `constraint:backdoor_admissible`, `metadata.causal_dag`, `validity_domain.causal_identification` |
| L3b | RIRD | response-effect distribution | `parameter:tau_center`, `parameter:tau_halfwidth`, `constraint:rird_interval_nondegenerate`, `metadata.rird` |
| L3c | PELM | proxy-error latent posterior | `parameter:pelm_reliability`, `constraint:pelm_reliability_bounded`, `metadata.pelm` |
| L4a | DURABILITY-PRICING | objective term | `parameter:lambda_durability`, `parameter:durability_scale`, `equation:objective-*`, `metadata.durability` |
| L4b | INTERMEDIATION-CAP | constraint | `parameter:share_cap`, `parameter:routed_share_dominant`, `constraint:intermediation_ceiling`, `metadata.intermediation` |

No register row lacks an IR component and no substantive IR component lacks a
register row; the mapping is frozen in `model-ir.json → metadata.object_register`.

## 3. P2 INTERFACE DAG + ACYCLICITY

Composition: **L3 (measurement) → L2 (commitment) → L1 (spine) → L4 (reporting
only)**. Edges: L3a/L3b/L3c → L2; L2 → L1a,L1b; L1a → L4a; L1b → L4a,L4b.
L4 weights are principal INPUT (instrument vector), never re-fit from L2 costs
inside a run; the L2 ambiguity set is frozen before any sensitivity sweep.
A topological witness exists (`L3a,L3b,L3c,L2,L1a,L1b,L4a,L4b`), so the declared
signature graph is acyclic. Interface variables carry producer/consumer/unit in
`metadata.interface_dag.interface_variables`.

## 4. AXIOMIZE FAMILY ELECTION AND DISCIPLINE

- Family: **STOCHASTIC**, `schema_version` 1.0 (B8). The two-stage recourse is a
  stochastic program; the IR is a conservation-preserving continuous-time
  commitment tracker with a scenario-driven ambiguity state, so
  `--action uncertainty` is reachable (family gate ODE/STOCHASTIC/ALGEBRAIC).
  L1 cascade/submodular and L3 identification are algorithmic stages around the
  IR (annotations + validity domain), not extra families.
- Tool: local CLI `~/tools/axiomize-venv/bin/axiomize` only. pip package version
  1.15.0; `capabilities.axiomize_version` reports 1.2.7 (installed skills-pack
  version). No networked use. No multiphysics/surrogate escalation.
- Validate: `--action validate` **PASS** (170 checks; 168 PASS, 2 objective
  equations UNVERIFIED by design because an objective has no declared unit).
- Units (P6): every symbol declares an explicit unit; dimensionless symbols
  total 21 (1 state `s_ambiguity` + 20 parameters) and the audit table has
  exactly 21 rows. Equality holds.
- Uncertainty: `--action uncertainty`, 200 samples, 50 points, seed 20271103,
  quantiles q0.025/q0.5/q0.975, 200/200 successful, 0 failed. Heavy-approved
  call 1 of 2.
- Numerical verify: `--action numerical-verify`, tolerance 1e-6, same-seed
  replay error 0.0, **PASS**. Heavy-approved call 2 of 2.
- Export: `--action export` json and `portable-bundle-v1`, both **PASS**;
  contents written to `exports/`.
- Run record: tool versions, seed, data hash, assumptions, solver settings,
  integrity hash, CLI invocation log (`run-record/`).

## 5. PARAMETER PROVENANCE TABLE

Labels: MEASURED = estate file (path above); ESTIMATE = declared prior with
reason; INSTRUMENT = principal-supplied default; DERIVED = computed by builder.

| parameter | unit | value | provenance |
|---|---|---|---|
| `budget_B` | hour | 837.019 | DERIVED: 31,844 registered × 0.25 contact fraction (ESTIMATE) × 6.308 avg walk-minutes (MEASURED t1 bands) / 60 |
| `target_h_44001…44021` | hour | per precinct | DERIVED by `allocate()` from precinct master reg/ballots (MEASURED), ACS renter share (MEASURED), institutions reach prior (ESTIMATE, G1), swing (MEASURED), κ and cap (INSTRUMENT) |
| `rate` | 1/hour | 2.0 | ESTIMATE: commitment adaptation rate; no volunteer telemetry (G3) |
| `lambda_durability` | dimensionless | 0.5 | INSTRUMENT (durability price) |
| `kappa_coverage_floor` | dimensionless | 0.5 | INSTRUMENT (coverage floor) |
| `share_cap` | dimensionless | 0.5 | INSTRUMENT (intermediation share cap) |
| `cvar_alpha` | dimensionless | 0.10 | INSTRUMENT (CVaR α) |
| `plank_w1…w5` | dimensionless | 0.2 each | INSTRUMENT (equal-weight default, overridable) |
| `plank_beta` | dimensionless | 0.5 | ESTIMATE: plank gain; salience proxied by m203–m207 (G4) |
| `routed_share_dominant` | dimensionless | 0.35 | ESTIMATE: declared dominant-intermediary share (G8) |
| `cap_share` | dimensionless | 0.15 | ESTIMATE: per-precinct allocated-hours ceiling as fraction of B (P4) |
| `durability_scale` | dimensionless | 0.5 | ESTIMATE: maintenance normalizer |
| `theta_floor` | dimensionless | 0.25 | ESTIMATE: cascade activation floor (TMM lineage) |
| `cascade_reach` | dimensionless | 0.62 | ESTIMATE: declared E_prior reach share (G1) |
| `adjustment_set_size` | dimensionless | 5 | DERIVED: five admissible estate covariates in L3a |
| `pelm_reliability` | dimensionless | 0.55 | ESTIMATE: latent proxy reliability, no gold standard (G5) |
| `tau_center` | dimensionless | 0.03 | ESTIMATE: RIRD prior centre (G4) |
| `tau_halfwidth` | dimensionless | 0.08 | ESTIMATE: RIRD prior half-width, interval not point (G4) |
| `ambiguity_radius` | dimensionless | 0.12 | DERIVED from swing dispersion (MEASURED swing table) |

Each `target_h_*` numeric value is carried explicitly in `model-ir.json`.

## 6. P4 CAPACITY CONSERVATION (ONE BUDGET)

One budget `B = 837.019 volunteer-hours`. `c_p` is retyped as a cap on
**allocated hours** per precinct (`cap_share × B`), not a parallel reach pool.
Conversion: volunteer-hours = Σ_{o,p} (r_{o,p} × walk_cost(T1 band) × per-hour
rate). Accounting: allocated = 837.019 h, committed = 837.019 h, double-spend =
0.000 h. The IR drift is conservation-preserving for any target draw
(`mean-subtracted` derivative), so the capacity constraint holds along the
whole trajectory, not only at t=0. Falsifier checks: Σ L1 hours > B = 0;
Σ L2 hours > B = 0; double-spend > 0 = 0.

## 7. P10 POLICY-OBJECT CLOSURE + STRUCTURAL NO-RANKING

Instrument vector (5 components, principal-supplied): plank 5-vector (default
equal weight), λ-durability, coverage floor κ, intermediation share cap, CVaR α.
Output schema: `{allocation: per-precinct quantities (non-ordinal),
sensitivity-surface: values keyed by the 5-vector, uncertainty-intervals:
HDI95}`. Allocation tables are keyed by precinct id in fixed roster order.
There is no ordinal-reduction code path over allocation keys in
`build_model.py`; canonical JSON `sort_keys` is serialization only. R-B3 holds:
no voter or person is named in any allocation table. The principal chooses
weights; the model does not choose a target.

## 8. P9-A: 58 TESTABLE MARKS (56 + 2 ALTERNATIVES)

Inventory asserted at 58 rows, frozen in `model-ir.json →
metadata.testable_inventory`. `quantity` rows map to a model quantity; `gap`
rows map to a declared unmodeled gap in §9.

| mark | object | maps to | kind |
|---|---|---|---|
| TMM-C1-H1 | L1a | `cascade.edge_density_contrast` | quantity |
| TMM-C1-H2 | L1a | `cascade.non_degenerate_share` | quantity |
| TMM-C1-H3 | L1a | `cascade.wardwide_redundancy` | quantity |
| TMM-C1-H4 | L1a | `cascade.issue_seed_only` | quantity |
| TMM-C2-H1 | L1b | `institution.submodularity_prior` | quantity |
| TMM-C2-H2 | L1b | `institution.overlap_share` | quantity |
| TMM-C2-H3 | L1b | `institution.saturation_ratio` | quantity |
| TMM-C2-H4 | L1b | `institution.usability_prior` | quantity |
| TMM-C3-H1 | L1a/L1b | `G2` | gap |
| TMM-C3-H2 | L1a/L1b | `G2` | gap |
| TMM-C3-H3 | L1a/L1b | `G2` | gap |
| TMM-C3-H4 | L1b | `institution.absorbed_shell_prior` | quantity |
| TMM-C4-H1 | L1b/L4b | `coverage.multiplicity` | quantity |
| TMM-C4-H2 | L4b | `coverage.floor_binding` | quantity |
| TMM-C4-H3 | L4b | `coverage.dispersion_correlation` | quantity |
| TMM-C4-H4 | L4b | `coverage.darkness_empty` | quantity |
| TMM-C5-H1 | L3b/L4b | `G8` | gap |
| TMM-C5-H2 | L3b/L4b | `G8` | gap |
| TMM-C5-H3 | L3b/L4b | `G8` | gap |
| TMM-C5-H4 | L1b/L4b | `institution.absorbed_shell_prior` | quantity |
| TDS-C1-H1 | L2 | `scenario.spread` | quantity |
| TDS-C1-H2 | L2 | `recourse.cvar_gain` | quantity |
| TDS-C1-H3 | L2/L3c | `G4` | gap |
| TDS-C2-H1 | L2 | `G10` | gap |
| TDS-C2-H2 | L2 | `G10` | gap |
| TDS-C2-H3 | L2 | `G10` | gap |
| TDS-C3-H1 | L2/L3c | `G8` | gap |
| TDS-C3-H2 | L2/L3c | `G8` | gap |
| TDS-C3-H3 | L2/L3c | `G8` | gap |
| TDS-C4-H1 | L2/L4a | `cvar.alpha_tail` | quantity |
| TDS-C4-H2 | L2/L4a | `cvar.swing_tail` | quantity |
| TDS-C4-H3 | L2/L4a | `cvar.plank_rotation_stability` | quantity |
| THY-C1-H1 | L3b | `G4` | gap |
| THY-C1-H2 | L3b | `G4` | gap |
| THY-C1-H3 | L3b | `G4` | gap |
| THY-C2-H1 | L3a | `causal.adjustment_set` | quantity |
| THY-C2-H2 | L3a | `G4` | gap |
| THY-C2-H3 | L3a | `G7` | gap |
| THY-C3-H1 | L3c | `pelm.reliability` | quantity |
| THY-C3-H2 | L3c | `G5` | gap |
| THY-C3-H3 | L3c | `G5` | gap |
| THY-C4-H1 | L3b | `G4` | gap |
| THY-C4-H2 | L3b | `G4` | gap |
| THY-C4-H3 | L3b | `G4` | gap |
| TMU-C1-H1 | L2 | `G10` | gap |
| TMU-C1-H2 | L2 | `G10` | gap |
| TMU-C1-H3 | L4a | `plank.rotation_sensitivity` | quantity |
| TMU-C2-H1 | L1b/L4a | `G8` | gap |
| TMU-C2-H2 | L4a | `durability.objective` | quantity |
| TMU-C2-H3 | L4a | `plank.rotation_sensitivity` | quantity |
| TMU-C3-H1 | L1b/L4b | `G8` | gap |
| TMU-C3-H2 | L1b/L4b | `G8` | gap |
| TMU-C3-H3 | L4b | `G8` | gap |
| TMU-C4-H1 | L3b/L4b | `G8` | gap |
| TMU-C4-H2 | L4b | `G8` | gap |
| TMU-C4-H3 | L4a | `plank.rotation_sensitivity` | quantity |
| TMM-C2-H4-ALT | L1b | `institution.usability_prior` | quantity |
| TMM-C4-H3-ALT | L4b | `coverage.dispersion_correlation` | quantity |

Counts: TMM 20, TDS 12, THY 12, TMU 12 = 56; alternatives 2; total 58.

## 9. P3 JOINT GAP REGISTER

| gap | missing asset | affected objects | unblock route | treatment |
|---|---|---|---|---|
| G1 | org membership rosters / reach sizes | L1a, L1b, L2 | campaign-supplied roster, prospective | prior |
| G2 | org–org tie graph / co-endorsement history | L1a, L1b, L2 | correspondence and meeting log from 2026-11-28 | prior/unmodeled |
| G3 | volunteer-hour telemetry | L2, L1b, L4a | time logs from 2026-11-28 | prior |
| G4 | voter file / randomized canvass assignment | L3a, L3b, L3c, L2 | pre-registered field RCT | unmodeled |
| G5 | gold-standard latent position / support labels | L3c | direct canvass measurement | latent |
| G6 | 2026 election proclamation | L2 | Proc-2026-11-03.pdf re-check | prior |
| G7 | 2,277 R1-unassigned pin assignments | all precinct-grain objects | cluster crosswalk resolution | unmodeled |
| G8 | routing, forum and contact logs | L2, L4b | campaign-supplied log from 2026-11-28 | unmodeled |
| G9 | tax bills (real burden) | L4a | Treasurer per-PIN bills / Assessor export | prior |
| G10 | opponent resource telemetry | L2 | none on disk; declared ambiguity set only | unmodeled |

## 10. DETERMINISM AND DELIVERABLES

Two build-only rebuilds are byte-identical; SHA-256 of `model-ir.json` =
`e5b6d6e71899298d3bcb5a094f35edb0de17e1b97760a3eeef658b81095091b9`. Canonical
bytes: JSON `sort_keys` + 10-digit float repr + `allow_nan=False`; seed pinned
at 20271103. Deliverables: this file, `model-ir.json`, `build_model.py`,
`sensitivity-report.md`, `uncertainty-report.md`, `run-record/`, `exports/`,
`close-TSY.md`. The model is an instrument for the principal's decisions, not a
decision. Defect ledger carried from the charge (ecological inference; faction
strawman; declared priors; provisional 2026; estimate-priced volunteer hours;
hand-rolled correlated prior-widening check).
