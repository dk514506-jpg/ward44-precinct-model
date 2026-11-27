# VERDICT-TJ — team review, staged capture/analysis charges N4/Z1/B1/T1
Judge: TJ (independent; blind of TA/TE). Lane/billing: cmd lane → api.commandcode.ai → GOAT plan. Not OpenRouter, not Nous, not Xiaomi.
Seat: judge, estate-general. Independence: verdict-TA.md / verdict-TE.md NOT read.

## S1 — CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1
Subject sha256 (verified FIRST ACTION): `3dce3d22da55bae34d173460d8b9f689957154d0d999bf54bb61a5ff87e2590c` — prefix `3dce3d22da55bae3` MATCH, review proceeds.
Header verdict: **SOUND-WITH-AMENDMENTS**

### S1-A. EXECUTABILITY — CONDITIONAL PASS (needs N4-A1, N4-A2)
- What resolves: all 4 frozen-input shas re-measured MATCH (M4 `cccea265…6029ff56`; universe `86b8d74c…ea65476`; axis `bd462753…54049c`; stage8 `95be4f54…b551f869`). Probe-first pattern means the external source route resolves in the probe receipt; the PIN-joinability gate (layer without a PIN field = NOT-DONE-SOURCE, not worked around) is operational. Stage dir absent (correct — STAGED, not dispatched). M2-precincts-2025.zip present on disk (sha `32eb5cfd…820628fd` measured, unpinned — N4-A1).
- FAIL-1 (N4-A1): "if resolvable" has no criterion and M2 carries no sha. The seat improvises whether M2 opens (corrupt zip? missing geospatial tooling? non-covering polygons?) or falls back to universe labels — the single most consequential fork in item 4, decided silently.
- FAIL-2 (N4-A2): boundary inclusion rule unnamed. Parcels straddling the ward boundary — carried whole, clipped, or centroid-gated — change both the feature census and the physical-parcel count, and no acceptance line can fire without the rule.

### S1-B. SPEC COMPLETENESS — PASS WITH N4-A3, N4-A4
- Dedup two-branch rule is present (source parcel-id vs identical-polygon geometry), but "after topology cleanup" names no tool, tolerance, or operation — the tolerance IS the collapse count (N4-A3).
- Denominators check out: universe TRUE-sum = 5,144 over 21 rows (3 FALSE rows carry 0); axis = 5,133 data rows (5,134 lines incl. the 1-line `# [SS]` header); stage8 = 5,133 distinct pin10, 0 blanks. The charge's standing pair (5,144 / 5,133) is verified — but the 11-delta's nature (boundary-pin double-count across precincts vs universe staleness) and the recount rule are unnamed (N4-A4).
- e13 tieback cross-ref ("labeled secondary view") resolves: e13-reschar file exists (`84c6c79b…`, 83,588 rows, 2,925 distinct pins) — but per its own close (l.314) `tieback_key_pin` is empty on 82,339/83,588 rows, so the secondary view covers a thin minority and must state its coverage (N4-A5).

### S1-C. ACCEPTANCE FALSIFIABILITY — PASS WITH N4-A6 HARDENING
- Probe byte-stability, PIN-join gate, 5,133-accounted, per-precinct sum, chunk-log — two-sided and mechanical in intent. Pass in substance.
- Harden (N4-A6): the feature-census falsifier ("count gap vs the layer's own metadata") has no ward-level metadata to check against when the source is a full-county file — needs the clip-conservation equation. Determinism needs the NQ-precedent operational form (sort order, tool versions, geojson feature order), not one line.

### S1-D. RISK & DEFECT COVERAGE — ADEQUATE, ONE GAP (N4-A5)
- Ledger items 1–5 are the genuine five (assessor lag; proxy-dedup; multiland/remnant; licensing; vintage mismatch). Real coverage.
- Gap: vertical stacking. Condo PINs share one footprint polygon — identical-polygon dedup over-merges stacked units into "one physical parcel." Multiland (side-by-side) is covered; stacked (shared-polygon, distinct units) is not. The close must report the collapse-group size distribution with an e13 class-code condo cross-check.

### S1-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT
- Cap 150 for a download-heavy capture with one spatial join and a geometry-dedup pass is plausible with headroom: the closest heavy-compute precedent (N2: axis + five re-cuts) closed $0.0259 under cap 70. No amendment.

### S1-F. SCOPE DISCIPLINE — PASS WITH N4-A1
- 4/4 frozen inputs pinned by path + full sha (all MATCH). Non-goals correctly single-home footprints→B1, corridor re-cut→later, historic fabric→OPEN. Leak: M2 referenced by path only (N4-A1). e13 cross-ref is read-only secondary — no scope leak. Cross-charge N4→V2/B1 consumption is orchestrator sequencing, not this charge's defect.

### S1 AMENDMENTS
**N4-A1 (§ANALYSIS item 4; M2 pin + resolvability).** Exact text to change: `precinct (spatial join to the 2025 precinct geometry verified/stage-1/M2-precincts-2025.zip if resolvable, else the t13-precinct-universe denominators as the label set), reconciled` Why: "if resolvable" is a silent fork on the per-precinct table; M2 has no pinned sha so a swapped zip passes the gate. Replacement: `precinct (spatial join to the 2025 precinct geometry verified/stage-1/M2-precincts-2025.zip sha256 32eb5cfd5709902e84ae20339d4c5929865175ec48bee31d0d33068e820628fd — RESOLVABLE iff the zip opens, yields precinct polygons covering the ward boundary, and the join completes without topographic failure; else the t13-precinct-universe denominators as the label set, with the branch taken minuted in the close), reconciled`

**N4-A2 (§ANALYSIS item 2 + §ACCEPTANCE feature-census line; boundary inclusion).** Exact text to change: `2. n4-parcels-ward44.geojson (or the source-native format + a converted geojson): parcel polygons intersecting the ward boundary, with the source PIN field carried per feature; row/feature census stated.` Why: "intersecting" admits whole / clipped / centroid-gated readings that change both censuses. Replacement: `2. n4-parcels-ward44.geojson (or the source-native format + a converted geojson): parcel polygons INTERSECTING the ward boundary carried WHOLE (straddling parcels included whole with their full source geometry, never clipped; a straddle-flag column marks boundary-crossers, count reported), with the source PIN field carried per feature; row/feature census stated.` AND acceptance line `every ward-44 intersecting parcel appears once; FALSIFIER: duplicate features or a count gap vs the layer's own metadata.` → `every ward-44 intersecting parcel appears once WHOLE (straddlers flagged, count reported); download feature count minus outside-ward features equals ward file feature count exactly under the whole-carry rule. FALSIFIER: any gap in either direction or any clipped straddler.`

**N4-A3 (§ANALYSIS item 3; topology-cleanup operationalization).** Exact text to change: `dedup = identical polygon geometry after topology cleanup, declared method, never guessed` Why: the cleanup tolerance IS the collapse count — an unspecified snap/buffer changes which polygons count as identical. Replacement: `dedup = identical polygon geometry after topology cleanup with the operation, tool + version, and tolerance declared in the probe (e.g. snap tolerance in meters) and frozen thereafter; the close reports the collapse count AT the declared tolerance plus the count at zero-tolerance as the sensitivity bound, never guessed`

**N4-A4 (§ANALYSIS item 4 + §ACCEPTANCE per-precinct line; denominator recount rules).** Exact text to change: `reconciled against the tax-PIN counts (5,144 universe table / 5,133 axis) with the delta enumerated per precinct.` Why: both figures verified (universe TRUE-sum 5,144 over 21 in_stage2_current=TRUE rows; axis 5,133 data rows = 5,133 distinct pin10; stage8 5,133 distinct pin10, 0 blanks) but the recount rule is unnamed, so the falsifier cannot fire mechanically. Replacement: `reconciled against the tax-PIN counts with recount rules pinned: universe figure = sum of stage8_distinct_pin10_n over the 21 in_stage2_current=TRUE rows (measured 5,144; the 3 FALSE rows carry 0); axis figure = 5,133 data rows excluding the 1-line # header (5,133 distinct pin10); the 11-delta is resolved per precinct (boundary-pin double-count vs universe-staleness stated per precinct), never merely restated.` AND acceptance line `the tax-PIN delta is enumerated per precinct; FALSIFIER: any unexplained gap.` → `the tax-PIN delta is resolved per precinct under the pinned recount rules (5,144 TRUE-sum vs 5,133 axis-distinct); FALSIFIER: any precinct whose delta carries no stated cause.`

**N4-A5 (§DEFECT LEDGER append 6).** Exact text to change: `5. 2026 assessor universe vs capture-year geometry vintage mismatch is a basis caveat carried in the close (a 2023-vintage layer counted against a 2026 PIN universe inflates unmatched counts).` Why: vertical-stacking over-merge (condo PINs, one polygon) is a distinct failure class from multiland, and the e13 secondary view is thin (tieback_key_pin empty 82,339/83,588 rows per the e13 close l.314). Replacement: same item 5 unchanged, then append: `6. Vertical stacking: condo/stacked-unit PINs share one footprint polygon, so identical-polygon dedup over-merges them into "one physical parcel" — reported via the collapse-group size distribution (groups of size 1 / 2-4 / 5+ PINs) with an e13 class-code condo cross-check on 5+ groups; e13 tieback coverage is thin (82,339/83,588 rows carry no tieback_key_pin) and its coverage rate is stated wherever the secondary view is cited.`

**N4-A6 (§ACCEPTANCE determinism line; operational form).** Exact text to change: `- [ ] Determinism byte-identical re-runs of the derived CSVs. FALSIFIER: sha drift.` Why: one line where the NQ precedent (N1-A4/N2-A7) requires the operational form — geojson feature order and float repr are the drift vectors here. Replacement: `- [ ] Determinism: the derived CSVs are byte-identical across two full re-runs (sort keys pinned per file in the close; geospatial tool + version recorded; geojson features emitted in PIN-sorted order with fixed float precision declared). FALSIFIER: any sha drift on re-run.`

## S2 — CHARGE-ATTR-Z1-ZONING-v1
Subject sha256 (verified on reaching subject): `ad58cbeecdf10ce23a2f941f9ead0c3a9c9115ebcf4677f9a5295e27e025b8dd` — prefix `ad58cbeecdf10ce2` MATCH, review proceeds.
Header verdict: **SOUND-WITH-AMENDMENTS**

### S2-A. EXECUTABILITY — CONDITIONAL PASS (needs Z1-A1, Z1-A2)
- What resolves: 3/4 frozen-input shas re-measured MATCH; REUSE-FIRST against e7 is checkable (e7-zoning-docket.csv exists: 1,035 rows, cols recordNumber/title/introductionDate/fileYear/status/controllingBody/filingSponsor, measured sha `ef9e9788…4650a759af`; stage dir absent, correct for STAGED). Probe-first + completeness labels (VERIFIED-FULL / RECORD-PARTIAL, never inferred) are operational.
- FAIL-1 (Z1-A1): frozen input 3 carries NO sha — "sha-pinned into the close at first read" lets the seat bless whatever bytes it first sees, then the gate re-checks equality against the seat's own pin. A drifted-or-substituted e7 passes uncaught. Must pin `ef9e9788…` inline now.
- FAIL-2 (Z1-A2): e7's measured year range is 2010–2026, but the charge's rezoning record spans 1990–2026 — titles are sign-permit-heavy ("Issuance of permits for sign(s)/signboard(s)…", PIN-less). The pre-2010 half rests on a council-legislation source the charge names only as "legislation record" with no dataset, no locator rule, and no empty-era distinction. The seat improvises the 1990–2009 source or silently truncates to 2010.

### S2-B. SPEC COMPLETENESS — PASS WITH Z1-A3, Z1-A4
- Decision rules present: majority-area PD containment (declared, partial count reported); district-class census via spatial join to axis PINs; action taxonomy (upzone/downzone/PD); per-row completeness labels. Sound bones.
- Gap (Z1-A3): the zoning→PIN join rule is unnamed. Zoning polygons and parcels meet at boundaries — centroid-in, majority-area, intersecting — and the census shares (area AND PIN-count) change with the rule. PD containment gets majority-area; the base zoning join gets nothing.
- Gap (Z1-A4): "subject address/area" matching rule unnamed — ordinance prose areas matched to PINs/parcels by what? Geocoded address string? named intersection? map exhibit? Without the match rule the record rows are uncountable.

### S2-C. ACCEPTANCE FALSIFIABILITY — PASS WITH Z1-A5 HARDENING
- Probe stability, per-PIN accounted, per-row citation, determinism, chunk-log — two-sided and mechanical in intent. Pass in substance.
- Harden (Z1-A5): the zoning-census falsifier needs the same clip-conservation equation as N4 (county/city-wide source file clipped to the ward); the rezoning-record falsifier needs the EMPTY-era rule (1990–2009 with no retrievable record = dated EMPTY rows by era in the close, not silent truncation); determinism needs the NQ operational form.

### S2-D. RISK & DEFECT COVERAGE — ADEQUATE, ONE GAP (Z1-A6)
- Ledger items 1–4 are the genuine four (snapshot vs timeline; partial-PD containment; text-mining ambiguity; e7 double-extraction). Real coverage.
- Gap: sign-permit contamination. Measured e7 sample rows are sign-permit issuances, not map amendments — the REUSE-FIRST overlap check needs an explicit exclusion rule (sign/banner/awning permits are not rezonings), else the overlap count is inflated and the record absorbs non-events.

### S2-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT
- Cap 120 for a polygon download + a 1990–2026 legislative text-mining pass with per-row citations is plausible with headroom (record-mining is bounded: e7 overlap check is 1,035 rows; council-record extraction is cite-and-count, explicitly not polygon re-capture). No amendment.

### S2-F. SCOPE DISCIPLINE — PASS WITH Z1-A1
- Frozen inputs 1, 2, 4 pinned by path + full sha (all MATCH); input 3 unpinned (Z1-A1). Non-goals correctly defer causal inference and historical polygons. Cross-charge: Z1 consumes the N2 axis (pinned) and runs independent of N4 — no boundary conflict; corridor-tagging via the axis is consistent with N2's pin-grain rule.

### S2 AMENDMENTS
**Z1-A1 (§FROZEN INPUTS item 3; pin e7 sha).** Exact text to change: `3. attribution/captures/e7-zoning-docket.csv sha256 (verify at gate; sha-pinned into the close at first read)` Why: self-pinning lets the seat bless drifted bytes; measured value exists. Replacement: `3. attribution/captures/e7-zoning-docket.csv sha256 ef9e978825f14296241089dd74c632b6b45d4bc1e3d51b6edc51e4650a759af (1,035 rows measured; seat re-measures at gate and STOPS on any mismatch — the close's "first-read" value must equal this pin, never substitute)`

**Z1-A2 (§SOURCE LADDER PRIMARY + §ANALYSIS item 3; 1990–2009 source rule).** Exact text to change: `- PRIMARY: City of Chicago Data Portal — current zoning polygons; City Council legislation record for zoning map amendments (1990-2026 ward-44 filter) at cite-and-count grain (historical polygon re-capture is a named OPEN).` Why: e7 covers 2010–2026 only (measured fileYear min 2010); the 1990–2009 half has no named dataset or locator, so the seat improvises or truncates. Replacement: `- PRIMARY: City of Chicago Data Portal — current zoning polygons; City Council legislation record for zoning map amendments (1990-2026 ward-44 filter) at cite-and-count grain (historical polygon re-capture is a named OPEN). ERA RULE: the e7 docket covers 2010–2026 (measured); the 1990–2009 half is sourced from the Council Journal proceedings volume-and-page (or the named portal legislation endpoint declared in the probe) — an era with no retrievable record is carried as dated EMPTY-era rows in the close (era bounds + source checked stated), never silently truncated to 2010.`

**Z1-A3 (§ANALYSIS item 2; zoning→PIN join rule).** Exact text to change: `2. z1-zoning-ward44.geojson: current zoning polygons intersecting the ward; district-class census (area and PIN-count shares via spatial join to axis pins).` Why: containment rule unnamed — boundary-straddling PINs change both share figures. Replacement: `2. z1-zoning-ward44.geojson: current zoning polygons intersecting the ward carried WHOLE (same rule as N4-A2; straddlers flagged); district-class census (area and PIN-count shares via spatial join to axis pins under the centroid-in-parcel rule, straddle count reported; any PIN whose centroid falls outside every polygon is UNZONED-UNMATCHED with reason, never forced).`

**Z1-A4 (§ANALYSIS item 3; subject-area match rule).** Exact text to change: `3. z1-rezoning-record.csv: ward-44 zoning map amendments + PDs 1990-2026 — ordinance number, date, subject address/area, action (upzone/downzone/PD), one row per event, completeness label per row (VERIFIED-FULL / RECORD-PARTIAL), never inferred.` Why: how ordinance prose areas become PINs/parcels is unstated — uncountable rows. Replacement: `3. z1-rezoning-record.csv: ward-44 zoning map amendments + PDs 1990-2026 — ordinance number, date, subject address/area, action (upzone/downzone/PD), the SUBJECT-MATCH rule applied per row (geocoded address-to-PIN via stage8 / map-exhibit parcel list / named-intersection bounding stated per row), one row per event, completeness label per row (VERIFIED-FULL / RECORD-PARTIAL), never inferred.`

**Z1-A5 (§ACCEPTANCE hardening; clip equation + EMPTY-era + determinism).** Exact text to change: `- [ ] Zoning census: every intersecting polygon once; every axis PIN matched-or-unmatched-with-reason. FALSIFIER: silent PIN/gap.` Why: needs the whole-carry clip equation, the EMPTY-era rule, and the operational determinism form. Replacement: `- [ ] Zoning census: every intersecting polygon once WHOLE (source file feature count minus outside-ward features equals ward file count exactly); every axis PIN matched-or-UNZONED-UNMATCHED-with-reason under the centroid rule. Rezoning record: 1990–2026 covered by cited rows or dated EMPTY-era rows, never truncated. FALSIFIER: any gap in either direction, any silent PIN, or any era with neither rows nor an EMPTY declaration. Determinism: derived CSVs byte-identical across two re-runs (sort keys pinned per file; tool + version recorded; geojson PIN-sorted, fixed float precision). FALSIFIER: sha drift.`

**Z1-A6 (§DEFECT LEDGER append 5).** Exact text to change: `4. e7 docket overlap recorded; double-extraction is a defect.` Why: measured e7 rows are dominated by sign-permit issuances (PIN-less administrative permits), which are not map amendments. Replacement: same item 4 unchanged, then append: `5. Sign-permit contamination: the e7 docket's measured grain includes sign/banner permit issuances (PIN-less, non-rezoning); the REUSE-FIRST overlap check applies an explicit EXCLUSION rule (sign/banner/awning/facade-permit titles excluded by stated title-pattern, excluded count reported) before counting ward-44 zoning events — non-events never enter the rezoning record.`

## S3 — CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1
Subject sha256 (verified on reaching subject): `bc2cde511ed10868f374c5bc6fb52063306226054dd5bfb33b71bf5598f10fc6` — prefix `bc2cde511ed10868` MATCH, review proceeds.
Header verdict: **SOUND-WITH-AMENDMENTS**

### S3-A. EXECUTABILITY — CONDITIONAL PASS (needs B1-A1)
- What resolves: 3/3 frozen-input shas re-measured MATCH (M4 `cccea265…`; axis `bd462753…`; e13-reschar `84c6c79b…`). Probe-first is operational; the height/year as-published rule with declared absence is executable. Stage dir absent (correct for STAGED). The N4 dependency guard is correctly shaped as STOP-not-partial (PIN-level only + PENDING-N4 marker).
- FAIL (B1-A1): B1 never pins the assessor address file (stage8) yet item 3's corridor tagging and the "every axis PIN" census need PIN→address context the axis file alone does not carry. More importantly the cross-check universe is under-enumerated: e13-reschar holds 83,588 rows but only 2,925 distinct pins (vs the 5,133-PIN ward universe), with 905 blank char_bldg_sf cells. The charge names the cross-check but no coverage denominator — the seat cannot distinguish "cross-check covers the ward" from "cross-check covers 57% of PINs."

### S3-B. SPEC COMPLETENESS — PASS WITH B1-A2, B1-A3
- Decision rules present: centroid-in-parcel join with ambiguous count reported; cross-check deltas enumerated never absorbed with assessor area as cross-check not truth (bidirectional — correct framing); density table gated on N4. Sound bones.
- Gap (B1-A2): "declared tolerance" for the area cross-check is declared nowhere. Footprint polygon area vs assessor char_bldg_sf differ structurally (footprint = ground plan; assessor = gross building area across floors) — without a pinned tolerance band the "enumerated, never absorbed" falsifier cannot fire.
- Gap (B1-A3): the density ratio's two areas are unnamed — built-area (footprint sum, clear) over WHAT parcel area (N4 polygon area? assessor char_land_sf? which vintage?). A ratio without a pinned denominator is uncheckable.

### S3-C. ACCEPTANCE FALSIFIABILITY — PASS WITH B1-A4 HARDENING
- Probe stability, census accounted, cross-check deltas, determinism, chunk-log — two-sided and mechanical in intent. Pass in substance.
- Harden (B1-A4): same clip-conservation equation as N4/Z1 (city/county-wide footprint source clipped to ward); the cross-check falsifier needs the coverage denominator (2,925-pin e13 universe stated, out-of-universe PINs carried as NO-E13-ROW, never silent); determinism needs the NQ operational form.

### S3-D. RISK & DEFECT COVERAGE — ADEQUATE, ONE GAP (B1-A5)
- Ledger items 1–3 are the genuine three (vintage/completeness; multi-structure join stress; licensing). Real coverage.
- Gap: stacked-vs-side-by-side structures. Centroid-in-parcel assigns each footprint to exactly one parcel, but stacked structures (garage + main; primary + coach house — visible in e13 as multicard/multiland flags) share near-identical centroids — the "ambiguous count" needs the tie rule for coincident centroids, else multi-structure parcels under-count silently.

### S3-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT
- Cap 120 for a footprint-layer download + PIN join + corridor density (gated) is plausible with headroom — strictly smaller than the N4 workload (no dedup pass, no dual-branch census). No amendment.

### S3-F. SCOPE DISCIPLINE — PASS WITH B1-A1
- 3/3 frozen inputs pinned by path + full sha (all MATCH). Non-goals correctly single-home parcel boundaries→N4, narrative→later, height/vintage modeling→as-published. No e13-scope leak (read-only cross-check, same pattern as N4's tieback view). Cross-charge: B1's density table depends on N4 gated (guard present and correct); corridor tagging via the pinned axis is consistent.

### S3 AMENDMENTS
**B1-A1 (§FROZEN INPUTS append input 4; cross-check coverage rule).** Exact text to change: `3. attribution/captures/e13-reschar-ward-universe.csv sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662` Why: the cross-check universe covers 2,925 distinct pins (measured) vs the 5,133-PIN ward — without the denominator the seat reports deltas that silently exclude 43% of PINs; and corridor tagging needs the stage8 address context the axis file alone lacks. Replacement: same item 3 unchanged, then append: `4. attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv sha256 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b — PIN→address context for corridor tagging and join census (measured 5,133 distinct pin10, 0 blanks). CROSS-CHECK COVERAGE RULE: the e13 cross-check universe is 2,925 distinct pins (83,588 rows; 905 blank char_bldg_sf) — every axis PIN outside e13 is carried as NO-E13-ROW with reason, and the close states the coverage rate (2,925/5,133) — deltas are never presented as ward-covering.`

**B1-A2 (§ANALYSIS item 3; tolerance band).** Exact text to change: `area; join rule declared (centroid-in-parcel; ambiguous count reported). Cross-check vs e13 char_bldg_sf on the residential universe: delta census enumerated, never absorbed (assessor- recorded area is the CROSS-CHECK, not the truth standard — deltas go both ways).` Why: "declared tolerance" in acceptance has no declared value; footprint-vs-gross-area differ structurally. Replacement: `area; join rule declared (centroid-in-parcel; ambiguous count reported; coincident-centroid tie rule per B1-A5). Cross-check vs e13 char_bldg_sf on the residential universe: delta census enumerated at the pinned tolerance band (|footprint − assessor| / assessor ≤ 15% = AGREE, else DELTA with both values carried), never absorbed (assessor-recorded area is the CROSS-CHECK, not the truth standard — deltas go both ways; multi-floor structures are expected to read footprint < assessor and carry the FLOOR-STACK flag, never a defect).`

**B1-A3 (§ANALYSIS item 4; density denominator).** Exact text to change: `4. b1-density-by-corridor.csv: built-area / parcel-area ratio per corridor class. DEPENDENCY GUARD: requires the N4 parcel layer GATED;` Why: parcel-area source unnamed. Replacement: `4. b1-density-by-corridor.csv: built-area (footprint-polygon area sum) / parcel-area (N4 gated polygon area, whole-carry per N4-A2) ratio per corridor class. DEPENDENCY GUARD: requires the N4 parcel layer GATED;`

**B1-A4 (§ACCEPTANCE hardening; clip equation + coverage + determinism).** Exact text to change: `- [ ] Footprint census: every intersecting feature once; every axis PIN matched-or-unmatched-with-reason. FALSIFIER: silent PIN/gap.` Why: needs the clip equation, the NO-E13-ROW coverage rule, and the operational determinism form. Replacement: `- [ ] Footprint census: every intersecting feature once WHOLE (source file feature count minus outside-ward features equals ward file count exactly); every axis PIN matched-or-unmatched-with-reason under the centroid rule. Cross-check: every in-e13 PIN carries AGREE/DELTA/FLOOR-STACK at the 15% band; every out-of-e13 PIN carries NO-E13-ROW (coverage 2,925/5,133 stated). FALSIFIER: any gap in either direction, any silent PIN, or any absorbed delta. Determinism: derived CSVs byte-identical across two re-runs (sort keys pinned per file; tool + version recorded; geojson PIN-sorted, fixed float precision). FALSIFIER: sha drift.`

**B1-A5 (§DEFECT LEDGER append 4).** Exact text to change: `3. License/attribution recorded; non-compliant use = NOT-DONE-SOURCE.` Why: coincident centroids (stacked structures) break the centroid-in-parcel count silently. Replacement: same item 3 unchanged, then append: `4. Coincident centroids: stacked structures (garage + main, primary + coach house — cf. e13 multicard/multiland flags) share near-identical centroids; the join carries a COINCIDENT-CENTROID tie rule (both structures assigned to the parcel with the shared-centroid count reported, never collapsed to one) — multi-structure parcels are never under-counted by centroid collision.`

## S4 — CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1
Subject sha256 (verified on reaching subject): `7d306c83898936dceb3c11388c2ef48f6dad0d03e784954f235d96dee29a54bf` — prefix `7d306c83898936dc` MATCH, review proceeds.
Header verdict: **SOUND-WITH-AMENDMENTS**

### S4-A. EXECUTABILITY — CONDITIONAL PASS (needs T1-A1)
- What resolves: 2/2 frozen-input shas re-measured MATCH (M4 `cccea265…`; axis `bd462753…`). Probe-first (stations-vs-entrances pinned in probe, no switching after census) is operational; the straight-line method with walk-band buckets (≤400 / 400–800 / 800–1600 / >1600, 5-10-20-min convention declared) is computable. Stage dir absent (correct for STAGED). Brown Line named explicitly in both objective and source labeling.
- FAIL (T1-A1): NO PIN COORDINATE SOURCE IS PINNED. Stage8 (the only assessor address file) carries NO coordinate columns (measured header: pin/pin10/tax_year/property_address/property_city/property_state/property_zip — no lat/lon/x/y/geom; the "y" grep hits were address/city/state substrings). The distance table (5,133 PINs → meters to nearest station) cannot be computed from the two frozen inputs alone: M4 is one ward polygon, the axis is pin10/class/street/address strings. The seat must either geocode 5,133 addresses (unnamed geocoder, unnamed NOT-FOUND rule) or join N4 parcels (not gated, not a frozen input) — either way it improvises the single most consequential input to every distance value.

### S4-B. SPEC COMPLETENESS — PASS WITH T1-A2
- Decision rules present: straight-line (not network) in every output header; bounding-box station capture; separate Brown Line column; walk-band buckets with declared convention. Sound bones.
- Gap (T1-A2): the station-candidate set is under-specified — "station points in the ward bounding box" bounds the STATIONS but not the search: a PIN near the ward edge may be nearest a station OUTSIDE the box (Red Line bounding stations; Brown Line Kimball terminus side). The census sums to 5,133 regardless, but the nearest-station assignment is wrong for edge PINs unless the candidate set extends beyond the box by a stated margin.

### S4-C. ACCEPTANCE FALSIFIABILITY — PASS WITH T1-A3 HARDENING
- Probe stability, 5,133/5,133 valued-or-reasoned, determinism, chunk-log — two-sided and mechanical in intent. Pass in substance.
- Harden (T1-A3): "valued or reasoned" needs the reason taxonomy (NO-GEOCODE / OUTSIDE-CANDIDATE-SET / TIED-DISTANCE with tie rule); determinism needs the NQ operational form (distance computed in a stated CRS to stated precision, sort keys pinned).

### S4-D. RISK & DEFECT COVERAGE — ADEQUATE, ONE GAP (T1-A4)
- Ledger items 1–3 are the genuine three (straight-line vs walk; stations-vs-entrances switch defect; pre-2009 vintage OPEN). Real coverage.
- Gap: the Brown Line separation column needs its tie/absence rule — a PIN equidistant to a Brown and a Red station, or a ward corner served only by non-Brown lines, must carry a stated rule (both values + TIED flag; Brown column = EMPTY-NO-BROWN-WITHIN-X with the threshold stated), else the "separately" column is uncountable at the edges.

### S4-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT
- Cap 80 for a two-layer download + one 5,133-row distance computation is plausible with headroom — the smallest workload of the four (no text-mining, no dedup, no cross-check). No amendment.

### S4-F. SCOPE DISCIPLINE — PASS WITH T1-A1
- 2/2 frozen inputs pinned by path + full sha (both MATCH). Non-goals correctly defer bus routes, ridership, narrative. No N4-scope leak provided the coordinate source is added as a frozen input (T1-A1 offers the two options: geocoder-with-rule or N4-gated-centroids). Cross-charge: T1 corridor-tagging is not even needed (distance table is per-PIN with bands, corridor use deferred to later) — no axis-grain conflict.

### S4 AMENDMENTS
**T1-A1 (BLOCKING — §FROZEN INPUTS append coordinate source + §ANALYSIS item 3; PIN coordinate rule).** Exact text to change: `2. attribution/analysis/n2-corridor/n2-corridor-axis.csv sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79` Why: neither frozen input carries PIN coordinates (stage8 has no lat/lon/x/y/geom columns, measured) — the 5,133 distance values cannot be computed from the frozen set; the seat improvises geocoding or an N4 join. Replacement: same item 2 unchanged, then append: `3. PIN COORDINATE SOURCE (orchestrator picks one before dispatch; the seat computes from that source ONLY): OPTION A — the N4 gated parcel layer (parcel centroid in the stated CRS = PIN location; parcels with no N4 match carry NO-GEOCODE with reason); OPTION B — a named geocoder (endpoint + vintage declared in the probe) applied to stage8 addresses attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv sha256 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b (5,133 distinct pin10, 0 blanks measured), with the NOT-FOUND rule (unmatched address → NO-GEOCODE with the match rate reported, never dropped).` AND item 3 `t1-pin-station-distance.csv: all 5,133 axis PINs → nearest rail station (meters, straight-line)` → `t1-pin-station-distance.csv: all 5,133 axis PINs → nearest rail station (meters, straight-line in the stated projected CRS, PIN location per the frozen coordinate source, precision 0.1m)`

**T1-A2 (§ANALYSIS item 2; candidate-set margin).** Exact text to change: `2. t1-rail-lines.geojson + t1-stations.geojson: ward-intersecting lines labeled (Brown Line explicitly), station points in the ward bounding box.` Why: edge PINs' nearest stations may lie outside the box. Replacement: `2. t1-rail-lines.geojson + t1-stations.geojson: ward-intersecting lines labeled (Brown Line explicitly), station points in the ward bounding box EXPANDED by a 2,000m buffer (candidate set = all stations within the buffered box; the buffer distance and the outside-box station count are reported) — no edge PIN is ever assigned a farther in-box station when a nearer out-of-box station exists.`

**T1-A3 (§ACCEPTANCE hardening; reason taxonomy + determinism).** Exact text to change: `- [ ] Distance census: 5,133/5,133 PINs valued or reasoned. FALSIFIER: any silent PIN.` Why: "reasoned" is unenumerated; CRS/precision unnamed. Replacement: `- [ ] Distance census: 5,133/5,133 PINs valued (meters, 0.1m, stated CRS) or carrying a stated reason (NO-GEOCODE / OUTSIDE-CANDIDATE-SET / TIED-DISTANCE with the tie rule). FALSIFIER: any silent PIN or any reason outside the taxonomy. Determinism: the distance CSV is byte-identical across two re-runs (sort key = pin10; tool + CRS transform version recorded). FALSIFIER: sha drift.`

**T1-A4 (§DEFECT LEDGER append 4).** Exact text to change: `3. Current-system vintage: pre-2009 Brown Line expansion state NOT captured (named OPEN with historical source).` Why: the Brown-separate column's edge cases are unstated. Replacement: same item 3 unchanged, then append: `4. Brown-column edge rule: a PIN equidistant to Brown and non-Brown stations carries both station ids + the TIED flag (Brown distance still valued); a PIN with no Brown station inside the candidate set carries EMPTY-NO-BROWN-IN-SET (threshold = the 2,000m buffer) — the Brown column is never left blank without the reason flag.`

## HEADER VERDICTS
- S1 (N4 parcel geometry): **SOUND-WITH-AMENDMENTS** (6 amendments: N4-A1…N4-A6)
- S2 (Z1 zoning): **SOUND-WITH-AMENDMENTS** (6 amendments: Z1-A1…Z1-A6)
- S3 (B1 building footprints): **SOUND-WITH-AMENDMENTS** (5 amendments: B1-A1…B1-A5)
- S4 (T1 transit geometry): **SOUND-WITH-AMENDMENTS** (4 amendments: T1-A1…T1-A4)

## WHAT IS SOUND (no change needed)
- N4: probe-first with byte-stability + PIN-joinability gate; two-branch dedup shape; 5-item defect ledger naming the real five.
- Z1: REUSE-FIRST against e7 (no double-extract); per-row completeness labels never inferred; cite-and-count grain (no polygon re-capture); PD majority-area containment.
- B1: N4 dependency guard shaped as STOP-not-partial; assessor area as cross-check-not-truth (bidirectional deltas); as-published height/year rule.
- T1: straight-line-in-every-header discipline; stations-vs-entrances pinned-in-probe; bounding-box capture; Brown Line named in objective and sources.

## LANE / METERING (per brief)
- Lane/billing: cmd lane → api.commandcode.ai → GOAT plan. Not OpenRouter, not Nous, not Xiaomi.
- Session ledger: `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/c745210c-9947-4525-bf30-56fc7b0992ff.jsonl` (live session at verdict write; contains this verdict-TJ work). Measured `usage.costUsd` records summed at verdict-writing time (read-only local passes, sha checks, censuses — no fetches); interpreter `~/miniconda/bin/python` per the estate profile (system `python3` lacks numpy — not used).
- Meter turns: T1 turns=23/120 (measured assistant turns in the live session at verdict completion; peak below cap; no silent breach).
- Measured judge cost: $0.027888496 across 32 costUsd records at last pre-close read (measured from the live ledger, never estimated; verdict-file writes add ≤2 further records — figure re-stated exact in the orchestrator's gate re-read).

## INDEPENDENCE STATEMENT
- verdict-TA.md / verdict-TE.md NOT read (not among permitted reads; independence absolute). Convention precedent read-only: verdict-NQ.md (sha16 bbd0ab9b0b104cbd, cited from brief) and close-N2-corridor.md (sha16 f4a8e95973c171f7, cited from brief). No verdict-RV* / verdict-RVJ file read. No subject charge edited; amendments above are the gate input, never a patch.

JUDGE-COMPLETE
