# STAGE 2b MANIFEST — BCH per-precinct extraction from official canvass PDF (locked 2026-11-23)

## Input (pinned)
- E5-proc-2024-03-19-bch.pdf (verified/stage-2/, sha 23487352039cd94b6c3551af3fd1005ac5f97b12623aff413d0a0687920987c4)
  Official March 19 2024 canvass: "Amending the Real Estate Transfer Tax" (Bring Chicago Home).

## Method
1. Extract text with pdftotext -layout (poppler; check availability, else ~/miniconda pip pdfplumber).
2. Locate the precinct tabulation for Ballot Question 1. Ward 44 = rows for wards 44,
   precincts 01-21. Each row: precinct label, registered, ballots, Yes, No.
3. CROSS-CHECK (mandatory): citywide totals must equal Yes 169,492 / No 184,890
   (47.83% / 52.17%) and 1291/1291 precincts. If parsed totals differ, report the
   parsed value and the difference — never tune.
4. Output tables/bch_2024_precincts.csv:
   columns: ward,precinct,ward_precinct,registered,ballots,yes,no,ballots_reported
   - ward_precinct = ward*1000+precinct zero-padded 5-digit (44001...)
   - ALL 1291 city precincts OR ward-44-only? Extract ALL wards if the parse is
     uniform; if effort explodes, W44 + citywide totals suffice — report choice.

## Acceptance
- citywide cross-check passes or discrepancy reported verbatim
- W44: 21 rows, Yes+No <= ballots; registered/ballots plausible
- deliverables/S2b-census.md: method, extraction fidelity notes, sha256 of CSV
- close marker: last line `S2B-OK`
