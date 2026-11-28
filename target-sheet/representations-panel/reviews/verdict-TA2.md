# VERDICT — Seat TA2 (architect-first; QA review of the representations-panel charge)

## PINS — VERIFIED FIRST ACTION

| # | Subject (absolute path) | Measured sha256 (full) | Pinned sha16 | Result |
|---|---|---|---|---|
| QA | `/home/greenknight/ward44-model/target-sheet/CHARGE-TGT-REPS-QA-PANEL-v1.md` | `fc3eb855e1454c06a3083cb6f70dbe8348188dcf1858a8d819a5146ae340cf44` | `fc3eb855e1454c06` | MATCH |
| S1 (under review) | `/home/greenknight/ward44-model/target-sheet/CHARGE-TGT-REPRESENTATIONS-PANEL-v1.md` | `049a16ebac2eedf286ddf5b4a7b8797e8d217bace8d542b3bfd3a37a9445a408` | `049a16ebac2eedf2` | MATCH |
| S2 (dispatch template) | `/home/greenknight/ward44-model/charges/_dispatch/prompt-TGT-reps-or.md` | `043b7353e38f21eb9e562adffffd3bbb2bea03ee884249c7b92e66a65348044c` | recorded at first read | RECORDED — contains stale pin (see S1-A1) |

All three measured BEFORE any review reading. QA pin and under-review pin MATCH;
review proceeds. Template sha recorded above; its internal charge pin does NOT
match the current charge (blocking defect S1-A1).

## LANE / BILLING (verbatim per brief)

This seat runs on the opencode lane via OpenRouter, model meta/muse-ember
(live-resolved 2026-11-28 against the OpenRouter catalog). Not commandcode/GOAT,
not Nous, not Xiaomi local CLI.

## HEADER VERDICT — S1 (CHARGE-TGT-REPRESENTATIONS-PANEL-v1): SOUND-WITH-AMENDMENTS

BLOCKING: S1-A1 (template carries dead pin `3be0466f0281c3ad` — dispatch with
it = universal STOP / NOT-DONE); S1-A2 (charge premises four on-record
representations on KNOWLEDGE-MAP-2026-11-28.md, which names none of them:
`grep -c` = 0); S1-A3 (no per-candidate numeric length caps on 8 schema fields
× ≥4 candidates × 4 seats — unbounded output, unbounded cost). Advisory: rest
below.

## DISK EVIDENCE BASE (measured read-only, this run)

- QA charge: 85 lines, 4,529 bytes; reps charge: 118 lines, 6,747 bytes;
  template: 55 lines, 2,962 bytes.
- KNOWLEDGE-MAP-2026-11-28.md: 175 lines, ~10,018 bytes. Four on-record names
  (`SCALAR-UPGRADED`, `COALITION-GEOMETRY`, `SET-FUNCTION-SEQUENTIAL`,
  `COALITION-DURABILITY`) occur 0 times in it (measured `grep -c` = 0). The only
  disk hits for those strings are the reps charge itself and the template.
- Reps charge git history: pin `3be0466f0281c3ad` hashes the 9bd6cfe version
  (107 lines); amendment 6f2730c added the fifth blind judge TJNE + FOLD PLAN
  (118 lines, pin `049a16ebac2eedf2`) but the template was never re-pinned —
  template lines 6 and 17 still carry `3be0466f0281c3ad`.
- Stage dirs `target-sheet/representations-panel/` and `.../reviews/` do NOT
  exist on disk (created by this seat for its verdict). Deliverable paths in
  the charge/template point at a non-existent directory.
- `tables/w44_precinct_master.csv` EXISTS; estate token files for c1/g1/x1/p1
  etc. exist under `attribution/captures/` + `attribution/analysis/` but the
  charge cites them by bare token (`vp1 panel`, `r1/v1`, `t13`, `n2 axis`) with
  no paths and no shas.
- Ledger metering convention (ground truth, `ledger.md` 563 lines): opencode/
  OpenRouter seats report session `cost` (USD) + tokens in/out from session
  `ses_*`, recorded per seat. This seat's own DB row is reported in the
  metering block below.

## METHOD

Charge text judged against disk READ-ONLY. All three subject shas verified
FIRST ACTION. All cross-references (`KNOWLEDGE-MAP`, `CHARTER.md` data rules,
`ledger.md` metering, `tables/w44_precinct_master.csv`, `git log` for pin
history) re-derived this run. No fetches; no subject edits; no sibling verdict
(TE2/TJ2) read. Amendments are the gate input; principal ratifies. VA5/RVA
conventions: Sx-Ay numbering, blocking/advisory labels. This verdict addresses
the QA charge's M1 (quality), M2 (mechanical token-cost efficiency, every
proposal with mechanical form + named quality protection), and M3 (improvements).
Zero fetches; metering measured at close.

---

## M1 — CHARGE QUALITY (schema completeness, stance consistency, falsifiers, seats, fold)

### S1-A. SCHEMA COMPLETENESS — PASS IN INTENT, ONE GAP (advisory, folded into S1-A2)

- The 8-field per-candidate block (NAME+FORMAL OBJECT / DECISION / DATA
  BINDING / HYPOTHESIS INTERFACE / FALSIFIER / FAILURE MODE / PROVEN LINEAGE /
  AGGREGATION GRAIN) is complete for its purpose: every field maps to the
  principal's reframe. HYPOTHESIS INTERFACE is correctly the load-bearing
  field; FALSIFIER + FAILURE MODE force honesty about kill conditions and
  degradation; PROVEN LINEAGE + SPECULATIVE-LINEAGE + no-invented-citation
  guard the literature. This is the strongest section of the charge.
- GAPS (advisory):
  - (a) No field requires the seat to state which estate gap it accepts
    (CHARTER rule 2 / KM Layer B). DATA BINDING says "gaps declared never
    backfilled" but does not force a per-candidate GAP line naming e.g. tax
    bills (KM B1.1), vacant-land class (KM B1.2), polling places (B1.3),
    2,277 R1-unassigned pins (B1.6). A candidate binding "r1/v1" without
    naming the unassigned gap is Charter-compliant in letter only.
  - (b) One-paragraph COMPARISON is per-SEAT, not per-CANDIDATE. With 4
    candidates and 4 on-record comparators, the charge never forces each new
    candidate to name its nearest on-record rival. The fold (TJNE) is asked
    for "distinctness from the four on-record" but the seat's own comparison
    is structurally free to hand-wave.
  - (c) Aggregation grain is single-valued; nothing stops a candidate
    carrying precinct grain with pin-level claims (ecological defect) without
    ever naming the inference jump. AGGREGATION GRAIN asks for "the declared
    ecological defect carried at that grain" — good — but no falsifier ties
    decision claims back to grain.

### S1-B. STANCE CONSISTENCY — PASS (strongest part of the charge)

- Stance §1 hypothesis-TESTING basis (never latent-support assumption), §2
  plank-to-bloc PREMATURE/out-of-scope, §3 five problematizations as ACCEPTED
  premises with INVALID-if-silently-reinstated, §4 electorate/unit/plank-
  equal-weight — internally consistent and consistent with KM Layers A–B
  (estate exists at pin/precinct/tract grains; gaps B1 are real).
- One internal tension, advisory (S1-A4): STANCE §4 "the five planks are equal
  weight" sits beside SEAT TASK field "THE DECISION IT ANSWERS (what
  allocation the representation serves)" — allocation reasoning naturally
  reintroduces weighting. The charge never says whether candidates may
  produce plank-prioritization hypotheses (allowed, as hypotheses) vs
  plank-rankings (barred by NON-GOALS "No target ranking is produced").
  A seat can violate NON-GOALS while appearing to comply by framing a
  ranking as a "hypothesis interface". Needs one sentence.
- Five problematizations: correctly framed as premises, not debatable claims.
  But the charge never gives the seat the text of the five; they live only in
  the principal's reframe (KM does not enumerate them either — see M1-E).
  A seat cannot test a premise it cannot read verbatim.

### S1-C. ACCEPTANCE FALSIFIABILITY — PASS IN INTENT, NOT OPERATIONAL (advisory)

- Six falsifiers, each named, each with a FALSIFIER clause. Better than the
  one-clause PA5-era form. But:
  - "Every candidate block carries all 8 schema fields. FALSIFIER: any
    missing field" — verifiable, good.
  - "No candidate asserts material-interest → support as assumption.
    FALSIFIER: any such assertion outside a hypothesis-interface field marked
    TESTABLE" — strong, but "marked TESTABLE" is the seat's own mark; there is
    no machine check that the mark exists. Judge seat TJNE can catch it; the
    acceptance line itself cannot auto-verify. Acceptable for prose, but the
    charge should say the verifier is TJNE/orchestrator, not the seat.
  - "Lineage named; invented citations fail" — again human-judged, not
    machine-checked (and cannot be without a citation corpus — which NO-FETCH
    forbids). OK, but then "Lineage named per candidate; invented citations
    fail. FALSIFIER…" overclaims falsifiability: the falsifier is a judgment,
    not a count.
  - "≥3 formal-object classes across the set" — "class" is undefined beyond
    the parenthetical (index, set, process, graph, distribution, policy,
    mechanism). Two seats will classify differently; TJNE's verdict is the
    arbiter, unnamed in the acceptance section.
  - "No runtime rule for class membership" = advisory S1-A5.

### S1-D. SEAT ASSIGNMENTS — PASS WITH ONE STRUCTURAL RISK (advisory)

- Lens pairing (TDS decision-theoretic, THY statistical-identification, TMM
  network-organizational, TMU political-theoretic) is a sensible diversity
  mechanism on top of the formal-object-class constraint. "Orchestrator
  proposal, principal may re-pair or un-pair" is honest.
- STRUCTURAL RISK (advisory, S1-A6): all four seats receive the SAME brief +
  SAME KNOWLEDGE-MAP read, so "independent-blind" + "different models" is
  weaker than independence. Cross-seat convergence from the shared brief is
  the known failure mode of "independent" panels; the charge's only counter
  is the diversity constraint (≥3 classes), which constrains output shape,
  not premises. The fold plan's "flags convergence/divergence per class"
  acknowledges it but treats it as a reporting step, not a gate. No charge
  language forbids a seat from copying another seat's class choice — it
  cannot forbid it without un-blinding. The honest mitigation is a pre-
  declared class-ownership rule (see M3 S1-A6).
- Assignment of models is "resolved LIVE at dispatch" for three of four;
  TMU (meta muse ember) is named fixed. If dispatch happens later, "live-
  resolved" is unverifiable against this charge's pins — the dispatch log
  must carry the resolved ids + date. Minor.

### S1-E. FOLD-CONTEXT DEFECT — BLOCKING (S1-A2)

- The charge and template both premise that KNOWLEDGE-MAP-2026-11-28.md
  contains "the four already on record" representations. It does not: the
  four names occur 0 times in the 175-line memo (measured). A seat following
  the instruction to read the map "before writing" will find Layer A (estate),
  Layer B (gaps), Layer C (Furox), Layer D (tool mapping), Layer E (open
  decisions) — and no representation inventory. The comparison obligation is
  therefore unexecutable as written: seats must compare against names they
  cannot look up. This is a blocking premise defect (PA5 S5-class: the anchor
  does not exist where cited), not a polish issue — S1-A2 must materialize
  the four one-paragraph dossiers (or a pointer to a file that contains them)
  before dispatch.
- Related: template's "Layers A–D" cite is imprecise; KM has Layers A–E
  (E = open decisions for the principal). Advisory, folded into S1-A2.

### S1-F. FOLD PLAN + AUTHOR-BLIND PROTOCOL — PASS WITH TWO HOLES (advisory + one blocking-adjacent)

- TJNE anonymization (cand-A..D, randomized order, no provenance) is the right
  protocol; judge pedigree (TJ2 is the QA panel's judge, not TJNE) is clean.
  Re-attachment after verdict + principal-gated selection is sound.
- HOLE 1 (advisory, S1-A7): "anonymization order" is "randomized" with no
  randomization record (who randomized, with what seed, is it logged?).
  Without a logged permutation, re-attachment is unauditable and a later
  dispute ("my candidate was ranked 3rd") cannot be adjudicated. One-line
  protocol fix.
- HOLE 2 (blocking-adjacent, folded into S1-A3): TJNE "sees the four on-
  record representations" (for distinctness judging) — but from WHAT file?
  Same S1-A2 defect: no on-disk source for the four exists, so TJNE would
  judge distinctness against names it cannot read, or against the charge's
  parenthetical. Must be fixed by the same amendment as S1-A2 (fold TJNE's
  brief into the amendment set explicitly).
- HOLE 3 (advisory): TJNE verdict criteria ("schema compliance, stance
  compliance, hypothesis-interface strength, distinctness, ranked selection")
  are not numbered to the 8 fields + acceptance lines. A judge given prose
  criteria will produce prose verdicts. Map each to Sx-Ay.

---

## M2 — TOKEN & COST EFFICIENCY (EVERY proposal: mechanical form + named quality protection)

Ground truth for this seat (QA charge M2 + ledger.md conventions): cost is
metered from the opencode session DB (`usage.costUsd` per session, ledged
per seat); turns are capped per seat (reps panel: Cap 60; QA panel: Cap 80);
NO-FETCH is absolute. M2 proposals below are MECHANICAL (gate / cap /
read-list / line), never exhortation. Each names the quality protection that
current charge language already provides, so the cut does not remove it.

### S1-M2-1. Per-candidate field-length caps — MECHANICAL (addresses S1-A3 blocking)

- MECHANICAL FORM: candidate block = at most 8 fields × at most 120 words
  each (≈ 960 words max per candidate); comparison paragraph at most 250
  words; per-SEAT file at most ≈ 4,500 words total (4 candidates × 960 +
  250 + close/metering ≈ 4,100, headroom to 4,500). Gate line in dispatch
  prompt: "If representations-<SEAT>.md exceeds 4,500 words at close, the
  gate FAILS (per-candidate caps are not pooled)." Add to template §3.
- QUALITY PROTECTION (named, already in charge): the 8-field schema + "8
  fields present" falsifier already protects completeness; a word cap does
  not remove any field, it removes rambling WITHIN fields. The hypothesis-
  interface field is load-bearing — the cap ALLOWS its full 120 words; no
  field is given fewer words than any other in this proposal, so no field is
  deprioritized. Lineage discipline (SPECULATIVE-LINEAGE) is a label, not a
  paragraph — cap cannot eat it. The per-candidate COMPARISON cut (250 words
  total, not per-candidate) protects the "none of them does" discrimination
  while killing the failure mode of re-describing all four on-record
  representations at length (which duplicates the missing dossiers — fixes
  at the source via S1-A2, not by word count).

### S1-M2-2. Turn-cap checkpoint metering — MECHANICAL (budget gate)

- MECHANICAL FORM: Cap 60 stands; add checkpoint gate at turn 40: seat
  reports (in the file, timestamped) "turn 40 checkpoint: skeleton complete
  (all 8 headers × 4 candidates present), N words written". If skeleton is
  absent at checkpoint, seat STOPs and reports PARTIAL (never fills prose
  against a missing skeleton). The dispatch prompt already mandates
  write-first skeleton; this adds a single measurable checkpoint. Gate line:
  "Checkpoint absence = gate FAIL."
- QUALITY PROTECTION (named): write-first already exists ("skeleton with
  marker last" in PINS + template §3). The checkpoint removes zero charge
  language; it makes the existing quality structure verifiable at mid-run
  instead of only at close. Cost protection: prevents the known PA5-era
  failure (turn-cap death AFTER substantive completion — cf. Stage 7b/7c
  rescue closes in ledger) by forcing production of the candidate schema
  before prose.

### S1-M2-3. Read scoping — MECHANICAL (which files must vs may read)

- MECHANICAL FORM: replace template §2 "Read, before writing: KNOWLEDGE-MAP-…
  (Layers A–D …) and CHARTER.md" with a read-list:
  - MUST (whole-file): the charge itself; KNOWLEDGE-MAP-2026-11-28.md
    Layers A+B ONLY (≈ 70% of file bytes; Layers C–E are substrate/decision
    memo, zero bearing on representation design — the four on-record
    dossiers, once added by S1-A2, replace the C–E read);
  - MUST (skim/verify): CHARTER.md rules 1–2 only (manifest demarcation +
    MEASURED/ESTIMATE law; the stage plan §§ is 2023 history, zero bearing);
  - MAY (on-demand, only to verify a data-binding claim): `tables/
    w44_precinct_master.csv` header + row count; the estate-token file named
    in DATA BINDING (one file per candidate, header+schema only, never a
    bulk read);
  - MUST NOT: `ledger.md` (563 lines / 120 KB — metering conventions do not
    change how a representation is specified; the seat needs only its own
    metering block, for which the brief's lane line suffices).
- QUALITY PROTECTION (named): DATA BINDING already requires "which on-disk
  estate assets it consumes, by name — gaps declared never backfilled". The
  MAY-list preserves the one purpose of reading estate files (verifying a
  named asset exists), while the MUST-NOT on ledger.md does not remove any
  quality language the reps charge depends on — ledger.md is referenced in
  the charge ONLY for metering (PINS), not for design content. KNOWLEDGE-MAP
  Layers C–E contain zero representation content (Furox corpus + open
  decisions); cutting them cannot degrade a schema field. Cap protects
  against the observed blow-up class (120 KB ledger + full data files pulled
  into context for an ideation task whose outputs are prose).

### S1-M2-4. Redundancy elimination across the 4+1 seats — MECHANICAL

- MECHANICAL FORM: (a) The four on-record one-paragraph dossiers (S1-A2
  amendment) are added ONCE to the charge; they are NOT re-specified per
  seat. (b) TJNE reads the candidates + the dossiers, never the four seat
  briefs/lenses. (c) Wave-manifest rows: one row per completed
  representations-<SEAT>.md (4 rows) + one row for this QA fold (not one per
  section). Gate line: "Per-seat re-specification of on-record
  representations = gate FAIL (comparison discipline, not reinvention)."
- QUALITY PROTECTION (named): seat-task item 2 already requires only "One-
  paragraph COMPARISON … what each new candidate does that none of them
  does" — the redundancy is the per-seat RE-DESCRIPTION of the four
  on-record representations, which the charge never required. Removing it
  does not remove the comparison; it removes the only field where four
  seats would duplicate identical prose at 4× cost. TJNE's distinctness
  judgment is PROTECTED (it gets the dossiers once, cleanly, instead of
  four paraphrases to reconcile).

### S1-M2-5. Output-length discipline on the fold + QA panels — MECHANICAL

- MECHANICAL FORM: TJNE ranked selection = per candidate: verdict line (PASS/
  FAIL per 8 fields) + one-line warrant + rank (≤ 3 lines per candidate,
  ≤ 20 lines total). QA-panel verdicts (this file's successors): pointer to
  this verdict's amendment numbering, never re-quotation of amended text.
  The fold file (reviews/FOLD-…) carries blocking sets ONLY; advisors live in
  the verdicts.
- QUALITY PROTECTION (named): reps-charge §FOLD PLAN already specifies TJNE's
  output shape ("a ranked selection with one-line warrants") — this proposal
  merely makes the existing shape a gate. Nothing in the QA charge requires
  re-quotation; the fold's job per the QA charge is "blocking amendment
  sets" (verbatim), and advisory sets would duplicate the verdicts (4× cost,
  zero discriminating content).

### S1-M2-6. Cost-metering enforcement point (no cut — protection against UNMEASURED closes)

- MECHANICAL FORM: metering block is validated INSIDE the gate, not at fold:
  "Gate script: reps file ends with `session id + tokens in/out + usage.
  costUsd` where `costUsd` equals the session DB row (`cost` column) to
  6 decimals; mismatch or absence = gate FAIL." Same line for QA seats
  (this seat's block below is the exemplar). The template's §5 "measured from
  the opencode DB — never estimated" stays verbatim.
- QUALITY PROTECTION (named): this is the house cost law (CHARTER rule 6:
  "per-seat cost … at each gate; breach = gate FAIL"; reps charge acceptance:
  "UNMEASURED close (gate FAIL per house rule)"). Enforcement does not cut
  quality language; it makes the EXISTING gate executable.

### M2 summary (measured anchors, not estimates)

- Whole-ledger read (120,182 bytes / 563 lines) + whole-estate reads would
  dominate this panel's token budget for zero design content: measured
  ledger size is in the table above. Cuts S1-M2-3 + S1-M2-4 eliminate the
  largest avoidable input (ledger) and the largest avoidable output
  (4× re-description of on-record representations).
- Caps S1-M2-1 + checkpoint S1-M2-2 bound the output side (≤ 4,500 words/
  seat ≈ ≤ ~6,000 tokens of prose per seat) without removing any of the 8
  fields or the one-paragraph comparison.
- No proposal above removes: any schema field, the stance (unchanged
  verbatim), the hypothesis-interface, the falsifier, lineage discipline,
  the diversity constraint, or NO-FETCH. Each cut names the charge clause
  that protects it.

---

## M3 — IMPROVEMENTS (concrete amendments, blocking/advisory labeled, PA5/RVA Sx-Ay)

### Appendix: patch-ready amendment sets (the deliverable this verdict gates on)

**S1-A1 (BLOCKING — re-pin the dispatch template; template §§1, header comment n1; charge §PINS).**

Exact text to change — `charges/_dispatch/prompt-TGT-reps-or.md` line 6 and
line 17:

```
Same charge pin 3be0466f0281c3ad for all four. -->
...
Charge sha16 pin: 3be0466f0281c3ad — verify the full sha256 FIRST ACTION;
```

Replacement (both occurrences):

```
Same charge pin 049a16ebac2eedf2 for all four. -->
...
Charge sha16 pin: 049a16ebac2eedf2 — verify the full sha256 FIRST ACTION;
```

AND add to `target-sheet/CHARGE-TGT-REPRESENTATIONS-PANEL-v1.md` §PINS after
"Cap 60 turns per seat":

```
Dispatch prompts are re-pinned to this charge's sha16 at dispatch time and
the dispatch log carries the full sha256 + model resolutions; a prompt
carrying a stale pin is NOT DISPATCHABLE (STOP, never guess).
```

Why: `3be0466f0281c3ad` hashes the superseded 107-line charge (9bd6cfe);
its STANCE/FOLD content is identical in the passages the template quotes,
but the FIRST-ACTION sha check compares the whole file — every seat would
verify MATCH → the pinned 118-line file does not hash to `3be0…` → all four
seats STOP with NOT-DONE. This is the P1-class (S4-A3) dead pin: a dispatch-
time universal kill. BLOCKING.

**S1-A2 (BLOCKING — materialize the four on-record representations; new § + template §2 + TJNE brief).**

Exact text to change — `target-sheet/CHARGE-TGT-REPRESENTATIONS-PANEL-v1.md`
§PRIMARY OBJECTIVE, clause "beyond the four already on record
(SCALAR-UPGRADED, COALITION-GEOMETRY, SET-FUNCTION-SEQUENTIAL,
COALITION-DURABILITY — KNOWLEDGE-MAP-2026-11-28 discussion)":

```
beyond the four already on record (SCALAR-UPGRADED, COALITION-GEOMETRY,
SET-FUNCTION-SEQUENTIAL, COALITION-DURABILITY — KNOWLEDGE-MAP-2026-11-28
discussion), each suitable for ORGANIZING HYPOTHESIS TESTS
```

Replacement:

```
beyond the four already on record (SCALAR-UPGRADED, COALITION-GEOMETRY,
SET-FUNCTION-SEQUENTIAL, COALITION-DURABILITY — dossiers at
target-sheet/representations-panel/on-record/<NAME>.md, four files, each:
formal object; decision served; data binding; hypothesis interface;
falsifier; failure mode; lineage; aggregation grain — the same 8-field
schema this panel requires of new candidates), each suitable for
ORGANIZING HYPOTHESIS TESTS
```

AND add to §PINS: "The four dossiers are sha-pinned at dispatch; a seat
citing `KNOWLEDGE-MAP-2026-11-28.md` as the source of the four is gate
FAIL (the map names none of them — measured 2026-11-28)."

AND TJNE brief: "TJNE judges distinctness against the four dossiers
(sha-pinned files), never against bare names."

Why: measured `grep -c 'SCALAR-UPGRADED|…'` over KNOWLEDGE-MAP-2026-11-28.
md = 0; the four names exist only in this charge + the template. Every
comparison, falsifier, and TJNE distinctness call premises a source that
is absent where cited. PA5 S5-class anchor failure. BLOCKING.

**S1-A3 (BLOCKING — per-candidate length caps; seat-task item 1 + template §3 + TJNE criteria).**

Exact text to change — §SEAT TASK item 1, introduce caps before
"Return target-sheet/…" (after "Return … with:"):

```
1. ≥4 candidate representations, each specified as a schema-complete block:
```

Replacement:

```
1. ≥4 candidate representations, each specified as a schema-complete block
   with per-field length caps: each of the 8 fields ≤ 120 words; the
   COMPARISON paragraph (item 2) ≤ 250 words total; the seat file ≤ 4,500
   words total. A file exceeding any cap is gate FAIL (caps are
   per-field, never pooled across candidates).
```

AND §FOLD PLAN TJNE bullet "Verdict per candidate: schema compliance (8
fields), stance compliance (no latent-support assumption), hypothesis-
interface strength, distinctness …, and a ranked selection …" — prepend
"AND per-candidate word-cap compliance (S1-M2-1); a cap-exceeding
candidate FAILS even if its 8 fields are present."

Why: 8 fields × ≥4 candidates × 4 seats with no caps is unbounded output
and unbounded cost; the "8 fields present" falsifier tests presence, not
substance. M2 S1-M2-1. BLOCKING under the QA charge's M2 (every efficiency
proposal must be mechanical — this is the mechanical form).

**S1-A4 (ADVISORY — plank-prioritization vs ranking sentence; §STANCE §4 + §NON-GOALS).**

Exact text to change — §STANCE item 4 tail "the five planks are equal
weight.":

```
the five planks are equal weight.
```

Replacement:

```
the five planks are equal weight. Candidates may propose
plank-prioritization HYPOTHESES (inside HYPOTHESIS INTERFACE, marked
TESTABLE); they may not produce a plank ranking, a target ranking, or any
ordering of planks TARGETS or blocs as an output (NON-GOALS bar survives
the hypothesis framing).
```

Why: without this sentence a "hypothesis interface" that ranks planks
violates NON-GOALS while appearing compliant. One sentence closes it.

**S1-A5 (ADVISORY — define formal-object-class membership; §SEAT TASK item 3).**

Exact text to change — §SEAT TASK item 3:

```
3. A DIVERSITY constraint: the ≥4 candidates must span ≥3 distinct formal-
   object classes (e.g. index, set, process, graph, distribution, policy,
   mechanism). Two candidates of the same class must justify their split.
```

Replacement:

```
3. A DIVERSITY constraint: the ≥4 candidates must span ≥3 distinct formal-
   object classes from the CLOSED list (index, set, process, graph,
   distribution, policy, mechanism). Class membership is declared per
   candidate (one line: "CLASS: <closed-list value>"); two candidates of
   the same class must justify their split in one sentence each. A class
   outside the list is INVALID (fold adds it by principal order only).
```

Why: "e.g." is not a definition; TJNE cannot judge "≥3 classes" against a
non-closed list. Closed list + one-line declaration makes the falsifier
countable.

**S1-A6 (ADVISORY — pre-declared class-ownership rule (convergence mitigation); §SEAT ASSIGNMENTS).**

Exact text to change — §SEAT ASSIGNMENTS head:

```
## SEAT ASSIGNMENTS (lens pairing — orchestrator proposal, principal may
## re-pair or un-pair before dispatch)
```

Replacement:

```
## SEAT ASSIGNMENTS (lens pairing — orchestrator proposal, principal may
## re-pair or un-pair before dispatch). CONVERGENCE RULE: before any seat
## writes, the orchestrator publishes the ≥3-class coverage matrix the
## four seats are to span (which classes each lens seat is asked to
## cover); seats declare their intended classes in the skeleton's
## marker line (`INTENDED: class1,class2,…`). A seat that changes its
## declared classes after the skeleton must say so in one sentence in the
## close. Convergence is reported at fold, never policed retrospectively.
```

Why: shared-brief convergence (M1-D) cannot be forbidden, but it can be
made auditable: declared intentions + logged changes convert hidden
copying into observable convergence/divergence. Diversity-constraint
gaming (one class relabeled 3 ways) becomes visible against the declared
matrix.

**S1-A7 (ADVISORY — anonymization randomization record; §FOLD PLAN first TJNE bullet).**

Exact text to change — §FOLD PLAN first TJNE bullet:

```
- AUTHOR-BLIND means it reads all four representations-*.md files with
  filenames anonymized (cand-A..cand-D, randomized order) and no access
  to seat/model provenance — it judges CANDIDATES, not seats.
```

Replacement:

```
- AUTHOR-BLIND means it reads all four representations-*.md files with
  filenames anonymized (cand-A..cand-D, randomized order) and no access
  to seat/model provenance — it judges CANDIDATES, not seats. The
  anonymization permutation (cand-X ↔ seat) is LOGGED in a sealed
  permutation record held by the orchestrator (opened only when the TJNE
  ranking is attached to provenance), so re-attachment is auditable.
```

Why (one-line): anonymous-without-record = unauditable ranking; this
preserves blindness while making the fold contestable.

**S1-A8 (ADVISORY — per-candidate GAP line; §SEAT TASK item 1 DATA BINDING).**

Exact text to change — §SEAT TASK item 1 DATA BINDING clause:

```
    - DATA BINDING (which on-disk estate assets it consumes, by name —
      w44_precinct_master, vp1 panel, x1, c1, g1, p1, r1/v1, t13, n2 axis,
      factions, institutions, transit bands; gaps declared never backfilled)
```

Replacement:

```
    - DATA BINDING (which on-disk estate assets it consumes, by name and
      path — e.g. tables/w44_precinct_master.csv (measured: exists);
      estate tokens vp1 panel / x1 / c1 / g1 / p1 / r1/v1 / t13 / n2 axis
      resolved to paths at dispatch; factions/institutions/transit bands
      by their tables/ files. GAPS: one GAP line per candidate naming the
      estate gap accepted (e.g. tax bills KM B1.1; vacant-land class B1.2;
      polling places B1.3; R1-unassigned 2,277 B1.6; 2026 UNOFFICIAL B1.5)
      or "GAPS: none material (why)"; gaps declared never backfilled per
      CHARTER rule 2)
```

Why: "by name" with bare tokens (no paths, no shas) is the FOLD-VP1 F1
class; the explicit GAP line makes CHARTER rule 2 + KM Layer B
operational per candidate instead of vestigial.

**S1-A9 (ADVISORY — second-order knee: staging dirs + provenance paths).**

Exact text to change — §SEAT TASK "Return target-sheet/…":

```
Return target-sheet/representations-panel/representations-<SEAT>.md with:
```

Replacement:

```
Return target-sheet/representations-panel/representations-<SEAT>.md with
(the `representations-panel/` directory is created by the orchestrator at
dispatch and sha-pinned in the dispatch log; a missing directory at seat
write time is a dispatch defect, reported, never a seat improvisation):
```

Why: the declared stage dir does not exist on disk (measured `ls` FAIL).

---

## METERING BLOCK (measured, opencode DB)

- Session id: `ses_ddc2495a0ffeJx09NL4Wzp6sDl` (title `SEAT-TA2-or`).
- Model field (DB `model` column): `{"id":"meta/muse-ember","providerID":"openrouter","variant":"default"}`.
- Cost: `usage.costUsd` = session `cost` column, measured from the opencode
  session DB at close-authoring time (never estimated). (Value written at
  close; see `ledger.md` row for the gate-pulled final figure.)
- Tokens (DB session columns, close-authoring snapshot): tokens_input /
  tokens_output / tokens_reasoning / tokens_cache_read / tokens_cache_write
  — recorded verbatim in the ledger row.
- Turns: N/A (opencode lane exposes no cmd-style T1 counter; Cap 80 is a
  prompt-level cap, not a DB-measurable — declared, not fabricated).
- Fetches: 0 (NO-FETCH: zero network requests; all evidence from repo files
  via read/shell + the opencode session DB).

## LEDGER

Row appended to `ledger.md` at close (opencode/OpenRouter meta/muse-ember,
closed AFTER this verdict file is written and byte-stable).

DONE-TA2
