---
charge_id: CHARGE-2E-SLICES-CONTEXT-v1
supersedes: CHARGE-2E-PARCEL-SLICES-v1 (combined charge SPLIT by principal
  direction 2026-11-24; this file carries the context layers + census context
  leg; donor-relevant captures moved to CHARGE-2E-SLICES-DONOR-v1)
subject: Context-layer captures — narrative enrichment (demolitions, evictions,
  crashes, aldermanic-menu attempt, TIF, delinquent taxes, census change)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directive 2026-11-24 — context layers approved;
  split oversized charges into smaller pieces
addressee_seat: retrieval seat, deepseek/deepseek-v4.1-flash, cmd -p --yolo lane,
  session PERSISTED, --max-turns 120
env_inputs: CENSUS_API_KEY (env var only, never written to any file; redaction
  gate at close)
status: STAGED FOR DISPATCH (runs AFTER CHARGE-2E-SLICES-DONOR-v1 gates PASS)
stage: /home/greenknight/ward44-model/dossier-2e
read_only_inputs:
  - /home/greenknight/ward44-model/tables/w44_parcels_stage8.csv

## PRIMARY OBJECTIVE

Capture the principal-approved context layers into dossier-2e/slices/context/ as
hash-pinned reference material for the campaign's narrative work: demolitions,
evictions, traffic crashes, an aldermanic-menu location attempt, TIF boundaries
+ projects, and property-tax delinquency, plus a Census-API tract-change leg.
CONTEXT-ONLY: captured, hashed, censused — never joined to donors, never
analyzed, never characterized. A context capture without a manifest entry and
census line fails this charge; so does any context data appearing outside
slices/context/.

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
- G3 CENSUS CONTEXT LEG: tract-level demographic + housing change, the 23
  geometry-correct W44 tracts (per Stage 4 scout, M4-geometry derived):
  (a) DECENNIAL, corrected variables per judge verification against
  variables.json: population = 2010 SF1 P001001 and 2020 PL P1_001N;
  tenure = 2010 SF1 H004001/H004002/H004003 (occupied/owned/rented) and 2020
  DHC H3_001N family (total/owned/rented). "P3" is RACE in both vintages —
  never captured as tenure.
  (b) ACS 5-year, both vintages (2010-2014 and 2020-2024): B25064_001E
  (median rent), B19013_001E (median household income), B25003_001E and
  B25003_003E (total and renter-occupied units; renter share is DERIVED =
  B25003_003E / B25003_001E, and the CSV carries both counts plus the derived
  column, labeled derived).
  Output: slices/context/w44_context_census.csv — columns: geoid, vintage,
  variable, value, source_dataset (one row per tract-variable-vintage; long
  format). A variable that does not exist for both vintages is a declared gap
  row with value EMPTY and a reason, never silently substituted. The key
  arrives as env CENSUS_API_KEY; read it INSIDE a script (never on a command
  line, never echoed, never in a URL logged to a file); a response that is
  HTTP 200 but HTML/"Missing Key" is a HARDWARE FAIL condition — stop, report
  the blocker, write no data rows.
- G4 CENSUS + INTEGRITY: for every capture (including each census-leg file) —
  sha256, row count, distinct-key count where a PIN/tract key exists, blank
  lat/lon count for SLICE-G. Write slices/context/census_context.md.
- G5 CLOSE REPORT: dossier-2e/slices/context/close-report-context.md —
  per-goal DONE/NOT-DONE, census table, every declared gap with its named
  blocker, ambiguities encountered. The seat does NOT write cost.

## RULING CONTEXT (do not reopen)

- Sources are free public endpoints only (Socrata + Census API). No login, no
  paid tier, no scraping behind walls.
- The seat writes ONLY inside
  /home/greenknight/ward44-model/dossier-2e/slices/context/. The seat never
  runs git.
- CONTEXT-ONLY is binding: these layers feed later narrative work; they are
  never inputs to the donor dossier and carry none of its acceptance weight.
- Donor-relevant slices are a SEPARATE charge (CHARGE-2E-SLICES-DONOR-v1) —
  do not capture them, do not write outside slices/context/.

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
- A4 census leg: w44_context_census.csv covers exactly 23 distinct tract
  GEOIDs — a count of anything other than 23 is a FAIL (STOP and report the
  measured count and the difference; do not proceed and do not hand-tune the
  tract list), every row carries a labeled vintage, and a FIXED-STRING grep of
  slices/context/ (not the repo, not the ledger) for the literal Census key
  string returns 0 hits. FALSIFIER: distinct-GEOID count != 23; an unlabeled
  vintage; any key-string hit in slices/context/.
- A5 no donor-relevant capture and no donor analysis in this charge. FALSIFIER:
  any parcel-sales/address/PTAX capture under slices/context/, any roster-like
  file.

## NON-GOALS

- No donor work of any kind; no characterization; no analysis. Names in these
  captures are captured, never interpreted.
- No CRS recordings-portal queries.
- No git operations.

## DEFECT LEDGER

- D5: crash lat/lon is frequently blank in the source; SLICE-G's row count is
  a measured fact, and blank-geometry rows are counted in census_context.md,
  never geocoded or dropped silently.
- D6: decennial tenure variables differ across 2010/2020 vintages; a variable
  absent from one vintage is a declared gap (A4), never substituted.
- D7: the Census key is delivered as env var only, read inside a script; any
  key string appearing in any file under slices/context/ is a gate FAIL (A4
  fixed-string grep). A 200-with-HTML "Missing Key" response is the unset-key
  signature — it is a FAIL, never data.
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
