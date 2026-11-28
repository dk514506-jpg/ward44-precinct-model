# Close — Seat B1 (building-footprints capture + attribution leg)

Charge: `CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1` — sha256
`8dd5149d1f0f0fb8a7fbc1b958cc470358e54ac0764f41d69969c1e1b1bfeb8a`
(sha16 pin `8dd5149d1f0f0fb8` verified FIRST ACTION, before any read of the
charge body or frozen inputs). Status: STAGED → EXECUTED.
Stage: `attribution/captures/building-footprints-v1/`.

Lane/billing (verbatim): cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## A — Source provenance
- `b1-source-probe.md` written FIRST, before any bulk step; sha256
  `f4a1bf05c368e25ed56111d8bcecdb624639af1486e5870b72d9c2a3483f6628`
  (4,422 bytes), byte-stable thereafter — re-measured unchanged at close.
- Gate verification (FIRST ACTION): charge sha16 `8dd5149d1f0f0fb8` MATCH;
  all 3 frozen inputs MATCH (M4 `cccea265…29ff56`, axis `bd462753…588a79`,
  e13 `84c6c79b…cd16d662`). N4 dependency GATED
  (`parcel-geometry-v1/close-N4-parcel-geometry.md` STAGED→EXECUTED,
  `area_m2` in EPSG:6454 present) — items 3 and 4 shipped, not deferred.
- Resolved route: **FETCH, source-ladder PRIMARY** (no cached layer existed).
  Single host `data.cityofchicago.org` (City of Chicago Data Portal) —
  `datacatalog.cookcountyil.gov` appears nowhere as a fetch target.
  Dataset id `syp8-uezg` "Building Footprints", category Buildings.
  Resource `https://data.cityofchicago.org/resource/syp8-uezg.json`;
  metadata `https://data.cityofchicago.org/api/views/syp8-uezg.json` and
  `…/api/views/metadata/v1/syp8-uezg.json`.
- Ward-clipped query REQUIRED and used:
  `within_box(the_geom,41.954451509,-87.666530197,41.932521591,-87.630423643)`
  (M4 bbox from the frozen boundary). A full-county unconditional download
  was never made; size anchors pinned in the probe before bulk: ward-bbox
  `count(1)` = **9,675** features, probe sample 5 rows / 5,484 bytes.
- Format: SoQL JSON, `the_geom` GeoJSON MultiPolygon (geographic CRS); all
  metric work reprojected to EPSG:6454 (NAD83(2011) Illinois East, metres).
- License / attribution (as published): `licenseId = SEE_TERMS_OF_USE`,
  "See Terms of Use", attribution `City of Chicago`. Open-data use with
  attribution permitted; defect-ledger 3 NOT-DONE-SOURCE not triggered.
- Height/year as-published: `year_built`, `stories`, `no_stories` carried
  verbatim; **no height column exists** — absence declared, no height
  synthesized from stories.
- Vintage caveat (defect ledger 1): metadata "Current as of August 2015",
  `rowsUpdatedAt` 2015-08-15; 2015-vintage footprints against a 2021 N4
  parcel layer and 2026 PIN universe. Carried as a basis caveat.
- Bulk: 5 ordered chunks (`$order=:id`, `$limit=2000`), 9,675/9,675 rows,
  9,675 distinct `bldg_id`. Consolidated downloaded source
  `bulk/footprints-ward44-source.json` sha256
  `c61a08e8849269951f721e424ff0d3a3fd1cdf3da6164bd10d5dd3884028b878`
  (11,682,987 bytes). Probe sample sha256
  `5ad8c28404e95a512320fd0de37d58dfdda93fb89cc3cacbc06934df41bd69d5`.

## B — Footprint census (feature counted exactly once)
- Conservation: **9,675** bbox rows = 9,675 distinct + **0** duplicate
  `bldg_id`; split **2,758** outside M4 (bbox over-capture) + **6,917**
  intersecting M4. All **6,917** written once to
  `b1-footprints-ward44.geojson` (sha
  `26d77ebf36ca59c17a87771fa533290d08a969740211c6ddd7538937c0595d90`,
  5,408,170 bytes). No duplicate feature; bldg-id set equals the source's
  intersecting set (independent check).
- Join rule (declared): footprint centroid covered by an N4 polygon → that
  `pin10`; multi-pin ties → smallest-area covering parcel. Result **6,911**
  joined, **3** UNJOINED (no N4 parcel at centroid), **56** ambiguous
  (multi-pin tie, resolved by the declared rule, counted not dropped).
- The 6,911 joined = 6,907 on axis PIN10 + 4 on 2 non-axis assessor-aggregate
  pins (`1421999001`, `1428999001`); the 3 UNJOINED are reported in the
  GeoJSON `b1_metadata`, never silently absorbed.
- Height absence is explicit in every feature (`height_m: null` +
  `height_note`), year/story fields as-published.

## C — By-PIN cross-check (residential universe only)
- `b1-footprint-by-pin.csv` sha
  `8ab05abe7ae21a04d408aa3893fc4d4f7ed3b7c42e23c0b2db07a94aee7e2e84`
  (5,135 data rows). Universe partition: **2,925** `RESIDENTIAL-E13` +
  **2,208** `OUT-OF-UNIVERSE-NON-E13` (axis pins absent from e13, non-
  residential, counted NEVER "unmatched") + **2** `NON-AXIS-FOOTPRINT-PIN`
  = 5,135. Every e13 residential pin classified: **2,795**
  FOOTPRINT-PRESENT + **130** FOOTPRINT-ABSENT = 2,925 (no pin neither).
  No per-class attribution asserted for the 2,208 beyond the frozen N2 axis
  `class` column, which is named/pinned as the source.
- Assessor total per PIN = SUM of latest-year cards (per-PIN max of the e13
  `year` column), ft²; e13 `char_bldg_sf` coerced from float-strings.
  Measured: **206** multi-card pins (per-PIN rule), **200** with differing
  per-card values; global-2026 alternative measured 198/194 (charge premise)
  and is NOT used. Example PIN14 `14201080110000` latest-year cards
  **3,619 + 960 = 4,579 ft²** reproduced. Premise note (facts only): at disk
  this PIN14 carries 2026 rows on both cards, so the charge's "does not
  exist in the global reading" wording is not reproduced; the cross-check
  uses the per-PIN rule regardless.
- Unit-explicit comparison: footprint projection ft² = m² × **10.7639**
  (charge-pinned); assessor ft² never subtracted from m². Tolerance
  **±20%** declared (charge default), applied to
  `(footprint_ft2 − assessor_ft2) / assessor_ft2`.
- Delta census (enumerated per row, every delta carries both sign and pct;
  NEVER absorbed): OUT-OF-TOL-LOW **2,561**, OUT-OF-TOL-HIGH **39**,
  WITHIN-TOL-LOW **143**, WITHIN-TOL-HIGH **36**,
  NO-FOOTPRINT-RESIDENTIAL **130**, ZERO-ASSESSOR-AREA **16**,
  OUT-OF-UNIVERSE-NO-CROSSCHECK **2,210** — sums to 5,135. Deltas both
  ways present; the dominant low tail is consistent with defect ledger 6
  (2015 projection/roof coverage vs 2026 assessor gross floor area, storeys
  summed) and the 2015-vintage caveat, not an absorbed discrepancy.
- Per-structure area reported as mean and as a pipe-delimited per-structure
  list on every row; footprints are 1:1 with `bldg_id` (no double count).

## D — Density by corridor (ground coverage, m²/m²)
- `b1-density-by-corridor.csv` sha
  `4760ea89ca0cfea312d35563860d2e194884ceac60d6a41d4b13b192f3b9f575`
  (5 rows: 4 classes + WARD-TOTAL). Ratio =
  footprint projection area (m², EPSG:6454) / N4 `area_m2` (EPSG:6454),
  both summed per N2 axis corridor class:
  CORRIDOR-COMMERCIAL 0.510647556 (745 pins), RESIDENTIAL-STREET 0.529990363
  (2,170), OTHER 0.432122622 (2,196), UNCLASSIFIABLE-ADDRESS 0.062365738
  (22), WARD-TOTAL 0.472599382 (5,133). Pin and footprint counts conserve
  across classes to the ward total. This is GROUND COVERAGE only; no
  GFA/parcel column is mixed in (defect ledger 6), stated in every row.

## E — Acceptance falsifiers
- [PASS] Probe precedes bulk, byte-stable: probe written first, sha
  `f4a1bf05…3f6628` unchanged at close; bulk begins only after it.
- [PASS] Census: 9,675 = 9,675 distinct + 0 dup; 2,758 outside + 6,917
  intersecting = 9,675; 6,917 GeoJSON features, one per intersecting
  footprint; 2,795+130 = 2,925 e13 pins classified; 2,208 OUT-OF-UNIVERSE
  counted; universe 2,925+2,208+2 = 5,135 closes.
- [PASS] Cross-check: ±20% tolerance declared, deltas enumerated both ways
  and never absorbed; ft²↔m² explicit; ratio m²/m² only, no floor-area mix.
- [PASS] Determinism: two consecutive full builds re-created all three
  derived artifacts byte-identically — geojson `26d77ebf…d90`, by-pin
  `8ab05abe…e84`, density `4760ea89…f575`, **0 sha drift**.
- [PASS] Fetch discipline: 10 fetches, all host `data.cityofchicago.org`,
  0 foreign hosts, 0 retries, 0 FAILED; chunk-log gate (5 probe rows) sha
  `253f52d8…6691cb11`, close (10 rows) sha
  `b4ed12901cdebf0fd842bd11cfd1211678a779a47eb1b727743268d3fdca7b95`;
  gate bytes are a verbatim prefix of the close file (append-only, 0
  recorded-row drift), 0 derived-CSV drift.
- Independent verifier `verify_b1.py` (does not import the builder):
  **INDEPENDENT-PASS CLEAN — 0 failures** across 28 checks (census, GeoJSON
  id-set, join/unjoined/ambiguous re-derivation by reverse polygon method,
  universe/status conservation, delta arithmetic + tolerance classes,
  example per-card sum, density ratio and conservation).

## F — Parent integrity / R-B3
- `sha256sum -c` over charge + 3 frozen inputs + N4 geojson + N4 chunk-log +
  N4 close = **7/7 OK**; no parent artifact was written.
- **R-B3 (facts only):** every figure is a count/area/ratio/basis, not an
  identity, intent, owner or causal claim. "OUT-OF-UNIVERSE" is a census
  class (absence from e13), not a characterization of persons or property.
  Direction of delta (footprint vs assessor) is arithmetic only; no cause
  (vintage, storeys, annexation) is asserted beyond labeled basis caveats.

## G — Fetch discipline / chunk-log
- 10 fetches total: 5 probe (P1–P5, catalog/metadata/count/sample) + 5 bulk
  (B1–B5, ordered ward-bbox chunks). All `data.cityofchicago.org`; the only
  other host string in any artifact is the inert N4 provenance citation,
  never fetched here. `chunk-log.csv` one row per fetch, append-only,
  bounded-retry clause (3 then declared) never exercised.

## H — Metering
- Metering (PINS 1/4/5/6): `T1 turns≈40/120 proj≈46` — seat-observed tool
  events; the opencode lane exposes no cmd-style T1 counter, so this is a
  declared approximation, not a cmd measurement. Cap 120, no continuation
  or re-dispatch. Probe written first, close skeleton first with marker
  last, deterministic rebuild, index/schema-first reads, no raw-corpus
  re-reads, batched shell passes.
- `usage.costUsd` = **0.0130989085** (measured, not estimated) from session
  `ses_de093084bffeIG6IdG4yCHOuYw` (title "Seat B1 Building Footprints
  Execution Brief"), field `session.cost` in
  `~/.local/share/opencode/opencode.db`, read at close-authoring time.
  Co-measured: tokens_input 99,040 / tokens_output 16,673 / reasoning
  19,392 / cache_read 3,043,584. Model recorded by the session DB as
  `tencent/hy4-flash` (provider openrouter); the brief's cmd/GOAT lane line
  is recorded verbatim above and not reconciled against this DB field
  (TOKEN-COST-PINS pin 6: real meter reading, no synthetic figure).
- Billing restated verbatim: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

DONE-B1
