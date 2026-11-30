# CHARGE-PRODUCTION-MAP-RUN-v1
**STATUS: AUTHORED + STAGED 2026-11-29; PANEL-REVIEWED (3-body: spark-1.3-contributor / ember / mimo-v2.6-pro via opencode-OpenRouter) + ALL PANEL AMENDMENTS FOLDED 2026-11-30 — NOT DISPATCHED.**
*Authoring stages only; never launches.* Fires ONLY upon:
1. Principal ratification of `deliverables/ecosystem-research/ADDENDUM-D2-SUBLATED-SPEC.md` (and companion `ARCHITECTURE-PUBLIC-LEDGER-v1.md`),
2. Optional three-body QA panel review (if convened by the principal), and
3. Explicit principal dispatch order recorded in `ledger.md`.

**Binding Specs:**
- `deliverables/ecosystem-research/ADDENDUM-D2-SUBLATED-SPEC.md` (sublated visual grammar, channel partition, 4-family palettes, 3-mode compositing)
- `deliverables/ecosystem-research/ARCHITECTURE-PUBLIC-LEDGER-v1.md` (canonical tokens, TS interfaces, MapLibre layer stack, ETL contract, public/internal boundary)
- Supersedes prior static-style assumptions in `ADDENDUM-D-RATIFIED.md` once Addendum-D2 is ratified; `ADDENDUM-D-RATIFIED.md` remains pinned as provenance.

---

## 1. PURPOSE & DELIVERABLE SCOPE

Execute the **first formal production build** of **The Public Ledger (v1)** for Chicago Ward 44:
1. **Shared Token & ETL Bundle (Phase 0)**: Emit and validate `tokens/public-ledger.tokens.json`, `site/data/*.geojson|json`, and `site/tiles/*.pmtiles` from frozen Ward 44 inputs with zero PII.
2. **27 High-Resolution Static Print Plates (Phase 1A)**: Render 6 core ward political plates (covering all 4 statistical topologies) + all 21 individual precinct ledger plates (`44001`–`44021`) at `3600×2400 px` (`12×8 in @ 300 DPI`) reading the shared token contract.
3. **Public Ledger Interactive Web App v1 (Phase 1B)**: Build the static MapLibre GL + PMTiles + React/componentry web bundle ready for GitHub Pages (`.nojekyll`, payload `<= 12 MB`), featuring the NYT-grammar political layer, Featured Context Lens #1 (Temporal Permits via `e5-permits-ward44.csv`: 18,336 rows, `issue_date` span 2006–2026, lens window 2010–2026), Semantic-Zoom Parcel Fabric (`n4-parcels-ward44.geojson` + `parcel-master.csv`), Click-Lock Precinct Dossier, and Split-Compare mode.
4. **Mechanical QA & Headless Verification (Phase 2)**: Independently run every two-sided falsifier on tokens, ETL determinism, data reconciliation, PIL plate geometry, and headless Chromium rendering before orchestrator close.

**Non-Goals (Explicitly Out of Scope in v1):**
- Do NOT modify `maps/site/` or implement `CHARGE-W44-SITE-v2.md` (the internal-only linkage-graph/owner-donor explorer remains strictly separate).
- Do NOT include `e13`/`e14` building-era ETL, `violations-2020p` drawer, `layer-C-strawman.md` essays, or dark mode (all scoped cleanly to v1.1).
- Do NOT copy `attribution/captures/` (427 MB) or any owner/donor/contact PII into `site/` or `/docs`.
- Do NOT run `git commit` or `git push` inside build seats without explicit orchestrator/principal instruction.

---

## 2. FROZEN INPUTS (22 Git-Blob Pins — Verify FIRST ACTION; `w44_signals_precincts.csv` pin REMOVED at fold — consumed by no v1 output — and `violations-unmatched-2020p.csv` ADDED per the provenance-manifest contract)

Pins are git blob hashes verified via `git hash-object <path>`. **FIRST ACTION of every seat:** verify every input pin it reads; **FAIL / STOP immediately and report `NOT-DONE` on any mismatch.**

```text
9df907cdf9e794be409d6fc759cd83f91cdee8c7  tables/w44_precinct_master.csv
8d0c5871ad0c80c49ec7dfb29cdd5eef0925f26f  tables/w44_schoolboard_4a_precincts.csv
f038b391b2e81f8a375dae030c976085a43d9054  tables/swing_bch_to_surcharge.csv
b83641c0d0603756626e90e14b1d6fd7acde90e0  tables/w44_acs_precincts.csv
84a8264fa7044fb1de1ce83118052e43d39c626e  tables/w44_factions.csv
493914c94870092307a7f229104d76c457d98b0e  tables/w44_transit_points.csv
bfdbf21847e0ff1058d393e1795d7466459512b4  verified/stage-1/M1-precincts-2023-2024.zip
f0816394a5fa2d9109cc43c59a5e286ca63ff51d  verified/stage-1/M2-precincts-2025.zip
f191e4bbf4a539521d0a0a426e350b6e502cceb9  verified/stage-1/M4-ward44-boundary.geojson
ef9b02c535b6780b585738565b29ce6f6858df1a  map-fabric/parcel-master.csv
f5e2cac41cf3f735958f86691b4eac8642e2e3c9  map-fabric/streets-v1/streets.geojson
96750cff5567b08bca4dd14284cc1e810aa30234  map-fabric/pin10-collision-register.csv
b9eee6aa5f531f6ba7367f94ebd31e9f50f2a49d  map-fabric/unit-count-census.csv
c97dd9a811029f1c6715fdbf7556666b0ef1a1e2  map-fabric/unknown-by-band-source.csv
65724354e0d2505ffe0f26f61d1b928cbc738fd6  map-fabric/violations-unmatched-2020p.csv
b1faae9311d2868759dd2b2628e33488aa27cc02  attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson
86fda83d60a307972245a023e76590c799e99c0b  attribution/captures/e5-permits-ward44.csv
6a12da2517d9ce1aaf53e0e9c5cbcb30a5dced16  raw/stage-8/P6-parks-2016-ward.geojson
c1c1680c051fc95214307bbb7a45ad0b2b1a1fb6  maps/render_map.py
e75a8626dd6e3b93af08d466f36803f682a78fcc  deliverables/ecosystem-research/ADDENDUM-D-RATIFIED.md
4023de7878e4190296b8f6c911bc10945fd4d868  deliverables/ecosystem-research/ADDENDUM-D2-SUBLATED-SPEC.md (panel-amended + folded 2026-11-30)
6477c3c5f8c1b998c45e734efa8c1a4bf766cfa7  deliverables/ecosystem-research/ARCHITECTURE-PUBLIC-LEDGER-v1.md (panel-amended + folded 2026-11-30)
```

---

## 3. PHASES, SEAT ASSIGNMENTS & EXECUTION METHOD

### Phase 0 — Canonical Tokens & Deterministic ETL (1 Seat)
- **Lane/Model**: `cmd -p --yolo --tools-all -m deepseek/deepseek-v4.1-flash` (NO `--plan`; `~/miniconda/bin/python` only; 2-same-shape-silent-death pivot rule to `opencode`).
- **Outputs**:
  - `tokens/public-ledger.tokens.json` (exact schema per `ARCHITECTURE-PUBLIC-LEDGER-v1.md` §2)
  - `scripts/validate_tokens.py` (enforces all 6 orthogonality, ratio, contrast, and topology assertions)
  - `scripts/build_ecosystem_data.py` (deterministic ETL emitting `site/data/precincts.geojson`, `site/data/contests.json`, `site/data/permits-2010-2026.geojson`, `site/data/transit.geojson`, `site/data/provenance-manifest.json`, and `site/tiles/w44-{parcels,streets}.pmtiles`)
- **Per-Seat Close File**: `deliverables/production-run/CLOSE-P0-ETL.md` ending in literal marker `DONE-PROD-P0`.
- **Gate**: Orchestrator verifies `validate_tokens.py` exit `0`, two consecutive `build_ecosystem_data.py` runs byte-identical, and `CLOSE-P0-ETL.md` marker present before dispatching Phase 1.

### Phase 1 — Parallel Production Build (2 Seats, Gated on Phase 0 PASS)

#### Seat 1A — Static Print Plates Renderer (27 Plates @ 3600×2400 px, 300 DPI)
- **Lane/Model**: `cmd -p --yolo --tools-all -m deepseek/deepseek-v4.1-flash` (or principal-assigned).
- **Method**: Implement `scripts/render_plates_d2.py` consuming `tokens/public-ledger.tokens.json` and `site/data/*` to emit:
  - **6 Core Ward Political Plates** under `deliverables/production-run/plates/ward/`:
    1. `ward-2023-runoff-johnson-vallas.png` (`P1_diverging`, 50% hinge)
    2. `ward-2024-bch-referendum.png` (`P1_diverging`, 50% hinge)
    3. `ward-2026-schoolboard-4a.png` (`P2_plurality`, amber `UNOFFICIAL 2026` badge, `#ebe8e1` `"Outside 4A"` on `44003/44009/44012`)
    4. `ward-2026-sbp-biggs.png` (`P3_sequential`, declared window `[53%, 67%]` covering disk range 53.18–66.44%, fixed breaks `[55, 60, 65]%`, amber `UNOFFICIAL 2026` badge)
    5. `ward-2024-2026-bch-surcharge-swing.png` (`P4_swing_pos`, sequential sienna `+7.97` to `+39.05 pp`, `†` recut caveats on `44004/44008`, amber `UNOFFICIAL 2026`)
    6. `ward-2026-turnout.png` (`P3_sequential`, `44008` `†` reg/ballot anomaly disclosure, amber `UNOFFICIAL 2026`)
  - **21 Precinct Ledger Plates** (`44001`–`44021`) under `deliverables/production-run/plates/precincts/precinct-440XX.png`: three-plane map sandwich (`parcel-edge 0.35 px` vs `precinct 2.2 px`, architectural `class_bucket` + `unit_band` UNKNOWN 45° grey hatch summary, arterial streets, CTA `L` pills, precinct electoral/ACS scorecard footer).
- **Per-Seat Close File**: `deliverables/production-run/CLOSE-1A-PLATES.md` ending in literal marker `DONE-PROD-1A`.

#### Seat 1B — Interactive Web App v1 ("The Public Ledger")
- **Lane/Model (Principal-Owned Decision)**: Recommended `xiaomi/mimo-v2.6-pro` via local `mimo` CLI (`-m xiaomi/mimo-v2.6-pro` per `USER.md` coding-build tiering) OR `cmd -p --yolo --tools-all -m deepseek/deepseek-v4.1-flash` (with 2-same-shape-silent-death pivot rule).
- **Method**: Scaffold static React + TypeScript + Vite + MapLibre GL JS + `pmtiles` + componentry/shadcn primitives under `site/`, reading `tokens/public-ledger.tokens.json`, `site/data/*`, and `site/tiles/*.pmtiles`, implementing:
  - NYT-minimal default landing view (Ward Political Choropleth + 3-plane reference geography + 2–3 direct annotations + full-width bottom legend with 21-precinct rug distribution strip + amber `UNOFFICIAL 2026` ribbon when triggered).
  - Topology-matched contest switcher across `2026 Primary`, `2024 General`, `2023 Municipal`, `Swing`, and `ACS Context`.
  - Max-1-active Context Lens switcher: **Temporal Physical Change (2010–2026)** (`e5-permits-ward44.csv` glyphs + year scrubber `2010–2026` + `1y | 3y | cumulative` window) and **Semantic-Zoom Parcel Fabric** (`z>=14.5` or explicit toggle, `class_bucket` vs `unit_band` with 45° `UNKNOWN` hatch + provenance drawer).
  - Click-lock precinct dossier panel + Split-Compare mode.
  - Static build output to GitHub Pages deploy directory (per principal layout pick: `/docs` or `dist/` + `.nojekyll`).
  - Expose `window.__PUBLIC_LEDGER = { precinctsRendered, activeContestId, activeContextLensId, tokenVersion }` for deterministic headless QA.
- **Per-Seat Close File**: `deliverables/production-run/CLOSE-1B-WEB.md` ending in literal marker `DONE-PROD-1B`.

### Phase 2 — Mechanical QA & Headless Verification (1 Seat, Gated on 1A + 1B PASS)
- **Lane/Model**: `cmd -p --yolo --tools-all -m deepseek/deepseek-v4.1-flash` (with pivot rule).
- **Method**: Independently executes every falsifier in §4 (never trusting prior seat assertions), captures headless desktop (`1440×900`) and mobile (`390×844`) screenshots under `deliverables/production-run/qa-screenshots/`, checks zero `console.error`, verifies payload `<= 12 MB` and zero PII leakage.
- **Per-Seat Close File**: `deliverables/production-run/CLOSE-P2-QA.md` ending in literal marker `DONE-PROD-P2`.

### Phase 3 — Orchestrator Gate & Close (No Seat)
- Orchestrator verifies all 4 per-seat close files (`DONE-PROD-P0`, `DONE-PROD-1A`, `DONE-PROD-1B`, `DONE-PROD-P2`), reads exact DB-truth `usage.costUsd` from each seat session ledger, appends gate/cost entries to `ledger.md`, and writes `deliverables/production-run/CLOSE-PRODUCTION-MAP-RUN-v1.md` containing the charge-level terminal marker `DONE-PRODUCTION-MAP-RUN-v1`.

---

## 4. TWO-SIDED ACCEPTANCE FALSIFIERS (Executable Checks)

Every check below is binary (`PASS` / `FAIL`). Any `FAIL` blocks downstream dispatch or close.

1. **Pin Integrity (All 22 Frozen Inputs)**
   - *Falsifier*: Re-run `git hash-object` across all 22 paths in §2; ANY mismatch vs §2 hash = `FAIL`.
2. **Token Orthogonality, Weight Ratio & Contrast**
   - *Falsifier*: Run `~/miniconda/bin/python scripts/validate_tokens.py tokens/public-ledger.tokens.json`. Exit code != `0`, OR `(hex(chrome) ∪ hex(status)) ∩ (hex(politicalRamps) ∪ hex(contextLenses)) != ∅`, OR `precinctBoundaryPx / parcelEdgePx < 5.0`, OR presence of `#c62828` / `#d62728` = `FAIL`.
3. **Topology-Ramp Integrity & Zero Jenks**
   - *Falsifier*: Inspect `site/data/contests.json` via Python check: ANY `diverging_split` paired with a non-`P1` ramp, ANY `directional_swing` with `min >= 0` paired with `P1` instead of `P4_swing_pos`, OR ANY P3/P4 `breaks` value that is not an integer multiple of 5 on an `n = 21` layer (`domainWindow` bounds are exempt from the roundness check) = `FAIL`.
4. **ETL Determinism & Data-Truth Reconciliation**
   - *Falsifier*:
     - Run `~/miniconda/bin/python scripts/build_ecosystem_data.py` twice consecutively and compare `(cd site/data && sha256sum * | sort | sha256sum)`: any diff = `FAIL`.
     - Verify `len(precincts.geojson.features) == 21`.
     - Verify `44003`, `44009`, `44012` carry `null` (never `0`) on all `schoolboard_4a` metrics and render `"Outside 4A"`.
     - Verify `44004` and `44008` carry `flag_recut_2025 == "Y"` and `44008` carries `flag_44008_reg_ballots_anomaly == "Y"`.
     - Verify `parcel-master` join preserves exact counts: `5,230` polygons, `unit_band == "UNKNOWN"` = `2,736` (`52.3%`).
     - Verify `permits-2010-2026.geojson` per-year & per-category totals match an independent `csv.DictReader` pass on `attribution/captures/e5-permits-ward44.csv` using the SAME derivation as the ETL (`substr(issue_date,1,4)` year ∈ 2010..2026 with non-blank `latitude`/`longitude`; expected per-category emitted counts: `demolition` 484, `new_construction` 899, `renovation` 3,340, `express_easy` 8,158 = EXPRESS 4,383 + EASY 3,775, remainder `other`).
     - Extend the determinism digest to the tiles: `(cd site/tiles && sha256sum * | sort | sha256sum)` compared across the two consecutive runs; any diff = `FAIL`.
5. **Static Print Plates (27 PNGs)**
   - *Falsifier*: Run PIL/Python inspection over `deliverables/production-run/plates/`: count != `27` (`6` ward + `21` precinct), ANY file dimensions != `(3600, 2400)`, ANY blank/single-color image (≥99% of pixels within one RGB value), OR ANY 2026 ward plate lacking its `UNOFFICIAL` badge (mechanical test: ≥200 pixels of `#fef3c7` fill AND ≥50 pixels of `#9a5b13` ink within the plate's top band region) = `FAIL`. Expected file manifest is exact: the 6 named ward plates plus `precinct-44001.png`…`precinct-44021.png`.
6. **Interactive Web App, Payload & Zero-PII Boundary**
   - *Falsifier*:
     - Total built deploy directory size `> 12 MB`, OR any deploy-bundle file whose NAME matches a filename from the `attribution/captures/` directory listing = `FAIL`.
     - Grep deploy bundle CONTENTS for concrete identifier VALUES (owner/donor name strings extracted at build time from `nodes.csv`/`register-index.csv` into a generated denylist file, plus every non-blank `e5` `contact_*_name` value), matching on file content, not filenames; the `site/data/provenance-manifest.json` caveat prose (which names excluded sources) is whitelisted. Any denylist hit in a non-whitelisted file = `FAIL`.
     - Headless Chromium load at `1440×900` and `390×844` (via local HTTP server on built bundle): any `console.error`, `pageerror`, `window.__PUBLIC_LEDGER.precinctsRendered != 21`, OR `> 1` simultaneously active context lenses = `FAIL`.

---

## 5. CAPS, COSTS & LANE RULES

- **Turn Caps**: Phase 0 = `30` turns · Seat 1A = `35` turns · Seat 1B = `50` turns · Phase 2 = `25` turns.
- **Output Token Budgets** (measured precedent basis; ~3× historical 21.4k comparable max, sized for multi-file web/plate builds): Phase 0 = `50k` · Seat 1A = `60k` · Seat 1B = `80k` · Phase 2 = `40k`. Breach records `PARTIAL` and halts.
- **Dollar Cap**: **`$1.50` DB-truth total** (sum of per-seat `usage.costUsd` from session ledgers), with per-seat split: Phase 0 = `$0.25` · Seat 1A = `$0.30` · Seat 1B = `$0.65` · Phase 2 = `$0.30`. Per-seat breach halts that seat only; total breach halts the run and reports to the principal before continuing.
- **Cap-Death Resume Rule**: token-output or dollar breach → seat records `PARTIAL`, halts, and leaves state resumable. Resume/dispatch of a continuation amendment is an ORCHESTRATOR action recorded in `ledger.md` (adjudication-first for mid-validation deaths); the principal is informed but need not order routine continuations. The 2-failure pivot rule covers silent-death only, not cap-death.
- **Lane & Environment Invariants**:
  - `NO --plan` flag on `cmd -p` invocations.
  - Python interpreter: `~/miniconda/bin/python` exclusively.
  - Sessions MUST be persisted (no `--no-session`) so `usage.costUsd` is DB-truth auditable.
  - **2-Failure Silent-Death Pivot Rule**: If a `cmd` seat exits `0` without writing its per-seat close-file marker twice with the same failure shape, pivot that seat to `opencode` (or principal-designated lane).
  - **No Full File Dumps**: Seats must never paste `parcel-master.csv`, `n4-parcels-ward44.geojson`, or `e5-permits-ward44.csv` into context; cite pin + row/byte measurements only.

---

## 6. PRINCIPAL DECISION CHECKLIST (PRE-DISPATCH GATES)

Before issuing the dispatch order, the principal owns these five binary/choice gates:

| # | Gate | Default Proposal in This Charge | Principal Action |
|---|---|---|---|
| **1** | **Ratify Sublated Style & Architecture** | Ratify `ADDENDUM-D2-SUBLATED-SPEC.md` + `ARCHITECTURE-PUBLIC-LEDGER-v1.md` (superseding Addendum-D v1) | Approve / Amend |
| **2** | **v1 Featured Context Lens Scope** | `e5-permits-ward44.csv` (2010–2026) + `n4`/`parcel-master.csv` X-ray in v1; `e13`/`e14` Building-Era ETL + Violations + Docent essays in v1.1 | Confirm v1 scope / Pull `e13` into v1 |
| **3** | **Seat 1B Model Assignment** | `xiaomi/mimo-v2.6-pro` via local `mimo` CLI (coding-build tier) vs `cmd/deepseek-v4.1-flash` | Name Seat 1B model |
| **4** | **GitHub Pages Deploy Layout** | Emit production bundle to `/docs` on `master` (with `.nojekyll`) vs dedicated `gh-pages` branch | Pick `/docs` or `gh-pages` |
| **5** | **Pre-Dispatch QA Panel** | Optional 3-body QA panel review on `CHARGE-PRODUCTION-MAP-RUN-v1.md` (repo precedent) vs direct dispatch | Convene panel / Direct dispatch |

---

*Terminal Marker (Orchestrator Close Only — NEVER emitted by individual seats or at staging):*
`DONE-PRODUCTION-MAP-RUN-v1`
