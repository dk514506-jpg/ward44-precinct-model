You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat T13-DCQ (charge QA judge, deed-chain analysis charge)
You are an independent QUALITY-ASSURANCE judge. Subject under review:
/home/greenknight/ward44-model/attribution/CHARGE-ATTR-T13DC-DEEDCHAIN-v1.md
(an analysis charge: full per-parcel deed chains from the already-captured
T13D deed corpus, grantee-recurrence accumulation test with a
pre-registered decision rule, acquisition timing, flip census; NO-FETCH
law).

Lane/billing (record verbatim in your verdict): this seat runs on the cmd
(Command Code CLI) lane → api.commandcode.ai → GOAT plan, model
commandcode/meta/muse-spark-1.3-contributor. Not OpenRouter, not Nous,
not Xiaomi.

You judge the CHARGE TEXT ONLY — the analysis has not run. You are
reviewing whether this contract, if executed, would produce a correct,
auditable artifact set.

REFERENCE MATERIAL you may read (read-only):
- The parent capture it analyzes: attribution/captures/crs-deeds-wrecking-v1/
  — deeds-parcels-wave1.csv (schema + a few rows), documents-catalog.csv
  (schema), close-T13D-deeds.md in full (especially the DECLARED
  DEVIATIONS pagination section).
- The name law it inherits: attribution/analysis/t13n-ownership/
  t13n-normalization-rules.csv and close-T13N.md name-match section.
- The PINS it inherits by reference: attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
  PINS section.
- The wrecking-permit issue years it needs: confirm the bridge CSV
  carries them (attribution/analysis/t13r-pin-placement/
  t13r-placed-wrecking-address-bridge.csv schema) and that the token
  permit's issue year is obtainable from the gated permit corpus.

REVIEW AXES (each gets a verdict + evidence):
A. EXECUTABILITY — can an autonomous analysis seat execute this with
   ZERO fetches and zero improvisation? Name every underspecified step
   (chain ordering keys, multi-wrecking-permit pin handling, year
   extraction from the bridge columns, composite sell-through keys).
B. SPEC COMPLETENESS — is the decision rule operational as written
   (denominator defined: % of WHAT — chain-deed rows? parcels? permits)?
   Is the flip window (≤3y) defined against which dates (purchase
   recorded_date to resale recorded_date)? Are the chain labels
   mechanically assignable (what observation in the data triggers
   CHAIN-GAP-DECLARED vs COMPLETE)?
C. ACCEPTANCE FALSIFIABILITY — two-sided and mechanical? Is the
   NO-FETCH check operationally specified (what pattern in the session
   ledger constitutes a violation)? Is the 841-row reconciliation
   bidirectional?
D. RISK & DEFECT COVERAGE — does the defect ledger name the real
   failure classes for chain analysis (shared docs across pins,
   multi-pin deeds, chains with a single deed, pins with ZERO-DOCS in
   the parent capture, the 4 truncated pins, composite grantee cells
   with multiple names)? Name anything material missing.
E. COST/TOKEN DISCIPLINE — cap 70 plausible for a 841-row, 5-output
   analysis? Is the continuation path adequate?
F. SCOPE DISCIPLINE — Wave-2 exclusion, non-goals, parent read-only,
   and every join target named by path AND sha: airtight or leaky?
   (Check whether the grantee-recurrence join needs any file NOT
   sha-pinned in the charge.)

VERDICT FILE: write
/home/greenknight/ward44-model/attribution/reviews/verdict-T13DCQ.md
with: header verdict line (SOUND / SOUND-WITH-AMENDMENTS / UNSOUND),
per-axis sections with evidence, a numbered AMENDMENTS list (each:
exact charge text to change, why, and the replacement text — ready to
apply as a patch against the real file's line wrapping), and a closing
line JUDGE-COMPLETE. You do NOT edit the charge yourself; your
amendments list is the gate input.
Meter your turns (T1 turns=<n>/40). Cost accounting: record measured
`usage.costUsd` from your persisted cmd session ledger — never
estimate. When the verdict file is written, reply DONE-T13DCQ and stop.
BRIEF-END
