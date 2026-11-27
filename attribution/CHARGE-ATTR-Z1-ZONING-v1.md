---
charge_id: CHARGE-ATTR-Z1-ZONING-v1 (amended per FOLD-T-panel)
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27; amendments per team panel fold.
addressee seat: one capture seat (City of Chicago open-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/zoning-v1/

## PRIMARY OBJECTIVE
Capture current zoning district polygons intersecting ward 44, joined
to PIN at a declared grain — the policy-geography layer the narrative's
later rezoning-timeline analysis will need. (The rezoning-event record
is out of scope per principal directive: the on-disk e7 docket is
citywide and ward-projection from it is barred; see TIMELINE BOUND.)

## SOURCE LADDER (probe before bulk)
- PRIMARY: City of Chicago Data Portal — current zoning polygons
  (dataset id, host, and byte size pinned in the probe receipt BEFORE
  bulk; ward-clipped query REQUIRED).
- FALLBACK: DPD published maps (cited, not quantified).
- TIMELINE BOUND (principal directive 2026-11-27: nothing citywide):
  the rezoning-record leg is REMOVED from this charge entirely. The
  on-disk e7 docket is citywide (no ward field); projecting it to the
  ward via title-address matching is barred by principal order, and e7
  is not a frozen input of this charge. The ward-44 rezoning history
  (1990-2026) is a named OPEN requiring a WARD-SCOPED source — e.g. a
  ward-scoped query of the council legislation record (if the portal
  supports ward/sponsor filters) or page-cited Council-journal mining —
  to be designed in a later charge. This capture delivers the current
  zoning polygon layer only.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
3. attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
   sha256 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b

## ANALYSIS (pre-registration)
Under captures/zoning-v1/:
1. z1-source-probe.md (first; byte-stable).
2. z1-zoning-ward44.geojson: current zoning polygons intersecting the
   ward (topology: polygon intersects M4; metric work in EPSG:6454
   metres); district-class census — area share (polygon area in ward /
   ward area) and PIN-count share (each axis pin assigned to the district
   holding the MAJORITY of the pin's parcel area, sliver/ambiguous pins
   counted and reported, per the D1 majority-area convention), grains
   declared.
3. z1-pd-parcels.csv
4. z1-pd-parcels.csv: parcels under PD districts by PIN, corridor-tagged
   via the axis; containment rule (majority-area) declared.
4. close-Z1-zoning.md (skeleton first, marker last): provenance,
   censuses, the 2010-2026 timeline summary (TIMELINE-BOUNDED-2010),
   chunk-log sha, `usage.costUsd`.

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk, byte-stable; FALSIFIER: route change without
      dated in-close amendment.
- [ ] Zoning census: every intersecting polygon counted exactly once
      against the layer's own feature count (pinned in the probe); every
      one of the 5,133 axis pins assigned to exactly one district
      (majority-area) or declared AMBIGUOUS-SLIVER with the count
      reported; district area-share and PIN-share computed on those
      declared grains and summing to 100%. FALSIFIER: a duplicate
      polygon, an unassigned non-sliver pin, or shares that do not sum.
- [ ] Determinism: derived CSVs re-built to byte-identical sha.
      FALSIFIER: sha drift.
- [ ] Fetch discipline: the seat's persisted session transcript shows no
      web_fetch/web_search/curl/HTTP event except to the pinned
      zoning-polygon host; the chunk-log file (path named in the probe)
      sha is recorded at gate and close and unchanged. FALSIFIER: any
      unpinned-host fetch event, or chunk-log/derived-CSV sha drift.

## NON-GOALS
No narrative or causal inference; no historical polygon re-capture
(named OPEN); NO citywide-sourced data of any kind (principal bar) —
the rezoning-event record and the 1990-2009 history are named OPENs for
a ward-scoped later charge.

## DEFECT LEDGER
1. Current zoning is a snapshot; the amendment record is the time
   dimension and varies in completeness by era — labels carry this.
2. PD partial-parcel containment: majority-area rule declared, count of
   partial cases reported.
3. PRINCIPAL BAR (2026-11-27): the citywide e7 docket is NOT a source
   for this charge; ward-projection from citywide legislative text is
   barred by principal order. The ward-44 rezoning timeline (1990-2026)
   is a named OPEN for a ward-scoped later charge.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 120.