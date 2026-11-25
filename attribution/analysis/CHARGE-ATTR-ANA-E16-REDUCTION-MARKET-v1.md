# CHARGE-ATTR-ANA-E16-REDUCTION-MARKET-v1 — practitioner/agent concentration & client-form analysis (compute-only, gated inputs)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Purpose
Measure the structure of the reduction market itself: practitioner
concentration, client-form gradients, repeat relationships. Facts only.

## Inputs (A0 sha-verify each; absent input = STOP-and-report, never hunt)
- `attribution/analysis/portfolio-geography/practitioner_geography.csv`
  (528 practitioners, 27,818 owner-string joins)
- The gated appeal outcome rows: `dossier-2e/dossier-work/d-ownership/
  appeal_reductions.csv` (405,582 rows, sha `525c5ef3…` per the
  LINKAGE-GRAPH INPUTS table — use that exact table)
- Owner strings: `dossier-2e/dossier-work/d-ownership/owner_year.csv`
  (407,797 rows, sha `ba217009…`) and
  `attribution/behavior/practitioner_by_owner.csv` (96,901 rows, sha
  `51239c05…`) — AMENDMENT-1 A3: named explicitly; practitioner_geography
  is a rollup and cannot serve specs 1/3
- `~/miniconda/bin/python` (numpy available; default python3 is NOT)

## Analysis spec (compute verbatim; no interpretation prose)
1. **Concentration**: certified reduction dollars and pin counts per
   practitioner-of-record; shares of the top 1/5/10/20; HHI on practitioner
   dollar shares. Print the full table.
2. **Client-form gradient**: per client form (trust / LLC-family /
   individual / other — classification by verbatim owner-string pattern
   ONLY, rules stated in the close), the count of appeal events, mean and
   median certified reduction dollars, win/flat/loss counts. AMENDMENT-1
   A2: win/flat/loss derivation is pinned — per appeal event, certified
   value vs mailed value within the same unit: certified < mailed = WIN,
   equal = FLAT, greater = LOSS; no external outcome-label column exists
   (appeal_reductions has none).
3. **Repeat relationships**: distinct practitioner-client pairs with >=2
   distinct years and >=2 distinct pins; top 20 pairs with counts.
4. Every figure carries its n. Empty cells print as 0/EMPTY, never implied.

## Deliverables
`attribution/analysis/reduction-market/`: `e16-concentration.csv`,
`e16-client-form-gradient.csv`, `e16-repeat-pairs.csv`,
`e16-close.md` (A0 first: git HEAD + status; then method-notes: exact
classification rules, join keys, determinism note), one
`attribution/analysis/wave-manifest.csv` row appended (AMENDMENT-1 A5: pinned wave-manifest path; create with the dossier-2e/slices/source_manifest.csv column schema if absent).

## Acceptance
ANALYSIS-CLEAN (all four CSVs; every figure reproducible from the named
inputs; determinism: clean-dir re-run byte-identical) | INPUT-MISSING-STOP |
ANAL-BREACH-STOP.

## Walls (verbatim)
Facts only: no characterization of any practitioner, client, or official;
owner strings verbatim; no name inference beyond the stated pattern rules;
no git commits; no deletions; off-manifest findings REPORTED, never acted
on. Boundary wall: nothing here touches any elected official's personal
record — the appeal data is parcel-and-firm level only.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 25.
