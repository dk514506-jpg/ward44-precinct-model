---
charge_id: CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1 (amended per FOLD-T-panel)
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: full parcel-geometry
  capture; amendments per team panel (TA/TE/TJ) fold.
addressee seat: one capture/analysis seat (REUSE-FIRST; network only to the
  pinned datacatalog.cookcountyil.gov dataset if the reuse layer fails)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/

## PRIMARY OBJECTIVE
Capture the Cook County parcel-boundary geometry for ward 44 and derive
the tax-PIN-vs-physical-land-parcel readout (the PIN10 unit/parcel dedup,
per the amendment set). REUSE FIRST: raw/stage-8/P1-parcels-2021-ward.geojson
(5,230 polygons / 5,137 distinct pin10; sha256
ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74; parent
raw/stage-8/P1-parcels-2021.geojson 16,923 features sha256
ee9c1a7457db4c599b748426dc4bb44882956eb24176473ae0c9a5e962463dd5) —
sha-pinned at gate; if it resolves, no bulk download is performed and the
probe records the reuse route. Only if the pinned P1 layer fails to resolve
does the ladder apply:
- PRIMARY (only if P1 absent): datacatalog.cookcountyil.gov resource
  77tz-riq7.geojson with $select=pin10,pinu,parceltype,the_geom and
  within_box(the_geom,41.97,-87.67,41.92,-87.63) (ward-clipped query
  REQUIRED; a full-county unconditional file is forbidden — probe must
  declare byte size and format before any bulk fetch). Verify the layer
  carries a PIN field joinable to assessor PIN10s BEFORE bulk; a layer
  without PIN joinability is NOT-DONE-SOURCE, reported, not worked around.
- Size anchors measured at staging: the within_box bbox query returns
  16,923 features / 7,281,356 bytes (the P1 parent); the ward extract is
  5,230 polygons / 2,986,128 bytes — a bulk fetch an order of magnitude
  above these is the forbidden full-county file.
- FALLBACK: Cook County clerk/recorded parcel index geometry.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. verified/stage-1/M4-ward44-boundary.geojson
   sha256 cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56
2. attribution/analysis/t13-demolition/t13-precinct-universe.csv
   sha256 86b8d74c1c4f7b0dad5b1e29f0289bb91a4cdf625eae9a9bbb559bdcfea65476
3. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
   (schema note: leading '#' comment line — skiprows=1 or the parse breaks)
4. attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
   sha256 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b
   (PIN14 column is named `pin`)
5. attribution/captures/e13-reschar-ward-universe.csv
   sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662
   (83,588 rows; join key: column pin is PIN14, pin10 = first 10 chars;
   measured columns include year, card, class, tieback_key_pin,
   pin_is_multiland, char_bldg_sf)
6. raw/stage-8/P1-parcels-2021-ward.geojson
   sha256 ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74
   (P1 cols: pin10, pinu, parceltype, pin14, pid, ward_precinct, geometry)

## ANALYSIS (pre-registration)
Under captures/parcel-geometry-v1/:
1. n4-source-probe.md (first; byte-stable): the resolved route — reuse
   receipt if P1 resolves (with both shas), else the ladder fetch receipt.
2. n4-parcels-ward44.geojson: parcel polygons intersecting the ward
   boundary (topology rule: representative interior point within M4 —
   measured: on the ward extract, centroid-within M4 = 5,229 features vs
   representative-point 5,230; the two rules differ by one feature at
   disk; the pinned 5,230/5,137 counts assume the representative-interior-
   point rule, and a centroid substitution is a FALSIFIER, not an
   optimization; any metric operation in EPSG:6454, NAD83(2011) Illinois
   East, metres), each feature carrying the source PIN10/PIN14 and an
   area_m2 column computed in EPSG:6454 (declared — downstream B1 and V2
   consume this column and never re-derive area; a ftUS coordinate area is
   FORBIDDEN as m²). Row/feature census stated at BOTH grains — polygon
   features and distinct PIN10 — with reproduction target 5,230 features /
   5,137 distinct PIN10 on the P1-reuse route (5,234 / 5,139 if intersect
   is chosen, a declared-forbidden alternative unless justified).
3. n4-taxpin-vs-physical.csv: per PIN10 — present-in-geometry flag,
   polygon id list (all parts, count), unit count (distinct PIN14 suffixes
   from the frozen address file), and a dedup group keyed on e13
   tieback_key_pin (the assessor's own multiland key — SHARED-ROOM merge
   class only). Physical-parcel count ward-wide = distinct PIN10 (5,133)
   MINUS the tieback collapse (expected ~25 → ~5,108). NEVER dedup by
   identical polygon geometry: measured, geometry-identity collapses 33
   groups of DISTINCT pins (false merges, 74 distinct pin10s) and cannot
   detect multi-part single parcels (49 multi-part pin10s). Census: axis
   PINs present/absent in geometry AND geometry PINs absent from the
   address universe (bidirectional), with reason; the 4 aggregate 99xx pins
   (1420999001, 1421999001, 1428999001, 1429999001) and any malformed PIN14
   (17 measured) reported explicitly, never absorbed.
4. n4-physical-parcels-by-precinct.csv: physical parcel count per precinct
   via representative-point spatial join to M2-2025
   (verified/stage-1/M2-precincts-2025.zip, sha256
   32eb5cfd5709902e84ae20339d4c5929865175ec48bee31d0d33068e820628fd, field
   ward_preci), one row per parcel (straddlers assigned to the rep-point
   precinct, count reported). If M2-2025 is not resolvable, this
   deliverable is NOT-DONE-DEPENDENCY, reported, never relabeled from the
   t13 denominators. Tax-PIN comparison: the DISTINCT-pin10 counts
   re-derived on the SAME M2 assignment — NOT the t13 table's 5,144 (that
   figure is the M1-based per-precinct partition sum; it double-counts
   straddling pins by 7 and rests on M1). Report the M1→M2 reassignment
   count (expected ~98 parcels / ~83 pin10 across 44004/44008) as its own
   line so the geometry-vintage move is never read as a tax-vs-physical
   signal. Physical total must sum to the ward total; per-precinct physical
   minus per-precinct M2-tax-pin, both on M2, with the residual enumerated.
5. close-N4-parcel-geometry.md (skeleton first, marker last): source
   provenance, feature census, join census, dedup method + result,
   per-precinct table, chunk-log sha, `usage.costUsd`.

## ACCEPTANCE (falsifier each)
- [ ] Probe precedes bulk and is byte-stable after; FALSIFIER: source
      route changed after probe without a dated in-close amendment.
- [ ] PIN join verified on sample before bulk; FALSIFIER: bulk download
      on an unverified join.
- [ ] Feature census reconciles: polygon features and distinct PIN10 each
      counted once, matching the pinned expected counts (5,230 features /
      5,137 pin10 reuse route) to ±0. FALSIFIER: duplicate features, a
      polygon that maps to two pin10s, or a count gap against the pinned
      expected value (not "the layer's metadata").
- [ ] Bidirectional dedup census: every one of the 5,133 axis PINs is
      accounted matched-or-unmatched-with-reason AND every geometry PIN10
      is accounted present-or-absent in the address universe — the 4
      aggregate 99xx pins and any malformed PIN14 are named with reason,
      never dropped; the tieback collapse is enumerated pin-by-pin.
      FALSIFIER: any silent PIN in either direction, or any
      phantom/malformed pin absorbed without a row.
- [ ] Per-precinct physical counts sum to the ward physical total and the
      per-precinct delta is computed on the M2 base with the M1→M2
      reassignment count on its own line. FALSIFIER: any unexplained gap
      or a mixed-base delta.
- [ ] Determinism: derived CSVs re-built (not paraphrased) to
      byte-identical sha. FALSIFIER: sha drift.
- [ ] Fetch discipline: if the P1 reuse route is taken, ZERO network
      fetches — no web_fetch/web_search/curl/HTTP tool event in the seat's
      persisted session transcript; the only host string in outputs is the
      inert P1 provenance citation. If the ladder route is taken,
      chunk-log.csv records one row per fetch and the sole host is the
      pinned datacatalog.cookcountyil.gov dataset. FALSIFIER: any fetch
      event on the reuse route, any foreign host, or any sha drift.

## NON-GOALS
No narrative claims; no corridor re-cut (a later charge may join
geometry to the axis); no building-footprint capture (B1 owns it); no
historical parcel fabric (named OPEN — today's boundaries only).

## DEFECT LEDGER
1. County parcel layers can lag the assessor universe (new
   subdivisions/platting); the PIN-match census IS the lag measure —
   unmatched PINs reported with reason, never forced.
2. Dedup keys on the assessor's own tieback/multiland structure, never on
   polygon identity (measured false-merge class).
3. Multi-lot and remnant parcels cross-referenced against e13 tieback as
   a secondary view, labeled.
4. Source licensing/attribution recorded in the probe receipt.
5. 2026 assessor universe vs capture-year geometry vintage mismatch is a
   basis caveat carried in the close (a 2021-vintage P1 layer counted
   against a 2026 PIN universe is stated, not hidden).
6. Aggregate/remnant PINs (1420999001 = 24 polygons spanning the ward;
   1421999001/1428999001/1429999001) are NOT assessor parcel pins and
   appear in geometry but not the address universe; 17 PIN14 values are
   malformed. Both are named in the census, never absorbed.
7. The t13-precinct-universe "5,144" is an M1-based PER-PRECINCT
   PARTITION SUM (11 double-counts: straddlers 1420999001×7 precincts,
   1421999001×2); it is never used as a distinct-PIN anchor.
8. M1→M2 precinct geometry drift (44004/44008 effectively swapped, IoU
   0.07/0.08; 98 parcels / 83 pin10 move) means any per-precinct
   tax-vs-physical delta must be computed on ONE base (M2) with the
   reassignment counted separately.
9. Area unit trap: EPSG:3435 is US-survey-feet (area ×10.76 vs m²); N4
   emits area_m2 in EPSG:6454 only.
10. REUSE-FIRST risk: the pinned P1 layer is 2021 vintage against the
   2026 PIN universe — the close records which vintage governs; a fresh
   county download would introduce a second vintage.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 150.