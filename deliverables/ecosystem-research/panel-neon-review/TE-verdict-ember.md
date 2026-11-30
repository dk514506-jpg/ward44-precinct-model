# PANEL-NEON — SEAT TE (ENGINEER) VERDICT
Lane: `openrouter/meta/muse-ember` via opencode. Read-only review; nothing edited except this verdict file.
Subjects: `deliverables/ecosystem-research/ADDENDUM-D2-SUBLATED-SPEC.md` (D2) · `deliverables/ecosystem-research/ARCHITECTURE-PUBLIC-LEDGER-v1.md` (ARCH) · `charges/CHARGE-PRODUCTION-MAP-RUN-v1.md` (CHARGE).

## 1. VERDICT
- ADDENDUM-D2-SUBLATED-SPEC.md: **SOUND-WITH-AMENDMENTS**
- ARCHITECTURE-PUBLIC-LEDGER-v1.md: **SOUND-WITH-AMENDMENTS**
- CHARGE-PRODUCTION-MAP-RUN-v1.md: **SOUND-WITH-AMENDMENTS**
- Set overall: **SOUND-WITH-AMENDMENTS** (buildable; pins clean; four executability gaps and one type/join trap must be closed before dispatch).

## 2. SCORES (0–5)
- ADDENDUM-D2-SUBLATED-SPEC.md: **4** — counts I recounted all verify; docked 1 for unimplementable `issue_year` field name, undated `2010–2026` span wording, and the P2 `Candidate 3/4` hues that 4A data can never invoke.
- ARCHITECTURE-PUBLIC-LEDGER-v1.md: **4** — token/layer/ETL contract is executable; docked 1 for missing PMTiles toolchain pin, ambiguous `addr`/`e5 yearly rollup` derivations, and a size ceiling that cannot be falsified from the stated contract.
- CHARGE-PRODUCTION-MAP-RUN-v1.md: **4** — phases, falsifiers, and pins are executable; docked 1 for the same year-span/field wording, a Biggs window with a dead top class, and two unused pins (`signals`, `factions`) with no consumption rule.

## 3. KERNEL (strengths — preserve)
1. **Pins are real.** All 22 `git hash-object` checks MATCH (see §4 table). No pin is stale.
2. **Headline counts verify from disk.** Parcels 5,230 · UNKNOWN 2,736 (52.3%) · class_bucket 8 cats sum 5,230 · footprint blank/`~2015` 3,785/1,445 · viol>0 123 · permits 18,336 with category counts 3,786/975/653/9,851 · precinct lists 21 · swing +7.97…+39.05 all-positive · Biggs 53.18–66.44 · 4A 18 rows Zaccor 10/Sherratt 8 · transit 118 (4 rail + 114 bus) · m203–m208 all >50%.
3. **Token invariant holds as tested.** Independent WCAG recomputation: ink/canvas 17.08, ink/panel 15.79, ink/paper 18.12, activeText/activeFill 17.08, unofficialInk/Fill 4.86 (all ≥4.5); 2.2/0.35 = 6.29 ≥ 5.0; `(chrome∪status)∩(ramps∪lenses)` = ∅; `#c62828`/`#d62728` absent from proposed sets.
4. **Join web is closed.** `n4` GeoJSON (5,230 MultiPolygons, unique `poly_id`) ↔ `parcel-master.csv` (5,230 rows, unique `poly_id`) join on `poly_id`; M1/M2 zips each contain 1,291 citywide precincts with Ward 44 = 21 precincts (1–21).
5. **Public/internal boundary is well-formed** (`site/` vs `maps/site/`); PII surface is named (`contact_*_name`).

## 4. PIN VERIFICATION (own pass — `git hash-object <path>`, raw output)
Count: **22 MATCH / 22** (loop over CHARGE §2 pins; `MISMATCH` would print `charge=… disk=…`; none did).
```
MATCH 9df907cdf9e794be409d6fc759cd83f91cdee8c7  tables/w44_precinct_master.csv
MATCH 8d0c5871ad0c80c49ec7dfb29cdd5eef0925f26f  tables/w44_schoolboard_4a_precincts.csv
MATCH f038b391b2e81f8a375dae030c976085a43d9054  tables/swing_bch_to_surcharge.csv
MATCH b83641c0d0603756626e90e14b1d6fd7acde90e0  tables/w44_acs_precincts.csv
MATCH 2b0ac459cdbcfd5bf659283f8fd29e134ee3b620  tables/w44_signals_precincts.csv
MATCH 84a8264fa7044fb1de1ce83118052e43d39c626e  tables/w44_factions.csv
MATCH 493914c94870092307a7f229104d76c457d98b0e  tables/w44_transit_points.csv
MATCH bfdbf21847e0ff1058d393e1795d7466459512b4  verified/stage-1/M1-precincts-2023-2024.zip
MATCH f0816394a5fa2d9109cc43c59a5e286ca63ff51d  verified/stage-1/M2-precincts-2025.zip
MATCH f191e4bbf4a539521d0a0a426e350b6e502cceb9  verified/stage-1/M4-ward44-boundary.geojson
MATCH ef9b02c535b6780b585738565b29ce6f6858df1a  map-fabric/parcel-master.csv
MATCH f5e2cac41cf3f735958f86691b4eac8642e2e3c9  map-fabric/streets-v1/streets.geojson
MATCH 96750cff5567b08bca4dd14284cc1e810aa30234  map-fabric/pin10-collision-register.csv
MATCH b9eee6aa5f531f6ba7367f94ebd31e9f50f2a49d  map-fabric/unit-count-census.csv
MATCH c97dd9a811029f1c6715fdbf7556666b0ef1a1e2  map-fabric/unknown-by-band-source.csv
MATCH b1faae9311d2868759dd2b2628e33488aa27cc02  attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson
MATCH 86fda83d60a307972245a023e76590c799e99c0b  attribution/captures/e5-permits-ward44.csv
MATCH 6a12da2517d9ce1aaf53e0e9c5cbcb30a5dced16  raw/stage-8/P6-parks-2016-ward.geojson
MATCH c1c1680c051fc95214307bbb7a45ad0b2b1a1fb6  maps/render_map.py
MATCH e75a8626dd6e3b93af08d466f36803f682a78fcc  deliverables/ecosystem-research/ADDENDUM-D-RATIFIED.md
MATCH 348528763d716fd249cc05d1f157eee5a9e17796  deliverables/ecosystem-research/ADDENDUM-D2-SUBLATED-SPEC.md
MATCH 89401ab6c457aadd05a1146003fff6dece3c4987  deliverables/ecosystem-research/ARCHITECTURE-PUBLIC-LEDGER-v1.md
```
Also verified: `w44_signals_precincts.csv` pin is NOT consumed by any ETL input string in D2/ARCH (`grep signals` hits only the word "signals" in D2 prose and the CHARGE pin line); `w44_factions.csv` IS consumed (ARCH §5.1 `precincts.geojson` inputs). See W7.

## 5. OWN-PASS FINDINGS (numbered; severity; fix)

### Non-findings (my recounts agree with the documents)
- Parcel census: `rows 5230`; `unit_band {'UNKNOWN':2736,'single family':1070,'three-flat':749,'duplex':613,'4-6':62}` (2736/5230=52.3%, zero in 7-12/13-30/31-50/51+); `class_bucket` 8 cats `{'flat_2_6':1488,'single_family':1049,'condominium':1044,'commercial_mixed':719,'multifamily_7plus':400,'institutional_exempt':244,'special_unclear':172,'vacant_special':114}` sum 5,230; `footprint_vintage {'':3785,'syp8-uezg ~2015; height column ABSENT':1445}`; `viol_count_2020p>0` = 123. Command: `~/miniconda/bin/python -c` with `csv.DictReader` on `map-fabric/parcel-master.csv`.
- E5 category totals: 18,336 rows; `permit_type` counts renovation 3,786 / new-construction 975 / demolition 653 / express+easy 5,456+4,395=9,851 — agree with D2 §3 file-totals. `work_type` blank on 12,880 rows → mapping MUST use `permit_type`, as TA A5 states.
- Precinct ranges: runoff 33.65–64.31 (13/21 >50); BCH 34.83–64.69 (13/21); Harris 82.71–93.98; Biggs 53.18–66.44; Dominguez 19.62–33.75; m203 65.55–83.5, m204 55.02–76.24, m205 52.02–65.39, m206 81.59–92.65, m207 68.53–84.19, m208 73.0–85.34 (all 21/21 >50); swing min 7.97 (44008), max 39.05 (44004), all >0; flags recut Y={44004,44008}, 44008 reg 736 < ballots 1220, flag_2024ge Y={44006,44014,44020,44021} (recomputed from `w44_precinct_master.csv`, 21 rows, 92 cols). 4A: 18 rows, Zaccor 10 / Sherratt 8, 44004 gap 0.4335, absent {44003,44009,44012}. Transit: 442 rows, `in_ward True` = 118 (rail 4: Addison/Belmont/Southport/Wellington; bus 114). Collisions 49; census 3; band-source 7; viol-join 539; viol-unmatched 101. M1/M2: 1,291 citywide each, Ward 44 = 21. All match D2/ARCH/CHARGE statements.

### W1 [MAJOR] `issue_year` field does not exist; 2001/2010–2026 wording unimplementable as written
**Evidence.** E5 header (46 cols) has `issue_date` and `application_start_date`, **no `issue_year`** (checked `'issue_year' in r[0]` → False). `issue_date` year range **2006–2026** (2006:307, 2007:348, 2008:917, 2009:998; 2010–2026 = 15,766 rows pre-coordinate filter; 2010–2026 with non-blank lat/lon = 15,690, blank lat/lon = 76 each). `application_start_date` min `2001-07-30` is the likely origin of "2001". D2 §3/ARCH §1/§5.1/CHARGE §1 say "2010–2026" (and ARCH §1 parenthetical "2001–2026") without stating the field or the 15,766/15,690 split.
**Fix.** Adopt TA A2/A5 verbatim but add the coordinate-split count: field `substr(issue_date,1,4)`, 15,766 pre-filter → 15,690 with coords; also pin the `permit_type`→lens mapping incl. `other` = SIGNS 1,945 + ELEVATOR 630 + SCAFFOLDING 364 + REINSTATE 132 = 3,071 file-total (2010–26+coords: 1,813+571+304+121=2,809). Note: with-coords 2010–26 per-category (EXPRESS 4,383 / EASY 3,775 / RENOV 3,340 / NEW 899 / DEMO 484) is what `permits-2010-2026.geojson` will actually contain — CHARGE falsifier 4's "per-category totals match an independent pass" must specify which population (file-total vs filtered+coords) or Phase 2 will false-FAIL.

### W2 [MAJOR] PMTiles toolchain unpinned — Phase 0 cannot execute as written
**Evidence.** `pmtiles` Python package: not installed (`find_spec('pmtiles')` → None); `pmtiles` CLI: not on PATH (`which pmtiles` empty); `npm ls -g pmtiles` → empty. Node v24.18.0 / npm 11.16.0 exist, but no pinned PMTiles writer (npm version or Python version + flags) is named in CHARGE §3/ARCH §5.1. `~/miniconda/bin/python` HAS geopandas/shapely/matplotlib/PIL (so plates are fine) but charter's "byte-identical re-run" for `site/tiles/*.pmtiles` is undefined without PMTiles version/flags.
**Fix.** In CHARGE §3 Phase 0 + ARCH §5.1, pin: writer = `pmtiles` NPM package version X **or** `tippecanoe` version Y with flags (`--drop-densities`, `--no-tile-compression` etc.), and extend falsifier 4 to hash `site/tiles/*` as well as `site/data/*`. Without this, Phase 0's "two consecutive runs byte-identical" gate covers only `site/data/`, and PMTiles output is unverifiable.

### W3 [MAJOR] `ward_precinct` type trap on the parcel join (`n4` int vs `parcel-master` string)
**Evidence.** `n4-parcels-ward44.geojson` properties `ward_precinct` are **ints** (Counter over 5,230 features: `{44016:540, …}`; `type(...)` = int on all 5,230) and cover all 21 precincts. `parcel-master.csv` `ward_precinct` is a **string** (`'44021'` sample). A naive `str == int` join yields **0 matches**; the working join is `poly_id` (unique 5,230 both sides) or an explicit `int→str` cast on `ward_precinct`. Neither D2 §3 Mode 2/ARCH §5.1 states the join key type coercion. Also n4 coordinates are full float precision (~14–16 decimals), so "6dp coordinates" in ARCH §5.1 requires an explicit rounding step in `build_ecosystem_data.py` (currently implied only).
**Fix.** Pin join key = `poly_id` (string, exact) in ARCH §5.1 PMTiles row + note `ward_precinct` is int in GeoJSON / string in CSV — cast once at ETL boundary. State 6dp rounding as an ETL step (float round, not string format) so "byte-identical" is well-defined.

### W4 [MINOR] `addr` property + `e5 yearly rollup` are under-derived
**Evidence.** ARCH §5.1 `permits-2010-2026.geojson` "compact properties (`id`, `y`, `c`, `cost`, `addr`, `wp`)": E5 has **no `addr` column** — closest are `street_number`/`street_direction`/`street_name` (and `work_description`). `e5 yearly rollup` into `precincts.geojson` (ARCH §5.1) has no derivation (point-in-polygon against M1/M2? signals `permit_count_total` = 1,303 vs E5 ward total 18,336 — inconsistent by 14×, so signals is NOT the source of the rollup). A builder must improvise `addr` construction and the rollup rule.
**Fix.** Define `addr = f"{street_number} {street_direction} {street_name}"` (trim, drop blanks); define rollup = point-in-polygon count by `issue_date` year onto `ward_precinct` (M2 geometry) OR drop rollup from v1 `precincts.geojson` and rely on the standalone permits layer. Add PII note: `permit_` (permit number, 18,336 unique `id` values verified) and `pin_list` are fine to emit; `contact_*_name` (18,260 non-blank `contact_1_name`) MUST be dropped — already stated, keep.

### W5 [MINOR] P2 Candidate 3/4 palettes are dead data for 4A (and legacy plateau)
**Evidence.** 4A leaders are only Zaccor/Sherratt (Counter 10/8, Alvarez wins 0 of 18); `gap_pp` max is **12.0658**, so tier `≥20 pp` is empty and tiers split **<5:4, 5–10:10, 10–20:4, ≥20:0**. D2 §2.4 P2 ships 4 candidate hues, but only 2 are reachable; the `≥20pp` tier and Candidate 3 (Olive-Sage, presumably Alvarez) / 4 (Plum) rows never render for 4A. The legacy-2019 multi-candidate pluralities (D2 P2 cites `legacy_2019_*`) do have >2 leaders, but their on-disk form is many `*_pct` columns (mayor: 12 candidates incl. Lightfoot; ald: Tunney/Baidas/Shydlowski), not a single `leader`/`gap_pp` pair — the P2 shape (one leader + one margin) does not fit without a derivation rule.
**Fix.** Keep 4 hues in tokens (harmless), but label C3/C4 + top tier as "reserved — unreached in v1 4A/legacy derivation" in ARCH §3.1/ContestSpec comments; define legacy-2019 derivation (max-share winner + winner-minus-runnerup as `gap_pp`) or move legacy to v1.1. Not a blocker.

### W6 [MINOR] Size ceilings are asserted, not derived (can't falsify)
**Evidence.** Parcel rings total **39,848 vertices** across 5,230 MultiPolygons (counted from `n4` GeoJSON). Compressed PMTiles `<= 3.0 MB` for parcels and `<= 1.0 MB` for streets is plausible but depends on quantize/compression the contract never states (ties to W2). Permits: 15,690 points with compact props at ~120 B/feat ≈ 1.9 MB — inside the 2.5 MB ceiling only if coords are rounded and `work_description` is dropped (unstated).
**Fix.** Either downgrade ceilings to "targets; measure on first build" or pin quantize (6dp) + compression + property whitelist so Phase 2 can honestly FAIL a breach. No change to the 12 MB deploy ceiling (auditable).

### W7 [MINOR] `w44_signals_precincts.csv` pinned but never consumed
**Evidence** (see §4 note). CHARGE §2 pin #5 exists, matches, but no D2/ARCH sentence consumes signals (D2 prose uses "signals"; ARCH §5.1 inputs list master+4A+swing+acs+factions, not signals). Its `permit_count_total` sum is 1,303, inconsistent with E5 ward total 18,336.
**Fix.** Either wire signals into the ETL input list with its role stated, or remove the pin from CHARGE §2 (21 pins) with provenance note. Keep pin if the rollup in W4 is defined via signals — but then reconcile 1,303 vs 18,336 explicitly.

### WOBS (observations, no fix required)
- `turnout_*` correctly derived, not stored: master has **zero** `turnout` columns; must be `ballots/reg` in ETL (TA W5 confirmed; my count agrees). `flag_2026_ballots_gt_registered` Y only on 44008 (reg 736/ballots 1220).
- Harris 21/21 >50% but range 82.71–93.98 is entirely in the top 2 P3 stops; Biggs 53.18–66.44 spans P3 stops 2–5. Both ranges verify.
- `du -sh attribution/captures/` = **444 MB** vs "427 MB" prose in ARCH/CHARGE (stale size string; harmless, TA already flagged).
- `plate-combined.png` verified at `map-fabric/exports/plates/plate-combined.png`, 3600×2400 RGBA — matches print-geometry claim; `f5c_…png` at `maps/f5c_swing_surcharge_minus_bch.png`, 1333×1076.
- E13/E14 building-era: `char_yrblt`/`yearbuilt` do exist unjoined (e13 83,588 rows, e14 1,553 rows) — D2 §5 v1.1 deferral is honest.
- `#d62728` in `maps/render_map.py` lines 99/114 = CTA rail squares (TA confirmed; my grep agrees — 2 hits).

## 6. PAIRWISE (TA-verdict-spark.md — CONCUR / DISSENT / EXTEND)

| TA finding | TE position | Evidence (at-disk or recomputed) |
|---|---|---|
| W1' [MINOR] D2 P2 cites `schoolboard_4a` as column; real source is `w44_schoolboard_4a_precincts.csv` with `leader`/`gap_pp` | **CONCUR** | 4A header confirmed (`ward_precinct,…,leader,…,gap_pp,…`); my 18-row recount matches. A1 accepted. Note: file has 4 `#` comment lines; ETL must skip them (naive `DictReader` key error — I hit it; worth a line in the ETL contract). |
| W2 [MAJOR] all three docs misstate e5 span as 2001/2010–2026; no `issue_year`; filter unimplementable | **CONCUR** | My recount: `issue_date` 2006–2026, pre-2010 2,570, 2010–26 15,766; no `issue_year`; `application_start_date` min 2001-07-30. A2/A5 correct direction; I **EXTEND** with the 15,690 coordinate-filtered count and `other`=3,071 mapping (W1 above). |
| W3 [MAJOR] CHARGE Biggs plate `[50%,70%]` window vs D2 P3 example breaks | **CONCUR** | Biggs 53.18–66.44 verified. A3 (window [53%,67%], breaks [55,60,65]) adopted. I add: 70% top break is dead on any 5-stop ramp for a 66.44-max column — dropping it is right. |
| W4 [MAJOR] white/orthogonality wording stronger than tested | **CONCUR** | My token recomputation: chromatic overlap ∅; white `#ffffff` lives only in chrome/surfaces. A4 (scope to chromatic + keyline rule) is the correct scoping. Verbatim adoption recommended. |
| W5 [MINOR] `turnout_*` derived; `ContestSpec` lacks derivation field | **CONCUR** | Master has 0 `turnout` columns; `flag_2026_ballots_gt_registered` Y only on 44008. A5 derivation rule accepted. |
| W6 [MINOR] numeric drift: opacity 0.82 vs 0.85; transit 118 derivation; plate path | **CONCUR** | Transit 118 (4 rail named + 114 bus) independently verified; plate path only at `map-fabric/exports/plates/`; opacity drift real in text. A6 accepted. I **EXTEND**: `lower(in_ward)=='true'` string-match must be pinned (values are `'True'`/`'False'` strings in CSV — boolean cast on read would FAIL open). |
| W7 [MINOR] `†` collision (recut vs anomaly co-fire on 44008) | **CONCUR** | 44008 has recut=Y and anomaly=Y (flag cols both Y on same row). Builder-discretion note accepted; suggest `†`/`‡` at implementation. |
| Kernel §§1–5 (AA pairs, disjoint sets, 22/22 pins, epistemics, boundary) | **CONCUR** | All figures recomputed independently and match (17.08/15.79/18.12/17.08/4.86; overlap ∅; 22/22 MATCH). |

**No figure corrections from TE.** Where TA and I both recomputed a count, the numbers agree exactly (see §5 "Non-findings").

### TA misses TE found (EXTEND — overturning/omissions)
- **E1 (extends TA W2, same fix):** After-coordinate-filter cardinality. TA states 15,766 pre-filter; I add **15,690 with coords** (76 blank lat/lon) and per-category with-coords counts — this is the number `permits-2010-2026.geojson` will hold, and CHARGE falsifier 4 must name its population.
- **E2 (new):** PMTiles writer unpinned (W2). TA's kernel praises "22/22 pins re-hashed clean" but does not test tool availability against the build contract; the charge's determinism gate is unimplementable without a pinned writer. Severity MAJOR (Phase 0 blocker in practice, not in prose).
- **E3 (new):** `ward_precinct` int/str join trap (W3). Silent 0-match bug if a seat joins parcels on `ward_precinct` without coercion; only diligence on joining by `poly_id` saves it. Severity MAJOR.
- **E4 (new):** `addr` undefined + `e5 yearly rollup` underived (W4); signals pin unused (W7); dead P2 hues/tiers (W5). Each forces builder improvisation, violating the charge's own "without improvising" bar — collectively MINOR-MAJOR.

## 7. HONESTY CHECK
**Read (full):** the three subject documents (D2 125 lines, ARCH 311 lines, CHARGE 166 lines) + `TA-verdict-spark.md` (74 lines) + `SEAT-TE-PROMPT.md` (26 lines). **Sampled/computed (not eyeballed):** `git hash-object` over all 22 pins (raw output quoted §4); `map-fabric/parcel-master.csv` full census; `e5-permits-ward44.csv` full header + distributions; `tables/w44_precinct_master.csv` (21×92), `tables/swing_bch_to_surcharge.csv`, `tables/w44_acs_precincts.csv`, `tables/w44_signals_precincts.csv`, `tables/w44_factions.csv`, `tables/w44_transit_points.csv`, `tables/w44_schoolboard_4a_precincts.csv` (skipping 4 `#` comment lines); collision/census/band-source/viol-join/viol-unmatched row counts; `n4-parcels-ward44.geojson` feature/vertex census; `streets.geojson`/`P6-parks`/`M4` feature counts; M1/M2 zip listings + Ward-44 shapefile reads via GeoPandas; `maps/render_map.py` red-grep; exhibit PNG dimensions via PIL; `du -sh` captures size; PMTiles toolchain probe (`find_spec`, `which`, `npm ls -g`).
**Inferred, not read:** actual renderable GeoJSON output bytes, PMTiles writer bytes, headless-browser behavior, MapLibre paint execution, WCAG beyond the five asserted pairs (I recomputed those five with the standard relative-luminance formula). I did not open shapefile `.dbf` internals beyond GeoPandas count/column reads, and did not run `validate_tokens.py` / `build_ecosystem_data.py` (correctly absent — staged, not built; verified by `ls`).
**Commands run (all in `/home/greenknight/ward44-model`, read-only; no git writes, no edits, no fetches):**
- `git hash-object` loop over all 22 CHARGE §2 pins → 22 MATCH, quoted in §4.
- `~/miniconda/bin/python -c` parcel census → `rows 5230; unit_band {'UNKNOWN':2736,…}; class_bucket 8 cats sum 5230; footprint_vintage {'':3785,…:1445}; viol>0 123`.
- `~/miniconda/bin/python -c` e5 census → `rows 18336; permit_type 3786/975/653/5456/4395/…; issue_date 2006–2026; pre-2010 2570, 2010–26 15766, with-coords 15690; no issue_year; app-start min 2001-07-30; id unique 18336`.
- `~/miniconda/bin/python -c` tables census → precinct lists 21; master 92 cols, no `turnout`; flags recut {44004,44008}, 44008 736<1220; ranges as in §5; 4A 18 rows Zaccor 10/Sherratt 8, 44004 gap 0.4335; transit 442 rows, in_ward True 118 (rail Addison/Belmont/Southport/Wellington + bus 114).
- `~/miniconda/bin/python` geojson/zip census → n4 5,230 MultiPolygon unique `poly_id`, int `ward_precinct`, 39,848 ring vertices; streets 767 MultiLineString; parks 9; M4 1; M1/M2 1,291 citywide / 21 Ward 44 each.
- `~/miniconda/bin/python` token recompute → 17.08 / 15.79 / 18.12 / 17.08 / 4.86; 6.29; chromatic overlap ∅.
- `ls`/`grep`/`du` probes → `site/ tokens/ scripts/ deliverables/production-run/` absent (correctly staged); captures 444 MB; `table/w44_signals` unmatched by any ETL input string; exhibit PNGs 3600×2400 and 1333×1076.
