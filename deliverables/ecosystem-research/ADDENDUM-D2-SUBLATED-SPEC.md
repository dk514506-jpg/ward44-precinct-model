# ADDENDUM-D2 — SUBLATED HOUSE STYLE & CARTOGRAPHIC GRAMMAR SPEC
**STATUS: STAGED AMENDMENT TO ADDENDUM-D-RATIFIED.md — AWAITING PRINCIPAL RATIFICATION.**
Supersedes `deliverables/ecosystem-research/ADDENDUM-D-RATIFIED.md` (Addendum-D v1) upon principal ratification; Addendum-D v1 is retained untouched as provenance.

> **Methodological Lineage:** Grounded in Jacques Bertin's *Semiology of Graphics* (visual-variable orthogonality), Cynthia Brewer's ColorBrewer / OKLCH perceptual-uniformity rules (matching ramp topology to statistical structure), Edward Tufte's macro/micro readings & small-multiples discipline, and New York Times Upshot/Graphics precinct cartography grammar.

---

## 1. Forensic Defect Audit of Addendum-D v1 (General Class + Blast Radius)

Addendum-D v1 established the right aesthetic direction ("The Public Ledger": light editorial surfaces, progressive disclosure, MapLibre + PMTiles + componentry/shadcn, GitHub Pages), but five structural defects break cartographic clarity and data integrity at implementation time:

| # | Defect Class (v1 Location) | Exact Failure Mode | Blast Radius & Observed Disk Evidence |
|---|---|---|---|
| **D1** | **Color-Domain Self-Contradiction** (`ADDENDUM-D-RATIFIED.md` §1, §4, §5) | §1 declares navy `#1f3a5f` `"INTERACTIVE/ACTIVE STATE ONLY — NEVER encodes data"` and immediately assigns `"cream→navy sequential"` to the political choropleth (§1 l. 25, §5 l. 62). | Hovering, selecting, or toggling a precinct collides visually with a top-quintile data polygon; the user cannot tell what the map is *reporting* from what they are *touching*. |
| **D2** | **Triple-Overloaded Signal Red** (`ADDENDUM-D-RATIFIED.md` §1, §2, §5; `maps/render_map.py`; `plate-combined.png`) | `#c62828` is simultaneously assigned to the political winning-margin/emphasis treatment and the `UNOFFICIAL` stamp (v1 line 63 keeps precinct boundaries in ink) — while disk assets also use red for `2020+ violation` outlines (`map-fabric/exports/plates/plate-combined.png) and CTA rail squares (`render_map.py` `#d62728`). | Four orthogonal semantics (electoral lead, boundary weight, provisional status, code violations/transit) collapse onto a single hue, forcing the reader to decode context by guesswork. |
| **D3** | **Brutish Caricature of NYT Election Maps** (`ADDENDUM-D-RATIFIED.md` §5; `maps/f5c_swing_surcharge_minus_bch.png`) | Reduces NYT cartography to "5-class Jenks cream→navy + signal-red emphasis + 2–3 boxed callouts." Jenks breaks on `n = 21` produce non-round, non-comparable cutpoints, and a single sequential ramp cannot represent 50%-crossing splits or multi-candidate pluralities. | Verified on disk: `maps/f5c_swing_surcharge_minus_bch.png` maps strictly positive swings (`+7.97` to `+39.05 pp`) onto a diverging `RdBu` ramp centered around ~24 pp, making `+7.97 pp` (`44008`) look dark blue ("negative") against `+39.05 pp` (`44004`) dark red. |
| **D4** | **Layer-Compositing Blind Spot** (`ADDENDUM-D-RATIFIED.md` §1, §5) | Specifies both a precinct choropleth fill and Okabe-Ito categorical parcel fills without a zoom or opacity compositing grammar. | Stacking two opaque polygon fills produces mud; garish Okabe-Ito primaries (`plate-combined.png`, `p8b_44002_static.png`) overwhelm political tone and street legibility. |
| **D5** | **Unverified Temporal & Era-Band Data Plumbing** (`ADDENDUM-D-RATIFIED.md` §5; `map-fabric/parcel-master.csv`) | Cites `parcel-master.csv` as the source for 2010–2026 renovations/demolitions/new construction and era bands (`pre-war / post-war / recent`), and lists `unit_band` (`UNKNOWN` 2,736 / 5,230 = 52.3%) without checking active categories. | Disk audit proves `parcel-master.csv` has **zero** permit dates and **zero** year-built columns (`footprint_vintage` is blank on 3,785/5,230 rows and static `~2015` on 1,445), and post-defect-2 `unit_band` has zero rows in `7-12/13-30/31-50/51+` (whereas `class_bucket` classifies 4,944/5,230 = 94.5% cleanly). The real temporal change table on disk is `attribution/captures/e5-permits-ward44.csv` (18,336 permits, 2001–2026: 3,786 `RENOVATION/ALTERATION`, 975 `NEW CONSTRUCTION`, 653 `WRECKING/DEMOLITION`), while building age (`char_yrblt`, `yearbuilt`) resides unjoined in `e13-reschar-ward-universe.csv` and `e14-commval-ward-universe.csv`. |

---

## 2. The Channel Partition Contract (Mechanical Invariant)

Every color and visual variable in **The Public Ledger** belongs to exactly one channel. **Zero hex-code overlap is permitted between the chromatic data hues of Channel C ∪ Channel D ramps/lenses and the chromatic accents of Channel A ∪ Channel B** — enforced mechanically at build time by `validate_tokens.py`. Achromatic white (`#ffffff`) is shared by design as hover casing, glyph halo, street fill, and map paper; halo/casing strokes MUST carry a dark inner keyline (`#161614`) wherever they overlay data fills, and street-fill white MUST NOT be read as a data value.

### 2.1 Ground & Basemap Surfaces (Structural Stage)
| Token | Hex | Role |
|---|---|---|
| `surface.canvas` | `#faf8f4` | Editorial page background (warm newsprint cream) |
| `surface.mapPaper` | `#ffffff` | Map canvas ground |
| `surface.panel` | `#f2efe9` | Control rail, dossier drawer, legend footer well |
| `surface.hairline` | `#dedad2` | Card borders, table rules, section dividers |
| `ink.primary` | `#161614` | Headlines, docent prose, active boundaries |
| `ink.secondary` | `#57534e` | Metadata, caveats, secondary axis labels |
| `basemap.water` | `#dce7ee` | Lake Michigan (desaturated so water never reads as blue vote data) |
| `basemap.outOfWard` | `#edeae3` | Surrounding Chicago mask (`82%` opacity over context street grid: Lincoln Park, Uptown, North Center) |
| `basemap.park` | `#dfe6da` | Parks & open space (`raw/stage-8/P6-parks-2016-ward.geojson`) |
| `basemap.streetArterialCasing` | `#cfc9be` | Arterial street casing (`map-fabric/streets-v1/streets.geojson`) |
| `basemap.streetLocal` | `#dad5cc` | Local street lines |

### 2.2 Channel A — Interactive & Focus Chrome (Engagement ONLY — NEVER Data)
| Token | Hex / Rule | Role |
|---|---|---|
| `chrome.activeFill` | `#161614` (text `#faf8f4`) | Active tab, active layer chip, scrubber thumb, active mode pill (NYT Graphics black-ink restraint — zero hue competition with map data) |
| `chrome.focusAccent` | `#2563eb` | Keyboard focus ring, hyperlinks, docent footnotes, click-locked precinct beacon ring (`2.5 px`) |
| `chrome.hoverStroke` | `3.0 px #ffffff` outer + `1.8 px #161614` inner | Map polygon hover highlight (high contrast over every data hue without introducing a competing data color) |
| `chrome.lockedDimOpacity` | `0.45` | Non-selected precinct opacity when a precinct is click-locked |
| `chrome.skeleton` | `#e8e5de` | Tile/panel loading placeholder (`150–200 ms` ease-out crossfade) |

### 2.3 Channel B — Epistemic & Data-Integrity Status (NEVER Electoral Ramps or UI Chrome)
| Status Class | Visual Encoding & Hex | Triggering Data Condition (Disk-Verified) |
|---|---|---|
| `UNOFFICIAL 2026` | **Archival Amber** badge: `#fef3c7` fill, `#9a5b13` ink, `1 px #d97706` border | Every 2026-derived contest (`sbp_2026_*`, `m203–m208`, `turnout_2026`, `schoolboard_4a`, `swing_bch_to_surcharge`) until proclamation PDF (`Proc-2026-11-03.pdf`) is verified. |
| `UNKNOWN` (`unit_band` / missing value) | **45° diagonal hatch `///`**: `#8a857c` stroke on `#e6e3dc` fill | `unit_band == "UNKNOWN"` (`2,736 / 5,230 = 52.3%` in `parcel-master.csv`) or any genuinely missing cell. Outside every chromatic ramp. |
| `OUTSIDE 4A` | Solid warm stone `#ebe8e1` + centered italic `"Outside 4A"` label | Precincts `44003`, `44009`, `44012` in `w44_schoolboard_4a_precincts.csv` (structurally absent by district map, explicitly distinct from `UNKNOWN` and never `0`). |
| `APPROX (2025 recut)` & `DATA ANOMALY` | Dashed inner precinct line (`1.2 px` `4 3` `#57534e`) + superscript `†` (recut) or `‡` (data anomaly) beside precinct ID linked to legend caveats — two distinct glyphs because both conditions co-fire on `44008` | `flag_recut_2025 == Y` (`44004`, `44008`), `flag_44008_reg_ballots_anomaly == Y` (`44008` `reg_2026=736 < ballots_2026=1220`), `flag_2024ge_ballots_gt_registered == Y` (`44006`, `44014`, `44020`, `44021`). |

### 2.4 Channel C — Electoral Data Plane (4-Family Topology-Matched Registry)
Every electoral metric declares its statistical topology; the renderer selects the palette family mechanically. **Jenks natural breaks are banned on `n = 21` political layers** — all thresholds are fixed, round, domain-anchored breaks, paired in the legend with a **21-precinct beeswarm/rug strip** showing the true distribution.

| Family | Statistical Topology | Ward 44 Datasets / Columns | Hex Ramp & Domain-Anchored Breaks |
|---|---|---|---|
| **P1 — Diverging Coalition Split** | Bipolar percentage crossing `50.0%` | `runoff_2023_johnson_pct` (`33.65%–64.31%`, 13/21 > 50%); `bch_2024_yes_pct` (`34.83%–64.69%`, 13/21 > 50%) | Side A (`<50%`, Burnt Umber→Apricot): `#8c3f22` (`<35%`), `#bd6d40` (`35–40%`), `#d9a77e` (`40–45%`), `#ecd1b8` (`45–50%`) · **50.0% Hinge** (`#f4f1ea` hairline) · Side B (`≥50%`, Mist→Deep Teal): `#bfd4d6` (`50–55%`), `#7faab0` (`55–60%`), `#417c86` (`60–65%`), `#1d525c` (`≥65%`) |
| **P2 — Multi-Candidate Plurality (Lead-Margin)** | Categorical leader + continuous margin (`gap_pp`) | `tables/w44_schoolboard_4a_precincts.csv` (18 scored rows; join key `ward_precinct`; leader field `leader`, margin field `gap_pp`; Zaccor 10, Sherratt 8; `44004` margin `0.4335 pp`; precincts `44003/44009/44012` structurally absent = `OUTSIDE 4A`); `legacy_2019_*` (flagged `LEGACY_2019`; leader = max-share winner, `gap_pp` = winner-minus-runner-up, derived per ARCH §3 `leaderHueMap` rules) | **Hue = Leader, Intensity = Margin** across 4 stepped tiers (`<5 pp`, `5–10 pp`, `10–20 pp`, `≥20 pp`): Candidate 1 Slate-Teal (`#cde0de / #8ebbb8 / #4b8e8b / #1f5c5a`); Candidate 2 Terracotta-Ochre (`#edd5bf / #d9a477 / #bd6f3b / #8c441c`); Candidate 3 Olive-Sage (`#d5e1cf / #9ebb94 / #658e5b / #395e32`); Candidate 4 Dusty Plum (`#dfd0df / #b795b7 / #895f8a / #5c375e`) |
| **P3 — Unipolar Consensus / Turnout** | Strictly non-crossing share (`>50%` everywhere or `<50%` everywhere) or turnout rate | `ge_2024_president_harris_pct` (`82.71–93.98%`); `sbp_2026_biggs_pct` (`53.18–66.44%`); `sbp_2026_dominguez_pct` (`19.62–33.75%`); `m203–m208_yes_pct` (all 21/21 > 50%); `turnout_*`; ACS `renter_share_est` / `median_hh_income_est` | **Warm Parchment → Deep Pine-Teal** (monotonic perceptual lightness): `#f4f1ea`, `#cfe0db`, `#8db6ae`, `#4c867e`, `#1f534e` using fixed round breaks (integer multiples of 5) tailored to the column's declared window (e.g., breaks `55/60/65%` on declared window `[53%, 67%]` for Biggs — the data tops out at 66.44%, so no dead top class; `80/85/90/95%` for Harris; legend always prints the explicit window bounds; `domainWindow` bounds themselves are exempt from the roundness rule). |
| **P4 — Directional Swing / Shift** | Inter-election percentage-point delta (`pp`) | `swing_bch_to_surcharge.csv` (`+7.97` to `+39.05 pp` — **strictly positive** across all 21 precincts) | **Strictly one-sided swing** uses Sequential **Warm Parchment → Deep Sienna**: `#f6efe4` (`<15 pp`), `#e7c697` (`15–20 pp`), `#d2904c` (`20–25 pp`), `#a85420` (`25–30 pp`), `#6e2d10` (`≥30 pp`) + optional proportional shift arrowheads. *(Any future two-sided `-pp` to `+pp` swing routes automatically to a `0.0 pp`-hinged P1 diverging ramp.)* |

---

## 3. Context-Lens Compositing Grammar (Channel D — 3 Non-Colliding Modes)

To prevent visual mud when social-scientist layers overlay political choropleths, every context lens declares one of three compositing modes (max **1** context lens active at a time in v1):

### Mode 1 — Micro-Glyph Overlay over Political Choropleth (`z12.0–z14.4`, v1 Default Context Mode)
Political fills stay intact; physical/institutional signals render as **point/outline glyphs with `0.8 px #ffffff` halos**, never competing polygon fills:
- **Temporal Physical Change Lens (v1 Featured Lens, `attribution/captures/e5-permits-ward44.csv`, 18,336 rows; `issue_date` span 2006–2026 — no `issue_year` column exists, the year is derived as `substr(issue_date,1,4)`; v1 lens filters to year ∈ 2010..2026 = 15,766 rows pre-coordinate filter, 15,690 with valid coordinates; 2006–2009 rows excluded by design)**:
  - `WRECKING/DEMOLITION` (653 full-corpus; 484 in-window): Diamond glyph, Deep Burgundy `#7a2039`
  - `NEW CONSTRUCTION` (975 full-corpus; 899 in-window): Circle glyph, Burnished Gold `#c4841d`
  - `RENOVATION/ALTERATION` (3,786 full-corpus; 3,343 in-window): Micro-dot, Cool Graphite `#475569` (`65%` opacity)
  - `EXPRESS / EASY` (9,851 full-corpus; 8,220 in-window): Off by default; opt-in sub-toggle `#94a3b8`
  - *Category normalization*: `permit_type` values normalize via ASCII-hyphen match EXCEPT `PERMIT – EXPRESS PERMIT PROGRAM`, which uses an EN DASH — the ETL must match on the normalized token, not the raw byte string.
  - **Scrubber Grammar**: Year ticks `2010–2026` as fine control with window selector (`Single Year | 3-Year Rolling | Cumulative 2010→Year`). *Honest Data Boundary:* pre-war/post-war/recent era bands appear as historical reference framing in the docent/scrubber header in v1; parcel-level `char_yrblt` / `yearbuilt` era polygons arrive in **v1.1** after the `e13`/`e14` ETL join.
- **Ordinance Violations Lens (v1.1, `parcel-master.csv` `viol_count_2020p > 0`, n=123 parcels)**:
  - Hollow proportional Crimson rings (`#b91c1c`, `1.6 px` stroke, white halo) + click-through to `violations-join-detail-2020p.csv` (539 rows) and explicit disclosure of `violations-unmatched-2020p.csv` (101 unmatched rows).

### Mode 2 — Semantic-Zoom "X-Ray" Parcel Reveal (`z >= 14.5` or explicit "Parcel Fabric" toggle)
- Political precinct fill crossfades (`200 ms`) from `opacity: 0.82` → `0.16` atmospheric wash while precinct boundary stays crisp at `2.2 px #161614`.
- Parcel polygons (`n4-parcels-ward44.geojson` joined to `parcel-master.csv`, 5,230 rows) fade in (`0.0 → 0.88`) using a **desaturated archival architectural palette** (replacing raw Okabe-Ito primaries):
  - `single_family` (1,049): Soft Slate-Sage `#8fa89b`
  - `flat_2_6` (1,488): Warm Sandstone `#d4b483`
  - `condominium` (1,044): Muted Steel-Mauve `#a89bb3`
  - `multifamily_7plus` (400): Dusty Terracotta `#c48a78`
  - `commercial_mixed` (719): Warm Ochre-Clay `#c99c63`
  - `institutional_exempt` (244): Cool Limestone `#c5ccd0`
  - `vacant_special` (114) & `special_unclear` (172): Pale Putty `#ddd9cf` (merged by design — one legend entry for both classes)
- When the user switches parcel sub-attribute to `unit_band`, the `2,736` `UNKNOWN` rows (`52.3%`) render in the mandatory **45° grey hatch (`///`)** over `#e6e3dc` (outside every chromatic ramp, including the one below), paired with a collapsible provenance drawer citing `unit-count-census.csv`, `unknown-by-band-source.csv`, and `pin10-collision-register.csv` (49 collision PINs).
- **`unit_band` known-value palette (Channel D; 2,494 rows — panel finding B4)**: desaturated archival tones in still-unused hue directions, hex-disjoint from every other token:
  - `single family` (1,070): Muted Steel Blue `#8b9fb4`
  - `three-flat` (749): Muted Mustard `#b7a44a`
  - `duplex` (613): Dusty Rose `#c295a0`
  - `4-6` (62): Deep Umber `#6e5a4a`
  - Reserved (0 rows in v1 after the defect-2 reclassification, schema categories retained; darker tone = larger unit count): `7-12` Deep Moss `#4f7942`, `13-30` Denim Slate `#3e5e8c`, `31-50` Dark Bronze `#7a5c2e`, `51+` Near-Ink Charcoal `#3f3a35`
  - Legend prints the four active swatches with row counts (`4-6` at n=62 carries a small-n caveat); the four reserved swatches appear only in a collapsed "schema reference" row and render nothing until a future re-derivation populates them.

### Mode 3 — Linked Small-Multiples / Split-Compare View
- Synchronized dual-pane or swipe-curtain comparison (e.g., *2023 Runoff* vs *ACS Renter Share*, or *2024 BCH* vs *2026 Surcharge Swing*), eliminating unreadable `3×3` bivariate rainbows while preserving full policy cross-referencing.

---

## 4. NYT Editorial Page Anatomy, 3-Plane Map Sandwich & Print Parity

1. **Three-Plane Map Sandwich (Web & Print)**:
   - **Plane 1 (Ground)**: Paper canvas `#ffffff` → Lake Michigan `#dce7ee` → Parks `#dfe6da` → Out-of-ward Chicago mask `#edeae3`.
   - **Plane 2 (Data)**: Precinct political fills (`Channel C`) → Semantic-zoom parcel fills (`Mode 2`) → Context permit/violation glyphs (`Mode 1`).
   - **Plane 3 (Reference & Editorial — ALWAYS ABOVE DATA)**: Arterial streets (`#ffffff` fill / `#cfc9be` casing), precinct boundaries (`2.2 px #161614`, `6.29×` parcel edge `0.35 px #b8b2a6` to absorb the accepted `~10 m` source-layer offset), Ward 44 outer boundary (`3.0 px`), quiet CTA station pill badges (`L`, `#27272a` dark pill with white text — never red), haloed street labels (`z >= 14.0`), and **2–3 direct-on-map NYT annotations** (haloed `11 px` sans text + `0.75 px #161614` elbow leader lines, never heavy cartoon boxes; each callout cites its exact table/column).
2. **Typography**:
   - **Display Serif** (`Newsreader`, fallback `Georgia`): Page headline (`28–32 px`), deck, docent essays, print plate titles (`16 pt`).
   - **UI & Cartographic Sans** (`Inter`, fallback system sans; `tabular-nums` enforced): KPI strip, legend ticks, street labels (`1.5 px #ffffff` halo), tooltips, dossier tables.
   - **Tabular Mono** (`JetBrains Mono`, fallback `ui-monospace`): `PIN-10` / `PIN-14` IDs, precinct codes in badges/tables (`44001`), scrubber year readout, provenance shas. On the map canvas at ward zoom, precinct numbers (`01`–`21`) appear as subtle `10 px` semi-transparent labels that fade out as parcel fabric emerges.
3. **Full-Width NYT Legend Band**:
   - Stepped color swatches + round breaks + **21-precinct beeswarm/rug distribution strip** + turnout/median KPI summary + amber `UNOFFICIAL 2026` badge (where triggered) + explicit `†`/`‡` caveat footnotes + source/vintage line.
4. **Book of Shapes Textures**: Strictly confined to era-band docent section dividers and archival print-plate header rules — never overlaid on geographic fills.
5. **Print-Plate Parity (`3600×2400 px`, `12×8 in @ 300 DPI`)**: Both `render_plates_d2.py` and the MapLibre web app read the identical `tokens/public-ledger.tokens.json` contract.

---

## 5. Chassis, Hosting & Release Scope (v1 vs v1.1)

- **Chassis**: MapLibre GL JS + PMTiles (serverless static vector tiles) + React/TypeScript + componentry/shadcn primitives (`magnetic-dock` / layer rail, timeline scrubber, dossier sheet), compiled to static HTML/JS/CSS for **GitHub Pages** (`.nojekyll`, payload ceiling `<= 12 MB`, zero `attribution/captures/` raw corpus leakage). Dark mode excluded in v1; Reflex remains demoted to future backend evaluation.
- **Public vs Internal Boundary**: **The Public Ledger (`site/`)** is a strictly **public-facing** educational/electoral ecosystem (zero donor/owner PII). `CHARGE-W44-SITE-v2.md` (`maps/site/`) remains the separate **INTERNAL-ONLY** `file://` linkage-graph/dossier investigator.
- **v1 Scope**: All 4 political topologies (`w44_precinct_master.csv`, `w44_schoolboard_4a_precincts.csv`, `swing_bch_to_surcharge.csv`, `w44_acs_precincts.csv`) + Featured Lens #1 (2010–2026 Temporal Permits via `e5-permits-ward44.csv`) + Semantic-Zoom Parcel Fabric (`n4-parcels-ward44.geojson` + `parcel-master.csv`) + Click-Lock Dossier + Split-Compare + 27 Print Plates (6 ward + 21 precinct).
- **v1.1 Scope** (slots directly into `LensRegistry` without refactoring): `e13`/`e14` (`char_yrblt`/`yearbuilt`) Building-Era polygon lens (pre-war / post-war / recent), Violations 2020+ glyph lens + unmatched disclosure drawer, Docent narrative essays (`layer-C-strawman.md`), Polling-Place overlay (once unblocked), and Dark mode (matching the charge's v1.1 scope line).
