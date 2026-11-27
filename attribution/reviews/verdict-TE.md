# VERDICT — Seat T-E (ENGINEER body, team review of N4/Z1/B1/T1 — pairwise, SECOND)

Review ordering: S1→S2→S3→S4, each charge's review completed before the next.
Pairwise: the ONLY sibling file read is `attribution/reviews/verdict-TA.md`. No
verdict-RV*/verdict-RVJ file read. The two named precedents were available
read-only; this seat did not need them — every claim below was checked against the
charges and the data, not against precedent prose. No charge edited. No deletions.
Writes: this verdict file + scratch scripts outside the repo
(`/tmp/commandcode-1000/.../scratchpad/`). Zero network fetches.

## LANE / BILLING (verbatim per brief)
cmd lane → api.commandcode.ai → GOAT plan. Not OpenRouter, not Nous, not Xiaomi.
Model id: not stated in this seat's brief; not asserted rather than guessed.
Meter: `T1 turns≈20/150` at verdict authoring.

## SUBJECT PINS (full sha256, verified in sequence — S1 FIRST ACTION)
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

## HEADER VERDICTS (this seat)
- S1 (N4 parcel geometry): **UNSOUND** — concur with TA. The declared dedup method
  is measured-false at disk; the primary objective's premise is false; acceptance
  anchors are circular or one-directional. Not executable to a true answer.
- S2 (Z1 zoning): **SOUND-WITH-AMENDMENTS** — concur; Z1-A1/Z1-A2 blocking; my
  TE-Z1-1..3 make the reuse filter and citations mechanical.
- S3 (B1 footprints): **SOUND-WITH-AMENDMENTS** — concur; B1-A1/B1-A2 blocking; my
  TE-B1-1 pins the "latest year" definition (measured: the two readings give
  different censuses).
- S4 (T1 transit): **SOUND-WITH-AMENDMENTS** — concur; T1-A1/T1-A2 blocking; my
  TE-T1-1 corrects a pinned count (10, not 11 UNKNOWN-address pins).

---

# S1 — CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1 (TA verdict: UNSOUND, 7 amendments)

## TEAM-RESPONSE to verdict-TA.md

- **TA S1-A FAIL-1 (N4-A1 reuse-first; "lacks" premise false): AGREE.** Measured
  myself: `raw/stage-8/P1-parcels-2021-ward.geojson` sha
  `ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74` MATCH, 5,230
  features / 5,137 distinct pin10; parent sha `ee9c1a74…463dd5` MATCH, 16,923
  features. P1 covers **all 5,133 axis pins (0 missing)** — measured. S8-census
  l.22 carries the full provenance verbatim (`77tz-riq7.geojson`,
  `$select=pin10,pinu,parceltype,the_geom`, `within_box(the_geom,41.97,-87.67,41.92,-87.63)`,
  `$limit=20000`, 7,281,356 bytes). The premise "the physical-land-parcel count the
  estate lacks" is false on disk.
- **TA S1-A FAIL-2 (genre ladder, no host/dataset): AGREE.** Charge l.22–27 names a
  category; the FETCH LAW binds to named hosts; sibling charges name hosts. The
  77tz-riq7 pin is already proven on disk — the amendment costs nothing.
- **TA S1-B1 (dedup method falsified: N4-A2): AGREE — reproduced exactly.** My
  WKB-identity grouping on the ward layer: **33 identical-geometry groups spanning
  74 distinct pin10s, 0 same-pin groups** (false collapse = 41 parcels); example
  groups reproduce TA's (`1428114079/080` type 1/5 not in my first-3 sample but the
  `1428119037/038/040/041` quad does); **49 pin10s with >1 distinct geometry, 142
  polygons, max 24 parts on `1420999001`**. The declared method both manufactures
  false inter-PIN merges and misses the only true intra-PIN class. Blocking, as TA
  holds.
- **TA S1-B2 (mis-framed question; address grain): AGREE — reproduced exactly.**
  Address file 18,187 rows / 5,133 pin10; **4,082 single-unit / 1,051 multi-unit /
  max 654 units on `1428207004`** — all four figures exact. e13 (sha
  `84c6c79b…16d662` MATCH, 83,588 rows): multiland=true on **27 pins** measured
  per-pin-latest (TA's exact figure); 2026-snapshot tieback = 28 keys, 57 pins in
  multi-pin keys, **reduction 29 → physical ≈ 5,104** (TA's band 25–29; its ≈5,108
  estimate is conservative by ~4). The count is derivable without geometry.
- **TA S1-B3 (no CRS/area; B1/V2 hard-gate): AGREE.** `grep -ci area` on the N4
  charge = **0**; V2 l.18 gate is verbatim "N4 parcel-geometry layer GATED (parcel
  areas)". Area trap reproduced on a P1 feature: **EPSG:3435 = 7,396.82 vs
  EPSG:6454 = 687.19 (ratio 10.764)** — 6454 is metres in this pyproj build, so
  N4-A6's EPSG:6454/area_m2 requirement is executable as written.
- **TA S1-B4 (intersect topology rule): AGREE, with one measured refinement.**
  Parent intersect M4 = **5,234 / 5,139 pin10** (exact); ward-layer rep-point = 5,230/5,137
  (exact). My centroid-within on the ward layer = **5,229**, i.e. centroid and
  rep-point differ by one feature at disk (S8 l.49 recorded equality at its
  parent-clip; on the ward extract they diverge). This strengthens, not weakens,
  the "declare one rule" finding — see TE-N4-2.
- **TA S1-B5 (grain of "once"): AGREE** (142 polygons / 49 multi-part pins
  measured).
- **TA S1-C (circular metadata anchor; one-directional census): AGREE — reproduced
  exactly.** axis − geom = **∅** (all 5,133 matched — the one-directional census
  can never fail); geom − addr = exactly **the 4 aggregate pins TA names**
  (1420999001, 1421999001, 1428999001, 1429999001); malformed pin14 = **17**.
  Bidirectionality is the only informative form.
- **TA S1-F leak 1 (5,144 = partition sum): AGREE — reproduced.** Sum of
  `stage8_distinct_pin10_n` = **5,144** exactly; straddler multiplicities from P1
  `ward_precinct`: `1420999001` in **7** precincts, `1421999001` in **2** — TA's
  figures exact.
- **TA S1-F leak 2 (M1 base vs M2 join target): AGREE — reproduced.** Both zips on
  disk, field `ward_preci` in both (TA's amendment field name verified); 21/21
  ward-44 precincts each; **IoU 44004 = 0.073, 44008 = 0.08; 98 parcels / 83
  distinct pin10 reassigned (44004→44008 ×37, 44008→44004 ×61 — effectively
  swapped)**, all exact.
- **TA S1-E (cap plausible; size hazard): AGREE, with one size correction.** The
  7.28 MB figure is the **within_box bbox parent** (16,923 features, 7,281,356 B);
  the ward extract is **2,986,128 B**. The size-anchor amendment (TE-N4-4) fixes
  the wording so the probe has exact anchors.
- **TA amendments N4-A1..A7: all executable as patched** — shas, hosts, field
  names, CRS, and within_box call in the replacement text all verified at disk.
  One patch-completeness gap: N4-A2's replacement keys the dedup on
  `e13 tieback_key_pin` and says "e13 frozen input added, see item 5", but no
  amendment text actually adds e13 to FROZEN INPUTS. TE-N4-1 supplies the line.

## My per-subject verdict: **UNSOUND** (concur; repairable by N4-A1..A7 + TE-N4-1..4)

## EXECUTABILITY WALK (my angle — steps a seat would have to guess)
Frozen inputs: all four shas MATCH (measured first action batch). Schemas measured:
M4 = 1 MultiPolygon; t13 universe cols
`ward_precinct, in_stage2_current, stage8_distinct_pin10_n, crosswalk_legacy_full_text,
crosswalk_rows, crosswalk_weight_sum, demolition_permits_n` (NO pin-level column);
axis cols `pin10,class,street,address` (5,133 rows; header preceded by 1 comment
line — a reader must skiprows=1 or the first "column" is the caveat text);
address file cols `pin,pin10,tax_year,property_address,property_city,property_state,property_zip`
(PIN14 column is named `pin`); P1 cols
`pin10,pinu,parceltype,pin14,pid,ward_precinct,geometry`.
Guess-steps as written: (1) which "topology cleanup" precedes identical-geometry
dedup (undefined operation); (2) intersect vs rep-point vs centroid (measured:
three different counts); (3) PIN10 vs PIN14 grain at every join; (4) precinct base
M1 vs M2 plus the dead else-branch; (5) area units (none declared); (6) the
chunk-log path (unnamed). Staged dir `attribution/captures/parcel-geometry-v1/`
absent on disk — clean.

## S1 AMENDMENTS (mine; patch-ready, extend TA's set)

**TE-N4-1 (extends N4-A2 — add the FROZEN INPUTS line the replacement depends on).**
Change: §FROZEN INPUTS, after item 4, add:
`5. attribution/captures/e13-reschar-ward-universe.csv sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662 (83,588 rows; join key: column pin is PIN14, pin10 = first 10 chars; measured columns include year, card, class, tieback_key_pin, pin_is_multiland, char_bldg_sf).`
Why: N4-A2's replacement dedup keys on e13 `tieback_key_pin` and asserts "e13
frozen input added" — but no amendment text adds it. Without the pin, the seat
improvises the merge-class source (the exact improvisation the estate bans).

**TE-N4-2 (extends N4-A3/N4-A6 — make the topology rule self-falsifying).**
Change: append to N4-A6's replacement, after "(topology rule: representative
interior point within M4; ...)":
`(measured: on the ward extract, centroid-within M4 = 5,229 features vs
representative-point 5,230 — the two rules differ by one feature at disk; the
pinned 5,230/5,137 counts assume the representative-interior-point rule, and a
centroid substitution is a FALSIFIER, not an optimization.)`
Why: measured divergence; prevents a silent rule swap that still "passes" a loose
census.

**TE-N4-3 (§ANALYSIS item 4 — strike the dead else-branch).**
Change: in item 4, delete `else the t13-precinct-universe denominators as the
label set` and replace with `if M2-2025 is not resolvable, this deliverable is
NOT-DONE-DEPENDENCY, reported, never relabeled from the t13 denominators.`
Why: M2 IS on disk (sha `32eb5cfd…e820628fd` MATCH, field `ward_preci`
verified) — the else branch is dead weight whose only effect is licensing a
non-spatial relabeled table under a spatial deliverable's name.

**TE-N4-4 (extends N4-A1 — exact size anchors for the probe's before-bulk clause).**
Change: append to N4-A1's replacement: `size anchors measured at staging: the
within_box bbox query returns 16,923 features / 7,281,356 bytes (the P1 parent);
the ward extract is 5,230 polygons / 2,986,128 bytes — a bulk fetch an order of
magnitude above these is the forbidden full-county file.`
Why: "declare byte size before bulk" needs numbers to declare against; TA's S1-E
cited 7.28 MB as the ward-clipped route — measured, that is the bbox parent
figure. (Precision note only; no disagreement with the finding.)

---

# S2 — CHARGE-ATTR-Z1-ZONING-v1 (TA verdict: SOUND-WITH-AMENDMENTS, 5)

## TEAM-RESPONSE to verdict-TA.md

- **TA S2-A FAIL-1 (e7 cannot be ward-filtered): AGREE — reproduced exactly.** e7
  sha `ef9e9788…759af0` MATCH (measured; the charge pins it by reference only,
  l.36–37 — the leak TA flags is real). Columns measured:
  `recordNumber,title,introductionDate,fileYear,status,controllingBody,filingSponsor`
  — no ward/address/PIN/action. `controllingBody` is a single value ("Committee on
  Zoning, Landmarks and Building Standards") — citywide pull confirmed.
- **TA S2-A FAIL-2 (fileYear 2010–2026 only; PRIMARY names no dataset): AGREE —
  reproduced.** fileYear min–max **2010–2026, 0 rows before 2010**.
- **TA S2-B1 (action column unimplementable): AGREE — reproduced.** Titles with any
  zone-code text: **3**; titles mentioning Planned Development: **1**; no ordinance
  column (recordNumber `Or…` only). Upzone/downzone needs the ordinance text.
- **TA S2-B2/B3/B4 (spatial rule, denominator, date parsing): AGREE.** introductionDate
  is ISO-with-offset (measured sample `2026-11-17T16:00:00+00:00`); deliverable 2
  declares no spatial rule while deliverable 4 declares majority-area.
- **TA S2-C/D/E/F: AGREE** in full, including the e7 inline-sha fix (Z1-A1) and the
  2010–2026-bounded timeline declaration.
- **DISSENT (narrow, one evidence figure): TA's "572 are Misc. Transmittal" does
  not reproduce.** Measured: 0 titles contain "transmittal" (case-insensitive);
  `status` ∈ {3-Council Introduction 658, 4-In Committee 338, 90-Final 37,
  5-Council Consideration 2}. TA's "940 address-like titles" vs my 929 is regex
  variance; the 572 has no column I can find it in. The finding (citywide docket,
  no ward field, 2010–2026) is unaffected — but the record should carry the
  measured distribution, not an unreproducible figure. See TE-Z1-2.

## My per-subject verdict: **SOUND-WITH-AMENDMENTS** (concur; Z1-A1/Z1-A2 blocking + TE-Z1-1..3)

## EXECUTABILITY WALK
Frozen inputs: M4 and axis shas MATCH; address file MATCH; e7 by-reference
(measured MATCH here). Staged dir `attribution/captures/zoning-v1/` absent — clean.
Guess-steps as written: (1) the ward-44 filter on e7 — "record the overlap" has no
mechanical definition (TA's Z1-A1 fixes the route; TE-Z1-1 makes the recipe
reproducible); (2) which title tokens constitute the event class (TE-Z1-2 gives
measured anchors); (3) the citation field — acceptance demands "ordinance number
or journal reference" and e7 carries neither (TE-Z1-3); (4) year basis
(introduction vs final action — finalActionDate not in the CSV); (5) zoning
polygon host (unpinned; Z1-A1/A5 cover the fetch side).

## S2 AMENDMENTS (mine)

**TE-Z1-1 (operationalizes Z1-A1's ward filter — makes the overlap reproducible).**
Change: append to Z1-A1's REUSE-FIRST replacement:
`The match is mechanical: extract "<number> <direction> <street>" from title,
normalize case/direction, match against normalized property_address in
parcel-addresses-stage8.csv; the matched recordNumber set is the ward-44 candidate
set and the unmatched rate is reported. Measured parse yield: 929/1,035 titles
carry an address-like string; the parse regex is pinned in the probe and its yield
is a close figure.`
Why: "check it for ward-44 zoning events" without a recipe is a per-seat
invention; with it, two seats produce the same candidate set and the falsifier
becomes mechanical.

**TE-Z1-2 (extends Z1-A2 — measured anchors for the event-class parse).**
Change: append to Z1-A2's replacement:
`Measured parse anchors at staging: 884/1,035 titles contain "Zoning
Reclassification", 1 contains "Planned Development", 3 contain any zone-code text,
0 rows carry an ordinance number (recordNumber is the only citation field); a
parse materially off these counts is a FALSIFIER. Title distribution note: the
docket's rows are stage-coded in status (658/338/37/2 across 3-Council
Introduction / 4-In Committee / 90-Final / 5-Council Consideration) — no
"Misc. Transmittal" class exists in this file.`
Why: replaces an unreproducible evidence figure (TA's "572 Misc. Transmittal")
with the measured distribution and turns the classification into a checkable parse.

**TE-Z1-3 (§ACCEPTANCE rezoning-record line — citation field as it exists).**
Change: `every row carries a citation (ordinance number or journal reference)` →
`every row carries a citation — for e7-sourced rows the e7 recordNumber (the only
citation field that file carries; measured: no ordinance column), for
Council-journal rows the journal reference or ordinance number`.
Why: as written the acceptance fails every e7 row for a field the source never had.

---

# S3 — CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1 (TA verdict: SOUND-WITH-AMENDMENTS, 5)

## TEAM-RESPONSE to verdict-TA.md

- **TA S3-A FAIL-1 (N4 dependency must cover item 3's join): AGREE.** Charge l.37–46
  measured: item 3 declares "centroid-in-parcel" and the DEPENDENCY GUARD binds
  item 4 only. A seat can start items 1–3 and stall at the join. Blocking.
- **TA S3-A FAIL-2 (genre ladder; OpenBuildings fallback): AGREE.** Ladder l.19–22
  names no host/dataset/size.
- **TA S3-B1 (universe mismatch): AGREE — reproduced exactly.** e13 = 83,588 rows /
  2,925 distinct pin10 / 2,916 pins with char_bldg_sf; axis ∩ e13 = 2,925;
  **UNCOVERED = 2,208** (43.0% of 5,133). One evidence caveat: TA's class
  attribution of the 2,208 (299 ×1,038, 315 ×217, EX ×206, 391 ×114, NO-R5 ×112,
  517 ×109) is NOT derivable from B1's named frozen inputs — those pins have no
  e13 rows, and the axis carries corridor classes, not assessor classes. I could
  not reproduce it and TA names no source file. The 2,925/2,208 split itself is
  exact. See TE-B1-2.
- **TA S3-B2 (per-card summation): AGREE — reproduced exactly, under one
  definition.** Per-PIN-latest-year: **206** pins with >1 card, **200** with
  differing per-card char_bldg_sf, and `14201080110000` (pin14) latest cards =
  **3,619 + 960** sq ft — all exact. Under a global-max-year (2026) reading the
  counts are 198/194 and the example pin has no 2026 row. The charge says
  "latest-year cards" with no definition; TA's figures silently assume the per-PIN
  rule. TE-B1-1 pins it.
- **TA S3-B3/B4 (CRS/tolerance; built-area numerator; N4 area_m2): AGREE** — same
  area-trap measurements as S1 apply; EPSG:6454-metres verified in this pyproj.
- **TA S3-C/D/E/F: AGREE** — including the item-4/F cross-charge gap (N4 emits no
  area_m2 as written; measured `grep -ci area` N4 = 0).

## My per-subject verdict: **SOUND-WITH-AMENDMENTS** (concur; B1-A1/B1-A2 blocking + TE-B1-1..2)

## EXECUTABILITY WALK
Frozen inputs: M4/axis/e13 shas MATCH. e13 schema measured: `pin` is PIN14;
`pin10` must be derived as the first 10 chars; `card` and `char_bldg_sf` are
float-strings ("2.0", "960.0"); `year` too ("2024.0") — a numeric reader must
coerce. Staged dir `attribution/captures/building-footprints-v1/` absent — clean.
Guess-steps as written: (1) the coordinate/join route for item 3 (needs N4; guard
covers item 4 only); (2) "latest-year" definition (measured: two readings, two
censuses — TE-B1-1); (3) the residential universe boundary (TA's B1-A2 fixes it);
(4) comparison unit and tolerance (TA's B1-A4 fixes both); (5) footprint source
host/size (unpinned).

## S3 AMENDMENTS (mine)

**TE-B1-1 (extends B1-A3 — define "latest year"; the two readings differ at disk).**
Change: append to B1-A3's replacement:
`"latest year" = each PIN's own latest tax year (per-PIN max of the e13 year
column), NOT the global max year — measured: global-2026 yields 198 multi-card
pins / 194 with differing per-card values, per-PIN-latest yields 206/200; the
pinned cross-check counts assume the per-PIN rule. Parsing: pin is PIN14 (pin10 =
first 10 chars); year, card, char_bldg_sf are float-strings and must be coerced
before grouping.`
Why: without the rule the delta census is not reproducible — the two definitions
give different censuses, and TA's cited example pin (14201080110000) does not even
exist in the global-max-year reading.

**TE-B1-2 (B1-A2 census line — do not embed unverifiable class figures).**
Change: in B1-A2's census replacement, the 2,208 pins are declared
`OUT-OF-UNIVERSE (counted, not "unmatched")` — keep, and append:
`(the per-class breakdown of the 2,208 is NOT derivable from this charge's frozen
inputs — no e13 rows exist for them and the axis carries corridor classes, not
assessor classes; any class attribution must name and pin its source file or be
omitted from the record.)`
Why: TA's class enumeration (299 ×1,038 etc.) cites no file this charge freezes;
a falsifier anchored on an unsourceable figure is decorative. The 2,925/2,208
split (sums to 5,133) is measured and sufficient.

---

# S4 — CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1 (TA verdict: SOUND-WITH-AMENDMENTS, 4)

## TEAM-RESPONSE to verdict-TA.md

- **TA S4-A FAIL-1 (no PIN coordinates in any frozen input; P1 is the route): AGREE
  — reproduced.** Axis cols measured `pin10,class,street,address` — no coordinates;
  **P1 covers 5,133/5,133 axis pins (0 missing)**. (TA's geocache figures — 4,031
  entries / ~1,119 axis addresses — I did not verify; immaterial, since the P1
  route supersedes geocoding entirely.)
- **TA S4-A FAIL-2 (line identity has no source): AGREE — reproduced exactly.**
  T2-rail-stations.json sha `f7786ee7…106babe` MATCH: **9 nodes**, tags carry
  `railway=station, station=subway, network=CTA` and **no route/line field on any
  node**; `tables/w44_transit_points.csv` sha `9232082a…de0af3` MATCH, 442 rows,
  **lines_served blank on all 442**. Paulina absence confirmed at
  `deliverables/S7c-census.md` l.114 verbatim. "Brown Line" is a roster decision.
- **TA S4-A FAIL-3 (bbox is the wrong search set): AGREE — all distances exact.**
  From the ward polygon (EPSG:6454): Addison/Belmont/Southport/Wellington inside
  (0 m); **Diversey 7 m, Sheridan 132 m, Fullerton 828 m, Wilson 1,148 m,
  Lawrence 1,656 m** — every figure TA cites.
- **TA S4-B (walk bands 400/800/1600 m at 80 m/min = 5/10/20 min): AGREE** —
  arithmetic checks (1600/80 = 20).
- **DISSENT (narrow, one count): TA's "11 axis addresses are literally UNKNOWN" —
  measured 10.** `address` is exactly "UNKNOWN" on **10** rows (no empties, no case
  variants). TA's T1-A1 replacement and T1-A4 ledger item 4 both embed "11"; a
  pinned wrong count inside a falsifier is a false anchor. TE-T1-1 corrects it.
- **TA S4-C/D/E/F: AGREE** — the 5,133/5,133 "valued or reasoned" line is indeed
  the strongest acceptance shape of the four charges; station-conservation and the
  radius rule (T1-A3) close the remaining holes; T2/transit-points REUSE shas in
  T1-A2 verified here.

## My per-subject verdict: **SOUND-WITH-AMENDMENTS** (concur; T1-A1/T1-A2 blocking + TE-T1-1..2)

## EXECUTABILITY WALK
Frozen inputs: M4/axis shas MATCH. Staged dir `attribution/captures/transit-v1/`
absent — clean. Guess-steps as written: (1) the PIN coordinate source (the single
blocking guess — T1-A1 fixes it to P1, verified to cover all 5,133); (2) the CRS
for "meters" (T1-A1 mandates EPSG:6454 — verified present in this pyproj and used
for my own distance measurements); (3) the station→line roster (nothing on disk
carries it — T1-A2 fixes); (4) the search-set geometry (bbox vs radius — T1-A3
fixes, with Diversey the concrete falsification case); (5) UNKNOWN-address
handling (T1-A1 flags them; count corrected by TE-T1-1).

## S4 AMENDMENTS (mine)

**TE-T1-1 (T1-A1 replacement + T1-A4 ledger item 4 — correct the pinned count).**
Change: in both places, `the 11 UNKNOWN-address pins` → `the 10 UNKNOWN-address
pins (measured: address is literally "UNKNOWN" on 10/5,133 axis rows; no empty or
case-variant values)`.
Why: the count is pinned inside a falsifier; a wrong pinned count makes the
falsifier either permanently triggering or silently ignorable. Measured 10.

**TE-T1-2 (extends T1-A3 — measured distance anchors for the station-conservation
check).**
Change: append to T1-A3's added acceptance line:
`measured outside-ward station distances from the existing T2 payload (EPSG:6454,
ward polygon to station point): Diversey 7 m, Sheridan 132 m, Fullerton 828 m,
Wilson 1,148 m, Lawrence 1,656 m; Addison/Belmont/Southport/Wellington inside
(0 m). The radius set must surface Diversey; a station set that drops it fails
conservation.`
Why: the edge-effect rule gets a pre-measured mechanical anchor from artifacts
already on disk — the probe can be checked against arithmetic that exists today.

---

# CROSS-CHARGE ENGINEER SYNTHESIS

1. **Reuse artifacts are real and sha-clean**: P1 ward/parent, e7, T2 json,
   w44_transit_points.csv — all measured MATCH against TA's pins. Three of the
   four charges' "missing" inputs already exist on disk; only footprints are
   genuinely absent.
2. **All four staged dirs are absent on disk** (parcel-geometry-v1, zoning-v1,
   building-footprints-v1, transit-v1 — measured) — no collisions.
3. **Schema traps every seat will hit**: axis CSV has a leading comment line
   (skiprows=1 or the parse breaks); the address file's PIN14 column is named
   `pin`; e13's numeric columns are float-strings; M1/M2 both key on `ward_preci`.
   The amended charges should carry these as schema lines, not discovery work.
4. **TA evidence quality**: of ~40 load-bearing figures I re-measured, all
   reproduced exactly except three: the e7 "572 Misc. Transmittal" (no such class
   exists in the file), the axis "11 UNKNOWN" (measured 10), and the S3 uncovered-
   pin class breakdown (not derivable from the charge's frozen inputs). Two are
   corrected by my amendments; all three leave TA's findings standing.
5. **Sequencing**: concur with TA — N4 must be repaired and re-staged before B1
   items 3/4 and V2; Z1 and T1 are dispatchable after their blocking amendments.

# METERING

- Turns: `T1 turns≈20/150` at verdict authoring (read-only disk passes, sha
  verifications, geopandas/pandas measurements in `~/miniconda/bin/python`,
  batched shells; no network fetches).
- Cost: measured from this seat's persisted cmd session ledger
  `~/.commandcode/projects/home-greenknight-ward44-model/034f31ce-158b-4182-8a77-0a249afb690c.jsonl`,
  summing every `message.usage.costUsd` record (no estimates): **18 records, sum
  $0.060040320** at last read before this verdict write (the write adds ≤1 record;
  re-readable by the orchestrator's gate re-run).
- Containment: `git status` — the only file authored by this seat is
  `attribution/reviews/verdict-TE.md`; the one modified tracked file
  (`charges/_dispatch/prompt-TJ.md`) was modified before this session began and
  was not touched by this seat. No deletions. No commit. No charge, dispatch,
  manifest, capture, or log artifact modified.

JUDGE-COMPLETE
