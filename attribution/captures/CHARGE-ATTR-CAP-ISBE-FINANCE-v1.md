# CHARGE-ATTR-CAP-ISBE-FINANCE-v1 — Illinois SBE campaign disclosure for ward-44 committees (browser-session capture)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Discovery basis (pinned)
- Source: Illinois State Board of Elections, elections.il.gov Campaign
  Disclosure (skill record): committee A-1 reports give contributor names,
  employers, amounts, dates for every committee in the race; FREE, no key.
  Committee lookup by numeric `CommitteeDetail.aspx?CommitteeID=<id>`
  (verified 200); per-report D-2 PDFs come through the CDPDFViewer session
  links — the site is browser-driven: a REAL-BROWSER seat lane (this is a
  fragile-session seat, split per the fan-out rule; no API-pattern seat may
  touch it).
- NO ward-44 committee roster exists on disk yet — this charge carries a
  bounded DISCOVERY phase (Phase A) before capture (Phase B). Off-roster
  findings are REPORTED, never acted on beyond the printed rule.

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Phase A — committee discovery (bounded)
1. On elections.il.gov, search committees whose name contains 'LAWSON' and
   separately 'LUCIANO' and separately 'WARD 44' / '44TH WARD' — bounded to
   these four query families, first 3 result pages each. Record every
   committee id, name, and address verbatim into
   `attribution/captures/isbe-committee-roster.csv`
   (`committee_id,committee_name,search_term,verbatim_address,source_url`).
2. Print the roster in the close file with counts per search term.
3. Selection rule for Phase B (MECHANICAL): all committees on the roster
   whose name or address contains 'LAWSON' (the incumbent's committee(s)),
   PLUS any committee whose name contains 'LUCIANO' (the principal's
   campaign committee — captured for completeness so the record is
   symmetric). Cap: 10 committees; if more match, take the first 10 by
   committee_id ascending and report the overflow count.

## Phase B — filing capture (per selected committee)
1. Visit the committee's CommitteeDetail page; save the full HTML verbatim
   to `attribution/captures/isbe-filings/<committee_id>-detail.html`.
2. Enumerate available filed reports (period type, period, filed date,
   link) into `attribution/captures/isbe-filing-index.csv`
   (`committee_id,report_type,period,period_start,period_end,filed_date,link_text,link_url,pdf_saved`).
3. Download each D-2 (itemized contributions) PDF for the CURRENT filing
   period and the TWO prior periods per committee (bounded: max 3 PDFs per
   committee, max 30 total) to
   `attribution/captures/isbe-filings/<committee_id>-<period>-d2.pdf`,
   recording pdf_saved=true/false in the index. NEVER purchase or login;
   public links only.
4. Retry: one @15s, one @60s per download; failure = index row
   pdf_saved=false with the blocker in a `note` column — never silently
   skipped.
5. No donor analysis, no name normalization, no interpretation — capture
   and index only.

## First action (A0 baseline)
Close file (`attribution/captures/isbe-close.md`): git HEAD + full
`git status --short` FIRST.

## Checkpoint blocks (after each committee)
Committees done/selected, PDFs saved/failed, T1 lines (`usage-turns:`,
`usage-estimate:`), burn-rate CAP-BREACH-STOP at the next committee boundary.

## Census
- sha256 of roster + index CSVs; committee counts per search term; selected
  count; PDFs saved/failed by committee; periods covered per committee
  (a YEAR-COVERAGE table: every period CAPTURED / NOT-SAVED / NOT-OFFERED /
   OUTSIDE-WINDOW — AMENDMENT-1(a): a fourth state for periods the site
   offers but that fall outside the current-plus-two-prior window, so
   site-side offering is never read as absence).
- Source manifest row appended to
  `attribution/captures/isbe-source-manifest.csv` (schema as
  `dossier-2e/slices/source_manifest.csv`): row id ISBE-CAP, scope
  SBE-DISCLOSURE, dataset_id elections.il.gov, endpoint, fields,
  chunk_count, captured_at, files, sha256, row_count.

## Acceptance (verdict vocabulary)
ISBE-CAPTURE-CLEAN (roster built from the four bounded query families;
selection rule applied as printed; index complete; every PDF row
pdf_saved true or false-with-blocker; no purchases/logins) |
DISCOVERY-EMPTY (a query family returns no committees — a measured result,
reported, never padded) | DECLARED-GAP | CAP-BREACH-STOP.

## SHARED RULES (verbatim)
Write-first cadence after each committee; batch shell per turn where the
browser lane allows; no exploration beyond elections.il.gov and the named
files; do not tidy anything outside attribution/captures/ (except the
source-manifest append); no git commits; no deletions; off-manifest
findings REPORTED, never acted on; checkpoints are the resume surface.

## Cost gate (AMENDMENT-1(b))
GOAT-billed REAL-BROWSER seat lane, session persisted (--no-session
prohibited). Turn cap: 40.

## AMENDMENT-1 (judge folds, 2026-11-25)
(a) YEAR-COVERAGE fourth state OUTSIDE-WINDOW added above.
(b) Cost-gate lane wording: REAL-BROWSER seat lane (fragile-session lane per
the fan-out rule), not the generic cmd lane.

## AMENDMENT-2 (continuation, 2026-11-25)
- Turn cap raised 40 → 80: the first seat exhausted 40 turns establishing the
  session mechanics without reaching Phase A. Its finding is pre-pinned here:
  committee detail pages are reachable; per-report D-2 PDFs come through
  CDPDFViewer session links that trigger a download — do NOT re-derive this;
  drive the browser session directly to the download and verify PDF bytes
  (%PDF header) per file. Turn budget: Phase A bounded discovery <= 15 turns,
  Phase B capture the remainder.
- All other terms verbatim. Session persisted; judge-cleared shas unchanged.
