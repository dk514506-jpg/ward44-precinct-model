---
charge_id: CHARGE-TGT-MODEL-SYNTHESIS-v1
issued: 2026-11-28
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-28: ratification of the four-layer
  architecture (FOLD-DEANON.md) and order to author the synthesis charge;
  AMENDED 2026-11-28 per FOLD-TGT-MODEL-QA.md blocking set B1–B9 +
  advisory set, PRINCIPAL-RATIFIED ("approved please fold in amendments").
  Amendment set: TA3 P1–P13 with TE3 corrections (S2-A1 family-gate
  resolution, S2-A2 56-hypothesis inventory, S2-A5 export naming,
  S2-A7 action names).
addressee seats: three bodies
  - TSY synthesis-architect + builder: deepseek/deepseek-v4.1-flash-1017
    (opencode lane, OpenRouter; live-resolved at dispatch)
  - TVR independent verifier: tencent/hy4-flash (opencode lane, OpenRouter)
  - TNJ adjudicator: nvidia/nemotron-3.5-super-vl (opencode lane,
    OpenRouter) — provenance OPEN at this stage (post-selection)
status: STAGED — DISPATCH-READY (amendments folded; dispatch requires
  explicit principal order)
status class: SOUND-WITH-AMENDMENTS (blocking P1, P2, P4–P6, P9, P10
  folded; QA panel record: target-sheet/model/reviews/)
stage: target-sheet/model/
lane: opencode via OpenRouter, flash tier; axiomize available to seats ONLY
  as the local CLI ~/tools/axiomize-venv/bin/axiomize (v1.15.0, local
  subprocess; NO-FETCH law unchanged).

## PRIMARY OBJECTIVE
Construct ONE integrated target-sheet model from the ratified layers
(FOLD-DEANON.md, principal-approved) as a POLICY OBJECT: principal-supplied
weight vectors in → allocations, sensitivity surfaces, uncertainty
intervals out. It does NOT produce a ranked target list — weights are the
principal's instrument, supplied per run.

## P1 — OBJECT REGISTER (B1: the architecture is 8 objects; every one named)
| id | object | frame | in | out |
|---|---|---|---|---|
| L1a | SEED-CASCADE | graph diffusion | E_prior (org–precinct edges), θ_p thresholds | cascade reach C(S) |
| L1b | INSTITUTION-CAPACITY-SET | submodular set | c_p budget cap, r_{o,p} reach | S chosen institutions |
| L2 | ROBUST-RECOURSE PROGRAM | two-stage stochastic program | x commitment, ambiguity set S_amb, CVaR α | y_s contingency actions |
| L3a | DAG-ID | causal estimand graph | estate nodes, design Z | admissible adjustment set |
| L3b | RIRD | response-effect distribution | randomization design d | τ_g intervals |
| L3c | PELM | proxy-error latent posterior | indicators M_j | posterior p(ξ_g) |
| L4a | DURABILITY PRICING | objective term | λ-durability weight | J(S) durability-adjusted |
| L4b | INTERMEDIATION CAP | constraint | share-cap parameter | single-intermediary ceiling |
FALSIFIER: any IR component without a register row = FAIL; any register
row without an IR component = FAIL (TNJ checks both directions).

## P2 — INTERFACE DAG + ACYCULARITY (B2)
Composition order: L3 (measurement) → L2 (commitment) → L1 (spine) →
L4 (critique, REPORTING-ONLY within a run). L4 weights are INPUT
(principal instrument vector), never re-fit from L2 costs during a run;
the L2 ambiguity set is frozen before any sensitivity sweep.
FALSIFIER: any cycle in the declared DAG (TVR topological-sort check on
the P1 signature graph) = FAIL.

## SOURCE OF RECORD (verify sha FIRST ACTION)
1. target-sheet/representations-panel/fold/FOLD-DEANON.md (ratified
   architecture + per-seat provenance)
2. The four SELECTED-layer candidate files: target-sheet/
   representations-panel/representations-{TDS,THY,TMM,TMU}.md
   (56 TESTABLE marks frozen at §ACCEPTANCE item 3; the 13 non-selected
   candidates are FORBIDDEN-READ — if a structural hole genuinely
   requires one, STOP and report the need rather than reading silently)
3. The four on-record dossiers (on-record/*.md)
4. CHARTER.md (whole)
5. Estate inputs: the exact-path DATA BINDING list of
   CHARGE-TGT-REPRESENTATIONS-PANEL-v1.md §DATA BINDING is inherited
   VERBATIM (tables/*, attribution/captures/*, attribution/analysis/*
   paths; file-vs-directory declared; per-component GAP lines;
   >1MB CSVs header + row-count + cited rows only)
6. KNOWLEDGE-MAP-2026-11-28.md Layers A–B only

## READ DISCIPLINE (P12)
MUST-READ: this charge; FOLD-DEANON.md; the four selected candidate
files; CHARTER.md. MAY-READ: TSY ≤6 estate files, TVR/TNJ ≤3, each
declared by relative path in the skeleton BEFORE reading, with
row-count receipts; >1MB files header + row-count + cited rows only;
vp1-assessed-panel.csv (457,565 rows) is NEVER read whole. FORBIDDEN:
the 13 non-selected candidates (see item 2).
Checkpoint gates (TSY, P13): progress line at turn 75 (validate PASS
or STOP) and turn 120 (surface rendered or STOP), of cap 150.

## AXIOMIZE DISCIPLINE (B4/B9 — rewritten against the MEASURED CLI
## surface: `axiomize model --input-json INPUT_JSON --action {plan,
## validate,simulate,fit,compare,repair,export,stability,validity,
## discover,experiment-design,uncertainty,bifurcation,numerical-verify,
## stop-check,surrogate}` with --approve-heavy/--approve-migration/
## --approve-repair gates)
1. FAMILY ELECTION (P7 as resolved by B8): the IR is elected in the
   STOCHASTIC family (the two-stage recourse IS a stochastic program),
   schema_version 1.0. This keeps `--action uncertainty` reachable
   (family-gated to ODE/STOCHASTIC/ALGEBRAIC in the installed engine).
   L1 cascade/submodular and L3 identification are ALGORITHMIC stages
   around the IR (constraint annotations + validity_domain entries),
   not separate families; any multiphysics/surrogate reach = gate
   escalation, never silent.
2. VALIDATE: `--action validate` — status PASS required (dimensional +
   unit-scale layers both). FAILURE HANDLING (P5/B5): any validation
   failure → defect-ledger entry + IR repair + re-validate; suppression
   or hand-editing of a failing check = gate FAIL.
3. UNITS (P6): the CLI has no require_units flag — the
   audited-dimensionless rule is mechanical in build: every symbol with
   unit "dimensionless" (explicit OR defaulted) requires an audit row
   with a non-empty reason; TVR greps symbol count vs audit-row count;
   PASS requires equality.
4. UNCERTAINTY: `--action uncertainty` with bounded
   parameter_uncertainty (≤2000 samples) + pinned seed; correlated
   propagation, if used, is declared hand-rolled in build_model.py with
   a TVR re-sweep line (the CLI's correlated surface is not assumed).
5. SENSITIVITY: hand-rolled (sensitivity/analysis.py
   local_sensitivity/mc_sensitivity) OR `--action validity`
   parameter_scan — the choice is declared in model-spec; surface over
   the P10 5-component instrument vector.
6. NUMERICAL-VERIFY: `--action numerical-verify`, tolerance ≥1e-6
   pinned; heavy runs excluded (bounded runtime; heavy-gate below).
7. RUN RECORD: v1.13.0-pattern fields enumerated — tool_versions, seed,
   data_hash, assumptions, solver settings, integrity hash, CLI
   invocation log.
8. EXPORT: `--action export` — json + portable-bundle-v1, extended
   export shape declared in the request; TOOL_UNAVAILABLE = declared
   gap, never pseudo-format.
9. HEAVY-GATE: `--approve-heavy` ≤2 calls per seat, each with a written
   justification; the CLI invocation log (ts/action/approve/exit/sha)
   is a deliverable.
10. CAPACITY CONSERVATION (P4/B3): ONE budget B (volunteer-hours).
    Conversion: volunteer-hours = Σ_{o,p} (r_{o,p} × walk_cost(T1 band)
    × per-hour rate); c_p is re-typed as a cap on ALLOCATED HOURS per
    precinct, never a parallel reach-unit pool.
    FALSIFIER: Σ L1-allocated hours > B OR Σ L2-committed hours > B OR
    double-spend > 0 = FAIL.

## P10 — POLICY-OBJECT CLOSURE + NO-RANKING ENFORCEMENT (B7)
Instrument vector (5 components, principal-supplied): plank 5-vector
(default equal-weight, overridable), λ-durability, coverage floor κ,
intermediation share cap, CVaR α. Output schema: {allocation:
per-precinct allocative quantities (NON-ORDINAL), sensitivity-surface:
values keyed by the 5-vector, uncertainty-intervals: HDI95}.
ENFORCEMENT (structural): the build contains NO rank/order/sort/argmax
code path over allocation keys — allocation tables are keyed by
precinct id in fixed roster order. FALSIFIERS: any rank/order/sort/
argmax-indexed ordinal output = FAIL; TNJ greps the build for ranking
code paths AND checks an output table at fold. R-B3 (no voter/person
named in any allocation table) retained verbatim.

## SEAT TASKS
- TSY (synthesis-architect + builder): design the integrated IR per
  P1 register + P2 DAG; parameter provenance table; map every one of
  the 56 frozen TESTABLE marks (inventory below) to a model quantity
  or a declared unmodeled gap; implement build_model.py
  (~/miniconda/bin/python; numpy/pandas OK); drive the axiomize CLI
  per §AXIOMIZE DISCIPLINE; produce sensitivity + uncertainty reports;
  close with run record. Deliverables under target-sheet/model/:
  model-spec.md (layer map + parameter provenance table),
  model-ir.json, build_model.py, sensitivity-report.md,
  uncertainty-report.md, run-record/, exports/, close-TSY.md.
  JOINT GAP REGISTER (P3): one table — gap / missing asset / affected
  register objects / unblock route / model treatment (prior, latent,
  or unmodeled).
- TVR (independent verifier): re-derive the P1 register from the
  source files BEFORE opening any TSY artifact (P11a taint sequencing:
  order-receipt line in verify-TVR.md — ts of re-derivation vs ts of
  first TSY read; TNJ checks the receipt); re-run `--action validate`
  and the build; check every P9-A mapping; recompute sensitivity at
  3 pinned instrument vectors; verify determinism (byte-identical
  rebuild); verify R-B3. verify-model.py + verify-TVR.md.
- TNJ (adjudicator): reads model-spec, IR, reports, both closes;
  verdict per axis: register↔IR bidirectional match (P1 falsifier),
  DAG acyclicity, stance compliance (no latent-support assertion; no
  ranking output), axiomize-discipline evidence (validation/units/
  sensitivity/run-record/export), defect coverage; verdict SOUND /
  SOUND-WITH-AMENDMENTS / NOT-DISPATCHABLE-AS-BUILT with blocking
  sets. verdict-TNJ.md. TNJ references PATCHED line numbers.

## ACCEPTANCE (falsifier each)
- [ ] `--action validate` PASS on the delivered IR; TVR re-run
      confirms. FALSIFIER: any validation failure or suppressed check.
- [ ] Every parameter carries units + provenance (estate path or
      declared prior with reason); every defaulted-dimensionless symbol
      has an audit row. FALSIFIER: any unsourced parameter or unaudited
      dimensionless default.
- [ ] ALL 56 frozen TESTABLE marks (P9-A inventory, TE3-corrected:
      TMM 20 / TDS 12 / THY 12 / TMU 12, plus 2 declared TESTABLE
      alternatives = 58 total) map to a model quantity or a declared
      unmodeled gap. FALSIFIER: any inventory mark silently dropped
      (TVR asserts count = 58 with mapping rows).
- [ ] Sensitivity surface over ≥3 instrument vectors spanning (i)
      λ low/high, (ii) κ active/inactive, (iii) plank-emphasis
      rotation — scalar multiples of one vector do not satisfy.
      Uncertainty intervals with declared distributions + prior-
      widening test (P8: perturb E_prior support by ±1 footprint
      merge/split per TMM degeneracy and recompute; intervals that do
      not widen monotonically = decorative propagation = FAIL).
      FALSIFIER: point outputs without surfaces/intervals.
- [ ] Determinism: byte-identical rebuild ≤2 builds, canonical bytes
      (JSON sort_keys + fixed float repr), seed pinned, SHA-256 of
      model-ir.json + run-record. FALSIFIER: any sha drift.
- [ ] NO-FETCH absolute; axiomize as local subprocess only. FALSIFIER:
      any network fetch/search or networked axiomize use.
- [ ] Metering: batched close measurement; DB-measured costUsd
      (estimated = FAIL; the DB-at-fold figure is authoritative per
      TE3 S2-A3 — post-close drift is re-trued at fold, never guessed
      at close); ledger + manifest rows.
- [ ] Stance: no material-interest→support assertion outside TESTABLE
      fields; NO ranked target list (P10 structural falsifiers).
      FALSIFIER: any ranking output or ranking code path.

## NON-GOALS
No voter-level scores. No plank/target/bloc ranking as output (weights
in → allocations out; the principal chooses weights). No new data
capture (NO-FETCH). No narrative memo. The model is an instrument for
the principal's decisions, not a decision.

## DEFECT LEDGER
1. Ecological inference risk at every precinct/bloc-grain quantity
   (carried per cell; the R1 2,277 class is the standing example).
2. Faction taxonomy is an accepted-with-residuals strawman.
3. Network edges and org capacities are declared priors, not measured
   data — L1/L2 run on priors until field telemetry exists; P8 makes
   prior-widening a tested property, not an assumption.
4. 2026 election figures provisional until proclamation re-check.
5. Volunteer-hour cost coefficients are declared estimates (no
   volunteer telemetry on disk) — the cost layer is hypothesis-priced
   (conversion defined in §AXIOMIZE DISCIPLINE item 10).
6. Correlated uncertainty propagation, if used, is hand-rolled — the
   TVR re-sweep line is its check.

## PINS
Session persisted; costUsd measured from opencode DB; the DB-at-fold
figure is authoritative (post-close drift is expected and re-trued at
fold, never guessed at close-authoring alone). Tiering: TSY cap 150
turns / TVR cap 80 / TNJ cap 60; flash tier. Output caps (P13):
model-spec ≤12,000 words; reports ≤4,000 words each; close ≤1,500;
uncertainty points ≤200 seeded; determinism ≤2 builds. Write-first,
marker last. Dispatch prompts are written fresh against this charge's
sha16 at dispatch time and the dispatch log carries the full sha256 +
model resolutions; a prompt carrying a stale pin is NOT DISPATCHABLE
(STOP, never guess). Staging directories are orchestrator-created
pre-dispatch (existence is a dispatch precondition). Seat profiles are
written into each dispatch prompt per the principal's profile
requirement.
