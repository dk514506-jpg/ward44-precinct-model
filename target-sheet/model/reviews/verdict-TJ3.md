# VERDICT-TJ3 — independent-blind judge pass, model-synthesis charge QA

Seat: TJ3 (judge, independent-blind). Lane: opencode via OpenRouter,
model meta/muse-spark-1.3-contributor (live-resolved 2026-11-28).
Charge under review: CHARGE-TGT-MODEL-SYNTHESIS-v1.md (sha16 pin
f020bbcdf6a4bc63 — VERIFIED FIRST ACTION, full-sha match, Gate A PASS).
QA-panel charge: CHARGE-TGT-MODEL-QA-PANEL-v1.md (sha16 pin
ee9fc27f373574f9 — VERIFIED FIRST ACTION, full-sha match).
Subjects read: synthesis charge (full), FOLD-DEANON.md (full),
KNOWLEDGE-MAP-2026-11-28.md Layers A–B (in-scope portion),
CHARGE-TGT-REPRESENTATIONS-PANEL-v1.md §DATA BINDING (B4 list),
CHARTER.md (full), axiomize local CLI capabilities + live probes
(model_ir ParameterSpec/VariableSpec/EquationSpec source, validate
action, propagate signature, pip version 1.15.0).
NOT read (blindness held): no TA3/TE3 verdict file exists in
target-sheet/model/reviews/ (directory EMPTY at time of writing —
verified by ls); the verdict-TA3.md / verdict-TE3.md files under
attribution/reviews/ belong to a different panel and were NOT opened.
NO-FETCH held: zero network events; axiomize used only as local
subprocess/venv import.

Verdict vocabulary: SOUND / SOUND-WITH-AMENDMENTS / NOT-DISPATCHABLE.
Finding labels: Jn-Bn = blocking, Jn-An = advisory.

================================================================
SECTION 1 — OWN INDEPENDENT M1/M2/M3 PASS (no other body's verdict
consulted; blindness auditable: this section drafted while
target-sheet/model/reviews/ contained zero verdict files)
================================================================

## M1 — CHARGE QUALITY

### M1a. Layer-composition soundness
The four-layer spine (L1 cascade+submodular spine, L2 robust recourse,
L3 estimand graph, L4 priced critique) is ratified by FOLD-DEANON and
faithfully restated. Three composition hazards are real and only
partly pinned:

J1-B1 (blocking): L2→L4→L2 circularity is unguarded. L2's CVaR margin
objective consumes L4's λ-durability / intermediation caps, while L4's
durability terms are estimated from capacity-commitment outcomes.
Nothing in the charge states the dependency direction. AMENDMENT S1:
one DAG-order rule — λ-durability, intermediation caps, and coverage
thresholds are principal-supplied INSTRUMENTS ONLY, never fitted from
L1/L2 outputs; the layer map must draw the DAG L4-params → L2-objective
with no back-edge. Falsifier: any fitted λ (fit:true on a durability
parameter) = NOT DISPATCHABLE as built.

J2-B2 (blocking): capacity double-count between L1 and L2. L1's
submodular institution-capacity allocation and L2's commit-before-
information program draw on the SAME org-capacity pool (41 orgs,
tables/w44_institutions.csv), yet no conservation equation is named.
AMENDMENT S2: layer map must contain one capacity-conservation
constraint (committed + allocated ≤ measured/prior capacity per org);
TVR re-derivation must check it. Falsifier: IR with no per-org
capacity constraint = fail.

J3-B3 (blocking): the priors problem is admitted (Defect Ledger items
3, 5) but acceptance lets it pass too cheaply. Edges/capacities are
declared priors and the charge demands only "declared distributions".
AMENDMENT S3: honest-propagation rule — every prior parameter carries
a spread that WIDENS the reported uncertainty interval (never a
point prior with zero spread), and the sensitivity surface must
include at least one prior-spread sweep vector. Falsifier: any
zero-spread prior on an unmeasured quantity.

### M1b. Axiomize-discipline completeness — FOUR SUBSTRATE MISMATCHES
Verified live against ~/tools/axiomize-venv (pip 1.15.0). These are
the judge's highest-value catches; each is blocking because the build
seat will otherwise write un-runnable invocations:

J4-B4 (blocking): WRONG COMMAND LINE. The charge orders "`axiomize
model validate`". The installed CLI has NO `model validate`
positional form; the real invocation is `axiomize model --action
validate --input-json FILE` (verified: --help lists --action
{plan,validate,simulate,…}; bare `model validate` errors as missing
argument). AMENDMENT S4: replace every "`axiomize model validate`"
with the --action form, and require TSY's build_model.py to shell
that exact form. Falsifier: any close citing the bare form.

J5-B5 (blocking): CORRELATED PROPAGATION DOES NOT EXIST on this
substrate. Charge §4 promises "correlated propagation where a fit
covariance exists". The library entry point
`axiomize.uncertainty.propagate(func, params, n, seed)` draws
INDEPENDENT normals from per-parameter [value, stderr] pairs in
sorted name order (source read live); there is no covariance
argument, and the capabilities map exposes no correlated sampler
(uncertainty_separation lists only aleatoric/epistemic/numerical/
structural components). AMENDMENT S5: strike the correlated-
propagation promise; substitute independent-propagation + declared
limitation, OR require manual Cholesky decorrelation in
build_model.py feeding decorrelated params. Falsifier: a close
claiming correlated propagation without a decorrelation artifact.

J6-B6 (blocking): NO `require_units=True` POSTURE EXISTS. Charge §3
invokes "`require_units=True` posture". ParameterSpec/VariableSpec
source shows `unit: str = "dimensionless"` DEFAULT — symbols silently
default to dimensionless; no fail-closed flag by that name exists in
model_ir. The fail-closed behavior that DOES exist is the
dimensional engine (my probe4 returned status FAIL with per-check
detail; unknown units raise DimensionalMismatch — verified live).
AMENDMENT S6: replace the posture slogan with a mechanical unit-audit
rule: TSY must emit a unit-declaration audit listing EVERY symbol
still defaulting to dimensionless with a stated reason, AND pre-probe
every non-SI unit against the engine's vocabulary (my probe:
'person_hour' REJECTED as unknown unit; 'hour' accepted — the
vocabulary is restricted and must be probed before the build, not
discovered during it). Falsifier: any unitless/unsourced parameter
(this already exists as an acceptance falsifier — keep it) PLUS any
unprobed custom unit string.

J7-A1 (advisory): VERSION SPLIT. Charge pins "v1.15.0"; pip reports
1.15.0 but the CLI capabilities endpoint self-reports
axiomize_version 1.2.7. One of the two is stale. AMENDMENT (advisory):
pin the pip version as behavior-authoritative, record the capability-
map value as advisory-stale, and require the run record to carry both
strings. No dispatch block — but TVR must re-run with the same pip
version, named explicitly.

Otherwise the discipline list is complete and well-formed:
schema_version 1.0 confirmed in source (CURRENT_SCHEMA_VERSION),
all 14 families present (incl. optimization/network/bayesian needed
by L1/L2/L3), portable-bundle-v1 confirmed in export natives,
provenance (tool versions/seed/data-hash/assumptions/solver)
confirmed, approval-gated repeated runs confirmed
(numerical_verification + experiment_design requires_approval).
The tolerance-refinement study (§8, "approval-gated heavy runs
excluded, bounded runtime") is correctly scoped given
approval_gated_repeated_runs=true.

### M1c. Acceptance-falsifier strength
Strong items: byte-identical rebuild with sha-drift falsifier
(falsifiable, seed-pinned via propagate's seed param + run record);
NO ranked-list stance falsifier; point-output falsifier. Gaps:

J8-B7 (blocking): TWO DISCIPLINE ITEMS HAVE NO ACCEPTANCE TWIN.
Discipline §3's unit-declaration audit and §7's portable export PASS
have no acceptance bullets. AMENDMENT S7: add (a) unit-audit review
— falsifier: any dimensionless-default symbol missing from the audit
with a stated reason; (b) export validation — falsifier: any export
format with status != PASS.

J9-B8 (blocking): TVR RE-DERIVATION IS UNBOUNDED. "Re-derive layer
map", "recompute sensitivity at 3 pinned instrument vectors",
"verify determinism" — but no match tolerance, and nobody pins the
vectors. TSY choosing its own 3 easy vectors + an eyeball comparison
passes as written. AMENDMENT S8: the THREE VECTORS ARE PINNED BY THE
ORCHESTRATOR AT DISPATCH (not by TSY), and TVR's close must state
per-vector numeric agreement within a stated tolerance (exact match
for deterministic rebuild sha; tolerance-band for MC intervals with
the same seed). Falsifier: unpinned vectors or tolerance-free
"matches" claim.

### M1d. Role-split soundness (TSY 150 / TVR 80 / TNJ 60)
J10-A2 (advisory): calibration is PLAUSIBLE but TVR-80 is the pinch
point. TVR must independently re-derive the map, re-run validation +
build, check every TESTABLE mapping (22 TESTABLE marks across the
four layer files: 6+4+7+5 by grep count), recompute 3 vectors, verify
determinism + R-B3. Against the shared source corpus that is a full
second build audit in 80 turns — feasible ONLY with the M2 read-
scoping below enforced. No cap change proposed; the caps stand
CONDITIONAL on S9 scoping. TNJ-60 for a verdict-only read is ample.
TSY-150 for a 4-layer IR + build pipeline + two reports is adequate
provided the checkpoint gate (S11) holds.

### M1e. Policy-object boundary — enforceable, WITH ONE DEFINITION
J11-B9 (blocking): "weights in → allocations out; no ranked list" is
the right bar and the stance falsifier ("any ranking output") is
real, but as written an allocation vector per precinct SORTED
descending is indistinguishable from a ranked target list.
AMENDMENT S9: mechanical boundary — (i) the IR must contain NO
sort/rank/order operator (TVR greps model-ir.json for rank/sort keys
and attests absence); (ii) no deliverable may contain an ordered
target-priority list; allocation tables are keyed by precinct_id in
-canonical key order-, never sorted by weight. Allocation = resource
quantities per unit; ranking = ordered priority list. Falsifier as
written, plus the operator grep. With S9, the bar is enforceable;
without it, inspection cannot tell compliance from violation.

M1 SUMMARY: SOUND-WITH-AMENDMENTS. Nine blocking amendments
(S1–S9 as numbered: DAG-order, conservation, prior-spread, command
line, propagation, unit-audit, export+unit acceptance twins,
pinned-vectors-with-tolerance, rank-operator boundary). No
architectural unfixable flaw; every block is a pin, not a redesign.

## M2 — TOKEN & COST EFFICIENCY (mechanically enforceable only)

J12-B10 (blocking): READ SCOPING needs a must/may list with a
per-draw cost line. The charge names a 6-item source of record over a
17-candidate corpus plus estate tables, and permits non-selected-
candidate draws "where they fill a structural hole, declared per
draw" — good bones, no teeth. AMENDMENT S10: MUST = the four
selected layer files + FOLD-DEANON.md + CHARTER.md + KNOWLEDGE-MAP
Layers A–B + the §DATA BINDING path list (cite paths, and for >1MB
CSVs headers + row-counts + cited rows only — inherited verbatim, do
not re-read); MAY = the remaining 13 candidates ONLY on a skeleton-
declared draw with a one-line structural-hole justification logged
in the run record. Falsifier: any MAY-list file content cited
without a prior skeleton declaration. Quality protection named:
prevents 13-file context flood while keeping the declared-hole path
open; the per-draw log makes cost auditable.

J13-B11 (blocking): OUTPUT CAPS are missing on build artifacts while
the reps panel precedent (per-field word caps, 4,500-word file cap)
shows caps are the working discipline. AMENDMENT S11: cap the
builder's prose deliverables (model-spec.md, sensitivity-report.md,
uncertainty-report.md, verify-TVR.md, verdict-TNJ.md) with the same
word-cap regime, and cap model-ir.json by symbol budget (MAX_MODEL_*
constants exist in source — cite them); over-cap = gate FAIL.
Checkpoint gate at TSY-75: skeleton + layer map + unit vocabulary
probe posted BEFORE heavy compute (sensitivity MC n≤MAX_SAMPLES,
tolerance study). Quality protection: caps bound the heavy seat's
dominant cost (output tokens) without touching model content.

J14-A3 (advisory): BATCHED MEASUREMENT + DETERMINISM RE-RUN BOUND.
Require the reps-panel precedent: ONE batched shell emitting
wc/sha/DB-metered costUsd per seat; estimated cost = FAIL (already in
acceptance — keep). Determinism cost is bounded by construction:
TVR's rebuild IS the determinism check (same seed, same pip version,
same ~/miniconda/bin/python — verified present); NO third run. No
amendment text needed beyond S11's checkpoint; recorded here as
concurred-and-bounded.

J15-A4 (advisory): AXIOMIZE-CLI gate lines. NO-FETCH is absolute and
needs no addition, but the --approve-heavy surface does: capabilities
confirm approval_gated_repeated_runs and experiment_design
requires_approval. AMENDMENT (advisory): skeleton must declare
approve-heavy intent (which actions, what bound, e.g. MC n) BEFORE
first heavy invocation; TVR re-runs deterministic actions only.
Quality protection: prevents open-ended numerical_refinement /
surrogate-training spend inside a 150-turn cap.

M2 SUMMARY: SOUND-WITH-AMENDMENTS (S10, S11 blocking; rest advisory).

## M3 — IMPROVEMENTS REGISTER (concrete amendments, labeled)

BLOCKING (fold must adopt before dispatch):
- S1 (J1): DAG-order rule, λ instrument-only. [compositional
  circularity L2→L4→L2]
- S2 (J2): per-org capacity-conservation constraint. [double-count
  L1 vs L2]
- S3 (J3): prior-spread-widens-intervals + prior-spread sweep vector.
  [priors propagate honestly]
- S4 (J4): exact CLI form `axiomize model --action validate
  --input-json FILE`. [unrunnable command line]
- S5 (J5): strike correlated propagation; independent + declared
  limitation or manual Cholesky. [unimplementable promise]
- S6 (J6): unit-audit + pre-probe unit vocabulary ('person_hour'
  rejected live). [slogan posture → mechanical rule]
- S7 (J8): acceptance twins for unit-audit and export PASS.
  [missing acceptance items]
- S8 (J9): orchestrator-pinned 3 vectors + stated tolerances.
  [TVR re-derivation bounds]
- S9 (J11): rank/sort-operator grep + canonical-key-order rule.
  [policy boundary enforceable]
- S10/S11 (J12/J13): must/may read scoping with per-draw log;
  prose word caps + symbol budget + TSY-75 checkpoint.

ADVISORY (fold may adopt; dispatch safe without):
- A1 (J7): dual-version record (pip authoritative).
- A2 (J10): caps stand conditional on S10 scoping.
- A3/A4 (J14/J15): determinism-run bounding; approve-heavy
  declaration.

UNSTATED RISKS reviewed and dispositioned: compositional circularity
→ S1; double-counting → S2; priors problem → S3; TVR independence
(shared corpus — procedural independence via independent re-
derivation + pinned vectors is SUFFICIENT, no seat rotation needed);
ecological inference (R1 2,277 class — already carried per-cell in
Defect Ledger + THY PELM, no new amendment); 2026 provisionality
(Defect Ledger item 4 covers; sensitivity should include one
provisional-figure perturbation — folded into S3's sweep logic,
advisory); faction strawman residuals (accepted-with-residuals,
covered); volunteer-cost estimates (Defect Ledger item 5, λ-priced —
covered by S1/S3).

OVERALL SECTION-1 VERDICT: SOUND-WITH-AMENDMENTS — the charge is
architecturally faithful to FOLD-DEANON, the policy-object boundary
is enforceable once S9 defines it mechanically, and the acceptance
falsifiers are real once S7/S8 complete them. Nothing load-bearing is
left to assumption except the four substrate mismatches (S4–S6 + A1),
which are the precise reason for a judge pass: the builder would
have discovered them at build time at full cap cost.

================================================================
SECTION 2 — META-VERDICT (written ONLY after Section 1 completed;
reading order auditable: Section 1 drafted against an EMPTY
target-sheet/model/reviews/ directory — verified by ls showing zero
files before this file's write; TA3's verdict-TA3.md landed in that
directory at 16:26 DURING this seat's close batch, i.e. AFTER
Section 1 was fully drafted and written at 16:2x; TA3 was read only
now, for this section, per the brief's (1)-then-(2) order. TE3's
verdict-TE3.md absent at TJ3 close.)
================================================================

TA3 status: READ for Section 2 ONLY (verdict-TA3.md, 629 lines,
header verdict SOUND-WITH-AMENDMENTS). TE3 status: ABSENT at TJ3
close (no verdict-TE3.md in target-sheet/model/reviews/; TE3 seat
row ses_ddbbb6f58ffePlsDrVTUc2OEiA exists in DB but its file had
not landed — nothing to compare, recorded, not treated as
agreement).

Convergence/divergence (item-by-item, TJ3 §1 vs TA3):

1. HEADER VERDICT: CONCUR. Both SOUND-WITH-AMENDMENTS; both judge
   the four-layer ratification defensible and the charge unfixable-
   free but not dispatchable as written.
2. Circularity L2→L4→L2: CONCUR (TJ3 S1 / TA3 S1-A3+P2). TA3's DAG
   formulation (L3→L2→L1→L4, frozen-during-fit) is STRICTER and
   better — FOLD SHOULD ADOPT TA3's P2 topological-sort falsifier
   over my S1 wording. Dissent on nothing.
3. Capacity double-count: CONCUR (TJ3 S2 / TA3 S1-A5+P4). TA3 adds
   the unit-typing mechanism (r→hours via walk-cost) my S2 left to
   the builder — adopt TA3's P4 text.
4. Priors/honest propagation: CONCUR (TJ3 S3 / TA3 S1-A9+P8).
   TA3's widen-narrow test on E/r (±1 footprint) is the stronger
   falsifier — adopt P8 over my S3 sweep wording; keep my
   zero-spread-prior ban as a companion line.
5. CLI command form: CONCUR (TJ3 S4 / TA3 S1-A6(a)+P5-row-1). Same
   finding, same fix (`--action validate` + `--input-json`). No
   conflict.
6. Correlated propagation: CONCUR (TJ3 S5 / TA3 S1-A6(b)). Both read
   the same source (no covariance argument) and prescribe the same
   remedy (strike promise / hand-roll with TVR re-sweep). No
   conflict.
7. Units/dimensionless-default: CONCUR (TJ3 S6 / TA3 S1-A7+P6). Both
   cite ParameterSpec/VariableSpec defaults; TA3's grep-count rule
   (audit rows = symbol count) operationalizes my S6 — adopt P6.
8. Version split (pip 1.15.0 vs capabilities 1.2.7): CONCUR with
   refinement (TJ3 A1 / TA3 S1-A6(e)+S2-A4). TA3 additionally flags
   the v1.13.0 run-record pattern mismatch — FOLD SHOULD ADD that to
   the amendment (my A1 under-captured it). Dissent on nothing.
9. Missing acceptance twins: CONCUR (TJ3 S7 / TA3 acceptance-items
   list + P6/P5-row-7). Adopt TA3's export TOOL_UNAVAILABLE-
   declared-gap clause — it covers a case my S7 missed.
10. TVR bounds/pinned vectors: CONCUR (TJ3 S8 / TA3 S1-A10(b)(c)+
    P9). TA3's vector-diversity rule (λ sweep, κ toggle, plank
    rotation) and canonicalization pin (sort_keys + fixed repr +
    seed) are strictly more complete — adopt P9 over my S8 text.
11. Policy boundary/rank detector: CONCUR (TJ3 S9 / TA3 S1-A11+P10).
    TA3's closure (5-component instrument vector + output schema +
    rank/order/sort/argmax falsifier) subsumes my S9 — adopt P10,
    keep my canonical-key-order sentence as an addition.
12. Read scoping/output caps/checkpoints/heavy-gate: CONCUR (TJ3
    S10/S11/A3/A4 / TA3 M2-E1..E7+P12/P13). TA3's E-series is more
    granular (56MB whole-file ban, per-file word caps, turn-75/120
    checkpoints, ≤2 heavy calls, stale-pin gate). Adopt TA3's
    P12/P13 numbers wholesale; my S10/S11/A4 are satisfied by them.
13. TA3-ONLY findings with no TJ3 counterpart — DISPOSITION:
    (a) S1-A1 8-object register (P1): TA3's strongest catch; my §1
    worked at 4-layer granularity and MISSED the 8-object smuggling
    (I counted TESTABLE marks, not formal objects). CONCUR-AND-
    ADOPT — P1 is the lead blocking amendment; fold priority #1.
    (b) S1-A4 joint gap register (P3, advisory): CONCUR, adopt.
    (c) S1-A8 family election (P7, advisory): CONCUR — my §1 noted
    families exist but did NOT confront the no-composite-type gap;
    TA3's single-optimization election is the needed pin; UPGRADE to
    fold-blocking consideration (a mid-build hybrid/approval stall
    burns the whole 150 cap — advisory understates it; fold decides).
    (d) S1-A12 TVR taint sequencing (P11a): CONCUR — my §1 judged
    procedural independence sufficient but gave no mechanism;
    P11a's before-opening-TSY receipt IS that mechanism; adopt.
    (e) S1-A13 status-class line (P11b): CONCUR, adopt.
    (f) Closed 5-component instrument vector (P10): CONCUR — my §1
    flagged the vector only inside S8; TA3's closure is load-bearing
    for the sensitivity deliverable; adopt as blocking.
    (g) Frozen 22-TESTABLE inventory (P9-A): CONCUR — my §1 cited 22
    marks without freezing the list; freezing is the falsifiable
    form; adopt.
14. TJ3-ONLY finding with no TA3 counterpart: my live unit-
    vocabulary probe ('person_hour' REJECTED, 'hour' accepted —
    J6/S6). TA3's P6 audit counts symbols but does not pre-probe
    vocabulary. FOLD SHOULD ADD one line to P6: TSY pre-probes every
    non-SI unit string against the dimensional engine BEFORE the
    build. No conflict — pure addition.
15. TVR independence (shared corpus): NARROW DISSENT-OF-EMPHASIS,
    not substance. My §1 held procedural independence sufficient;
    TA3 (S1-A12) holds it insufficient without the taint channel. I
    accept TA3's mechanism (P11a) and withdraw the "no rotation
    needed" phrasing to the extent it implied no mechanism needed —
    the mechanism IS needed; rotation is not. Converged outcome.

No figure conflict exists (metering/costs are per-seat DB facts, not
shared figures; both seats report zero fetches, write-first, local
CLI only — concurred). Nothing in TA3 contradicts a TJ3 substrate
probe; where both probed the same substrate fact they agree
(command form, propagation, dimensionless default, version split).
Direction to fold: adopt TA3's P1–P13 patch texts as the amendment
base (they are patch-ready with verbatim replacements; mine are
rule-statements), ADD my single vocabulary pre-probe line to P6 and
my zero-spread-prior ban to P8, and treat TA3-P7 (family election)
as blocking-candidate, not pure advisory. TE3's verdict, when it
lands, must be folded as a third column; this meta-verdict's
convergence table covers TA3 only and must not be read as
two-body consensus.

Blindness attestation: Section 1 contains zero TA3/TE3 content —
drafted while target-sheet/model/reviews/ was EMPTY (verified by ls
before this file's write; TA3's file timestamp 16:26 postdates my
Section-1 composition; TA3 was first opened AFTER my file write,
for this section only; TE3 never opened — absent). Falsifier
(any TA3/TE3 content in own pass): CLEAR.

--- CLOSE (metering + billing, measured not estimated) ---
Lane/billing (verbatim, per brief): this seat runs on the opencode
lane via OpenRouter, model meta/muse-spark-1.3-contributor
(live-resolved 2026-11-28). Not commandcode/GOAT, not Nous, not
Xiaomi local CLI.
NO-FETCH held: zero fetch/search events this seat (local reads +
local axiomize CLI/import only).
Gate pins re-affirmed at close: QA-panel charge sha16
ee9fc27f373574f9 MATCH; synthesis charge sha16 f020bbcdf6a4bc63
MATCH (full-sha verified Gate A, first action).
Metering (measured from opencode DB — figures appended post-write
via single batched shell; see ledger.md row):
TJ3-METERING: ses_ddbbf36e2ffecxxZpNHuUV9Lec costUsd 0.042892294 (in 351314 / out 14589 / reasoning 14156) — DB-measured at close batch (final re-true; authoritative); gate PASS.
331,834 / out 14,068 / reasoning 14,156) — DB-measured at close batch
(re-trued — cost moves during close batch; final DB figure
authoritative); gate PASS.
SKELETON-MARKER-LAST: TJ3 verdict file complete; marker emitted after
metering per write-first discipline. TJ3-MARKER-COMPLETE
