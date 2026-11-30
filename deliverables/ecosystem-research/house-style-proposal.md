# HOUSE-STYLE PROPOSAL — STRAWMAN (W3 SYNTHESIS)
STATUS: COMPLETE. Charge: CHARGE-ECOSYSTEM-RESEARCH-v1 Phase 2. 3 named options, UNORDERED,
NO RANKING — the principal picks. Each parameter cites its source family; nothing is asserted
without one.

SOURCE KEY: PV=parcel-viewer UIs | CB=Clerk+BoE official maps | OSM=OSM Carto |
EM=election-map minimalism | REF=refero DESIGN.md pull | RTC=realtimecolors export |
CMP=componentry.dev | BOS=bookofshapes.com | ML=MapLibre GL | PMT=PMTiles | REG=W1 tool register.
"today" = maps/render_map.py (bivariate, hatched tan UNKNOWN, black precinct 1.6) +
maps/prototype_interactive.html (folium/Leaflet, Okabe-Ito parcel fills, white parcel edge 0.25).
Fetched pins: REF Intercom "Warm cream editorial" https://styles.refero.design/style/12255b63-e506-4bc1-a4cd-d05487de32f3 ;
REF Linear "midnight precision instrument" https://styles.refero.design/style/90ce5883-bb24-4466-93f7-801cd617b0d1 .

SHARED HARD CONSTRAINTS (bind ALL three options; violating any = FAIL):
- UNKNOWN renders gray-not-hidden in every option — solid grey or grey hatch, outside every data ramp [today, plan].
- Parcel edges and precinct lines are NEVER at visually equal weight (the accepted ~10 m source offset) [plan, CB].
- UNOFFICIAL label discipline carries on every 2026-derived choropleth until proclamation [plan, EM].

## OPTION A — "ASSESSOR'S DESK"   persona: assessor-desk (a clerk answering a counter question)
- Palette: canvas #faf9f6, surface #f1eee9, hairline #dedbd6, ink #111111, secondary #414141 [REF Intercom];
  accent navy #1f3a5f reserved for active state only [CB]; parcel categorical = Okabe-Ito 8 [PV, today].
- Line weights by layer: parcel edge 0.25 px white [today prototype]; street class-weighted 0.9–5.0 #555 [OSM];
  precinct boundary 1.6–2.8 black, always heavier than parcel edge [CB, plan]; transit markers 9–52 pt [today].
- Label hierarchy: street names 5.4 pt serif; precinct ids 6 pt mono; plate title 16 pt serif [REF, OSM].
- Choropleth scheme + breaks: cream→navy sequential, 5 Jenks classes on 21 precincts; UNOFFICIAL tag on every
  2026 layer [EM, CB]; parcel UNKNOWN = solid #d9d9d9, no hatch [today].
- Basemap: OSM Carto muted-light streets; labels only at zoom >= 14 [OSM].
- Legend layout: full-width bottom band, 7 columns, frame-free [today render_stage8b; PV].
- Plate dimensions: 3600x2400 px (12x8.5 in @300 dpi), PNG [today plates].
- Layer-toggle affordances: left rail of labelled checkboxes with live counts [PV, REG Chicago Data Portal].
- Hover/tooltip: cream card, hairline border, 2-line key/value (PIN, class, units, vintage) [REF].
- Timeline scrubber: ledger rule with year ticks 2010–2026, drag handle, mono year readout [RTC, REG].
- Transition states: 150 ms crossfade on layer toggle; 0.8 s staged load on a grey skeleton [CMP].
- Dark/light mode: light default; dark inverts canvas to #161718 and keeps the navy accent [REF Linear surfaces].
- WHAT CHANGES VS TODAY: adds accent+surface system (today has none); parcel UNKNOWN becomes solid not hatched;
  precinct lines stay heavier than parcels; single bottom legend replaces the bivariate inset matrix; adds year scrubber.
- CHASSIS IMPLICATION (principal owns): MapLibre GL + static HTML on GitHub Pages, PMTiles for parcels [ML, PMT].

## OPTION B — "NIGHT-OF"   persona: night-of (a results-room reader at 11 pm)
- Palette: canvas #08090a, surfaces #0f1011/#161718/#23252a, text #ffffff/#d0d6e0/#8a8f98 [REF Linear];
  single accent #e4f222, semantics #27a644/#eb5757/#02b8cc [REF Linear].
- Line weights by layer: parcel edge hairline 0.5 px #23252a [REF Linear]; street 0.9–5.0 #383b3f [OSM];
  precinct boundary 2 px #d0d6e0, never equal to parcel [EM, plan]; markers 0.5 px inset glow [REF].
- Label hierarchy: Inter 400–510, tight tracking −0.011 to −0.022 em; mono for ids [REF Linear].
- Choropleth scheme + breaks: dark ramp #0f1011→#02b8cc, 5 equal-interval vote-share classes; UNOFFICIAL
  badge in #eb5757 [EM, REF]; parcel UNKNOWN = #62666d grey, never hidden [plan].
- Basemap: near-black vector basemap, streets only, no labels under data [OSM, ML].
- Legend layout: right glass rail, hairline border, sticky [REF Linear card].
- Plate dimensions: 3600x2400 px, dark export variant [today plates].
- Layer-toggle affordances: magnetic-dock menu, hover-expand [CMP].
- Hover/tooltip: dark #161718 card, 1 px #23252a border, no shadow [REF Linear].
- Timeline scrubber: neon rail with glowing handle, 2010–2026 [CMP, RTC].
- Transition states: 120 ms ease; layer opacity ramp; loading spinner in accent lime [CMP].
- Dark/light mode: dark default; light mode swaps canvas to #faf9f6 and accent to #1f3a5f [REF, CB].
- WHAT CHANGES VS TODAY: full inversion (today is light print); accent becomes functional not decorative;
  replaces the folium/CDN-Leaflet stack; adds magnetic-dock toggles and a year rail.
- CHASSIS IMPLICATION (principal owns): React + MapLibre GL (componentry/shadcn install path) [CMP, ML].

## OPTION C — "CARTOGRAPHER-NEUTRAL"   persona: cartographer-neutral (a public atlas page)
- Palette: paper #ffffff canvas, ink #1a1a1a, terrain #e8e4dc/#cfc7b8, water #a9c6d9 [OSM, BOS];
  one signal red #c62828 for precinct/emphasis only [CB, today].
- Line weights by layer: parcel edge 0.4 px #b9b2a6 [PV]; street casing+fill 0.8–4.5 #6b6b6b [OSM];
  precinct boundary 2.4 px #c62828, dashed where projected / solid where official, never equal to parcel [CB, plan].
- Label hierarchy: serif display for title and docent; sans for map labels; mono for ids [REF Intercom Serrif].
- Choropleth scheme + breaks: muted earth sequential, 5 quantile classes; hatch /// for UNKNOWN [today];
  UNOFFICIAL as a bordered stamp [EM, plan].
- Basemap: OSM Carto full palette — terrain, water, park — labels always on [OSM].
- Legend layout: inset lower-right card plus a docent key below the fold [CB, REG Chicago Data Portal].
- Plate dimensions: 3600x2400 px, print-safe CMYK-intent export [today plates].
- Layer-toggle affordances: chip row above the map, toggle on/off [EM, CMP].
- Hover/tooltip: neutral white card with 1 px rule and a source line [OSM, REF].
- Timeline scrubber: horizontal ribbon with era bands (pre-war / post-war / recent) [RTC, EM].
- Transition states: 200 ms fade; texture cross-dissolve between eras [BOS].
- Dark/light mode: light default; dark = ink #1a1a1a canvas with muted terrain [REF Linear].
- WHAT CHANGES VS TODAY: keeps grey hatch for UNKNOWN (today already hatches); adds an OSM basemap under the data
  instead of blank paper; adds dashed-vs-solid precinct distinction; era-band scrubber replaces none.
- CHASSIS IMPLICATION (principal owns): MapLibre GL or Reflex pure-Python; bookofshapes SVG textures [ML, REG].

## FALSIFIER SELF-CHECK (Phase-2, two-sided)
- Clause 1 — >= 2 named options: PASS (3: ASSESSOR'S DESK, NIGHT-OF, CARTOGRAPHER-NEUTRAL).
- Clause 2 — every option has full parameter set w/ per-parameter source, a delta list, and a persona: PASS (A/B/C).
- Clause 3 — no ranking anywhere: PASS (options declared UNORDERED; no superlatives, no ordinal preference).
Hard constraints carried in all three: UNKNOWN gray-not-hidden PASS; parcel vs precinct unequal weight PASS;
UNOFFICIAL discipline PASS; chassis named as principal-owned PASS.
