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
  slices/context/source_manifest_context.csv — same columns as the donor
  manifest (slice_id, dataset_id, endpoint, query_template, captured_at, file,
  sha256, row_count) plus a CONTEXT label column. One PRE-LOCK-PROBE row is
  permitted (<= 2 calls, $limit=1, field names only) per dataset.
- G2 CONTEXT CAPTURES:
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
- G3 CENSUS CONTEXT LEG: tract-level demographic + housing change, the 23
  geometry-correct W44 tracts (per Stage 4 scout, M4-geometry derived):
  (a) 2010 and 2020 decennial total population and tenure variables;
  (b) ACS 2010-2014 and 2020-2024 5-year median rent (B25064), median
  household income (B19013), renter share (B25003). Output:
  slices/context/w44_context_census.csv with vintage columns labeled. A
  variable that does not exist for both vintages is a declared gap, never
  silently substituted. The key arrives as env CENSUS_API_KEY; NEVER write it
  to any file.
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
- A2 EMPTY slots stay EMPTY with named blockers (SLICE-H is expected EMPTY —
  an actual capture there must be verified extra carefully, not celebrated).
  FALSIFIER: any slot carrying a value the artifacts do not support.
- A3 SEPARATION GATE: no context file or field appears anywhere outside
  slices/context/, and no manifest entry lacks the CONTEXT label. FALSIFIER:
  any context field or row outside slices/context/; an unlabeled manifest row.
- A4 census leg: w44_context_census.csv covers exactly the 23 geometry-correct
  W44 tracts, both vintages labeled, and a grep of slices/context/ for the
  Census key string returns 0 hits. FALSIFIER: a tract count other than the
  measured 23 (report the difference if it differs); an unlabeled vintage; any
  key-string hit.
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
- D7: the Census key is delivered as env var only; any key string appearing in
  any file under slices/context/ is a gate FAIL (A4 redaction grep).
- D8: SLICE-H is expected to be a declared gap (machine-readable menu not
  located at the probed URL, 2026-11-24); the <= 3 bounded attempts exist to
  convert the gap into a lead if the City has moved the file, not to scrape.
- D9: the eviction dataset's slicing path is unverified; the PRE-LOCK-PROBE
  resolves it, and an unsliceable dataset is a declared gap, not a workaround.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- Ward 44 tract universe = 23 geometry-correct tracts per the Stage 4 scout
  (51 touching block groups is a DIFFERENT number — do not confuse them).
  Re-derive the tract list from the M4-geometry-derived source the scout used;
  if your count differs from 23, report the measured value and the difference.
- Ward bbox for lat/lon filters: 41.92,-87.67 to 41.97,-87.63 (per stage-8
  manifest convention). Cite, do not re-derive.
