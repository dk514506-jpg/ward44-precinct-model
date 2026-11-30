# HANDOFF-2026-11-29-HOUSE-STYLE — resume prompt for a fresh session

Written: 2026-11-29, session pause by principal. Repo:
/home/greenknight/ward44-model (git, private GitHub
github.com/dk514506-jpg/ward44-precinct-model, pushed through de0de58,
working tree clean).

## YOU (fresh session) — start here, in order

1. cd /home/greenknight/ward44-model && git log --oneline | head -8
2. Read PROGRESS-2026-11-29-MAP-LANE.md (state of record, forward+backward)
3. Read THIS file. Do not ask the principal where things stand — it is
   all below and in the two files above.

## THE TASK (principal-owned decision, research is orchestrator work)

Design-reference research → PROPOSED HOUSE STYLE → principal ratifies.
This is 11-23 open item #1 and the LAST gate on the production map run
(#4). It is ORCHESTRATOR RESEARCH, not a seat charge: no dispatch, no
charge authoring, nothing staged for later launch. Web research via the
permitted retrieval tools (web_search/web_extract); screenshots of
reference maps via the browser if useful. The editorial layer belongs
to the principal — the proposal is a STRAWMAN with named options, never
a recommendation.

### What the principal asked for (ledger.md l.211-213, verbatim intent)

"Principal wants better cartographic design inspiration as a reference
standard (candidate leads: county parcel-viewer UIs, Chicago Clerk ward
maps, OSM carto styles, election-map minimalism)."

### Method (mechanical, enumerated)

1. SURVEY the four named lead families (+ adjacent, only if cheap):
   - Cook County parcel viewer / assessor map UIs (aesthetics worth
     stealing: parcel-edge weight, hover information, lot shading)
   - Chicago Clerk / Board of Elections current ward + precinct maps
     (the official look our render will sit beside)
   - OSM Carto basemap styles (line hierarchy, label halo discipline,
     zoom-dependent density)
   - Election-map minimalism (firebreather/monkey-cage tradition,
     NYT/538 choropleth conventions: sequential palettes, boundary
     weight discipline, label hierarchy, small-multiple plates)
2. EXTRACT concrete style PARAMETERS from each family (palette hex
   values or named schemes, line weights by layer, label hierarchy,
   choropleth scheme + class breaks, basemap treatment: none/OSM/
   light-gray, legend layout, plate dimensions).
3. COMPARE against what exists on disk: maps/render_map.py (the current
   de-facto style), the stage map bundles (deliverables/
   ward44-maps-bundle-{1,2,3}-2026-11-23.zip unzipped views),
   map-fabric/exports/plates/*.png (5 fabric plates at 3600x2400),
   prototype_interactive.html (3.3MB folium).
4. AUTHOR deliverables/house-style-proposal.md — STRAWMAN with 2-3
   NAMED style options, each with: the concrete parameter set, a
   "what changes vs today" delta list, and a one-line persona for each
   ("assessor-desk", "night-of", "cartographer-neutral"). Cite the
   reference family each parameter comes from. No ranking of the
   options — the principal picks or amends.
5. PRESENT to the principal for ratification. Nothing renders under a
   new style until he picks one.

### Constraints (do not relearn)

- Orchestrator messaging = EDITORIAL ONLY; this research output is a
  strawman, the RATIFICATION is his.
- No seats dispatched for the research (it is retrieval + judgment in
  the orchestrator session — precedent: knowledge-map audit 11-28).
- The production run afterwards is the FIRST FORMAL CHARGE (full charge
  anatomy, sha pin, acceptance falsifiers) and needs the principal's
  dispatch order — staging never launches.
- Cmd/GOAT (deepseek-v4.1-flash class) is the DEFAULT seat lane for
  anything later dispatched; opencode only when the principal names it.
- Python: ~/miniconda/bin/python (geopandas/matplotlib/folium present).

## STATE CONTEXT (what the new style must serve)

- The production run renders 21 precincts + a final interactive from
  w44_precinct_master.csv + the map-fabric parcel-master.csv (5,230 rows,
  post-defect-2 grain: UNKNOWN 52.3% — the style must render UNKNOWN
  honestly, gray-not-hidden).
- Alignment diagnosis (map-fabric/alignment/close-alignment.md):
  ~10 m directionless source-layer offset is ACCEPTED as a render
  caveat; no rebuild. Style note: at ward/precinct zoom the parcel
  fabric may read slightly loose against precinct lines — the chosen
  style should NOT draw parcel edges and precinct boundaries at
  visually equal weight, or the 10 m gap reads as an error.
- 2026 election figures are UNOFFICIAL until proclamation
  (re-check cboeprod.blob.core.usgovcloudapi.net/prod/2026-11/
  Proc-2026-11-03.pdf) — any render labeling discipline must carry
  UNOFFICIAL on 2026-derived choropleths.

## DONE CONDITION

house-style-proposal.md delivered (2-3 named options, parameters +
deltas + personas), presented to the principal, ratified option
recorded in ledger.md + this file's successor. Then (on his order) the
production-run charge gets authored.
