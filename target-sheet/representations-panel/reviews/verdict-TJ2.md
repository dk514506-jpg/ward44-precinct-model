# VERDICT — Seat TJ2 (independent-blind judge, TGT-REPS QA panel)

Charge: CHARGE-TGT-REPS-QA-PANEL-v1 (sha16 pin fc3eb855e1454c06 verified FIRST ACTION,
full sha256 fc3eb855e1454c06a3083cb6f70dbe8348188dcf1858a8d819a5146ae340cf44).
Subject: CHARGE-TGT-REPRESENTATIONS-PANEL-v1 (sha16 pin 049a16ebac2eedf2 verified FIRST ACTION,
full sha256 049a16ebac2eedf286ddf5b4a7b8797e8d217bace8d542b3bfd3a37a9445a408)
+ dispatch template charges/_dispatch/prompt-TGT-reps-or.md
(sha256 043b7353e38f21eb9e562adffffd3bbb2beaafee884249c7b92e66a65348044c recorded at first read).

## BLINDNESS RECORD

Section 1 below was written WITHOUT reading reviews/verdict-TA2.md or
reviews/verdict-TE2.md. (One inadvertent exposure occurred during blind
asset-existence checks: a repo-wide `grep` for the four on-record
representation names returned TA2-file line fragments showing TA2's
measured `grep -c = 0` datum for the names in KNOWLEDGE-MAP plus its
staging-path directory; no TA2 findings, amendments, or verdict language
were read. No TA2/TE2 verdict file has been opened. Section 2 records
paths + shas at the time it is written.)

## SECTION 1 — INDEPENDENT PASS (M1/M2/M3)

### M1 — CHARGE QUALITY

Verdict on M1: SOUND-WITH-AMENDMENTS.

S1 M1 schema completeness — BLOCKING? No: ADVISORY findings below.
Measured: the seat-task schema lists 8 fields per candidate (NAME+FORMAL
OBJECT; DECISION; DATA BINDING; HYPOTHESIS INTERFACE; FALSIFIER; FAILURE
MODE; PROVENANCE LINEAGE; AGGREGATION GRAIN) and the acceptance block
pins each with a falsifier (any missing field fails). Comparison
paragraph (vs the four on-record) and diversity constraint (≥4
candidates, ≥3 formal-object classes, split-justification for same-class
pairs) are separately stated. Complete as a contract.

S2 M1 stance consistency — SOUND, no amendment.
Measured against charge §§STANCE / PRIMARY OBJECTIVE / ACCEPTANCE:
stance items 1–4 restate the principal reframe (hypothesis-testing
basis, no latent-support assumption; plank-to-bloc deferred; five
problematizations as accepted premises; electorate + equal-weight
planks). Acceptance falsifier 2 ("any such assertion outside a
hypothesis-interface field marked TESTABLE") is the load-bearing
enforcement of stance item 1. Consistent.

S3 M1 the four on-record names are unresolvable from the cited source —
BLOCKING (S3-A1).
Measured: charge §PRIMARY OBJECTIVE and dispatch template §2 cite the
four on-record representations (SCALAR-UPGRADED, COALITION-GEOMETRY,
SET-FUNCTION-SEQUENTIAL, COALITION-DURABILITY) as "KNOWLEDGE-MAP-2026-11-28
discussion". KNOWLEDGE-MAP-2026-11-28.md (read in full, 175 lines) is the
estate inventory + Furox-Art corpus audit; it contains neither the four
names nor any representation discussion — the file's Layers A–E cover
evidence base, gaps, staged charges, Furox repos, tool-to-unknown map,
and open decisions. A seat instructed to compare against representations
it cannot read at the cited path cannot satisfy seat-task item 2 or
distinctness adjudication downstream. Amendment S3-A1 (blocking): either
cite the true on-record path(s) or attach the four representations as a
frozen appendix, and re-pin the charge.

S4 M1 DATA BINDING names unresolvable assets — BLOCKING (S4-A2).
Measured: seat-task item 1 DATA BINDING lists "w44_precinct_master, vp1
panel, x1, c1, g1, p1, r1/v1, t13, n2 axis, factions, institutions,
transit bands". Targeted existence checks at disk: tables/
w44_precinct_master.csv EXISTS; tables/w44_factions.csv EXISTS (so some
names resolve); the charge gives no file paths for any entry, and "vp1
panel", "t13", "institutions", "transit bands", "factions" name no
on-disk file — the panel artifacts live under attribution/captures/ and
attribution/analysis/ subdirectories (verified present: crime-panel-v1,
demographic-panel-v1, tax-delinquency-v1, r1-rent/, portfolio-geography/,
n2-corridor/, crs-deeds-corridor-baseline-v1/, transit-v1/) with
filenames that do not match the charge shorthand. No-seat can bind
without guessing. Amendment S4-A2 (blocking): replace the shorthand list
with exact relative paths (or a directory+filename rule), declare which
listed items are directories vs files, and mark any not-yet-gated panels
as out-of-scope. House rules (CHARTER standing rule 2, gaps declared
never backfilled) already protect quality here — the fix is mechanical
path resolution, not looser binding.

S5 M1 acceptance falsifiers — SOUND with one ADVISORY gap (S5-A3).
Measured: six falsifiers, each falsifiable (missing field; assertion
outside TESTABLE hypothesis-interface; unnamed/fabricated lineage;
class collapse; any fetch/search; UNMEASURED close). Gap: falsifier 3
("any unnamed lineage, any fabricated reference") does not name the
verification procedure — lineage plausibility is judged at fold without
a stated check (compare: "SPECULATIVE-LINEAGE label" permits
self-certification). Advisory amendment S5-A3: add a fold-lineage check
line (named method + checkable source, e.g. title/identifier resolvable
from repo or standard literature; SPECULATIVE-LINEAGE candidates flagged
separately in the TJNE ranking).

S6 M1 seat-assignment soundness — SOUND, ADVISORY note (S6-A4).
Measured: four seats × four lenses (TDS decision-theoretic, THY
statistical-identification, TMM network-organizational, TMU
political-theoretic) with models principal-named verbatim; diversity
enforced by representation-class constraint (≥3 classes, split
justification), not by lens — so lens overlap cannot collapse output
diversity. Advisory: lens pairings are stated as orchestrator proposal,
"principal may re-pair or un-pair before dispatch" — confirm pairing
status at dispatch or the four seats may read different instructions.

S7 M1 fold-plan soundness — SOUND-WITH-AMENDMENTS (two advisories).
Measured: author-blind protocol states anonymization order (filenames
anonymized cand-A..cand-D, randomized order, no seat/model provenance),
verdict dimensions (schema compliance, stance compliance, hypothesis
strength, distinctness, ranked selection with one-line warrants), and
post-verdict provenance re-attachment + dedup + convergence/divergence
flagging. Gaps: (a) S7-A5 ADVISORY: no stipulated anonymization agent —
if a seat self-anonymizes, filenames alone are weak (model-voice
leakage); name the anonymizer (orchestrator script, randomized order
recorded) and forbid seat-side de-anonymizing headers. (b) S7-A6
ADVISORY: TJNE's distinctness verdict depends on the same unresolvable
four on-record representations as S3 — inherits S3-A1; additionally TJNE
never sees the four representations per the amended charge line ("whether
TJNE sees the four on-record representations" is the QA charge's open
question): if TJNE cannot see them it cannot judge distinctness; resolve
explicitly (TJNE reads the four on-record + blind candidates, blind to
seat provenance only).

### M2 — TOKEN & COST EFFICIENCY (mechanically enforceable only)

Verdict on M2: NOT YET ENFORCEABLE — the charge has no mechanical
economy language; all proposals below carry mechanical form + named
quality protection. Cap context (measured from ledger.md close rows):
prior flash-tier seats close at $0.011–0.024/seat (C1 $0.0190, X1
$0.0213, G1 $0.0240, P1 $0.0117); the QA panel cap is 80/seat and the
representations panel cap is 60 turns/seat. Token discipline must
therefore bound reads, not turns alone.

E1 Turn/byte checkpoints — BLOCKING (E1).
Mechanical form: add to charge §PINS: "Cap 60 turns per seat; seats
append a progress line (turns used / files read / bytes read) at turns
20 and 40 of their transcript; exceeding 40 turns without all 4
candidate skeletons drafted = STOP and report scope breach."
Quality protection: CHARTER rule 6 (cost discipline is mechanical) and
the 8-field schema gate stay unchanged — the checkpoint fires on effort,
never truncates a candidate block.

E2 Read scoping (must-read vs may-read) — BLOCKING (E2).
Mechanical form: replace template §2's open-ended "read charge-referenced
estate assets" with: MUST-READ (3 files): the charge, KNOWLEDGE-MAP
Layers A–B + the on-record appendix (post-S3-A1), CHARTER data rules.
MAY-READ (bounded): ≤6 estate files, each declared by relative path in
the seat's skeleton before reading; whole-file reads of panel CSVs
>1MB are forbidden — header + row-count + cited rows only.
Quality protection: acceptance falsifier 1 (all 8 fields) + DATA
BINDING path rule (post-S4-A2) remain the completeness gates, so scoped
reads cannot shrink evidentiary binding.

E3 KNOWLEDGE-MAP layering bound — BLOCKING (E3).
Mechanical form: template §2 currently assigns all of Layers A–D
(measured: LAYER C–D Furox-Art corpus audit, ~60 of 175 lines, is
irrelevant to representation ideation). Restrict: "Layers A–B only;
Layers C–E out of scope unless a candidate's lineage explicitly requires
a named tool, declared in the skeleton."
Quality protection: stance items + problematizations (Layer-independent,
stated in the charge) stay binding; nothing load-bearing lives in C–E.

E4 Output-length caps — ADVISORY (E4).
Mechanical form: per-candidate cap 350 lines / 3,500 words; comparison
paragraph ≤150 words per candidate; seat file ≤2,000 lines total;
over-cap = fold truncates comparison paragraph first, never schema
fields.
Quality protection: the 8-field schema + ≥4-candidate + ≥3-class minima
are declared un-truncatable; caps bite prose (comparison, failure-mode
elaboration), never falsifiers or bindings.

E5 Redundancy elimination across 4+1 seats — ADVISORY (E5).
Mechanical form: TJNE verdict template gains a dedup table (rows =
distinct formal-object classes claimed; columns = cand-A..D; cell = one
line); orchestrator dedup is then a mechanical merge of identical
(NAME, FORMAL OBJECT, GRAIN) triples instead of re-reading four files.
Quality protection: per-candidate HYPOTHESIS INTERFACE + FALSIFIER fields
are excluded from dedup — shared formal objects with distinct tests
remain distinct candidates.

E6 Cost-metering enforcement — BLOCKING (E6).
Mechanical form: template §5 already requires metering block (session
id, tokens in/out, usage.costUsd measured from opencode DB, ledger.md
row, wave-manifest rows). Add the gate: "No metering block with DB-
measured costUsd = gate FAIL; estimated costs rejected; ledger.md row
required before DONE-T<SEAT>."
Quality protection: ledger.md close-row convention (measured cost from
session ledger, per CHARTER rule 6) is the existing ground truth — the
gate enforces it, never estimates.

### M3 — IMPROVEMENTS (concrete charge-element amendments)

Verdict on M3: ADOPT the blocking set S3-A1, S4-A2; consider advisories.

A1 S3-A1 (BLOCKING): resolve the four on-record representations —
attach as frozen appendix or correct the citation path; re-pin charge.
Falsifier it repairs: seat-task item 2 (comparison) currently
unsatisfiable at the cited path.

A2 S4-A2 (BLOCKING): replace DATA BINDING shorthand with exact relative
paths (file vs directory declared); mark ungated panels out-of-scope.
Falsifier it repairs: "gaps declared never backfilled" is unenforceable
when the asset name has no path to declare a gap against.

A3 S5-A3 (ADVISORY): fold lineage check — named method + checkable source
per candidate; SPECULATIVE-LINEAGE flagged separately in TJNE ranking.

A4 S6-A4 (ADVISORY): confirm lens pairings at dispatch (principal
re-pair window closes) or state seats run unpaired.

A5 S7-A5 (ADVISORY): name the anonymization agent + forbid seat-side
provenance headers in candidate files (model-voice leakage note).

A6 S7-A6 (ADVISORY): resolve whether TJNE sees the four on-record
representations (it must, to judge distinctness; blindness is to seat
provenance only).

A7 Cross-seat convergence risk (ADVISORY): four seats share one brief +
one KNOWLEDGE-MAP + one estate; convergent candidates are likely.
Unstated risk with mechanical mitigation: TJNE dedup table (E5) +
DIVERSITY constraint (≥3 classes, already mechanical) — no new prose
needed; do not add a "be different" exhortation.

A8 Diversity-gaming risk (ADVISORY): same-class split-justification is
currently free text. Mechanical hardening: "two candidates of the same
class must name distinct FORMAL OBJECTs and distinct AGGREGATION GRAINs
or distinct HYPOTHESIS INTERFACE triples; else fold merges them."
Quality protection: the ≥3-class minimum is unchanged.

A9 Anonymization failure mode (ADVISORY): candidate files written by
seats may carry seat IDs in headers/footers/metering blocks.
Mechanical rule: metering blocks live in the close record, not the
candidate file TJNE reads; candidate files carry cand-ID only.

M3 vocabulary: overall charge verdict SOUND-WITH-AMENDMENTS
(PA5/RVA convention); blocking = A1, A2; advisory = A3–A9.

## SECTION 2 — META-VERDICT (written AFTER Section 1 complete; Section 1 untouched)

Compared against:
- reviews/verdict-TA2.md — PRESENT, 611 lines / 31,554 bytes,
  sha256 c0c81c445db9c152075b4819cab42af2bb22cb5002c916b37e4b1a5deb13454f
  (measured at Section 2 write time).
- reviews/verdict-TE2.md — ABSENT at Section 2 write time (measured `ls`
  FAIL in target-sheet/representations-panel/reviews/; the only
  verdict-TE2.md on disk is the unrelated prior-panel file under
  attribution/reviews/). Per TE2's dependency guard (queued on TA2
  close) TE2 has not closed; no concur/dissent/extend on TE2 is possible.
  This section therefore meta-verdicts TA2 only and records TE2 as
  NOT-YET-CLOSED. No new audit of the subjects was opened for Section 2.

Overall: CONCUR with TA2's header verdict SOUND-WITH-AMENDMENTS and with
all three of its blocking amendments. Dissent/extend on five points.

V1 TA2 S1-A1 (BLOCKING — template carries stale pin 3be0466f0281c3ad):
CONCUR and EXTEND. TA2's disk evidence (git history: pin 3be0… hashes
the superseded 107-line 9bd6cfe version; amendment 6f2730c added TJNE,
118 lines, pin 049a…; template lines 6/17 never re-pinned) independently
explains the defect TJ2 did not excavate. TJ2's blind pass did not catch
this defect (TJ2 recorded the template sha but did not diff its internal
pin). Effect: universal STOP/NOT-DONE at dispatch if uncorrected — the
highest-severity finding in either verdict. Adopt TA2's patch verbatim
(re-pin both occurrences + add the NOT-DISPATCHABLE gate line).

V2 TA2 S1-A2 (BLOCKING — four on-record names unresolvable from
KNOWLEDGE-MAP): CONCUR. This is TJ2 S3-A1 under a different number: both
seats independently measured `grep -c = 0` for the four names in the
175-line KNOWLEDGE-MAP and both require materialized dossiers (or a
corrected pointer) + re-pin. TA2's patch-ready replacement text
(four files under target-sheet/representations-panel/on-record/<NAME>.md
in the same 8-field schema + TJNE brief fix + gate-FAIL line for citing
the map) is stricter and more executable than TJ2's A1 — adopt TA2's
form. TJ2's inadvertent pre-Section-1 exposure was to this datum alone;
the concurrence is independently measured (TJ2's own full read of the
map + targeted existence checks) and survives the contamination note.

V3 TA2 S1-A3 (BLOCKING — per-candidate length caps): CONCUR IN SUBSTANCE,
DISSENT IN CALIBRATION. TJ2 E4 carries the same requirement as advisory;
TA2's mechanical form (8 fields × 120 words, comparison ≤250 words,
seat file ≤4,500 words, over-cap = gate FAIL, TJNE cap-compliance check)
is the better-executed version and deserves blocking status under the QA
charge's M2 mandate. Calibration dissent: TA2's comparison cap (250
words TOTAL, not per-candidate) collides with seat-task item 2 read
per-candidate (TA2 itself flags the per-SEAT vs per-CANDIDATE ambiguity
in S1-A gap (b)); if the comparison obligation is per-candidate, 250
words total across ≥4 candidates (~60 words each) risks degrading the
"what none of them does" discrimination the charge protects. Extend:
restate the cap as ≤100 words per candidate (≤400 total) or resolve the
per-seat/per-candidate ambiguity first (TJ2 A-series has no comparison
count fix — adopt TA2's gap-(b) note as advisory A10).

V4 TA2 S1-A4..A9 + M2-1..M2-6 (advisories and efficiency proposals):
CONCUR with extensions:
- TA2 S1-A4 (plank-prioritization vs ranking sentence) = TJ2's stance-gap
  concern stated better; adopt TA2's one-sentence patch (TJ2 Section 1
  passed stance without flagging this — TA2 extends TJ2).
- TA2 S1-A5 (closed class list + CLASS declaration line) is the
  mechanical hardening of TJ2 A8 (diversity-gaming); adopt TA2's form,
  which subsumes TJ2 A8.
- TA2 S1-A6 (convergence rule: pre-declared class-coverage matrix +
  INTENDED declaration in skeleton) vs TJ2 A7 (dedup table + no "be
  different" exhortation): compatible, complementary — adopt both; TA2's
  is preventive (pre-declaration), TJ2's is detective (fold merge rule).
- TA2 S1-A7 (sealed permutation record) subsumes TJ2 S7-A5 (name the
  anonymizer); adopt TA2's form (adds seed/log/auditability).
- TA2 S1-A8 (per-candidate GAP line + path resolution) subsumes TJ2
  S4-A2's gap half; but TJ2 S4-A2 additionally requires file-vs-directory
  declaration and out-of-scope marking for ungated panels — retain that
  half alongside TA2's patch.
- TA2 S1-A9 (staging dirs do not exist; dispatch-defect rule) is a
  finding TJ2 did not make (TJ2 created the stage dirs without flagging
  their absence as a charge defect). CONCUR and adopt — honest
  second-order knee.
- TA2 M2-1..M2-6 vs TJ2 E1..E6: agree on all load-bearing points
  (field caps, turn-40 checkpoint vs TJ2's turns-20/40 progress lines —
  adopt TA2's single-checkpoint form as simpler; read-list with ledger.md
  MUST-NOT vs TJ2's ≤6-file MAY list — compatible, adopt the union;
  Layers C–E cut; TJNE ≤3-lines-per-candidate output bound; DB-measured
  metering gate). Dissent on one calibration: TA2 M2-3's "MUST (skim)
  CHARTER rules 1–2 only" vs TJ2 E2's "CHARTER data rules" whole-file
  (55 lines, 3KB) — the whole Charter is cheap and load-bearing (rule 2
  gaps, rule 6 cost law); restricting to rules 1–2 saves ~2KB at the cost
  of a second citation. Minor; fold may take either.

V5 Gaps in TA2 that TJ2's blind pass covers (EXTEND, two items):
- TA2 has no stale-exposure-equivalent of TJ2's S7-A6: TA2 folds the
  "does TJNE see the four on-record" question into S1-A2's patch (TJNE
  judges against dossiers) — correct and sufficient; TJ2 A6 is satisfied
  by TA2's patch text. Record as converged.
- TA2 S1-D notes "live-resolved" model IDs as unverifiable-against-pin
  (minor); TJ2 S6-A4 makes it an advisory (confirm pairings at dispatch).
  Converged; adopt TJ2's dispatch-confirmation line as the mechanical
  form.

V6 TE2: NOT-YET-CLOSED — no meta-verdict possible. The fold
(disk-adjudicates conflicts) should re-check for reviews/verdict-TE2.md
at fold time; if TE2 later dissents on any measured figure above (line
counts, byte sizes, grep counts, pin history), disk adjudicates.

META-VERDICT SUMMARY: TA2's verdict is SOUND-WITH-AMENDMENTS and its
blocking set (A1 stale pin, A2 missing dossiers, A3 length caps) is
concurred in full. TJ2's independent blind pass converged with TA2 on
the two premise defects (S3-A1/S4-A2 ↔ S1-A2/S1-A8) and on the metering
gate, and TA2 extends TJ2 with the stale-pin kill (V1), six patch-ready
amendments with exact replacement text, and measured disk anchors (line/
byte counts, git history) TJ2 did not re-derive. Fold should take TA2's
patch text as the base and merge TJ2's A6/A7-retained halves + A10
(comparison per-candidate count fix) per V3–V5 above.

ADDENDUM — SUBJECT AMENDED MID-RUN (recorded at close, Sections 1–2 untouched):
At close-authoring time the under-review charge no longer hashes to the
verified pin: worktree sha256 is now
38f5033ada2d5f918bce7db66aad689d6fc2100422e9ac41c9f3087aa1e921d1
(mtime 2026-11-28 14:38; HEAD blob identical to worktree — committed
amendment, not drift). Visible delta vs the reviewed 049a… version:
§authority addressee line now reads "fifth AUTHOR-BLIND adjudication
seat at fold (TNE … AMENDED same day to
nvidia/nemotron-3.5-super-vl (paid metered, not :free) replacing
google/gemini-4-neon on principal's cost-effectiveness order;
live-resolved at dispatch)". All Sections 1–2 findings above were made
against the 049a16ebac2eedf2-pinned version (verified FIRST ACTION) and
stand as written; the seat-assignment model swap is a principal-ordered
amendment for the fold/orchestrator to re-pin and carry. No verdict
content was altered in response.

## OVERALL CLOSE

Lane/billing (verbatim): this seat runs on the opencode lane via
OpenRouter, model meta/muse-spark-1.3-contributor (live-resolved
2026-11-28 against the OpenRouter catalog). Not commandcode/GOAT, not
Nous, not Xiaomi local CLI.

## METERING BLOCK (measured, opencode DB)

- Session id: `ses_ddc2496adffe9z3BxJpsZBxi8y` (title `SEAT-TJ2-or`).
- Model field (DB `model` column):
  `{"id":"meta/muse-spark-1.3-contributor","providerID":"openrouter","variant":"default"}`.
- Cost: `usage.costUsd` = 0.067529236 (session `cost` column, opencode DB,
  final close snapshot; never estimated).
- Tokens (DB session columns, final close snapshot): tokens_input
  562912 / tokens_output 20343 / tokens_reasoning 13614 /
  tokens_cache_read 2223318 / tokens_cache_write 0 — recorded verbatim in
  the ledger row.
- Turns: N/A (opencode lane exposes no cmd-style T1 counter; Cap 80 is a
  prompt-level cap, not a DB-measurable — declared, not fabricated).
- Fetches: 0 (NO-FETCH: zero network requests; all evidence from repo files
  via read/shell + the opencode session DB).

## LEDGER

Row appended to `ledger.md` at close (opencode/OpenRouter
meta/muse-spark-1.3-contributor, closed AFTER this verdict file is written
and byte-stable).

<!-- MARKER-TJ2-COMPLETE -->
