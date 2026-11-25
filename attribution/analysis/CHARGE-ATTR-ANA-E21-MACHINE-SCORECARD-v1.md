# CHARGE-ATTR-ANA-E21-MACHINE-SCORECARD-v1 — practitioner outcome × client-form × geography × gift-window composite (compute-only)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Purpose
A single computed table joining what the gated estate already measures:
practitioner outcome rates, client form, precinct geography, and the
gated gift-window counts. Every cell a counted fact; no prose.

## Inputs (A0 sha-verify; absent = STOP-and-report)
- Practitioner outcomes: the appeal outcome rows named in the LINKAGE-GRAPH
  charge INPUTS section (sha-pinned)
- Client form: owner strings from the same source (pattern rules as E16)
- Geography: `attribution/analysis/portfolio-geography/pip_audit.csv` +
  `precinct_rollup.csv` (gated 1691f89)
- Gift windows: the LAWSON-RECORD gated deliverables
  (`attribution/analysis/lawson-record/` — cite the existing ±90d/±365d
  counts; do not recompute)
- `~/miniconda/bin/python`

## Analysis spec (compute verbatim)
1. The scorecard table: one row per practitioner-of-record with — pins,
   precincts (from pip_audit assignments), appeal events, win/flat/loss,
   mean/median certified reduction dollars, client-form mix (trust/LLC/
   individual counts), gift-window-linked donation counts (from the gated
   LAWSON-RECORD aggregates, practitioner-matched only where the gated
   match table already exists — otherwise that column prints N/A-GATED,
   never recomputed).
2. Aggregate rows: totals, top-10 practitioners by dollars, and the
   client-form gradient (as E16 rule).
3. Precinct cross-cut: per ward-44 DATA precinct (36), reduction dollars
   and top-3 practitioners by pin count.

## Deliverables
`attribution/analysis/machine-scorecard/`: `e21-scorecard.csv`,
`e21-client-form-gradient.csv`, `e21-precinct-crosscut.csv`, `e21-close.md`
(A0 first; join keys; the N/A-GATED rule; determinism note), manifest row
E21-SCORECARD appended.

## Acceptance
ANALYSIS-CLEAN (all CSVs; determinism byte-identical re-run) |
INPUT-MISSING-STOP | ANAL-BREACH-STOP.

## Walls (verbatim)
Facts only; no characterization of any person; gift-window linkage used
ONLY as already gated (no new pairing decisions); owner strings verbatim;
no git commits; no deletions; off-manifest findings REPORTED.

## Cost gate
GOAT-billed cmd lane, session persisted. Turn cap: 25.
