# ARCHITECTURE — THE PUBLIC LEDGER (v1 Infrastructure Contract)
**STATUS: STAGED INFRASTRUCTURE ARCHITECTURE — COMPANION TO `ADDENDUM-D2-SUBLATED-SPEC.md`.**
Declarative schemas, token contracts, TypeScript interfaces, MapLibre layer specifications, and deterministic ETL boundaries. No application logic or build output is implemented here.

---

## 1. System Topology (Two-Stage Static Pipeline)

All static print plates and the interactive web application consume **one** validated token artifact (`tokens/public-ledger.tokens.json`) and **one** deterministic ETL bundle (`site/data/*` + `site/tiles/*.pmtiles`).

```mermaid
flowchart LR
    subgraph Inputs["Frozen Repo Inputs (Git-Blob Pinned)"]
        M1["M1/M2 Precincts & M4 Boundary"]
        T["w44_precinct_master + 4A + Swing + ACS + Factions + Transit"]
        PF["parcel-master.csv (5,230) + n4-parcels-ward44.geojson"]
        E5["e5-permits-ward44.csv (18,336 permits; issue_date 2006-2026)"]
        ST["streets.geojson + P6-parks-2016-ward.geojson"]
    end

    subgraph Gate0["Phase 0: Deterministic Build & Token Gate"]
        VAL["validate_tokens.py (Orthogonality + Ratio + WCAG AA)"]
        ETL["build_ecosystem_data.py (Sorted keys, 6dp coords, zero PII)"]
    end

    subgraph Truth["Shared Single Source of Truth"]
        TOK["tokens/public-ledger.tokens.json"]
        DAT["site/data/*.geojson|json"]
        PMT["site/tiles/w44-{parcels,streets}.pmtiles"]
    end

    subgraph Consumers["Parallel Production Consumers (Phase 1A / 1B)"]
        PRN["render_plates_d2.py -> 27 Print Plates (3600x2400 @ 300 DPI)"]
        WEB["Static React + MapLibre GL + PMTiles + Componentry/shadcn -> GitHub Pages (<= 12 MB)"]
    end

    M1 --> ETL
    T --> ETL
    PF --> ETL
    E5 --> ETL
    ST --> ETL
    TOK --> VAL
    VAL --> PRN
    VAL --> WEB
    ETL --> DAT
    ETL --> PMT
    DAT --> PRN
    DAT --> WEB
    PMT --> WEB
```

---

## 2. Canonical Design-Token Contract (`tokens/public-ledger.tokens.json`)

Both `render_plates_d2.py` (Matplotlib/GeoPandas) and the MapLibre/React frontend read this exact schema:

```json
{
  "$schema": "https://ward44.local/schemas/public-ledger-tokens-v1.json",
  "version": "1.0.0",
  "surfaces": {
    "canvas": "#faf8f4",
    "mapPaper": "#ffffff",
    "panel": "#f2efe9",
    "hairline": "#dedad2",
    "inkPrimary": "#161614",
    "inkSecondary": "#57534e",
    "water": "#dce7ee",
    "outOfWardMask": "#edeae3",
    "outOfWardMaskOpacity": 0.82,
    "park": "#dfe6da",
    "streetArterialCasing": "#cfc9be",
    "streetLocal": "#dad5cc",
    "transitRailPill": "#27272a"
  },
  "chrome": {
    "activeFill": "#161614",
    "activeText": "#faf8f4",
    "focusAccent": "#2563eb",
    "hoverOuter": "#ffffff",
    "hoverInner": "#161614",
    "lockedDimOpacity": 0.45,
    "skeleton": "#e8e5de",
    "transitionMs": 200
  },
  "status": {
    "unofficialInk": "#9a5b13",
    "unofficialFill": "#fef3c7",
    "unofficialBorder": "#d97706",
    "unknownFill": "#e6e3dc",
    "unknownHatchStroke": "#8a857c",
    "outside4AFill": "#ebe8e1"
  },
  "politicalRamps": {
    "P1_diverging": {
      "topology": "diverging_split",
      "hinge": 50.0,
      "hingeTick": "#f4f1ea",
      "sideA": ["#8c3f22", "#bd6d40", "#d9a77e", "#ecd1b8"],
      "sideB": ["#bfd4d6", "#7faab0", "#417c86", "#1d525c"]
    },
    "P2_plurality": {
      "topology": "plurality_margin",
      "marginTiersPp": [5, 10, 20],
      "candidates": {
        "cand1_slateTeal": ["#cde0de", "#8ebbb8", "#4b8e8b", "#1f5c5a"],
        "cand2_terracottaOchre": ["#edd5bf", "#d9a477", "#bd6f3b", "#8c441c"],
        "cand3_oliveSage": ["#d5e1cf", "#9ebb94", "#658e5b", "#395e32"],   // reserved — unreached in v1 4A/legacy derivation
        "cand4_dustyPlum": ["#dfd0df", "#b795b7", "#895f8a", "#5c375e"],   // reserved — unreached in v1 4A/legacy derivation
      }
    },
    "P3_sequential": {
      "topology": "sequential_share",
      "stops": ["#f4f1ea", "#cfe0db", "#8db6ae", "#4c867e", "#1f534e"]
    },
    "P4_swing_pos": {
      "topology": "directional_swing",
      "stops": ["#f6efe4", "#e7c697", "#d2904c", "#a85420", "#6e2d10"]
    }
  },
  "contextLenses": {
    "permits": {
      "demolition": "#7a2039",
      "new_construction": "#c4841d",
      "renovation": "#475569",
      "express_easy": "#94a3b8"
    },
    "parcelClasses": {
      "single_family": "#8fa89b",
      "flat_2_6": "#d4b483",
      "condominium": "#a89bb3",
      "multifamily_7plus": "#c48a78",
      "commercial_mixed": "#c99c63",
      "institutional_exempt": "#c5ccd0",
      "vacant_special": "#ddd9cf",   // merged by design with special_unclear (one legend entry)
      "special_unclear": "#ddd9cf"
    },
    "unitBands": {
      "single_family": "#8b9fb4",
      "three_flat": "#b7a44a",
      "duplex": "#c295a0",
      "band_4_6": "#6e5a4a",
      "band_7_12": "#4f7942",      // reserved — 0 rows in v1 (defect-2 reclassification)
      "band_13_30": "#3e5e8c",     // reserved — 0 rows in v1
      "band_31_50": "#7a5c2e",     // reserved — 0 rows in v1
      "band_51plus": "#3f3a35"     // reserved — 0 rows in v1
    },
    "violations": {
      "ring2020p": "#b91c1c"
    }
  },
  "lineWeights": {
    "parcelEdgePx": 0.35,
    "streetLocalPx": 0.8,
    "streetArterialMinPx": 1.8,
    "streetArterialMaxPx": 4.0,
    "precinctBoundaryPx": 2.2,
    "precinctRecutDashPx": 1.2,
    "wardOuterBoundaryPx": 3.0
  },
  "typography": {
    "serif": ["Newsreader", "Georgia", "serif"],
    "sans": ["Inter", "system-ui", "sans-serif"],
    "mono": ["JetBrains Mono", "ui-monospace", "monospace"]
  }
}
```

### 2.1 Token Orthogonality & Ratio Validator Contract (`scripts/validate_tokens.py`)
`validate_tokens.py` MUST exit non-zero if any of these six invariants fail:
1. **Zero Chromatic Chrome/Data Overlap**: `(hex(chrome) ∪ hex(status)) ∩ (hex(politicalRamps) ∪ hex(contextLenses)) == ∅` over chromatic entries (achromatic `#ffffff` exempted by design for hover casing / glyph halo / street fill / map paper, each required to pair with a dark inner keyline where overlaid on data fills).
2. **Boundary Hierarchy Ratio**: `lineWeights.precinctBoundaryPx / lineWeights.parcelEdgePx >= 5.0` (accepts the `~10 m` source-layer offset without implying alignment error).
3. **Ward Envelope Dominance**: `lineWeights.wardOuterBoundaryPx > lineWeights.precinctBoundaryPx`.
4. **WCAG AA Text Contrast**: Contrast ratio `>= 4.5:1` for `surfaces.inkPrimary` on `surfaces.canvas`, `surfaces.panel`, and `surfaces.mapPaper`; `>= 4.5:1` for `chrome.activeText` on `chrome.activeFill`; `>= 4.5:1` for `status.unofficialInk` on `status.unofficialFill`. The ratio MUST be computed with the WCAG 2.x relative-luminance formula (sRGB linearization, `L = 0.2126R + 0.7152G + 0.0722B`), rounded to 2 decimals — `unofficialInk`/`unofficialFill` clears 4.5 by only 0.36 (4.86), so no conformant-but-different implementation may be substituted.
5. **Ramp Topology Tagging**: Every key under `politicalRamps` declares an explicit `topology` in `{"diverging_split", "plurality_margin", "sequential_share", "directional_swing"}`.
6. **Zero Raw-Red Leak**: `#c62828` and `#d62728` do not appear anywhere in `public-ledger.tokens.json`.

---

## 3. Declarative Contest & Lens Registry Contracts (TypeScript Interfaces)

```typescript
export type MetricTopology =
  | 'diverging_split'
  | 'plurality_margin'
  | 'sequential_share'
  | 'directional_swing';

export type EpistemicStatus =
  | 'OFFICIAL'
  | 'UNOFFICIAL_2026'
  | 'LEGACY_2019'
  | 'ESTIMATE_ACS'
  | 'ESTIMATE_DERIVED';   // e.g. 4A vote-share arithmetic estimates

export type RampId =
  | 'P1_diverging'
  | 'P2_plurality'
  | 'P3_sequential'
  | 'P4_swing_pos';

export interface CalloutSpec {
  id: string;
  wardPrecinct: number;         // e.g. 44002
  anchorLonLat: [number, number];
  offsetPx: [number, number];
  headline: string;             // concise 3-6 words
  detail: string;               // 1 sentence with figure
  sourceCitation: string;       // e.g. "w44_precinct_master.csv :: bch_2024_yes_pct"
}

export interface ContestSpec {
  id: string;
  label: string;
  shortLabel: string;
  group: '2026_primary' | '2024_general' | '2023_municipal' | 'legacy_2019' | 'swing' | 'acs_context';
  sourceTable: string;
  column: string;
  leaderColumn?: string;        // required when topology === 'plurality_margin'
  marginColumn?: string;        // e.g. 'gap_pp'
  topology: MetricTopology;
  rampId: RampId;
  hinge?: number;               // e.g. 50.0 for P1_diverging
  breaks: number[];             // fixed round thresholds; Jenks banned on n=21
  domainWindow: [number, number];
  unitSuffix: '%' | 'pp' | '$';
  status: EpistemicStatus[];    // array: e.g. 4A = ['ESTIMATE_DERIVED', 'UNOFFICIAL_2026']
  leaderHueMap?: Record<string, 'cand1_slateTeal' | 'cand2_terracottaOchre' | 'cand3_oliveSage' | 'cand4_dustyPlum'>; // plurality_margin: maps real leader names to candidate hues
  excludedPrecincts?: Array<{ wardPrecinct: number; reason: 'OUTSIDE_4A' }>;
  caveatPrecincts?: Array<{ wardPrecinct: number; flag: string; note: string }>;
  editorialCallouts: CalloutSpec[];
}

export type CompositingMode =
  | 'glyph_overlay'
  | 'semantic_zoom_xray'
  | 'split_compare';

export interface LensSpec {
  id: string;
  label: string;
  version: 'v1' | 'v1.1';
  compositingMode: CompositingMode;
  minZoom?: number;             // e.g. 14.5 for parcel x-ray
  temporalConfig?: {
    minYear: number;            // 2010
    maxYear: number;            // 2026
    defaultWindow: '1y' | '3y' | 'cumulative';
    dateField: string;          // 'issue_date' (CSV has no issue_year; the year is ETL-derived as substr(issue_date,1,4))
  };
  subModes?: Array<{ id: string; label: string; attribute: string }>;
  caveatSources: string[];      // e.g. ['unit-count-census.csv', 'pin10-collision-register.csv']
}

export interface PublicLedgerAppState {
  activeContestId: string;
  activeContextLensId: string | null;   // v1 invariant: at most ONE context lens active
  parcelSubMode: 'class_bucket' | 'unit_band';
  compareContestId: string | null;
  scrubberYear: number;                 // 2010..2026
  scrubberWindow: '1y' | '3y' | 'cumulative';
  showExpressPermits: boolean;          // default false
  hoveredPrecinctId: number | null;
  lockedPrecinctId: number | null;
  zoomMode: 'ward' | 'parcel_xray';
}
```

### 3.1 Topology-to-Ramp Integrity Rule
- `diverging_split` MUST pair with `P1_diverging` and `hinge: 50.0`.
- `plurality_margin` MUST pair with `P2_plurality` and define `leaderColumn` + `marginColumn`.
- `sequential_share` MUST pair with `P3_sequential`.
- `directional_swing` where `min(values) >= 0` MUST pair with `P4_swing_pos` (never `P1_diverging`).

---

## 4. MapLibre GL Layer-Stack Z-Order Specification

Layers render strictly bottom-to-top to preserve the **Three-Plane Map Sandwich**:

| Z | MapLibre Layer ID | Source | Type | Zoom Range | Paint / Opacity Rule |
|---|---|---|---|---|---|
| 1 | `bg-paper` | — | `background` | `0–22` | `#ffffff` |
| 2 | `water-lake-michigan` | `basemap` | `fill` | `0–22` | `#dce7ee` |
| 3 | `parks-open-space` | `w44-streets` (`parks`) | `fill` | `11–22` | `#dfe6da` |
| 4 | `out-of-ward-mask` | `precincts` (inverted M4) | `fill` | `10–22` | `#edeae3`, `fill-opacity: 0.82` |
| 5 | `precinct-political-fill` | `precincts` | `fill` | `10–22` | `fill-color` by `ContestSpec`; `fill-opacity`: `0.82` at `z<=14.5` → `0.16` at `z>=15.5` (when parcel lens or x-ray active, per D2 §3 Mode 2); non-locked dimmed to `0.45` |
| 6 | `precinct-outside-4a-fill` | `precincts` | `fill` | `10–22` | `#ebe8e1` when contest is `schoolboard_4a` and precinct ∈ `{44003,44009,44012}` |
| 7 | `parcel-fabric-fill` | `w44-parcels` (PMTiles) | `fill` | `13.8–22` | Archival `class_bucket` or `unit_band` fill; `fill-opacity`: `0.0` at `z<=14.5` → `0.88` at `z>=15.5` (or explicit toggle) |
| 8 | `parcel-unknown-hatch` | `w44-parcels` (PMTiles) | `fill` | `13.8–22` | Canvas-generated 45° `#8a857c` pattern over `#e6e3dc` when `parcelSubMode === 'unit_band'` and `unit_band === 'UNKNOWN'` (`2,736` rows) |
| 9 | `parcel-edge-hairline` | `w44-parcels` (PMTiles) | `line` | `14.0–22` | `#b8b2a6`, `line-width: 0.35 px` |
| 10 | `streets-local` | `w44-streets` (PMTiles) | `line` | `12.5–22` | `#dad5cc`, `line-width: 0.8 px` |
| 11 | `streets-arterial-casing` | `w44-streets` (PMTiles) | `line` | `11–22` | `#cfc9be`, `line-width`: interpolate `1.8→4.0 px` (matches `lineWeights.streetArterialMaxPx`) |
| 12 | `streets-arterial-fill` | `w44-streets` (PMTiles) | `line` | `11–22` | `#ffffff`, `line-width`: interpolate `1.0→3.2 px` |
| 13 | `precinct-boundary-line` | `precincts` | `line` | `10–22` | `#161614`, `line-width: 2.2 px` (`6.29×` parcel edge); inner `1.2 px` dashed `4 3` `#57534e` on recut precincts (`44004`, `44008`) |
| 14 | `ward44-outer-boundary` | `ward-boundary` | `line` | `10–22` | `#161614`, `line-width: 3.0 px` |
| 15 | `precinct-hover-and-lock` | `precincts` | `line` | `10–22` | Hover: `3.0 px #ffffff` casing + `1.8 px #161614`; Click-locked: `2.5 px #2563eb` beacon |
| 16 | `permits-temporal-glyphs` | `permits` | `symbol` / `circle` | `11.5–22` | Filtered by `scrubberYear` + `scrubberWindow`; SVG sprites for demolition diamond (`#7a2039`), new-construction circle (`#c4841d`), renovation micro-dot (`#475569`) |
| 17 | `transit-cta-pills` | `transit` | `symbol` | `11.5–22` | Quiet dark-ink (`#27272a`) rounded `L` station pills + white label text (in-ward `4` rail stations; bus stops optional `z>=15`) |
| 18 | `labels-and-callouts` | `streets` / `precincts` / `callouts` | `symbol` | `11–22` | Haloed (`1.5 px #ffffff`) street names (`z>=14.0`), subtle centered precinct numbers (`01–21`, fading `z14.2→15.0`), and 2–3 direct-on-map NYT annotations |

---

## 5. Deterministic ETL & Static Asset Contract

### 5.1 Input → Output Artifact Map & Size Ceilings
| Output Artifact | Inputs Joined / Filtered | Expected Cardinality & Schema Guarantees | Hard Size Ceiling |
|---|---|---|---|
| `site/data/precincts.geojson` | `M1`/`M2` + `w44_precinct_master.csv` + `w44_schoolboard_4a_precincts.csv` + `swing_bch_to_surcharge.csv` + `w44_acs_precincts.csv` + `w44_factions.csv` | `21` features; `ward_precinct` key (`44001`–`44021`); 6dp coordinates; sorted JSON keys; null (never `0`) on `44003/44009/44012` 4A fields; `turnout_*` fields DERIVED as `ballots_*/reg_*` (never stored upstream; expected `flag_2026_ballots_gt_registered == Y` only on `44008`); per-contest geometry era: contests dated `geom_gen_2023_24` bind M1 polygons, contests dated `geom_gen_2026` bind M2 polygons (both geometry sets carried as properties; no 2019-legacy join in v1); `4A` source table has 4 `#` comment lines that the ETL MUST skip | `<= 250 KB` |
| `site/data/contests.json` | `w44_precinct_master.csv` + `4A` + `swing` + `acs` | Complete `ContestSpec[]` array + precomputed 21-precinct rug ticks + ward summary stats; zero Jenks breaks | `<= 60 KB` |
| `site/data/permits-2010-2026.geojson` | `attribution/captures/e5-permits-ward44.csv` (18,336 rows; `issue_date` span 2006–2026) | Filtered to `substr(issue_date,1,4)` in `2010..2026` (15,766 rows) AND non-blank `latitude`/`longitude` (15,690 emitted; 76 blank excluded); `permit_type` mapping (normalize ASCII-hyphen match; `PERMIT – EXPRESS PERMIT PROGRAM` carries an EN DASH): `WRECKING/DEMOLITION→demolition`, `NEW CONSTRUCTION→new_construction`, `RENOVATION/ALTERATION→renovation`, `EASY PERMIT PROCESS`+`EXPRESS PERMIT PROGRAM→express_easy`, `SIGNS`+`ELEVATOR EQUIPMENT`+`SCAFFOLDING`+`REINSTATE REVOKED PMT`+remainder→`other`; `wp` derived by point-in-polygon assignment of (`latitude`,`longitude`) onto M2 ward-44 precinct polygons; `addr` = `{street_number} {street_direction} {street_name}` (trim, drop blanks); compact properties (`id`, `y`, `c`, `cost`, `addr`, `wp`); all `contact_*_name` fields dropped (zero contact PII) | `<= 2.5 MB` |
| `site/tiles/w44-parcels.pmtiles` | `n4-parcels-ward44.geojson` + `map-fabric/parcel-master.csv`, joined on `poly_id` (unique 5,230 both sides — NEVER on `ward_precinct`, which is `int` in the GeoJSON and `string` in the CSV; cast once at the ETL boundary) | `5,230` parcel polygons; carries `poly_id`, `pin10`, `ward_precinct`, `class_bucket`, `unit_band`, `band_source`, `viol_count_2020p`, `assessment_unknown`; `unit_band == "UNKNOWN"` = `2,736` (`52.3%`); coordinates rounded to 6dp as a float-round ETL step | `<= 3.0 MB` |
| `site/tiles/w44-streets.pmtiles` | `map-fabric/streets-v1/streets.geojson` + `P6-parks-2016-ward.geojson` | Ward 44 + context buffer street centerlines (class-weighted) + park polygons | `<= 1.0 MB` |
| `site/data/transit.geojson` | `tables/w44_transit_points.csv` (442 rows) | `118` rows where `lower(in_ward) == 'true'` — string-match, values are `'True'`/`'False'` strings, never a boolean cast (`4` rail: Addison/Belmont/Southport/Wellington; `114` bus) | `<= 30 KB` |
| `site/data/provenance-manifest.json` | All frozen input shas + `pin10-collision-register.csv` (49) + `unit-count-census.csv` (3) + `unknown-by-band-source.csv` (7) + `violations-unmatched-2020p.csv` (101) | Exact sha256/git-blob pins, vintage strings, and completeness caveat counts; zero `generated-at` timestamp so builds are byte-identical | `<= 40 KB` |

### 5.2 Toolchain & Version Pins (Phase 0 first action)
- **PMTiles writer**: pin the exact tool at Phase 0 start (`tippecanoe` version X with declared flags, or the `pmtiles` NPM/Python writer version Y) — the determinism digest MUST cover `site/tiles/*.pmtiles` as well as `site/data/*`.
- **NPM surface**: `react`, `vite`, `maplibre-gl`, `pmtiles`, and `componentry` (and all transitive top-level deps) pinned to exact versions in `package.json`; the version list is recorded in `site/data/provenance-manifest.json` so the bundle is reproducible.
- **Size ceilings** (`<= 250 KB` / `<= 60 KB` / `<= 2.5 MB` / `<= 3.0 MB` / `<= 1.0 MB` / `<= 30 KB`) are targets verified at first build; a breach is remediated by quantize/property-whitelist tuning, and the 12 MB deploy ceiling is the only hard falsifier floor.

### 5.3 GitHub Pages Deployment & Boundary Contract
- **Deploy Target**: Static Vite/React build emitted to `/docs` (with `.nojekyll`) or `gh-pages` branch; total site payload **`<= 12 MB`**; **`attribution/captures/` (427 MB) strictly excluded** from deploy payload.
- **No Fragile External Tile Dependency for Ward 44 Core**: All Ward 44 polygons, parcels, streets, parks, transit, and permits are served directly from `site/data/` and `site/tiles/*.pmtiles` inside the Pages bundle.
- **Public vs. Internal Separation**:
  - **The Public Ledger (`site/`)** = **PUBLIC EDUCATIONAL ECOSYSTEM**. Contains ZERO owner names, ZERO donor/contributor names, ZERO `nodes.csv`/`edges.csv`/`register.csv` attribution data, and ZERO contact names from `e5-permits-ward44.csv`.
  - **`CHARGE-W44-SITE-v2.md` (`maps/site/`)** = **INTERNAL-ONLY `file://` Investigator** (43,767-node linkage graph + dossier). Never hosted or merged into `site/`.
