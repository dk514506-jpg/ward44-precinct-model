# VERDICT — Seat TE2 (engineer, pairwise-on-TA2; QA review of the representations-panel charge)

## PINS — VERIFIED FIRST ACTION

| # | Subject (absolute path) | Measured sha256 (full, this seat) | Pin | Result |
|---|---|---|---|---|
| QA | `/home/greenknight/ward44-model/target-sheet/CHARGE-TGT-REPS-QA-PANEL-v1.md` | `fc3eb855e1454c06a3083cb6f70dbe8348188dcf1858a8d819a5146ae340cf44` | `fc3eb855e1454c06` | MATCH |
| S1 (under review) | `/home/greenknight/ward44-model/target-sheet/CHARGE-TGT-REPRESENTATIONS-PANEL-v1.md` | `049a16ebac2eedf286ddf5b4a7b8797e8d217bace8d542b3bfd3a37a9445a408` | `049a16ebac2eedf2` | MATCH |
| S2 (dispatch template) | `/home/greenknight/ward44-model/charges/_dispatch/prompt-TGT-reps-or.md` | `043b7353e38f21eb9e562adffffd3bbb2bea03ee884249c7b92e66a65348044c` | recorded at first read | RECORDED — internal pin stale (concur S1-A1) |
| SUBJ (TA2 verdict, dependency) | `/home/greenknight/ward44-model/target-sheet/representations-panel/reviews/verdict-TA2.md` | `c0c81c445db9c152075b4819cab42af2bb22cb5002c916b37e4b1a5deb13454f` | n/a | marker `DONE-TA2` last line |

All subject shas measured BEFORE any review reading. QA and under-review pins MATCH.

## LANE / BILLING (verbatim per brief)

This seat runs on the opencode lane via OpenRouter, model tencent/hy4-flash (live-resolved
2026-11-28 against the OpenRouter catalog). Not commandcode/GOAT, not
Nous, not Xiaomi local CLI.

## DEPENDENCY GUARD

SATISFIED. `target-sheet/representations-panel/reviews/verdict-TA2.md` exists
(31,554 bytes, 611 lines, sha measured above) and is complete: last line is
`DONE-TA2`. Its ledger row is present in `ledger.md` lines 565–569. NO
FETCH. TJ2 verdict was not read by this seat (judge blind-panel rule).

Numbering: `S1-Ay` / `S1-M2-n` = TA2's findings (from verdict-TA2.md);
`S2-Ay` / `S2-M2-n` = this seat's findings (TE2 = seat index 2 in the QA
panel). Prefix denotes the REVIEW SEAT, not the QA-charge subject list.
PA5/RVA conventions throughout: Sx-Ay, blocking/advisory labels,
SOUND-WITH-AMENDMENTS vocabulary.

## HEADER VERDICT — PAIRWISE ON TA2

CONCUR-WITH-CORRECTIONS. TA2's header verdict — `SOUND-WITH-AMENDMENTS`
for CHARGE-TGT-REPRESENTATIONS-PANEL-v1 with three blockers S1-A1
(stale template pin), S1-A2 (four on-record representations premised on a
file that names none), S1-A3 (no length caps) — is independently
re-confirmed on disk. No new blocker found. Two advisory figure/phrasing
corrections (S2-A1, S2-A2) and three advisory extensions (S2-A3–A5) are
added; three TE2-origin mechanical efficiency proposals (S2-M2-1..3) carry
a mechanical form + a named quality protection each.

## METHOD

TA2's claim set re-derived READ-ONLY against disk this run: sha256 of all
subjects (first action), `wc -l -c`, `rg -c` occurrence counts, `git
show/log` pin history, KM layer/gap structure, CHARTER rules, ledger
metering rows, opencode session DB (`session.cost`). No subject edits; no
network requests; no sibling verdict read (TJ2). Amendments are gate
input; principal ratifies.

## DISK RE-MEASUREMENT (independent, this seat)

| Claim | TA2 reported | TE2 measured this run | Adjudication |
|---|---|---|---|
| QA charge size | 85 lines / 4,529 B | 85 / 4,529 | CONCUR |
| Reps charge size | 118 / 6,747 | 118 / 6,747 | CONCUR |
| Template size | 55 / 2,962 | 55 / 2,962 | CONCUR |
| KNOWLEDGE-MAP size | 175 / ~10,018 | 175 / 10,018 | CONCUR |
| Four on-record names in KM | `grep -c` = 0 | `rg -c` = 0 for each of the four; alternation = 0 | CONCUR |
| Where the four names exist | reps charge + template only | reps charge + template + TA2 verdict (TA2's own quotation) | CONCUR (third hit is TA2's file, expected) |
| 9bd6cfe version | 107 lines, pin `3be0466f0281c3ad` | 107 lines, sha16 `3be0466f0281c3adfb95a7e…` | CONCUR |
| 6f2730c amendment | added TJNE + FOLD PLAN | 118 lines, pin `049a16eb…`; FOLD PLAN already at 9bd6cfe line 98 (judge OPTIONAL); TJNE made mandatory here | CORRECT → S2-A2 |
| Template stale pin | lines 6 and 17 | lines 6 and 17 carry `3be0466f0281c3ad` | CONCUR |
| KM layers | A–E | A (7), B (64), C (112), D (134), E (160), audit (170) | CONCUR |
| KM gap ids B1.1/B1.2/B1.3/B1.5/B1.6 | cited | B1 numbered items 1–6 map exactly (tax bills / vacant class / polling places / 2026 figures / R1-unassigned) | CONCUR (B1.x is derived shorthand, not a literal string) |
| Length caps in reps charge | none (S1-A3) | `rg '120 words|4,500|word cap|length cap'` → NONE | CONCUR |
| `tables/w44_precinct_master.csv` | EXISTS | EXISTS, 11,419 B | CONCUR |
| Ledger size | 563 lines / 120,182 B | pre-append figure; post-TA2-append now 569 / 122,277 (+6 lines / +2,095 B = TA2's own row) | CONCUR (live append-only file) |
| Ledger metering convention | session `cost` + tokens in/out from `ses_*` | ledger rows 443–569 confirm | CONCUR |
| CHARTER rule 6 cost law | breach = gate FAIL | CHARTER.md line 36–39 verbatim | CONCUR |
| A+B = "≈ 70% of file bytes" (S1-M2-3) | ≈ 70% | 5,976 / 10,018 = **59.7%** (lines 1–111 vs 112–175) | DISSENT → S2-A1 |

## PAIRWISE — M1: per-item concur / dissent / extend

- **S1-A schema (advisory gaps a–c): CONCUR + EXTEND.** 8-field block is
  complete and the load-bearing HYPOTHESIS INTERFACE is correctly placed.
  Gap (b) (per-SEAT, not per-CANDIDATE comparison) is measurable: charge
  §SEAT TASK item 2 says "One-paragraph COMPARISON" once per returned file,
  while item 1 asks for ≥4 candidates — so 4 candidates share 1 comparison.
  Concur. Extension: S2-A3 (class falsifier) and S2-A4 (close obligations).
- **S1-B stance (advisory S1-A4): CONCUR.** §STANCE 1–4 consistent with
  KM Layers A–B. The equal-weight / DECISION-it-answers tension is real;
  "allocation" language at line 47 does reintroduce weighting. One-sentence
  fix is adequate; advisory.
- **S1-C acceptance falsifiability: CONCUR.** Six falsifiers, several
  human-judged; TA2 correctly notes the verifier should be TJNE/orchestrator
  for "marked TESTABLE" and "invented citations". No machine corpus exists
  under NO-FETCH, so this cannot be hardened further. Extension S2-A3:
  the `≥3 classes` falsifier is weaker than its own acceptance line.
- **S1-D seats (advisory S1-A6): CONCUR.** Cross-seat convergence from
  identical brief + identical KM read is unpoliceable without unblinding;
  pre-declared class ownership is the auditable mitigation. Extension S2-A5
  applies the same "live-resolved" logging gap to TJNE, not just the 4 seats.
- **S1-E fold-context defect (BLOCKING S1-A2): CONCUR, independently
  re-measured.** `rg -c` over the 175-line, 10,018-byte KM returns 0 for
  each of SCALAR-UPGRADED / COALITION-GEOMETRY / SET-FUNCTION-SEQUENTIAL /
  COALITION-DURABILITY. The four names resolve only in the reps charge,
  the template, and TA2's verdict. The comparison and TJNE distinctness
  obligations have no on-disk referent. Blocking confirmed.
- **S1-F fold plan + author-blind (S1-A7/A8/A9 advisory, HOLE 2 folded
  into S1-A3): CONCUR.** Randomized order with no permutation record is
  unauditable; sealed permutation log is the correct low-cost fix. TJNE
  "sees the four on-record" shares the S1-A2 anchor failure.

## PAIRWISE — M2: per-item concur / dissent / extend

All six TA2 proposals were checked to carry BOTH a mechanical form and a
named quality protection (QA charge acceptance falsifier #2). Verdict:

- **S1-M2-1 (120 w/field, 4,500 w/seat): CONCUR.** Arithmetic holds:
  4×960 + 250 = 4,090, headroom to 4,500; no field removed; caps are
  per-field, never pooled. Addresses blocking S1-A3 mechanically.
- **S1-M2-2 (turn-40 checkpoint): CONCUR.** Adds a verifiable gate to the
  existing write-first rule; quality protection is the pre-existing
  skeleton+marker-last requirement, removed from nothing.
- **S1-M2-3 (read scoping): CONCUR IN FORM, DISSENT ON FIGURE.** The
  MUST/MAY/MUST-NOT read-list is mechanical and preserves DATA BINDING.
  But the premise "KNOWLEDGE-MAP … Layers A+B ONLY (≈ 70% of file bytes)"
  (TA2 line 251) is contradicted by measurement: lines 1–111 = 5,976 B
  of 10,018 B = **59.7%**, not ≈ 70%. S2-A1 amends the figure. The
  MUST-NOT-ledger rationale is otherwise sound: ledger grew from 120,182
  to 122,277 B during this panel's close alone — a live 120 KB-class file
  is exactly the avoidable whole-read the proposal targets.
- **S1-M2-4 (redundancy elimination): CONCUR.** Dossiers added once; TJNE
  reads candidates + dossiers, never 4 seat briefs; gate line present.
- **S1-M2-5 (fold output length): CONCUR.** ≤3 lines/candidate, ≤20 total,
  pointer-not-re-quote; quality protection is the charge's existing
  "ranked selection with one-line warrants" and "blocking amendment sets".
- **S1-M2-6 (in-gate metering): CONCUR.** House law CHARTER rule 6 and
  charge acceptance already require measured cost; the gate makes the
  existing rule executable. No quality language cut.

## PAIRWISE — M3: per-item concur / dissent / extend

- **S1-A1 BLOCKING: CONCUR.** Measured: 9bd6cfe hashes to
  `3be0466f0281c3adfb95a7e…`, the current 118-line file to
  `049a16ebac2eedf2…`; template lines 6/17 still carry `3be0…`. A seat
  obeying FIRST-ACTION verification sees MISMATCH and STOPs NOT-DONE —
  universal dispatch kill. Re-pin both occurrences + add PINS sentence.
- **S1-A2 BLOCKING: CONCUR** (see S1-E re-measurement). Exact dossier
  materialization + TJNE brief fix required.
- **S1-A3 BLOCKING: CONCUR.** No caps anywhere in the charge (measured
  rg NONE); exact replacement text is patch-ready.
- **S1-A4 (ranking sentence), S1-A5 (closed class list), S1-A6 (convergence
  matrix), S1-A7 (permutation log), S1-A8 (GAP line + paths), S1-A9 (stage
  dir): all ADVISORY — CONCUR.** S1-A8's KM gap mapping verified against
  B1 items 1–6. S1-A9's missing-dir condition is now historical: the panel
  dir exists (created by TA2); the forward-looking "created by orchestrator
  at dispatch, never seat improvisation" clause is still the right rule.

## TE2 OWN FINDINGS — M1 (S2-Ay)

**S2-A3 (ADVISORY — class-count falsifier weaker than acceptance line; §ACCEPTANCE item 4).**
Charge line 88–89: "≥3 formal-object classes across the set. FALSIFIER:
collapse into one class." A set spanning exactly TWO classes passes the
stated falsifier while failing the acceptance condition. Exact replacement:

```
- [ ] ≥3 formal-object classes across the set. FALSIFIER: fewer than 3
      distinct declared CLASS values (including collapse into one class).
```

Pairs with S1-A5's closed list + one-line `CLASS:` declaration to become
countable by TJNE. Advisory: TA2's S1-A5 already supplies the declaration
mechanism; this only aligns the falsifier to the requirement.

**S2-A4 (ADVISORY — charge/template close-obligation mismatch; §SEAT TASK item 5).**
Charge item 5 (lines 66–67) requires only metering block + `DONE-T<SEAT>`.
Template §5 (lines 49–52) additionally requires "ledger.md row, wave-manifest
rows for the deliverable. Parent artifacts byte-unchanged," while template
line 18 declares the charge "your FULL contract." A seat following the
charge alone omits artifacts the dispatch gate expects. Exact replacement
for charge item 5:

```
5. Close: representations-<SEAT>.md ends with a metering block (session
   id, tokens, usage.costUsd measured), one ledger.md row and one
   wave-manifest row for the deliverable, and reply DONE-T<SEAT>. Parent
   artifacts stay byte-unchanged.
```

Advisory: no output-quality field removed; it makes existing template
obligations explicitly charge-sourced.

**S2-A5 (ADVISORY — TJNE model resolution unlogged; header + §FOLD PLAN).**
Charge lines 12–13 and 102–103 name TJNE "google gemini-4-neon family,
live-resolved at dispatch" — unverifiable against this charge's pins,
same defect TA2 noted for the four seats (TA2 lines 156–159) but not
applied to TJNE. Add to §PINS: "The dispatch log carries TJNE's resolved
model id + resolution date; an unlogged resolution is gate FAIL." Advisory.

## TE2 OWN FINDINGS — M2 (mechanical form + named quality protection)

**S2-M2-1 — first-action pin gate as a literal one-line check (gate line).**
MECHANICAL FORM: every dispatch prompt's FIRST-ACTION line gains:
"Gate A: `sha256sum <charge> | cut -c1-16` must equal the pinned sha16;
else STOP / NOT-DONE before opening any other file." QUALITY PROTECTION:
reuses the existing FIRST-ACTION verify line (QA charge line 59, template
line 17) and charge §PINS; it removes no prose and preserves the S1-A1
dead-pin kill rather than softening it.

**S2-M2-2 — single batched close-measurement shell (tool-call cap).**
MECHANICAL FORM: gate line "at close, one shell invocation emits
`wc -l -c <deliverable>`, `sha256sum <deliverable>`, and the session DB
row (`cost`, `tokens_*`) into the metering block; >1 measurement round-trip
or an UNMEASURED field = gate FAIL." QUALITY PROTECTION: charge item 5 and
acceptance item 6 already require the metering block and measured cost;
batching changes only HOW the same fields are obtained, so no quality
field is cut and UNMEASURED closes become impossible.

**S2-M2-3 — amendment diffs by Sx-Ay pointer only (output cap).**
MECHANICAL FORM: fold/QA verdicts cite `Sx-Ay` + exact replacement block,
never re-quote whole charge sections; "re-quotation of >20 lines of subject
text = gate FAIL." QUALITY PROTECTION: TA2's appendix already supplies
patch-ready exact replacement text, and the fold's job is "blocking amendment
sets"; the pointer form preserves byte-exact amendable text while deleting
4-seat duplication of identical quotations.

## TE2 OWN FINDINGS — M3 (blocking / advisory amendments)

**S2-A1 (ADVISORY — measured figure correction in TA2's S1-M2-3).**
In verdict-TA2.md line 251, replace "Layers A+B ONLY (≈ 70% of file bytes;"
with "Layers A+B ONLY (≈ 60% of file bytes — measured 5,976 / 10,018 B =
59.7%;". Why: disk-adjudicated figure; the read-list form is unchanged,
only the savings estimate is trued. This is the seat's measured dissent.

**S2-A2 (ADVISORY — git-history precision in TA2's line 39).**
Replace "amendment 6f2730c added the fifth blind judge TJNE + FOLD PLAN"
with "amendment 6f2730c made the fifth AUTHOR-BLIND judge TJNE mandatory
inside an existing FOLD PLAN (9bd6cfe already had `## FOLD PLAN` at line 98
with the judge OPTIONAL)". Why: measured `git show 9bd6cfe` line 98;
corrects the record without changing any blocking finding.

**S2-A3, S2-A4, S2-A5** — exact replacement text given above; all ADVISORY.
No new BLOCKING finding: TE2 adopts S1-A1/A2/A3 as the blocking set and
recommends the fold carry exactly those three, with S2-A1 as a figure
erratum appended to S1-M2-3.

## METERING BLOCK (measured, opencode DB)

- Session id: `ses_ddc205ec9ffeTW238yYdUus62C` (title `SEAT-TE2-or`).
- Model field (DB `model` column): `{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}`.
- Cost: `usage.costUsd` = session `cost` column = **0.0041673325** USD,
  measured from the opencode session DB at close-authoring time (never
  estimated).
- Tokens (DB session columns, close-authoring snapshot): tokens_input
  49,714 / tokens_output 3,083 / tokens_reasoning 10,767 /
  tokens_cache_read 320,945 / tokens_cache_write 0.
- Turns: N/A (opencode lane exposes no cmd-style T1 counter; Cap 80 is a
  prompt-level cap — declared, not fabricated).
- Fetches: 0 (NO-FETCH: zero network requests; all evidence from repo
  files via read/shell + the opencode session DB).

## LEDGER

Row appended to `ledger.md` at close (opencode/OpenRouter tencent/hy4-flash,
closed AFTER this verdict file is written and byte-stable).

DONE-TE2
