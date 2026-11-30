# RESEARCH-PLAN-2026-11-29-INTERACTIVE-ECOSYSTEM
**Status: DRAFT — staged for principal review. Nothing here is dispatched.**
**Supersedes:** HANDOFF-2026-11-29-HOUSE-STYLE.md (that memo's task is folded in
as §3 only; its scope was static-render style research. Principal revised intent
2026-11-29: the research must serve an interactive map *ecosystem*, not one
production render.)

## PRINCIPAL INTENT (verbatim restatement, planning-level)

An ecosystem of interactive maps that build off each other. Users mix and
match **layers** (data) and **lenses** (view modes) over ward data:

1. **Static map page** — base image with user-selected layers stacked on top.
2. **Live interactive rendering** — physical change over time: renovations,
   demolitions, new construction, as a temporal experience.
3. **Purpose: educational tool** — people view Lakeview in historical context
   and situate their own experience of the neighborhood relative to the
   grand scale of social history.

The house-style work is now the **foundations wave** of this larger build, not
the end goal. This plan researches for the ecosystem.

## THE THREE WORKSTREAMS (in dependency order)

### W1 — WEB SCOUT WAVE (breadth first, orchestrator research)
A wave of scouts searching the web for potentially useful websites, tools,
MCP servers, and applications for the ecosystem. Output: a scouted-tool
register, each entry with: what it does, what ecosystem job it could serve,
integration cost (npm/pip/MCP/API), license, and a KEEP/CURIOUS/PASS flag.
Named leads the principal already flagged (research these FIRST, deeply):

| Lead | Ecosystem hypothesis to test |
|---|---|
| **componentry.dev** | Animated React components, shadcn-CLI installable, MCP available. Test: layer-toggle UIs, timeline scrubbers, magnetic docks for layer menus. Does its MCP slot into our authoring loop? |
| **realtimecolors.com** | Live palette-on-real-site previewer. Test: use it to *design* the house palette before committing; export CSS as the seed of the design tokens file. |
| **reflex.dev** | Pure-Python full-stack web framework (open-source Reflex, distinct from the hosted consulting pitch). Test: is Reflex the right chassis for the static map page + layer toggles, vs. plain React/Next or MapLibre+HTMX? Python-native fits our geopandas lane. |
| **styles.refero.design** | 2,000+ AI-readable DESIGN.md design systems + MCP. Test: pull 2-3 candidate house styles (e.g. "old-world broadsheet," "midnight instrument") as ready-made design tokens feeding W3. |
| **bookofshapes.com** | Minimal generative SVG patterns. Test: textures for layer beneath/around maps — historical-era textures, decorative plates, legend backgrounds, section dividers. |

Scout-wave search queries (illustrative, to be expanded): web-map libraries
(MapLibre, mapbox-gl-legacy, Leaflet, OpenLayers, deck.gl, kepler.gl),
timeline/temporal-map tools (TimeSlider, Flourish, Datawrapper timelines),
MCP servers for GIS/tiles, tile-server self-hosting (pm2/tilehuria, Martin,
pg_tileserv), Chicago/Cook County open-data portals, digital humanities
map projects (Mapping Inequality, Photogrammar-style) as precedent and
inspiration.

### W2 — ON-DISK PURPOSE INVENTORY (find a job for everything)
Reframe: not "compare candidates against today's style" but **assign every
existing asset a purpose (or a dignified retirement) in the ecosystem model**.
Inventory + role assignment for at least:

- `maps/render_map.py` — current de-facto style; becomes the static-base
  renderer for the static map page? or superseded?
- `maps/prototype_interactive.html` (3.3MB folium) — also the open item #3
  delivery-check; decide folium vs. rebuild on the W1 chassis.
- `map-fabric/parcel-master.csv` (5,230 rows, grain: UNKNOWN 52.3%) — the
  parcel layer; core of the temporal renovation/demo/construction lens.
- `tables/w44_precinct_master.csv` — precinct choropleth lens (2026 election,
  UNOFFICIAL discipline carried).
- `map-fabric/exports/plates/*.png` (5 fabric plates 3600x2400) — static-page
  base layers / print artifacts?
- `deliverables/ward44-maps-bundle-{1,2,3}-2026-11-23.zip` — stage deliverables;
  content to be re-hosted in the ecosystem or archived.
- `map-fabric/streets-v1/`, census S1/S2 files, `deliverables/S*-census.md`,
  attribution captures, pin10-collision-register, violations files — each gets
  a named ecosystem role (lens, legend note, docent text source) or is
  declared out-of-scope for v1.

Output: `deliverables/purpose-inventory.md` — one line per asset: role in
(static page | temporal map | docent layer | archive).

### W3 — HOUSE-STYLE RESEARCH (folded from the old memo, retargeted)
The old memo's steps SURVEY → EXTRACT → COMPARE → AUTHOR stand, with two
amendments:
1. The parameter set must include **interactive-specific parameters**: layer
   toggle affordances, hover/tooltip style, timeline scrubber aesthetic,
   loading/transition states, dark/light mode — not just static palette,
   line weight, and legend layout.
2. Style candidates now draw from THREE sources: the four official-reference
   families (parcel viewers, Clerk/BoE maps, OSM Carto, election-map
   minimalism) **plus** the W1 named leads (refero DESIGN.md pulls,
   realtimecolors palette exports, componentry component aesthetics).
   Deliverable remains `deliverables/house-style-proposal.md` — STRAWMAN,
   2-3 named options, deltas + personas, NO ranking. Principal ratifies.

## SEQUENCING & GATES

1. W1 + W2 run in parallel (both orchestrator research, retrieval + judgment;
   no seat dispatch — precedent 11-28 knowledge-map audit). W2 informs W1's
   KEEP flags (a tool is only KEEP if an on-disk asset needs it).
2. W3 synthesizes after W1/W2 findings land.
3. **Combined deliverable to principal:** house-style-proposal.md (strawman)
   + purpose-inventory.md + scouted-tool-register.md, presented together.
4. Principal ratifies style AND picks the chassis (W1 decision point:
   Reflex vs alternatives — this is HIS pick, presented as named options).
5. Production run (21 precincts + final interactive) remains the FIRST FORMAL
   CHARGE — authored after ratification, dispatched only on his order.
   Staging never launches.

## CONSTRAINTS CARRIED FROM THE OLD MEMO (unchanged)

- Orchestrator messaging = EDITORIAL ONLY; proposals are straws, ratification
  is the principal's.
- UNKNOWN renders honestly (gray, not hidden) in every candidate style.
- Style must NOT draw parcel edges and precinct boundaries at visually equal
  weight (the accepted ~10 m source-layer offset reads as error otherwise).
- UNOFFICIAL carries on all 2026-derived choropleths until proclamation.
- Python: ~/miniconda/bin/python.
- Costs measured from seat ledgers; model tiering by measurement.

## DONE CONDITION

Combined strawman package delivered and presented; principal ratifies house
style + chassis + asset dispositions; ratification recorded in ledger.md and
this file's successor; production-run charge staged for his dispatch order.
