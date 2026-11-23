# WARD 44 KNOWLEDGE REPOSITORY — CHARTER (Stage 0)

Repository: /home/greenknight/ward44-model (git)
Purpose: staged, provenance-complete knowledge base of Chicago Ward 44 supporting
the Kalen Luciano campaign (2027 aldermanic). Model role: PLACEMENT of a fixed
democratic-socialist program; orchestrator messaging role is EDITORIAL ONLY.

## Directory contract
- `briefs/` — per-stage seat briefs (input, hashed at dispatch)
- `manifests/` — per-stage retrieval manifests: exact URLs/queries, expected
  filenames, expected schema, row-count bounds. THE demarcation artifact.
- `raw/stage-<N>/` — seat-downloaded files, exactly the manifest items
- `verified/stage-<N>/` — only files that passed the gate (written by the
  orchestrator at gate time, never by a seat)
- `tables/` — canonical folded tables, every row keyed to precinct_id (2022 map)
- `maps/` — rendered choropleths (one per stage fold as join-chain verification)
- `deliverables/` — stage censuses, gate receipts, fold reports
- `ledger.md` — append-only stage ledger: stage, manifest sha, gate verdict,
  seat/model, measured cost from session ledger, git tag
- `scratch-quarantine-S1S2/` — superseded free-roam seat output; not canonical,
  kept for re-verification or disposal

## Standing rules
1. Discovery is separated from retrieval. Seats never choose sources. A seat
   downloads exactly the manifest items; anything else is an OFF-MANIFEST
   finding, reported, never fetched.
2. Every canonical figure carries MEASURED(source file, row count) or
   ESTIMATE(method) labels. Gaps are declared with search trails, never
   backfilled. No synthetic values in measured slots.
3. Legacy-geography elections (pre-2022 remap) are flagged legacy and never
   silently joined to current precinct lines.
4. Ballot measures: official ballot-question text resolved before retrieval;
   popular nicknames are resolved against that text.
5. Every table key resolves to Stage 1 precinct geometry; any column renders
   as a choropleth via maps/render_map.py.
6. Cost discipline is mechanical: fixed evidence paths, batched commands,
   write-first appends, sized turn caps, Socrata CSV > binary downloads,
   per-seat cost from session ledger recorded in ledger.md at each gate;
   breach = gate FAIL.

## Stage plan (each gated on the previous fold)
0. Charter (this document)
1. Geography skeleton: 2022-remap precinct shapefile, ward 44 boundary,
   old->new precinct crosswalk
2. Election returns (Layer A): 2023 aldermanic/mayoral gen + runoff,
   2019 legacy-flagged, 2020/2024 generals
3. Ballot measures: BCH (2024), income-tax advisory (2024), five 2026 measures
4. Demographics: ACS block groups joined via Stage 1 geometry
5. Municipal signals: 311, crime, permits, assessor parcels
6. Institutions: neighborhood associations/block clubs inventory
7. Fold: canonical tables, Layer C strawman (principal edits), target sheet

## Stage state
- Stage 0: CLOSED this document
- Stage 1: SCOUT DISPATCHED (scout is read-only; downloads nothing)
