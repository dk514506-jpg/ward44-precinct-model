# CHARGE-ATTR-ANA-E18-FINE-GAP-v1 — fine-recovery gap decomposition (compute-only)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Purpose
Decompose the measured gap between violation events, fines imposed (median
$0 across 8,713 rows; gross $5,730,010) and administrative costs, by code
and year. Pure arithmetic on gated data.

## Inputs (A0 sha-verify; absent = STOP-and-report)
- `attribution/captures/e15-ordinance-violations-ward44.csv` (8,713 rows,
  sha `64f52de9…`)
- `~/miniconda/bin/python`

## Analysis spec (compute verbatim)
1. Imposed-fine distribution: full histogram (deciles + zero-count +
   blank-count); admin_costs same.
2. Per `violation_code` (top 20 by n): n, imposed_fine median/sum,
   admin_costs median/sum, Liable share.
3. Per year: same four figures, 2000-2026.
4. Liable-vs-rest: imposed_fine and admin_costs distributions for
   disposition=Liable rows vs all others (two separate histograms).
5. All blanks counted as BLANK, never zero-filled; every figure carries n.

## Deliverables
`attribution/analysis/fine-gap/`: `e18-fine-distribution.csv`,
`e18-by-code.csv`, `e18-by-year.csv`, `e18-liable-vs-rest.csv`,
`e18-close.md` (A0 first; determinism note), `attribution/analysis/wave-manifest.csv` row appended (AMENDMENT-1 A5: pinned wave-manifest path; create with the dossier-2e/slices/source_manifest.csv column schema if absent) id E18-FINEGAP.

## Acceptance
ANALYSIS-CLEAN (all CSVs; determinism byte-identical re-run) |
INPUT-MISSING-STOP | ANAL-BREACH-STOP.

## Walls (verbatim)
Facts only: counts and dollar sums; no characterization of respondents,
departments, or officials; respondent names never appear in outputs; no git
commits; no deletions; off-manifest findings REPORTED.

## Cost gate
GOAT-billed cmd lane, session persisted. Turn cap: 15.
