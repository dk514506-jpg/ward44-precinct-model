---
charge_id: CHARGE-ATTR-C1-CRIME-PANEL-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the remaining
  named gap captures as listed.
addressee seat: one capture seat (City of Chicago Data Portal host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: attribution/captures/crime-panel-v1/

## PRIMARY OBJECTIVE
Capture the crime incident panel for the ward (or bounding tracts):
incident-level records 2001-2026 as published (date, type, block-level
geocode), aggregated in the readout to tract-year counts by FBI-urable
vs non-urable classes — a standard covariate and the safety axis of
the neighborhood-change narrative. Framing discipline: counts and
rates only, never characterizations of areas or populations.

## SOURCE LADDER (probe before bulk)
- PRIMARY: City of Chicago Data Portal (Socrata host
  data.cityofchicago.org) crimes-2001-to-present. HOST + DATASET ID are
  PINNED BY THE PROBE, not assumed: the probe records the resolved
  resource id, export format, column list, licensed size (row count and
  MB) and the ward-44 filter clause BEFORE any bulk; a ladder rung with
  no resolved id/size is NOT DISPATCHABLE (STOP-until-resolved, never
  probe-into-bulk in one pass).
- FILTER / NO-CITYWIDE: the capture is bounded to the ward-44 tract/BG
  set (S1-A2); the full citywide table is NEVER captured. A declared
  size ceiling (probe-measured row ceiling) gates every chunk; a chunk
  exceeding the ceiling STOPS and reports, never silently spans the city.
- BOUNDING: the ward boundary polygon M4 (pinned) is the filter; the
  boundary mode is PINNED (S1-A4), not seat-chosen.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
3. verified/stage-1/M5-census-blocks-2020.csv
   sha256 fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278
   (2020 census blocks: the_geom, block_full 15-char, tract_fips — the
   only geography that can assign incidents to tracts and enumerate the
   ward-44 tract universe; 38,784 data rows)

## ANALYSIS (pre-registration)
Under captures/crime-panel-v1/:
1. c1-source-probe.md (first; byte-stable).
2. c1-incidents-ward44.csv: incident rows as published (no
   reclassification), ward-filtered with the edge rule applied.
3. c1-tract-year-counts.csv: counts by year × class group × TRACT —
   output grain is TRACT-YEAR (objective + artifact name); census block
   is an intermediate only, never a second output grain. UNIVERSE
   PINNED FIRST: enumerate the ward-44 tract set as M4-boundary ∩
   census tract of frozen input 3 (the tract count and the full GEOID
   list are a deliverable, c1-universe.csv), and carry a reachability
   census (tracts with zero incidents are carried as zero, never
   dropped). GEOGRAPHY ASSIGNMENT (one declared method): each incident's
   published block geocode / lat-lon is mapped to a 2020 census block
   of frozen input 3 and its tract is M5 tract_fips (= block_full[:11]);
   any spatial step runs under ~/miniconda/bin/python with shapely
   (STRtree) — the estate interpreter (a bare python3 lacks numpy and
   is NOT the pinned interpreter). 2020-geography-for-2001-2026 basis
   caveat is DEFECT LEDGER item 4. Census reconciles BOTH ways: every
   incident row lands in exactly one (year, class, tract) cell and the
   cell sum equals the incident-row total (row count pinned in the
   probe). FALSIFIER: any count gap, any incident row outside the
   pinned tract universe, or any universe GEOID absent from the census.
4. close-C1-crime-panel.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Conservation census: every expected unit accounted or reasoned.
      FALSIFIER: any silent unit or count gap.
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.

## NON-GOALS
No narrative or comparative claims; no demographic
cross-references in this capture (a later analysis charge owns any
join); the readout never characterizes populations.

## DEFECT LEDGER
1. Chicago crime data's geocoding is block-level (obfuscated
   addresses) — spatial joins are block-anchored, precision stated.
2. Reporting-practice changes across years are a basis caveat,
   recorded, not corrected.
3. The dataset is the CITY's record, not neighborhood experience;
   framing discipline (counts/rates only) is binding.
4. 2020 census geography (M5) is applied to 2001–2026 incidents as a
   FIXED geography, and M4 is a 2022 ward vintage; tract/block/ward
   boundaries changed inside the window. Cells are fixed-geography
   counts, never era-native counts; the vintage is labeled in every
   cell header and cells are never compared across a boundary change as
   if era-native.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 100.