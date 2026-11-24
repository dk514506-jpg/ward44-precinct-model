---
charge_id: CHARGE-2E-SLICES-HISTORICAL-v1
subject: Historical recorder set capture (2013–March 2015 foreclosures/mortgages/
  quit claims) — optional, size-gated, slicable to the ward PIN universe
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directive 2026-11-24 — decompose to FOUR charges;
  the historical set is split out so it can never crowd out the mandatory captures
addressee_seat: retrieval seat, deepseek/deepseek-v4.1-flash, cmd -p --yolo lane,
  session PERSISTED, --max-turns 90
status: STAGED FOR DISPATCH (OPTIONAL — dispatch decision separate; may run any
  time after CHARGE-2E-SLICES-DONOR-v1 gates PASS, or be skipped by ruling)
stage: /home/greenknight/ward44-model/dossier-2e
related_charge: /home/greenknight/ward44-model/dossier-2e/CHARGE-2E-DONOR-DOSSIER-v2.md
read_only_inputs:
  - /home/greenknight/ward44-model/tables/w44_parcels_stage8.csv

## PRIMARY OBJECTIVE

Measure the size of the historical recorder dataset and, if practicable, capture
the ward-scoped slice into dossier-2e/slices/historical/ as hash-pinned reference
material. An honest measured-size skip is a VALID outcome of this charge, not a
failure; an unmeasured skip or an unhashed capture is not.

## SECONDARY GOALS (dependency order)

- G1 SOURCE MANIFEST: write slices/historical/source_manifest_historical.csv —
  same schema as the donor manifest (slice_id, scope=HISTORICAL, dataset_id,
  endpoint, query_template, fields, chunk_count, captured_at, file, sha256,
  row_count) plus a measured_size column on the probe row. PRE-LOCK-PROBE rule
  as in the donor charge.
- G2 SIZE GATE (first, bounded): measure the dataset's county-wide row count
  with one $select=count(*) style query (or an equivalent bounded call) and the
  PIN field name via $limit=1. Print both. DECISION RULE: if the field list
  carries no PIN-compatible field, or the county-wide count implies a ward
  slice impractical to chunk at <= 500 values/query within this seat's budget
  (rule of thumb: estimated ward rows > 200,000), STOP and record
  SKIP-BY-MEASUREMENT in the close report with the numbers — that closes the
  charge honestly.
- G3 CAPTURE (only if G2 passes the gate): dataset 4f2q-h3b7 (Foreclosures,
  Mortgages, and Quit Claim Deeds, 2013 through March 27, 2015), HOST LITERAL:
  https://datacatalog.cookcountyil.gov/resource/4f2q-h3b7.csv (judge-verified
  2026-11-24). PIN FORMAT CORRECTED (judge-measured): the field `pin` is an
  18-CHARACTER DASHED string (e.g. 17-09-301-010-1088), NOT 14-digit — query
  form: substring(replace(pin,'-',''),1,10) IN (...), chunked <= 500 values,
  retry a failed chunk once at 250. (The donor charge's line_1_primary_pin
  replace-form is the same pattern; a wrong substring-on-dashed query matches
  0 rows silently — that is the failure mode this rule prevents.)
  STOP CONDITION: if the composed replace()/substring() form is rejected by the
  endpoint after one retry, STOP and close SKIP-BY-MEASUREMENT naming the
  error — never fall back to an unsliced capture.
- G4 CENSUS + CLOSE: census.md line per capture (rows, distinct pin10, sha256)
  + close-report-historical.md (per-goal DONE/SKIP-BY-MEASUREMENT, gaps,
  ambiguities). No cost figures from the seat.

## RULING CONTEXT (do not reopen)

- Free public Socrata only; no login; no document-image purchases.
- Seat writes ONLY inside /home/greenknight/ward44-model/dossier-2e/slices/historical/.
  Never git. The ward44-model inputs are read-only.
- This is a NARRATIVE-HISTORY layer (flip-era window 2013–2015). It is NOT an
  input to the main dossier charge's acceptance; the dossier consumes it, if at
  all, as historical context clearly labeled by vintage.
- No donor joins, no analysis, no editorial language.

## ACCEPTANCE (each with falsifier)

- A1 the size gate ran and its numbers are printed (count + field list) whether
  the charge captures or skips. FALSIFIER: a close report with no measured
  size, or a skip with no numbers.
- A2 if captured: every capture's sha256 is in the manifest and reproduces; the
  capture is NON-EMPTY (the judge's live ward-slice test produced rows, so an
  empty capture indicates a wrong query form, not sparse data — an empty
  capture is a FAIL with the query form printed, not a pass); the dash-stripped
  pin10 derivation is printed in census.md BEFORE the subset test; the pin10
  set is a subset of the 5,137-distinct in-ward universe. FALSIFIER: a sha that
  does not reproduce; an empty capture; an out-of-universe pin10.
- A3 if skipped: the close report carries SKIP-BY-MEASUREMENT with the measured
  county-wide count and the named blocker, and NOTHING was written beyond the
  manifest and close report. FALSIFIER: a skip with capture files present, or
  an unmeasured skip.
- A4 no donor-charge overlap: no parcel-sales/address/PTAX capture here, and no
  file outside slices/historical/ written. FALSIFIER: any such capture or file.
## NON-GOALS

- No donor joins or analysis; names captured, never interpreted.
- No CRS portal queries. No git. No context-layer captures.

## DEFECT LEDGER

- D1: RESOLVED AT AUTHORING 2026-11-24 (judge-measured): PIN field name AND
  FORMAT are known — `pin`, 18-char dashed, replace() normalization required.
  The PRE-LOCK-PROBE now only confirms the composed form executes. A genuine
  unsliceable dataset or a rejected query form is a measured skip (STOP
  condition in G3), never a workaround.
- D2: 2013–March 2015 vintage boundary is hard (dataset description); no
  extension to later years.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- pin10 universe = 5,137 DISTINCT pin10 values from tables/w44_parcels_stage8.csv
  (5,230 data rows; 93 duplicate rows across 49 duplicated PINs). Re-derive and
  print; report any difference; never tune to match.
