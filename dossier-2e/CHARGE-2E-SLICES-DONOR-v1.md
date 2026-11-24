---
charge_id: CHARGE-2E-SLICES-DONOR-v1
supersedes: CHARGE-2E-PARCEL-SLICES-v1 (combined charge SPLIT by principal
  direction 2026-11-24 into FOUR charges: donor-core [this file], historical
  [CHARGE-2E-SLICES-HISTORICAL-v1], context, census); SLICE-D was moved OUT of
  this charge to the historical charge by principal ruling 2026-11-24 (four-way
  decomposition) so the optional set can never crowd out the mandatory captures
subject: Bulk ward-scoped property slices — donor-relevant captures (pre-staging
  reference material for CHARGE-2E-DONOR-DOSSIER-v2)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directives 2026-11-24 — bulk retrieval as
  reference material; split oversized charges into smaller pieces
addressee_seat: retrieval seat, deepseek/deepseek-v4.1-flash, cmd -p --yolo lane,
  session PERSISTED, --max-turns 100
status: STAGED FOR DISPATCH (runs FIRST of the four slice charges)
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
  columns: slice_id, scope(DONOR), dataset_id, endpoint, query_template,
  fields(capture header fields), chunk_count, captured_at, file, sha256,
  row_count. One PRE-LOCK-PROBE row is permitted (<= 2 calls, $limit=1, field
  names only) per dataset; all substantive captures follow the manifest. The
  fields column is what acceptance A4 checks; the scope column is the
  donor/context separation key.
- G2 CAPTURES (donor-relevant slices, same PIN universe):
  - SLICE-A Parcel Sales: https://datacatalog.cookcountyil.gov/resource/wvhk-k5uv.csv
    SOURCE FIELD IS pin (14-DIGIT), NOT pin10 (orchestrator-verified 2026-11-24;
    judge-confirmed). Query form: $where substring(pin,1,10) IN (...) — chunked,
    <= 500 values per query (judge-probe: 500-value substring query returns HTTP
    200, ~9.6KB URL; if a chunk fails, retry that chunk once at 250 values, and
    record the retry in the manifest). Fields of record: pin, sale_date,
    sale_price, doc_no, deed_type, seller_name, buyer_name, year, row_id.
    pin10 = first 10 digits of pin.
  - SLICE-B Parcel Addresses: https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv
    same chunking. Fields of record: pin, pin10, year, owner_address_name,
    mail_address_name, prop_address_full, row_id. NOTE: multiple years per PIN —
    capture ALL rows for the PIN universe (history is part of the value).
  - SLICE-C PTAX-203 (HOST CORRECTED 2026-11-24: Illinois EDP portal, NOT
    datacatalog.cookcountyil.gov — the cook-domain id 404s; orchestrator error
    recorded, judge-confirmed):
    https://illinois-edp.data.socrata.com/resource/it54-y4c6.csv
    (+ dwt7-rycp Additional Buyers, + ay2h-5hx3 Additional PINs)
    Pre-verified fields (orchestrator probe 2026-11-24): line_1_primary_pin
    (DASHED format e.g. 02-05-407-015 — normalize by stripping dashes to pin14,
    then pin10 = first 10), step_4_seller_name, step_4_buyer_name,
    line_11_full_consideration, line_5_instrument_type, date_recorded,
    document_number, line_1_county. Slice: $where line_1_county = 'Cook' AND
    substring(replace(line_1_primary_pin,'-',''),1,10) IN (...) chunked as
    SLICE-A. If replace()/substring() composition is rejected by the endpoint,
    fall back to capturing Cook-county rows filtered by the dashed PIN list and
    normalize at load, recording the deviation in the manifest.
  (SLICE-D historical recorder set was MOVED to CHARGE-2E-SLICES-HISTORICAL-v1
  by principal ruling 2026-11-24 — do not capture it here.)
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
- D2: RESOLVED AT AUTHORING 2026-11-24: PTAX-203's host and PIN field are now
  measured (illinois-edp.data.socrata.com, line_1_primary_pin, dashed format).
  The PRE-LOCK-PROBE remains only to confirm the composed SOQL function form
  executes; a genuine unsliceable dataset is still a declared gap.
- D3: Socrata rate limits or query-length caps may force smaller chunks; any
  deviation from the <= 500 chunk size is recorded in the manifest per chunk.
  The historical recorder set lives in a separate charge and is out of scope
  here (see the moved-SLICE-D note in G2).

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- pin10 universe = 5,137 DISTINCT pin10 values derived from
  tables/w44_parcels_stage8.csv (5,230 data rows contain 93 duplicate rows
  across 49 duplicated PINs — CORRECTED per judge disk-check 2026-11-24; the
  earlier "5,230 pin10s" figure was wrong). Acceptance A2/A3 key to the 5,137
  distinct values. Re-derive and print both your row count and distinct count;
  if they differ, report the measured values and the difference. Never tune to
  match.
- SLICE-A probe row (orchestrator, 2026-11-24): township_code 70 sale row,
  seller FALCON CALUMET AVE RENTAL LLC, buyer KAMM HOWARD REVOCABLE TRUST —
  cite, do not re-derive.
