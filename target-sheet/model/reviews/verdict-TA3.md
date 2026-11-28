# QA VERDICT — Seat TA3 (architect-first, model-synthesis charge)

Seat: TA3 architect-first. Charge sha16 pin ee9fc27f373574f9 — VERIFIED
FIRST ACTION via sha256 file hash ee9fc27f373574f9a6795ad77a9fe048164c50adb2419776d015b21254747b64 (MATCH).
Subject pin f020bbcdf6a4bc63 — VERIFIED FIRST ACTION
(f020bbcdf6a4bc632d09723ff601eca2991cfe35d00f23944109d40bd379aeae, MATCH).
Read-before-verdict: subject charge whole (150 lines), FOLD-DEANON.md (53 lines),
four representation seats (TMM 183 lines sha256 9709fa3e…, TDS 156 lines sha256
4fb82ab7…, THY 70 lines sha256 4eb10322…, TMU 66 lines sha256 af81f8da…),
four on-record dossiers (SCALAR-UPGRADED sha256 a5d8cec0…, COALITION-GEOMETRY
f0f58b45…, SET-FUNCTION-SEQUENTIAL ea1a0e33…, COALITION-DURABILITY 5661f059…),
CHARTER.md whole, KNOWLEDGE-MAP-2026-11-28.md Layers A–B,
CHARGE-TGT-REPS-QA-PANEL-v1 (for prior-panel cost calibration),
axiomize capabilities surface via `~/tools/axiomize-venv/bin/axiomize capabilities`
(local CLI, NO network; axiommize_version 1.2.7 per capabilities, dist-info
Version 1.15.0 — see S2-A4).
Lane/billing (verbatim): this seat runs on the opencode lane via OpenRouter,
model meta/muse-ember (live-resolved 2026-11-28). Not commandcode/GOAT,
not Nous, not Xiaomi local CLI.
Zero fetches; write-first skeleton at target-sheet/model/reviews/verdict-TA3.md
before substantive reads; marker last.

## 0. HEADER VERDICT

**CHARGE-TGT-MODEL-SYNTHESIS-v1: SOUND-WITH-AMENDMENTS.**

Blocking findings: S1-A1, S1-A3, S1-A5, S1-A6, S1-A7, S1-A10, S1-A11.
Advisory findings: S1-A2, S1-A4, S1-A8, S1-A9, S1-A12, S1-A13, S1-A14.
M2 mechanical proposals: M2-E1 .. M2-E7 (each mechanical form + named
quality protection). Patch-ready amendment appendix: §4 (A-patches P1 .. P11,
each with verbatim replacement text).

The four-layer ratification is architecturally defensible — seed-cascade +
submodular spine (TMM), robust-recourse commitment (TDS), estimand discipline
(THY), priced durability critique (TMU) — but the charge as written does NOT
specify the wiring that makes four selected slices compose into ONE integrated
model. The layer definitions (lines 24–37) are a menu, not a composition
contract: no declared interface variables, no single-family discipline, no
capacity-energy conservation, no measurement-covariate exclusion rule, no
critique-termination rule, no independent taint channel for TVR. Each of
those holes is a build-time failure that burns TSY's 150-turn cap
irrecoverably. Amendments P1 .. P11 fix them patch-ready without
re-ratifying the architecture.

QA charge acceptance falsifiers all addressed: M1 §1, M2 §2 (every proposal
mechanical form + named protection), M3 §3 (blocking/advisory labeled,
Sx-Ay, SOUND-WITH-AMENDMENTS vocabulary), appendix §4 patch-ready.

---

## 1. M1 CHARGE QUALITY

### 1.1 Layer-composition soundness

**S1-A1 [BLOCKING] — The ratified selection is not 4 objects; it is 8
objects smuggled into 4 layer labels, and the charge never enumerates them.**
[Substance: FOLD-DEANON.md ranking §lines 5–30.]
FOLD-DEANON.md selects (TNE ranking + principal-gated next step) pairings:
"TMM's cascade+submodular pair as the allocation spine; TDS's robust-recourse
as the capacity-commitment layer; THY's DAG-ID/RIRD as the measurement layer
under any choice" (lines 51–53). The synthesis charge (lines 24–37) names:
L1 = seed-cascade + submodular (2 TMM objects); L2 = robust-recourse (1 TDS
object, but the ambiguity set the charge names comes from scenario variants
that TDS candidate 4 TAIL-RISK also defines — undeclared draw); L3 =
estimand-graph discipline (THY DAG-ID + RIRD + PELM latent posterior, lines
30–33 name all three: "every model quantity mapped to an estimand" = DAG-ID,
"proxy-error carried as latent posterior" = PELM); L4 = durability + intermediation
share caps (TMU COALITION-DURABILITY M-term + TIM share cap, lines 34–37).
So the integrated model must wire 2 + 1 (+1 draw?) + 3 + 2 = 8 formal objects
into one Model IR, but the charge's seat task (line 84) asks only for a
"layer composition map (L1–L4 → IR components)" — a 4-way bucket list with no
enumerated object register. TSY will author the map and discover at
TVR-check time that "L3" hides three objects with different identification
semantics (point-identified DAG-ID vs interval RIRD vs posterior PELM) and
that "L4" hides two priced terms with no joint objective form. TNE's dedup
verdict (no NAME+FORMAL OBJECT+GRAIN triples among 17, FOLD lines 34–36)
does not imply the 8 selected objects are pairwise distinct in interface:
TMM SET Φ and TDS PROGRAM recourse both consume org–precinct coverage;
THY PELM and TMU TIM both posit an unobserved intermediation/latent
structure; the charge's defect ledger (§DEFECT 3, line 137) lumps "edges and
capacities" as priors without assigning which layer owns which prior.
Fix: Patch P1 (object register + per-object interface contract, enforced by
TVR re-derivation bound and falsifier).

**S1-A2 [ADVISORY] — FOLD-DEANON's NEXT step underdetermines L4.**
FOLD lines 9–13 rank TMM 1st, TDS 2nd, THY 3rd, TMU 4th (interface 3/5,
weakest). FOLD line 49 says "Selection of 1–3 representations to advance"
but the synthesis charge advances 4 layers (correctly — the charge is the
principal's four-layer ratification, line 23). TL;DR the four-layer pick
overrides the 1–3 frame; no gap. Advisory only: the charge should cite the
ratification line explicitly so future FOLD readers do not treat TMU's rank-4
interface weakness as a dispatch blocker. Fix: Patch P2-recital (one-line
ratification citation in charge §header, no structural change).

**S1-A3 [BLOCKING] — No interface-variable manifest: circularity L2→L4→L2
is enforceable only by taste.**
[Substance: QA charge M1/M3 lines 28–30 + TMM/TDS/TMU candidate text.]
The composition L1 spine + L2 recourse + L3 measurement + L4 critique
circulates unless the charge pins which variables flow which direction. As
written: L2's ambiguity set (TDS C1, TDS.md line 36: "scenarios generated
from declared material-interest geometry variants") is fit from L3's
estimands under L4's durability prices; L4's λ-durability (charge line
35) prices the SPRECaN durability term whose M(S) maintenance burden is
itself an L2 recourse cost (TDS C1 cost(x,y_s) + TMU C3 H3 311-contestation
prediction). Nothing in the charge forbids the natural build loop:
build L1 spine → fit L2 ambiguity from L1 residuals → let L4 critique
rewrite λ from L2 costs → re-fit L2 ambiguity → repeat. That loop is not a
bug in TSY's engineering; it is the only wiring the layer menu permits.
Worse, the cycle crosses identification regimes: L3 DAG-ID demands
backdoor admissibility (THY C2) before any allocation contrasts are
estimable, while L2 needs those contrasts' scenarios to commit capacity —
a topological order exists (L3 → L2 → L1 → L4 with L4 frozen during L2 fit)
but the charge never states it.
Fix: Patch P2 (DAG of interface variables with acyclicity test; falsifier:
any cycle in the declared DAG = FAIL at TNJ).

**S1-A4 [ADVISORY] — The charge inherits every candidate's GAP verbatim
without a joint unmodeled-gap register.**
[Substance: TMM/TDS/THY/TMU DATA BINDING + GAP lines.]
Each candidate declares GAP: no membership roster / no volunteer-hour
telemetry / no gold-standard latent / no rival telemetry. Stacked, the
integrated model has at least six unobserved inputs (org–org ties,
volunteer hours, observation response node Y, ξ reliability, rival moves,
roster sizes). The charge (line 86) asks for "declared unmodeled gap" per
dropped hypothesis but no single register; defects 1–5 (lines 134–142)
carry five rows, not the six telemetry gaps. TSY will list gaps per-layer
and TVR will be unable to check joint coverage.
Fix: Patch P3 (single gap register; TVR checklist item).

**S1-A5 [BLOCKING] — Capacity double-counting: c_p is spent twice, in
different units, by two layers.**
[Substance: TMM C2 Φ = Σ_p min(c_p, Σ r_{o,p}) (TMM.md line 53) vs TDS C1
volunteer-hour budget (TDS.md line 36).]
TMM C2 spends precinct contact-capacity budget c_p (cap on Σ reach
r_{o,p}) by min-saturation; TDS C1 spends volunteer-hour budget on
first-stage x + recourse y_s. Physically both cap the same volunteer-hours
through org doors. The charge defect ledger (line 138) flags "edges and
capacities are declared priors" but never requires a unit conversion
r_{o,p} (reach units) → volunteer-hours × transit friction (T1 band). As
written, L1 can allocate c_p = 400 reach units while L2 commits 800
volunteer-hours covering the same doors — double-spent, no reconciliation
falsifier. The 21-precinct grain hides it; the 7-footprint degeneracy
(TMM.md line 44: 42 rows → 7 footprints) amplifies it (c_p per precinct
overstates distinct doors).
Fix: Patch P4 (single capacity-energy conservation law with unit-typed
flow, falsifier: Σ_L1 ≤ B ∩ Σ_L2 ≤ B jointly).

### 1.2 Axiomize discipline completeness

**S1-A6 [BLOCKING] — Axiomize discipline is declared in prose; six
mechanical holes are open.**
[Substance: charge §AXIOMIZE DISCIPLINE lines 60–80 vs capabilities surface
and CLI `--action` enum.]
Measured CLI dispatch (local subprocess, NO network):
`axiomize model --input-json INPUT_JSON --action {plan,validate,simulate,
fit,compare,repair,export,stability,validity,discover,experiment-design,
uncertainty,bifurcation,numerical-verify,stop-check,surrogate}`.
The charge mandates: validate (§2), sensitivity (§5), uncertainty/propagate
(§4), numerical-verify (§8), export (§7), run-record (§6). Gaps:
(a) Charge line 63 says "dimensional + unit-scale layers; v1.15.0 fails
closed on scale mismatches" — the CLI has NO unit-scale action; dimensional
checks exist (`merge_dimension_checks` inside validate) but
`require_units=True` posture is not a CLI flag (ParameterSpec/VariableSpec
`unit` defaults to "dimensionless", `model_ir.py` lines 108/137/291/334).
The enforceable control is a TEXT-level unit-declaration audit (charge
line 67), never a CLI assertion. (b) Charge line 69 "correlated propagation
where a fit covariance exists" — `uncertainty` action takes
`parameter_uncertainty` dict + bounding (1..2000 params) and
`general_engine.numerical_verification` separates
(numerical/aleatoric/parameter/data/structural) but the CLI signature
exposes no covariance/correlation argument; correlation is implementable
only if TSY hand-rolls it in `build_model.py`, uncheckable by TVR.
(c) Charge line 74 "sensitivity_analysis over the principal's instrument
vector" names a function that does not exist in the CLI enum; the
equivalent is `sensitivity/analysis.py: local_sensitivity /
mc_sensitivity` (hand-rolled) or `parameter_scan` via
`validity` action — either needs a declared binding. (d) Charge line 78
"portable-bundle-v1" — native export formats list `portable-bundle-v1`
but `model_export_service` → `export_model(format=)` routes only
json/python/yaml/sbml/cellml at core; the bundle is `extended_export` —
again API-shape unstated. (e) Charge line 76 "v1.13.0 pattern" vs
line 18 "v1.15.0" — the run-record pattern is versioned to a different
release than the pinned CLI; the `provenance` block (tool_versions/seed/
data_hash/assumptions/solver) exists in capabilities but the charge never
names the schema field set. (f) Approval gates (`--approve-heavy` for
`uncertainty` CHANGED payload, numerical-verify, surrogate at least) are
not budgeted: charge says "approval-gated heavy runs excluded; bounded
runtime" (line 80) but never says which runs invoke `--approve-heavy`
and who approves — TSY cannot self-approve inside the seat.
Fix: Patch P5 (Axiomize conformance table naming exact CLI actions,
payload shapes, and the four hand-rolled bindings, with TVR re-run lines).

**S1-A7 [BLOCKING] — Unit-scale fail-closed is asserted, but the failure
mode is silent by default.**
[Substance: charge line 63 vs `model_ir.py` dimensionless defaults.]
`ParameterSpec(unit="dimensionless")` default (model_ir.py line 108, 137).
A parameter declared without units validates PASS. The charge's only
remedy is the human audit (line 67). No acceptance falsifier checks for
defaulted-undeclared dimensionless parameters: charge line 110 ("any
unitless or unsourced parameter" = FAIL) is the falsifier, but "unitless"
means absent OR defaulted? TSY can satisfy validate PASS AND the
falsifier textually by leaving units defaulted and calling them
"dimensionless by nature" without audit rows.
Fix: Patch P6 (audited-dimensionless rule with per-symbol reason count
check; TVR mechanical grep).

### 1.3 Axiomize integration vs multi-family composition

**S1-A8 [ADVISORY] — The charge never says which Model IR family the
integrated model IS.**
[Substance: capabilities `model_ir.families` (14 families) + `general_modeling.
native_execution` (all 14 marked native); charge uses `optimization` +
`network` + `causal` + `bayesian` language simultaneously.]
L1 is network (graph_dynamics ✓), L2 is optimization (convex + nonlinear ✓
via cvxpy/scipy), L3 is causal (dag_cycle_validation, backdoor ✓) + bayesian
(native_backend multi_chain_random_walk_metropolis, optional_pymc false),
L4 is optimization (λ-priced objective). Model IR has NO hybrid composite
type; `hybrid` family exists but means event-ODE, not cross-formalism
wiring (capabilities `hybrid_event_ode: true`, no `multiphysics` unless
approved). `multiphysics_cosimulation` is approval-gated internal
(`requires_approval: true`, consume-guard lists it). TSY will either (i)
force everything into one family (e.g. `optimization`) and lose DAG-ID
discipline, or (ii) reach for `hybrid`/`multiphysics` and hit an approval
dead-end mid-build. The charge must elect the substrate: recommended
single-`optimization`-family IR carrying L3/L4 as constraint/estimand
annotations, declared explicitly.
Fix: Patch P7 (family election + IR-to-layer mapping table).

### 1.4 Priors, uncertainty, and the priors problem

**S1-A9 [ADVISORY] — Priors are flagged ("declared priors, not measured
data") but the charge does not require honest propagation.**
[Substance: charge defect 3 line 137, discipline §4 line 69–72.]
Discipline §4 requires "declared distributions (fitted where estimable,
else declared priors with provenance; correlated propagation where a fit
covariance exists)". But the dominant priors — E edges (TMM C1 GAP),
r_{o,p} reach capacities (TMM C2 GAP: "specified, not numerically
evaluable"), volunteer-hour coefficients (TDS C1: ESTIMATE), ambiguity set S
(modeling choice), ξ reliability (THY C3), rival move set (TDS C2 / TMU
C1) — are ORDINAL or SET-valued, not distributional. "Propagate" without a
mapping from ordinal prior → distribution is theater: TSY can attach an
arbitrary Normal to every prior and report intervals that narrow to noise.
THY PELM explicitly carries proxy-error as latent posterior (charge line
33) — the ONLY layer where non-data uncertainty is a load-bearing output
(not a footnote); the charge never states that L1/L2 intervals must widen
under prior perturbation.
Fix: Patch P8 (prior-sensitivity falsifier: widen-narrow test on E/r).

### 1.5 Acceptance-falsifier strength

**S1-A10 [BLOCKING] — Three acceptance falsifiers are uncheckable as
written.**
[Substance: charge lines 107–125.]
(a) "Every TESTABLE hypothesis … maps to a model quantity or a declared
unmodeled gap" (line 112): no enumerated TESTABLE inventory exists in the
charge — the count is derivable (TMM/TDS/THY/TMU H-fields total 22 TESTABLE
marks: TMM 7, TDS 6, THY 4, TMU 5; measured grep -c). Without the frozen
inventory, "silently dropped" can only be found by re-reading 17 candidates
at TNJ stage. (b) "Sensitivity surface over ≥3 instrument vectors"
(line 115): no bound on surface points per vector; "≥3 vectors" of
arbitrarily clustered points (all scalar multiples) passes textually.
(c) "Determinism: byte-identical rebuild (falsifier: sha drift)" (line 118):
no canonicalization rule — JSON key order, float repr, and the
`uncertainty` action's `seed` payload field (default 0) determine sha;
two honest rebuilds can drift on whitespace alone. TVR's verifier (line
98) cannot adjudicate without a canonicalization + seed pin.
Fix: Patch P9 (frozen TESTABLE inventory appendix + vector-diversity rule +
canonicalization pin).

**S1-A11 [BLOCKING] — Stance falsifier (no ranking output) has no
mechanical detector.**
[Substance: charge line 124–125 + line 128–129 + QA charge M1
policy-object boundary.]
"weights in → allocations out; no ranked list" is enforceable only if the
build has a declared output schema. The charge lists deliverables (line
90–92: sensitivity-report, uncertainty-report, exports/) but no output
schema. `exports/` could contain a sorted allocation table (argmax-Φ
ranking in JSON = ranked target list by another name); the falsifier
"any ranking output" gives TNJ a semantic judgment call. Prior panels
learned this: the reps charge needed B3 caps + same-class merge rules to
make compliance mechanical (FOLD-TGT-REPS-QA B3/B4).
Fix: Patch P10 (output-schema closure: allocatives only + falsifier regex
+ TNJ grep).

### 1.6 Role-split and policy-object boundary

**S1-A12 [ADVISORY] — Role split TSY 150 / TVR 80 / TNJ 60 is calibrated
to the wrong risk profile; TVR cannot be "independent" sharing one corpus.**
[Substance: charge PINS line 145; QA charge M3 line 47.]
TSY cap 150 acknowledges build weight; TVR 80 = re-derive layer map from
source files + re-run validate/build + 3-vector sensitivity recompute +
byte-identical rebuild + R-B3 check. The prior QA panel's reviewer seats
ran $0.006–$0.067 and ≤35 turns for pure review (TMM 35/60, TDS ~16/60,
THY 13/60, TMU 13/60 — reference seats, not verifiers); a verifier that
re-runs `validate` + `uncertainty` + full rebuild on a 56MB estate
(vp1-assessed-panel 56M, t1 1.3M, R1 crosswalk 1.6M) within 80 turns is
feasible only if the build is a single batched python invocation (houses
rule). The deeper issue: TVR "independent" re-derivation reads THE SAME
four dossiers + same FOLD-DEANON + same corpus as TSY; common-mode
misreading (e.g. agreeing c_p is contact-budget) is undetectable. The QA
charge (line 47) names this; the synthesis charge does not.
Fix: Patch P11(a) (taint-channel rule: TVR re-derives BEFORE opening TSY
files; sequencing recorded) + 80-turn feasibility note.

**S1-A13 [ADVISORY] — TNJ verdict vocabulary (line 103) is missing the
house trichotomy discipline: SOUND / SOUND-WITH-AMENDMENTS /
NOT-DISPATCHABLE-AS-BUILT is TNJ-local; the charge itself needs the same
verdict line QA seats apply to it.**
The charge is STAGED — NOT DISPATCHED (line 15). Until amendments land it
is NOT-DISPATCHABLE-AS-BUILT under the QA trichotomy; after P1..P11 it is
SOUND-WITH-AMENDMENTS. The charge should carry a ratification line stating
the current class so the FOLD banner (QA §FOLD) can re-pin correctly.
Fix: Patch P11(b) (status-class line).

---

## 2. M2 TOKEN & COST EFFICIENCY (mechanical forms only)

Prior-panel cost calibration (opencode DB, measured): generation wave total
$0.148754 (TDS .018643 / THY .007924 / TMU .044812 / TMM .077374);
QA panel total $0.142847 (TA2 .067154 / TE2 .006707 / TJ2 .068986);
TNE $0.037111. QA-seat prior: TA2 $0.067154 (611 lines), TJ2 $0.068986
(390 lines), TE2 $0.006707 (261 lines) — the 10× spread tracks read
scoping, not insight volume. Synthesis build dwarfs all of these: corpus
126,705 bytes (13 files) is modest, but the DATA BINDING estate is not —
vp1-assessed-panel.csv 56M alone exceeds the entire §SOURCE OF RECORD by
440×. Every M2 proposal below carries a mechanical form AND a named quality
protection; exhortation-only proposals are absent by design (charge M2
falsifier: "exhortation-only proposal" = FAIL).

**M2-E1 — MUST/MAY read-scoping for TSY (mechanical form).** Form:
charge §SOURCE OF RECORD gains a MUST-READ table (exact paths; whole-file
only) + MAY-READ table (≤6 named estate files, declared in TSY skeleton
BEFORE reading, git-receipted) + FORBIDDEN-READ list (the 13 non-selected
candidates beyond the 4 selected layers; on-record dossiers are MUST-READ
but spare-table read — SCALES/GEOMETRY/SEQUENTIAL/DURABILITY matter only
for FOLD provenance, cite-not-absorb; >1MB CSVs = header + row-count +
cited-rows-only; vp1-assessed-panel 56M MUST never be whole-read — aggregate
to precinct grain via pre-computed vp1-header + row-count receipt).
Quality protection: coverage-fidelity — L3 PELM needs vp1 precinct means,
not 5,133×28-year rows; header-only preserves the estimand mapping while
preventing a 56MB context spike that alone costs ≈$0.05–$0.10 at prior
seat rates. Falsifier: any whole-file read of a >1MB panel CSV (TVR checks
the skeleton byte-count line + `git status` of build logs).

**M2-E2 — Output caps on build artifacts (mechanical form).** Form: numeric
caps in the charge: model-spec.md ≤ 12,000 words (layer map + provenance
table + gap register; the 17-candidate corpus is 127KB — exhaustive
recitation is a token sink with no edge); each report (sensitivity,
uncertainty) ≤ 4,000 words; close ≤ 1,500 words; Python scripts uncapped
but with a 400-line soft review line (beyond 400 lines TSY appends a
line-count justification in the close). Caps are per-file, never pooled
(prior panel B3 discipline, FOLD-TGT-REPS-QA lines B3).
Quality protection: hypothesis-coverage — the falsifier inventory count
(P9: 22 TESTABLE) forces mapping-table completeness REGARDLESS of narrative
length; caps bound prose, never the register.

**M2-E3 — Batched measurement & determinism re-run bounding (mechanical
form).** Form: exactly one batched close shell emits wc + sha256 + DB
meter into the metering block (house rule, reps charge line 130 pattern);
TVR determinism = exactly 2 builds (original + 1 rebuild); a third build
requires a one-line justification in verify-TVR.md; `uncertainty` action
`points`/`samples` capped (points ≤ 200, samples ≤ 200 — CLI defaults,
`MAX_POINTS`/`MAX_SAMPLES` enforcement in source) and seeded
(`seed` pinned in the run record, no default-0 drift).
Quality protection: numerical-verification completeness — the CLI
`numerical-verify` path (`general_engine.numerical_refinement`) is the
tolerance study; 2 builds + 1 seeded uncertainty sweep preserves the
byte-identical falsifier (line 118) without an unbounded rebuild loop.

**M2-E4 — Checkpoint gate at TSY cap-150 midpoint (mechanical form).**
Form: progress line (turns used / files read / bytes read) at turn 75 of
150 (reps panel 40-of-60 pattern, TA2 M2 form; synthesized charge has NO
checkpoint line — the 150-turn build burns silently until TNJ). At 75:
IR JSON exists AND `validate` PASS logged, else STOP-and-report (not-try-
harder). A second checkpoint at turn 120 requires sensitivity surface
rendered (≥3 vectors, P9 diversity rule), else STOP.
Quality protection: architectural-fidelity — the overwhelming build risk
(S1-A1/A3/A5) manifests before turn 75; the gate converts a 150-turn
wasted run into a 75-turn diagnostic.

**M2-E5 — Axios-specific gate: no network axiomize, no repeated heavy
runs (mechanical form).** Form: charge gains one gate line: "TSY axiomize
calls are local-subprocess ONLY; every call logs (ts, action, --approve-
heavy y/n, exit-code, output sha); `--approve-heavy` invocations ≤ 2
(uncertainty + numerical-verify), each with a one-line justification;
a third heavy call = adjudication escalate before proceeding." QA charge
asks "whether axiomize-CLI discipline needs additional gate lines" — yes,
this one: the consumption guard (`consumption_guard.guarded_actions`
lists heavy_compute, bayesian_sampling, numerical_refinement,
multiphysics_cosimulation, surrogate…) is a POLICY surface, not a per-seat
budget; the gate line above is the budget.
Quality protection: sensitivity/uncertainty honesty — bounding heavy runs
to 2 forces TSY to design the sweep once, correctly, rather than
re-sweeping until the surface looks good (p-hacking the ambiguity set).

**M2-E6 — TVR/TNJ read-scoping (mechanical form).** Form: TVR MUST-READ =
charge + FOLD-DEANON + 4 seat files + 4 dossiers + model-spec/IR (post-
TA3 P11 sequencing); MAY-READ ≤ 3 estate files (header+counts); TNJ MUST-
READ = model-spec + IR + both closes + P9 inventory ONLY (no re-read of
17 candidates — TNJ checks the register, not the corpus).
Quality protection: verifier independence — TVR reading TSY's framing
before its own re-derivation collapses independence faster than any
token saving (see S1-A12); sequencing costs zero tokens.

**M2-E7 — Stale-pin and staged-dir preconditions (mechanical form).**
Form: dispatch gate in the charge: dispatch prompts re-pinned to the
FINAL post-amendment charge sha16; stale pin = NOT DISPATCHABLE (already
line 147–148 — retained verbatim); orchestrator-created staging dirs
under target-sheet/model/ (already line 148–149 — enumerated explicitly:
model-spec dir, run-record dir, exports dir pre-created; a seat creating
its own dir = dispatch defect). Adds zero token cost.
Quality protection: pin-integrity — every prior panel's first blocking
finding was a stale pin (TA2 S1-A1; TE2 concurrence); the gate must be
enforceable pre-dispatch, not discovered at Gate A.

---

## 3. M3 IMPROVEMENTS (blocking-first, Sx-Ay, patch-ready)

Assembled from §1; each improvement is an amendment patch (full replacement
text in §4). Blocking set (SOUND-WITH-AMENDMENTS requires all):
P1 object register (S1-A1), P2 acyclicity DAG (S1-A3), P4 capacity conservation
(S1-A5), P5 axiomize conformance table (S1-A6), P6 audited-dimensionless rule
(S1-A7), P9 falsifier hardening — inventory + vector diversity + canonicalization
(S1-A10), P10 output-schema closure (S1-A11).
Advisory set: P3 gap register (S1-A4), P7 family election (S1-A8), P8 prior-widening
test (S1-A9), P11 role/sequencing + status-class (S1-A12/A13), P2-recital
(S1-A2), plus M2:E1–E7 folded into §§SOURCE/READ/PINS of the charge
as gate lines (see §4 M2 patches).
Unstated-risk supplement beyond the QA charge's four examples
(circularity L2→L4→L2, capacity double-count, priors problem, TVR
independence): (i) family-election dead-end (S1-A8) — TSY reaches
`hybrid` and stalls on `multiphysics` approval mid-build; (ii) defaulted-
dimensionless silent PASS (S1-A7) — validate green, units fiction;
(iii) non-uniqueness of "weights in" — the charge's policy-object bar
(line 40) names plank weights but L2/L4 need λ-durability + coverage
floors + ambiguity α as co-instruments; without a closed instrument vector
(TSY cannot finish the sensitivity surface, the panel's core deliverable)
the "weights" gate is decorative. Patch P10 closes the instrument vector
at 5 components (plank 5-vector + λ-durability + coverage floor κ +
intermediation cap + α) — matches the charge's own sensitivity list
(line 74) plus CYCOVERAGE/threshold discipline from TMM C4.
Role-cap calibration: retain TSY 150 / TVR 80 / TNJ 60 with P11 sequencing;
the calibration risk is TVR blob-read of the 56MB panel — M2-E1 FORBIDS
it, deferring to aggregate receipts; 80 turns is then ample (prior
verifier-equivalent work: TA2 611 lines in ~40 turns).

### Acceptance items added (each falsifier-governed)
- Unit-audit review: TVR greps model-spec unit table, asserts count =
  symbol count, every dimensionless row has a reason (P6).
- Export validation: `status: PASS` must include the `portable-bundle-v1`
  shape check, not merely JSON/PASS presence (P5 table row 7; the
  `extended_export` path — if the bundle is TOOL_UNAVAILABLE on this
  venv, TSY must declare it rather than emit pseudo-standard XML).
- TVR re-derivation bound: TVR re-derives the P1 object register
  independently and asserts |register ∪ TVR-register| = 8 with no
  unmapped object (P1).

---

## 4. PATCH-READY AMENDMENT APPENDIX

Patch convention: each P-patch gives (a) target lines in
CHARGE-TGT-MODEL-SYNTHESIS-v1.md, (b) verbatim replacement text to
insert/replace, (c) acceptance falsifier addition. P11 is two patches
(P11a sequencing, P11b status-class). M2 patches are folded as P12–P13
gate lines (READ scoping + caps + checkpoints + axiomize gate).
After all patches land, the charge re-pins (sha256 full + sha16) and
dispatch prompts are written fresh against the new pin (QA §FOLD).
Allow ~6 pages reflow; TSY/TVR/TNJ text addresses change by the
inserted lines — TNJ adjudication must reference PATCHED line numbers.

**P1 — Object register (blocking; target: §PRIMARY OBJECTIVE lines 22–41,
replace with enumerated register).** Replacement intent: list 8 objects
with NAME + FRAME + INTERFACE SIGNATURE (in/out variables, bands), e.g.
L1a SEED-CASCADE (graph; in: org-precinct E_prior, θ_p; out: cascade
reach C(S)); L1b INSTITUTION-CAPACITY-SET (set Φ; in: c_p budget cap,
r_{o,p}; out: S minimal); L2 ROBUST-RECOURSE (program; in: x commitment,
ambiguity S_amb, α; out: y_s contingency); L3a DAG-ID (causal; in: estate
nodes + Z; out: admissible adjustment set); L3b RIRD (distribution; in:
randomization design; out: τ_g intervals); L3c PELM (bayesian; in:
indicators M_j; out: posterior p(ξ_g)); L4a DURABILITY (program; in:
λ-durability; out: J(S)); L4b INTERMEDIATION CAP (constraint; in:
share-cap; out: single-intermediary ceiling). Falsifier: any IR component
without a register row = FAIL; any register row without an IR component =
FAIL (TNJ checks both directions).

**P2 — Interface DAG + acyclicity (blocking; target: §PRIMARY OBJECTIVE,
append).** DAG: L3(measurement) → L2(commitment) → L1(spine) → L4(critique,
reporting-only within the run). L4 weights are INPUT (principal instrument
vector), never re-fit from L2 costs during the run; L2 ambiguity is frozen
before sensitivity sweep. Falsifier: cycle in the declared DAG (TVR
topological-sort check on the P1 signature graph) = FAIL.

**P3 — Joint gap register (advisory; target: §SEAT TASKS TSY, append).**
One table: gap / missing asset / affected register objects / unblock route /
model treatment (prior, latent, or unmodeled). TVR checklist line covers it.

**P4 — Capacity conservation (blocking; target: §AXIOMIZE DISCIPLINE,
append §9).** One budget B (volunteer-hours); conversion:
volunteer-hours = Σ_{o,p} (r_{o,p} × walk_cost(T1 band) × per-hour rate);
c_p re-typed as cap on allocated hours per precinct, not a separate
reach-unit pool. Falsifier: Σ L1-allocated hours > B OR Σ L2-committed
hours > B OR double-spend > 0 = FAIL.

**P5 — Axiomize conformance table (blocking; target: replace
§AXIOMIZE DISCIPLINE §§2–8 with 8-row table).** Rows: (1) validate —
`model --action validate`, status PASS required, dimension+scale layers;
(2) units — audit-table rule (see P6), CLI has no require_units flag;
(3) uncertainty — `model --action uncertainty` with bounded
parameter_uncertainty (1..2000) + pinned seed; correlation coverage
declared hand-rolled in build_model.py if used, with TVR re-sweep line;
(4) sensitivity — hand-rolled via sensitivity/analysis.py
local_sensitivity/mc_sensitivity OR validity parameter_scan, chosen and
declared in model-spec, surface over the P10 5-component instrument
vector; (5) numerical-verify — `model --action numerical-verify`,
tolerance ≥ 1e-6 pinned (diagnostic code path `general_engine.
numerical_refinement`); (6) run-record — v1.13.0-pattern schema fields
enumerated (tool_versions, seed, data_hash, assumptions, solver,
integrity hash, CLI invocation log); (7) export — `model --action export`
formats json + portable-bundle-v1 with extended-export shape declared,
TOOL_UNAVAILABLE = declared gap, never pseudo-XML; (8) heavy-gate —
M2-E5 two-call `--approve-heavy` budget restated here.

**P6 — Audited-dimensionless rule (blocking; target: §AXIOMIZE §3
append).** Every symbol with unit = "dimensionless" (explicit OR
defaulted) requires one audit row with non-empty reason; TVR mechanical:
grep symbol count vs audit-row count; PASS requires equality. Charge line
110 falsifier trued to "any defaulted-dimensionless parameter without an
audit row" (not merely "unitless").

**P7 — Family election (advisory; target: §AXIOMIZE §1 append).**
Elect single-family `optimization` Model IR (schema_version 1.0) with
L3-identification as constraint annotations + `validity_domain` entries;
L1 network carried as `optimization` constraint structure (graph_dynamics
as executor, not as family). Any `multiphysics`/`surrogate` reach =
gate-escalate, never silent.

**P8 — Prior-widening test (advisory; target: §UNCS/ACCEPTANCE
append).** For E edges and r reach: perturb the prior support by ±1
footprint (7→8 footprint merge/split per TMM degeneracy) and recompute
intervals; if interval width does not widen monotonically, the prior
propagation is declared decorative = FAIL. Links THY PELM posterior width
to L1/L2 output intervals (QA charge priors problem closed at the
integration level, not per-layer).

**P9 — Acceptance hardening (blocking; target: replace
§ACCEPTANCE lines 107–118).** (a) Frozen TESTABLE inventory: 22 marks
(TMM 7, TDS 6, THY 4, TMU 5) appended as P9-A; TVR asserts count = 22
with mapping rows, falsifier: any inventory mark silently dropped.
(b) Vector diversity: the ≥3 instrument vectors must span (i) λ low/high,
(ii) coverage-floor κ active/inactive, (iii) plank-emphasis rotation —
scalar multiples of one vector do not satisfy. (c) Determinism: canonical
bytes = JSON `sort_keys=True` + fixed float repr (`repr` shortest) + SHA-
256 of model-ir.json + run-record; seed pinned, rebuild count ≤ 2 (M2-E3).

**P10 — Policy-object closure (blocking; target: §PRIMARY OBJECTIVE lines
38–41 + §SEAT TASKS TVR line 98 append + §ACCEPTANCE line 124 append).**
Instrument vector closed at 5 components: plank 5-vector (default
equal-weight, principal-overridable), λ-durability, coverage floor κ,
intermediation share cap, CVaR α. Output schema: {allocation: per-precinct
allocative quantities (non-ordinal), sensitivity-surface: values keyed by
the 5-vector, uncertainty-intervals: HDI95 on allocations}. Falsifiers:
any `rank`, `order`, `sort`, or `argmax`-indexed ordinal output = FAIL;
TNJ grep for rank/order/sort over allocation keys; R-B3 (no voter/person
named in allocation table) retained verbatim (charge line 98).

**P11a — TVR taint sequencing (advisory; target: §SEAT TASKS TVR
append).** TVR re-derives P1 register BEFORE opening TSY artifacts;
order-receipt line in verify-TVR.md (ts of re-derivation vs ts of first
TSY read). TNJ checks the receipt.

**P11b — Charge status-class line (advisory; target: §status header).
"status class: SOUND-WITH-AMENDMENTS (blocking P1, P2, P4–P6, P9, P10)".
Re-pin after patches; dispatch requires principal order + fresh pins.

**P12 — READ scoping (M2-E1/E6/E7; target: §SOURCE OF RECORD +
§SEAT TASKS).** MUST-READ table + MAY-READ ≤6 (TSY) / ≤3 (TVR/TNJ)
skeleton-declared + FORBIDDEN-READ (13 non-selected candidates +
56MB whole-file ban) + staged-dir enumeration. GR gate: skeleton names
MAY-READ paths with row-count receipts before reading; >1MB = header +
row-count + cited rows only.

**P13 — Caps + checkpoints + axiomize gate (M2-E2/E3/E4/E5/E7; target:
§SEAT TASKS + §PINS append).** Caps: model-spec ≤ 12,000 words /
reports ≤ 4,000 each / close ≤ 1,500; checkpoints at TSY 75 (validate PASS
or STOP) and 120 (surface rendered or STOP); determinism ≤ 2 builds,
uncertainty points/samples ≤ 200 seeded; axiomize gate: local-subprocess
log (ts/action/--approve-heavy/exit/sha), `--approve-heavy` ≤ 2 calls
with justification; dispatch pins fresh (retained strong gate line).

---

## 5. METERING

Metering block (opencode DB, MEASURED — never estimated; close-authoring
snapshot at final-write; the session row is the measured figure; a file
cannot contain its own final hash — the block below records the
final-file sha after close in ledger.md + one wave-manifest row):
- Session: ses_ddbbf33deffejtBeZEdFy0SHqE (SEAT-TA3-or; DB lookup at
  close; opencode DB session.cost is the `usage.costUsd` figure).
- Lane/billing (verbatim, also §0):
  this seat runs on the opencode lane via OpenRouter, model
  meta/muse-ember (live-resolved 2026-11-28). Not commandcode/GOAT,
  not Nous, not Xiaomi local CLI.
- usage.costUsd: 0.0672504 MEASURED (opencode DB session.cost,
  close-authoring snapshot; tokens in 399,173 / out 19,676 / reasoning
  15,727 / cache_read 2,407,900 / cache_write 0; DB model
  meta/muse-ember / provider openrouter). Estimated = FAIL per charge.
  Cap 80 (prompt-level; opencode lane exposes no cmd T1 counter —
  declared, not fabricated).
- Zero fetches (NO-FETCH absolute; axiomize CLI `capabilities` is a
  local subprocess, permitted); write-first skeleton marker; parent
  artifacts byte-unchanged (6 share rechecks at close: QA charge,
  synthesis, FOLD-DEANON, four seat files, four dossiers, CHARTER,
  KNOWLEDGE-MAP Layers A–B).
- Deliverable: target-sheet/model/reviews/verdict-TA3.md.

## 6. CLOSE

Header verdict restated: **SOUND-WITH-AMENDMENTS** (blocking S1-A1,
S1-A3, S1-A5, S1-A6, S1-A7, S1-A10, S1-A11; advisories S1-A2, S1-A4,
S1-A8, S1-A9, S1-A12, S1-A13). M2 proposals M2-E1..M2-E7 carried as
_P12/P13 of the patch appendix. Amendments apply on PRINCIPAL
RATIFICATION ONLY (QA §FOLD); charge re-pins; dispatch prompts written
with fresh pins.

DONE-TA3
