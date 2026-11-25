# CHARGE-ATTR-ANA-E19-CONDITION-TRANSITIONS-v1 — E13 longitudinal condition panel (compute-only)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Purpose
Use the 28-year E13 snapshot panel to measure condition-transition dynamics
per pin, crossable against ownership-change and permit events. Empirical
result, not narrative.

## Inputs (A0 sha-verify; absent = STOP-and-report)
- `attribution/captures/e13-reschar-ward-universe.csv` (83,588 rows; year
  snapshots per pin; cdu, char_repair_cnd, char_renovation, char_yrblt)
- Ownership-change events: the owner_year sequence source named in the
  LINKAGE-GRAPH charge INPUTS section (sha-pinned there)
- Permit events: `attribution/captures/e5-permits-ward44.csv` (AMENDMENT-1
  A1: pinned directly — sha `554c8289…`; the LINKAGE-GRAPH INPUTS table has
  no E5 row)
- `~/miniconda/bin/python`

## Analysis spec (compute verbatim)
1. Panel census: pins with >=5, >=10, >=20 year-snapshots; snapshot year
   coverage table (structural absence per the E13 gate note — never
   interpolated).
2. Transition matrix: per pin, consecutive-snapshot cdu transitions
   (from x to y, counts); same for char_repair_cnd. Report the full matrix.
3. Transition timing vs events (AMENDMENT-1 A6: every cell carries its n;
  rows with no event data count in a PINS-NO-EVENTS bucket, never blended): for each pin whose cdu changed class between
   consecutive snapshots, the year of change; distance (in years) to the
   nearest ownership-change event year and nearest permit-event year, where
   events exist (PINS-WITH-EVENTS vs PINS-WITHOUT-EVENTS as separate
   columns — no imputation for pins lacking event data).
4. Renovation timing: char_renovation first-Yes year per pin; count of
   renovation onsets per year.

## Deliverables
`attribution/analysis/condition-transitions/`: `e19-panel-census.csv`,
`e19-cdu-transition-matrix.csv`, `e19-repair-transition-matrix.csv`,
`e19-transition-event-timing.csv`, `e19-renovation-onsets.csv`,
`e19-close.md` (A0 first; exact join keys; determinism note), `attribution/analysis/wave-manifest.csv` row appended (AMENDMENT-1 A5: pinned wave-manifest path; create with the dossier-2e/slices/source_manifest.csv column schema if absent) id E19-CONDTRANS.

## Acceptance
ANALYSIS-CLEAN (all CSVs; determinism byte-identical re-run) |
INPUT-MISSING-STOP | ANAL-BREACH-STOP.

## Walls (verbatim)
Facts only; owner strings verbatim; no characterization; structural absence
is recorded, never interpolated; no git commits; no deletions; off-manifest
findings REPORTED.

## Cost gate
GOAT-billed cmd lane, session persisted. Turn cap: 30.
