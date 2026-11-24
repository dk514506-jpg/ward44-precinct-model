---
charge_id: CHARGE-2E-SLICES-CONTEXT-v1
supersedes: CHARGE-2E-PARCEL-SLICES-v1 (combined charge SPLIT by principal
  direction 2026-11-24; this file carries the context layers + census context
  leg; donor-relevant captures moved to CHARGE-2E-SLICES-DONOR-v1)
subject: Context-layer captures — narrative enrichment (demolitions, crashes,
  aldermanic-menu attempt, TIF, tax-sale buyers; evictions = declared gap)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directive 2026-11-24 — context layers approved;
  split oversized charges into smaller pieces
addressee_seat: retrieval seat, deepseek/deepseek-v4.1-flash, cmd -p --yolo lane,
  session PERSISTED, --max-turns 100
status: STAGED FOR DISPATCH (runs AFTER CHARGE-2E-SLICES-DONOR-v1 gates PASS;
  the census leg was MOVED OUT to CHARGE-2E-SLICES-CENSUS-v1 by principal
  ruling 2026-11-24 — four-way decomposition, key isolation)
stage: /home/greenknight/ward44-model/dossier-2e
read_only_inputs:
  - /home/greenknight/ward44-model/tables/w44_parcels_stage8.csv

## PRIMARY OBJECTIVE

Capture the principal-approved context layers into dossier-2e/slices/context/ as
hash-pinned reference material for the campaign's narrative work: demolitions,
traffic crashes, an aldermanic-menu location attempt, TIF boundaries + projects,
and tax-sale buyers (evictions is a pre-measured declared gap). CONTEXT-ONLY:
captured, hashed, censused — never joined to donors, never analyzed, never
characterized. No Census API calls (census leg lives in
CHARGE-2E-SLICES-CENSUS-v1; this seat receives no key). A context capture
without a manifest entry and census line fails this charge; so does any context
data appearing outside slices/context/.

## SECONDARY GOALS (dependency order)

- G1 SOURCE MANIFEST: before any capture, write
  slices/context/source_manifest_context.csv — columns: slice_id, scope(CONTEXT
  on every row), dataset_id, endpoint, query_template, fields(capture header
  fields), chunk_count, captured_at, file, sha256, row_count. One
  PRE-LOCK-PROBE row is permitted (<= 2 calls, $limit=1, field names only) per
  dataset.
- G2 CONTEXT CAPTURES:
  - SLICE-E DEMOLITIONS: Chicago Building Permits ydr8-5enu (same dataset as
    the verified R3), $where permit_type contains DEMOLITION AND
    latitude/longitude within the ward bbox (field names are latitude/
    longitude/location — pre-verified; there is no lat/lon column; the dataset
    also carries ward and pin_list [multi-PIN, dash-separated] — capture
    pin_list verbatim, never parsed).
  - SLICE-F EVICTIONS: DECLARED GAP, pre-measured by the orchestrator
    2026-11-24 (no seat work): no eviction dataset exists on the Cook County
    open-data domain — the catalog's eviction hits are FEDERATED results from
    NYC/Maryland/Fulton/Connecticut portals (domain check performed; the
    "Cook County Evictions 6z8x-wfk4" id is a NYC DOI dataset). Ward-level
    eviction filings are not publicly machine-readable; the close report
    records the gap and the trail. Do not probe further, do not substitute
    county-level data.
  - SLICE-G CRASHES: Chicago 85ca-t3if (Traffic Crashes - Crashes), $where
    latitude/longitude within the ward bbox (FIELD NAMES ARE latitude/
    longitude/location — pre-verified 2026-11-24; there is no lat/lon column).
    Fields: crash_date, latitude, longitude, most_severe_injury,
    injuries_total, injuries_fatal, crash_type, first_crash_type. Blank
    lat/lon rows are counted, never geocoded.
  - SLICE-H ALDERMANIC MENU: ATTEMPT with declared gap expected. Source
    attempt: the City Office of Budget and Management's aldermanic-menu
    publication (the orchestrator's probe of
    chicago.gov/city/en/depts/obm/supp_info/aldermanic_menu.html returned 404
    on 2026-11-24). The seat makes <= 3 bounded attempts to locate a
    machine-readable menu file; if none is found, record EMPTY with the trail
    as the declared gap. No guess-URLs beyond the probe.
  - SLICE-I TIF: Chicago jkpc-3pjb (TIF District Boundaries - Map,
    2026-09-29) + v3a3-hhqn (TIF Projects - Map, 2026-11-17). Boundaries
    clipped to the ward bbox 41.92,-87.67 to 41.97,-87.63 (LITERAL — from the
    stage-8 manifest; cite, do not re-derive); projects filtered to
    intersecting district ids.
  - SLICE-J TAX-SALE BUYERS (REPLACED 2026-11-24: the "Delinquent Property
    Taxes 7qie-z5gv" id does not resolve on any Socrata host — a federated
    catalog artifact; orchestrator error recorded): Cook County Treasurer
    Annual Tax Sale 55ju-2fs9 (verified on-domain: tax_sale_year, pin,
    classification, township_name, sold_at_sale, tax_amount_offered,
    penalty_amount_offered, winning_bid_percent, buyer_name, location_1).
    Slice by pin (14-digit; pin10 = first 10 digits) to the ward universe,
    chunked like SLICE-A.
- G3 CENSUS + INTEGRITY: for every capture — sha256, row count, distinct-key
  count where a PIN key exists, blank lat/lon count for SLICE-G. Write
  slices/context/census_context.md.
- G4 CLOSE REPORT: dossier-2e/slices/context/close-report-context.md —
  per-goal DONE/NOT-DONE, census table, every declared gap with its named
  blocker, ambiguities encountered. The seat does NOT write cost.
  (The census context leg was MOVED to CHARGE-2E-SLICES-CENSUS-v1 by principal
  ruling 2026-11-24 — do not call the Census API in this seat; no API key is
  provided to it.)

## RULING CONTEXT (do not reopen)

- Sources are free public endpoints only (Socrata + Census API). No login, no
  paid tier, no scraping behind walls.
- The seat writes ONLY inside
  /home/greenknight/ward44-model/dossier-2e/slices/context/. The seat never
  runs git.
- CONTEXT-ONLY is binding: these layers feed later narrative work; they are
  never inputs to the donor dossier and carry none of its acceptance weight.
- Donor-relevant slices are CHARGE-2E-SLICES-DONOR-v1; the historical recorder
  set is CHARGE-2E-SLICES-HISTORICAL-v1; the census leg is
  CHARGE-2E-SLICES-CENSUS-v1 — none of them belong to this seat.

## ACCEPTANCE (each with falsifier)

- A1 each context capture that exists carries its sha256 + row_count in
  source_manifest_context.csv and a census line in census_context.md,
  reproduced by the orchestrator at gate. FALSIFIER: a sha that does not
  reproduce; a capture missing its manifest/census entry.
- A2 EMPTY slots stay EMPTY with named blockers (SLICE-F and SLICE-H are
  EXPECTED EMPTY — pre-measured declared gaps; do not probe them). FALSIFIER:
  any slot carrying a value the artifacts do not support.
- A3 SEPARATION GATE: no context file or field appears anywhere outside
  slices/context/, every source_manifest_context.csv row carries
  scope=CONTEXT, and no manifest query_template references a donor-slice
  dataset. FALSIFIER: any context field or row outside slices/context/; a
  manifest row without scope=CONTEXT; a query_template naming wvhk-k5uv,
  3723-97qp, it54-y4c6, or 4f2q-h3b7.
- A4 no donor-relevant capture and no donor analysis in this charge, and NO
  Census API call (the key is not provided to this seat; the census leg lives
  in CHARGE-2E-SLICES-CENSUS-v1). FALSIFIER: any parcel-sales/address/PTAX
  capture under slices/context/, any roster-like file, any api.census.gov
  request in the session ledger.

## NON-GOALS

- No donor work of any kind; no characterization; no analysis. Names in these
  captures are captured, never interpreted.
- No CRS recordings-portal queries.
- No git operations.

## DEFECT LEDGER

- D5: crash lat/lon is frequently blank in the source; SLICE-G's row count is
  a measured fact, and blank-geometry rows are counted in census_context.md,
  never geocoded or dropped silently.
- D6: RESOLVED BY SPLIT 2026-11-24: the census leg (including its variable
  definitions and key handling) lives in CHARGE-2E-SLICES-CENSUS-v1; this seat
  receives no API key and makes no census calls.
- D7: REMOVED with the census leg (see D6).
- D8: SLICE-H is expected to be a declared gap (machine-readable menu not
  located at the probed URL, 2026-11-24); the <= 3 bounded attempts exist to
  convert the gap into a lead if the City has moved the file, not to scrape.
- D9: RESOLVED AT AUTHORING 2026-11-24: SLICE-F is a pre-measured declared
  gap (no Cook-domain eviction dataset exists); SLICE-J is replaced by
  55ju-2fs9 (Treasurer Annual Tax Sale). No eviction or delinquency probing.
- D10: geospatial slices (E, G, I) are bbox-scoped, NOT pin10-universe-scoped;
  rows with PINs outside the parcel universe are EXPECTED there and are not a
  census failure — the pin-subset falsifier applies only to PIN-sliced
  captures (A, B, C, J).

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- Ward 44 tract universe = 23 geometry-correct tracts per the Stage 4 scout
  (51 touching block groups is a DIFFERENT number — do not confuse them).
  Re-derive the tract list from the M4-geometry-derived source the scout used;
  if your count differs from 23, report the measured value and the difference.
- Ward bbox for lat/lon filters: 41.92,-87.67 to 41.97,-87.63 (per stage-8
  manifest convention). Cite, do not re-derive.
