# CHARGE-ATTR-CAP-TIF-PDFS-v1 — targeted TIF attachment PDF capture + text (pure capture, download lane)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## PRECONDITION (hard)
Selection consumes LAWSON-RECORD D1's mechanical address extraction:
`attribution/analysis/lawson-record/dealings_map.csv` (GATED PASS required).
FIRST ACTION: verify that file exists AND its sha256 matches the gated close
`attribution/analysis/lawson-record/close-lawson-record.md`; missing or
mismatch = PRECONDITION-FAIL-STOP.

## Discovery basis (pinned)
- E6 (gated 9d43338): 318 redevelopment agreements; attachments carry direct
  blob PDF URLs (`attribution/captures/e6-attachment-links.csv`, 1,006
  links, columns recordNumber/fileName/attachmentType/path); attachment
  content is NOT full-text indexed by the eLMS API — PINs may appear inside
  PDF text only. The scout's probe read feed/metadata documents only; no
  PDF bytes have been fetched by any seat to date.
- Selection rule (MECHANICAL, printed): from dealings_map.csv take rows
  where `address_parse_ok` is true AND the extracted address triple matches
  a cluster address (triple match against
  `attribution/analysis/cluster-portfolio/cluster_portfolio.csv` address
  keys parsed to the same triple shape, per LAWSON-RECORD R2's
  normalization map). For each matched recordNumber, download the
  attachments listed for it in e6-attachment-links.csv.
- Hard cap: 100 PDFs (largest recordNumbers first if over).

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Capture spec (execute verbatim)
1. Download each selected PDF to `attribution/captures/tif-pdfs/<recordNumber>-<fileName>`
   (fileName sanitized to [A-Za-z0-9._-]); sequential, 1s spacing; verify
   each file begins with %PDF (a non-PDF response is recorded kind=BADRESPONSE,
   never kept as a PDF).
2. Retry: one @15s, one @60s; third failure = kind=FAILED with the blocker.
3. Text extraction: `pdftotext` (poppler) if available, else python
   pypdf; extracted text to `attribution/captures/tif-pdfs-text/<recordNumber>.txt`
   (RECOMMENDED-3 append semantics: a recordNumber with multiple attachments
   appends per file, each append preceded by a `=== <fileName> ===` marker
   line, so multi-attachment records stay attributable).
4. PIN census: scan each text for PIN patterns — `\d{2}-\d{2}-\d{3}-\d{3}`
   and bare `\d{14}` — output `attribution/captures/tif-pdfs-pins.csv`:
   `recordNumber,file,match_verbatim,normalized_pin14` (normalized = digits
   only). Matches are CANDIDATE PINs (mechanical extraction), never asserted
   assignments.
5. No interpretation, no characterization; PIN matches ship as columns.
6. If pdftotext/pypdf unavailable: extract nothing, record kind=NOTOOL per
   file, report — never substitute an online service.

## First action (A0 baseline)
Close file (`attribution/captures/tif-pdfs-close.md`): git HEAD + full
`git status --short` + precondition verification + the selected-record list
with its derivation FIRST.

## Checkpoint blocks (after every 20 PDFs)
Downloaded/total, BADRESPONSE/FAILED counts, T1 lines (`usage-turns:`,
`usage-estimate:`), burn-rate CAP-BREACH-STOP.

## Census
- sha256 of pins CSV + text dir aggregate sha (file count + total bytes);
  PDF count by kind (OK/BADRESPONSE/FAILED); PIN match counts by pattern;
  distinct normalized_pin14 count (informational).
- Source manifest row appended to `attribution/captures/tifpdfs-source-manifest.csv`
  (schema as `dossier-2e/slices/source_manifest.csv`): row id TIFPDF-CAP,
  scope ELMS-ATTACHMENTS, dataset_id api.chicityclerkelms.chicago.gov blob,
  endpoint, fields, chunk_count, captured_at, files, sha256, row_count.

## Acceptance (verdict vocabulary)
TIFPDF-CAPTURE-CLEAN (all selected PDFs downloaded or explicitly
BADRESPONSE/FAILED with blockers; every downloaded file %PDF-verified; PIN
census complete; cap respected) | PRECONDITION-FAIL-STOP | DECLARED-GAP |
CAP-BREACH-STOP.

## SHARED RULES (verbatim)
Write-first cadence after every 20 PDFs; batch shell per turn (downloads
sequential, 1s spacing); no exploration beyond the named blob host and
files; do not tidy anything outside attribution/captures/ (except the
source-manifest append); no git commits; no deletions; off-manifest
findings REPORTED, never acted on; checkpoints are the resume surface.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 35.
