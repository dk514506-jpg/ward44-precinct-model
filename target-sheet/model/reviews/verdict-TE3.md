# QA VERDICT — Seat TE3 (engineer, pairwise-on-TA3, model-synthesis charge)

Seat: TE3 engineer, pairwise-on-TA3. Charge sha16 pin ee9fc27f373574f9 —
VERIFIED FIRST ACTION via sha256 file hash
ee9fc27f373574f9a6795ad77a9fe048164c50adb2419776d015b21254747b64 (MATCH).
Subject pin f020bbcdf6a4bc63 — VERIFIED FIRST ACTION
(f020bbcdf6a4bc632d09723ff601eca2991cfe35d00f23944109d40bd379aeae, MATCH).
Dependency guard: target-sheet/model/reviews/verdict-TA3.md exists, 629
lines, close marker DONE-TA3 present (final line), sha256
ecffeabeb7062792db619c318c07d3bf58afa918d661ca7c5dbcf0348498b3b9
(matches ledger row) — PASS.

Lane/billing (verbatim): this seat runs on the opencode lane via OpenRouter,
model xiaomi/mimo-v2.6-pro (principal-named for these seats, live-resolved
2026-11-28; the DB model field is the billing truth — measured: session
ses_ddbbb6f58ffePlsDrVTUc2OEiA model {"id":"xiaomi/mimo-v2.6-pro",
"providerID":"openrouter"}). Not commandcode/GOAT, not Nous, not Xiaomi
local CLI.

Read-before-verdict (re-measurement set): subject charge whole (150 lines),
TA3 verdict whole (629 lines), FOLD-DEANON.md whole (53 lines), four
representation seats (TMM 183 lines sha256 9709fa3e…, TDS 156 / 4fb82ab7…,
THY 70 / 4eb10322…, TMU 66 / af81f8da…), four on-record dossiers
(SCALAR-UPGRADED a5d8cec0…, COALITION-GEOMETRY f0f58b45…,
SET-FUNCTION-SEQUENTIAL ea1a0e33…, COALITION-DURABILITY 5661f059…),
CHARTER.md whole (55 lines), QA charge whole, CHARGE-TGT-REPS-QA-PANEL +
FOLD-TGT-REPS-QA (B3/B4), reps charge §5 line 130, ledger.md metering
rows, axiomize capability + CLI + venv source (local subprocess, NO
network), opencode DB session rows (billing truth).

Zero fetches (NO-FETCH absolute; axiomize CLI via local subprocess
permitted — `capabilities`, `model --help` only, no heavy actions);
write-first skeleton at target-sheet/model/reviews/verdict-TE3.md before
substantive measurement reads; marker last.

## 0. HEADER VERDICT

**Pairwise on TA3: CONCUR-WITH-CORRECTIONS on CHARGE-TGT-MODEL-SYNTHESIS-v1
= SOUND-WITH-AMENDMENTS.**

TA3's blocking set (S1-A1, S1-A3, S1-A5, S1-A6, S1-A7, S1-A10, S1-A11) is
ADOPTED — every substance claim re-measures on disk. TA3's advisory set
(S1-A2, S1-A4, S1-A8, S1-A9, S1-A12, S1-A13) adopted. M2-E1..M2-E7 adopted
(mechanical form + quality protection present on all seven).

Corrections/extends that the fold must carry (this seat's findings):
- **S2-A1 [BLOCKING]** — TA3's own patch set is internally inconsistent:
  P7 (family election: single `optimization` IR) collides with P5 row 3
  (CLI `uncertainty` MC propagation), which is family-gated to
  {ODE, STOCHASTIC, ALGEBRAIC} in the installed engine. Under P7 as
  written the charge's uncertainty-intervals acceptance is unreachable
  through the axiomize CLI.
- **S2-A2 [BLOCKING]** — TA3's P9-A frozen inventory figure "22 TESTABLE
  marks" is a `grep -c` LINE count (reproduces exactly 7/6/4/5 = 22), not
  a hypothesis count. Measured H-mark count = 56 (TMM 20 / TDS 12 / THY
  12 / TMU 12) + 2 TESTABLE alternatives. P9-A as drafted under-powers
  its own falsifier by 2.5×.
Dissents on measured figures: S1-A6(d) export gap (bundle IS reachable at
the CLI surface — downgrade to naming advisory, S2-A5); S1-A10(a) count
(above); M2 cost block's "TNE $0.037111" (fold snapshot; DB billing truth
now $0.055531) and "5,133×28-year rows" (grid figures reproduce; actual
file rows 457,565) and "440×" (measured 460.7×) and "$0.05–$0.10" 56MB
read cost (measured extrapolation $0.17–$0.32). All dissents are figure
corrections, not verdict reversals: disk adjudicates, and the substance of
every dissented item stands stronger than TA3 wrote it.

Advisory additions: S2-A3 (metering drift convention — measured post-close
`session.cost` drift on 4 of 10 prior sessions), S2-A4 (dangling finding
IDs inside TA3's verdict), S2-A6 (M2 figure corrections), S2-A7 (charge
"`uncertainty` / `propagate`" names a non-action).

---

## 1. RE-MEASUREMENT OF TA3 CLAIMS (concur / dissent / extend)

Convention: S1-Ay = TA3 finding (his file); S2-Ay = this seat's finding
(this file). NOTE: TA3's preamble cites "S2-A4" and his §0 lists "S1-A14"
— neither is defined in his verdict (see S2-A4). TA3's dangling "S2-A4"
is NOT this file's S2-A4; fold resolves by (file, id) pair.

### 1.1 Pins, paths, corpus (TA3 preamble claims)

| TA3 claim | Measured | Verdict |
|---|---|---|
| Charge pin ee9fc27f373574f9 MATCH | sha256 ee9fc27f373574f9a6795…b64 | CONCUR |
| Subject pin f020bbcdf6a4bc63 MATCH | sha256 f020bbcdf6a4bc632d097…eae | CONCUR |
| Subject 150 lines | wc -l = 150 | CONCUR |
| FOLD-DEANON 53 lines | 53 | CONCUR |
| TMM 183 / TDS 156 / THY 70 / TMU 66 lines + sha8s 9709fa3e/4fb82ab7/4eb10322/af81f8da | all 8 measured MATCH | CONCUR |
| Dossier sha8s a5d8cec0/f0f58b45/ea1a0e33/5661f059 | all 4 MATCH | CONCUR |
| Corpus "126,705 bytes (13 files)" | exact: FOLD+4 seats+4 dossiers+CHARTER+KNOWLEDGE-MAP+REPS charge+SYNTHESIS charge = 126,705 B / 13 files | CONCUR (exact) |
| "42 rows → 7 footprints" TMM.md line 44 | line 44 verbatim: "42 org rows × 21 precincts … effective graph is 7 footprints deep" | CONCUR |
| Φ = Σ_p min(c_p, Σ r_{o,p}) at TMM.md line 53 | line 53 verbatim | CONCUR |
| TDS.md line 36 ambiguity/cost/volunteer-hour | line 36 verbatim ("scenarios generated from declared material-interest geometry variants", "cost(x,y_s)", "total volunteer-hour budget") | CONCUR |
| FOLD lines 51–53 pairings; line 49 "1–3 representations"; lines 34–36 dedup; TMU interface 3/5 | all verified at cited lines (ranking spans 5–30) | CONCUR |
| vp1-assessed-panel "56M"; t1 1.3M; R1 crosswalk 1.6M | 58,373,260 B (≈56M); 1,333,443 B; 1,587,394 B | CONCUR |
| "5,133×28-year rows" | pin10 unique = 5,133, years unique = 28 (1999–2026) ✓; but file rows = 457,565 (3.18× the 143,724 grid) | DISSENT-IN-PART (grid ✓, row count understated; strengthens M2-E1) |
| "exceeds §SOURCE OF RECORD by 440×" | 58,373,260 / 126,705 = 460.7× (440× holds only for the 56MB round figure) | DISSENT-IN-PART (figure) |
| QA prior costs TA2 .067154 / TE2 .006707 / TJ2 .068986 / total .142847 | opencode DB session.cost: 0.06715404 / 0.006706914 / 0.068985796 / 0.14284675 | CONCUR (exact to 6 digits) |
| Generation wave .018643/.007924/.044812/.077374, total .148754 | ledger fold-trued = 0.018642888 / 0.007924386 / 0.044811936 / 0.077374298 ✓; live DB: THY/TMU/TMM match, TDS drifted to 0.024766074 | CONCUR (fold-trued) + EXTEND S2-A3 |
| "TNE $0.037111" | FOLD-DEANON line 45 = $0.037111 ✓ snapshot; DB (ses_ddc03394fffeMBnOX4QK4TcfAg) now 0.055531040 (180,942 in vs FOLD 133,756) | DISSENT (figure is a snapshot; billing truth drifted +49.8% — S2-A3) |
| "TA2 611 / TE2 261 / TJ2 390 lines"; "10× spread" | wc: 611 / 261 / 390 ✓; 0.067154/0.006707 = 10.0× ✓ | CONCUR |
| VP1 "not numerically evaluable" / ESTIMATE labels | TMM line 44 "Edges are declared priors"; TDS line 40 "ESTIMATE(declared)" | CONCUR |
| TESTABLE inventory "22 marks (TMM 7, TDS 6, THY 4, TMU 5), measured grep -c" | grep -c = 7/6/4/5 = 22 ✓ as LINES; grep -o H-marks = 20/12/12/12 = 56 + 2 "TESTABLE alternative" (TMM lines 62/122) | DISSENT on label/figure (S2-A2); method disclosed, unit wrong |

### 1.2 S1 findings

**S1-A1 (8 objects / no register) — CONCUR.** Charge lines 24–37 = a layer
menu; no object register anywhere in the 150 lines (re-read whole). L3
text (lines 30–33) reaches 3 THY objects (estimand-graph = DAG-ID;
"identification condition or declared unidentifiability" = RIRD/IST
family; "proxy-error carried as latent posterior" = PELM); L4 (34–37) = 2
(TMU durability + TIM share cap); L1 = 2; L2 = 1 (+1 scenario draw from
TDS C1/TAIL-RISK — TDS.md:36 confirmed). Register size 8–9 depending on
IST; the hole is the missing register, not the number. Interface
collisions claimed (Φ vs recourse both consume org–precinct coverage;
PELM vs TIM latent/intermediation) all present in the cited sources.
Extend: TVR bound should assert register ⊇ {8 named} with IST as
declared-in-or-out (P1 wording already direction-checks both ways).

**S1-A2 (FOLD NEXT underdetermines L4) — CONCUR.** FOLD line 49 "1–3
representations" vs charge's 4-layer ratification verified; P2-recital is
the right weight. Minor: TMM also shows hypothesis-interface 3/5 (line 7)
— the interface-weakness point is TMU's rank-4 position, as TA3 frames it.

**S1-A3 (L2→L4→L2 circularity; no interface DAG) — CONCUR.** No acyclicity
contract in the charge (whole-file re-read). L2 ambiguity fit from L3
estimands under L4 prices is textually reachable; P2's declared DAG
(L3→L2→L1→L4, L4 frozen during L2 fit) is a sound topological order and
matches TA3's own S1-A3 prose. Falsifier (cycle = FAIL at TNJ) is
mechanical. Adopt blocking.

**S1-A4 (no joint gap register) — CONCUR.** Charge line 86 asks per-dropped-
hypothesis gaps; defects 1–5 (134–142) are 5 rows, not the ≥6 telemetry
gaps the four candidates declare (membership roster, volunteer hours,
gold-standard latent, rival telemetry, org ties, roster sizes — all
present in seat GAP/DATA BINDING lines). P3 advisory correct.

**S1-A5 (c_p double-spend) — CONCUR.** Measured unit split: TMM.md:53 c_p
= "precinct p's contact-capacity budget" over reach r_{o,p}; TDS.md:36
spends "total volunteer-hour budget" on x + y_s. Same physical volunteer
capacity, two unit systems, no conversion law in the charge (defect 3
line 137–138 flags priors but assigns no unit). 7-footprint degeneracy
(TMM.md:44) confirmed as amplifier. P4 falsifier (Σ_L1 ≤ B ∩ Σ_L2 ≤ B
jointly) mechanical. Adopt blocking.

**S1-A6 (six axiomize holes) — CONCUR-WITH-CORRECTIONS.** Measured CLI
dispatch: `axiomize model --action {plan,validate,simulate,fit,compare,
repair,export,stability,validity,discover,experiment-design,uncertainty,
bifurcation,numerical-verify,stop-check,surrogate}` — TA3's enum listing
matches EXACTLY (16 actions); `--approve-heavy` (plus --approve-migration,
--approve-repair) flags confirmed. Per-hole:
(a) CONCUR — no unit-scale action; `merge_dimension_checks`
(dimensional_engine.py:186) wired into validate/simulate/fit services
(general_services.py:134/149/163/175); checks are dimensional-exponent
PASS/FAIL per equation only; no `require_units` CLI flag (model --help);
ParameterSpec/VariableSpec `unit` defaults "dimensionless" (model_ir.py
lines 109/138/292/335 — TA3 cites 108/137/291/334, uniform ±1 drift, all
four defaults confirmed). The charge line 63 "fails closed on scale
mismatches" is prose the engine does not implement as a scale layer;
textual unit audit is indeed the only control. (b) CONCUR + extend —
CLI `uncertainty` → ads.model_uncertainty_service: payload
`parameter_uncertainty` dict, 1..2000 params (measured error text
"parameter_uncertainty must contain 1..2000 parameters"), quantiles,
points, samples, `seed` default 0; no covariance key anywhere; MC draws
are marginal per-parameter (advanced_diagnostics.propagate_parameter_
uncertainty) — correlated propagation has NO native substrate (fit-side
`split_uncertainty(parameter_covariance=)` consumes a fit covariance for
separation reporting only). (c) CONCUR — `sensitivity_analysis` absent
from the enum; measured `sensitivity/analysis.py:35 local_sensitivity`
and `:59 mc_sensitivity`; `validity` service does parameter_scan
(MAX_SCAN_VALUES 10,000). (d) **DISSENT-IN-PART (S2-A5)** — see §1.3;
the bundle IS reachable at `--action export`. (e) CONCUR — charge line
76 "v1.13.0 pattern" vs line 18 "v1.15.0" verified; measured version
chaos: axiomize/__init__.py `__version__ = "1.2.7"` (capabilities
`axiomize_version: 1.2.7`), dist-info axiomize-1.15.0 (plus
axiomize_quantum_skills_2_0-1.2.7.dist-info) — TA3 observed this as
"S2-A4", a DANGLING id (S2-A4 advisory of this file). (f) CONCUR —
--approve-heavy exists and is checked inside estimate_compute paths;
charge never budgets invocations. P5 conformance table adopted, with
row 3 amended per S2-A1 and row 7 amended per S2-A5.

**S1-A7 (silent defaulted-dimensionless) — CONCUR.** Defaults measured at
model_ir.py:109/138 (unit) and :292/335 (independent_unit); a
defaulted-"dimensionless" symbol validates clean; charge line 110
falsifier ("any unitless or unsourced parameter") does not distinguish
explicit vs defaulted. P6's audit-row + grep-equality rule is the right
mechanical detector. Adopt blocking.

**S1-A8 (family election missing) — CONCUR + EXTEND (S2-A1).** 14 families
measured in capabilities model_ir.families and all 14 in native_execution;
hybrid_event_ode: true; multiphysics_cosimulation listed in
consumption_guard.guarded_actions (a policy surface). Minor correction:
capabilities carries explicit `requires_approval` flags for
model_discovery / surrogate full-model generation / experiment_design /
migration / constraint repair — multiphysics is guarded via the consume
guard list, no separate `requires_approval: true` field measured for it;
TA3's "approval dead-end" risk stands via the guard. The un-stated
collision with the uncertainty substrate is S2-A1 (blocking on the patch
set).

**S1-A9 (prior propagation theater) — CONCUR.** Dominant priors measured
ordinal/set-valued (edges declared priors TMM:44; reach "specified, not
numerically evaluable" TMM:53 context; volunteer coefficients ESTIMATE
TDS:40; ambiguity S modeling choice; ξ latent). P8's widen-narrow test on
E/r is falsifiable and mechanical. Adopt advisory.

**S1-A10 (three uncheckable falsifiers) — CONCUR-WITH-CORRECTIONS.**
(a) DISSENT on the count (S2-A2): 22 reproduces only as grep -c lines;
the hypothesis-mark inventory is 56 (+2 alternatives). Frozen inventory
needed at mark granularity. (b) CONCUR — no vector-diversity rule in the
charge (line 115 "≥3 instrument vectors" only). (c) CONCUR + extend —
`seed` default 0 measured in both uncertainty and numerical-verify
services; canonicalization absent from the charge; extend: the portable
bundle's own sha256 (extended_export.py:96 — sha256 of sort_keys
canonical JSON, allow_nan=False) is a ready-made canonical-byte hash P9(c)
can pin directly. (b)/(c) mechanics otherwise sound.

**S1-A11 (no mechanical ranking detector) — CONCUR.** Deliverables list
(charge 90–92) has no output schema; exports/ content unconstrained;
falsifier line 124–125 is semantic-only. P10's closed instrument vector
(5 components) + allocative-only schema + TNJ grep (rank/order/sort/
argmax) is mechanical; R-B3 retained (charge line 98 ✓ — R-B3 is the
estate-wide facts-only/no-person-names convention, verified in
attribution charges/closes; CHARTER rule 2 supports). Adopt blocking.

**S1-A12 (role split / TVR independence) — CONCUR.** QA charge M3 line 47
names TVR independence (verified); synthesis charge silent (whole-file).
Taint sequencing (P11a) costs zero tokens and is receiptable. 80-turn
feasibility claim consistent with measured prior reviewer costs
(0.0067–0.0690 DB-confirmed) and reference-seat turns (TMM 35/60 ledger
✓, THY ~13/60 ledger ✓). Adopt advisory + P11a.

**S1-A13 (status-class line) — CONCUR.** Charge line 15 status
"STAGED — NOT DISPATCHED" verified; trichotomy label useful for FOLD
banner. Advisory.

### 1.3 S1-A6(d) dissent detail (S2-A5)

Measured route: cli.py:98 `"export": gs.model_export_service` →
general_services.py:227 `general_engine.export_model(format=)` →
v120_runtime.install (ALWAYS run at package import, axiomize/__init__.py
:15) has replaced export_model with export_model_v2 → export_extended
(extended_export.py:101) which maps
{"portable-bundle","portable-bundle-v1","bundle"} → export_portable_bundle
returning {"status":"PASS","format":"portable-bundle-v1", …, sha256 of
canonical model_ir}. TA3's code read of the UNPATCHED core
(_base_export_model: json/python/yaml/sbml/cellml, with sbml/cellml →
ADAPTER_REQUIRED and an explicit pseudo-XML refusal) is accurate, but the
installed engine surface routes the bundle first. The charge's line 78
"Export: portable-bundle-v1 + JSON; `status: PASS` on all exports" is
mechanically satisfiable at `--action export` today. Residual gap is
naming only (payload `format` field unstated in the charge) — downgrade
from blocking S1-A6(d) to advisory; P5 row 7 keeps its TOOL_UNAVAILABLE
discipline (measured: the engine itself refuses pseudo-standard XML).

### 1.4 M2-E1..E7 and the cost-calibration block

M2-E1 CONCUR (126,705/13 exact; 56MB ban correct — figures corrected in
S2-A6). M2-E2 CONCUR (per-file caps mirror prior B3 discipline —
FOLD-TGT-REPS-QA B3 = per-candidate length caps ✓, B4 = DATA BINDING
exact paths ✓; TA3's "same-class merge rules" phrase is loose but the
B3/B4 citations exist). M2-E3 CONCUR + extend: measured CLI defaults
points=200/samples=200 (advanced_services.py:74-75) with engine hard caps
MAX_POINTS = 200,000 / MAX_SAMPLES = 100,000 (limits.py:24-25) — "≤200"
is a seat budget at default level, NOT engine enforcement (S2-A6). M2-E4
CONCUR (no checkpoint line in the synthesis charge — verified; TSY 150
burns silent). M2-E5 CONCUR (guarded_actions list measured: spawn_subtask,
repeat_alternative_method, extra_paid_model_call, heavy_compute,
constraint_rebuild, model_discovery, experiment_design, ir_migration,
bayesian_sampling, multiphysics_cosimulation,
surrogate_training_data_generation, numerical_refinement — the gate line
is the per-seat budget the guard lacks). M2-E6 CONCUR (sequencing free;
independence real). M2-E7 CONCUR (charge 147–149 verified: stale pin =
NOT DISPATCHABLE; staging dirs orchestrator-created).

Cost-calibration block: QA panel figures DB-confirmed EXACT (§1.1);
generation figures fold-trued confirmed; TNE figure is a snapshot (S2-A3).

---

## 2. OWN FINDINGS — M1 CHARGE QUALITY

**S2-A1 [BLOCKING] — Patch-set collision: P7 family election disables the
P5 row-3 uncertainty substrate (extend of S1-A8 × S1-A6(b)).**
[Substance: advanced_diagnostics.py:151 `propagate_parameter_uncertainty`
family gate at lines 165–170: returns `{"status":"TOOL_ROUTE_REQUIRED",
"detail":"generic uncertainty propagation requires a native executor for
this family"}` unless model.family ∈ {ODE, STOCHASTIC, ALGEBRAIC}.
Measured: the CLI `uncertainty` action (cli.py:103 →
advanced_services.model_uncertainty_service) calls exactly this
propagator.] The integrated model is a network/optimization/causal
program. P7 elects `optimization`. Under P7 as written, `--action
uncertainty` returns TOOL_ROUTE_REQUIRED and the charge's acceptance
line 115 ("uncertainty intervals with declared distributions") cannot be
met through axiomize; TSY must either hand-roll MC in build_model.py
(undermining "axiomize discipline" and TVR re-run), declare a false ODE/
ALGEBRAIC wrapper family (unit/semantics fiction), or fall back to
parameter-level normal CIs (services.uncertainty_service style: intervals
on [value, error] pairs, NOT propagated through the model — not the
charge's deliverable). This is a build-time dead-end of exactly the kind
S1-A8 warns about, but INSIDE TA3's own patch set: adopt P5 and P7 and
the build still fails. Fix (fold-level, replaces P5 row 3 + P7 clause):
elect substrate family = `optimization` for the IR **plus** a declared
ALGEBRAIC/STOCHASTIC surrogate equation set for the allocation map used
ONLY for MC propagation (registered as a second Model IR object in the P1
register), OR amend acceptance line 115 to "parameter-level intervals
from `uncertainty` + allocation-level intervals from a declared
build_model.py MC with TVR re-sweep line". Falsifier: `--action
uncertainty` on the delivered IR returns TOOL_ROUTE_REQUIRED = FAIL.

**S2-A2 [BLOCKING] — P9-A's inventory unit is wrong: 22 lines ≠ 22 marks
(dissent on S1-A10(a) figure).**
[Substance: measured `grep -c TESTABLE` = TMM 7 / TDS 6 / THY 4 / TMU 5 =
22 (reproduces TA3's disclosed method exactly); measured `grep -o` H-mark
counts = TMM 20 (5 candidates × H1–H4) / TDS 12 (4 × H1–H3) / THY 12 /
TMU 12 = 56 marks, plus 2 "TESTABLE alternative" arms (TMM.md lines 62,
122).] TA3's P9-A would freeze 22 LINE citations and have TVR "assert
count = 22"; a build that maps 22 lines while silently dropping 34 of the
56 hypotheses packed onto those lines passes. The charge's falsifier
(line 113 "any silently dropped hypothesis") operates at hypothesis
granularity. Fix (correction to P9-A, blocking): freeze 56 H-marks with
per-mark rows (mark id → model quantity | declared unmodeled gap), plus 2
alternative-arm rows; TVR asserts count = 56 + 2 with both-direction
mapping; grep -c line counts may be recorded as a secondary receipt only.

**S2-A3 [ADVISORY] — Metering convention has no drift rule; measured
post-close `session.cost` movement on 4 of 10 prior sessions (extend of
M2-E3/close metering).**
[Substance: measured DB vs ledger/FOLD snapshots: TDS 0.018642888 →
0.024766074 (+32.8%, session resumed/extended post-close); TNE 0.037111 →
0.055531040 (+49.8%); TA3 0.0672504 → 0.072406384 (+7.7%); TJ3 0.042892294
→ 0.045318142 (+5.7%). THY/TMU/TMM/TA2/TE2/TJ2 stable at their recorded
finals.] House convention (CHARTER rule 6 + reps charge line 130 +
"estimated = FAIL") requires DB-measured costUsd but never says whether
billing truth is the close-authoring snapshot or DB-at-fold. TA3's own
M2 block silently mixes both (QA-prior = live finals; generation = fold
snapshots; TNE = a snapshot that is no longer the billing truth).
Mechanical form: close metering block records (session id, close-snapshot
costUsd); the FOLD row re-reads DB and appends (db-at-fold costUsd,
delta); |delta| > 5% requires a one-line cause (resumed session / re-run)
or the row is marked UNTRUED. Quality protection: billing-truth integrity
of wave totals — otherwise fold totals mix time-stamped and live figures
(measured spread today: wave "TNE + generation" is $0.185865 by snapshots
vs $0.210208 by live DB).

**S2-A4 [ADVISORY] — TA3's verdict carries two dangling finding IDs and
one stale patch range (hygiene for fold extraction).**
[Substance: TA3 §0 advisory list includes "S1-A14" — no S1-A14 is defined
anywhere in his §1 (only S1-A1..A13) and his §6 close drops it; TA3's
preamble says "see S2-A4" for the version mismatch — no S2 section exists
in his file (likely a leftover of a numbering plan or a cross-wave echo
of TE2's S2-A4 in the REPS panel); TA3 §0 says "P1 .. P11" while §4
defines P1..P13 (P12/P13 named only in §6).] Mechanical form: fold
extracts blocking/advisory sets only from defined (file, id) pairs;
undefined ids are recorded as VERDICT-DEFECT rows, never counted.
Quality protection: fold-set integrity — an undefined S1-A14 in the
advisory list would otherwise either vanish silently or be invented at
fold.

**S2-A5 [DISSENT-IN-PART on S1-A6(d), carried as advisory amendment]**
(see §1.3 for the measured route). P5 row 7 replacement: "(7) export —
`model --action export` with input-json `"format":"portable-bundle-v1"`
(measured: returns status PASS via installed v120 export_model_v2 →
export_portable_bundle; bundle manifest carries sha256 of canonical
model_ir) + `"format":"json"`; bare sbml/cellml aliases return
ADAPTER_REQUIRED with pseudo-XML refusal — declare, never emit
pseudo-standard XML; TOOL_UNAVAILABLE = declared gap." Falsifier
unchanged.

**S2-A7 [ADVISORY] — Charge line 69 "`uncertainty` / `propagate`" names a
non-action (naming; folds into P5 row 3 / S2-A1).**
[Substance: measured enum has `uncertainty` only; `propagate` exists as a
library function (axiomize/uncertainty/quantify.py:43, scalar-func MC) and
inside propagate_parameter_uncertainty (Model IR MC).] The slash-notation
invites TSY to invoke a nonexistent action or the wrong propagator. Fix:
P5 row 3 names the single action `model --action uncertainty` and states
the family gate (S2-A1) explicitly.

---

## 3. OWN FINDINGS — M2 TOKEN & COST EFFICIENCY

All proposals: mechanical form + named quality protection (QA falsifier:
exhortation-only = FAIL).

**S2-M2-1 — Drift-trued metering receipt (mechanical form).** As S2-A3:
close block = (session id, close-snapshot costUsd, tokens in/out/
reasoning/cache); fold row = (db-at-fold costUsd, delta, cause-or-UNTRUED);
one batched shell emits wc/sha/DB-meter (reps charge line 130 pattern
retained). Quality protection: billing-truth integrity (measured drift
table S2-A3). Zero added read cost (one DB query at fold).

**S2-M2-2 — Retain M2-E1's 56MB whole-read ban with corrected figures
(mechanical form).** MUST-READ/MAY-READ/FORBIDDEN-READ as TA3 writes it;
>1MB = header + row-count + cited rows; vp1-assessed-panel (measured
58,373,260 B, 457,565 rows, 5,133 pins × 28 years) never whole-read.
Quality protection: L3 PELM needs precinct grain, not 457,565 rows;
measured extrapolation of a whole-read at observed seat rates (THY
$0.0079 per ~0.66M tokens ≈ $0.012/M; TMM $0.077 per ~3.5M ≈ $0.022/M;
14.6M-token file) ≈ $0.17–$0.32 — 2–3× TA3's "$0.05–$0.10", so the ban is
under-argued, not over-argued.

**S2-M2-3 — Cap-and-budget distinction for the uncertainty sweep
(mechanical form).** M2-E3's "points ≤ 200, samples ≤ 200" written as a
SEAT BUDGET (CLI defaults), with the measured engine hard caps
(MAX_POINTS 200,000 / MAX_SAMPLES 100,000) named so no seat argues the
engine enforces 200; seed pinned in run record (measured seed default 0);
determinism ≤ 2 builds + P9(c) canonicalization pinned on the portable
bundle sha256 (measured: extended_export.py:96 computes exactly the
canonical hash). Quality protection: byte-identical falsifier becomes
mechanical (hash equality on bundle sha), and re-sweep cost stays bounded
(no p-hacking the ambiguity set).

**S2-M2-4 — Checkpoint gates (M2-E4) + axiomize call log (M2-E5)
adopted unchanged.** Measured confirmations: no checkpoint line exists in
the synthesis charge (whole-file); --approve-heavy exists and is honored
in estimate_compute paths; consumption guard is policy-surface-only
(measured list). Quality protection: 150-turn burn converted to a
75-turn/120-turn diagnostic; heavy runs bounded to 2.

---

## 4. OWN FINDINGS — M3 IMPROVEMENTS

Blocking set carried to fold (pairwise position):
- TA3's: P1 (S1-A1), P2 (S1-A3), P4 (S1-A5), P5 (S1-A6, rows amended by
  S2-A1/S2-A5), P6 (S1-A7), P9 (S1-A10, inventory corrected per S2-A2),
  P10 (S1-A11) — all adopted.
- This seat's additions: **S2-A1 (P5×P7 collision) and S2-A2 (P9-A
  inventory unit) are blocking on the PATCH SET** — i.e. the charge may
  not re-pin and dispatch until P5 row 3 + P7 and P9-A are corrected as
  above. They do not add new charge-level blocking findings beyond TA3's;
  they falsify two of his patch texts as drafted.

Advisory set carried: TA3's P3, P7 (amended), P8, P11a, P11b, P2-recital;
this seat's S2-A3/A4/A5/A6/A7.

**S2-A6 [ADVISORY] — M2 numeric corrections (consolidated).** (i)
440× → measured 460.7× (58,373,260/126,705); (ii) "5,133×28-year rows"
→ 457,565 rows over a 5,133×28 grid (TA3's two factors reproduce
individually); (iii) 56MB read cost $0.05–$0.10 → $0.17–$0.32 at measured
seat rates; (iv) M2-E3 "≤200" is a budget, engine hard caps are 200,000/
100,000. No proposal text changes beyond the figures.

Missing-acceptance-item check (QA M3 examples): unit-audit review ✓ (P6),
export validation ✓ (P5 row 7, amended S2-A5), TVR re-derivation bounds ✓
(P1 both-direction check). Added: uncertainty-sweep reachability check
(S2-A1 falsifier: `--action uncertainty` must return PASS, not
TOOL_ROUTE_REQUIRED, on the delivered IR family set).

Role-cap calibration: TSY 150 / TVR 80 / TNJ 60 retained (TA3 P11
calibration concur). Measured basis: prior review seats 0.0067–0.0690
(DB-confirmed) and ≤35 turns for review-class work; TVR's re-run load is
feasible inside 80 turns iff M2-E1's estate ban holds and the build is
one batched python invocation (CHARTER rule 6 mechanical form).

Stance/policy-object bar: "weights in → allocations out" is enforceable
only with P10's closed 5-component instrument vector + output-schema
closure — without it the bar is decorative (TA3 S1-A11 concur; P10's
vector also closes the "non-uniqueness of weights" risk TA3 names in §3).

---

## 5. METERING

Metering block (opencode DB, MEASURED — never estimated; close-authoring
snapshot at final-write; the file cannot contain its own final hash —
final-file sha recorded in ledger.md):
- Session: ses_ddbbb6f58ffePlsDrVTUc2OEiA (SEAT-TE3-or; DB lookup at
  close).
- Lane/billing (verbatim, also preamble): this seat runs on the opencode
  lane via OpenRouter, model xiaomi/mimo-v2.6-pro (principal-named for
  these seats, live-resolved 2026-11-28; the DB model field is the
  billing truth). Not commandcode/GOAT, not Nous, not Xiaomi local CLI.
- usage.costUsd: 0.1411325466 MEASURED (opencode DB session.cost,
  close-authoring snapshot; tokens in 234,633 / out 7,474 / reasoning
  29,859 / cache_read 1,829,856 / cache_write 0; DB model
  xiaomi/mimo-v2.6-pro / provider openrouter). Estimated = FAIL per
  charge. Cap 80 (prompt-level; opencode lane exposes no cmd T1 counter —
  declared, not fabricated). Per S2-A3, the fold row should record
  db-at-fold costUsd + delta (this session is live-extended by the close
  itself; drift expected and to be trued at fold).
- Zero fetches (NO-FETCH absolute; axiomize CLI `capabilities` / `--help`
  surface reads are local subprocess, permitted; no heavy action invoked,
  no --approve-heavy used).
- Parent artifacts byte-unchanged (re-sha at close: QA charge
  ee9fc27f373574f9a6795ad77a9fe048164c50adb2419776d015b21254747b64,
  synthesis f020bbcdf6a4bc632d09723ff601eca2991cfe35d00f23944109d40bd379aeae,
  FOLD-DEANON c15ddd2f452ae49a1b46d0c9064eb494bcaae903b58b7fe282d4f08533837f16,
  four seats 9709fa3e…/4fb82ab7…/4eb10322…/af81f8da…, four dossiers
  a5d8cec0…/f0f58b45…/ea1a0e33…/5661f059…, CHARTER
  84c8c4fb7c40ab97c31591e7a090c78029eccee32e1bc4ea27c28cc7799a0b60,
  KNOWLEDGE-MAP
  03c9dee34ac29fca33c57db32146fbb9b89fbff1acafbcafccb633c55a53b928,
  verdict-TA3
  ecffeabeb7062792db619c318c07d3bf58afa918d661ca7c5dbcf0348498b3b9 —
  all MATCH prior pins/rows).
- Deliverable: target-sheet/model/reviews/verdict-TE3.md.

## 6. CLOSE

Header verdict restated: **CONCUR-WITH-CORRECTIONS on TA3's
SOUND-WITH-AMENDMENTS for CHARGE-TGT-MODEL-SYNTHESIS-v1.** TA3's blocking
set (S1-A1, S1-A3, S1-A5, S1-A6, S1-A7, S1-A10, S1-A11) and advisory set
adopted after independent re-measurement; M2-E1..E7 adopted. Fold must
add blocking-on-patch-set items S2-A1 (P5×P7 uncertainty-family
collision) and S2-A2 (P9-A inventory unit: 56 marks, not 22 lines), and
carry advisories S2-A3 (metering drift rule, with the measured 4-session
drift table), S2-A4 (dangling-ID hygiene in TA3's verdict), S2-A5 (export
route measured reachable — P5 row 7 replacement text), S2-A6 (M2 figure
corrections), S2-A7 (`propagate` naming). Amendments apply on PRINCIPAL
RATIFICATION ONLY (QA §FOLD); charge re-pins; dispatch prompts written
with fresh pins. Disk adjudication note: where TA3 and this file cite
conflicting figures, the measured figure in §1.1/§1.3 governs (DB =
billing truth for cost; wc/grep -o = truth for counts; installed CLI
surface = truth for capability).

DONE-TE3