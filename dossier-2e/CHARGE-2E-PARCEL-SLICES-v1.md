---
charge_id: CHARGE-2E-PARCEL-SLICES-v1
SUPERSEDED: 2026-11-24 by principal direction (one charge too large for one
  seat's turn budget) — SPLIT into CHARGE-2E-SLICES-DONOR-v1 (donor-relevant
  captures) and CHARGE-2E-SLICES-CONTEXT-v1 (context layers + census leg).
  NEVER DISPATCHED in this combined form; kept for provenance. Where this file
  conflicts with the two successor charges, the successors govern.
subject: Bulk ward-scoped property-data slices (pre-staging reference material for CHARGE-2E-DONOR-DOSSIER-v2)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directive 2026-11-24 Discord DM — retrieve the parcel
  data in bulk first, so the main dossier charge can carry it as reference material
addressee_seat: retrieval seat, deepseek/deepseek-v4.1-flash, cmd -p --yolo lane,
  session PERSISTED, --max-turns 200 (download-heavy seat)
env_inputs: CENSUS_API_KEY (env var only, never written to any file; redaction
  gate at close)
status: STAGED FOR DISPATCH
stage: /home/greenknight/ward44-model/dossier-2e
related_charge: /home/greenknight/ward44-model/dossier-2e/CHARGE-2E-DONOR-DOSSIER-v2.md
  (amended after this capture: its G3 joins against these frozen slices)

## PRIMARY OBJECTIVE

Capture the ward-scoped bulk property datasets into dossier-2e/slices/ as
hash-pinned reference material: the donor-relevant captures (SLICE-A/B/C/D),
plus the principal-approved context layers (SLICE-E/F/G/H/I/J and the census
context leg under slices/context/), each capture accompanied by its sha256 and
a row-count census. A deliverable that returns partial captures, unhashed
captures, or donor-relevant captures not sliced to the ward PIN universe fails
this charge regardless of report quality. Context layers are captured only:
never joined, never analyzed (A8).

## SECONDARY GOALS (dependency order)

- G1 SOURCE MANIFEST: before any capture, write slices/source_manifest.csv —
  columns: slice_id, dataset_id, endpoint, query_template, chunk_count,
  captured_at, file, sha256, row_count. One PRE-LOCK-PROBE row is permitted
  (<= 2 calls, $limit=1, field names only) per dataset; all substantive captures
  follow the manifest.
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
  rows whose pin10 is NOT in the 5,230 universe (must be 0; if the source field
  is pin14, derive pin10 = first 10 digits and say so), duplicate row_id count,
  sha256. Write slices/census.md with these numbers per slice.
- G4 CONTEXT LAYER CAPTURES (added 2026-11-24, principal-approved; captured
  into slices/context/; CONTEXT-ONLY — never joined to donors, never analyzed,
  never part of the main dossier charge's acceptance):
  - SLICE-E DEMOLITIONS: Chicago Building Permits ydr8-5enu (same dataset as
    the verified R3), $where permit_type contains DEMOLITION AND lat/lon within
    the ward bbox. Fields: issue_date, permit_type, lat, lon, and whatever
    address/PIN fields the PRE-LOCK-PROBE shows.
  - SLICE-F EVICTIONS: Cook County 6z8x-wfk4 (updated 2026-11-24), sliced to
    the ward by the PIN/address/geography fields the probe confirms; if it
    slices only by address string, capture the citywide set filtered to the
    ward's street segments ONLY IF small enough (report measured size); else
    declare EMPTY with the blocker.
  - SLICE-G CRASHES: Chicago 85ca-t3if (Traffic Crashes - Crashes), $where
    lat/lon in ward bbox. Fields: crash_date, lat/lon, and the
    pedestrian/cyclist indicators the probe confirms (e.g. injuries columns).
  - SLICE-H ALDERMANIC MENU: ATTEMPT with declared gap expected. Source
    attempt: the City Office of Budget and Management's aldermanic-menu
    publication (the orchestrator's probe of
    chicago.gov/city/en/depts/obm/supp_info/aldermanic_menu.html returned 404
    on 2026-11-24). The seat makes <= 3 bounded attempts to locate a
    machine-readable menu file; if none is found, record EMPTY with the trail
    as the declared gap. No guess-URLs beyond the probe.
  - SLICE-I TIF: Chicago jkpc-3pjb (TIF District Boundaries - Map,
    2026-09-29) + v3a3-hhqn (TIF Projects - Map, 2026-11-17). Boundaries
    clipped to the ward; projects filtered to intersecting district ids.
  - SLICE-J DELINQUENT TAXES: Cook County 7qie-z5gv (updated 2026-11-24),
    sliced by PIN fields to the ward universe.
- G5 CENSUS CONTEXT LEG (slices/context/, env CENSUS_API_KEY passed by the
  orchestrator; NEVER write the key to any file — redaction gate applies):
  tract-level demographic + housing change, 23 geometry-correct W44 tracts
  (per Stage 4 scout): (a) 2010 and 2020 decennial P1/P3 (or equivalent
  variables) total population and tenure; (b) ACS 2010-2014 and 2020-2024
  5-year median rent (B25064), median household income (B19013), and renter
  share (B25003). Output: slices/context/w44_context_census.csv with vintage
  columns labeled. A variable that does not exist for both vintages is a
  declared gap (e.g. published-at-BG-only items), never silently substituted.
- G6 CLOSE REPORT: dossier-2e/slices/close-report-slices.md — per-goal
  DONE/NOT-DONE, the census table, every declared gap with its named blocker,
  ambiguities encountered. The seat does NOT write cost (orchestrator reads the
  session ledger).

## RULING CONTEXT (do not reopen)

- Sources are free public Socrata endpoints only. No login, no paid tier, no
  document-image purchases.
- The seat writes ONLY inside /home/greenknight/ward44-model/dossier-2e/slices/.
  The ward44-model inputs are read-only. The seat never runs git.
- 2026-11-24 orchestrator probes already confirmed SLICE-A and SLICE-B field
  names (buyer_name/seller_name; owner_address_name) — figures are
  pre-computed; do NOT re-derive them, cite them.
- This charge does NO roster work, NO donor work, NO joining, NO analysis. It
  is a pure capture stage; the consumer is the amended main charge.

## ACCEPTANCE (each with falsifier)

- A1 each capture file exists at slices/, non-empty, and its sha256 is recorded
  in source_manifest.csv and reproduced by the orchestrator at gate. FALSIFIER:
  a manifest sha that does not reproduce; a missing capture.
- A2 every capture's pin10 set is a subset of the 5,230 in-ward universe
  (census.md prints the derivation used). FALSIFIER: any row whose pin10 falls
  outside the universe; any slice whose distinct-pin10 count is 0 without a
  declared blocker.
- A3 chunking is complete: for each chunked dataset, the union of chunk queries
  covers all 5,230 pin10s exactly once (census.md lists chunk_count and the
  per-chunk row counts summing to the total). FALSIFIER: a pin10 absent from
  every chunk; a pin10 present in two chunks' queries with divergent results
  unexplained.
- A4 field names in the captures match the manifest's declared fields; any
  field-name surprise discovered mid-capture is recorded as an ambiguity in the
  close report, never silently adapted. FALSIFIER: a manifest field absent from
  the capture header, or a capture header field absent from the manifest.
- A5 EMPTY slots stay EMPTY with reasons. FALSIFIER: any slot carrying a value
  the artifacts do not support.
- A6 no donor-related analysis, no roster construction, and no file outside
  slices/ is written by the seat. FALSIFIER: any file outside slices/ modified
  or created by the seat.
- A7 each context slice that exists carries its own sha256 + row-count entry in
  source_manifest.csv and a census line in census.md; EMPTY slices carry their
  named blocker in the close report. FALSIFIER: a context capture missing its
  manifest/census entry, or an EMPTY slot carrying data.
- A8 SEPARATION GATE: no context-layer data appears in any donor-facing table
  or in the manifest's donor-slice entries — context captures live only under
  slices/context/ and are labeled CONTEXT in the manifest. FALSIFIER: any
  context field or row outside slices/context/, or a donor slice and a context
  slice sharing a capture file.
- A9 census leg: w44_context_census.csv covers exactly the 23 geometry-correct
  W44 tracts (per the Stage 4 scout list derived from M4 geometry), both
  vintages labeled, and the repo redaction grep for the Census key string
  returns 0 hits. FALSIFIER: a tract count other than 23 (or the measured
  count you derive, with the difference reported); an unlabeled vintage; any
  key-string hit.

## NON-GOALS

- No roster, no donations, no dossier, no editorial language, no joins to
  donors. The buyer/seller names are captured, never interpreted.
- No CRS recordings-portal queries (that is the main charge's G3c tier).
- No git operations.
- CONTEXT LAYERS ARE CONTEXT: SLICE-E/F/G/H/I/J and the census leg are captured
  for later narrative use by the campaign, never joined to donors, never
  characterized, never analyzed in this charge. They are not inputs to the main
  dossier charge and carry none of its acceptance weight.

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
- D5: crash lat/lon is frequently blank in the source; SLICE-G's row count is
  a measured fact, and blank-geometry rows are counted in census.md, never
  geocoded or dropped silently.
- D6: decennial tenure variables differ across 2010/2020 vintages; a variable
  absent from one vintage is a declared gap (A9), never substituted.
- D7: the Census key is delivered as env var only; any key string appearing in
  any file under slices/ is a gate FAIL (A9 redaction grep).
- D8: SLICE-H is expected to be a declared gap (machine-readable menu not
  located at the probed URL, 2026-11-24); the <= 3 bounded attempts exist to
  convert the gap into a lead if the City has moved the file, not to scrape.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- pin10 universe = 5,230 values derived from tables/w44_parcels_stage8.csv
  (5,231 lines incl. header), pin10 column, deduplicated. Re-derive and print
  your count; if it differs from 5,230, report the measured value and the
  difference. Never tune to match.
- SLICE-A probe row (orchestrator, 2026-11-24): township_code 70 sale row,
  seller FALCON CALUMET AVE RENTAL LLC, buyer KAMM HOWARD REVOCABLE TRUST —
  cite, do not re-derive.
