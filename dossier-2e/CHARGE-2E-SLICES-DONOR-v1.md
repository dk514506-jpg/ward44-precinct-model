---
charge_id: CHARGE-2E-SLICES-DONOR-v1
supersedes: CHARGE-2E-PARCEL-SLICES-v1 (combined charge SPLIT by principal
  direction 2026-11-24: one charge was too large for one seat's turn budget;
  this file carries the donor-relevant captures; context layers moved to
  CHARGE-2E-SLICES-CONTEXT-v1)
subject: Bulk ward-scoped property slices — donor-relevant captures (pre-staging
  reference material for CHARGE-2E-DONOR-DOSSIER-v2)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directives 2026-11-24 — bulk retrieval as
  reference material; split oversized charges into smaller pieces
addressee_seat: retrieval seat, deepseek/deepseek-v4.1-flash, cmd -p --yolo lane,
  session PERSISTED, --max-turns 120
status: STAGED FOR DISPATCH (runs FIRST; context charge runs after its gate)
stage: /home/greenknight/ward44-model/dossier-2e
related_charge: /home/greenknight/ward44-model/dossier-2e/CHARGE-2E-DONOR-DOSSIER-v2.md
read_only_inputs:
  - /home/greenknight/ward44-model/tables/w44_parcels_stage8.csv

## PRIMARY OBJECTIVE

Capture the donor-relevant ward-scoped property datasets into dossier-2e/slices/
as hash-pinned reference material: SLICE-A Parcel Sales, SLICE-B Parcel
Addresses, SLICE-C PTAX-203, and SLICE-D historical recorder set (optional,
honest-skip allowed), all sliced to the in-ward pin10 universe, each capture
carrying its sha256 and a row/distinct-PIN census. A deliverable that returns
partial captures, unhashed captures, or captures not sliced to the ward PIN
universe fails this charge regardless of report quality.

## SECONDARY GOALS (dependency order)

- G1 SOURCE MANIFEST: before any capture, write slices/source_manifest.csv —
  columns: slice_id, dataset_id, endpoint, query_template, chunk_count,
  captured_at, file, sha256, row_count. One PRE-LOCK-PROBE row is permitted
  (<= 2 calls, $limit=1, field names only) per dataset; all substantive
  captures follow the manifest.
- G2 CAPTURES (donor-relevant slices, same PIN universe):
  - SLICE-A Parcel Sales: https://datacatalog.cookcountyil.gov/resource/wvhk-k5uv.csv
    $where pin10 IN (...) — chunked, <= 500 pin10 values per query. Fields of
    record: pin, sale_date, sale_price, doc_no, deed_type, seller_name,
    buyer_name, year, row_id.
  - SLICE-B Parcel Addresses: https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv
    same chunking. Fields of record: pin, pin10, year, owner_address_name,
    mail_address_name, prop_address_full, row_id. NOTE: multiple years per PIN —
    capture ALL rows for the PIN universe (history is part of the value).
  - SLICE-C PTAX-203: base dataset it54-y4c6 + companion dwt7-rycp (additional
    buyers), same chunking where a PIN field exists; if the PIN field name
    differs (PRE-LOCK-PROBE confirms), record the actual field in the manifest
    and slice on it. If a dataset cannot be sliced by PIN at all, declare it
    EMPTY with the named blocker — never substitute an unsliced full capture
    without recording the deviation.
  - SLICE-D (optional) Historical recorder set 4f2q-h3b7, same chunking; skip
    with a declared gap if the row count/size makes it impractical, stating the
    measured size.
- G3 CENSUS + INTEGRITY: for each capture — total rows, distinct pin10s covered,
  rows whose pin10 is NOT in the in-ward universe (must be 0; if the source
  field is pin14, derive pin10 = first 10 digits and say so), duplicate row_id
  count, sha256. Write slices/census.md with these numbers per slice.
- G4 CLOSE REPORT: dossier-2e/slices/close-report-slices.md — per-goal
  DONE/NOT-DONE, the census table, every declared gap with its named blocker,
  ambiguities encountered. The seat does NOT write cost (orchestrator reads the
  session ledger).

## RULING CONTEXT (do not reopen)

- Sources are free public Socrata endpoints only. No login, no paid tier, no
  document-image purchases.
- The seat writes ONLY inside /home/greenknight/ward44-model/dossier-2e/slices/.
  The ward44-model inputs are read-only. The seat never runs git.
- 2026-11-24 orchestrator probes already confirmed SLICE-A and SLICE-B field
  names — figures are pre-computed; do NOT re-derive them, cite them.
- This charge does NO roster work, NO donor work, NO joining, NO analysis. It
  is a pure capture stage; the consumer is the amended main charge.
- Context layers are a SEPARATE charge (CHARGE-2E-SLICES-CONTEXT-v1) — do not
  capture them here, do not write into slices/context/.

## ACCEPTANCE (each with falsifier)

- A1 each capture file exists at slices/, non-empty, and its sha256 is recorded
  in source_manifest.csv and reproduced by the orchestrator at gate. FALSIFIER:
  a manifest sha that does not reproduce; a missing capture.
- A2 every capture's pin10 set is a subset of the in-ward universe (census.md
  prints the derivation used). FALSIFIER: any row whose pin10 falls outside the
  universe; any slice whose distinct-pin10 count is 0 without a declared
  blocker.
- A3 chunking is complete: for each chunked dataset, the union of chunk queries
  covers the pin10 universe exactly once (census.md lists chunk_count and the
  per-chunk row counts summing to the total). FALSIFIER: a pin10 absent from
  every chunk; a pin10 present in two chunks' queries with divergent results
  unexplained.
- A4 field names in the captures match the manifest's declared fields; any
  field-name surprise discovered mid-capture is recorded as an ambiguity in the
  close report, never silently adapted. FALSIFIER: a manifest field absent from
  the capture header, or a capture header field absent from the manifest.
- A5 EMPTY slots stay EMPTY with reasons. FALSIFIER: any slot carrying a value
  the artifacts do not support.
- A6 no donor-related analysis, no roster construction, no context-layer
  capture, and no file outside slices/ is written by the seat. FALSIFIER: any
  file outside slices/ modified or created; any file inside slices/context/ .

## NON-GOALS

- No roster, no donations, no dossier, no editorial language, no joins to
  donors. The buyer/seller names are captured, never interpreted.
- No CRS recordings-portal queries (that is the main charge's G3c tier).
- No context-layer captures (separate charge).
- No git operations.

## DEFECT LEDGER

- D1: SLICE-B carries multiple years per PIN; row count may exceed naive
  expectations — the census distinguishes rows from distinct PINs.
- D2: PTAX-203's PIN field name is unverified (catalog probed, resource probe
  returned a format error 2026-11-24); the PRE-LOCK-PROBE resolves it, and a
  genuine unsliceable dataset is a declared gap, not a workaround.
- D3: Socrata rate limits or query-length caps may force smaller chunks; any
  deviation from the <= 500 chunk size is recorded in the manifest per chunk.
- D4: SLICE-D's 2011-2015 sets are large; skip-with-measured-size is a valid
  disposition, recorded as a declared gap with the measured size.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- pin10 universe = 5,230 values derived from tables/w44_parcels_stage8.csv
  (5,231 lines incl. header), pin10 column, deduplicated. Re-derive and print
  your count; if it differs from 5,230, report the measured value and the
  difference. Never tune to match.
- SLICE-A probe row (orchestrator, 2026-11-24): township_code 70 sale row,
  seller FALCON CALUMET AVE RENTAL LLC, buyer KAMM HOWARD REVOCABLE TRUST —
  cite, do not re-derive.
