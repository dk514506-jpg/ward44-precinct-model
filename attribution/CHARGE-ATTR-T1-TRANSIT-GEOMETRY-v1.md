---
charge_id: CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1 (amended per FOLD-T-panel)
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27; amendments per team panel fold
  (T1-A1..A4 + TE-T1-1..2; fold F4 ruling concretized: PIN coordinates
  from the pinned P1 parcel layer — a geocoder is a rejected unpinned
  external dependency).
addressee seat: one capture seat (City of Chicago Data Portal / CTA open-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/transit-v1/

## PRIMARY OBJECTIVE
Capture fixed transit geometry serving ward 44 — CTA rail lines and
station points — and the straight-line distance from every axis PIN to
its nearest rail station (and nearest Brown Line station separately via
a declared roster), with walk-band buckets. Bus routes named OPEN.

## SOURCE LADDER (probe before bulk)
- PRIMARY: City of Chicago Data Portal — CTA 'L' lines shapefile
  (dataset id + host + byte size pinned in the probe receipt BEFORE
  bulk) + CTA stations/entrances points. The lines shapefile is REQUIRED
  for the Brown-Line labeling and for the separately-computed
  nearest-Brown-Line column; a station-points-only route is
  NOT-DONE-SOURCE for the Brown-Line deliverables.
- FALLBACK: CTA developer static feeds (GTFS) with its routes/stops
  parsed to the same roster.
- REUSE (partial, declared): tables/w44_transit_points.csv (sha
  9232082a64470c42acef695e13eab10a66ee315bf6da028e753d384437de0af3; 9
  rail stations, 4 in-ward) and raw/stage-7c/T2-rail-stations.json (sha
  f7786ee7e9d0dbde8e7a2c21588046f7a3d7a42c52ab518a60c03366b106babe)
  supply station POINTS with no route attribution and with known holes
  (Paulina absent, Brown-Line Addison absent per the S7c census) —
  usable only after the PRIMARY roster fills the line identity.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
   (leading '#' comment line — skiprows=1; columns pin10,class,street,address —
   no coordinates)
3. raw/stage-8/P1-parcels-2021-ward.geojson
   sha256 ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74
   (5,230 polygons / 5,137 distinct pin10; the PIN representative-point
   source — it covers all 5,133 axis pins, measured)

## ANALYSIS (pre-registration)
Under captures/transit-v1/:
1. t1-source-probe.md (first; byte-stable): including the station→route
   roster declared explicitly (in-ward: Addison=Red, Belmont=Red/Brown/
   Purple, Southport=Brown, Wellington=Brown) extended to the search
   radius; Paulina (Brown) presence/absence recorded as a coverage fact,
   never silently omitted from the Brown-Line nearest computation.
2. t1-rail-lines.geojson + t1-stations.geojson: ward-intersecting lines
   labeled (Brown Line explicitly, via the T1-A2 roster); station points
   = ALL stations within the declared search radius R (R = 3,000 m from
   any ward parcel, declared — a rectangular bbox is NOT the search set)
   so edge pins see their true nearest station (Diversey, 7 m outside
   the boundary, must be available).
3. t1-pin-station-distance.csv: all 5,133 axis PINs → nearest rail
   station, nearest Brown Line station separately, and band assignment;
   distances in METRES, straight-line, computed in EPSG:6454 (reproject
   PIN representative points and station points to metres before
   measuring — a degrees-based distance is FORBIDDEN); PIN point =
   polygon representative interior point (topology declared); the 10
   UNKNOWN-address pins (measured: address is literally "UNKNOWN" on
   10/5,133 axis rows; no empty or case-variant values) still receive a
   geometry point and are flagged ADDR-UNKNOWN, never dropped. Bands
   ≤400 / 400-800 / 800-1600 / >1600 m (5-10-20-minute at 80 m/min,
   declared). Census sums to 5,133, each PIN in exactly one band.
   FALSIFIER: any count gap, any degree-scaled distance, or a pin in two
   bands.
4. close-T1-transit.md (skeleton first, marker last).

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: unverified bulk.
- [ ] Distance census: 5,133/5,133 PINs valued or reasoned; each PIN in
      exactly one band. FALSIFIER: any silent PIN or double-banded pin.
- [ ] Station conservation: the station set equals the full count of CTA
      rail stations within R (count pinned in the probe), includes the
      named in-ward four (Addison, Belmont, Southport, Wellington) and a
      declared Brown-Line roster; the nearest-station assignment for each
      of the 5,133 pins names a station from that set. Measured
      outside-ward station distances from the existing T2 payload
      (EPSG:6454, ward polygon to station point): Diversey 7 m, Sheridan
      132 m, Fullerton 828 m, Wilson 1,148 m, Lawrence 1,656 m;
      Addison/Belmont/Southport/Wellington inside (0 m). The radius set
      must surface Diversey; a station set that drops it fails
      conservation. FALSIFIER: a missing station within R, or a
      nearest-station answer from outside the declared set.
- [ ] Determinism: derived CSVs re-built to byte-identical sha.
      FALSIFIER: sha drift.
- [ ] Fetch discipline: no web_fetch/web_search/curl/HTTP event except to
      the pinned CTA/Data-Portal host(s) named in the probe; the
      chunk-log file (path named in the probe) sha recorded at gate and
      close and unchanged. FALSIFIER: any unpinned-host fetch, chunk-log
      sha drift, or derived-CSV sha drift.

## NON-GOALS
No bus routes (OPEN); no service/ridership series (OPEN); no narrative.

## DEFECT LEDGER
1. Straight-line, not network walk distance — stated in every output
   header; network upgrade is a named OPEN.
2. Stations vs entrances layer choice is pinned in the probe; switching
   after the census is a defect.
3. Current-system vintage: pre-2009 Brown Line expansion state NOT
   captured (named OPEN with historical source).
4. Coordinate derivation: distances rest on PIN representative points
   from P1 geometry, not geocoded addresses; 10 axis addresses are
   literally UNKNOWN and are flagged ADDR-UNKNOWN but still measured; a
   degenerate/empty parcel would be declared EMPTY, never assigned a
   fabricated point.
5. Line identity is a declared ROSTER, not a source attribute: no
   station on disk carries route/line tags (lines_served blank on all
   442 transit rows), and the OSM payload omits Paulina (Brown) and the
   Brown-Line Addison — the probe must reconcile the CTA roster against
   these holes so the Brown-Line nearest column is not biased by an
   incomplete station set.
6. Search-radius edge effects: a strict inside-ward test would drop
   Diversey (7 m outside), the nearest station for the northeast pins —
   the radius rule governs, and the boundary-adjacent assignment is
   reported.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 80.