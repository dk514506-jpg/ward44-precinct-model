# CHARGE-ATTR-ANA-E22-RENTTAX-ECOLOGICAL-v1 — appeal success vs ACS gross rent, block-group panel (compute-only, ECOLOGICAL-ASSOCIATION)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Purpose
Test, at block-group granularity, the association between appeal success /
effective tax rate and ACS median gross rent, with building-value, age, and
class controls. Ships as ECOLOGICAL-ASSOCIATION — per the principal's
ruling, this is NOT evidence about any individual landlord, and the close
must carry that wall verbatim.

## Inputs (A0 sha-verify; absent = STOP-and-report)
- Per-parcel certified vs mailed values + certified dollars: the gated
  appeal-reduction source named in the LINKAGE-GRAPH charge INPUTS section
- Geography: `attribution/analysis/portfolio-geography/pip_audit.csv`
  (precinct assignment; APPROX-BOUNDARY rows carry their flag into the
  analysis and are counted separately, never silently merged)
- ACS: gated stage-4 acs_*.json block-group files (`verified/stage-4/`,
  sha-pinned in the stage-4 manifest) — median gross rent per block group
- Controls: `attribution/captures/e13-reschar-ward-universe.csv`
  (char_yrblt, class, char_apts) and `e14-commval-ward-universe.csv`
  (finalmarketvalue) joined by pin
- `~/miniconda/bin/python` (numpy; statsmodels if present — A0 probe; if
  absent, numpy-only OLS with the formula stated in the close)

## Analysis spec (compute verbatim)
1. Block-group panel: per block group — n parcels, appeal-success rate
   (share with certified < mailed), mean mailed-to-certified ratio, mean
   effective rate proxy (certified dollars / value), ACS median gross rent,
   mean building age, class mix shares, mean market value.
2. Correlations (Pearson + Spearman, n stated): rent vs appeal-success;
   rent vs effective-rate; rent vs certified-value (the value control,
   printed FIRST).
3. Controlled OLS: rent ~ certified-value + age + class-shares +
   appeal-success (and the effective-rate variant); coefficients, SEs, n,
   R^2 printed verbatim.
4. Sensitivity: repeat 2-3 with APPROX-BOUNDARY parcels excluded vs
   included — both printed. AMENDMENT-1 A6: any parcel with blank
   certified/mailed/rent values counts in an explicit BLANK bucket per
   column and is excluded from that column's statistics (never zero-filled,
   never silently dropped; the close prints each BLANK count).
5. Ward-44-only and citywide-in-universe variants both printed.

## Deliverables
`attribution/analysis/renttax-ecological/`: `e22-blockgroup-panel.csv`,
`e22-correlations.csv`, `e22-ols.csv`, `e22-sensitivity.csv`, `e22-close.md`
(A0 first; the ECOLOGICAL-ASSOCIATION wall VERBATIM: "a block-group
correlation is not evidence about any individual landlord"; confound
statement: assessments positively track value — the confound lives in the
post-appeal effective rate; determinism note), `attribution/analysis/wave-manifest.csv` row appended (AMENDMENT-1 A5: pinned wave-manifest path; create with the dossier-2e/slices/source_manifest.csv column schema if absent) id E22-RENTTAX.

## Acceptance
ANALYSIS-CLEAN (all CSVs; determinism byte-identical re-run) |
INPUT-MISSING-STOP | ANAL-BREACH-STOP.

## Walls (verbatim)
ECOLOGICAL-ASSOCIATION ONLY — no causal language anywhere in outputs; no
landlord-level claims; per-landlord rent behavior is NOT testable from
public data (declared limit, printed in the close); no git commits; no
deletions; off-manifest findings REPORTED.

## Cost gate
GOAT-billed cmd lane, session persisted. Turn cap: 30.
