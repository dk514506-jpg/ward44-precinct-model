---
charge_id: CHARGE-W44-SITE-v2
supersedes: CHARGE-W44-SITE-v1 (three-body panel verdicts at
  charges/_reviews/site-v1/verdict-{architect,engineer,judge}.md; fold at
  FOLD.md; v1 retained as provenance, never dispatched)
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — scope ruled in-session 2026-11-25 (map +
  dossier panel + link-graph explorer; INTERNAL-ONLY posture). Panel verdicts
  folded per convergence protocol; orchestrator rulings recorded in FOLD.md
  with falsify-with-the-principal markers.
addressee seat: single cmd build seat
status: STAGED — NOT DISPATCHED. Awaiting the principal's explicit dispatch
  order and ruling on NQ-1/NQ-2 (v1 buildable without their answers; both
  resolve post-build without rework).
stage: /home/greenknight/ward44-model/maps/site/
model: xiaomi/mimo-v2.6-pro, local `mimo` CLI (piped-stdin brief lane)
cap: 50 turns (panel-prescribed; turn plan G1:8 G2:7 G3:5 G4:10 G5:5 + reserve)

## FROZEN INPUTS (verify every sha FIRST ACTION; mismatch = STOP, report
NOT-DONE. First 16 hex of sha256, verified at disk by the orchestrator and
by all three panel bodies 2026-11-25.)

- 989f6930ae4fed30  verified/stage-1/M1-precincts-2023-2024.zip  (21 precincts, M1 geometry; geometry attribute ward_preci — rename to ward_precinct at join)
- cccea265973d05b5  verified/stage-1/M4-ward44-boundary.geojson
- 56bf77016501732a  tables/w44_precinct_master.csv               (92 cols incl. flag_* Y/N and sbp_2026_* contest-121)
- 6e5f133fcb25e213  tables/w44_signals_precincts.csv
- 2b0836ce72ab3c9a  tables/w44_acs_precincts.csv
- 365b7b13fcc72820  tables/w44_factions.csv
- a89ca175cfee844c  tables/w44_institutions.csv                 (42 rows)
- 9232082a64470c42  tables/w44_transit_points.csv               (442 rows; 118 in_ward=True = 114 bus + 4 rail)
- 94bd5c3188a821bf  attribution/analysis/linkage-graph/nodes.csv   (43,767)
- ba4f00fe8026c1b8  attribution/analysis/linkage-graph/edges.csv   (100,985)
- 303f741a9a5cc110  attribution/analysis/linkage-graph/cluster_geography.csv
- 9e53d207d5461a84  attribution/analysis/linkage-graph/entity_events_yearly.csv
- 67b2c9f936113ed5  attribution/analysis/top20-reductions-v2/top20_cluster_collapsed_v2.csv
- 6e3e0c235a7479a1  attribution/analysis/portfolio-geography/precinct_rollup.csv  (36 in_ward44 rows; join only precinct_id in 44001-44021 — the other 15 are out-of-ward precincts where ward-44 owners hold property)
- 0cddeea38ef22e5d  attribution/analysis/portfolio-geography/pip_audit.csv        (2,345 ASSIGNED / 939 APPROX-BOUNDARY / 758 NOT-ASSIGNED; cluster_id → precinct_id)
- e6463b97a87cadb9  tables/w44_schoolboard_4a_precincts.csv  (contest 128; 18 rows; precincts 3/9/12 absent by design)
- c2734142ca1e7389  tables/swing_bch_to_surcharge.csv        (44004/44008 = APPROX 2025 recut)
- 24775f4d6f53cf45  tables/w44_parcels_stage8.csv            (parcel-level; value_per_m2 source; also pin10→ward_precinct crosswalk, covers all 5,133 cluster pins and all 21 precincts)

> Re-derive every figure below at disk. If one differs, report the measured
> value and the difference. Do not tune to match.

MEASURED BASELINE (orchestrator 2026-11-25, machine-verified; panel
reproduced): nodes 43,767 (OWNER 39,209 / RECIPIENT 2,318 / LICENSE-NAME
1,683 / LOBBYIST 515 / E6-TITLE-ENTITY 42); edges 100,985
(PRACTITIONER-DYAD 96,901 / CLUSTER-CO-ADDRESS 4,042 / NAME-EXACT-WEAK 42).
Edge endpoint schemas: WEAK = N-id→N-id (42/42 resolve); PDYAD target_ref is
an N-id for 96,901/96,901 and source_ref is NEVER a node id (11,414 empty /
12,419 literal ' | ' / 73,068 other text — the practitioner is encoded in
evidence_row_id); CLUSTER-CO-ADDRESS source_ref = address_key, target_ref =
'|'-joined member strings (41,443 tokens, 100% exact entity_string match).
Expected adjacency census after resolution: 42 node↔node + 96,901
owner-event + 4,042 cluster + 41,443 membership links; ~4,505 nodes degree 0.
Rollup: 44019 = $19,806,313.00 / 304 pins / 1,447 owner strings, precinct
rank 1 among 44xxx. Top-20 (owner-scoped, NOT precinct): rank 1 = TAXPAYER
OF $25,393,802.

## PRIMARY OBJECTIVE
Build, under maps/site/, a self-contained static interactive site for the
Ward 44 model: a 21-precinct choropleth map with toggleable data layers, a
per-precinct dossier panel, and a link-graph explorer over the gated linkage
graph. The site must open from `file://` (no server, no CDN, no build
tooling beyond Python stdlib + geopandas/matplotlib already installed). A
site that renders no map, or an explorer over invented graph data, FAILS
regardless of report quality.

## EDGE RESOLUTION (build_site.py must implement exactly this)
- NAME-EXACT-WEAK (42): node(source_ref N-id) --weak--> node(target_ref
  N-id). Distinct dashed/weak visual class; literal label 'WEAK — name match
  only, no identity claim'.
- PRACTITIONER-DYAD (96,901): node(target_ref N-id) with a typed EVENT
  half-edge labelled by the dataset prefix of evidence_row_id
  (ASSESSOR_APPEALS, BOR_DECISIONS, ...). Never invent a second node.
- CLUSTER-CO-ADDRESS (4,042): synthetic address-cluster id `C:<source_ref>`
  --member--> node(entity_string lookup) for each token of
  target_ref.split('|'); each membership link carries its own evidence id.
- Endpoint keys resolved in this order: node_id verbatim; entity_string
  exact match; casefold match for SEARCH only (never merge node types).
  40 entity_string values are duplicated across node ids — the name index
  returns a LIST and search never assumes uniqueness.
- Non-node endpoints (practitioner strings, address_keys) render as typed
  chips ('practitioner — not a graph node', 'address_key — cluster
  hyperedge'), never as new node types, excluded from the 43,767 census.
- Degree-0 nodes (~4,505 after resolution) render an explicit 'no edges in
  gated graph' state — never a phantom neighbor.
- evidence_row_id is an OPAQUE provenance string; there is no evidence
  table in the frozen set, so no hyperlink target may be implied. PDYAD
  evidence displays verbatim with the note 'source row not bundled';
  CLUSTER evidence links to cluster_geography by address_key; WEAK evidence
  shows both node anchors.

## GOALS (dependency order)
- G1 DATA BUNDLE — one `maps/build_site.py` reads the FROZEN INPUTS and
  writes a derived bundle into maps/site/data/ as classic-JavaScript files
  (`window.W44 = {...}` / `window.__W44_GRAPH[n]`): precinct GeoJSON
  (M1 polygons, attribute ward_preci renamed to ward_precinct, joined to
  master/signals/ACS/factions/rollup/4A/swing/parcels-aggregate), transit
  GeoJSON (in_ward=True only, 118 points), ward boundary, graph bundle
  (dictionary-encoded: strings.json + nodes.json + edges.json with
  interned evidence strings; ~9MB expected, 15MB hard ceiling; on overflow
  split by node_id hash into ≤64 numbered classic scripts loaded by
  sequential <script> injection — never per-node files, never fetch),
  lowercase name index (entity_string → LIST of node_ids), and
  data/COLUMN-PROVENANCE.js. If a required column's provenance is missing
  from COLUMN-PROVENANCE the build FAILS.
- G2 MAP VIEW — layer toggles generated from COLUMN-PROVENANCE
  kind=numeric (~112 expected, table-qualified ids like signals.311_rate
  distinct from acs.population_est), each with legend and vintage/status
  string VERBATIM from COLUMN-PROVENANCE.status. Status vocabulary:
  OFFICIAL / UNOFFICIAL 2026 / ESTIMATE(ACS apportioned) /
  ESTIMATE(street-grid) / APPROX (2025 recut) [44004, 44008] / OUTSIDE 4A —
  not data, never zero [3, 9, 12]. Where no source states a vintage the
  label reads 'vintage: not stated in frozen inputs' — inventing one
  FAILS. Swing and value_per_m2 (median over in-ward R5 parcels per
  precinct, minimum 30 parcels, else 'insufficient parcels — not data') are
  explicit layers. Reduction layer from rollup joined ONLY on 44xxx;
  rollup rows without a pip_audit path render 'portfolio figure — precinct
  not assignable', never zero. Transit overlay toggle.
- G3 DOSSIER PANEL — click a precinct: panel shows every joined value for
  that precinct including Y/N flag columns and 4A columns; 4A-scoped
  columns (exactly those from the frozen 4A file) show 'outside Subdistrict
  4A — not data, never zero' for 44003/44009/44012 while sbp_2026_* (contest
  121) stays populated for all 21. Cross-links: precinct → pin10 list
  (parcels_stage8 crosswalk) → address_key (cluster_geography) → member
  owners → nodes; cluster rows with empty e3_latlon_pairs (3,935/4,042)
  render no map pin.
- G4 LINK-GRAPH EXPLORER — name search over the index (fuzzy prefix ok;
  multi-match returns the list). Neighborhood expansion starts only from a
  nodes.csv node, drawn typed and colored by edge_type, degree cap 40
  first-hop links paged in batches of 20. Node detail: entity_string,
  node_type, source_datasets verbatim, edge census by type, evidence
  per the EDGE RESOLUTION rules. Known-data-limit empty-state for edgeless
  nodes ('no gated edges — recipient appears only in entity_events_yearly'
  class language). Cross-link from dossier clusters to member nodes. The
  chain ENDS at name-level WEAK matches: no donor attribution is rendered
  from the frozen graph — recipient nodes have 14 references graph-wide and
  are never PDYAD targets; the explorer must not imply a donor network.
- G5 CLOSE — determinism + README-SITE.md (open-from-file instructions,
  per-panel provenance from COLUMN-PROVENANCE, the canonical recompute
  one-liner, bundle census, the PII do-not-distribute warning, and the
  INTERNAL-ONLY banner text).

## RULING CONTEXT (do not reopen)
- INTERNAL-ONLY: owner/donor named detail MAY appear. Mechanical
  enforcement (orchestrator-owned adoption, falsify with principal if
  unwanted): index.html shows an INTERNAL-ONLY banner; README-SITE.md
  carries the do-not-distribute PII warning; no export/share/download-
  attribution control ships. The site is NEVER deployed, hosted, or copied
  out of the repo; no external network calls at runtime; no CDN scripts.
- Static single bundle; no server process, no npm, no Python server.
- Graph data comes ONLY from the gated linkage-graph artifacts + frozen
  inputs above; the 1,037MB disk-only register.csv is NOT an input.
- Editorial/messaging scope unchanged: MODEL artifact, not campaign copy.
- prototype_interactive.html is NOT a template and must not be copied: it
  loads Leaflet/jQuery/Bootstrap/FontAwesome from CDNs and OSM tiles. It
  stays in place untouched; one-line maps/README note on gate.

## ACCEPTANCE (each with falsifier; exact commands given)
- [ ] Site opens via file://, map renders 21 precincts. FALSIFIER: run
      `google-chrome --headless --disable-gpu --screenshot=maps/site/verify/map.png
      --window-size=1200,900 "file://$PWD/maps/site/index.html"` — screenshot
      blank or window.__W44.precinctsRendered != 21 via --dump-dom.
- [ ] Every COLUMN-PROVENANCE numeric column toggleable with verbatim
      status label. FALSIFIER: toggle manifest length != manifest row count,
      or any UNOFFICIAL-2026 panel rendering without its label (grep the
      shipped bundle per panel).
- [ ] Dossier for 44019 equals the rollup row exactly:
      reduction_certified_dollars=19806313.00, pin10_count=304,
      owner_string_count=1447, data_status=DATA; and top20 rank 1 (TAXPAYER
      OF, 25393802) displays as owner-scoped, never precinct-attributed.
      FALSIFIER: panel value differs from that source row.
- [ ] Graph reconciliation on N0014818 'FULTON GRACE REALTY': explorer
      neighborhood = PDYAD 10 / CLUSTER membership 3 / WEAK 1. FALSIFIER:
      run verbatim —
      python3 -c "import csv;n='N0014818';e='FULTON GRACE
      REALTY';r=list(csv.DictReader(open('attribution/analysis/linkage-graph/edges.csv')));print(sum(1
      for x in r if x['edge_type']=='PRACTITIONER-DYAD' and
      x['target_ref']==n),sum(1 for x in r if x['edge_type']=='CLUSTER-CO-ADDRESS'
      and e in x['target_ref'].split('|')),sum(1 for x in r if
      x['edge_type']=='NAME-EXACT-WEAK' and n in (x['source_ref'],x['target_ref'])))"
      — expected `10 3 1`; any difference FAILS. awk/cut recomputes are
      INVALID (quoted fields mis-split) and may not be used as evidence.
- [ ] Orphan empty-state: searching FRIENDS OF BENNETT LAWSON (N0042767)
      renders the explicit no-edges state, degree 0. FALSIFIER: node renders
      with edges or as an error.
- [ ] Bundle census in README-SITE.md matches disk: 43,767 nodes / 100,985
      edges / 42+96,901+4,042+41,443 resolved links / byte sizes /
      per-precinct join 21/21 with column-level non-null census where every
      joined column is >=95% non-null EXCEPT the enumerated 4A-scoped
      columns (non-null in exactly the 18 in-4A precincts, null in
      44003/44009/44012). FALSIFIER: any census number not reproduced by an
      independent csv.reader pass (one-liner included in the report).
- [ ] Determinism: two consecutive runs byte-identical, conjoined with the
      census: `python maps/build_site.py && (cd maps/site/data && sha256sum
      * | sort | sha256sum)` twice, diff empty; bundle contains no
      generated-at timestamp; keys sorted; coordinates 6dp. FALSIFIER: any
      sha differs, or census numbers differ between runs.
- [ ] No runtime network dependency. FALSIFIER: `grep -RInE 'fetch\(|XMLHttpRequest|
      type="module"|<script[^>]+src="https?|<link[^>]+href="https?|<img[^>]+src="https?'
      maps/site --include='*.html' --include='*.js'` — any hit outside
      comments/doc-strings FAILS (display-text provenance URLs excluded).

## PINS — token/cost discipline (standing, from TOKEN-COST-PINS.md)
1. METERING: every checkpoint line logs `T1 turns=<n>/<cap> proj=<peak>` where
   proj = turns_used/turns_elapsed extrapolated; projection > cap forces
   write-first completion (append remaining sections, close, stop) — no
   silent breach, no mid-air scope expansion.
2. READ-ORDERING: read index/manifest artifacts FIRST
   (wave-manifest.csv, register-index.csv, source manifests, close-report
   headers); NEVER load a raw corpus where the index answers the question —
   register.csv (1,037MB, disk-only) is grep/row-ref access only, never a
   full read. Never re-read a file the seat has already read this run.
3. BATCHING: batch shell commands (one call, multiple greps/passes); never
   spend a turn on a single wc/sha that could ride an existing batch.
4. WRITE-FIRST: deliverable skeleton written first action, sections appended
   as completed, completion marker last — a cap death then leaves salvage.
5. TIERING: assigned seat model is the cheapest tier that can carry the leg
   (flash tiers for capture/analysis); advisory/judge passes route to the
   Nous FREE lane only with principal approval; routers barred from
   attribution-gated seats.
6. COST ACCOUNTING: sessions PERSISTED (no --no-session) on every metered
   seat; `usage.costUsd` from the session ledger recorded in the close and
   ledger.md — estimated cost is an authoring defect.
7. CONTINUATION OVER RE-DISPATCH: a cap death with artifacts at disk gets a
   micro-continuation scoped to the missing sections only — never a full
   re-run, never a re-submission of data already fetched.
## NON-GOALS
- No deployment, hosting, DNS, or share link.
- No new data capture; no re-derivation of upstream tables.
- No modification of gated artifacts (read-only inputs).
- No redesign of the static PNG map bundle (maps/*.png stays).
- No login/auth layer; no PII-redaction build flag (NQ-1 pending; absence
  of it is not a build defect).

## DEFECT LEDGER
1. NAME-EXACT-WEAK edges are weak inference — distinct weak visual class +
   literal label; FIXED in EDGE RESOLUTION.
2. node_type role classes predate the register's 8 role classes — site
   shows node_type verbatim; register-roles enrichment NAMED DEFERRAL
   (post-v1, needs node→register join spec; also gates NQ-2).
3. Reductions cover 2,345 ASSIGNED + 939 APPROX-BOUNDARY pins; 758
   NOT-ASSIGNED precinct cells read 'partial coverage', never zero; FIXED
   in G2/G3.
4. prototype_interactive.html is CDN/tile-dependent — NOT a template;
   FIXED in RULING CONTEXT.
5. Empty e3_latlon_pairs (3,935/4,042) → no phantom pins; FIXED in G3.
6. RECIPIENT isolation (2,304/2,318 edgeless at disk; 14 references
   graph-wide) — KNOWN-DATA-LIMIT with required empty-state UI naming
   entity_events_yearly as fallback; FIXED in G4; donor-leg scope is the
   NQ-2 boundary.
7. v1's dossier example cited the wrong table ($19.8M pointed at top-20
   rank 1; the value belongs to precinct_rollup 44019) — corrected-record:
   the 44019 rollup values are normative; the top-20 table is owner-scoped
   and kept separate; v1 never dispatched.
8. Column provenance/vintage exists only in prose outside tables/ —
   resolved by requiring the authored COLUMN-PROVENANCE manifest (build
   fails on a missing label); authoring that manifest is part of G1.
