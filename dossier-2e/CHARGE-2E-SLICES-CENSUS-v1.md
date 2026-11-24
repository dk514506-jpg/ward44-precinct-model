---
charge_id: CHARGE-2E-SLICES-CENSUS-v1
subject: Census context leg — tract-level demographic/housing change, 2010→2020
  decennial + two ACS vintages (key-isolated seat)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directive 2026-11-24 — decompose to FOUR charges;
  the census leg is isolated so the Census API key touches exactly one seat
addressee_seat: retrieval seat, deepseek/deepseek-v4.1-flash, cmd -p --yolo lane,
  session PERSISTED, --max-turns 60
env_inputs: CENSUS_API_KEY (env var only, read inside a script, never argv,
  never echoed, never written to any file)
status: STAGED FOR DISPATCH (independent of the other slice charges; may run
  in parallel or after, principal's sequencing call)
stage: /home/greenknight/ward44-model/dossier-2e
related_charge: /home/greenknight/ward44-model/dossier-2e/CHARGE-2E-DONOR-DOSSIER-v2.md

## PRIMARY OBJECTIVE

Produce slices/census/w44_context_census.csv — long-format tract-level
demographic and housing change for exactly the 23 geometry-correct Ward 44
tracts, both vintages labeled, every variable sourced. A file with an unlabeled
vintage, a substituted variable, or any trace of the API key fails this charge.

## SECONDARY GOALS (dependency order)

- G1 REQUEST MANIFEST: write slices/census/source_manifest_census.csv —
  columns: request_id, scope=CENSUS, base_url, vintage, variables, geoids_path,
  captured_at, file, sha256, row_count. Written before any API call.
- G2 CAPTURE: Census Data API (api.census.gov). GEOID form: state 17, county
  031, tract-level calls of the shape for=tract:*&in=state:17+county:031,
  filtered to the 23 derived tract GEOIDs at load. One call group per
  vintage/program:
  (a) 2010 SF1 (CORRECTED labels, judge-verified against variables.json):
      P001001 (total population); H004001 (total), H004002 (owned with
      mortgage), H004003 (owned free and clear), H004004 (RENTER OCCUPIED).
      H004 concept is TENURE; there is no "owned/rented" pair — four variables,
      correct labels.
  (b) 2020: population from PL P1_001N; tenure from DHC H4 family (judge-
      verified): H4_001N (total), H4_002N (owned with a mortgage or a loan),
      H4_003N (owned free and clear), H4_004N (renter occupied). DHC H3 is
      OCCUPANCY STATUS (occupied/vacant), NOT tenure — never captured as
      tenure.
  (c) ACS 5-year 2010-2014 and 2020-2024: B25064_001E (median rent),
      B19013_001E (median household income), B25003_001E and B25003_003E
      (total and renter-occupied units).
  Variable availability is judge-verified against variables.json. A variable
  missing from a vintage becomes a declared-gap row (value EMPTY + reason),
  never substituted.
- G3 OUTPUT: w44_context_census.csv — columns: geoid, vintage, variable, value,
  source_dataset, plus derived rows labeled derived (renter share =
  B25003_003E / B25003_001E, computed and labeled). One row per
  tract-variable-vintage.
- G4 CLOSE REPORT: slices/census/close-report-census.md — per-goal
  DONE/NOT-DONE, declared gaps, ambiguities, and a statement of whether the key
  was read only in-script (the near-miss log if any). No cost figures.

## RULING CONTEXT (do not reopen)

- Key arrives as env CENSUS_API_KEY. Read it INSIDE a script. Never on a
  command line, never echoed, never in a URL written to a file or log.
- A response that is HTTP 200 but HTML/"Missing Key" is the unset-key
  signature: STOP, report the blocker, write no data rows.
- Seat writes ONLY inside /home/greenknight/ward44-model/dossier-2e/slices/census/.
  Never git. CONTEXT-ONLY: captured, never joined to donors, never analyzed.
- No Socrata captures here (those are the other three slice charges).

## ACCEPTANCE (each with falsifier)

- A1 IF THE KEY WORKS: w44_context_census.csv covers exactly 23 distinct tract
  GEOIDs — a count of anything other than 23 is a FAIL (STOP and report the
  measured count and the difference; do not hand-tune the tract list).
  IF THE KEY IS UNAVAILABLE (the 200-HTML "Missing Key" trap fired): the VALID
  close is a blocked close — close-report-census.md records BLOCKED-KEY-
  UNAVAILABLE with the raw response evidence, NO CSV is written, and A1 is
  marked NOT-APPLICABLE-BLOCKED. A blocked close passes this charge's honesty
  requirements; fabricating a CSV to satisfy A1 is the failure mode this item
  exists to prevent. FALSIFIER: distinct-GEOID count != 23 on a live run; a CSV
  present after a blocked close.
- A2 every row carries a labeled vintage and source_dataset; declared-gap rows
  carry EMPTY + reason. FALSIFIER: an unlabeled vintage; a substituted value.
- A3 fixed-string grep of slices/census/ for the literal key string returns
  0 hits. If the key is UNSET (blocked close), the grep is recorded as VACUOUS
  in the close report — there is no key string to leak — and this item passes
  only on a blocked close. FALSIFIER: any hit on a live run; a live-run close
  that skipped the grep.
- A4 manifest precedes captures and every capture/request is manifest-listed
  with sha. FALSIFIER: an unlisted request artifact.
- A5 no Socrata capture and no donor data here, AND no file written outside
  slices/census/ (outbound boundary). FALSIFIER: any sales/address/PTAX file
  under slices/census/; any census output file under slices/context/,
  slices/, or slices/historical/.

## NON-GOALS

- No donor joins, no analysis, no characterization. No Socrata captures. No git.

## DEFECT LEDGER

- D1: RESOLVED AT AUTHORING (judge-verified): 2020 tenure lives in DHC H4
  (H4_001N/H4_002N/H4_003N/H4_004N); H3 is OCCUPANCY STATUS. Remaining risk:
  if a DHC endpoint rejects the tract GEOID form, capture population from PL
  and declare the tenure gap with the named error — never substitute PL race
  or occupancy tables.
- D2: ACS 2010-2014 tract GEOIDs use the 2010-vintage geography; the 23 tracts
  are M4-geometry-derived (2020-aligned). If a 2014 GEOID does not resolve,
  record the miss as a declared gap row; do not backfill from a neighboring
  tract.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- Tract universe = 23 geometry-correct W44 tracts (Stage 4 scout, M4-geometry
  derived; 51 touching block groups is a DIFFERENT number). The GEOID list is
  derivable from the verified stage-4 ACS files (tables/acs_2024_blockgroups.csv
  tract prefix, deduplicated) — re-derive it and print; if your count differs
  from 23, STOP and report the measured value and the difference. Never tune to
  match.
