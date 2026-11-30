# TJ-VERDICT (JUDGE) — `xiaomi/mimo-v2.6-pro` via opencode

Subject (reviewed as a set, read-only):
- `deliverables/ecosystem-research/ADDENDUM-D2-SUBLATED-SPEC.md`
- `deliverables/ecosystem-research/ARCHITECTURE-PUBLIC-LEDGER-v1.md`
- `charges/CHARGE-PRODUCTION-MAP-RUN-v1.md`

Blind discipline: sections 1–2 below were written from the three documents and the disk alone, BEFORE reading any TA/TE verdict. Sections 3–4 were appended afterwards.

---

## 1. OWN VERDICT

### Machine-check log (raw results, selected)

Pin integrity — `git hash-object` vs `charges/CHARGE-PRODUCTION-MAP-RUN-v1.md` §2 (22/22 MATCH):
```
9df907cdf9e794be409d6fc759cd83f91cdee8c7  tables/w44_precinct_master.csv        MATCH
... (all 22 match) ...
e75a8626dd6e3b93af08d466f36803f682a78fcc  deliverables/ecosystem-research/ADDENDUM-D-RATIFIED.md      MATCH
348528763d716fd249cc05d1f157eee5a9e17796  deliverables/ecosystem-research/ADDENDUM-D2-SUBLATED-SPEC.md MATCH
89401ab6c457aadd05a1146003fff6dece3c4987  deliverables/ecosystem-research/ARCHITECTURE-PUBLIC-LEDGER-v1.md MATCH
```
The two spec files pinned by the charge are byte-identical to the files under review.

`map-fabric/parcel-master.csv` (csv.DictReader):
```
parcel rows 5230
unit_band {'UNKNOWN': 2736, 'three-flat': 749, 'single family': 1070, 'duplex': 613, '4-6': 62}
class_bucket {'commercial_mixed': 719, 'institutional_exempt': 244, 'condominium': 1044,
 'flat_2_6': 1488, 'single_family': 1049, 'multifamily_7plus': 400, 'vacant_special': 114,
 'special_unclear': 172}
footprint_vintage top [('', 3785), ('syp8-uezg ~2015; height column ABSENT', 1445)]
viol_count_2020p>0 123
```
→ 5,230 ✓; UNKNOWN 2,736 = 52.3% ✓; class_bucket sub-counts match D2 §3 Mode 2 exactly ✓; footprint_vintage blank 3,785 / static ~2015 1,445 ✓ (sums to 5,230); viol_count_2020p>0 = 123 ✓; "zero rows in 7-12/13-30/31-50/51+" ✓ (no such bands exist); "class_bucket classifies 4,944/5,230 = 94.5% cleanly" resolves as 5,230 − (114+172) = 4,944 ✓.

`attribution/captures/e5-permits-ward44.csv`:
```
e5 rows 18336
permit_type {'PERMIT – EXPRESS PERMIT PROGRAM': 5456, 'PERMIT - EASY PERMIT PROCESS': 4395,
 'PERMIT - RENOVATION/ALTERATION': 3786, 'PERMIT - SIGNS': 1945, 'PERMIT - NEW CONSTRUCTION': 975,
 'PERMIT - WRECKING/DEMOLITION': 653, 'PERMIT - ELEVATOR EQUIPMENT': 630,
 'PERMIT - SCAFFOLDING': 364, 'PERMIT - REINSTATE REVOKED PMT': 132}
issue_date range ('2006', '2026'); application_start_date range ('2001', '2026')
issue 2010-2026 by type: EXPRESS 4436, EASY 3784, RENOVATION 3343, SIGNS 1813,
 NEW CONSTRUCTION 899, ELEVATOR 575, WRECKING 484, SCAFFOLDING 311, REINSTATE 121
```
→ 18,336 ✓; 3,786 / 975 / 653 ✓; "EXPRESS / EASY (9,851)" = 5,456+4,395 ✓ — BUT these are full-file `permit_type` totals. The D2 §3 Mode 1 heading says "**…e5-permits-ward44.csv, 2010–2026**" and the true 2010–2026 issue-year counts are 484 / 899 / 3,343 / 8,220. The "2001–2026" vintage matches `application_start_date`, not `issue_date` (2006–2026). Also note `permit_type` family normalization trap: `'PERMIT – EXPRESS PERMIT PROGRAM'` uses an EN DASH while sibling values use ASCII hyphens.

`tables/w44_precinct_master.csv` value windows (all verified exact):
```
runoff_2023_johnson_pct min 33.65 max 64.31 >50: 13/21   ✓
bch_2024_yes_pct       min 34.83 max 64.69 >50: 13/21   ✓
ge_2024_president_harris_pct 82.71–93.98                 ✓
sbp_2026_biggs_pct     53.18–66.44                       ✓
sbp_2026_dominguez_pct 19.62–33.75 (all <50)             ✓
m203..m208_yes_pct all 21/21 > 50                        ✓
flag_recut_2025 == Y: 44004, 44008                       ✓
flag_44008_reg_ballots_anomaly: 44008 reg_2026=736 < ballots_2026=1220  ✓
flag_2024ge_ballots_gt_registered: 44006, 44014, 44020, 44021          ✓
```

`tables/w44_schoolboard_4a_precincts.csv` (18 data rows + 3 outside):
```
leaders Counter({'Karen Zaccor': 10, 'Ellen Sherratt': 8})   ✓ (D2: "Zaccor 10, Sherratt 8")
44004 gap_pp 0.4335 ≈ 0.43 pp                                ✓
outside ['44003', '44009', '44012']                          ✓
```

`tables/swing_bch_to_surcharge.csv`: `swing_sur_minus_bch` min 7.97, max 39.05, all > 0 ✓; flags "APPROX (2025 recut)" on 44004/44008 ✓; 44004 = 39.05, 44008 = 7.97 ✓.

Other counts: `tables/w44_transit_points.csv` in_ward=118 (4 rail, 114 bus) ✓; `pin10-collision-register.csv` 49 data rows ✓; `unit-count-census.csv` 3 ✓; `unknown-by-band-source.csv` 7 ✓; `map-fabric/violations-join-detail-2020p.csv` 539 ✓; `map-fabric/violations-unmatched-2020p.csv` 101 ✓; `n4-parcels-ward44.geojson` 5,230 features ✓; `attribution/captures` = 427,664,219 bytes ≈ "427 MB" ✓; e13 has `char_yrblt`, e14 has `yearbuilt` ✓ (D2 D5 claim resolves).

Token-contract invariants (computed from the exact JSON block in ARCHITECTURE §2):
```
overlap (chrome ∪ status) ∩ (politicalRamps ∪ contextLenses): set()   ✓ invariant 1
raw-red presence {'#c62828','#d62728'} ∩ tokens: set()                ✓ invariant 6
2.2 / 0.35 = 6.2857 >= 5.0 ("6.29×" claim correct)                   ✓ invariant 2
wardOuter 3.0 > precinct 2.2                                         ✓ invariant 3
WCAG AA: inkPrimary/canvas 17.08, /panel 15.79, /mapPaper 18.11;
 activeText/activeFill 17.08; unofficialInk/unofficialFill 4.861      ✓ invariant 4 (passes, but only 0.36 margin)
all four ramps carry legal topology tags                             ✓ invariant 5
```
Internal data-plane duplicates: `#f4f1ea` shared by P1 hingeTick and P3 stop 1 (allowed by the letter of the contract); `#ddd9cf` shared by `vacant_special` and `special_unclear` (documented merge).

D-RATIFIED citations in D2 §1 resolve: line 21 "Navy #1f3a5f = INTERACTIVE/ACTIVE STATE ONLY" ✓; line 25 "cream→navy sequential" ✓; line 62 "choropleth in 5 classes (Jenks, A) on cream→navy ramp" ✓; line 65 UNOFFICIAL stamp `#c62828` ✓; line 74 "demolition/new-construction via parcel-master.csv" ✓. Nuance: v1 line 63 says "precinct BOUNDARIES in ink; the winning-margin/emphasis treatment in signal red" — D2's D2 wording ("emphasized precinct boundaries" assigned to `#c62828`) slightly overstates v1.

`maps/render_map.py`: `#d62728` at lines 99/114 for CTA rail squares ✓. `#c62828` does not occur in that file (the D2 claim about `#c62828` is textual-assignment, which checks out against D-RATIFIED lines 23/58/65). `maps/f5c_swing_surcharge_minus_bch.png` exists; dominant-color sampling shows both ColorBrewer RdBu-ends present in a strictly-positive dataset — `(5,48,97)` = RdBu dark blue and `(189,45,53)/(206,79,69)` = RdBu dark red — corroborating D2 D3's "diverging RdBu ramp on strictly positive swings" claim (inferred from pixels, not from a generator script; `RdBu` does not appear in `maps/render_map.py`). `plate-combined.png` exists only at `map-fabric/exports/plates/plate-combined.png` (D2 cites it pathless). `Proc-2026-11-03.pdf` is not on disk; it is an external URL inside ADDENDUM-D-RATIFIED ("cboeprod.blob…/Proc-2026-11-03.pdf").

### Per-document verdicts

**ADDENDUM-D2-SUBLATED-SPEC.md — SOUND-WITH-AMENDMENTS (4/5).**
1. *Executability*: The channel partition, 4-family ramp registry, and 3-mode compositing are specific enough to implement. Improvisation slots remain: (a) no palette exists for the four *known* `unit_band` categories (`single family` 1,070 / `three-flat` 749 / `duplex` 613 / `4-6` 62 = 2,494 rows) — Mode 2 only encodes the 2,736 UNKNOWN hatch; (b) per-column `breaks`/`domainWindow` are enumerated for only two examples (Biggs, Harris) — Dominguez, m203–m208, turnout_*, ACS, legacy_2019 all left to the builder; (c) P2 "Hue = Leader" never maps real leaders (Sherratt/Zaccor/Alvarez, or the 2019 legacy names) onto cand1–cand4 slots.
2. *Spec completeness*: D1–D5 forensics all machine-resolve against disk (counts, bands, vintage, unit_band emptiness, class_bucket 94.5% denominator). The e5 "2010–2026" lens heading borrowing full-corpus totals is the one data-truth slip (see W4).
3. *Acceptance falsifiability*: D2 itself is a style spec and defers falsification to the charge; its "mechanically enforced at build time by `validate_tokens.py`" claim is backed by ARCHITECTURE §2.1's six invariants, which I verified pass on the shipped token set.
4. *Risk coverage*: PII boundary is explicit and correct (public `site/` vs internal `maps/site/`; e5 contact columns named as the thing to drop). Scope holes: unit_band known-value encoding; polling-place overlay "once unblocked" (no data source named).
5. *Cost*: not in this document's remit.
6. *Cross-document*: citations to D-RATIFIED line numbers resolve (one wording overstatement); `plate-combined.png` pathless; "27 Print Plates (6+21)" matches the charge.

**ARCHITECTURE-PUBLIC-LEDGER-v1.md — SOUND-WITH-AMENDMENTS (3.5/5).**
1. *Executability*: TS interfaces and the MapLibre z-stack are nearly build-ready. Improvisation slots: join keys never named (parcel-master↔n4 must not be `pin10` — 49 collision PINs; `poly_id` is implied but unstated); e5→precinct assignment method (`wp` property source) unstated; M1-vs-M2 geometry binding per contest unstated (master: `geom_gen_2023_24='M1'`, `geom_gen_2026='M2'`); `dateField: 'issue_year'` must be derived from `issue_date`; `permit_type` normalization (en-dash family, SIGNS/ELEVATOR/SCAFFOLDING/REINSTATE → `other`) unstated.
2. *Spec completeness*: `ContestSpec.group` enum has no bucket for `legacy_2019_*` (five groups: 2026_primary/2024_general/2023_municipal/swing/acs_context) even though D2 P2 registers legacy_2019 datasets; single-valued `EpistemicStatus` cannot express 4A's dual ESTIMATE (per 4A file header) + UNOFFICIAL_2026 condition.
3. *Acceptance falsifiability*: the six validator invariants are two-sided and mechanical — I confirmed they pass on the canonical tokens (so they don't fire on the true claim), with one fragility: `unofficialInk` on `unofficialFill` = 4.861:1, only 0.36 above threshold, so the validator must pin the exact WCAG formula/rounding or a conformant-but-different implementation could fail the shipped tokens.
4. *Risk coverage*: PII contract explicit (`zero contact PII`, provenance manifest with "zero `generated-at` timestamp"). But `provenance-manifest.json` requires `violations-unmatched-2020p.csv` (101) which is NOT among the charge's 22 pins (it lives at `map-fabric/`, verified 101 rows) — a v1 ETL input outside the frozen set.
5. *Cost realism*: size ceilings are coherent (data ≈2.9 MB + tiles 4 MB + bundle → ≤12 MB plausible) but no sub-budget is given for the JS bundle itself; determinism contract covers `site/data` only — `site/tiles/*.pmtiles` byte-identity is unchecked anywhere.
6. *Cross-document*: numeric drift vs D2 — precinct fill base 0.85 (layer 5) vs 0.82 (D2 Mode 2); x-ray crossfade at z14.5 (D2/LensSpec) vs interpolate 14.0→15.0 (layers 5/7); `streetArterialMaxPx` 4.0 (lineWeights) vs layer 11 "1.8→4.4 px". `w44_signals_precincts.csv` is pinned by the charge but appears in no input map or output schema of this document.

**CHARGE-PRODUCTION-MAP-RUN-v1.md — SOUND-WITH-AMENDMENTS (3.5/5).**
1. *Executability*: phases, lanes, per-seat close files, terminal markers, and gates are dispatch-ready; the 22 pins all resolve today (byte-exact, including the two spec files). Improvisation slots are concentrated in the falsifier *implementations* (W3, W10) and the plate/web content the specs leave open (per-column breaks, callout copy, scorecard footer contents).
2. *Spec completeness*: everything pre-derivable from the pins that I tested is stated correctly (counts, windows, flags, leaders). The dead pin (`w44_signals_precincts.csv`) and the turnout-source ambiguity (`turnout_2026` in D2 §2.3 and plate 6 vs unpinned `tables/turnout_2026_precincts.csv` vs derivable `ballots_2026/reg_2026`) are the join-target holes.
3. *Acceptance falsifiability*: checks are binary and gate downstream dispatch — good structure. Probed "what ELSE could make it fire": F3's "non-round Jenks float cutpoints" can false-fire on legitimate `domainWindow` bounds (33.65, 64.31, 19.62 …) and "round" is undefined; F5's "blank/single-color" and "lacking its UNOFFICIAL badge" have no detection method (OCR? pixel region? hash?); F6's grep for the *strings* `nodes.csv`/`register-index.csv`/`contact_*_name` false-fires the moment a provenance manifest or caveat prose names an excluded file, and "any file from `attribution/captures/` present" has undefined match semantics (filename? bytes?); F4's independent `csv.DictReader` pass needs the same date field, coordinate-validity rule, and `permit_type` normalization as the ETL or it fires on a correct build; F4's determinism digest (`site/data` only) misses `site/tiles/*.pmtiles`.
4. *Risk coverage*: PII/copying boundary is the strongest part (explicit excludes, grep check, 12 MB ceiling, 427 MB captures exclusion verified against disk = 427,664,219 bytes). Scope holes: dead signals pin; dark mode claimed "scoped cleanly to v1.1" here but absent from D2 §5's v1.1 list.
5. *Cost realism*: turn caps and output budgets have a stated precedent basis ("~3× historical 21.4k comparable max"); $1.50 DB-truth total across four seats including an 80k-token React/MapLibre build is tight — plausible on flash lanes, risky if Seat 1B runs mimo-pro. Resume-on-cap-death is under-specified: token breach → "PARTIAL and halts"; dollar breach → "halts … and reports before continuing" (continues? on whose order?); the 2-failure pivot rule covers silent-death only. No per-seat dollar split, no re-dispatch/resume protocol.
6. *Cross-document*: 27 plates (6+21), 3600×2400@300DPI, ≤12 MB, v1/v1.1 split, and both spec pins all resolve and agree. Discrepancies named above (dark mode v1.1 claim; violations-unmatched file unpinned; signals pin unused).

### SET VERDICT
**SOUND-WITH-AMENDMENTS — 3.5/5.**
This is an unusually self-verifying set: I could machine-check essentially every load-bearing count, window, flag, hash, and token invariant, and the great majority resolve exactly. The residual risk is not fabrication (I found none) but under-specification at the seams the falsifiers depend on: join keys and geometry-era binding, the unit_band known-value palette, falsifier detection heuristics (F3/F5/F6), pmtiles determinism, and cap-death resume. All are fixable by amendment before dispatch without restructuring the set.

---

## 2. WEAKNESSES

1. **HIGH — Missing `unit_band` known-value palette.** D2 §3 Mode 2 encodes the 2,736 UNKNOWN hatch but nothing for `single family`/`three-flat`/`duplex`/`4-6` (2,494 rows); tokens.json has no unit-band ramp. Fix: add a Channel-D unit-band ramp + token entries + legend rule, or render known bands as class_bucket fallback with explicit note.
2. **HIGH — Unspecified join keys & geometry-era binding.** parcel-master↔n4 join key unnamed (`pin10` unsafe: 49 collision PINs; `poly_id` implied only); e5→precinct assignment method (`wp`) unnamed; M1 (`geom_gen_2023_24`) vs M2 (`geom_gen_2026`) geometry per contest unnamed — one `precincts.geojson` cannot serve both eras without a declared rule. Fix: name each join key and a per-contest geometry rule in ARCHITECTURE §5.1.
3. **HIGH — F6 PII grep can fire on a true claim.** Grepping the deploy bundle for the strings `nodes.csv`/`register-index.csv`/`contact_*_name` false-fires when a provenance manifest or caveat prose *names* excluded files/columns; "any file from `attribution/captures/` present" has no match semantics. Fix: grep concrete identifier values (or a hash denylist), define filename-vs-content matching, whitelist manifest prose.
4. **MED — e5 lens totals mislabeled under a 2010–2026 heading.** D2 §3 Mode 1 cites 653/975/3,786/9,851 under "2010–2026"; those are full-file `permit_type` totals (issue 2006–2026 / application 2001–2026). The window counts are 484/899/3,343/8,220. Fix: relabel "full-corpus totals" or restate window counts.
5. **MED — F3 "non-round Jenks float cutpoints" is not mechanically defined.** Could false-fire on legitimate non-round `domainWindow` bounds (33.65 etc.) or miss round-looking Jenks output; "round" undefined. Fix: assert `breaks` ⊆ integer multiples of 5 and treat `domainWindow` separately.
6. **MED — Cross-document numeric drift.** Precinct fill 0.82 (D2) vs 0.85 (ARCH layer 5); x-ray at z14.5 (D2/LensSpec) vs 14.0→15.0 interpolation (layers 5/7); arterial max 4.0 px (lineWeights) vs 4.4 px (layer 11). Fix: one source of truth per number (prefer the tokens contract).
7. **MED — Determinism gate omits tiles.** F4 hashes `site/data` only; `site/tiles/*.pmtiles` byte-identity (PMTiles writer metadata) is unchecked. Fix: include tiles in the digest and pin the tippecanoe/pmtiles writer version.
8. **MED — ContestSpec registry gaps.** `group` enum lacks a `legacy_2019` bucket; single `EpistemicStatus` can't express 4A ESTIMATE + UNOFFICIAL_2026 (4A header says "ESTIMATE(vote-share arithmetic…)"); per-column `breaks`/`domainWindow` unspecified beyond Biggs/Harris examples; P2 leader→cand1–4 hue mapping unspecified. Fix: ship the full `contests.json` row fixture inside the spec.
9. **MED — Cost realism / resume-on-cap-death.** $1.50 total for 4 seats including an 80k-token web build is tight (worst at 1B if run on mimo-pro); "PARTIAL and halts" / "halts and reports before continuing" leave resume authority and per-seat dollar split undefined; pivot rule covers silent-death only. Fix: per-seat dollar split + explicit re-dispatch/resume rule on cap-death.
10. **MED — F5 detection heuristics unspecified.** "Lacking its UNOFFICIAL badge", "blank/single-color image", and the PNG count glob (27 of what pattern?) need mechanical definitions. Fix: badge pixel-region or fixture-hash check; exact expected file manifest; blank = e.g. ≥99% single color.
11. **LOW — Dead pin.** `tables/w44_signals_precincts.csv` (2b0ac459…) is pinned but consumed by no spec output (verified: 21-row 311/crime/permit signal table; not in any input map). Fix: drop the pin or wire it into a named v1.1 lens.
12. **LOW — Pathless/unpinned disk citations.** `plate-combined.png` (real path `map-fabric/exports/plates/plate-combined.png`, unpinned); `violations-join-detail-2020p.csv` / `violations-unmatched-2020p.csv` cited pathless (real path `map-fabric/`; the latter is required by the provenance-manifest contract yet absent from the 22 pins); `Proc-2026-11-03.pdf` is an external URL (D-RATIFIED line 68), not a disk artifact. Fix: full path + pin for every disk citation.
13. **LOW — D2 defect-D2 wording overstates v1.** v1 line 63 assigns precinct boundaries to "ink" and only winning-margin/emphasis + stamp to `#c62828`; D2 lists "emphasized precinct boundaries" among the red assignments. Fix: reword to match v1 text.
14. **LOW — Intra-data hex collisions.** `#ddd9cf` shared by `vacant_special` (114) and `special_unclear` (172) defeats 1:1 class↔color decoding; `#f4f1ea` shared by P1 hingeTick and P3 stop 1 (legal under the stated contract). Fix: distinct hex or explicit merged-class legend entry.
15. **LOW — `permit_type` normalization trap.** `'PERMIT – EXPRESS PERMIT PROGRAM'` uses an EN DASH vs ASCII hyphens in siblings; `issue_year` is a derived field (CSV has `issue_date`; "2001–2026" vintage matches `application_start_date` only). Fix: state the normalization and date field explicitly in the ETL contract.

---

## 3. META-VERDICT (after reading `TA-verdict-spark.md` and `TE-verdict-ember.md`)

Both seats returned SOUND-WITH-AMENDMENTS (4/4/4). My own pass (written before reading either) returned SOUND-WITH-AMENDMENTS (4/3.5/3.5). **Panel consensus: SOUND-WITH-AMENDMENTS — no seat found fabrication, all three independently re-derived the same pin and count truths (22/22 pins; 5,230/2,736/123; 18,336 with 3,786/975/653/9,851; 33.65–64.31 & 34.83–64.69 at 13/21; +7.97–+39.05; Zaccor 10 / Sherratt 8; 118 transit; 49/3/7/539/101; contrast 17.08/15.79/18.12/17.08/4.86; ratio 6.29).** Triangulation on disk truth is exact — the disagreements are only about severity framing and which seams to pin.

### Concur (adopt)
- **TA W2 + TE W1 (e5 temporal contract)** — CONCUR and merge with my W4+W15 into one must-fix: `issue_year` is a derived field (disk: `issue_date` 2006–2026, `application_start_date` min 2001 = the "2001" origin), D2 §3's "2010–2026" heading carries full-file category totals, and F4's independent pass must name its population. Adopt TE's counts: 15,766 rows in 2010–2026 pre-coordinate, **15,690 with coords** (76 blank), `other` = 3,071 file-total. I under-escalated this (called it MED); TA/TE are right that as written the filter is under-defined. 
- **TA W3 / TE W5 (Biggs window & dead classes)** — CONCUR on the fix (pin the break list; 70% top edge unreachable on a 66.44-max column). PARTIAL DISSENT on the word "contradiction": window `[50%,70%]` with breaks `50/55/60/65` is coherent (top class 65–70 holds the 65–66.44 tail). Note also that TA's own proposed A3 window `[53%,67%]` is non-round and would trip a naive implementation of the charge's own F3 "non-round" check — corroborating my W5.
- **TA W4 (white/orthogonality scoping)** — CONCUR, with nuance: D2's hover spec already pairs the `3.0 px #ffffff` outer with a `1.8 px #161614` inner keyline, so the legibility hazard TA describes is largely mitigated in the source text; adopting A4's chromatic-scoping wording is still right because the invariant is worded more absolutely than it tests. I missed this framing.
- **TA W5 / TE WOBS (turnout derived, no formula field)** — CONCUR (overlaps my turnout-source ambiguity).
- **TA W6 / TE WOBS (opacity 0.82 vs 0.85; transit derivation; `plate-combined.png` path)** — CONCUR (my W6/W12). EXTEND: zoom-drift `z14.5` vs `14.0→15.0` interpolation and `streetArterialMaxPx` 4.0 vs layer 4.4 px are two further pairs of the same class that only my pass caught.
- **TA W7 (`†` collision — recut + anomaly co-fire on 44008)** — CONCUR. Genuinely missed by me; adopt `†` = recut / `‡` = anomaly. A clean catch.
- **TE W2 (PMTiles writer unpinned; `pmtiles` absent from env)** — CONCUR (my W7 reaches the same fix; TE's tool-availability probe strengthens it to a practical Phase-0 blocker).
- **TE W3 (`ward_precinct` int/str join trap)** — CONCUR. This sharpens my W2 (unspecified join keys) into a concrete silent-failure: `n4` carries int `ward_precinct`, CSV strings, naive join = 0 matches; `poly_id` (unique 5,230 both sides) is the safe key. Best single engineering catch of the panel.
- **TE W4 (`addr` undefined; `e5 yearly rollup` underived)** — CONCUR/EXTEND (overlaps my architecture improv slots; adopt their `addr` formula and rollup rule).
- **TE W5 (P2 dead hues/tiers; legacy `leader`/`gap_pp` shape mismatch)** — CONCUR/EXTEND (my W8 covers mapping/group-enum; their tier-emptying evidence — `gap_pp` max 12.07 — is new).
- **TE W6 (size ceilings asserted, quantize/compression unpinned)** — CONCUR.
- **TE W7 (`w44_signals_precincts.csv` pin unused; signals `permit_count_total` 1,303 vs e5 18,336)** — CONCUR (my W11; their 1,303-vs-18,336 evidence rules out signals as a rollup source).
- **TE pairwise: 4A file has 4 `#` comment lines (naive `DictReader` breaks)** — CONCUR (I hit and handled the same trap; worth one ETL-contract line).
- **TA W1' (column-vs-table citation style for `schoolboard_4a`)** — CONCUR (LOW; cosmetic).

### Dissent / correct
1. **TA kernel §5 + TE WOBS: "427 MB stale size string vs 444 MB on disk" — DISSENT.** `du -sb attribution/captures` = **427,664,219 bytes = 427.7 MB decimal**, matching the prose "427 MB" exactly; `du -sh`'s 444M is block-based binary usage. The documents' figure is correct, not stale. (Both seats compared `du -sh` output to a decimal figure.)
2. **TA W3 severity framing** — partial dissent as above ("contradiction" → "under-pinned, dead top class").
3. **TA file hygiene** — TA's W1 ships as a visible self-argument (MAJOR → recount → "Correction on recheck: no defect" → W1'). The final state is honest and correct, but a verdict file should be edited to final form; as shipped it invites misreading.

### Anything both TA and TE missed (unique to this seat)
1. **HIGH — `unit_band` known-value palette gap** (my W1): 2,494 rows (`single family` 1,070 / `three-flat` 749 / `duplex` 613 / `4-6` 62) have no encoding anywhere in D2 or tokens.json — both seats recounted the band distribution and neither noticed the palette hole.
2. **HIGH — F6 PII-grep can fire on a true claim** (my W3): grepping for the strings `nodes.csv`/`register-index.csv`/`contact_*_name` false-fires when a provenance manifest names excluded files; "any file from `attribution/captures/` present" has undefined match semantics. TE touched F4's population ambiguity but not F6.
3. **F3/F5 falsifier false-fire probes** (my W5/W10): "non-round Jenks cutpoints" vs legal non-round `domainWindow` bounds and undefined "round"; F5's badge/blank/count-glob detection has no method.
4. **Type-system holes** (my W8): `ContestSpec.group` has no `legacy_2019` bucket; single `EpistemicStatus` cannot express 4A's ESTIMATE + UNOFFICIAL_2026 duality (TE's W5 grazes the legacy shape, not the enum or status).
5. **Geometry-era binding** (my W2): `geom_gen_2023_24='M1'` / `geom_gen_2026='M2'` in the master, but no per-contest geometry rule — neither seat raised it despite TE reading both zips.
6. **`violations-unmatched-2020p.csv` is required by ARCH §5.1's provenance-manifest contract yet absent from the 22 pins** (my W12) — TE flagged only the signals pin.
7. **WCAG margin fragility**: unofficialInk/Fill = 4.861:1 clears 4.5 by 0.36; the validator must pin the contrast formula/rounding or a conformant-but-different implementation fails the shipped tokens.
8. **Cosmetic truths** (my W13/W14): D2's D2 overstates v1 ("emphasized precinct boundaries" — v1 line 63 puts boundaries in ink); `#ddd9cf` dual-class collision; `#f4f1ea` ramp duplication.
9. **`permit_type` EN-DASH trap** (my W15): `'PERMIT – EXPRESS PERMIT PROGRAM'` vs ASCII-hyphen siblings — a one-character ETL landmine none of us should let a seat discover at runtime.
10. **Panel-wide near-miss (including me until probe)**: dependency pinning stops at PMTiles in TE's W2 — React/Vite/MapLibre/pmtiles/**componentry** (scouted `componentry.dev`, MIT, personal GitHub repo per `scouted-tool-register.md`) are equally unpinned. TE's logic applies to the whole npm surface.

### Final adjudication
The set survives review. The three verdict files are mutually consistent where they overlap and complementary where they don't: TA = wording/contract-honesty catches (white scoping, `†` collision, break lists), TE = runtime/executability traps (join types, toolchain, derivations), TJ = acceptance-falsifier false-fires, spec holes the builder would hit late (unit_band palette, group/status enums, geometry binding), and cross-document pin closure. **No finding from either seat moves any document to UNSOUND; all findings are pre-dispatch amendments.** Score after meta: unchanged.

## 4. HONESTY CHECK

**Read (full):** the three subject documents (D2 125 lines, ARCHITECTURE 311 lines, CHARGE 166 lines); `ADDENDUM-D-RATIFIED.md` (citation targets only, lines 15–78 area); `TA-verdict-spark.md` (74 lines) and `TE-verdict-ember.md` (125 lines) — **strictly after** sections 1–2 of this file were written to disk (my verdict file mtime 07:43; TA 07:25, TE 07:27 were present only when I explicitly re-listed the directory post-write). `scouted-tool-register.md` lines re: componentry (post-meta probe).
**Computed (not eyeballed):** `git hash-object` over all 22 charge pins (22/22 MATCH, raw output quoted §1); `csv.DictReader` censuses of parcel-master (5,230; bands; classes; vintage; viol>0), e5 (18,336; `permit_type` counts; year ranges; window recount 15,766/15,690), precinct master (21 rows; all six value windows; all five flag columns), 4A (18 rows + `#`-comment skip; leader Counter), swing (min/max/flags), transit (442→118 in_ward by type), pin10/unit-count/unknown-by-band (49/3/7), violations join/unmatched (539/101); `json.load` of n4 (5,230 features); WCAG relative-luminance recomputation of the five asserted pairs (17.082/15.789/18.119/17.082/4.861); token-set intersection math (overlap ∅; 2.2/0.35 = 6.2857); PIL color census of `maps/f5c_swing_surcharge_minus_bch.png` (RdBu dark-blue `(5,48,97)` + dark-red `(189,45,53)` present); `du -sb`/`du -sh` of captures (427,664,219 bytes / 444M); `rg` over `maps/render_map.py` (`#d62728` ×2, `#c62828` ×0); zip listings of M1/M2; presence checks for all cited artifacts.
**Inferred, not read:** the visual content of `f5c_….png` beyond dominant-color sampling (RdBu claim corroborated, not proven from a generator script — `RdBu` appears in `maps/README.md`/`prototype_interactive.html`, not `render_map.py`); MapLibre/PMTiles runtime behavior; headless Chromium behavior; whether `Proc-2026-11-03.pdf` exists externally (only that it is a URL in D-RATIFIED and not on disk); TA/TE tool probes (PMTiles absence, int/str join types, vertex counts, signals 1,303) — trusted as their reported raw results, not independently re-run.
**Read vs. inferred discipline:** every count in §1 is quoted from my own command output; where I inferred (e.g. 4,944 = 5,230 − 286 as D2's "cleanly" denominator; "2001" originating from `application_start_date`) it is labeled. No file contents were invented. No edits were made except this verdict file. No network fetches (the componentry URL is quoted from the repo's own scout register, not fetched).
**Conflict of interest:** I am the lane (`xiaomi/mimo-v2.6-pro`) that CHARGE §6 gate 3 recommends for Seat 1B. I have not softened findings that bear on that seat (W1/W3/W8/W9 hit 1B hardest) and I flag the conflict here in the interest of the panel record.

---
