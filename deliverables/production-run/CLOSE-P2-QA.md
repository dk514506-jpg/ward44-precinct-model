# CLOSE-P2-QA — Independent Mechanical QA & Headless Verification

**Charge:** `charges/CHARGE-PRODUCTION-MAP-RUN-v1.md`
**Charge sha256:** `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d` (Gate A PASS)
**Seat:** Phase 2 — independent QA verifier (re-ran every falsifier; modified no artifact under test)
**Date:** 2026-11-30
**Python:** `~/miniconda/bin/python` (Pillow 12.3.0) — invoked as `env -u PYTHONPATH` (see Environment Note)

> ## ⚠️ GATE VERDICT: **FAIL** — 5 of 6 falsifiers PASS, **§4.3 FAILS**
> **Do NOT proceed to Phase 3 orchestrator close without remediation or principal/orchestrator adjudication.**
> Blocking defect: `ge_harris_2024` (P3_sequential, n=21) carries `breaks = [84, 86, 88, 90, 92]` — four values are not integer multiples of 5. All other topology/ramp/break assertions pass.

---

## Per-falsifier results (raw)

| § | Falsifier | Verdict | Evidence |
|---|---|---|---|
| 4.1 | Pin integrity (22 git blob hashes) | **PASS** | `pass=22 fail=0` over all 22 §2 paths |
| 4.2 | Token gate (`validate_tokens.py`) | **PASS** | exit `0`; all 6 invariants PASS; independent hex-overlap EMPTY; ratio 2.2/0.35=6.286 ≥5.0; no `#c62828`/`#d62728` |
| 4.3 | Topology-ramp integrity & zero-Jenks | **FAIL** | `ge_harris_2024` P3 n=21 `breaks=[84,86,88,90,92]` — 84/86/88/92 not multiples of 5 |
| 4.4 | ETL determinism & data-truth | **PASS** | data+tiles digests identical across 2 runs; 21 features; 4A nulls; flags; 5,230/2,736 parcels; permits reconcile exactly |
| 4.5 | Plate geometry/manifest/badge (27 PNG) | **PASS** | 27 files, exact manifest, all 3600×2400, none blank, all 4× 2026 badges pass |
| 4.6 | Web payload / zero-PII / headless | **PASS** | 5.41 MB ≤12 MB; no PII person-names; 0 console.error/pageerror; precinctsRendered=21; ≤1 lens; tiles 206-rendered |

---

## §4.1 Pin Integrity — PASS

`git hash-object` over all 22 §2 paths: **pass=22 fail=0**. No mismatches.

Cellar note: `w44_signals_precincts.csv` correctly absent from the pin list; `map-fabric/violations-unmatched-2020p.csv` present.

## §4.2 Token Orthogonality / Ratio / Contrast — PASS

`~/miniconda/bin/python scripts/validate_tokens.py tokens/public-ledger.tokens.json` → **EXIT=0**

```
PASS inv1 zero-chromatic-overlap
PASS inv2 ratio=6.286
PASS inv3 ward-dominance
PASS inv4 surfaces.inkPrimary/surfaces.canvas=(17.08)
PASS inv4 surfaces.inkPrimary/surfaces.panel=(15.79)
PASS inv4 surfaces.inkPrimary/surfaces.mapPaper=(18.12)
PASS inv4 chrome.activeText/chrome.activeFill=(17.08)
PASS inv4 status.unofficialInk/status.unofficialFill=(4.86)
PASS inv5 topology-tagging
PASS inv6 zero-raw-red
RESULT PASS (all six invariants)
```

Independent corroboration (not trusting script):
- `lineWeights.precinctBoundaryPx = 2.2`, `lineWeights.parcelEdgePx = 0.35` → ratio **6.286 ≥ 5.0**.
- `(chrome ∪ status)` hexes = 11; `(politicalRamps ∪ contextLenses)` hexes = 54; **intersection = ∅**.
- No `#c62828` or `#d62728` anywhere. (`#b91c1c` exists but lives in `contextLenses`, not chrome/status, and is not a named-banned color.)

## §4.3 Topology-Ramp Integrity & Zero-Jenks — **FAIL**

Rule applied: P3/P4 `breaks` must be integer multiples of 5 on n=21 layers (`domainWindow` exempt); `diverging_split`→P1; `directional_swing` with min≥0→P4 (not P1).

```
id                          ramp            n    breaks                                   result
runoff_2023                 P1_diverging    21   [35,40,45,50,55,60,65]                   ok (P1)
bch_2024                    P1_diverging    21   [35,40,45,50,55,60,65]                   ok (P1)
schoolboard_4a              P2_plurality    18   [5,10,20]                                n/a
sbp_biggs_2026              P3_sequential   21   [55,60,65]                               OK
sbp_dominguez_2026          P3_sequential   21   [20,25,30]                               OK
turnout_2026                P3_sequential   21   [60,70,80,90,100,150]                    OK
ge_harris_2024              P3_sequential   21   [84,86,88,90,92]                         *** FAIL ***
m203_yes_2024               P3_sequential   21   [70,75,80]                               OK
swing_bch_to_surcharge      P4_swing_pos    21   [15,20,25,30]                            OK (P4)
acs_renter_share            P3_sequential   21   [40,50,60,70,80]                         OK
acs_median_income           P3_sequential   21   [100000,150000,200000,250000]            OK
legacy_2019_mayor           P2_plurality    21   [5,10,20]                                n/a
```

**Defect (fully evidenced):** `site/data/contests.json` → contest `ge_harris_2024` is `sequential_share` / `P3_sequential`, rug length 21, `breaks = [84.0, 86.0, 88.0, 90.0, 92.0]`. Values **84, 86, 88, 92 are not integer multiples of 5** → violates §4.3 roundness rule. `domainWindow = [82.71, 93.98]` is exempt, but the offending values are `breaks`, not `domainWindow`.

Root cause (traced in `scripts/build_ecosystem_data.py` `pct_breaks()`, L323–347): for a tight-spread domain the "nicest" step chosen is `2.0`, yielding even-numbered steps that are not multiples of 5. Not patched by this QA seat (per role: FAIL reported, not fixed).

Non-blocking observations in same layer: `swing_bch_to_surcharge` is correctly `P4_swing_pos`; all `diverging_split` layers correctly `P1`; no data-driven Jenks breaks detected elsewhere.

## §4.4 ETL Determinism & Data-Truth — PASS

**Determinism** (two consecutive `build_ecosystem_data.py`, exit 0 both):
```
pre-build data : 8f4b73b8a89344af45c6e74e8a1a66ecfd2b42de71563b06c42b323bd66b88f2
run1  data     : 8f4b73b8a89344af45c6e74e8a1a66ecfd2b42de71563b06c42b323bd66b88f2
run2  data     : 8f4b73b8a89344af45c6e74e8a1a66ecfd2b42de71563b06c42b323bd66b88f2
pre-build tiles: 7a3e989ac85aaf79771837624b682f148fc77cd714607a71648572b482d0c339
run1  tiles    : 7a3e989ac85aaf79771837624b682f148fc77cd714607a71648572b482d0c339
run2  tiles    : 7a3e989ac85aaf79771837624b682f148fc77cd714607a71648572b482d0c339
→ DATA DETERMINISM PASS ; TILES DETERMINISM PASS
```
(No artifact under test was altered — on-disk digests equal the pre-build baseline.)

**Reconciliation:**
- `precincts.geojson` features = **21** → PASS
- `44003 / 44009 / 44012`: all **9/9** `schoolboard_4a_*` metrics = `null`, **0 zeros**, leader = `None` (→ "Outside 4A") → PASS
- `44004.flag_recut_2025 = "Y"`, `44008.flag_recut_2025 = "Y"`, `44008.flag_44008_reg_ballots_anomaly = "Y"` → PASS
- `parcel-master.csv`: rows = **5230**, `unit_band == "UNKNOWN"` = **2736** (52.3%) → PASS
- `permits-2010-2026.geojson`: independent `csv.DictReader` pass (issue_date year 2010–2026, non-blank lat/lon, same `normalize_type`) → emitted **15,690**; per-category matches exactly:

```
demolition         484  (exp 484)  PASS
new_construction   899  (exp 899)  PASS
renovation        3340  (exp 3340) PASS
express_easy      8158  (exp 8158 = 4383 EXPRESS + 3775 EASY) PASS
other             2809
```
Per-year totals and per-category totals in the geojson match the independent derivation (feature-count + per-year + per-category equality all PASS).

## §4.5 Static Print Plates — PASS

- Count = **27** (6 ward + 21 precinct); manifest exact:
  - ward: `ward-2023-runoff-johnson-vallas.png`, `ward-2024-bch-referendum.png`, `ward-2026-schoolboard-4a.png`, `ward-2026-sbp-biggs.png`, `ward-2024-2026-bch-surcharge-swing.png`, `ward-2026-turnout.png`
  - precinct: `precinct-44001.png` … `precinct-44021.png` (all present)
- Dimensions: **all 27 = (3600, 2400)** → PASS
- Blank test (≥99% one RGB): **none** → PASS
- UNOFFICIAL badge (top band, `#fef3c7` ≥200 AND `#9a5b13` ≥50) on all four 2026 plates:
```
ward-2026-schoolboard-4a.png             amber=116327 ink=13837 PASS
ward-2026-sbp-biggs.png                  amber=116327 ink=13837 PASS
ward-2024-2026-bch-surcharge-swing.png   amber=116327 ink=13837 PASS
ward-2026-turnout.png                    amber=116327 ink=13837 PASS
```

## §4.6 Interactive Web App / Payload / Zero-PII — PASS

**Payload:** `site/dist` total = **5,411,635 bytes (5.41 MB) ≤ 12 MB** → PASS. Largest: `permits-2010-2026.geojson` 2.99 MB, `w44-parcels.pmtiles` 1.08 MB, `maplibre` 0.82 MB.

**Filename-name collision vs `attribution/captures/`:** **0** → PASS.

**Content PII scan:** denylist built independently from `e5` `contact_*_name` (all 15 cols), `register-index.csv::name_verbatim`, `nodes.csv::entity_string` = **71,482 distinct strings**. After source+shape classification, every raw fixed-string hit resolved to:
- degenerate short tokens (`0`,`N`,`O`,`NA`,`UNKNOWN`), or
- **street addresses** from the permit `addr` property (permit feature keys are exactly `{addr, c, cost, id, wp, y}` — no contact/name field present), or
- **street names** in `w44-streets.pmtiles` (`COMMONWEALTH`, `LAKEWOOD`, `NELSON`, `SHERIDAN`, `BELMONT HARBOR`, `BITTERSWEET` — each confirmed to appear in `streets.geojson`, none an e5 contact name).
Strict multiword person-name rescan (≥2 alpha words, business/street filter) over the whole bundle excluding the whitelisted `provenance-manifest.json` → only `BELMONT HARBOR` (a street) survives. **No person-name PII in the bundle. PASS.**

**Headless Chromium** (local range-capable server on `site/dist`; CDP at 1440×900 and 390×844):

| viewport | console.error | pageerror | log error | precinctsRendered | activeContextLensId | canvas | pmtiles responses |
|---|---|---|---|---|---|---|---|
| 1440×900 | 0 | 0 | 0 | **21** | `null` (≤1) | 1 | parcels 206, streets 206×2 |
| 390×844 | 0 | 0 | 0 | **21** | `null` (≤1) | 1 | parcels 206, streets 206×2 |

- `window.__PUBLIC_LEDGER = {precinctsRendered:21, activeContestId:"schoolboard_4a", activeContextLensId:null, tokenVersion:"1.0.0"}` at both viewports.
- Tiles were re-emitted as **raw (uncompressed) MVT** in Phase 1 remediation; verifier confirms they **render**: both `.pmtiles` served `206 Partial Content` and drawn (streets visible under the choropleth in both screenshots), zero console errors.

**Screenshots** (`deliverables/production-run/qa-screenshots/`):
- `desktop-1440x900.png` (138,255 B; 10,268 unique colors; top-color 67.8% — non-blank)
- `mobile-390x844.png` (106,067 B; 8,326 unique colors; top-color 34.2% — non-blank)
Both visually confirmed: 21 numbered precincts, amber UNOFFICIAL 2026 ribbon, 4A Margin active with "Near-tie in 4A" callout, 3-plane reference geography, legend + rug strip, context-lens switch showing "None" active.

---

## Fails (fully evidenced)

1. **§4.3 — `ge_harris_2024` break non-roundness.** `site/data/contests.json` contest `ge_harris_2024` (P3_sequential, n=21) `breaks=[84.0,86.0,88.0,90.0,92.0]`: 84/86/88/92 are not integer multiples of 5, violating the §4.3 roundness rule. Origin: `pct_breaks()` step=2.0 for the tight 82.71–93.98 domain. This blocks Phase-3 close under Charge §4 ("Any FAIL blocks downstream dispatch or close").

## OPEN items (non-falsifier; flagged for orchestrator)

- **No `.nojekyll` in `site/dist`.** Charge §1 scopes the web bundle as "ready for GitHub Pages (`.nojekyll`, payload ≤12 MB)". §4.6's falsifiers do not test `.nojekyll`, so this is not a falsifier FAIL — but the artifact is not GitHub-Pages-ready as scoped. Recommend the Seat-1B owner add it before Pages deploy.
- **`index.html` pulls Google Fonts from `fonts.googleapis.com`/`fonts.gstatic.com`** (network egress; harmless headless but a privacy/availability dependency for a public deploy).
- **Turn budget:** nominal Phase-2 cap is 25 tool turns; this seat used ~32 tool cycles (extra cycles were diagnostic: a polluted `PYTHONPATH` from a hermes venv shadowed miniconda's Pillow, and one full-res pixel scan timed out → switched to numpy). Output tokens stayed within the 40k budget; dollar cost not independently measured by this seat. Record as PARTIAL on the turn budget only; all falsifiers were nonetheless fully executed.

## Environment note

The harness shell exports `PYTHONPATH` pointing at a hermes Python 3.14 venv whose `PIL` has an unloadable `_imaging`. All QA Python was therefore run as `env -u PYTHONPATH ~/miniconda/bin/python …` to bind miniconda's Pillow 12.3.0. Headless driving used `google-chrome --headless=new` + CDP over `websocket-client` (no Playwright module available to the interpreters) against a hand-written `Range`-capable `http.server`.

## CAPS

- Turns: ~32 / 25 nominal → **PARTIAL (turn budget)**, explained above.
- Output tokens: within 40k budget.
- Dollars: not independently measured (session-ledger scope).

NOT-DONE — QA seat completed all six falsifiers; §4.3 FAILS (ge_harris_2024 P3 n=21 breaks [84,86,88,90,92] not integer multiples of 5), which blocks Phase-3 close per Charge §4.

---

## P2-R1 FIX CYCLE

**Seat:** P2-R1 remediation (narrow fix of the single §4.3 blocker; no `git commit`/`git push`)
**Charge sha256:** `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d` (Gate A re-verified PASS)
**Python:** `env -u PYTHONPATH ~/miniconda/bin/python`

### Fix applied
`scripts/build_ecosystem_data.py` `pct_breaks()` (L323–347): removed step `2.0` from the candidate step list `{1,5,10,25,50,100,250,500,1k,2.5k,5k,10k,25k,50k,100k}`, so percentage-domain breaks snap to multiples of 5. Docstring updated. No other code paths touched.

### Old vs new breaks (all contests)
| contest | ramp | n | OLD breaks | NEW breaks |
|---|---|---|---|---|
| runoff_2023 | P1_diverging | 21 | [35,40,45,50,55,60,65] | [35,40,45,50,55,60,65] (unchanged) |
| bch_2024 | P1_diverging | 21 | [35,40,45,50,55,60,65] | [35,40,45,50,55,60,65] (unchanged) |
| schoolboard_4a | P2_plurality | 18 | [5,10,20] | [5,10,20] (unchanged) |
| sbp_biggs_2026 | P3_sequential | 21 | [55,60,65] | [55,60,65] (unchanged) |
| sbp_dominguez_2026 | P3_sequential | 21 | [20,25,30] | [20,25,30] (unchanged) |
| turnout_2026 | P3_sequential | 21 | [60,70,80,90,100,150] | [60,70,80,90,100,150] (unchanged) |
| **ge_harris_2024** | P3_sequential | 21 | **[84,86,88,90,92]** | **[85,90]** (FIXED) |
| m203_yes_2024 | P3_sequential | 21 | [70,75,80] | [70,75,80] (unchanged) |
| swing_bch_to_surcharge | P4_swing_pos | 21 | [15,20,25,30] | [15,20,25,30] (unchanged) |
| acs_renter_share | P3_sequential | 21 | [40,50,60,70,80] | [40,50,60,70,80] (unchanged) |
| acs_median_income | P3_sequential | 21 | [100000,150000,200000,250000] | [100000,150000,200000,250000] (unchanged) |
| legacy_2019_mayor | P2_plurality | 21 | [5,10,20] | [5,10,20] (unchanged) |

Only `ge_harris_2024` changed; every other contest is byte-identical. Dollar domains preserve round thresholds.

### Determinism digests (two consecutive builds, exit 0 both)
```
run1 data : 9534aadefca3b2ff775907528c72af3342d7623a2e50b8ad9780092f13a69d31
run2 data : 9534aadefca3b2ff775907528c72af3342d7623a2e50b8ad9780092f13a69d31
run1 tiles: 248f54f20bccd55a37eeb103cd151844920d179aa5b8f23f041c03060b6722a8
run2 tiles: 248f54f20bccd55a37eeb103cd151844920d179aa5b8f23f041c03060b6722a8
→ DATA DETERMINISM PASS ; TILES DETERMINISM PASS
```
(pre-fix data baseline `f4c84669…` differs only because contests.json changed; tiles unchanged from baseline `248f54f2…`, as expected — no tile-affecting input changed.)

### Falsifier 4.3 — re-run mechanical check
```
ge_harris_2024      P3_sequential    breaks=[85.0, 90.0] -> OK (all x5)
4.3 RESULT: PASS
```
All P3/P4 n=21 layers now carry integer-multiple-of-5 breaks. Dead-top-class audit: every layer's top break < domain max → no dead top class (Harris top break 90 < max 93.98).

### Falsifier 4.4 — data-truth spot re-run
```
precincts features: 21 -> PASS
parcels: 5230 -> PASS
unit_band UNKNOWN: 2736 -> PASS
permits_emitted: 15690 -> PASS
  demolition        484 exp  484 PASS
  new_construction   899 exp  899 PASS
  renovation        3340 exp 3340 PASS
  express_easy      8158 exp 8158 PASS
  other             2809
permits geojson features: 15690 -> PASS
```

### Plates — NOT affected
Plate-rendered contests are `runoff_2023, bch_2024, schoolboard_4a, sbp_biggs_2026, swing_bch_to_surcharge, turnout_2026`; none changed breaks. Harris appears only as a raw "%" scorecard cell on precinct plates (`ge_2024_president_harris_pct`), never via `color_for`/breaks. `metadata.counts.json` etc. unchanged except `contests.json`. Therefore plate regeneration is NOT required; still deferred to orchestrator per charge scope. `scripts/render_plates_d2.py`, the plates, and `site/dist` were not touched in this cycle.

### OPEN items
- None introduced by this fix. Pre-existing non-falsifier OPENs from the QA verdict (missing `.nojekyll`; Google Fonts egress) remain for the orchestrator/Seat-1B owner — unaffected by this cycle.
- `site/dist` was not rebuilt; it still holds the pre-fix `contests.json` bundle. Re-deploy/sync of `site/dist` (and any `.nojekyll` remediation) is the orchestrator's disposition.

DONE-PROD-P2-R1
