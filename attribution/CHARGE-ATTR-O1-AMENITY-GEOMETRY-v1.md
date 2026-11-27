---
charge_id: CHARGE-ATTR-O1-AMENITY-GEOMETRY-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: stage the remaining
  named gap captures as listed.
addressee seat: one capture seat (Chicago Park District / City of Chicago / CPS open-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: attribution/captures/amenity-geometry-v1/

## PRIMARY OBJECTIVE
Capture amenity geometry bounding the neighborhood's quality-of-life
claims: park/open-space polygons (Chicago Park District), public
school facility locations and attendance boundaries where published,
and public-library branch points — the amenity layer for the
residential-street narrative.

## SOURCE LADDER (probe before bulk)
- PRIMARY: City of Chicago Data Portal — parks, school locations
  (CPS), school attendance boundaries (where published), library
  locations.
- FALLBACK: Chicago Park District published maps (cited, not
  quantified).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79

## ANALYSIS (pre-registration)
Under captures/amenity-geometry-v1/:
1. o1-source-probe.md (first; byte-stable).
2. o1-parks.geojson + o1-schools.geojson (+ attendance boundaries
   where published) + o1-libraries.geojson: intersecting features with
   names carried as-published.
3. o1-pin-amenity-distance.csv: axis PIN → nearest park, school,
   library (straight-line meters, bands declared as in T1); census
   sums to 5,133. FALSIFIER: count gap.
4. close-O1-amenities.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Conservation census: every expected unit accounted or reasoned.
      FALSIFIER: any silent unit or count gap.
- [ ] Determinism byte-identical re-runs of derived CSVs. FALSIFIER:
      sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
      FALSIFIER: drift/foreign event.

## NON-GOALS
No school-quality metrics (attendance geometry only; CPS
performance data is a separate named OPEN with framing review);
no narrative.

## DEFECT LEDGER
1. Attendance boundaries are district-published and change by year;
   vintage declared; a historical boundary series is a named OPEN.
2. Straight-line distances (T1 convention) declared in headers.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 80.