# CHARGE-ATTR-ANA-E17-ENFORCEMENT-OUTCOMES-v1 — ward-44 code-enforcement outcome accounting (compute-only)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Purpose
Publishable enforcement-outcome accounting: issuance vs adjudication vs
monetary outcome for ward 44, all-time, cross-cut by building attributes.

## Inputs (A0 sha-verify each; absent = STOP-and-report)
- `attribution/captures/e15-ordinance-violations-ward44.csv` (8,713 rows,
  sha `64f52de9…`)
- `attribution/captures/e13-reschar-ward-universe.csv` (83,588 rows) — for
  building age (`char_yrblt`) and condition (`cdu`, `char_repair_cnd`) via
  address/pin linkage ONLY where the join is exact; non-joined rows count
  as UNJOINED, never imputed
- `verified/stage-5/R1-311.csv` (652 Building Violation complaints) — for
  the complaint-vs-enforcement counts comparison
- `~/miniconda/bin/python`

## Analysis spec (compute verbatim)
1. Outcome ledger: counts per `case_disposition` (verbatim values); fines
   imposed (n, median, sum) and admin_costs (n, median, sum); rows with
   blank disposition counted as BLANK.
2. Dispositions by year (2000-2026 annual matrix) and by `violation_code`
   (top 20 codes by count, each with its disposition mix).
3. Join-rate census: % of violation rows joined to E13 attributes (exact
   address/pin); the joined subset's disposition mix by building-age decile
   and condition class. Unjoined rows counted, never dropped silently.
4. Complaints vs enforcement: 24-month complaint count (652) vs 24-month
   enforcement events (102) — both printed with their windows.

## Deliverables
`attribution/analysis/enforcement-outcomes/`: `e17-outcome-ledger.csv`,
`e17-by-year.csv`, `e17-by-code.csv`, `e17-joined-attributes.csv`,
`e17-close.md` (A0 first; join-rule notes; determinism note), `attribution/analysis/wave-manifest.csv` row appended (AMENDMENT-1 A5: pinned wave-manifest path; create with the dossier-2e/slices/source_manifest.csv column schema if absent) id E17-ENFORCE.

## Acceptance
ANALYSIS-CLEAN (all CSVs reproducible; determinism re-run byte-identical) |
INPUT-MISSING-STOP | ANAL-BREACH-STOP.

## Walls (verbatim)
Facts only: dispositions and fines as raw counts; NO characterization of
any respondent, department, or official; respondent names never appear in
analysis outputs (id-level only); no git commits; no deletions; off-manifest
findings REPORTED.

## Cost gate
GOAT-billed cmd lane, session persisted. Turn cap: 25.
