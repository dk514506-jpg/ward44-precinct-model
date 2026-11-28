---
charge_id: CHARGE-TGT-MODEL-SYNTHESIS-v1
issued: 2026-11-28
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-28 order: "I agree please write the
  charge" — ratifying the four-layer architecture synthesis from
  FOLD-DEANON.md and ordering the synthesis-and-modeling charge. Authoring
  never launches; dispatch requires explicit principal order.
addressee seats: three bodies
  - TSY synthesis-architect + builder: deepseek/deepseek-v4.1-flash-1017
    (opencode lane, OpenRouter; live-resolved at dispatch)
  - TVR independent verifier: tencent/hy4-flash (opencode lane, OpenRouter)
  - TNJ adjudicator: nvidia/nemotron-3.5-super-vl (opencode lane,
    OpenRouter) — provenance OPEN at this stage (post-selection)
status: STAGED — NOT DISPATCHED (principal order required)
stage: target-sheet/model/
lane: opencode via OpenRouter, flash tier; axiomize available to seats ONLY
  as the local CLI ~/tools/axiomize-venv/bin/axiomize (v1.15.0, no network
  use of it; NO-FETCH law unchanged).

## PRIMARY OBJECTIVE
Construct ONE integrated target-sheet model from the four ratified layers
(FOLD-DEANON.md architecture, principal-approved):
- L1 ALLOCATION SPINE (TMM): seed-cascade diffusion over the bipartite
  org–precinct graph + submodular institution-capacity allocation
  (Nemhauser–Wolsey–Fisher greedy guarantees).
- L2 CAPACITY-COMMITMENT (TDS): two-stage robust-recourse program —
  commit capacity before information; recourse under a declared
  ambiguity set; CVaR lower-tail margin objective.
- L3 MEASUREMENT (THY): estimand-graph discipline — every model quantity
  mapped to an estimand with an identification condition or a declared
  unidentifiability; proxy-error carried as latent posterior, never as
  data.
- L4 OBJECTIVE CRITIQUE (TMU): durability/legitimacy terms enter the
  objective as priced parameters (λ-durability, intermediation share
  caps) with TESTABLE hypothesis provenance — critique made
  quantitative, never rhetorical.
The integrated model is a POLICY OBJECT: given principal-supplied weight
vectors, it produces allocations, sensitivity surfaces, and uncertainty
intervals. It does NOT produce a final ranked target list — weights are
the principal's instrument, supplied per run.

## SOURCE OF RECORD (verify sha FIRST ACTION)
1. target-sheet/representations-panel/fold/FOLD-DEANON.md (the ratified
   architecture + per-seat provenance)
2. The four candidate files: target-sheet/representations-panel/
   representations-{TDS,THY,TMM,TMU}.md (17 candidates; the four
   selected layers and their remaining 13 candidates are all legible
   material — the synthesis MAY draw on non-selected candidates where
   they fill a structural hole, declared per draw)
3. The four on-record dossiers (on-record/*.md)
4. CHARTER.md (data rules, whole)
5. Estate inputs: the exact-path DATA BINDING list of
   CHARGE-TGT-REPRESENTATIONS-PANEL-v1.md §DATA BINDING is inherited
   VERBATIM (tables/*, attribution/captures/*, attribution/analysis/*
   paths; file-vs-directory declared; per-component GAP lines;
   >1MB CSVs header + row-count + cited rows only)
6. KNOWLEDGE-MAP-2026-11-28.md Layers A–B only.

## AXIOMIZE DISCIPLINE (binding; the model's substrate of record)
1. The integrated model is expressed as axiomize Model IR
   (schema_version 1.0) — build the IR JSON, then:
2. `axiomize model validate` MUST PASS (dimensional + unit-scale layers;
   v1.15.0 fails closed on scale mismatches — that failure is a defect
   to fix, never to suppress).
3. Units are MANDATORY on every symbol (`require_units=True` posture);
   any symbol defaulting to dimensionless must appear in the
   unit-declaration audit with a stated reason.
4. Parameter uncertainty: `uncertainty` / `propagate` with declared
   distributions (fitted from estate data where estimable, else
   declared priors with provenance; correlated propagation where a fit
   covariance exists).
5. Sensitivity: `sensitivity_analysis` over the principal's instrument
   vector (plank weights, λ-durability, coverage thresholds) — the
   deliverable is the surface, not a chosen point.
6. Reproducibility run record per the v1.13.0 pattern (assumptions,
   solver settings, seed, versions, integrity-hashed run directory).
7. Export: portable-bundle-v1 + JSON; `status: PASS` on all exports.
8. Numerical verification: tolerance-refinement study on the allocation
   solver (approval-gated heavy runs excluded; bounded runtime).

## SEAT TASKS
- TSY (synthesis-architect + builder): design the integrated Model IR —
  layer composition map (L1–L4 → IR components), every parameter with
  provenance and units, every TESTABLE hypothesis from the source
  candidates mapped to a model quantity or a declared unmodeled gap;
  implement the build pipeline (python, ~/miniconda/bin/python; numpy/
  pandas OK) + axiomize CLI validation; produce the sensitivity and
  uncertainty reports; close with run record. Deliverables under
  target-sheet/model/: model-spec.md (layer map + parameter provenance
  table), model-ir.json, build_model.py, sensitivity-report.md,
  uncertainty-report.md, run-record/, exports/, close-TSY.md.
- TVR (independent verifier): re-derive layer map from the source files
  independently; re-run `axiomize model validate` and the build; check
  every hypothesis-interface mapping (does each TESTABLE claim have a
  model quantity?); recompute sensitivity at 3 pinned instrument
  vectors; verify determinism (byte-identical rebuild); verify R-B3
  (no voter/person named). verify-model.py + verify-TVR.md.
- TNJ (adjudicator): reads model-spec, IR, reports, both closes;
  verdict per axis: architectural fidelity to the four layers, stance
  compliance (no latent-support assertion; no ranking output), axiomize
  discipline (validation/unit/sensitivity/run-record evidence),
  defect coverage; verdict SOUND / SOUND-WITH-AMENDMENTS / NOT-
  DISPATCHABLE-AS-BUILT with blocking sets. verdict-TNJ.md.

## ACCEPTANCE (falsifier each)
- [ ] `axiomize model validate` PASS on the delivered IR (TVR re-run
      confirms). FALSIFIER: any validation failure, any suppressed one.
- [ ] Every model parameter carries units + provenance (estate path or
      declared prior with reason). FALSIFIER: any unitless or
      unsourced parameter.
- [ ] Every TESTABLE hypothesis from the four layers maps to a model
      quantity or a declared unmodeled gap. FALSIFIER: any silently
      dropped hypothesis.
- [ ] Sensitivity surface over ≥3 instrument vectors; uncertainty
      intervals with declared distributions. FALSIFIER: point outputs
      without surfaces/intervals.
- [ ] Determinism: byte-identical rebuild (falsifier: sha drift).
- [ ] NO-FETCH absolute; zero network events. FALSIFIER: any
      fetch/search.
- [ ] Metering: batched close measurement, DB-measured costUsd
      (estimated = FAIL); ledger + manifest rows.
- [ ] Stance: no material-interest→support assertion outside TESTABLE
      fields; NO ranked target list emitted. FALSIFIER: any ranking
      output.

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
   data — L1/L2 run on priors until field telemetry exists.
4. 2026 election figures provisional until proclamation re-check.
5. Volunteer-hour cost coefficients are declared estimates (no
   volunteer telemetry on disk) — the λ/cost layer is
   hypothesis-priced.

## PINS
Session persisted; costUsd measured from opencode DB. Tiering: TSY cap
150 turns / TVR cap 80 / TNJ cap 60; flash tier. Write-first, marker
last. Dispatch prompts re-pinned to this charge's sha16 at dispatch;
stale pin = NOT DISPATCHABLE. Staging dirs orchestrator-created
pre-dispatch. TSY runs its axiomize calls locally via the CLI; any
attempt to reach axiomize over a network = gate FAIL.
