# Verdict TA4 — architect-first review of CHARGE-MAP-WARD-FABRIC-v1

Lane/billing (verbatim): opencode lane via OpenRouter, model meta/muse-ember (live-resolved). Not commandcode/GOAT, not Nous, not Xiaomi local CLI.

## Gate A — FIRST ACTION (pins verified before any verdict)

| Item | Expected | Measured | Result |
|---|---|---|---|
| `map-fabric/CHARGE-MAP-FABRIC-QA-PANEL-v1.md` sha256 `bdcad391…eb657f` | panel mandate | `bdcad391aa8574682408e13ec2768a4f8c5fd037cf586391ad284f6388eb657f` | MATCH |
| `map-fabric/CHARGE-MAP-WARD-FABRIC-v1.md` sha256 `238724b5e50f376685fdc2489298bb9ae524c5191549b12d2cd9e755afb1a602` | subject pin 238724b5e50f3766 | `238724b5e50f376685fdc2489298bb9ae524c5191549b12d2cd9e755afb1a602` | MATCH |

Gate A: PASS. Review proceeded.

## §R — Re-measurement of §EXISTING BASE inventory claims (2026-11-29; all measured on disk this session)

| Claim (charge §EXISTING BASE) | Re-measured | Verdict |
|---|---|---|
| 1. n4 `n4-parcels-ward44.geojson`: 5,230 physical parcels, MultiPolygon, pin10/pin14/pid/precinct/area | 5,230 features, 5,230 MultiPolygon, props `poly_id/pin10/pinu/parceltype/pin14/pid/ward_precinct/n_parts/area_m2` | CONFIRMED (geom type + props as stated) |
| 2. b1 `b1-footprints-ward44.geojson`: 6,917 footprints (area_m2, height_m, stories, year_built, cent_pin10, join_status) | 6,917 features, props `area_m2/height_m/stories/year_built/cent_pin10/join_status` (+`area_ft2/bldg_id/bldg_statu/height_note/no_stories/shape_area`) | CONFIRMED |
| 3. `tables/w44_parcels_stage8.csv` 5,230 rows: pin14/pin10, ward_precinct, parceltype, property_class/r6_class, assessed_value, unit_count, lot_area_m2, value_per_m2 | 5,230 data rows + header (5,231 lines); 12 cols exactly as listed (+`pin_lot_area_m2` extra) | CONFIRMED (presence); grain caveat S1-2 below (5,230 rows ≠ 5,230 distinct pins) |
| 4. `e15-ordinance-violations-ward44.csv` 8,714 rows, geocoded, dated, codes+descriptions+dispositions+fines | 8,713 data rows (8,714 lines incl. header); 21 cols: `id docket_number nov_number address street_number street_direction street_name street_type ward issuing_department hearing_date case_disposition imposed_fine admin_costs last_modified_date violation_date violation_code violation_description respondents latitude longitude` (+source `location` in close doc) | CONFIRMED ±1 (off-by-one: see S1-1) |
| 5. assessor PIN↔address dir | `parcel-addresses-stage8.csv` 18,187 rows, cols `pin pin10 tax_year property_address property_city property_state property_zip`; 5,133 distinct pin10 | CONFIRMED (exists; join potential measured in M1) |
| 6. `crs-deeds-*` corridor subsets | `crs-deeds-corridor-baseline-v1/deeds-parcels-corridor-baseline.csv` 324 rows; `crs-deeds-wrecking-v1/deeds-parcels-wave1.csv` 841 rows | CONFIRMED (small corridor subsets; value overlay is subset by construction) |
| 7. `tables/w44_institutions.csv` schools/chambers/ward office | 42 rows, cols `org category status url boundary_description_verbatim mapped_precincts mapping_method mapping_note` | CONFIRMED (existence) but S5-1: not address/pin-keyed; school-parcel rule ungrounded on disk |

Material facts the base inventory does NOT state (all measured; carried into M1):
- F1 `pin10` is NOT unique in stage8/n4: 5,230 rows collapse to 5,137 distinct pin10 (49 multi-polygon PINs; 93 excess n4 features; aggregate `1420999001` has 24 parts). "1 row per physical parcel (5,230), pin10 unique" (charge Acceptance) is self-contradictory at the pin10 grain — see S1-2.
- F2 r6/unit_count are near-orthogonal: `unit_count` is 0.0 on 4,029/5,230 (77%); 157 rows have blank r6+unit (all `property_class='NO-R5'`). Single-family classes 211/206/212/295/315/391 + 278/210 all have `unit_count='0.0'` on every row measured — so the charge's "R6 × unit_count" dual-signal design has no second signal for the majority of parcels, and there is ZERO class-vs-count disagreement on those classes by construction (the collision the mandate asks about cannot fire one way; it fires only inside 299 — see S1-3).
- F3 e15 carries NO pin10 (columns verified — no pin field at all). Address+lat/lon only. Naive exact address match against assessor addresses joins 4,634/8,713 (53%); 3 e15 rows have no lat/lon. Only 539/8,713 rows (6.2%) satisfy `violation_date >= 2020-01-01`, and of those 304 are "Non-Suit", 95 "Default", 92 "Liable" — disposition semantics dominate the overlay meaning (see S2-1).
- F4 Both geojsons carry NO CRS member (`crs` key absent; N4 close declares geographic CRS with reproject-to-EPSG:6454 discipline; coordinates are WGS84 lon/lat, e.g. n4 `[-87.6489, 41.9401]`, b1 `[-87.6619, 41.9541]`). CRS is convention-only, never embedded — drift is one undocumented re-export away (see S4-2).
- F5 b1 vintage is 2015 (`rowsUpdatedAt` 2015-08-15 per B1 close) vs 2021 n4 geometry vs 2026 PIN universe; `stories='0'` on 3,323/6,917 (48%); `year_built` 0/empty on 2,957 (43%); no height column exists. Footprint-inferred bands rest on ≤52% of footprints having a stories value at all.
- F6 No 781/782 (or 78x) rows exist anywhere in stage8 (`r6_class` inventory 50 distinct values has no 78x). The school-parcel class-limb is currently dead. w44_institutions has no addresses, no PINs, no coords — "institution-matched" school parcels have no on-disk key to match against.
- F7 Assessed value is 0/blank on 395/5,230 stage8 rows (7.6%); deed-value coverage is 324+841 corridor rows — the value overlay is sparse and zero-inflated in ways neither the charge nor its Acceptance criteria acknowledge.

---

## M1 — CHARGE QUALITY: derivation soundness

### S1 BLOCKING — unit-band rules

**S1-1 ADVISORY — off-by-one in the pinned inventory (8,714 vs 8,713).**
Measured: e15 has 8,713 data rows. The charge and the panel charge both say 8,714. Not derivation-breaking (the file is short by none; a prior count likely included the header or a re-export dropped one row), but the MVR "reconciles to source row count" acceptance will false-fail against 8,714. Amendment A6 re-pins the count to 8,713.

**S1-2 BLOCKING — "1 row per physical parcel (5,230), pin10 unique" is unsatisfiable as written.**
Measured: stage8 5,230 rows / 5,137 distinct pin10; n4 5,230 features / 5,137 distinct pin10 (identical pin sets, stage pin10 − n4 pin10 = ∅ both ways); 49 PINs are multi-polygon. Only one of {row-per-polygon, pin10-unique} can hold. If MSD emits 5,230 rows keyed pin10, pins repeat and every pin-grain join (overlays aggregated per PIN, campaign join on pin10/precinct) dual-counts 49 PINs and aggregate `1420999001`. If MSD emits 5,137 pin-grain rows, the Acceptance row-count clause fails. The charge must redefine the master grain and say which count is canonical. Amendment A1.

**S1-3 BLOCKING — Cook County r6→band mapping is unnamed for 44 of 50 classes, and the named classes in the mandate do not support band derivation.**
Measured `r6_class` inventory (50 values, counts): 211(1484) 299(1039) 206(266) 315(243) EX(241) 212(220) 278(215) 295(190) blank(157) 391(128) 210(117) 517(111) 318(99) 597(72) 205(67) 592(67) 208(63) 203(58) 590(49) 241(43) 209(38) 100(37) 591(21) 290(20) 204(18) 529(17) 207(15) 530(15) 390(13) 313(11) 201(10) 522(10) 531(8) 593(8) 397(7) 523(7) 314(6) 527(5) 218(4) 528(4) + remainder. The charge names only "R6-class rules" without class semantics. From the data alone: 211 is the single-family workhorse (1,484, parceltype 1, unit 0); 299 is multi-flat (1,039, parceltype 3 on 1,021 rows, real unit_counts 2–50+); 206/212/208/203/201-class family, 278 (215), 210 (117), 295 (190), 315 (243), 391 (128) are overwhelmingly parceltype-1 with unit_count 0.0 on 100% of rows — they carry NO band-discriminating signal in stage8 beyond class identity, and the charge publishes no semantic table mapping any of them to {single family / duplex / three-flat / 4-6 / 7-12 / 13-30 / 31-50 / 51+}. A builder with only the charge cannot deterministically assign 211 vs 206 vs 212 vs 278 vs 210 (is 278 "two-flat"? 210 "one-flat"? 206 "condo"?). And the band ladder skips 1–3 detail except duplex/three-flat: a 299 parcel with unit_count 15 vs 12 is one band apart but indistinguishable via class alone. The dual-signal rule in the charge ("R6-class rules × unit_count × footprint stories/area") has no stated precedence when signals collide — the mandate's exact worry. On disk, collisions are empirically rare except inside 299 (where class says "multi-flat, generic" and count says the band) — but the charge declares no winner, so each MSD/MVR interpretation differs. Amendment A2 supplies a draft table with explicit precedence (unit_count wins where numeric; class-only mapping for zero-count classes; footprint as third signal only). BLOCKING because without it the 200-parcel MVR re-derivation cannot agree or disagree — there is nothing to check against.

**S1-4 BLOCKING — UNKNOWN honesty is declared but not operationalised; the null space is enormous and unstructured.**
Measured: 157 blank-r6 rows (NO-R5); 241 EX rows (237 parceltype 1!); unit_count 0/blank on 4,186/5,230 (80%); b1 `stories` present on only 3,594 footprints (52%), spread across 2,282 multi-footprint pins (max 16 footprints/pin). A literal reading of the charge forces: single-family-class rows get a class-band (good), but EX (241) + blank (157) + every unit-less 299-subset row must go UNKNOWN or footprint-inferred. That is a floor of ~8% UNKNOWN by class absence and a far larger footprint-inferred share — yet the charge sets no threshold, no per-band-source reporting shape, and MVR "no invented band" has no numeric falsifier. "UNKNOWN count reported" cannot be checked as written. Also unaddressed: stage8's own discriminator inconsistency (`r6_class` ≠ `property_class` on ≥14+ rows, e.g. `210` property_class with `r6_class 295`; `NO-R5` property_class with blank r6). Which field is authoritative for the class limb? Amendment A3.

**S1-5 ADVISORY — `parceltype` dictionary promise is ungrounded.**
Charge defect-ledger 4 says the 1/2/3/5/6 meaning table will be written "from the N4 close doc". The N4 close doc (read) carries no such table — it mentions parceltype only in the provenance query string. Defect 4's provenance is void; someone must write the dictionary from Cook County convention (1=vacant? 2=reservoir? etc.) by measurement, not citation. Amendment A4 (low cost).

### S2 BLOCKING — overlay join integrity

**S2-1 BLOCKING — violations overlay has no specified join method, and the obvious ones fail.**
Measured: e15 has no pin10 (F3). The charge says "overlays joined by pin10" + "per-PIN aggregation … from e15 filter" — for e15 that is unexecutable without a PIN-resolution rule, and the rule IS the derivation:
- Address join via `assessor-parcel-addresses-v1`: exact-match joins 53% (4,634/8,713). Format mismatches (directionals, suffix punctuation, "ST"/"AVE" spellings) are predictable, so 53% is a lower bound — but the charge does not authorise fuzzy matching, normalisation, or address→PIN adjudication, and fuzzy matching is exactly where an architect must demand a stated tie-break + audit trail.
- Spatial join via lat/lon→n4 polygon: 3 rows lack coords; lat/lon vs 2015-era footprints and 2021 n4 geometry vs 2026 PIN universe vintage-mismatch means recent violations can point at re-parcelled ground. Point-in-polygon is implementable and honest, but it is a *different* overlay (violations-at-coordinates, not violations-at-PIN), and the charge's "per-PIN reconciliation" acceptance cannot be satisfied by a spatial join without a stated PIN-attribution rule.
- The date filter halves the problem away: only 539 rows (6.2%) survive `violation_date >= 2020-01-01` — the overlay is mostly zeros. The charge gives no treatment for that (a choropleth of zeros with 104 noise points), and no aggregation rule for when one violation maps to an umbrella parcel (49 multi-polygon PINs). Amendment A5 (two-primary-join with declared fallback + unresolved bucket).

**S2-2 BLOCKING — disposition/fine semantics unspecified; "open-case flag" and "fine total" undefined.**
Measured 2020+ dispositions: Non-Suit 304, Default 95, Liable 92, Continuance 22, Not Liable 11, blank 11, Adj-Performance 4. Charge defect-ledger 5 declares "Default" inference "never treated as settled" — then the Acceptance still demands "open-case flag, fine total per PIN". No rule maps these seven dispositions to open/closed. Naively, "open" ≈ Default = 95 cases; honestly, Continuance (22) is the most open-like and Non-Suit (304, majority) means *not liable at all* — counting Non-Suit fines (fine totals include $0–$5,500 rows; only 191/539 rows have nonzero fines) as violations-per-PIN will draw a "repeat violator" map made mostly of dismissed cases. The derivation needs a per-disposition whitelist table. Falsifier-free as written. Amendment A5.

**S2-3 ADVISORY — value overlay (assessed/deed) has no zero/coverage rule.**
395 zero/blank assessed values; deed overlay covers only corridor subsets (324+841 rows, overlapping? unmeasured — deeds-per-pin file has 324 rows incl. `basis` ambiguity). The charge's "GAP-declared elsewhere" is honest but unquantified: no coverage floor is set, no statement whether assessed_value=0 means exempt (cf. parceltype 6, 3 rows; EX 241 rows) vs missing. A choropleth mixing "no assessment" and "exempt" and "$1" placeholders will mislead. Amendment A7.

### S3 — business/school/streets derivation adequacy

**S3-1 BLOCKING — school-parcel rule is unexecutable on disk (F6).**
Charge 1(c): "school-parcel overlay (class 781/782 or institution-matched)". Zero 78x classes exist in stage8. `w44_institutions.csv` has 42 orgs (LVCC, ELVN, CLVN…) with precinct-level ESTIMATE mappings, no addresses, no PINs, no footprints. There is no school address list on disk at all. The overlay as specified yields the empty set with no GAP line saying why. Amendment A8: either drop to GAP-declared-unmatched, or MVR-verifiable manual list + PIN resolution (small, honest).

**S3-2 BLOCKING — business-parcel rule partially ungrounded + proximity undefined.**
"3xx classes" on disk = exactly 507 rows (315×243, 391×128, 318×99, 390, 313, 397, 314) — note 315 and 391 are ALREADY within the residential unit-band signal set (S1-3 collision: is a 315 parcel business, 4-6 band, or both?). The charge never declares business vs band exclusivity. "chamber/business institution proximity" has no radius, no distance metric, no institution address list (w44_institutions has none), no stated cutoff — un-derivable. Amendment A8.

**S3-3 ADVISORY — S1/S2 streets fallback logic is underspecified where it matters.**
"if S1 geometry coverage of the ward bounding box is incomplete" — no completeness metric (feature density? ward-boundary intersection? street-name population rate?), no bbox stated in the charge (it is MCA's to "record verbatim" — verbatim of what? B1's M4 bbox `41.9544…41.9325, -87.6665…-87.6304` is the natural candidate but is never named). The fallback also changes attribute schemas (Chicago centerlines vs Cook GIS carry different name/type fields; "street name per frontage" population differs). Amendment A9.

### S4 — cartography plan

**S4-1 BLOCKING — "print resolution" + plate list are unenforceable.**
No DPI, no pixel size, no projection, no legend rule, no "combined plate" composition. "4 base layers + 3 overlays rendered" is the full spec — a single unreadable PNG passes it. MVR has no map falsifier beyond existence. Amendment A10.

**S4-2 ADVISORY — CRS discipline is N4-close-deep but charge-silent.**
Both geojsons are CRS-less conventionally-WGS84 (F4); N4 close mandates EPSG:6454 for metrics and forbids ftUS. The charge's "no CRS drift" MVR check cannot be performed without a named target CRS + verification step (bbox sanity vs M4?). If MCA's capture is imported with declared vs assumed CRS confusion (common with ArcGIS Hosted exports), every "nearest-street distance" silently shifts. Amendment A10 names EPSG:6454 as the metric CRS with a bbox gate.

### S5 — role split (60/120/80/60)

Sound in shape; two calibration notes:
- **S5-2 ADVISORY — MVR sampling stratum.** "200-parcel stratified sample" with no strata defined. The natural strata are band_source × r6_class-family × overlay-presence; without them, 200 draws from 5,137 pins will over-sample 211 (29% of rows) and under-sample EX/blank/business. Amendment A11.
- **S5-3 ADVISORY — MSD 120 is generous but MCA 60 hides the real risk.** The capture is a bounded single call; 60 turns for a bounded fetch + provenance is fine, but nothing gates the fallback-loop time (S1 probing + S2 re-probe). Cap calibration in M2.

---

## M2 — TOKEN & COST EFFICIENCY (mechanical forms only)

Every proposal: mechanical form + named quality protection. No exhortation.

1. **Streaming/batched measurement rule (mechanical).**
Form: forbid `json.load()` of the 5.2MB+ b1 / 2.8MB n4 geojsons in any derivation loop; mandate `ijson`-free stdlib streaming via `json.JSONDecoder.raw_decode` chunked reads or line-scan + single `jq`-class pass, and mandate batched `python3 -c` counters (as used in this review) over per-row loops. Quality protection: N4/B1 close-docs pin feature counts; any streaming counter must emit the same census (5,230/6,917) and MVR re-checks equality. Savings: prevents multi-GB memory blowup when footprints-per-pin explode (b1 max 16 footprints/pin). Amendment A12.

2. **Build checkpoint gate at MSD cap 120 (mechanical).**
Form: split MSD 120 into 4 × 30-turn gates with on-disk checkpoints after (1) band rules frozen + class table emitted, (2) parcel-master.csv emitted with UNKNOWN census, (3) overlays joined with coverage %, (4) map plates rendered. Each gate: mandatory `wc -l` + `sum pins` + UNKNOWN-count line appended to run-record before proceeding. Quality protection: MVR checks gate artifacts, not just final; a run that hits turn 90 without gate-2 artifact stops. Amendment A12.

3. **Map-render cost bounding (mechanical).**
Form: cap plates at 5 PNGs (4 base-or-overlay + 1 combined), fixed size contract (e.g. 3000×2400 @ 300dpi) rendered once from cached parcel geometry (tiff-like intermediate), no re-projection per overlay. Quality protection: render from the same parcel-master.csv the MVR verifies — no parallel geometry path. Amendment A10/A12.

4. **Read scoping on e15 (mechanical).**
Form: e15 is only 8.7k rows — full-file reads are fine, but the 2020+ filter must be applied in a single streaming pass with the ward/date predicates pinned (date column `violation_date`, string-compare ISO correct; ward `==44` all-rows-true as captured). Quality protection: MVR reconciliation counts filter-stage rows (8,713 → 539) not just the overlay. Amendment A5.

5. **NO-FETCH boundary enforceability (as written: NOT enforceable).**
The charge says "NO-FETCH … FALSIFIER: any network call outside the approved streets capture", but there is no mechanism: no allowlist log, no sandbox, no proxy gate, no per-seat fetch ledger. A builder that curls a class-dictionary page to resolve 278 vs 210 (tempting, since the charge doesn't publish one — S1-3) violates the falsifier invisibly. Enforceable form: (a) streets capture must write its provenance (dataset id, query, bbox verbatim) as the *first* MCA artifact before any other file touch; (b) MSD/MVR/MNJ briefs must state "network tools disabled"; (c) close must include an opencode-DB access log extract listing all network parts (as this review's metering does for its own session). Amendment A13.

---

## M3 — IMPROVEMENTS

### Unstated risks (8, D1–D8)

- **D1 (umbrellas):** aggregate `1420999001` (24 polygons — lakefront/park? — 382,767 m² lot) and 48 other multi-polygon PINs will produce parcel-master rows that break ward choropleths (one giant "parcel" dominating means). No dissolve/flag rule. Fold into A1.
- **D2 (vintage stack):** 2015 footprints × 2021 parcels × 2026 PIN universe — a parcel with no 2015 footprint may have a 2022 building; MVR should measure "no-footprint rate" as a deliverable. Fold into A3.
- **D3 (non-unique pin10 in campaign join):** the target-sheet model joins "on pin10/precinct" — with 49 dup pins the campaign layer will double-count. A1's grain decision propagates. Fold into A1.
- **D4 (zero-unit semantics):** stage8 unit_count 0.0 vs blank are different missingness (0.0 = "known zero/occupied-single", blank = NO-R5 unknown). The charge treats both as absent; A2's table must not.
- **D5 (assessed-value placeholders):** $1.00 values (measured: lowest nonzero = $1) are placeholders, not valuations. A7.
- **D6 (district-boundary drift):** stage8 ward_precinct on 2022-map precincts vs n4 `ward_precinct` property (int) vs stage8 (string) — type drift across joins (44021 int vs "44021" str). MVR should type-check. Fold into A1.
- **D7 (institution map venue):** `mapped_precincts` is ESTIMATE — institutions cannot anchor business-parcel proximity without addresses. S3-2/A8.
- **D8 (deed basis ambiguity):** deeds file has `basis` col; corridor-baseline vs wrecking-wave1 overlap unmeasured (324 vs 841 rows, possibly overlapping PINs). A7 measures union coverage.

### Cap calibration
MSD 120 / MCA 60 / MVR 80 / MNJ 60. Keep MSD 120 with gate structure (M2-2). MCA 60 → 45 (bounded capture; S1/S2 probe minor) with fallback-time sub-cap 15. MVR 80 is honest for 200-parcel stratified re-derivation + reconciliation. MNJ 60 fine. Amendment A14.

### Missing acceptance items
Covered by Appendix A patch (new falsifiers: band-source coverage, overlay coverage %, unresolved-violation bucket, CRS/bbox gate, gate-checkpoint artifacts).

## Verdict (TA4)

**SOUND-WITH-AMENDMENTS** (blocking set: A1, A2, A5, A8, A10-core). The charge's honesty posture (UNKNOWN legal, GAP-declared, NO-FETCH, falsifiers) is right; its derivational content is not yet executable. None of the blocking items needs new data or fetches; all are definitional. After principal-ratified amendment + re-pin, dispatchable.

---

## Appendix A — patch-ready amendment text (princess of amendments; copy/paste on ratification)

- **A1 (grain + key integrity; BLOCKING).** Replace "keyed pin10 × precinct" + "1 row per physical parcel (5,230), pin10 unique" with: "parcel-master grain = one row per physical polygon (5,230 rows, `parcel_uid` = n4 `poly_id`), carrying `pin10` (5,137 distinct values, 49 repeating) + `ward_precinct` as TEXT canonical; Acceptance row count = 5,230, pin10-distinct = 5,137, both asserted. Multi-polygon PINs flagged `umbrella_flag=1`; campaign-join note: aggregate by `pin10` for pin-grain consumers, by `parcel_uid` for polygon-grain renders."
- **A2 (r6→band table + precedence; BLOCKING).** Add a pinned class table: single-family {211, 210, 206? — no; MSD fills semantics from Cook class dictionary ON DISK measurements where unspecified, declared per class}; mandate: "unit_count numeric & ≥1 ⇒ band by unit_count ladder (1=single, 2=duplex, 3=three-flat, 4–6, 7–12, 13–30, 31–50, ≥51); else class-only map for {211→single, 299→nearest-by-footprints}; footprint stories/area admissible ONLY as band_source='footprint-inferred' and ONLY where class∈{299} or unit_count silent; units-present-beats-class and class-beats-footprint precedence stated verbatim." Table published as `map-fabric/run-record/r6-band-table.md` at gate 1.
- **A3 (UNKNOWN operationalization; BLOCKING-adjacent).** Mandate UNKNOWN census table at gate 2: counts by (band_source × r6_family), footprint-unavailable rate, and the D2 vintage caveat line. `property_class` declared authoritative over `r6_class` where they disagree (r6 measured as the derived grain; disagreement rows listed in run-record).
- **A4 (parceltype dictionary; ADVISORY).** MSD writes the 1/2/3/5/6 dictionary from Cook County convention measured against stage8 cross-tabs, pinned in the gate-1 artifact — NOT cited from N4 (which does not contain it).
- **A5 (violations join + disposition whitelist; BLOCKING).** Replace "overlays joined by pin10" for e15 with: "PIN resolution = (i) exact-normalised-address match via `parcel-addresses-stage8.csv` (normalisation rules pinned, 53% floor measured), (ii) failing that, lat/lon point-in-n4-polygon → pin10 (3 no-coord rows → unresolved), (iii) remainder → `unresolved_violation_bucket` counted as a coverage line. Disposition whitelist: open = {Default, Continuance}; counts reported per disposition; fine total computed on Liable+Default only; Non-Suit/Not-Liable excluded from violation counts with inclusion rate reported."
- **A6 (inventory re-pin; ADVISORY).** e15 inventory corrected to 8,713 data rows; MVR reconciliation baseline pinned to 8,713 → 539 (2020+).
- **A7 (value overlay zeros; ADVISORY).** assessed_value ∈ {0, blank, $1} declared `value_flag` (exempt/placeholder/missing — MSD classifies by parceltype/EX membership); deed coverage reported as union ∪(324+841 corridor rows) with overlap subtracted; GAP line quantified.
- **A8 (school/business; BLOCKING).** School overlay: class-78x limb deleted (∅ on disk) or manual school list + PIN resolution appended at gate 1; institution-proximity limb deleted unless an address list is attached. Business designation: bands and business flags are ORTHOGONAL (a 315 parcel carries both), 3xx set pinned to the 507-row measured inventory, proximity limb deleted or radius-pinned (e.g. 250m to named chamber parcel from the attached array).
- **A9 (streets fallback; ADVISORY).** Completeness =: S1 accepted iff ≥95% of the 5,230 n4 polygons lie within 100m of an S1 centerline segment AND street-name population ≥90% on fronting segments; else S2; bbox pinned verbatim as M4 bbox `41.954451509,−87.666530197,41.932521591,−87.630423643` (B1) unless dispatch writes another; provider + dataset_id + schema-map recorded.
- **A10 (map contract; BLOCKING-core + ADVISORY CRS).** Plates: 5 PNGs @ 300dpi sized 3000×2400px, EPSG:6454 metric CRS, band-color legend pinned, one combined plate with stated layer order (parcels<band → overlays → streets → business/school markers). CRS gate: bbox sanity vs M4 bbox asserted pre-render; negative result = block render.
- **A11 (MVR strata; ADVISORY).** 200-parcel sample stratified: band_source × {299/multi-flat, single-class, EX/blank, 3xx} × overlay-present, minimum 25 per populated stratum, seed pinned.
- **A12 (efficiency gates; ADVISORY).** Streaming rule (read geojson via chunked stdlib decode, counters must reproduce 5,230/6,917), 4×30 MSD gates with `wc -l`/UNKNOWN lines in run-record, render-once-from-parcel-master.
- **A13 (NO-FETCH enforceability; ADVISORY).** MCA provenance-first artifact; MSD/MVR/MNJ "network disabled" line; closes include an opencode-DB network-part extract.
- **A14 (caps; ADVISORY).** MSD 120 (gated), MCA 45 (fallback sub-cap 15), MVR 80, MNJ 60.

## Sx/Ay summary

| ID | Severity | Short title |
|---|---|---|
| S1-1 | AY | e15 8,714→8,713 off-by-one |
| S1-2 | SX | 5,230 rows vs pin10-unique contradiction |
| S1-3 | SX | r6→band semantics missing + no precedence |
| S1-4 | SX | UNKNOWN null-space unoperationalised |
| S1-5 | AY | parceltype dictionary provenance void |
| S2-1 | SX | e15→PIN join unspecified/unexecutable as pinned |
| S2-2 | SX | disposition whitelist missing; open/fine undefined |
| S2-3 | AY | zero/placeholder assessed values |
| S3-1 | SX | school overlay dead rule (no 78x, no addresses) |
| S3-2 | SX | business proximity undefined; band/business collision |
| S3-3 | AY | streets fallback metric/bbox unnamed |
| S4-1 | SX | map "print resolution" unenforceable |
| S4-2 | AY | CRS gate charge-silent (F4) |
| S5-2/3 | AY | MVR strata; MCA calibration |
| D1–D8 | risks | folded into A1/A3/A7/A8 |
| M2-5 | AY | NO-FETCH unenforceable as written |

## Metering (measured from opencode DB)

- Sessions (title SEAT-TA4-or): `ses_ddabe3d68ffesWkqXmpkCmHNhZ` (warmup-probe, prior) + `ses_ddabc438bffeJaSFaL38NFNwoX` (this review).
- usage.costUsd (close-snapshot sum, DB USD): 0.015369227 + 0.012724968 = **$0.028094195** measured; warmup `ses_ddabe74bbffe0NWDbiWNDuqJGP` $0.0008823 excluded as non-seat. This close-snapshot will drift by final-turn deltas; DB-at-fold authoritative.
- Tokens (this review session): in 33,048 / out 12,564.

## Ledger

- `ledger.md` row appended at close (see repo ledger, 2026-11-29 TA4 line).

DONE-TA4
