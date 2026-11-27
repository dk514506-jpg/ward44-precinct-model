---
charge_id: CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the remaining
  named gap captures as listed.
addressee seat: one capture seat (U.S. Census Bureau / IPACS-style open host(s) ONLY)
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
- PRIMARY: Census Bureau open APIs/FTP (decennial 1990/2000/2010/2020
  tract files; ACS 5-year series 2009-2024); NHGIS-style archives if
  public-access (license line recorded).
- GRAIN CHECK IN PROBE: tract grain with 1990 reachability declared;
  boundary vintage changes (1990/2000 tracts differ from 2010+) are
  handled by the declared crosswalk rule (2010 tracer where published)
  or carried as era-split panels, never silently spliced.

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
   row and era/vintage labels.
3. g1-boundary-crosswalk.md: the tract-vintage handling record
   (crosswalk used or era-split declared).
4. close-G1-demographic-panel.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Conservation census: every expected unit accounted or reasoned.
      FALSIFIER: any silent unit or count gap.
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