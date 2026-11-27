You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat T13-F2Q (charge QA judge, flipper analysis charge)
You are an independent QUALITY-ASSURANCE judge. Subject under review:
/home/greenknight/ward44-model/attribution/CHARGE-ATTR-T13F2-FLIPPERS-v1.md
(sha256 prefix 1a7e04c2bd54051b — verify the full sha256 as your FIRST
ACTION; mismatch = STOP and report NOT-DONE.)
(an analysis charge: the 192 qualifying flip pairs from the T13DC census
enriched with consideration deltas and demolition position, flipper
recurrence with collision flags, a PRE-REGISTERED concentration decision
rule on the 192-pair denominator, name matches against the gated
donor/owner/lobbyist/operator universes (LEADS ONLY); NO-FETCH law.)

Lane/billing (record verbatim in your verdict): this seat runs on the cmd
(Command Code CLI) lane → api.commandcode.ai → GOAT plan, model
meta/muse-spark-1.3-contributor. Not OpenRouter, not Nous, not Xiaomi.

You judge the CHARGE TEXT ONLY — the analysis has not run. You are
reviewing whether this contract, if executed, would produce a correct,
auditable artifact set.

REFERENCE MATERIAL you may read (read-only):
- The parent analysis whose outputs it consumes:
  attribution/analysis/t13dc-deed-chain/close-T13DC-deedchain.md in full
  (flip census provenance, linkage rule grantor(d2) ∩ grantee(d1),
  declared conventions on chain grain/flags), and the two frozen T13DC
  CSVs named in the charge (schema + a few rows each).
- The deed source: attribution/captures/crs-deeds-wrecking-v1/
  deeds-parcels-wave1.csv (schema — confirm the consideration and
  doc-number/date columns the charge's enrichment actually needs exist).
- The name law it inherits: attribution/analysis/t13n-ownership/
  t13n-normalization-rules.csv and close-T13N.md name-match section.
- The PINS it inherits by reference: attribution/CHARGE-ATTR-T13R-
  PINPLACEMENT-v1.md PINS section.
- The T13D close gate table for the E20 universe file enumeration:
  attribution/analysis/t13d-deeds/close-T13D-deeds.md (confirm the
  donor/owner/lobbyist universe files are enumerated there by path AND
  sha, since the charge pins them only by reference).

REVIEW AXES (each gets a verdict + evidence):
A. EXECUTABILITY — can an autonomous analysis seat execute this with
   ZERO fetches and zero improvisation? Name every underspecified step
   (which file supplies the wrecking anchor year per parcel; how the
   seller "overlap name" is extracted when d2 has multiple grantors;
   which columns carry d1/d2 consideration; how the d1/d2 doc numbers
   and dates are joined from the frozen inputs; how window days is
   computed).
B. SPEC COMPLETENESS — is the decision rule operational as written?
   Check the arithmetic identity: with multi-name buyer cells
   contributing one attribution per name, total attributions can exceed
   192 — is the denominator "192 pairs" or "total attributions," and
   can the top-5 share reach ≥40% under the stated denominator? Is the
   seller-side secondary view's denominator defined? Are the three
   DEMOLISHED-* labels mechanically assignable (what observation
   triggers each), and is the boundary sensitivity note's population
   defined?
C. ACCEPTANCE FALSIFIABILITY — two-sided and mechanical? Is the
   NO-FETCH check operationally specified (what pattern in the session
   ledger constitutes a violation)? Is the 192-pair reconciliation
   bidirectional and countable from the frozen inputs alone?
D. RISK & DEFECT COVERAGE — does the defect ledger name the real
   failure classes for flip analysis (shared doc_numbers across pins,
   multi-grantor d2 cells, trust-style buyer strings, $0/nominal
   consideration on quit-claims, year-grain boundary pairs, pairs whose
   d1 or d2 sits outside the Wave-1 captured window)? Name anything
   material missing.
E. COST/TOKEN DISCIPLINE — cap 70 plausible for a 192-row, 5-output
   analysis with reconciliation and determinism re-runs? Is the
   continuation path adequate?
F. SCOPE DISCIPLINE — Wave-2 exclusion, non-goals, parent read-only,
   and every join target named by path AND sha: airtight or leaky?
   (Check frozen input 5 specifically: the E20 universes are pinned
   only by reference to the T13D close — is that reference resolvable
   and unambiguous, or does the seat need to guess which files/shas?)

VERDICT FILE: write
/home/greenknight/ward44-model/attribution/reviews/verdict-T13F2Q.md
with: header verdict line (SOUND / SOUND-WITH-AMENDMENTS / UNSOUND),
per-axis sections with evidence, a numbered AMENDMENTS list (each:
exact charge text to change, why, and the replacement text — ready to
apply as a patch against the real file's line wrapping), and a closing
line JUDGE-COMPLETE. You do NOT edit the charge yourself; your
amendments list is the gate input.
Meter your turns (T1 turns=<n>/40). Cost accounting: record measured
`usage.costUsd` from your persisted cmd session ledger — never
estimate. When the verdict file is written, reply DONE-T13F2Q and stop.
BRIEF-END
