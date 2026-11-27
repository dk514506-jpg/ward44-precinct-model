---
charge_id: CHARGE-ATTR-Z1-ZONING-v1 (amended per FOLD-T-panel)
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27; amendments per team panel fold.
addressee seat: one capture seat (City of Chicago open-data host(s) ONLY)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/zoning-v1/

## PRIMARY OBJECTIVE
Capture current zoning polygons for ward 44 AND the rezoning record for
the e7-covered era: (1) current zoning district polygons intersecting the
ward, joined to PIN at a declared grain; (2) the ward-44 zoning map
amendment / PD record from the already-captured e7 docket (2010-2026) at
cite-and-count grain — the policy timeline, explicitly bounded.

## SOURCE LADDER (probe before bulk)
- REUSE FIRST: attribution/captures/e7-zoning-docket.csv (already
  captured; sha256 ef9e978825f14296241089dd74c632b6b45d4bc1e3d51b6edc51e4650a759af0;
  1,035 rows). READ FIRST: it is a CITYWIDE Committee-on-Zoning docket
  with NO ward/address/PIN/action column and covers fileYear 2010-2026
  ONLY (0 rows before 2010). Its ward-44 projection = title free-text
  address ("at <num> <dir> <street>") matched to
  parcel-addresses-stage8.csv street strings; every matched row carries
  that match as its citation, unmatched rows are NOT ward-44 claims.
  Record the 2010-2026 overlap explicitly and declare that 1990-2009 is
  OUTSIDE this artifact. The match is mechanical: extract
  "<number> <direction> <street>" from title, normalize case/direction,
  match against normalized property_address in
  parcel-addresses-stage8.csv; the matched recordNumber set is the
  ward-44 candidate set and the unmatched rate is reported. Measured
  parse yield at staging: 929/1,035 titles carry an address-like string;
  the parse regex is pinned in the probe and its yield is a close figure.
- PRIMARY: City of Chicago Data Portal — current zoning polygons
  (dataset id, host, and byte size pinned in the probe receipt BEFORE
  bulk; ward-clipped query REQUIRED).
- FALLBACK: DPD published maps (cited, not quantified).
- TIMELINE BOUND: No 1990-2009 backfill in this capture — the amendment
  timeline is declared 2010-2026-bounded here (e7's actual span); the
  1990-2009 rezoning record is a named OPEN requiring a Council-journal
  source pinned in a later charge — never synthesized from e7.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
3. attribution/captures/e7-zoning-docket.csv
   sha256 ef9e978825f14296241089dd74c632b6b45d4bc1e3d51b6edc51e4650a759af0
4. attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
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
3. z1-rezoning-record.csv: ward-44 zoning map amendments + PDs — for the
   e7-covered era (2010-2026) one row per event with recordNumber (the
   citation), introductionDate, subject address (from title) and
   event_class ∈ {RECLASSIFICATION (title contains "Zoning
   Reclassification"), PD-AMENDMENT (title contains "Planned
   Development"), OTHER-ZONING}; the upzone/downzone DIRECTION is NOT
   populated from e7 (absent from the source) and is deferred to a later
   analysis charge with the ordinance-attachment text; completeness label
   per row (e7-sourced / RECORD-PARTIAL) never inferred. Measured parse
   anchors at staging: 884/1,035 titles contain "Zoning Reclassification",
   1 contains "Planned Development", 3 contain any zone-code text, 0 rows
   carry an ordinance number (recordNumber is the only citation field); a
   parse materially off these counts is a FALSIFIER. Title-class note:
   572 titles are "Misc. Transmittal" (a title category, measured); the
   status column is stage-coded 658/338/37/2 across 3-Council
   Introduction / 4-In Committee / 90-Final / 5-Council Consideration.
   Year basis: calendar year by introductionDate (ISO-with-offset;
   finalActionDate is not in the CSV) — declared.
4. z1-pd-parcels.csv: parcels under PD districts by PIN, corridor-tagged
   via the axis; containment rule (majority-area) declared.
5. close-Z1-zoning.md (skeleton first, marker last): provenance,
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
- [ ] Rezoning record: every row carries a citation — for e7-sourced rows
      the e7 recordNumber (the only citation field that file carries;
      measured: no ordinance column), for Council-journal rows the journal
      reference or ordinance number. FALSIFIER: an uncited event row.
- [ ] Determinism: derived CSVs re-built to byte-identical sha.
      FALSIFIER: sha drift.
- [ ] Fetch discipline: the seat's persisted session transcript shows no
      web_fetch/web_search/curl/HTTP event except to the pinned
      zoning-polygon host; the chunk-log file (path named in the probe)
      sha is recorded at gate and close and unchanged. FALSIFIER: any
      unpinned-host fetch event, or chunk-log/derived-CSV sha drift.

## NON-GOALS
No narrative or causal upzone→teardown inference (timeline supplied for
a LATER analysis charge); no historical polygon re-capture (named OPEN);
no 1990-2009 backfill (named OPEN per the timeline bound).

## DEFECT LEDGER
1. Current zoning is a snapshot; the amendment record is the time
   dimension and varies in completeness by era — labels carry this.
2. PD partial-parcel containment: majority-area rule declared, count of
   partial cases reported.
3. Council-record extraction is text-mining of legislative prose;
   ambiguous dates/actions carry RECORD-PARTIAL, never modernized.
4. e7 docket overlap recorded; double-extraction is a defect.
5. e7 ERA GAP: the docket spans 2010-2026; 1990-2009 is absent, so the
   timeline is right-censored and the early demolition context (T13M
   2006-08 band) has no zoning antecedent in this capture — carried as
   TIMELINE-BOUNDED-2010, never narrated as "no rezoning before 2010".
6. e7 has no ward field; ward-44 membership is a title-address match
   whose precision bounds every timeline count — the matched/unmatched
   address rate is a first-class close figure.
7. Map-number ≠ polygon: e7 rows cite "Zoning Map No. X-Y" (quarter-
   section index), not current polygons; row→map joins are indirect and
   reported as such.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 120.