# CHARGE-ECOSYSTEM-RESEARCH-v1
**STATUS: AUTHORED + STAGED 2026-11-29. AMENDED 2026-11-29 per three-body
QA panel (muse-spark-1.3-contributor / muse-ember / glm-5.3 judge):
32 findings adjudicated to 18 patches, ALL FOLDED. NOT DISPATCHED.**
Plan of record: RESEARCH-PLAN-2026-11-29-INTERACTIVE-ECOSYSTEM.md
(supersedes HANDOFF-2026-11-29-HOUSE-STYLE.md scope).
Plan dispatch note superseded: W1+W2 run as two cmd seats per this charge
(plan's "no seat dispatch" line is overridden); orchestrator Phase-3
packaging remains seatless research.

## LANE

- Seat lane: `cmd -p --yolo --tools-all` on GOAT billing.
  Model: deepseek-v4.1-flash (default workhorse). NO `--plan` flag (lane rule).
- Python: `~/miniconda/bin/python` only.
- Web access via permitted retrieval tools; every fetched fact carries its URL.
- Working directory: /home/greenknight/ward44-model. All outputs under
  deliverables/ecosystem-research/. **Reads allowed for all W2-enumerated
  assets plus the sha-pinned inputs; writes allowed only under
  deliverables/ecosystem-research/.**

## PHASES, SEAT ASSIGNMENT, AND SUBAGENT COUNTS

### PHASE 1 — W1+W2 in parallel (TWO SEATS, run simultaneously)
**This phase needs two seats. If only one deepseek-v4.1-flash seat is
available, principal may assign the second seat to another model.**

**Seat 1A — WEB SCOUT (W1).** Deliver `deliverables/ecosystem-research/scouted-tool-register.md`.
1. Deep treatment of the five principal-named leads, each tested against
   its named hypothesis (see plan §W1 table): componentry.dev, realtimecolors.com,
   reflex.dev (the open-source Python framework, NOT the consulting pitch),
   styles.refero.design, bookofshapes.com.
2. Fan-out scouting beyond the leads, minimum coverage: web-map JS libraries
   (MapLibre GL, OpenLayers, Leaflet, deck.gl, kepler.gl), temporal-map/
   timeline tools (TimeSlider patterns, Flourish, Datawrapper), MCP servers
   for GIS/tiles/design tools, self-hosted tile servers (Martin, pg_tileserv),
   Chicago/Cook County open-data portals, digital-humanities map precedents
   (Mapping Inequality class). **W1 minimum coverage also includes
   mapbox-gl-legacy, pm2/tilehuria, and Photogrammar-style precedents
   (plan-named); each gets a register row or a PASS-with-reason.**
3. Register format per tool: name+URL | what it does | ecosystem job it
   could serve (static page / temporal map / docent layer / authoring) |
   integration cost (npm/pip/MCP/API) | license | KEEP/CURIOUS/PASS flag |
   one-line why. KEEP flags must cite which asset from the charge's W2
   enumerated list needs it, roled per the charge's 7-role set
   (parallel-safe: does not depend on W2's output) — a tool no asset
   needs is CURIOUS at most.
4. Falsifier (TWO-SIDED): (a) FAIL if any of the five named leads lacks a
   hypothesis verdict; (b) FAIL if any KEEP flag lacks a named on-disk asset
   or integration cost; (c) FAIL if a PASS flag lacks a reason;
   **(d) FAIL if any tool row lacks name+URL, license, or one-line why;
   (e) FAIL if any fetched fact lacks its URL.**
5. **Deliverable bound: scouted-tool-register max 60 lines total,
   1 line per tool, max 30 tools; FAIL if exceeded.**

**Seat 1B — PURPOSE INVENTORY (W2).** Deliver `deliverables/ecosystem-research/purpose-inventory.md`.
Assign every listed asset a role — one of {static-base | temporal-lens |
choropleth-lens | docent-layer | print-plate | archive | OUT-OF-SCOPE-v1} —
with a one-line reason, or a dignified retirement note:
- maps/render_map.py (c1c1680c051fc95214307bbb7a45ad0b2b1a1fb6)
- maps/prototype_interactive.html (69a5033137c9c8ba3424c7f54a430a6540ab6bbf)
- map-fabric/parcel-master.csv (ef9b02c535b6780b585738565b29ce6f6858df1a; 5,230 rows, UNKNOWN 52.3%)
- tables/w44_precinct_master.csv (9df907cdf9e794be409d6fc759cd83f91cdee8c7)
- map-fabric/exports/plates/*.png (5 plates, 3600x2400)
- deliverables/ward44-maps-bundle-2026-11-23.zip, ward44-maps-bundle-2-2026-11-23.zip,
  ward44-maps-bundle-3-2026-11-23.zip (the unnumbered zip is the first
  bundle; no bundle-1 exists)
- map-fabric/streets-v1/; map-fabric/pin10-collision-register.csv;
  map-fabric/violations-join-detail-2020p.csv;
  map-fabric/violations-unmatched-2020p.csv; attribution/captures/;
  map-fabric/unit-count-census.csv; map-fabric/unknown-by-band-source.csv;
  deliverables/S*-census.md (17 files).
- **W2 records the plan mapping: static-base→static page,
  temporal-lens→temporal map, choropleth-lens→static page lens,
  docent-layer→docent layer, print-plate→archive print, archive→archive,
  OUT-OF-SCOPE-v1→archive retirement.**
Also: 3-minute delivery check on prototype_interactive.html in a standalone
browser context (open item #3): record viewport size, render result, console
errors, and a screenshot path under deliverables/ecosystem-research/ (or
PASS-with-reason if headless capture is unavailable), plus the GitHub Pages
viability note — principal's current hosting preference IS GitHub Pages
unless a better option emerges in the scout register.
Falsifier: (a) FAIL if any enumerated asset lacks a role line; (b) FAIL if a
role is asserted without reading the asset (row counts / file sizes must be
measured, not guessed); (c) FAIL if inventory total != line items of this
corrected list, counted per line; **FAIL if any listed path matches zero
files on disk.**

### PHASE 2 — W3 SYNTHESIS (ONE SEAT)
Dispatches only after Phase 1 both-seats gate PASS. **Phase-1 gate PASS
requires W1 falsifier PASS AND W2 falsifier PASS as judged by the
orchestrator; any partial or FAIL blocks Phase-2 dispatch. Phase-3
orchestrator gating applies the same two falsifier verdicts.** Deliver
`deliverables/ecosystem-research/house-style-proposal.md`:
- STRAWMAN. 2-3 NAMED style options. Each: full concrete parameter set
  (palette hex or named scheme, line weights by layer, label hierarchy,
  choropleth scheme + class breaks, basemap treatment, legend layout, plate
  dimensions) PLUS interactive-specific parameters (layer-toggle affordances,
  hover/tooltip style, timeline scrubber aesthetic, transition states,
  dark/light mode).
- Each parameter cites its source family: one of the four official reference
  families (parcel-viewer UIs / Clerk+BoE maps / OSM Carto / election-map
  minimalism) OR a Phase-1 tool lead (refero DESIGN.md pull, realtimecolors
  export, componentry aesthetic).
- Each option: "what changes vs today" delta list + one-line persona
  ("assessor-desk" / "night-of" / "cartographer-neutral" / an interactive-era
  persona if better). NO ranking — principal picks.
- HARD CONSTRAINTS (violating any = FAIL): UNKNOWN renders gray-not-hidden;
  parcel edges and precinct lines never at visually equal weight (~10 m
  accepted source offset); UNOFFICIAL label discipline on 2026-derived
  choropleths; every option names its chassis implication (React/MapLibre/
  Reflex-class) as a decision the principal owns.
- **Phase-2 falsifier (TWO-SIDED): FAIL if fewer than 2 named options; FAIL
  if any option lacks a full parameter set with per-parameter source
  citation, a "what changes vs today" delta list, or a persona; FAIL if any
  ranking appears.**
- **Deliverable bound: house-style-proposal max 120 lines total, max 30
  lines per style option; FAIL if exceeded.**

### PHASE 3 — PACKAGE + PRESENT (ORCHESTRATOR, no seat)
Orchestrator gates both seat outputs, folds corrections, presents the three
deliverables to the principal together. Ratification, ledger.md recording,
and any production-run charge authoring happen only after his decisions.
The production run is the FIRST FORMAL CHARGE and fires only on his order.

## COSTS + CAPS

- Seat 1A cap: 35 turns. Seat 1B cap: 25 turns. Phase-2 seat cap: 20 turns.
  **Token budgets (OUTPUT/generated tokens per seat): Seat 1A 60k; Seat 1B
  50k; Phase-2 seat 40k — set ~3x the largest measured comparable seat
  (max 21.4k output, opencode ledger); orchestrator
  halts on overrun and records PARTIAL. On turn-cap breach the seat stops
  immediately and records status PARTIAL in its deliverable header; further
  turns are FAIL; the DONE marker appears only in the final charge-level
  close, never from a partial seat.**
- **Total Phase-1 plus Phase-2 spend cap $0.50 DB-truth (sum of per-seat
  usage.costUsd); orchestrator must halt on breach and report.**
- Expected billing: cmd/GOAT (deepseek-v4.1-flash class). Cost read from seat
  ledgers (usage.costUsd), DB-truth. No opencode spend.
- Any second model assigned by principal to a Phase-1 seat bills that seat's
  own lane; record per-seat ledger lines.
- **Max 10 failed fetches per seat; after 3 consecutive failures the seat
  stops probing that lead, records PASS-with-reason, and moves on; FAIL if
  exceeded.**
- **Seats must not paste full file contents into context; cite pin plus
  row-count/size only; FAIL on full dump (the 3.3MB folium HTML and
  5,230-row CSVs are the hazard cases).**

## PIN INTEGRITY

**Pins are git blob hashes verified by `git hash-object <path>`. FAIL if any
pinned asset's git hash differs from its pin; the seat stops and reports the
mismatch before proceeding.**

## TERMINAL MARKER

Terminal marker must appear literally in the final close output AND in
`deliverables/ecosystem-research/CLOSE-ECOSYSTEM-RESEARCH-v1.md`;
FAIL if either is missing.

DONE-ECOSYSTEM-RESEARCH-v1
