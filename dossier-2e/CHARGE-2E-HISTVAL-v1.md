---
charge_id: CHARGE-2E-HISTVAL-v1
subject: Scout + retrieval — historical assessed values (pre-2022) for the ward
  PIN universe, extending the appeal-reduction window
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directive 2026-11-24 — "I want the long history
  available on disk first"; method per the campaign's established discipline
addressee_seat: retrieval seat, deepseek/deepseek-v4.1-flash, cmd -p --yolo lane,
  session PERSISTED, --max-turns 100
status: STAGED FOR DISPATCH
stage: /home/greenknight/ward44-model/dossier-2e/dossier-work/h-histval
related_plan: /home/greenknight/ward44-model/dossier-2e/PLAN-seatD-ownership.md
read_only_inputs:
  - /home/greenknight/ward44-model/tables/w44_parcels_stage8.csv
  - /home/greenknight/ward44-model/verified/stage-5/R6-assessed-values.csv
    (its year coverage is 2022-2026 — this charge extends BACKWARD)

## PRIMARY OBJECTIVE

Locate, verify, and capture the historical per-PIN assessed-value record (with
whatever appeal-stage columns the source carries — mailed/certified/board or
the historical schema's equivalents) for the in-ward pin10 universe, for every
tax year available BEFORE 2022 (target: 1999-2021), into
dossier-2e/dossier-work/h-histval/ as hash-pinned, census-documented captures.
A deliverable that captures years not verified to exist, or reports years
without their per-year row census, fails this charge. An honest
"the source begins at year X" finding is a valid close.

## SECONDARY GOALS (dependency order)

- G0 CATALOG SCOUT (DOMAIN-FILTERED): search the Cook County open-data catalog
  (datacatalog.cookcountyil.gov) for historical assessed-value datasets.
  CRITICAL METHOD RULE (campaign lesson, 2026-11-24): the catalog v1 endpoint
  searches FEDERATED across portals unless restricted — filter results to
  domain datacatalog.cookcountyil.gov (or verify each candidate's actual host
  via /api/views/<id>.json before use). The ids it54-y4c6 / 7qie-z5gv /
  6z8x-wfk4 fiascos were all federated-catalog artifacts. Candidates to probe
  (scout verifies, orchestrator does not pre-guarantee): "Assessor - Parcel
  Universe (Historical)" (referenced by the current Parcel Universe metadata
  page for 1999+ analyses), any "Assessor - Assessed Values" historical
  series, and the source dataset family the verified R6 was captured from
  (check manifests/stage-5-manifest.md for its id — the same family may
  expose earlier years). Probe each candidate with $limit=1 AND a year-coverage
  probe (min/max year via a bounded aggregate query) BEFORE selecting.
- G1 SOURCE MANIFEST: manifest-locked BEFORE any substantive capture —
  columns: capture_id, dataset_id, host, endpoint, query_template, fields,
  chunk_count, captured_at, file, sha256, row_count, year_coverage.
  PRE-LOCK-PROBE rows allowed (<= 2 calls per dataset, fields/years only).
- G2 CAPTURE: for the selected dataset(s), chunked slicing by pin
  (normalization per the observed format — dashed pin14 -> pin10 = first 10
  digits after dash-stripping; pin10-native datasets join directly), <= 500
  values per chunk, retry a failed chunk once at 250. Capture ALL available
  pre-2022 years for the in-ward universe. If the source is per-year datasets
  (one dataset id per year), capture each year's ward slice separately and
  manifest each.
- G3 CENSUS + INTEGRITY: per capture — sha256, row count, distinct pin10,
  per-YEAR row counts (the deliverable's whole point), rows outside the
  in-ward universe (must be 0), duplicate key count (pin10+year), and the
  resulting year-coverage table: which of 1999-2021 are covered, which are
  absent FROM THE SOURCE (declared, with the probe evidence), which failed.
  Write census_histval.md.
- G4 CLOSE REPORT: h-histval/close-report-histval.md — per-goal status,
  candidates probed with their year-coverages (so the principal sees what was
  rejected and why), declared gaps with named blockers, ambiguities. No cost
  figures from the seat.

## RULING CONTEXT (do not reopen)

- Free public Socrata only; no login; no purchases; no scraping behind walls.
- Seat writes ONLY inside
  /home/greenknight/ward44-model/dossier-2e/dossier-work/h-histval/.
  The ward44-model inputs are read-only. The seat never runs git.
- This charge does NO analysis (no reductions, no clusters) — pure capture;
  the consumer is Seat D.
- Facts-only; ambiguities recorded in the close report under AMBIGUITIES.

## ACCEPTANCE (each with falsifier)

- A1 every capture file exists, non-empty, sha256 in the manifest and
  reproduced by the orchestrator at gate. FALSIFIER: a sha that does not
  reproduce; a capture missing from the manifest.
- A2 every capture's pin10 set is a subset of the 5,137-distinct in-ward
  universe (derivation printed; dash-stripping derivation stated if the
  source is pin14/dashed). FALSIFIER: any row whose pin10 falls outside the
  universe.
- A3 the year-coverage table in census_histval.md states, for EVERY year
  1999-2021, one of: CAPTURED (with row count + distinct pin10s) /
  ABSENT-FROM-SOURCE (with the probe evidence) / FAILED (with the error). No
  year may be silently unmentioned. FALSIFIER: any year in 1999-2021 absent
  from the table; an ABSENT claim without probe evidence.
- A4 chunk unions cover the in-ward universe exactly once per captured year.
  FALSIFIER: a pin10 missing from a year's chunk set; a pin10 in two chunks
  with divergent results unexplained.
- A5 EMPTY slots stay EMPTY with named blockers; candidate datasets rejected
  at scout are listed with their probe evidence. FALSIFIER: any slot carrying
  a value the artifacts do not support.
- A6 no writes outside h-histval/. FALSIFIER: any file created or modified
  outside the workspace.

## NON-GOALS

- No reduction/ratio/cluster analysis (Seat D's job).
- No context-layer captures. No CRS portal queries. No git operations.

## DEFECT LEDGER

- D1: the federated-catalog trap (campaign lesson 2026-11-24) — every catalog
  hit must have its host verified via /api/views/<id>.json before it counts
  as a candidate; hits from other portals are recorded and discarded.
- D2: historical datasets may be per-year views with varying schemas; per-year
  captures are manifested separately and the census reconciles schemas.
- D3: "Assessor - Parcel Universe (Historical)" may carry assessed values
  only for certain years or only 3-roll cycles; the year-coverage probe
  settles it — an incomplete series is captured as-is and declared, never
  backfilled.
- D4: pre-2015 values may use a different value basis (e.g. pre-classification
  changes); the capture records what the source states, never normalizes.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- pin10 universe = 5,137 DISTINCT pin10 values from
  tables/w44_parcels_stage8.csv (5,230 data rows; 93 duplicate rows across
  49 duplicated PINs). Re-derive and print; report any difference.
- R6 (the extension target) covers 2022-2026 for 5,097 of those pin10s
  (89,697 rows) — verified by the orchestrator 2026-11-24; cite, do not
  re-derive.
