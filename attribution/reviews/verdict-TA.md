# VERDICT — Seat T-A (ARCHITECT body, team review of N4/Z1/B1/T1)

Review ordering: S1→S2→S3→S4, each charge's review completed before the next.
Blind: I read no sibling verdict for this panel. I read only the four charges,
the two named precedents (verdict-NQ.md, close-N2-corridor.md), sibling CHARGE
texts for cross-charge consistency (D1/V2/B1/O1/L1/VP1/T13R), and on-disk data.
No charge edited. No deletions. Writes are my verdict file only.

## LANE / BILLING (verbatim per brief)
cmd lane → api.commandcode.ai → GOAT plan. Not OpenRouter, not Nous, not Xiaomi.
Model: deepseek/deepseek-v4.1-flash (TA seat per dispatch; cap 150).

## SUBJECT PINS (full sha256, verified in sequence)
- S1 `attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md` — FIRST ACTION sha256
  `3dce3d22da55bae34d173460d8b9f689957154d0d999bf54bb61a5ff87e2590c` — prefix
  `3dce3d22da55bae3` MATCH. Review proceeds.
- S2 `attribution/CHARGE-ATTR-Z1-ZONING-v1.md` — sha256
  `ad58cbeecdf10ce23a2f941f9ead0c3a9c9115ebcf4677f9a5295e27e025b8dd` — prefix
  `ad58cbeecdf10ce2` MATCH.
- S3 `attribution/CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1.md` — sha256
  `bc2cde511ed10868f374c5bc6fb52063306226054dd5bfb33b71bf5598f10fc6` — prefix
  `bc2cde511ed10868` MATCH.
- S4 `attribution/CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1.md` — sha256
  `7d306c83898936dceb3c11388c2ef48f6dad0d03e784954f235d96dee29a54bf` — prefix
  `7d306c83898936dc` MATCH.

## HEADER VERDICTS

- S1 (N4 parcel geometry): **UNSOUND** (7 amendments; N4-A1/A2 blocking)
- S2 (Z1 zoning): **SOUND-WITH-AMENDMENTS** (5 amendments; Z1-A1/A2 blocking)
- S3 (B1 footprints): **SOUND-WITH-AMENDMENTS** (5 amendments; B1-A1/A2 blocking)
- S4 (T1 transit): **SOUND-WITH-AMENDMENTS** (4 amendments; T1-A1/A2 blocking)

---

# S1 — CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1

**VERDICT: UNSOUND** (repairable by the seven amendments below — the repairs are
substantial enough to constitute a v2 rewrite of the ANALYSIS core, not a wording
tune). Charge sha verified `3dce3d22…e2590c` MATCH.

## Discrimination at disk (all four frozen inputs re-measured)

| input | sha256 (measured) | vs charge | rows |
|---|---|---|---|
| M4-ward44-boundary.geojson | `cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56` | MATCH | 1 MultiPolygon |
| t13-precinct-universe.csv | `86b8d74c1c4f7b0dad5b1e29f0289bb91a4cdf625eae9a9bbb559bdcfea65476` | MATCH | 24 data rows |
| n2-corridor-axis.csv | `bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79` | MATCH | 5,133 pin10 |
| parcel-addresses-stage8.csv | `95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b` | MATCH | 18,187 rows / 5,133 pin10 |

All four resolve. The falsification risk is not in the pins — it is in the
decision rules layered on top of them.

## S1-A. EXECUTABILITY — FAIL (needs N4-A1, N4-A4, N4-A5)

- **FAIL-1 (blocking): the estate already HAS a Cook County parcel layer, and the
  charge has no REUSE-FIRST clause (N4-A1).** Measured on disk:
  `raw/stage-8/P1-parcels-2021-ward.geojson` (5,230 polygons; 5,137 distinct
  pin10; sha `ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74`)
  and its county parent `raw/stage-8/P1-parcels-2021.geojson` (16,923 features;
  sha `ee9c1a7457db4c599b748426dc4bb44882956eb24176473ae0c9a5e962463dd5`),
  retrieved per `deliverables/S8-census.md` l.22 from
  `datacatalog.cookcountyil.gov/resource/77tz-riq7.geojson` (`$select=pin10,pinu,
  parceltype,the_geom`, `within_box` clip, `$limit=20000`). It carries the exact
  fields N4 demands (PIN join verified) — PIN joinability is proven on disk, not
  a probe question. Yet the charge's PRIMARY objective asserts "the physical-land-
  parcel count the estate lacks" and directs a fresh 150-turn county download.
  D1's precedent (l.30–33: "already captured — REUSE FIRST … sha pinned in the
  close at first read") is the estate convention this charge omits. Consequence:
  the seat either re-downloads (waste + a silent *vintage split* if the current
  county layer differs from the 2021 P1) or improvises reuse with no declared
  provenance. Must add REUSE-FIRST with the P1 path + sha as the primary route.
- **FAIL-2: the source ladder names a category, not a host/dataset (N4-A1).** "- PRIMARY:
  Cook County GIS Open Data parcel boundary layer (county open-data portal parcel
  polygon download; full-county file or ward-clipped extract as offered)." The
  FETCH LAW binds to "the source-ladder host(s) named in the probe receipt" — but
  the ladder names no host, no dataset id, no URL, and "as offered" is not a
  resolve target. Sibling geometry charges name concrete hosts (O1 l.19: "City of
  Chicago Data Portal — parks, school locations (CPS)…"; L1 l.19 similarly). N4
  is the only geometry charge whose ladder is a genre. The probe may discover, but
  "full-county file ... as offered" also invites a GB-scale county download with no
  size/format declaration before bulk — an executability and cap hazard (see S1-E).
  Pin the host + dataset id (the on-disk provenance already supplies it: 77tz-riq7
  on datacatalog.cookcountyil.gov) and the ward-clipped `within_box` route as PRIMARY.
- **FAIL-3: the dedup method is not executable to a true answer, and its declared
  form is falsified at disk (N4-A2 — see S1-B).** Handled in B; flagged here because
  it blocks the primary deliverable.

## S1-B. SPEC COMPLETENESS — FAIL (N4-A2 blocking; N4-A3, N4-A5 required)

- **B1 (blocking): the "geometry-dedup" rule inverts the truth on the real layer
  (N4-A2).** ANALYSIS item 3 prescribes: "where the layer is PIN-grained, dedup =
  identical polygon geometry after topology cleanup". Measured on
  `P1-parcels-2021-ward.geojson`:
  - **33 groups of byte-identical geometry, spanning 74 DISTINCT pin10s** (every
    group is a *different-PIN* pair/triple; 0 groups are same-PIN duplicates). E.g.
    `1428114079` (parceltype 1) and `1428114080` (parceltype 5) share one polygon;
    `1428119037/038/040/041` share another. Geometry-identity dedup would collapse
    74 legitimate distinct parcels into 33 — a **false collapse of 41 parcels**.
  - Conversely, **49 pin10s own >1 polygon with DISTINCT geometry** (142 polygons
    total; max 24 parts for `1420999001`) — these are multi-part physical parcels
    that geometry-identity dedup would NOT collapse (it never compares geometry
    *within* a PIN). So the declared method misses the only true intra-PIN merge
    class and manufactures a false inter-PIN class. The method must be replaced.
- **B2 (blocking): the core question is mis-framed against the actual PIN schema
  (N4-A2).** "how many of the 5,133 assessor PINs collapse onto how many distinct
  land parcels" — measured, the 18,187 address rows ARE the PIN14 (unit) grain and
  the 5,133 are PIN10 (land-parcel) grain: 4,082 PIN10s are single-unit (suffix
  `0000`), **1,051 PIN10s carry >1 PIN14 unit** (max 654 units on `1428207004`).
  So the PIN10 count 5,133 already IS the land-parcel count at township grain; the
  only further collapse is the e13 multiland/tieback class. The answer is derivable
  from the *frozen address file + e13* with no county geometry at all. Measured
  e13 (`attribution/captures/e13-reschar-ward-universe.csv`, sha
  `84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662`):
  `pin_is_multiland=true` on 27 pins (latest snapshot); tieback keys collapse
  25–29 pins (45–62 keys). Candidate physical-parcel count ≈ **5,133 − ~25 ≈ 5,108**,
  derived without geometry. The charge's deliverable-2 premise ("the estate lacks")
  is falsified.
- **B3: no CRS / projection / area declaration, but two downstream charges need
  parcel AREA (N4-A6).** `grep -i area` on the charge returns NOTHING. But B1
  (`CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1.md` l.43–46) requires "built-area /
  parcel-area ratio per corridor" and hard-gates on "the N4 parcel layer GATED";
  V2 (`CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1.md` l.18, l.36) STOP-guards on "N4
  parcel-geometry layer GATED (parcel areas)". If N4 ships EPSG:4326 GeoJSON with
  no `area_m2` column, B1/V2 must re-derive area — and the units trap is live:
  measured, the estate table's `lot_area_m2=686.669` equals the true metric area
  (EPSG:6454 = 687.19 m²) while the same feature in EPSG:3435 (US-survey-feet)
  reads **7,396.8** — a 10.76× error if ftUS is mislabeled m². N4 must declare a
  projected CRS and emit an `area_m2` column so B1/V2 consume, not re-derive.
- **B4: "intersecting the ward boundary" has no topology rule (N4-A6).** Measured
  on the county parent: `intersects(M4)` = 5,234 features / 5,139 pin10;
  `representative_point().within(M4)` = `centroid().within(M4)` = 5,230 / 5,137.
  The rule choice moves 4 features / 2 pins. The estate's S8 precedent (census l.47)
  used rep-point-in-M4 and reproduced 5,230; the charge must declare one rule (and
  its CRS for the test) or the census is non-reproducible.
- **B5: "every ward-44 intersecting parcel appears once" has no grain (N4-A3).**
  The layer is multi-polygon-per-PIN (142 polygons on 49 pins), so "once" must be
  declared as once-per-polygon-feature vs once-per-PIN10. S8's own convention
  (census l.50–52, 75) is distinct-PIN10 for building totals, polygon rows for the
  table. Name it.

## S1-C. ACCEPTANCE FALSIFIABILITY — FAIL AS WRITTEN (N4-A3, N4-A5)

- "Feature census reconciles: every ward-44 intersecting parcel appears once;
  FALSIFIER: duplicate features or a count gap vs **the layer's own metadata**." —
  "the layer's own metadata" is not pinned to a number; the metadata count is
  precisely the thing under test. Circular anchor. N4-A3 pins expected counts
  (5,230 features / 5,137 pin10 on the reuse route; 5,234 / 5,139 on the intersect
  route) with the grain.
- "Dedup census: every one of the 5,133 axis PINs is accounted matched-or-unmatched-
  with-reason." — **one-directional and empirically empty.** Measured: all 5,133
  address/axis pin10s ARE present in the geometry layer (`addr − geom = ∅`); the
  only asymmetry is the REVERSE direction — 4 geometry pin10s not in the address
  universe (`1420999001, 1421999001, 1428999001, 1429999001`) plus 17 malformed
  pin14 values (`…None`). A census that only asks "is each axis PIN matched?" will
  report 5,133 matched / 0 unmatched and miss the entire real anomaly. Must be
  bidirectional (N4-A5).
- "Per-precinct physical counts sum to the ward physical total and the tax-PIN delta
  is enumerated per precinct; FALSIFIER: any unexplained gap." — "unexplained" is a
  judgment, not mechanical; and the "expected" total is undefined because the
  reconciliation anchor is a partition sum (see S1-F leak 2, N4-A4).
- Determinism (sha drift) and chunk-log-sha lines: mechanical in intent, but the
  chunk-log line names no path and no prohibited-event form (N4-A5 hardens).

## S1-D. RISK & DEFECT COVERAGE — RIGHT CLASSES, FIVE MISSING (N4-A7)

- Ledger 1 (layer lags assessor universe; PIN-match census is the lag measure) — real.
- Ledger 2 (geometry-dedup is a proxy) — real, BUT the charge then *adopts* the
  proxy as the method (item 3) without recording that on disk it produces 33 false
  collapses across 74 distinct PINs. The defect names the risk; the analysis
  ignores its own warning. N4-A2 reconciles.
- Ledger 3 (multiland/tieback degrade to "secondary view, labeled") — right
  instinct, wrong weight: e13 tieback is the *only* true physical-parcel merge
  signal and e13 is NOT a frozen input. Promote to frozen input (N4-A2).
- Ledger 4 (licensing) and 5 (vintage mismatch) — real and well framed.
- **Missing: (a)** the 4 aggregate/phantom pin10s (99xx remnants spanning whole
  blocks: `1420999001` = 24 polygons across the ward) and 17 malformed pin14 —
  the actual matched-vs-unmatched anomaly (N4-A5); **(b)** the M1-vs-M2 precinct
  base mismatch (see S1-F, 98 parcels / 83 pin10 move between 44004↔44008)
  (N4-A4); **(c)** the 5,144-as-partition-sum double count (N4-A4); **(d)** the
  units/CRS area trap that B1/V2 inherit (N4-A6); **(e)** no REUSE-FIRST /
  vintage-split risk (N4-A1). All five appended (N4-A7).

## S1-E. COST/TOKEN DISCIPLINE — PASS THE CAP, FAIL THE SCOPE

- Cap 150 is *plausible* for a genuine county-wide parcel download + topology
  cleanup + 21-precinct join + 5,133-pin census: the closest precedents close well
  inside it (N3 fetch-heavy `T1 turns=40/150`; S8 fetched P1 *plus* six more layers,
  clipped, joined, and rendered). With REUSE-FIRST (N4-A1) the workload shrinks to
  local joins and 150 becomes generous — but that is a scope win, not a cap defect.
- **Cap hazard (folded into N4-A1):** "full-county file ... as offered" has no
  size/format pre-declaration. The county parent for the ward bbox alone is 7.3 MB
  / 16,923 features; a true full-county parcel file is far larger and could burn
  turns and disk. The ward-clipped `within_box` route (already proven: 7.28 MB) must
  be PRIMARY, with the probe declaring byte size and format before bulk.
- No cap amendment. Continuation via standing PINS-7 is adequate.

## S1-F. SCOPE DISCIPLINE — PASS ON PATHS/SHAS, TWO ANCHOR LEAKS

- Paths: stage dir `attribution/captures/parcel-geometry-v1/` is absent on disk
  (measured) — clean, no collision. Non-goals (no narrative, no corridor re-cut, no
  building footprints, no historical fabric) are airtight and correctly single-home
  those scopes.
- Shas: all four frozen inputs pinned inline + verified MATCH — strictly better than
  the N1 by-reference leak. Good.
- Cross-charge: "5,133 axis" reproduces exactly (n2-corridor-axis.csv = 5,133 rows,
  22 UNCLASSIFIABLE / 2,196 OTHER / 2,170 RESIDENTIAL / 745 COMMERCIAL).
- **Leak 1 (N4-A4): "5,144 universe table" is a PARTITION SUM, not a PIN count.**
  Measured: t13-precinct-universe.csv `stage8_distinct_pin10_n` sums to **5,144**,
  but ward-wide distinct pin10 is **5,133** (geometry layer 5,137). The 11-row gap
  is the double-count of pins straddling precincts — `1420999001` appears in 7
  precincts, `1421999001` in 2 → +7 (plus the 4 phantom 99xx appearing in some
  precinct rows). "reconciled against the tax-PIN counts (5,144 universe table /
  5,133 axis)" treats a partition sum and a distinct count as comparable anchors.
- **Leak 2 (N4-A4): the precinct base is M1, but the join target is M2.** The
  5,144 table's per-precinct assignment is M1-based (S8 census l.55 joins to "M1
  ward-44 precincts"). Item 4 joins to M2-2025 (sha
  `32eb5cfd5709902e84ae20339d4c5929865175ec48bee31d0d33068e820628fd`, verified
  present). Measured M1-vs-M2 ward-44: 2 of 21 precincts differ materially
  (44004 IoU 0.073; 44008 IoU 0.08 — geometry effectively swapped), moving **98
  parcels / 83 distinct pin10**. So "the delta enumerated per precinct" mixes a
  tax-vs-physical signal with a *precinct-geometry-vintage* signal — uninterpretable
  as written. The charge must fix the base (M2, the 2025 truth) and re-derive the
  expected per-precinct tax counts on M2, or the delta is noise.

## S1 AMENDMENTS (patch-ready; apply against the real file's line wrapping)

**N4-A1 (BLOCKING — REUSE-FIRST + host/dataset pin; §PRIMARY OBJECTIVE + §SOURCE LADDER PRIMARY).**
Exact text to change (PRIMARY OBJECTIVE open + SOURCE LADDER item 1):
`Capture the Cook County parcel-boundary geometry for ward 44 and derive the physical-land-parcel count the estate lacks:` … and … `- PRIMARY: Cook County GIS Open Data parcel boundary layer (county open-data portal parcel polygon download; full-county file or ward-clipped extract as offered). Verify the layer carries a PIN field joinable to assessor PIN10s BEFORE the bulk download; a layer without PIN joinability is NOT-DONE-SOURCE, reported, not worked around.`
Why: a county parcel layer with a verified PIN join already exists on disk —
`raw/stage-8/P1-parcels-2021-ward.geojson` (5,230 polygons / 5,137 pin10, sha
`ad5624e6…e69c74`) from `datacatalog.cookcountyil.gov/resource/77tz-riq7` (parent
`raw/stage-8/P1-parcels-2021.geojson`, 16,923 features, sha `ee9c1a74…463dd5`); the
"lacks" premise is false and a fresh download risks a silent vintage split; and the
ladder names no host/dataset (FETCH LAW needs one).
Replacement: `Capture the Cook County parcel-boundary geometry for ward 44 and derive the tax-PIN-vs-physical-land-parcel readout (the PIN10 unit/parcel dedup, §B2 of the amendment set). REUSE FIRST: raw/stage-8/P1-parcels-2021-ward.geojson (5,230 polygons / 5,137 distinct pin10; sha256 ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74; parent raw/stage-8/P1-parcels-2021.geojson 16,923 features sha256 ee9c1a7457db4c599b748426dc4bb44882956eb24176473ae0c9a5e962463dd5) — sha-pinned at gate; if it resolves, no bulk download is performed and the probe records the reuse route. Only if the pinned P1 layer fails to resolve does the ladder apply:` then the ladder bullet becomes: `- PRIMARY (only if P1 absent): datacatalog.cookcountyil.gov resource 77tz-riq7.geojson with $select=pin10,pinu,parceltype,the_geom and within_box(the_geom,41.97,-87.67,41.92,-87.63) (ward-clipped query REQUIRED; a full-county unconditional file is forbidden — probe must declare byte size and format before any bulk fetch). Verify the layer carries a PIN field joinable to assessor PIN10s BEFORE bulk; a layer without PIN joinability is NOT-DONE-SOURCE, reported, not worked around.`

**N4-A2 (BLOCKING — replace the dedup method; §ANALYSIS item 3 + §FROZEN INPUTS + §DEFECT LEDGER item 3).**
Exact text to change (§ANALYSIS item 3):
`3. n4-taxpin-vs-physical.csv: per PIN10 — whether present in the geometry layer, its polygon id, and its dedup group (the physical parcel key = the source's own parcel identifier where the layer distinguishes parcels from PINs; where the layer is PIN-grained, dedup = identical polygon geometry after topology cleanup, declared method, never guessed). Census: PINs matched / unmatched (with reason), physical-parcel count ward-wide.`
Why: measured, geometry-identity dedup produces 33 byte-identical groups spanning 74
DISTINCT pin10s (false collapse of 41 parcels) while missing the 49 multi-part
pin10s (true intra-PIN merges); and the unit/parcel structure is already in the
frozen address file (1,051 pin10 with >1 PIN14 unit; 4,082 single-unit) plus e13
tieback (25–29 collapses). The declared method yields a false number.
Replacement: `3. n4-taxpin-vs-physical.csv: per PIN10 — present-in-geometry flag, polygon id list (all parts, count), unit count (distinct PIN14 suffixes from the frozen address file), and a dedup group keyed on e13 tieback_key_pin (the assessor's own multiland key — SHARED-ROOM merge class only). Physical-parcel count ward-wide = distinct PIN10 (5,133) MINUS the tieback collapse (expected ~25 → ~5,108; e13 frozen input added, see item 5). NEVER dedup by identical polygon geometry: measured, geometry-identity collapses 33 groups of DISTINCT pins (false merges) and cannot detect multi-part single parcels. Census: axis PINs present/absent in geometry AND geometry PINs absent from the address universe (bidirectional), with reason; the 4 aggregate 99xx pins and any malformed PIN14 reported explicitly.`

**N4-A3 (grain + expected-count anchors; §ANALYSIS item 2 + §ACCEPTANCE feature-census line).**
Exact text to change (ANALYSIS item 2 tail and ACCEPTANCE):
`row/feature census stated.` … and … `- [ ] Feature census reconciles: every ward-44 intersecting parcel appears once; FALSIFIER: duplicate features or a count gap vs the layer's own metadata.`
Why: multi-polygon-per-PIN layer (142 polygons on 49 pins); "the layer's own
metadata" is the thing under test (circular); measured expected counts: reuse route
5,230 features / 5,137 pin10; intersect route 5,234 / 5,139.
Replacement (item 2 tail): `row/feature census stated at BOTH grains — polygon features and distinct PIN10 — with the declared topology rule (representative-point-within-M4, EPSG:6454 for any metric test); reproduction target: 5,230 features / 5,137 distinct PIN10 on the P1-reuse route (5,234 / 5,139 if intersect is chosen, a declared-forbidden alternative unless justified).`
AND acceptance line → `- [ ] Feature census reconciles: polygon features and distinct PIN10 each counted once, matching the pinned expected counts (5,230 features / 5,137 pin10 reuse route) to ±0. FALSIFIER: duplicate features, a polygon that maps to two pin10s, or a count gap against the pinned expected value (not "the layer's metadata").`

**N4-A4 (precinct base + partition-sum anchor; §ANALYSIS item 4 + §ACCEPTANCE per-precinct line).**
Exact text to change (ANALYSIS item 4):
`4. n4-physical-parcels-by-precinct.csv: physical parcel count per precinct (spatial join to the 2025 precinct geometry verified/stage-1/M2-precincts-2025.zip if resolvable, else the t13-precinct-universe denominators as the label set), reconciled against the tax-PIN counts (5,144 universe table / 5,133 axis) with the delta enumerated per precinct.`
Why: M2-2025 is present (sha `32eb5cfd…e820628fd`), but the 5,144 anchor is
M1-based AND a partition sum (11 double-counted straddlers), while M1-vs-M2 moves
98 parcels / 83 pin10 (44004↔44008). The delta as framed mixes tax-vs-physical with
precinct-vintage noise.
Replacement: `4. n4-physical-parcels-by-precinct.csv: physical parcel count per precinct via representative-point spatial join to M2-2025 (verified/stage-1/M2-precincts-2025.zip, sha256 32eb5cfd5709902e84ae20339d4c5929865175ec48bee31d0d33068e820628fd, field ward_preci), one row per parcel (straddlers assigned to the rep-point precinct, count reported). Tax-PIN comparison: the DISTINCT-pin10 counts re-derived on the SAME M2 assignment — NOT the t13 table's 5,144 (that figure is the M1-based per-precinct partition sum; it double-counts straddling pins by 7 and rests on M1). Report the M1→M2 reassignment count (expected ~98 parcels / ~83 pin10 across 44004/44008) as its own line so the geometry-vintage move is never read as a tax-vs-physical signal. Physical total must sum to the ward total; per-precinct physical minus per-precinct M2-tax-pin, both on M2, with the residual enumerated.`

**N4-A5 (bidirectional census + operational determinism/fetch form; §ACCEPTANCE dedup line + chunk-log line).**
Exact text to change:
`- [ ] Dedup census: every one of the 5,133 axis PINs is accounted matched-or-unmatched-with-reason; FALSIFIER: any silent PIN.` … and … `- [ ] chunk-log sha recorded in the close and unchanged at gate re-check. FALSIFIER: sha drift; any non-source-ladder host event.`
Why: measured, all 5,133 axis pins are present in geometry (matched=5,133,
unmatched=0) — a one-directional census finds nothing; the anomaly is 4 geometry-only
99xx pins + 17 malformed PIN14. And the fetch/determinism line names no chunk-log
path and no prohibited-event form (T13F2Q/N2-A7 precedent).
Replacement (dedup): `- [ ] Bidirectional dedup census: every one of the 5,133 axis PINs is accounted matched-or-unmatched-with-reason AND every geometry PIN10 is accounted present-or-absent in the address universe — the 4 aggregate 99xx pins (1420999001, 1421999001, 1428999001, 1429999001) and any malformed PIN14 are named with reason, never dropped; the tieback collapse is enumerated pin-by-pin. FALSIFIER: any silent PIN in either direction, or any phantom/malformed pin absorbed without a row.`
AND (fetch/determinism): `- [ ] Fetch discipline: if the P1 reuse route is taken, ZERO network fetches — no web_fetch/web_search/curl/HTTP tool event in the seat's persisted session transcript; the only host string in outputs is the inert P1 provenance citation. If the ladder route is taken, chunk-log.csv records one row per fetch and the sole host is the pinned datacatalog.cookcountyil.gov dataset. Determinism: derived CSVs re-built (not paraphrased) to byte-identical sha. FALSIFIER: any fetch event on the reuse route, any foreign host, or any sha drift.`

**N4-A6 (CRS + area column + topology rule; §ANALYSIS item 2 — cross-charge obligation to B1/V2).**
Exact text to change (§ANALYSIS item 2, after the format clause):
`2. n4-parcels-ward44.geojson (or the source-native format + a converted geojson): parcel polygons intersecting the ward boundary, with the source PIN field carried per feature;`
Why: N4 never mentions area or CRS, yet B1 (l.43–46) and V2 (l.18, l.36) hard-gate
on N4 "parcel areas"; the ftUS/m² trap is live (EPSG:3435 reads 7,396.8 where true
m² is 687.19), and "intersecting" has no pinned topology (intersect 5,234 vs
rep-point 5,230).
Replacement: `2. n4-parcels-ward44.geojson: parcel polygons intersecting the ward boundary (topology rule: representative interior point within M4; any metric operation in EPSG:6454, NAD83(2011) Illinois East, metres), each feature carrying the source PIN10/PIN14 and an area_m2 column computed in EPSG:6454 (declared — downstream B1 and V2 consume this column and never re-derive area; a ftUS coordinate area is FORBIDDEN as m²);`

**N4-A7 (§DEFECT LEDGER appends 6–10).**
Exact text to change (§DEFECT LEDGER item 5 tail — append after it):
`5. 2026 assessor universe vs capture-year geometry vintage mismatch is a basis caveat carried in the close (a 2023-vintage layer counted against a 2026 PIN universe inflates unmatched counts).`
Why: five real failure classes are unnamed (phantom aggregates, M1/M2 base, partition
double-count, units trap, reuse/vintage split).
Replacement: item 5 unchanged, then append: `6. Aggregate/remnant PINs (1420999001 = 24 polygons spanning the ward; 1421999001/1428999001/1429999001) are NOT assessor parcel pins and appear in geometry but not the address universe; 17 PIN14 values are malformed (…None). Both are named in the census, never absorbed. 7. The t13-precinct-universe "5,144" is an M1-based PER-PRECINCT PARTITION SUM (11 double-counts: straddlers 1420999001×7 precincts, 1421999001×2); it is never used as a distinct-PIN anchor. 8. M1→M2 precinct geometry drift (44004/44008 effectively swapped, IoU 0.07/0.08; 98 parcels / 83 pin10 move) means any per-precinct tax-vs-physical delta must be computed on ONE base (M2) with the reassignment counted separately. 9. Area unit trap: EPSG:3435 is US-survey-feet (area ×10.76 vs m²); N4 emits area_m2 in EPSG:6454 only. 10. REUSE-FIRST risk: if the pinned P1 layer is used, its 2021 vintage must be stated against the 2026 PIN universe; a fresh county download would introduce a second vintage — the close records which vintage governs.`

---


# S2 — CHARGE-ATTR-Z1-ZONING-v1

**VERDICT: SOUND-WITH-AMENDMENTS** (5 amendments; Z1-A1 and Z1-A2 blocking).
Charge sha verified `ad58cbeecdf10ce23a2f941f9ead0c3a9c9115ebcf4677f9a5295e27e025b8dd`
— prefix `ad58cbeecdf10ce2` MATCH.

## Discrimination at disk

| input | sha256 (measured) | vs charge | note |
|---|---|---|---|
| M4-ward44-boundary.geojson | `cccea265…629ff56` | MATCH | 1 MultiPolygon |
| n2-corridor-axis.csv | `bd462753…49c588a79` | MATCH | 5,133 pin10 |
| e7-zoning-docket.csv | `ef9e978825f14296241089dd74c632b6b45d4bc1e3d51b6edc51e4650a759af0` | by-reference (charge pins no value) | 1,035 rows, 7 cols |
| parcel-addresses-stage8.csv | `95be4f54…6532397b` | MATCH | 18,187 / 5,133 |

## S2-A. EXECUTABILITY — CONDITIONAL PASS (needs Z1-A1, Z1-A3, Z1-A4)

- **FAIL-1 (blocking): the REUSE-FIRST artifact cannot answer the questions the
  charge asks of it (Z1-A1).** The charge makes e7 the pre-fetch check ("check it for
  ward-44 zoning events BEFORE any fetch; record the overlap"). Measured, e7 CANNOT
  be filtered to ward 44: its 7 columns are
  `recordNumber,title,introductionDate,fileYear,status,controllingBody,filingSponsor`
  — **no ward, no address, no PIN, no action field**. It is a *citywide* docket of
  the Committee on Zoning pulled by `controllingBody eq '…'` (e6e7-source-manifest
  E7-ZONING), not a ward extract. Of 1,035 rows, 572 are `Misc. Transmittal`, only
  6 are sponsored by Lawson; ward-44 membership is inferable only from free-text
  addresses in `title` (940 rows carry address-like text). So "record the overlap"
  has no mechanical definition: the seat must invent an address→ward-44 test. Z1-A1
  declares the join (title-address → stage-8 address match) and the expected overlap.
- **FAIL-2: e7's year span is 2010–2026, but the charge demands 1990–2026
  (Z1-A1).** Measured `fileYear` ∈ {2010…2026}, 0 rows before 2010. The e7 "reuse"
  therefore covers only the last 17 of the 37 requested years; 1990–2009 must come
  from a NEW source (City Council journal / microfilm), and the charge's PRIMARY
  ("City Council legislation record for zoning map amendments (1990-2026 ward-44
  filter)") names no dataset, host, or endpoint for that 20-year backfill. This is
  the largest unbuilt part of the charge stated as if reuse covers it.
- **FAIL-3: "action (upzone/downzone/PD)" is not derivable from any named field
  (Z1-A2 — see S2-B).**
- **Resolvable:** the current-zoning-polygon capture is a clean single-fetch geometry
  task (Socrata zoning layer, PIN join via spatial join), and the axis join target
  (5,133 pin10) resolves. Deliverable 2 is executable once the spatial rule is pinned.

## S2-B. SPEC COMPLETENESS — FAIL (Z1-A2 blocking; Z1-A3, Z1-A4 required)

- **B1 (blocking): "one row per event … action (upzone/downzone/PD) … never
  inferred" is unimplementable from the record it names (Z1-A2).** Deliverable 3
  wants `action (upzone/downzone/PD)` per row. Measured: e7 titles say
  "Zoning Reclassification Map No. 9-H at 3840 N Lincoln Ave - App No. CPC-5" —
  they carry the map number and address but **not** the from-zone/to-zone pair
  (only 3/1,035 titles contain any zone-code text), and only 1 row mentions Planned
  Development. Upzone vs downzone is a *direction* that requires the original
  ordinance text (the attached application), which is not in e7 and not a frozen
  input. "Never inferred" + an action column that can only be inferred is a
  contradiction: the seat either violates "never inferred" or leaves the column
  EMPTY for ~all rows. Either add the ordinance-attachment source (e6-attachment-links
  points the way) or drop the upzone/downzone distinction to "RECLASSIFICATION"
  with direction left to a later analysis charge.
- **B2: no spatial-containment rule for the zoning-polygon→PIN join, and the
  precedent exists but is unreferenced (Z1-A3).** Deliverable 2 joins zoning
  polygons to axis pins; deliverable 4 uses "majority-area" for PDs. D1
  (district-boundaries) declares majority-area for its joins (D1 l.40, l.69). Z1
  should state the same rule for the polygon→PIN join in deliverable 2 (and its
  CRS), not only in deliverable 4 — otherwise polygon area-shares and PIN-count
  shares (deliverable 2) have two different, undeclared spatial semantics.
- **B3: "PIN-count shares via spatial join to axis pins" has no denominator
  (Z1-A4).** Axis pins = 5,133; but zoning polygons cover parcels too (a polygon
  contains many pins; a parcel straddles polygons). "PIN-count share" needs the
  grain (pins whose majority area is in district D / 5,133) declared, else the
  shares are non-comparable to the police/other estate shares.
- **B4: year/date parsing unnamed (folded into Z1-A1).** introductionDate is
  ISO-with-offset (`2026-11-17T16:00:00+00:00`); the 1990–2026 timeline must pin
  calendar-year-by-introductionDate vs by-finalActionDate (finalActionDate not in
  the CSV). Name it.

## S2-C. ACCEPTANCE FALSIFIABILITY — PASS WITH Z1-A5 HARDENING

- "every row carries a citation (ordinance number or journal reference); FALSIFIER:
  an uncited event row" — mechanical, good. But the ordinance number is present for
  the NEW fetch rows, not for e7 reuse rows (e7 has `recordNumber`, not ordinance).
  Naming recordNumber as an acceptable citation closes it.
- "Zoning census: every intersecting polygon once; every axis PIN matched-or-
  unmatched-with-reason; FALSIFIER: silent PIN/gap" — two-sided in intent but the
  expected polygon count and the PIN grain are unspecified (Z1-A3/A4). As with N4,
  the matched-unmatched census will likely report "all 5,133 matched" because zoning
  covers the whole ward (no unmatched class exists) — the informative falsifier is
  polygon-census conservation, not PIN matching. Add the polygon-count anchor.
- "chunk-log sha recorded and unchanged; no host outside the probe receipt" —
  mechanical, but names no path and no prohibited-event form (Z1-A5 ports the
  N2-A7/T13F2Q precedent).

## S2-D. RISK & DEFECT COVERAGE — GOOD, THREE MISSING (Z1-A5)

- Ledger 1 (snapshot vs time dimension), 2 (PD partial containment), 3 (text-mining
  ambiguity → RECORD-PARTIAL), 4 (e7 double-extraction) — the right four, honestly
  framed.
- **Missing: (a)** e7 covers 2010–2026 only (20 of the 37 years absent) — the
  completeness label must carry an ERA GAP, not just per-row RECORD-PARTIAL
  (Z1-A1); **(b)** e7 has no ward field — the ward-44 filter is a title-address
  estimate whose precision bounds the whole timeline (Z1-A1); **(c)** the
  upzone/downzone direction is not in the source — a missing-source class, not a
  row-completeness class (Z1-A2); **(d)** zoning-map-number ↔ geography: e7 rows
  cite "Map No. 9-H", a quarter-section map index, not a polygon — joining a row to
  the current zoning map is indirect and unstated (Z1-A5). Appended (Z1-A5).

## S2-E. COST/TOKEN DISCIPLINE — PASS THE CAP, HAZARD ON THE BACKFILL

- Cap 120 is plausible for one zoning-polygon fetch + a PIN join + a 1,035-row
  reuse parse. But the 1990–2009 backfill (Z1-A1) is *legislative-record mining
  across 20 years with no named dataset* — that is the unbounded part. The cap
  assumes reuse covers the timeline; it does not. Either the backfill source is
  pinned (with a page/record budget) or the timeline is explicitly declared
  2010–2026-bounded in this capture with 1990–2009 as a named OPEN. The latter is
  the cheaper, honest route (Z1-A1 offers it). No numeric cap change; scope note only.

## S2-F. SCOPE DISCIPLINE — PASS ON PATHS, TWO PINS TO ADD

- Paths: stage dir `attribution/captures/zoning-v1/` absent on disk (measured) —
  clean. Non-goals (no causal upzone→teardown inference; no historical polygon
  re-capture) are correct and keep the charge a capture seat.
- Pins: M4 and axis pinned inline + MATCH; address file inline + MATCH. **e7 is
  pinned by reference only** ("verify at gate; sha-pinned into the close at first
  read") — the same leak class N1 was flagged for. Measured value
  `ef9e978825f14296241089dd74c632b6b45d4bc1e3d51b6edc51e4650a759af0`; pin it inline
  (Z1-A1).
- Cross-charge: "demolition bands (2006-08, 2012-15)" match T13M/MEMO-T13M exactly
  (the two bands N2-A6 re-cut) — consistent. Z1 correctly single-homes the
  upzone→teardown inference to a later analysis charge.

## S2 AMENDMENTS (patch-ready)

**Z1-A1 (BLOCKING — e7 reuse scope + inline sha + temporal bound; §SOURCE LADDER REUSE FIRST + §FROZEN INPUTS 3).**
Exact text to change:
`- REUSE FIRST: attribution/captures/e7-zoning-docket.csv (already captured) — check it for ward-44 zoning events BEFORE any fetch; record the overlap, never double-extract.` … and … `3. attribution/captures/e7-zoning-docket.csv sha256 (verify at gate; sha-pinned into the close at first read)`
Why: e7 is citywide (no ward/address/PIN column; 7 cols measured), spans 2010–2026
only (0 rows 1990–2009), and is a `controllingBody eq 'Committee on Zoning…'` pull
— reuse covers 17 of 37 years and needs an address-based ward filter invented.
Replacement (REUSE FIRST): `- REUSE FIRST: attribution/captures/e7-zoning-docket.csv (already captured; sha256 ef9e978825f14296241089dd74c632b6b45d4bc1e3d51b6edc51e4650a759af0; 1,035 rows). READ FIRST: it is a CITYWIDE Committee-on-Zoning docket with NO ward/address/PIN/action column and covers fileYear 2010–2026 ONLY (0 rows before 2010). Its ward-44 projection = title free-text address ("at <num> <dir> <street>") matched to parcel-addresses-stage8.csv street strings; every matched row carries that match as its citation, unmatched rows are NOT ward-44 claims. Record the 2010–2026 overlap explicitly and declare that 1990–2009 is OUTSIDE this artifact (see the timeline bound below).`
AND (FROZEN INPUTS 3) pin the inline sha; AND append to NON-GOALS: `No 1990–2009 backfill in this capture: the amendment timeline is declared 2010–2026-bounded here (e7's actual span); the 1990–2009 rezoning record is a named OPEN requiring a Council-journal source pinned in a later charge — it is never synthesized from e7.`

**Z1-A2 (BLOCKING — action column is not in the source; §ANALYSIS item 3).**
Exact text to change:
`3. z1-rezoning-record.csv: ward-44 zoning map amendments + PDs 1990-2026 — ordinance number, date, subject address/area, action (upzone/downzone/PD), one row per event, completeness label per row (VERIFIED-FULL / RECORD-PARTIAL), never inferred.`
Why: e7 titles carry map number + address but NOT the from/to zone pair (3/1,035
titles contain any zone code; 1 row mentions PD); upzone/downzone direction requires
the ordinance application text, which is not in e7 and not a frozen input — so
"never inferred" and an action column are mutually exclusive as written.
Replacement: `3. z1-rezoning-record.csv: ward-44 zoning map amendments + PDs — for the e7-covered era (2010–2026) one row per event with recordNumber (the citation), introductionDate, subject address (from title) and event_class ∈ {RECLASSIFICATION (title contains "Zoning Reclassification"), PD-AMENDMENT (title contains "Planned Development"), OTHER-ZONING}; the upzone/downzone DIRECTION is NOT populated from e7 (absent from the source) and is deferred to a later analysis charge with the ordinance-attachment text; completeness label per row (e7-sourced / RECORD-PARTIAL) never inferred. For any 1990–2009 rows obtained from a pinned Council-journal source, action may be populated from the ordinance text with its citation.`

**Z1-A3 (spatial rule for the polygon→PIN join; §ANALYSIS item 2).**
Exact text to change:
`2. z1-zoning-ward44.geojson: current zoning polygons intersecting the ward; district-class census (area and PIN-count shares via spatial join to axis pins).`
Why: join semantics for deliverable 2 are undeclared while deliverable 4 declares
majority-area; D1 precedent (l.40/l.69) declares majority-area + sliver count for
exactly this join.
Replacement: `2. z1-zoning-ward44.geojson: current zoning polygons intersecting the ward (topology: polygon intersects M4; metric work in EPSG:6454 metres); district-class census — area share (polygon area in ward / ward area) and PIN-count share (each axis pin assigned to the district holding the MAJORITY of the pin's parcel area, sliver/ambiguous pins counted and reported, per the D1 majority-area convention), grains declared.`

**Z1-A4 (PIN-share denominator + polygon census anchor; §ACCEPTANCE zoning-census line).**
Exact text to change:
`- [ ] Zoning census: every intersecting polygon once; every axis PIN matched-or-unmatched-with-reason. FALSIFIER: silent PIN/gap.`
Why: "PIN-count share" had no grain; and zoning covers the whole ward so a
matched/unmatched PIN test yields "5,133 matched / 0 unmatched" and cannot fail —
the real mechanical anchor is polygon conservation.
Replacement: `- [ ] Zoning census: every intersecting polygon counted exactly once against the layer's own feature count (pinned in the probe); every one of the 5,133 axis pins assigned to exactly one district (majority-area) or declared AMBIGUOUS-SLIVER with the count reported; district area-share and PIN-share computed on those declared grains and summing to 100%. FALSIFIER: a duplicate polygon, an unassigned non-sliver pin, or shares that do not sum.`

**Z1-A5 (§DEFECT LEDGER append + §ACCEPTANCE fetch line).**
Exact text to change (§DEFECT LEDGER item 4 tail) and the chunk-log acceptance line
`- [ ] chunk-log sha recorded and unchanged at gate; no host outside the probe receipt. FALSIFIER: drift/foreign event.`
Why: four real failure classes unnamed; and the fetch/determinism clause lacks the
operational form (prohibited events, named chunk-log path).
Replacement (ledger append after item 4): `5. e7 ERA GAP: the docket spans 2010–2026; 1990–2009 is absent, so the rezonon timeline is right-censored and the early-90s demolition context (T13M 2006-08 band) has no zoning antecedent in this capture — carried as TIMELINE-BOUNDED-2010 in the close, never narrated as "no rezoning before 2010". 6. e7 has no ward field; ward-44 membership is a title-address match whose precision bounds every timeline count — the matched/unmatched address rate is a first-class close figure. 7. Map-number ≠ polygon: e7 rows cite "Zoning Map No. X-Y" (quarter-section index), not current polygons; row→map joins are indirect and reported as such.`
AND acceptance (fetch line) → `- [ ] Fetch discipline: the seat's persisted session transcript shows no web_fetch/web_search/curl/HTTP event except to the pinned zoning-polygon host; the chunk-log file (path named in the probe) sha is recorded at gate and close and unchanged. Determinism: derived CSVs re-built to byte-identical sha. FALSIFIER: any unpinned-host fetch event, or chunk-log/derived-CSV sha drift.`

---


# S3 — CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1

**VERDICT: SOUND-WITH-AMENDMENTS** (5 amendments; B1-A1, B1-A2 blocking).
Charge sha verified `bc2cde511ed10868f374c5bc6fb52063306226054dd5bfb33b71bf5598f10fc6`
— prefix `bc2cde511ed10868` MATCH.

## Discrimination at disk

| input | sha256 (measured) | vs charge |
|---|---|---|
| M4-ward44-boundary.geojson | `cccea265…629ff56` | MATCH |
| n2-corridor-axis.csv | `bd462753…49c588a79` | MATCH |
| e13-reschar-ward-universe.csv | `84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662` | MATCH |

All three resolve. e13 measured: 83,588 rows; 2,925 distinct pin10; 2,916 with
`char_bldg_sf`; classes 211/206/278/212… (residential-characteristic only).

## S3-A. EXECUTABILITY — CONDITIONAL PASS (needs B1-A1, B1-A2)

- **FAIL-1 (blocking): deliverable 3's PIN join needs parcel geometry, but the
  dependency guard covers only deliverable 4 (B1-A1).** Item 3 is "PIN → structure
  count, total footprint area; join rule declared (**centroid-in-parcel**)". A
  centroid-in-parcel join requires parcels — i.e. N4's parcel layer. But N4 is
  neither a frozen input nor a dependency for item 3; it is guarded *only* for item 4
  (l.44–46). So a seat can produce items 1–3 today and, midway, discover it cannot
  assign footprints to PINs without N4 geometry. Either item 3's join must be
  re-expressed as footprint-centroid-in-assessor-parcel-geometry (N4-gated like item
  4), or the guard must be lifted to the whole charge. As written the guard is
  placed one deliverable too late.
- **FAIL-2: the source ladder names a category, not a host/dataset, and the
  FALLBACK is a license/quality risk stated as if ordinary (B1-A2).**
  "PRIMARY: Cook County / Chicago open-data building footprint layer" — no host, no
  dataset id, no URL (same genre-ladder defect as N4-A1). "FALLBACK: OpenBuildings-
  style global extracts" — a crawling-derived global set of unclear license and
  building-level completeness, which the charge's own defect ledger item 3 treats as
  NOT-DONE-SOURCE territory. Name the concrete primary dataset (e.g. the City of
  Chicago / Cook County building-footprints Socrata layer) and its size before bulk;
  make OpenBuildings a declared last resort with its license assessed in the probe.
- **Resolvable:** footprint census, height/year-as-published, and the e13 delta
  census are clean once the source and the join guard are pinned.

## S3-B. SPEC COMPLETENESS — FAIL (B1-A2 blocking; B1-A3, B1-A4 required)

- **B1 (blocking): "cross-check vs e13 char_bldg_sf on the residential universe"
  has no declared universe, and the two grains do not meet (B1-A2).** Measured:
  e13 covers **2,925 pin10 of the 5,133 axis pins (43.0% of axis pins have NO e13
  record)**. e13 is residential-characteristic only (classes 211/206/278/212/295/
  210…); the 2,208 uncovered axis pins are commercial/institutional/exempt
  (class 299 ×1,038, 315 ×217, EX ×206, 391 ×114, NO-R5 ×112, 517 ×109). So "the
  residential universe" is undefined and the acceptance line "every axis PIN
  matched-or-unmatched-with-reason" will report 2,208 unmatched purely because e13
  is a residential subset — not a data defect, a scope mismatch stated as a falsifier.
  Must declare the universe = e13's 2,925 residential pin10, state the 2,208
  non-residential pins as OUT-OF-UNIVERSE (not unmatched), and bound the cross-check
  to residential.
- **B2: `char_bldg_sf` is PER-CARD, not a PIN total — the comparison will be wrong
  without a summing rule (B1-A3).** Measured: 206 pins have >1 card in the latest
  year; in **200 of those the per-card `char_bldg_sf` values differ** (e.g.
  `14201080110000` latest cards: 3,619 + 960 sq ft). Reading one row per PIN
  silently drops the other card's area. The delta census must sum cards per PIN (or
  compare card-by-card to structure-by-structure) and declare it; also
  `char_bldg_sf` is SQUARE FEET while footprint geometry area will be in m² or ft² —
  the cross-check must fix the unit (×10.7639 m²→ft²) or the deltas are a unit
  artifact (see B3).
- **B3: no CRS/units/tolerance for the area comparison (B1-A4).** "Area cross-check
  deltas enumerated at declared tolerance" names no tolerance value, no comparison
  unit, and no CRS. The whole deliverable is an area comparison, so the unit and
  tolerance are the substance. Declare EPSG:6454 metres (or ft²) and a tolerance
  band; the R1 precedent (declared tolerance governs, drift beyond it fails) is the
  house form.
- **B4: "built-area / parcel-area ratio" (item 4) has two undefined numerators
  (folded into B1-A4).** "Built-area" is footprint footprint-area (structure
  projection) vs "building area" (assessor `char_bldg_sf`, gross floor area summed
  across storeys) — these differ by the number of floors and must not be conflated;
  and "parcel-area" needs N4's `area_m2` (see N4-A6). Name which numerator, and take
  parcel-area from N4's emitted column.

## S3-C. ACCEPTANCE FALSIFIABILITY — PASS WITH B1-A4, B1-A5

- "Footprint census: every intersecting feature once; every axis PIN matched-or-
  unmatched-with-reason" — two-sided in intent, but "matched/unmatched" collapses to
  the 2,208-pin universe mismatch (B1-A2) unless the universe is fixed. After B1-A2
  the polygon-census-conservation anchor is the mechanical one.
- "Area cross-check deltas enumerated at declared tolerance; FALSIFIER: absorbed
  drift" — good two-sided shape, missing the tolerance and unit values (B1-A4).
- Determinism + chunk-log-sha lines: mechanical in intent; the chunk-log line names
  no path and no prohibited-event form (B1-A5).

## S3-D. RISK & DEFECT COVERAGE — THIN, FOUR MISSING (B1-A5)

- Ledger 1 (vintage/completeness; metadata year as caveat) — real. Ledger 2
  (multi-structure parcels stress the join) — real but under-specified (the
  multi-*card* area trap in B2 is the concrete instance and is unnamed). Ledger 3
  (license → NOT-DONE-SOURCE) — real.
- **Missing: (a)** the e13 residential-subset vs 5,133 axis universe mismatch
  (B1-A2); **(b)** per-card `char_bldg_sf` summation and the sqft-vs-m² unit trap
  (B1-A3); **(c)** footprint projection-area vs assessor gross-floor-area are
  different quantities — the cross-check compares like with unlike unless bounded
  (B1-A4); **(d)** N4 dependency for item 3's parcel join, not just item 4
  (B1-A1). Appended (B1-A5).

## S3-E. COST/TOKEN DISCIPLINE — PASS

- Cap 120 is plausible: one footprint-layer fetch + clip + PIN join + a 2,925-pin
  residential cross-check + a corridor density table (if N4 gated). N3 fetched 128
  parcels in `T1 turns=40/150`; S8 fetched seven layers inside its stage. The
  footprint layer is a single dataset; 120 has headroom. The added summing rule
  (B1-A3) is local compute, not extra turns. No cap amendment.

## S3-F. SCOPE DISCIPLINE — PASS ON PATHS, TWO PINS/RULES TO ADD

- Paths: stage dir `attribution/captures/building-footprints-v1/` absent on disk
  (measured) — clean. Non-goals (no height/vintage modeling; no narrative; no
  parcel capture — N4 owns it) are correct and correctly bound the seat.
- Pins: all three frozen inputs inline + MATCH — good (no by-reference leak, unlike
  N1/Z1).
- Cross-charge: B1 correctly defers parcel-boundary capture to N4 and marks item 4
  PENDING-N4. But the dependency is *incomplete* — item 3 also needs N4 (B1-A1).
  Also B1's item 4 and V2's vacant-lot rule both consume N4 parcel *area*; N4 as
  written emits no `area_m2` (N4-A6) — so B1/V2 would each re-derive area with the
  ftUS/m² trap live. This is a genuine cross-charge gap: fix in N4 (N4-A6) and have
  B1 cite the N4 `area_m2` column.

## S3 AMENDMENTS (patch-ready)

**B1-A1 (BLOCKING — N4 dependency must cover the PIN join; §ANALYSIS item 3 + §PRIMARY OBJECTIVE).**
Exact text to change:
`3. b1-footprint-by-pin.csv: PIN → structure count, total footprint area; join rule declared (centroid-in-parcel; ambiguous count reported). Cross-check vs e13 char_bldg_sf on the residential universe: delta census enumerated, never absorbed (assessor-recorded area is the CROSS-CHECK, not the truth standard — deltas go both ways).`
Why: a centroid-in-parcel join needs parcels (=N4), but N4 is guarded only for item
4; a seat can start items 1–3 and stall at the join. And "residential universe" is
undefined (e13 = 2,925 residential pin10, not the 5,133 axis set).
Replacement: `3. b1-footprint-by-pin.csv: footprint-centroid → PIN via the N4 parcel layer (DEPENDENCY GUARD: like item 4, this deliverable requires N4 GATED — if N4 is not gated, this deliverable is also marked PENDING-N4 and only the raw footprint census (item 2) ships). Fields: PIN → structure count, summed footprint projection area (m², EPSG:6454), and per-structure area. Cross-check vs e13 char_bldg_sf on the RESIDENTIAL UNIVERSE = the 2,925 e13 pin10 only; the 2,208 axis pins absent from e13 are OUT-OF-UNIVERSE (non-residential), never "unmatched". Delta census enumerated, never absorbed; assessor area is the cross-check, not the truth (deltas both ways).`

**B1-A2 (BLOCKING — source dataset pin + universe declaration; §SOURCE LADDER + §ACCEPTANCE census line).**
Exact text to change:
`- PRIMARY: Cook County / Chicago open-data building footprint layer (height/year fields carried where published; absence declared).` … and … `- [ ] Footprint census: every intersecting feature once; every axis PIN matched-or-unmatched-with-reason. FALSIFIER: silent PIN/gap.`
Why: genre ladder (no host/dataset/size); and the census mixes universes (e13
residential vs the 5,133 axis set — 43% have no e13).
Replacement (ladder): `- PRIMARY: the City of Chicago / Cook County open-data building-footprints dataset — dataset id, host, and byte size pinned in the probe receipt BEFORE bulk; the ward-clipped bbox query REQUIRED (a full-county unconditional download is forbidden); height/year columns carried as-published (absence declared). FALLBACK: OpenBuildings-style global extract, clipped to the ward, ONLY if the primary is unavailable — license and building-level completeness assessed in the probe, and NOT-DONE-SOURCE if the license does not permit the use (defect ledger 3).`
AND (census): `- [ ] Footprint census: every intersecting footprint feature counted exactly once against the layer's own in-ward feature count (pinned in the probe); every one of the 2,925 e13 residential pins classified footprint-present / footprint-absent, and the 2,208 non-e13 axis pins declared OUT-OF-UNIVERSE (counted, not "unmatched"). FALSIFIER: a duplicate footprint, a residential pin neither present nor absent, or a universe count that does not sum.`

**B1-A3 (per-card summation + unit; §ANALYSIS item 3).**
Exact text to change: (item 3 cross-check clause — same text as B1-A1's target)
Why: `char_bldg_sf` is per-card (200/206 multi-card pins have differing per-card
values) and in square feet; reading one row drops area; footprint area will be m².
Replacement — append to item 3: `e13 area is PER-CARD (measured: 206 multi-card pins, 200 with differing per-card char_bldg_sf — e.g. 14201080110000 = 3,619 + 960 sq ft); the PIN-level assessor total is the SUM of latest-year cards, never a single row. char_bldg_sf is in SQUARE FEET; footprint projection area is reported in BOTH m² (EPSG:6454) and ft² (×10.7639) so the comparison is unit-explicit.`

**B1-A4 (CRS + tolerance + numerator definition; §ANALYSIS item 4 + §ACCEPTANCE area line).**
Exact text to change (item 4) and acceptance `- [ ] Area cross-check deltas enumerated at declared tolerance. FALSIFIER: absorbed drift.`
Why: no CRS/tolerance value; and "built-area" conflates footprint projection with
gross floor area; "parcel-area" needs N4's area_m2.
Replacement (item 4): `4. b1-density-by-corridor.csv: footprint-projection-area (m², EPSG:6454) / parcel-area (N4 area_m2, EPSG:6454) ratio per corridor class — this is a GROUND-COVERAGE ratio; it is NOT gross-floor-area/parcel-area (that would need char_bldg_sf summed across storeys and is a separate, labeled column if included). DEPENDENCY GUARD: requires the N4 parcel layer GATED with its area_m2 column; if N4 is not gated, deliver PIN-level only and mark PENDING-N4 (declared).`
AND (acceptance) → `- [ ] Area cross-check (residential universe) enumerated at a declared tolerance: per-pin footprint-projection ft² vs summed latest-year char_bldg_sf ft², delta within ±20% (or the tolerance declared in the close with justification), deltas both ways enumerated and never absorbed; ground-coverage ratio computed only in m²/m² on N4 area_m2. FALSIFIER: an absorbed delta, a mixed-unit subtraction, or a ratio mixing projection area with floor area.`

**B1-A5 (§DEFECT LEDGER append + §ACCEPTANCE fetch line).**
Exact text to change (§DEFECT LEDGER item 3 tail) and chunk-log line `- [ ] chunk-log sha recorded and unchanged at gate; no foreign host. FALSIFIER: drift/foreign event.`
Replacement (ledger append after item 3): `4. e13 is a RESIDENTIAL-characteristic subset: 2,925 of 5,133 axis pins (43% absent — commercial class 299, 315, EX, 391…). The cross-check is bounded to the residential universe; non-e13 pins are OUT-OF-UNIVERSE, not unmatched. 5. char_bldg_sf is PER-CARD and in ft²; per-PIN sums must add all latest-year cards (200/206 multi-card pins differ per card) or area is dropped, and ft²↔m² conversion is explicit. 6. Footprint projection area (roof ground coverage) ≠ assessor gross floor area (storeys summed); the density ratio uses projection area / parcel area, and any floor-area comparison is a separately labeled column. 7. N4 dependency binds item 3 (PIN join) as well as item 4; a missing N4 defers both, never half-runs.`
AND (fetch) → `- [ ] Fetch discipline: no web_fetch/web_search/curl/HTTP event except to the pinned footprint host; the chunk-log file (path named in the probe) sha recorded at gate and close and unchanged; determinism = derived CSVs re-built to byte-identical sha. FALSIFIER: any unpinned-host fetch, chunk-log sha drift, or derived-CSV sha drift.`

---


# S4 — CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1

**VERDICT: SOUND-WITH-AMENDMENTS** (4 amendments; T1-A1, T1-A2 blocking).
Charge sha verified `7d306c83898936dceb3c11388c2ef48f6dad0d03e784954f235d96dee29a54bf`
— prefix `7d306c83898936dc` MATCH (the cleanest of the four on SHA hygiene and
acceptance shape; it fails only where it reaches for coordinates and line identity
that its own frozen inputs do not contain).

## Discrimination at disk

| input | sha256 (measured) | vs charge |
|---|---|---|
| M4-ward44-boundary.geojson | `cccea265…629ff56` | MATCH |
| n2-corridor-axis.csv | `bd462753…49c588a79` | MATCH |

Both resolve; axis = 5,133 pin10 with columns `pin10,class,street,address` — **and
no coordinates**.

## S4-A. EXECUTABILITY — FAIL (needs T1-A1, T1-A2, T1-A3)

- **FAIL-1 (blocking): the core deliverable needs PIN coordinates that no frozen
  input contains (T1-A1).** Deliverable 3 is "all 5,133 axis PINs → nearest rail
  station (meters, straight-line)". The axis file has no lat/lon (measured: columns
  are `pin10,class,street,address`), M4 is the ward outline, and neither carries a
  PIN point. The seat must therefore introduce a coordinate source it was never
  given: a geocoder (a network host NOT in the source ladder — and the estate's
  geocache covers only a partial, mostly out-of-ward address set: 4,031 entries,
  ~1,119 axis addresses touched) or parcel geometry. Measured, the estate's
  `raw/stage-8/P1-parcels-2021-ward.geojson` covers **all 5,133 axis pins (0
  missing)** and would supply representative-point coordinates in one local read —
  but P1 is not a frozen input and N4 (which would formalize it) is UNSOUND per S1.
  As written the seat improvises a coordinate route: the single most consequential
  decision in the charge is left to the seat. T1-A1 makes P1 the declared coordinate
  source (frozen input 3) with a pinned topology rule.
- **FAIL-2 (blocking): line identity has no source, so "Brown Line" is undefined
  (T1-A2).** The charge wants lines "labeled (Brown Line explicitly)" and "nearest
  **Brown Line** station separately". Measured on the only station data on disk
  (`raw/stage-7c/T2-rail-stations.json`, 9 OSM nodes): **no route/line attribution
  at all** — every station is bare `railway=station, station=subway`, and the
  derived `tables/w44_transit_points.csv` has `lines_served` blank on all 442 rows
  (S7c census l.121–122 confirms: "Line identity is not invented"). So a "nearest
  Brown Line station" column cannot be computed from station points alone; it needs
  the line roster or 'L' line geometry. The charge's PRIMARY ("CTA 'L' lines
  shapefile") could supply it, but names no dataset id/host/size. T1-A2 pins the CTA
  dataset AND a declared station→route roster.
- **FAIL-3: "station points in the ward bounding box" is the wrong search set for a
  nearest-station distance (T1-A3).** Measured distances from the ward polygon to
  the 9 bbox stations: Addison/Belmont/Southport/Wellington = 0 m (inside), Diversey
  = 7 m, Sheridan = 132 m, Fullerton = 828 m, Wilson = 1,148 m, Lawrence = 1,656 m.
  A rectangular bbox both (a) includes stations irrelevant to ward pins and (b) can
  exclude a nearer station just outside the box, and it is undefined whether
  edge-of-ward pins should be measured to a station 7 m outside the ward (Diversey)
  or only inside. The nearest-station answer is dominated by this choice. Declare a
  search radius (all stations within R km of any ward parcel), not a bbox (T1-A3).

## S4-B. SPEC COMPLETENESS — PASS WITH T1-A1, T1-A3, T1-A4

- Walk bands are internally consistent: 400/800/1600 m at ~80 m/min = 5/10/20 min —
  the "5-10-20-minute convention" checks out; no amendment to the band edges.
- **Gap 1 (in T1-A1): "meters, straight-line" names no CRS.** Straight-line metres
  must be measured in a projected CRS (EPSG:6454) or the "meters" are degree-scaled
  noise (the same trap the D2 judge flagged as A-CRS). Folded into T1-A1.
- **Gap 2 (in T1-A3): the station search set is a bbox, not a radius** — see S4-A
  FAIL-3.
- **Gap 3 (in T1-A4): "nearest Brown Line station" has no roster and a known source
  hole.** The S7c census records that **Paulina (Brown) is ABSENT** from the OSM
  payload (l.114) and that the Brown-Line Addison duplicate is absent (l.115–116).
  Paulina is material to ward-44 Brown-Line proximity (it sits south of Belmont), so
  a Brown-Line column built on the OSM set is biased. The charge's CTA dataset may
  include it; the roster must be declared and Paulina's presence/absence recorded as
  a coverage fact (T1-A4).
- **Gap 4 (in T1-A4): 11 axis addresses are literally "UNKNOWN"** (measured). Their
  representative-point coordinate may still exist from geometry, but any
  address-geocoding route fails them; declare the UNKNOWN-address handling so the
  distance census does not silently drop 11 pins.

## S4-C. ACCEPTANCE FALSIFIABILITY — PASS, TWO HARDENINGS (T1-A3, T1-A4)

- "Distance census: 5,133/5,133 PINs valued or reasoned. FALSIFIER: any silent PIN."
  — this is the best acceptance line of the four charges: two-sided ("valued or
  reasoned"), mechanical (count must equal 5,133), with the *reasoned* escape hatch
  guarded by "any silent PIN". Pass in substance.
- **Harden 1 (T1-A3): no falsifier on station-set completeness.** Nothing checks that
  the station set is the full radius set — a seat could ship 4 stations and still
  "pass" the PIN census. Add a station-conservation anchor (all stations within R,
  count pinned in the probe, plus the named-4 in-ward check).
- **Harden 2 (T1-A4): the walk-band census should be declared to sum to 5,133
  across bands, bidirectionally** — the charge says "census sums to 5,133" already;
  add that a pin may appear in exactly one band (mutually exclusive) and that
  >1600 m is a real, populated band, not a catch-all (Lawrence is 1,656 m from the
  ward edge, so far pins exist).
- Determinism + chunk-log-sha lines: mechanical in intent; the chunk-log line names
  no path and no prohibited-event form (T1-A4 ports the N2-A7 form).

## S4-D. RISK & DEFECT COVERAGE — GOOD, THREE MISSING (T1-A4)

- Ledger 1 (straight-line ≠ network walk), 2 (stations-vs-entrances layer pinned in
  probe), 3 (pre-2009 Brown Line expansion NOT captured, named OPEN) — the right
  three, and item 3 correctly bounds the historical question out of scope.
- **Missing: (a)** the coordinate-source risk — the distance deliverable depends on a
  coordinate derivation that can fail for UNKNOWN addresses or degenerate parcels
  (T1-A1); **(b)** no route attribution in the station source means line labeling is
  a roster decision, and the roster has known holes (Paulina absent) (T1-A2/A4);
  **(c)** bbox-vs-radius station-set bias at the ward edge (Diversey 7 m outside
  would be excluded by a strict inside test but is the nearest station for the
  ward's northeast pins) (T1-A3). Appended (T1-A4).

## S4-E. COST/TOKEN DISCIPLINE — PASS

- Cap 80 is plausible: one or two geometry fetches (small: the OSM station payload is
  9 nodes; the CTA 'L' lines shapefile is a single small layer) + a local 5,133-point
  distance computation (vectorised, sub-minute) + a census. N3 did 128 network
  fetches in `T1 turns=40/150`; T1 is far lighter. No cap amendment.

## S4-F. SCOPE DISCIPLINE — PASS ON PATHS/SHAS, ONE MISSING INPUT

- Paths: stage dir `attribution/captures/transit-v1/` absent on disk (measured) —
  clean. Non-goals (no bus routes/OPEN; no ridership/OPEN; no narrative) are correct.
- Pins: both frozen inputs inline + MATCH — good.
- **Missing input (T1-A1): the coordinate source** — the charge reaches outside its
  frozen set for PIN coordinates (and, if geocoding, for a network host). Adding P1
  as frozen input 3 closes it. Also the charge does not mention that transit station
  points already exist on disk (`tables/w44_transit_points.csv`, sha
  `9232082a64470c42acef695e13eab10a66ee315bf6da028e753d384437de0af3`, 442 rows / 9
  rail; and `raw/stage-7c/T2-rail-stations.json`, sha
  `f7786ee7e9d0dbde8e7a2c21588046f7a3d7a42c52ab518a60c03366b106babe`) — a partial
  reuse (station points yes, line geometry/roster no) that should be declared
  (T1-A2).
- Cross-charge: T1 is self-contained (no N4/B1 dependency), correctly the lightest
  of the four. The walk-band convention is consistent with the estate's distance
  work (D2's ~10 m APPROX used a projected CRS; T1-A1 mandates the same).

## S4 AMENDMENTS (patch-ready)

**T1-A1 (BLOCKING — coordinate source + CRS; §FROZEN INPUTS + §ANALYSIS item 3).**
Exact text to change (FROZEN INPUTS, add item 3) and ANALYSIS item 3:
`3. t1-pin-station-distance.csv: all 5,133 axis PINs → nearest rail station (meters, straight-line), nearest Brown Line station separately, walk bands ≤400m / 400-800m / 800-1600m / >1600m (5-10-20-minute convention, declared); census sums to 5,133. FALSIFIER: any count gap.`
Why: neither frozen input carries PIN coordinates; the distance deliverable is
unrunnable as written, and "meters" names no CRS. P1 geometry covers all 5,133 pins
(measured, 0 missing).
Replacement: add to FROZEN INPUTS — `3. raw/stage-8/P1-parcels-2021-ward.geojson sha256 ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74 (5,230 polygons / 5,137 distinct pin10; the PIN representative-point source — it covers all 5,133 axis pins, measured).` AND item 3 → `3. t1-pin-station-distance.csv: all 5,133 axis PINs → nearest rail station, nearest Brown Line station separately, and band assignment; distances in METRES, straight-line, computed in EPSG:6454 (reproject PIN representative points and station points to metres before measuring — a degrees-based distance is FORBIDDEN); PIN point = polygon representative interior point (topology declared); the 11 UNKNOWN-address pins still receive a geometry point and are flagged ADDR-UNKNOWN, never dropped. Bands ≤400 / 400–800 / 800–1600 / >1600 m (5-10-20-minute at 80 m/min, declared). Census sums to 5,133, each PIN in exactly one band. FALSIFIER: any count gap, any degree-scaled distance, or a pin in two bands.`

**T1-A2 (BLOCKING — line identity source + roster; §SOURCE LADDER + §PRIMARY OBJECTIVE).**
Exact text to change (§SOURCE LADDER PRIMARY) and PRIMARY OBJECTIVE "nearest Brown Line station separately":
`- PRIMARY: City of Chicago Data Portal — CTA 'L' lines shapefile + CTA stations/entrances points.`
Why: no station data on disk carries route attribution (lines_served blank on all
442 rows; T2 nodes bare `railway=station,station=subway`), so "Brown Line" cannot be
derived from points; and the estate's OSM-derived station tables are a partial
artifact to declare.
Replacement (ladder): `- PRIMARY: City of Chicago Data Portal — CTA 'L' lines shapefile (dataset id + host + byte size pinned in the probe receipt BEFORE bulk) + CTA stations/entrances points. The lines shapefile is REQUIRED for the Brown-Line labeling and for the separately-computed nearest-Brown-Line column; a station-points-only route is NOT-DONE-SOURCE for the Brown-Line deliverables. FALLBACK: CTA developer static feeds (GTFS) with its routes/stops parsed to the same roster. REUSE (partial, declared): tables/w44_transit_points.csv (sha 9232082a…de0af3; 9 rail stations, 4 in-ward) and raw/stage-7c/T2-rail-stations.json (sha f7786ee7…106babe) supply station POINTS with no route attribution and with known holes (Paulina absent, Brown-Line Addison absent per S7c census) — usable only after the PRIMARY roster fills the line identity.` AND append to ANALYSIS item 2: `Station→route roster declared explicitly in the probe (in-ward: Addison=Red, Belmont=Red/Brown/Purple, Southport=Brown, Wellington=Brown) and extended to the search radius; Paulina (Brown) presence/absence recorded as a coverage fact, never silently omitted from the Brown-Line nearest computation.`

**T1-A3 (search radius + station conservation; §ANALYSIS item 2 + §ACCEPTANCE).**
Exact text to change (ANALYSIS item 2 "station points in the ward bounding box") and add an acceptance line.
Why: a bbox is the wrong nearest-station search set (Diversey at 7 m outside is the
nearest station for northeast pins; measured distances to the 9 bbox stations span
0–1,656 m), and nothing conserves the station set.
Replacement (item 2): `2. t1-rail-lines.geojson + t1-stations.geojson: ward-intersecting lines labeled (Brown Line explicitly, via the T1-A2 roster); station points = ALL stations within the declared search radius R (R = 3,000 m from any ward parcel, declared — a rectangular bbox is NOT the search set) so edge pins see their true nearest station (Diversey, 7 m outside the boundary, must be available).`
AND add acceptance line: `- [ ] Station conservation: the station set equals the full count of CTA rail stations within R (count pinned in the probe), includes the named in-ward four (Addison, Belmont, Southport, Wellington) and a declared Brown-Line roster; the nearest-station assignment for each of the 5,133 pins names a station from that set. FALSIFIER: a missing station within R, or a nearest-station answer from outside the declared set.`

**T1-A4 (§DEFECT LEDGER append + §ACCEPTANCE fetch line).**
Exact text to change (§DEFECT LEDGER item 3 tail) and chunk-log line `- [ ] chunk-log sha recorded and unchanged at gate; no foreign host. FALSIFIER: drift/foreign event.`
Replacement (ledger append after item 3): `4. Coordinate derivation: distances rest on PIN representative points from P1 geometry, not geocoded addresses; 11 axis addresses are literally UNKNOWN and are flagged ADDR-UNKNOWN but still measured; a degenerate/empty parcel would be declared EMPTY, never assigned a fabricated point. 5. Line identity is a declared ROSTER, not a source attribute: no station on disk carries route/line tags (lines_served blank on all 442 transit rows), and the OSM payload omits Paulina (Brown) and the Brown-Line Addison — the probe must reconcile the CTA roster against these holes so the Brown-Line nearest column is not biased by an incomplete station set. 6. Search-radius edge effects: a strict inside-ward test would drop Diversey (7 m outside), the nearest station for the northeast pins — the radius rule (T1-A3) governs, and the boundary-adjacent assignment is reported.`
AND (fetch) → `- [ ] Fetch discipline: no web_fetch/web_search/curl/HTTP event except to the pinned CTA/Data-Portal host(s) named in the probe; the chunk-log file (path named in the probe) sha recorded at gate and close and unchanged; determinism = derived CSVs re-built to byte-identical sha. FALSIFIER: any unpinned-host fetch, chunk-log sha drift, or derived-CSV sha drift.`

---


# CROSS-CHARGE SYNTHESIS (axis F, estate-wide)

Four findings are *shared* across the charges and should be closed as a set, not
per-charge, because the same defect recurs — this is the value of reviewing the four
together:

1. **Genre source-ladders (N4-A1, Z1-A1, B1-A2, T1-A2).** All four name a *category*
   ("Cook County GIS Open Data", "City Council legislation record", "Cook County /
   Chicago open-data building footprint layer", and T1's is closest to concrete but
   still lacks a dataset id/size). The FETCH LAW binds to a named host, so each must
   pin host + dataset id + byte size in the probe before bulk. Three of the four also
   have a *reuse* artifact already on disk that the charge either ignores (N4: P1
   parcel geometry, 5,230 polygons) or mis-scopes (Z1: e7 is 2010–2026 citywide, not
   1990–2026 ward-44; T1: 9 rail station points exist but no line attribution).

2. **The estate already holds three of the four "missing" geometry layers.**
   Measured on disk: parcel polygons (`raw/stage-8/P1-parcels-2021-ward.geojson`),
   rail stations (`tables/w44_transit_points.csv`), and the zoned-docket text
   (`e7-zoning-docket.csv`). Only building footprints are genuinely absent. N4's
   premise "the physical-land-parcel count the estate lacks" is falsified (the
   PIN10↔PIN14 unit structure in the frozen address file *is* the parcel structure:
   4,082 single-unit + 1,051 multi-unit PIN10s; e13 tieback collapses ~25 more →
   ~5,108 physical parcels derivable with zero geometry). D1's REUSE-FIRST
   convention (l.30–33) is the estate norm all four should follow.

3. **Area/CRS is a cross-charge contract, not an N4 detail (N4-A6 → B1-A4).** B1 and
   V2 both hard-gate on N4 "parcel areas," but N4 as written emits no `area_m2` and
   names no CRS. The ftUS/m² trap is measured and live (EPSG:3435 area 7,396.8 vs
   true 687.19 m² — a 10.76× error). N4 must emit `area_m2` in EPSG:6454; B1 and V2
   must consume that column, never re-derive. This is the one place a defect in one
   subject silently corrupts two others.

4. **Grain is undeclared at every PIN join (N4-A3, Z1-A4, B1-A2, T1-A3).** Each
   charge says "every axis PIN" or "PIN-count share" without declaring PIN10 vs
   PIN14, or per-polygon vs per-PIN, or the majority-area/centroid-in-parcel rule.
   The estate has precedent (D1 majority-area; S8 distinct-PIN10 for building
   totals) that each charge should cite rather than reinvent. A wrong grain choice
   moves every downstream denominator.

5. **Anchor-integrity (N4-A4).** The "5,144 universe table" carried across the estate
   is an M1-based per-precinct PARTITION SUM (11 double-counts), not a distinct-PIN
   count (5,133); and M1→M2 precinct geometry drift (44004/44008, IoU 0.07/0.08; 98
   parcels move) means per-precinct tax-vs-physical deltas must be recomputed on M2.
   Any charge reconciling against "5,144" inherits the error.

**Sequencing recommendation (not my write-scope — for the orchestrator):** N4 must
be repaired (UNSOUND) and re-staged before B1's item 3/4 or V2 can run, since both
consume N4 geometry/area. Z1 and T1 are independently dispatchable after their
blocking amendments; neither depends on N4. Cap sizing is sound on all four
(N4 150 / Z1 120 / B1 120 / T1 80), with N4's only caveat being scope (reuse), not
turns.

# METERING

- Turns: `T1 turns≈45/150` at verdict authoring (read-only + measured disk passes,
  batched shells). Model: deepseek/deepseek-v4.1-flash on the cmd lane throughout.
- Cost: measured from this seat's persisted cmd session ledger
  `~/.commandcode/projects/home-greenknight-ward44-model/7ee08174-c14c-4aad-bbb3-540e495ab504.jsonl`,
  summing every `message.usage.costUsd` record (no estimates): **89 records, sum
  $0.144271164** at last read before verdict completion (this final write adds ≤1
  record; the exact figure is re-readable by the orchestrator's gate re-run).
- All checks were local reads, `sha256sum`, `wc/head/grep`, geopandas/shapely/pyproj
  in `~/miniconda/bin/python`, and git-status reading. Zero network fetches. No
  charge, dispatch, manifest, capture, or log artifact modified; no deletions; no
  commit. `git status` containment: the only new artifact authored by this seat is
  `attribution/reviews/verdict-TA.md`.

JUDGE-COMPLETE
