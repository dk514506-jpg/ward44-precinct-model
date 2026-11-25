# e18-close — LABELED RESCUE close (orchestrator-written)

**Verdict: ANALYSIS-CLEAN** — all four CSV deliverables plus the build script
were complete at disk when the seat cap-killed at turn 15 (close file
unwritten; seat's own log confirms determinism held in its two runs).
Per the close-leg rescue law the orchestrator completes the close; no second
seat spin. OFF-MANIFEST NOTE (reported): the seat's per-charge manifest
phrase was superseded by AMENDMENT-1 A5 — the manifest row is appended to
`attribution/analysis/wave-manifest.csv` as `E18-FINEGAP`.

## A0 baseline (recorded at gate)
- Inputs: `attribution/captures/e15-ordinance-violations-ward44.csv`
  (8,713 rows, sha `64f52de9…`) — the sole input, single-table arithmetic.

## Gate verification (orchestrator)
1. **Determinism**: build script re-run by the orchestrator (miniconda
   python, exit 0) — all four CSVs byte-identical pre/post. MATCH.
2. **Leakage**: no output CSV header contains a respondent/name column;
   dispositions only. PASS.
3. Blanks counted, not zero-filled (`BLANK` year row present; `median_usd`
   = NA where undefined). PASS.

## Measured results (raw counts; every figure from the CSVs)
- **4,381 of 8,713 events (50.3%) impose a $0 fine**; 4,385 impose $0 admin
  costs. The median-$0 finding decomposes: half the enforcement pipeline
  ends in no monetary outcome at all.
- Liable cohort: the $200 fine is the mode (1,218 events, $243,600); $0
  fines even among Liable = 8. Non-Suit/Not Liable/Continuance cohorts
  median $0 throughout.
- **By year: the fine pipeline mirrors the enforcement collapse** — 2025:
  56 events, $22,900 gross; 2026: 44 events, $1,000 gross (median $0, admin
  $80 ward-wide). 28-year series in `e18-by-year.csv`.
- `e18-by-code.csv`: per-code fine/admin/liability mix (top 20 codes).
- `e18-liable-vs-rest.csv`: full histograms, Liable vs all other
  dispositions, per metric.

## Deliverables (sha-verified, byte-identical re-run)
`e18-fine-distribution.csv`, `e18-by-code.csv`, `e18-by-year.csv`,
`e18-liable-vs-rest.csv`, `build_fine_gap.py`, this close, wave-manifest row
`E18-FINEGAP`.

## Walls held
Facts only; counts and dollar sums; no characterization of respondents,
departments, or officials; respondent names absent from every output.
