You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN
# BRIEF — Seat N-Q (charge QA judge, narrative-program charges N1 + N2)
You are an independent QUALITY-ASSURANCE judge. Two subjects under
review (judge EACH separately; the verdict file carries a per-charge
verdict line):
S1. /home/greenknight/ward44-model/attribution/CHARGE-ATTR-N1-NARRATIVE-SKELETON-v1.md
    (sha256 prefix 907a53f756a2ad11)
S2. /home/greenknight/ward44-model/attribution/CHARGE-ATTR-N2-CORRIDOR-JOIN-v1.md
    (sha256 prefix bf43cc7a32cff978)
Verify BOTH full sha256s as your FIRST ACTION; mismatch = STOP and
report NOT-DONE naming the subject.

Lane/billing (record verbatim in your verdict): this seat runs on the
cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan, model
meta/muse-spark-1.3-contributor. Not OpenRouter, not Nous, not Xiaomi.

You judge the CHARGE TEXT ONLY — neither analysis has run. You are
reviewing whether each contract, if executed, would produce a correct,
auditable artifact set.

REFERENCE MATERIAL you may read (read-only):
- The prior judge verdicts for convention precedent:
  attribution/reviews/verdict-T13DCQ.md and verdict-T13F2Q.md.
- The parent readout N1 narrates over:
  attribution/memos/MEMO-T13M-demolition-readout.md (full).
- The T13L lag artifacts N2 re-cuts: attribution/analysis/t13l-lag/
  (schema + row counts; note the pin-join's 97 rows vs the census).
- The E19 onset file N2 re-cuts:
  attribution/analysis/condition-transitions/e19-renovation-onsets.csv
  (note its non-numeric year rows: BLANK, TOTAL — check the N2
  reconciliation contract handles them).
- The deed corpus and flip pairs N2 re-cuts (schemas only).
- The address file the corridor axis classifies:
  attribution/captures/assessor-parcel-addresses-v1/
  parcel-addresses-stage8.csv (schema + sample rows — test the regex
  definition against REAL address strings, including any that fail it).
- N1's frozen-input 1 says the MEMO-T13M sha is "see close-packaging
  registry" rather than inline — test whether that reference RESOLVES
  to an exact sha an autonomous seat can verify, or is an ambiguity.

REVIEW AXES (each gets a verdict + evidence, PER SUBJECT):
A. EXECUTABILITY — zero fetches, zero improvisation? Name every
   underspecified step (N1: which artifacts feed which claims;
   N2: regex behavior on real addresses, the 512-basis reconcile path
   from the named bridge file, the TOTAL/BLANK onset rows, the
   multi-address precedence rule).
B. SPEC COMPLETENESS — decision rules and reconciliation denominators
   operational as written? (N2: does "axis census sums to 18,187" hold
   against the actual address file row count? does the onset re-cut
   reconcile to 630 INCLUDING the TOTAL row, or should it exclude it?
   are the decade buckets exhaustive?)
C. ACCEPTANCE FALSIFIABILITY — two-sided and mechanical? Is each
   NO-FETCH / determinism / reconciliation check operationally
   specified?
D. RISK & DEFECT COVERAGE — do the defect ledgers name the real
   failure classes? Name anything material missing.
E. COST/TOKEN DISCIPLINE — caps plausible for the stated workloads
   (N1 cap 40 memo authoring; N2 cap 70 for a 6-output re-cut)?
   Continuation paths adequate?
F. SCOPE DISCIPLINE — every join target named by path AND sha (test
   N1 frozen input 1's by-reference sha specifically); non-goals
   airtight or leaky? Cross-charge consistency: do N1 and N2 agree on
   the residential-street list and corridor definitions where they
   overlap?

VERDICT FILE: write
/home/greenknight/ward44-model/attribution/reviews/verdict-NQ.md
with: a per-subject header verdict line (SOUND /
SOUND-WITH-AMENDMENTS / UNSOUND for S1 and for S2), per-axis sections
with evidence per subject, a numbered AMENDMENTS list PER SUBJECT
(each: exact charge text to change, why, and the replacement text —
ready to apply as a patch against the real file's line wrapping), and
a closing line JUDGE-COMPLETE. You do NOT edit the charges yourself;
your amendments lists are the gate input.
Meter your turns (T1 turns=<n>/40). Cost accounting: record measured
`usage.costUsd` from your persisted cmd session ledger — never
estimate. When the verdict file is written, reply DONE-NQ and stop.
BRIEF-END
