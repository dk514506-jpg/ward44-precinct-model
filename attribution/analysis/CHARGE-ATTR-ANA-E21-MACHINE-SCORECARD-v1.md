# CHARGE-ATTR-ANA-E21-MACHINE-SCORECARD-v1 — practitioner outcome × client-form × geography × gift-window composite (compute-only)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Purpose
A single computed table joining what the gated estate already measures:
practitioner outcome rates, client form, precinct geography, and the
gated gift-window counts. Every cell a counted fact; no prose.

## Inputs (A0 sha-verify; absent = STOP-and-report)
- Practitioner outcomes: `dossier-2e/dossier-work/d-ownership/
  appeal_reductions.csv` (405,582, sha `525c5ef3…`); practitioner map:
  `attribution/behavior/practitioner_by_owner.csv` (96,901, sha
  `51239c05…`) + `owner_year.csv` (407,797, sha `ba217009…`) — AMENDMENT-1
  A3/A4: named explicitly. Practitioner-to-pin-to-precinct chain is pinned:
  owner strings -> owner_year pin10s ->
  `attribution/analysis/cluster-portfolio/pin10_cluster_map.csv` (5,133) ->
  `pip_audit.csv` BY `cluster_id` (pip_audit is cluster-granular, it has NO
  pin10 column — the chain runs through the cluster map, never directly)
  -> precinct_id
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
   client-form gradient (as E16 rule, including A2's pinned win/flat/loss
   derivation: certified < mailed = WIN, equal = FLAT, greater = LOSS).
3. Precinct cross-cut: per ward-44 DATA precinct (36), reduction dollars
   and top-3 practitioners by pin count.

## Deliverables
`attribution/analysis/machine-scorecard/`: `e21-scorecard.csv`,
`e21-client-form-gradient.csv`, `e21-precinct-crosscut.csv`, `e21-close.md`
(A0 first; join keys; the N/A-GATED rule; determinism note), `attribution/analysis/wave-manifest.csv` row appended (AMENDMENT-1 A5: pinned wave-manifest path; create with the dossier-2e/slices/source_manifest.csv column schema if absent) id E21-SCORECARD.

## Acceptance
ANALYSIS-CLEAN (all CSVs; determinism byte-identical re-run) |
INPUT-MISSING-STOP | ANAL-BREACH-STOP.

## Walls (verbatim)
Facts only; no characterization of any person; gift-window linkage used
ONLY as already gated (no new pairing decisions); owner strings verbatim;
no git commits; no deletions; off-manifest findings REPORTED.

## Cost gate
GOAT-billed cmd lane, session persisted. Turn cap: 25.
