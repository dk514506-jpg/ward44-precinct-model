# HANDOFF — Ward 44 electoral model campaign
Written: 2026-11-23, session pause by principal (no generation until return).
Campaign root: /home/greenknight/ward44-model (git, synced to private GitHub
repo: github.com/dk514506-jpg/ward44-precinct-model — push at every stage close).

## WHO / ROLES (do not reopen)
- Principal: Dallas (Discord "DallyBob"). Messaging role of orchestrator = EDITORIAL ONLY.
- Campaign: Kalen Luciano for 44th Ward Alderperson 2027 (kalenfor44.com; democratic
  socialist; FIVE PLANKS, EQUAL WEIGHT, ruled 2026-11-23: housing/upzoning, safe streets,
  people-powered govt, public safety non-police, anti-corporate/public financing).
- Seat lane: `cmd -p --yolo --tools-all -m deepseek/deepseek-v4.1-flash` (GOAT billing);
  sessions PERSISTED (no --no-session) so cost is measurable; probe-before-dispatch.
- Python: ~/miniconda/bin/python (numpy/pandas/geopandas 1.2.0/folium 1.0.0 installed).

## STAGE STATE (all closed stages committed + tagged)
0 charter · 1 geography (3 precinct geometry generations! M1 2023-24, M2 2025-,
  M3 legacy 2013-22; W44 pct 4/8 recut in M2, keys unchanged) · 1b legacy->2023
  crosswalk (area-overlap, 73 rows) · 2 election returns (13 files; E8=2026 ENR
  74MB fixed-width; ENR contest ids = form ids MINUS 10) · 2b BCH PDF (precinct
  Yes/No ABSENT from official PDF — turnout columns valid) · 2c 2026 measures
  extracted (6 questions + school board + turnout; UNOFFICIAL until proclamation;
  W44 pct8 reg/ballots anomaly 736/1220) · 2d BCH precinct POST via BoE results
  form (51.3% W44 Yes) + verbatim question texts · 4 ACS 2024 block groups
  (53 BGs, 23 tracts; B08201/B25031 not published at BG level = declared gaps;
  Census API key at ~/.census_api_key, NEVER commit) · 5 municipal signals
  (311/crime/permits/bike/assessor 18,003 parcels/affordable) · 6 institutions
  (41 orgs, verbatim boundaries; 5 of 12 LVCC branches dissolved; ELVN absorbed
  Hawthorne+Triangle 2025-05) · 7 FOLD (w44_precinct_master.csv 21x92, w44_acs_
  precincts, w44_signals, w44_institutions, w44_factions; maps/render_map.py) ·
  7b Layer C strawman (6 factions A-F; ACCEPTED WITH NAMED RESIDUALS: Safe-Streets
  crime-proxy blur + unverified PASS-2 cell separations) · 7c OSM transit overlay
  (442 pts, 118 in-ward) · 8 parcel-detail prototypes (parcels 77tz-riq7 2021
  polygons, 5,230 in-ward, PIN10 join 98.4%, aggregate R5 to pin10 first) · 8b
  class translation (54 codes -> 8 plain buckets from hashed official doc;
  value_per_m2; single-panel statics p8b_*; f8_value_per_m2.png; interactive).
- ALSO: swing analysis (BCH 51.3% vs surcharge 77.6% = mechanism split; renter
  share correlates r=+0.82 with BCH Yes); map bundles 1-3 zipped in deliverables/.
- KEY DATA RULES (charter, CHARTER.md): no seat chooses sources (scout -> manifest
  lock -> retrieve -> gate -> commit); gaps declared never backfilled; legacy
  geography never silently joined; 2026 = UNOFFICIAL until proclamation (re-check
  https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-11/Proc-2026-11-03.pdf);
  orchestrator writes no code/cards (analysis seats); per-seat cost from session
  ledger at gate.

## OPEN ITEMS (the owed sequence)
1. DESIGN-REFERENCE RESEARCH (principal wants better cartographic inspiration as
   reference standard before production: county parcel-viewer aesthetics, Chicago
   Clerk ward maps, OSM Carto styles, election-map minimalism). Orchestrator
   researches and PROPOSES house style; principal ratifies.
2. ALIGNMENT DIAGNOSIS (principal saw streets/lots misaligning with precincts):
   hypothesis A = 2021 parcel vintage vs 2022-remap precinct boundary drift
   (charter rule 3 made visible); hypothesis B = CRS/precision offset parcel vs
   OSM streets. Diagnose with corner-residual overlay BEFORE any production run.
3. INTERACTIVE DELIVERY: 3.3MB prototype_interactive.html failed to load for
   principal (Obsidian import suspected; verify standalone-browser render too —
   structural check only so far). Options: GitHub Pages on the repo / direct link.
4. PRODUCTION RUN (21 precincts + final interactive) = FIRST FORMAL CHARGE:
   full charge anatomy per charge-authoring-and-gate skill (front matter, pin gate
   charge_pins.py + pasted receipt, acceptance with named falsifiers incl. all-21
   render + PIL + sampled vision, defect ledger). Blocked on items 1-2.
5. TARGET SHEET: precincts ranked by persuadability x mobilization x reachability
   x cost; default equal weighting; principal may re-weight. Inputs all exist
   (master table, factions, swing, institutions, signals, transit). Produces the
   per-precinct reason column. Last artifact of the pipeline.
6. Polling-place overlay: GAP declared (no public current city layer; BoE 403s).
   Unblock: campaign-supplied list (best) or FOIA. Overlay when sourced.
7. Layer C strawman awaits principal editorial markup (deliverables/layer-C-strawman.md).

## RECOVERY (fresh session, pure file-read)
- cd /home/greenknight/ward44-model && git log --oneline | head -30 (13+ tags
  stage-0-charter ... stage-8b area; repo pushed through pause commit)
- Read CHARTER.md + ledger.md (complete stage history incl. all rulings).
- Session search this session id for context if needed.
- Seats: resolve model id vs LIVE catalog (cmd --list-models) at dispatch; smoke
  probe 'Reply SMOKE-OK' before rosters; manifest sha in dispatch commit.
- Census API key handling: env var only, redaction grep at every gate.

## PRINCIPAL CONVENTIONS (briefed style)
- Reports: outcome+decisions, not play-by-play; REVIEWED vs STAGED labeled;
  costs from ledgers never estimated; maps attached as MEDIA: paths (Discord
  renders PNGs; zips do NOT work for his Obsidian; individual PNGs do).
- Staging discipline is non-negotiable to him: demarcate every stage, no
  willy-nilly fetching; every artifact manifest-line + gate behind it.
