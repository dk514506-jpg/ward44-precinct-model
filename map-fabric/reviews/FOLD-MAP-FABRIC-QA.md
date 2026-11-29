# FOLD — MAP-FABRIC QA panel (three-body)
Folded 2026-11-29, Silvey (orchestrator). Costs (close-snapshot, DB
authoritative): TA4 muse-ember $0.028094 · TJ4 muse-spark-1.3-contributor
$0.027288 · TE4 mimo-v2.6-pro $0.125270 = **$0.180652 measured**.

## THE DECISIVE FINDING (TE4 dissent, disk-adjudicated by orchestrator)
TA4's draft class→band table assigned **211 = single family** and
**299 = multi-flat** by data-pattern inference. TE4 checked the estate
itself: `tables/class_translation.csv` (54 rows) is the OFFICIAL CCAO
dictionary already captured, with descriptions + buckets + ambiguity
flags. Per CCAO: **211 = "Apartment building with 2 to 6 units"**
(bucket flat_2_6) and **299 = "Residential condominium"** (bucket
condominium). TA4's reading was wrong on 2,523/5,230 rows (48.2% of
the ward's parcels). CONSEQUENCE: the amendment builds the class→band
map FROM the on-disk dictionary (never re-derived from patterns), with
the bucket→band residual split (flat_2_6 → duplex/three-flat/4-6;
multifamily_7plus → 7-12/13-30/31-50/51+; condominium → its own
designation, not a rental band) resolved by unit_count where numeric.
This dissent alone changed the band derivation for half the ward —
exactly what the engineer seat is for.

## CONSENSUS BLOCKING SET (ratification required)
- **B1** — Grain contradiction: 5,230 features vs **5,137 distinct
  pin10** (49 dups, 93 excess features; `poly_id` is the true unique
  key). Master grain = **poly_id-row** (row-per-polygon); pin10-unique
  replaced by a pin10-collision register (49 rows, tagged).
- **B2** — Class→band mapping published IN THE CHARGE, built from
  `tables/class_translation.csv` (54 classes, 8 buckets) + the
  bucket→band split above + unit_count precedence; condominiums are a
  designation, not a rental band; ambiguity-flagged classes map to
  UNKNOWN with the flag carried.
- **B3** — Signal precedence written down: unit_count (numeric) >
  official class bucket > footprint stories/area (stories present on
  only 52%; year_built on 57.3% — footprint inference is a THIRD
  signal, honestly weak); collisions logged per row.
- **B4** — Violations join SPECIFIED: e15 carries address+lat/lon, NO
  pin column. Join = normalized address match against
  assessor-parcel-addresses (measured ceiling: **53.2% exact**, 53.2%
  normalized — structural, not normalization); unmatched rows are
  UNMATCHED (counted, listed, never dropped or guessed); spatial
  fallback (lat/lon → parcel polygon point-in-polygon) only if
  principal approves it as a second method (TE4 recommends yes:
  geocodes exist on 8,710/8,713 rows).
- **B5** — Violations semantics: "open-case flag" defined per
  disposition (Non-Suit/Default/blank = unresolved-until-evidence;
  Liable/Not Liable/Adj-Performance = resolved); fine total = sum of
  imposed_fine + admin_costs; 2020+ slice = 539 rows, 191 with
  nonzero fines (measured, reconciles).
- **B6** — CRS: neither geojson declares a CRS (convention-only
  WGS84); acceptance check becomes explicit: assert lon/lat bounds in
  ward bbox on every feature; any reprojection declares CRS strings
  in output files.
- **B7** — UNKNOWN operationalized: per-band-source counts are a
  required table; zero/blank unit_count = 4,186/5,230 (80.0%);
  unknown-band floor ~8% by class absence alone; no threshold gate —
  honesty by reporting.
- **B8** — School overlay: **∅ on disk** (no 78x classes, institutions
  carry no PIN/address columns). Rule rewritten: match by
  address-join against assessor addresses + name-similarity against
  institution graph; expected yield small; declared GAP if ∅.
- **B9** — Business parcels: 3xx classes via the dictionary bucket
  commercial_mixed (19 classes); proximity rule dropped unless
  principal wants it (TE4: adds fuzz for little signal).
- **B10** — e15 row count is **8,713** data rows (charge said 8,714 —
  header line counted); A6-style re-pin correction.
- **B11** — assessed_value: 395 rows (7.6%) are 0/blank — carried as
  assessment-UNKNOWN, never imputed to mean.
- **B12** — Footprint vintage: b1 height column ABSENT, source vintage
  ~2015 (syp8-uezg) — stamped on every footprint-inferred band.

## ADVISORY SET (adopted at fold unless struck)
TA4 advisory items + TE4 precision corrections (4,029 exactly-0.0 vs
4,186 zero-or-blank phrasing; 49-pin dup register shape; normalization
edge cases) + TJ4 advisories (per-plate render specs, M2 mechanical
set). TE4's S1-3 severity downgrade (dictionary exists) adopted —
blocking becomes B2 as above.

## METERING
TA4 $0.028094 · TJ4 $0.027288 · TE4 $0.125270 → panel $0.180652;
re-trued at final fold from opencode DB.

## NEXT
Principal ratifies B1–B12 (+ advisory) → orchestrator amends the
fabric charge (dictionary-grounded band map, grain fix, join spec) →
re-pin → dispatch on principal order.
