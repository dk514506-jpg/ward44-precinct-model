# CHARGE-ATTR-CAP-D2-EXTRACT-v1 — D-2 donor table extraction from the gated ISBE PDFs (pure capture, local tool only)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Scope
Text-extract the four gated D-2 PDFs into structured contributor CSVs. Two
of the four PDFs are the incumbent committee's (Friends of Bennett Lawson,
committee 38699) — THOSE are the extraction targets. The other two belong to
"Friends for Lawson" (18257, Huntley IL — a different Lawson, gate-flagged);
extract them into their own clearly-labeled files (symmetry/completeness)
but they are NOT incumbent data and never mix with 38699 output.

## Inputs (A0 sha-verified against the ISBE gate commit de50bc0 census)
- `attribution/captures/isbe-filings/38699-2026-04-01_2026-06-30-d2.pdf` (ba3d2589b6c4…)
- `attribution/captures/isbe-filings/38699-2026-07-01_2026-09-30-d2.pdf` (da165f876553…)
- `attribution/captures/isbe-filings/18257-2026-04-01_2026-06-30-d2.pdf` (7d6e44fb1e32…)
- `attribution/captures/isbe-filings/18257-2026-07-01_2026-09-30-d2.pdf` (d96376f29766…)
Tool: `/usr/bin/pdftotext` EXISTS on this host (gate-verified; the
"absent" claim by an earlier seat was wrong — cite, don't re-probe).
A pdftotext failure at A0 = TOOL-FAILED-STOP, never an online substitute.

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Extraction spec (execute verbatim)
1. `pdftotext -layout` each PDF to
   `attribution/captures/isbe-d2-text/<committee_id>-<period>.txt` (raw text
   kept verbatim — the audit surface).
2. Parse the itemized-contribution tables into
   `attribution/captures/isbe-d2-contributors.csv` with columns:
   `committee_id,period,filer_name_verbatim,donor_name_verbatim,donor_address_verbatim,employer_verbatim,occupation_verbatim,amount,date_received,aggregate_by_donor,page_no,parse_ok,raw_line`.
   Parse rules: fields verbatim as printed (never normalized, never
   name-cleaned); `parse_ok=0` rows carry the raw_line verbatim and are
   counted, never dropped or repaired; multi-line entries kept as printed
   with their raw_line. The PDF's own column headers are quoted verbatim in
   the close file as the PARSE SPEC (skill ruling) before any row is trusted.
3. Reconciliation cross-check (mandatory): per PDF, compare the parsed
   contributions sum vs the report's own printed totals (contributions
   this period / balance lines) — print BOTH figures verbatim and the
   delta. A mismatch is reported, never tuned (skill law).
4. Census: row counts per PDF/page; sum by amount; distinct donors;
   distinct employers; rows with employer blank vs filled (counts);
   parse_ok=0 count; sha256 of every deliverable.
5. Output files (one set per committee, never mixed):
   `isbe-d2-38699-contributors.csv`, `isbe-d2-18257-contributors.csv`
   (plus the combined census table
   `isbe-d2-extract-census.csv` keyed by committee_id+period).
6. No donor analysis, no name normalization, no geocoding, no
   characterization — extraction and census only (the join into the owner
   universe is a later staged analysis; this charge stops at tables).

## First action (A0 baseline)
Close file (`attribution/captures/isbe-d2-close.md`): git HEAD + full
`git status --short` + the four input sha verifications + the pdftotext
availability check FIRST.

## Checkpoint blocks
After each PDF: pages parsed, rows so far, parse_ok=0 count, T1 lines
(`usage-turns:`, `usage-estimate:`), burn-rate CAP-BREACH-STOP.

## Acceptance (verdict vocabulary)
D2-EXTRACT-CLEAN (all four PDFs text-extracted; PARSE SPEC quoted from the
PDFs' own headers; per-PDF reconciliation both-figures-verbatim with delta;
parse_ok=0 rows carried; censuses complete; committee files unmixed) |
TOOL-FAILED-STOP | PARSE-SPEC-AMBIGUOUS (table structure not cleanly
recoverable from text layout — report with the raw text excerpt, never
guess) | CAP-BREACH-STOP.

## SHARED RULES (verbatim)
Write-first cadence after each PDF; batch shell per turn; no network probes;
no exploration beyond the four named PDFs and pdftotext; do not tidy
anything outside attribution/captures/ (except the source-manifest append);
no git commits; no deletions; off-manifest findings REPORTED, never acted
on; checkpoints are the resume surface.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 15.

## AMENDMENT-1 (continuation, 2026-11-25)
- Turn cap raised 15 → 30. First seat completed the EXTRACTION leg only:
  all four PDFs text-extracted to `attribution/captures/isbe-d2-text/`
  (`pdftotext` v24.02.0 verified at A0). RESUME CONTRACT: FIRST ACTION after
  A0 = sha256-verify the four text files (re-extract only on mismatch);
  extraction leg is DONE, never re-run. The discovered block-structure fact
  is pre-pinned: D-2 blocks never split across pages — parse per-page blocks
  directly, do not re-derive. Remaining budget: parse-spec quote from the
  PDFs' own headers → parser → per-PDF reconciliation vs printed totals
  (both figures verbatim + delta) → census → committee-separated CSVs →
  close. All other terms verbatim.
