---
charge_id: CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the remaining
  named gap captures as listed.
addressee seat: one capture seat (U.S. Census Bureau open host(s) — and a named public NHGIS/IPUMS host only if the probe resolves it and records its license — ONLY)
status: STAGED — NOT DISPATCHED
stage: attribution/captures/demographic-panel-v1/

## PRIMARY OBJECTIVE
Capture the demographic time panel for the tracts/block-groups
covering ward 44: population, household income, race/ethnicity
composition, housing tenure (owner/renter), vacancy, and educational
attainment — 1990/2000/2010/2020 decennial + ACS where offered, at the
finest published grain — the axis the gentrification literature is
built on and the estate entirely lacks over time.

## SOURCE LADDER (probe before bulk)
- PRIMARY: U.S. Census Bureau open host (api.census.gov / www2.
  census.gov FTP). HOST + DATASET/TABLE IDs are PINNED BY THE PROBE,
  not assumed: the probe records, per rung, the resolved endpoint,
  decennial summary-file or ACS table id, vintage, format, licensed
  size, and the ward-44 geography clause (tract/BG GEOID list) BEFORE
  any bulk; a rung with no resolved id/table/size is NOT DISPATCHABLE
  (STOP-until-resolved). "NHGIS-style archive" is usable only if the
  probe resolves a public host and records its license line; otherwise
  that rung is EMPTY: unreachable.
- FILTER / NO-CITYWIDE: every query is bound to the pinned ward-44
  tract/BG GEOID set; the full county/state/national table is NEVER
  pulled. A declared size ceiling gates every request; a request
  exceeding it STOPS.
- GRAIN CHECK IN PROBE: the per-era output grain is PINNED before bulk:
  1990/2000 decennial rows are TRACT-grain (1990 reachability MEASURED
  before bulk, never merely declared; any era/metric unreachable at the
  pinned grain returns EMPTY:<reason> for those cells, never
  reconstructed, never imputed); 2010/2020 decennial and ACS rows are
  BLOCK-GROUP-grain (the frozen e22 anchor grain, 12-digit geoid).
  Every panel row carries a geography-level column (TRACT |
  BLOCK-GROUP) and era/vintage labels; eras and levels are never
  silently spliced. Boundary vintage changes (1990/2000 tracts differ
  from 2010+; 2010 differs from 2020) are handled by the PINNED
  crosswalk rule (PA5-S2-A3) or carried as era-split panels, never
  silently spliced. The probe SELECTS and DECLARES crosswalk-vs-
  era-split before bulk.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv
   sha256 1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9
   (the 2010+ block-group anchor the panel extends backward from)

## ANALYSIS (pre-registration)
Under captures/demographic-panel-v1/:
1. g1-source-probe.md (first; byte-stable; declares the year-window and
   boundary-vintage handling).
2. g1-demographic-panel.csv: geography × year × metric (population,
   median household income, race/ethnicity shares, owner/renter units,
   vacancy rate, bachelor's+ share), with source-table citation per
   row, era/vintage labels, and the per-row geography-level column
   (TRACT | BLOCK-GROUP per the pinned era rule). INCOME BASIS: income
   is carried BOTH nominal-as-published AND deflated to a stated base
   year (deflator named and pinned in the probe) — a nominal-only
   cross-decade series is barred. SHARE DENOMINATORS pinned per metric:
   race shares over total population; owner/renter over occupied
   housing units; vacancy over total housing units; bachelor's+ over
   population age 25+; each denominator cited with its source table.
3. g1-boundary-crosswalk.md: the tract-vintage handling record
   (crosswalk used or era-split declared).
4. close-G1-demographic-panel.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Conservation census: the expected cell universe is enumerated
      FIRST (the probe-declared ward-44 tract GEOID list × 1990/2000
      years, plus the probe-declared block-group GEOID list ×
      2010/2020/ACS years); every expected (geography × year) cell is
      present for each metric or reason-coded EMPTY:<named reason
      (e.g. unreachable-1990)>, never silently absent; zero-valued
      cells are carried as zero, never dropped. FALSIFIER: any silent
      cell, any count gap, or any row whose geography-level column does
      not match its era's pinned grain.
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.

## NON-GOALS
No causal or narrative claims (a later analysis charge owns
trend language); no tract-level aggregation above published grain;
R-B3 binds.

## DEFECT LEDGER
1. Boundary vintages differ by decade — era-split panels or a
   published crosswalk; silent splicing is a defect.
2. ACS margins of error ride every estimate post-2009; MOE columns
   carried, never dropped.
3. 1990 tract income data at tract grain is partially reconstructed in
   modern archives; reachability declared in the probe.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 100.