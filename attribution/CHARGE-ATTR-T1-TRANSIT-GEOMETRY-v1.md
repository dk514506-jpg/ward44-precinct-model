---
charge_id: CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage transit
  geometry (the Brown Line corridor is central to the narrative).
addressee seat: one capture seat (CTA / City of Chicago open-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/transit-v1/

## PRIMARY OBJECTIVE
Capture fixed transit geometry serving ward 44 — CTA rail lines and
station points (Brown/Red traversing or bounding the ward) — and the
straight-line distance from every axis PIN to its nearest rail station
(and nearest Brown Line station separately), with walk-band buckets.
Bus routes are a named OPEN.

## SOURCE LADDER (probe before bulk)
- PRIMARY: City of Chicago Data Portal — CTA 'L' lines shapefile +
  CTA stations/entrances points.
- FALLBACK: CTA developer static feeds (GTFS), cited.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79

## ANALYSIS (pre-registration)
Under captures/transit-v1/:
1. t1-source-probe.md (first; byte-stable).
2. t1-rail-lines.geojson + t1-stations.geojson: ward-intersecting
   lines labeled (Brown Line explicitly), station points in the ward
   bounding box.
3. t1-pin-station-distance.csv: all 5,133 axis PINs → nearest rail
   station (meters, straight-line), nearest Brown Line station
   separately, walk bands ≤400m / 400-800m / 800-1600m / >1600m
   (5-10-20-minute convention, declared); census sums to 5,133.
   FALSIFIER: any count gap.
4. close-T1-transit.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Distance census: 5,133/5,133 PINs valued or reasoned. FALSIFIER:
      any silent PIN.
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.

## NON-GOALS
No bus routes (OPEN); no service/ridership series (OPEN); no narrative.

## DEFECT LEDGER
1. Straight-line, not network walk distance — stated in every output
   header; network upgrade is a named OPEN.
2. Stations vs entrances layer choice is pinned in the probe; switching
   after the census is a defect.
3. Current-system vintage: pre-2009 Brown Line expansion state NOT
   captured (named OPEN with historical source).

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 80. Session persisted; costUsd measured. Tiering: flash tier.