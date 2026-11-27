# Close — Seat N4 (parcel-geometry capture leg)

Charge: `CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1` — sha256
`fb7c84d7010a2629a4e6a39dd5ace1788ee60f73440312dff856209ea593d39f`
(sha16 pin `fb7c84d7010a2629` verified FIRST ACTION, before any read of the
charge body or frozen inputs). Status: STAGED → EXECUTED.
Stage: `attribution/captures/parcel-geometry-v1/`.

Lane/billing (verbatim): opencode lane →
OpenRouter (tencent/hy4-flash; the GOAT plan is out of credits —
principal-directed lane switch 2026-11-27). Not cmd, not Nous, not
Xiaomi.

## A — Source provenance
- `n4-source-probe.md` written FIRST in the stage dir, before any bulk step;
  sha256 `3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26`
  (4,293 bytes), byte-stable thereafter — re-measured unchanged at close.
- Resolved route: **REUSE**. The pinned stage-8 P1 ward extract resolved at
  gate: `raw/stage-8/P1-parcels-2021-ward.geojson`, sha256
  `ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74`
  (= pin); parent `raw/stage-8/P1-parcels-2021.geojson` sha256
  `ee9c1a7457db4c599b748426dc4bb44882956eb24176473ae0c9a5e962463dd5`.
  No ladder entry, no bulk download.
- Inert provenance citation (NOT fetched, NOT resolved this session): host
  `datacatalog.cookcountyil.gov`, dataset `77tz-riq7`,
  `https://datacatalog.cookcountyil.gov/resource/77tz-riq7.geojson`,
  charge query `$select=pin10,pinu,parceltype,the_geom` with
  `within_box(the_geom,41.97,-87.67,41.92,-87.63)`. Size anchors declared
  before any bulk step: ward extract 2,986,128 bytes / 5,230 features;
  within_box parent 7,281,356 bytes / 16,923 features.
- Format: GeoJSON FeatureCollection of MultiPolygons, geographic CRS; all
  metric work reprojected to EPSG:6454 (NAD83(2011) Illinois East, metres).
  License/attribution line: Cook County Assessor's Office parcel boundaries
  via Cook County Data Catalog, public-sector open data with attribution to
  the Cook County Assessor's Office (carried from frozen stage-8 provenance;
  no live license fetch on the reuse route, declared).
- PIN join verified on sample before any bulk: `pin10` ↔ address `pin10`
  20/20 on first-20 sample, 5,133/5,137 whole layer; PIN14 column is `pin`.
  Vintage caveat: 2021-vintage geometry against a 2026 PIN universe — the
  2021 P1 vintage governs the geometry; the 2026 assessor universe governs
  the PIN census, and the gap is measured in section C, not hidden.

## B — Feature census
- Topology rule declared and executed: **representative interior point
  within M4** (`M4.covers(geometry.representative_point())`). Result:
  **5,230 polygon features / 5,137 distinct PIN10** — exact match to the
  pinned reuse-route target (±0). No polygon maps to two PIN10s.
- Declared-forbidden alternatives measured but NOT substituted: centroid
  within M4 = 5,229 features (differs by one at disk); intersect-with-M4 =
  5,234 / 5,139. Neither is used as an optimization.
- `area_m2` computed per feature after reprojection to EPSG:6454, rounded
  to 6 decimals, emitted as a property on every output feature; ftUS
  (EPSG:3435, ×10.76) is forbidden and absent. B1/V2 consume this column
  and never re-derive area.
- Multi-part grain: 49 PIN10 carry >1 polygon (142 polygons across those
  groups; max 24 parts on aggregate `1420999001`); multi-part PINs are
  counted as one PIN10, never split into false parcels.
- Artifact: `n4-parcels-ward44.geojson` sha256
  `2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2`
  (5,230 features).

## C — Join census (bidirectional)
`n4-taxpin-vs-physical.csv` carries **5,137 rows** = union of the 5,133 axis
PIN10 and 5,137 geometry PIN10; every row has a `status_reason` and every
accounted class has a reason column. No silent PIN in either direction.

| Census cell | Count | Reason / treatment |
|---|---|---|
| axis PIN10 | 5,133 | frozen `n2-corridor-axis.csv`, `skiprows=1` |
| axis present in geometry | 5,133 (100%) | `MATCHED-AXIS-GEOM-ADDR` |
| axis absent from geometry | 0 | ∅ — one-directional census cannot fail |
| geometry PIN10 | 5,137 | rep-point rule |
| geometry PIN10 absent from address universe | 4 | `GEOM-NOT-IN-ADDRESS-AGGREGATE-99XX` |
| address universe distinct PIN10 | 5,133 | 18,187 PIN14 rows |
| PIN10 with one PIN14 unit / >1 unit | 4,082 / 1,051 | max 654 units on `1428207004` |
| malformed PIN14 values | 17 | `pin10` + literal `None`; flagged `MALFORMED-PIN14`, never absorbed |
| multi-part PIN10 | 49 | 142 polygons, one PIN10 each |

- The four geometry-only PIN10s are named explicitly:
  `1420999001` (aggregate/remnant, 24 polygons spanning the ward),
  `1421999001`, `1428999001`, `1429999001` — assessor-aggregate 99xx pins,
  NOT assessor parcel pins; they are reported in the census and excluded
  from the physical-parcel total, with reason, never dropped from the table.
- The 17 malformed PIN14 values (e.g. `1428120043None`, `1420423047None`)
  are flagged on their own rows; their PIN10 join remains valid.
- Unit grain is from the frozen address file only (distinct PIN14 suffixes
  per PIN10); no geometry identity is used anywhere in this census.

## D — Dedup method and result
**Declared method (never guessed):** the merge class is the assessor's own
multiland key — e13 `tieback_key_pin`. Snapshot rule: for each PIN10 take
its latest e13 tax year (0 pins carried conflicting keys at that year); the
collapse key is the first 10 characters of `tieback_key_pin`. A **SHARED-ROOM
merge** is only a key shared by ≥2 distinct axis PIN10s; single-pin keys are
not merges. Physical parcels = distinct PIN10 minus the number of pins
removed by those multi-pin keys.

- e13 tieback coverage: 74 axis PIN10 carry a tieback key; **28 multi-pin
  keys spanning 57 PIN10 → reduction 29 → ward physical total 5,133 − 29 =
  5,104**. (The charge's "~25 → ~5,108" is a conservative estimate; the
  measured 29/5,104 reproduces the panel's own snapshot figure exactly.)
- The collapse is enumerated **pin-by-pin** in
  `n4-tieback-collapse.csv` (57 member rows / 28 groups / 29 savings),
  and each member carries `dedup_group`, `dedup_class` and
  `collapse_member` in `n4-taxpin-vs-physical.csv`.
- **Forbidden alternative, not used:** identical polygon geometry. Measured
  elsewhere in the estate, it falsely merges 33 groups spanning 74 distinct
  PIN10s and misses the 49 multi-part PIN10s; no geometry-identity merge is
  performed here.
- The t13 "5,144" is an M1-based per-precinct partition sum (straddler
  double-count) and is **not** used as a distinct-PIN anchor anywhere.

## E — Per-precinct table (M2 base)
Assignment is the representative-point spatial join to M2-2025 (21/21
ward-44 precincts, field `ward_preci`); straddlers are assigned to their
rep-point precinct only. Both the physical and tax columns are computed on
the **same M2 base**; no mixed-base delta.

| precinct | physical | M2 tax PIN10 | Δ phys−tax | straddler PIN10 | M1→M2 PIN10 | M1→M2 features |
|---|---|---|---|---|---|---|
| 44001 | 45 | 45 | 0 | 1 | 0 | 0 |
| 44002 | 409 | 416 | -7 | 3 | 0 | 0 |
| 44003 | 37 | 37 | 0 | 2 | 0 | 0 |
| 44004 | 85 | 85 | 0 | 3 | 61 | 61 |
| 44005 | 175 | 175 | 0 | 0 | 0 | 0 |
| 44006 | 151 | 151 | 0 | 0 | 0 | 0 |
| 44007 | 70 | 70 | 0 | 0 | 0 | 0 |
| 44008 | 48 | 48 | 0 | 1 | 22 | 37 |
| 44009 | 510 | 514 | -4 | 0 | 0 | 0 |
| 44010 | 379 | 382 | -3 | 0 | 0 | 0 |
| 44011 | 400 | 402 | -2 | 0 | 0 | 0 |
| 44012 | 66 | 66 | 0 | 0 | 0 | 0 |
| 44013 | 330 | 331 | -1 | 0 | 0 | 0 |
| 44014 | 326 | 326 | 0 | 2 | 0 | 0 |
| 44015 | 79 | 79 | 0 | 0 | 0 | 0 |
| 44016 | 531 | 531 | 0 | 1 | 0 | 0 |
| 44017 | 127 | 128 | -1 | 0 | 0 | 0 |
| 44018 | 270 | 276 | -6 | 0 | 0 | 0 |
| 44019 | 520 | 521 | -1 | 0 | 0 | 0 |
| 44020 | 248 | 249 | -1 | 0 | 0 | 0 |
| 44021 | 298 | 301 | -3 | 0 | 0 | 0 |
| **WARD TOTAL** | **5,104** | **5,133** | **-29** | **13** | **83** | **98** |

- Conservation: per-precinct physical counts sum to **5,104** = ward
  physical total; M2 tax counts sum to **5,133** = axis universe; every
  row delta equals physical−tax; **residual −29 = the enumerated tieback
  collapse** (no other gap).
- **M1→M2 reassignment (own line, not a tax-vs-physical signal):**
  **98 polygon features / 83 distinct PIN10** change precinct under the
  M1→M2 geometry-vintage move — M1 `44008`→M2 `44004` = 61 features /
  61 PIN10, M1 `44004`→M2 `44008` = 37 features / 22 PIN10. This is
  reported separately so the vintage move is never read as a collapse.
- Straddlers: 26 polygon features / 17 distinct PIN10 cross more than one
  M2 precinct; each is assigned once, to its rep-point precinct. The
  `straddler_pin10_assigned` column sums to 13 because it counts group
  representatives only; the other 4 straddling PIN10 are non-representative
  members of collapse groups and are conserved through their group's
  representative. All 17 remain in the M2 tax sum of 5,133.
- t13's `5,144` is recorded as the M1 partition sum, cited only as a
  premise difference (+11 over the distinct 5,133), never as an anchor.
- Artifact: `n4-physical-parcels-by-precinct.csv` sha256
  `188f80a19d2caf5511190d75f5c989d1b4d3791f0f2b3e1a5d87846881619393`
  (21 precinct rows).

## F — Determinism, parent integrity, R-B3
- Determinism: two consecutive full builds re-created all four derived
  artifacts byte-identically — **0 sha drift**. Final shas:
  geojson `2cbdd23d…6394c3a2`; taxpin `f4dc9147…3f1c40ec`;
  collapse `a110355a…a4815d0d5a`; by-precinct `188f80a1…681619393`.
  Full values are recorded in the wave-manifest rows.
- Probe byte-stable: `3596a039…f5cbd0e26` before bulk, unchanged at close.
- Parent integrity: `sha256sum -c` over the charge + 6 frozen inputs + P1
  parent + M2 dependency = **9/9 OK**; no parent artifact was written.
- Independent verifier (`verify_n4.py`, does not import the build):
  **INDEPENDENT-PASS CLEAN — 0 failures** across rep-point/centroid census,
  output feature/PIN10 census, 5 sampled `area_m2` recomputations, unit and
  multi-part grain, bidirectional join census, collapse enumeration,
  per-precinct conservation, probe byte-stability and chunk-log fetch count.
- **R-B3 (facts only):** every figure above is a count/reason/basis, not an
  identity, intent, beneficial-owner or causal claim. "SHARED-ROOM" is the
  declared e13 tieback-key merge class, not an inference about persons.

## G — Fetch discipline / chunk-log
- **ZERO network fetches.** No `web_fetch`/`web_search`/`curl`/HTTP tool
  event occurred; the reuse route was taken at gate. The only host string
  in any output is the inert `datacatalog.cookcountyil.gov` provenance
  citation in the probe, chunk-log and this close. No foreign host.
- `chunk-log.csv` sha256
  `40e9d3bc9efa84df6920b79cc5c96531ba25272a1e1f857a0f7125e48d3dc294`:
  1 explicitly NON-FETCH reuse-resolution row, **0 fetch rows**. The
  bounded-retry clause (3, then declared) was never exercised.

## H — Metering
- Metering (PINS 1/4/5/6): `T1 turns≈34/150 proj≈38` — seat-observed tool
  events; the opencode lane exposes no cmd-style T1 counter, so this is a
  declared approximation, not a cmd measurement. Cap 150, no continuation
  or re-dispatch. Probe written first, close skeleton written first with
  marker last, deterministic rebuild in two batches, index-first reads,
  no raw-corpus re-reads.
- `usage.costUsd` = **0.012201266** (measured, not estimated) from session
  `ses_de0a40b94ffexI1C4cSpLhex7D` (`opencode` lane → OpenRouter
  `tencent/hy4-flash`), field `session.cost` in
  `~/.local/share/opencode/opencode.db`, read at close-authoring time via
  `sqlite3` SELECT of `cost,tokens_input,tokens_output,tokens_reasoning,
  tokens_cache_read` where `title='Seat N4 parcel-geometry capture brief
  execution'`. Co-measured: tokens_input 83,255 / tokens_output 14,158 /
  reasoning 16,590 / cache_read 3,311,498. Per TOKEN-COST-PINS 6 this is a
  real meter reading; no synthetic figure is substituted.
- Billing restated verbatim: opencode lane → OpenRouter (tencent/hy4-flash;
  the GOAT plan is out of credits — principal-directed lane switch
  2026-11-27). Not cmd, not Nous, not Xiaomi.

DONE-N4
