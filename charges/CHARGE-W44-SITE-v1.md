---
charge_id: CHARGE-W44-SITE-v1
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — scope ruled in-session 2026-11-25: site = precinct
  map + precinct dossier panel + LINK-GRAPH EXPLORER (largest scope selected);
  privacy posture ruled INTERNAL-ONLY (owner/donor detail usable; artifact
  lives in the private repo and is never deployed or published).
addressee seat: single cmd build seat
status: STAGED — NOT DISPATCHED. Awaiting the principal's explicit dispatch
  order. Authoring is not a launch.
stage: /home/greenknight/ward44-model/maps/site/
model: xiaomi/mimo-v2.6-pro, local `mimo` CLI (code build lane per principal
  standing law — never Nous-hosted)
cap: 35 turns

## FROZEN INPUTS (verify every sha FIRST ACTION; mismatch = STOP, report
NOT-DONE. Paths relative to /home/greenknight/ward44-model. First 16 hex of
sha256, measured at disk 2026-11-25 by the orchestrator.)

- 989f6930ae4fed30  verified/stage-1/M1-precincts-2023-2024.zip  (21 precincts, M1 geometry)
- cccea265973d05b5  verified/stage-1/M4-ward44-boundary.geojson  (ward outline)
- 56bf77016501732a  tables/w44_precinct_master.csv               (21 data rows)
- 6e5f133fcb25e213  tables/w44_signals_precincts.csv
- 2b0836ce72ab3c9a  tables/w44_acs_precincts.csv
- 365b7b13fcc72820  tables/w44_factions.csv
- a89ca175cfee844c  tables/w44_institutions.csv                 (42 rows)
- 9232082a64470c42  tables/w44_transit_points.csv               (442 points)
- 94bd5c3188a821bf  attribution/analysis/linkage-graph/nodes.csv   (43,767 rows; node_id, entity_string, node_type, source_datasets)
- ba4f00fe8026c1b8  attribution/analysis/linkage-graph/edges.csv   (100,985 rows; edge_type, source_ref, target_ref, evidence_row_id)
- 303f741a9a5cc110  attribution/analysis/linkage-graph/cluster_geography.csv
- 9e53d207d5461a84  attribution/analysis/linkage-graph/entity_events_yearly.csv
- 67b2c9f936113ed5  attribution/analysis/top20-reductions-v2/top20_cluster_collapsed_v2.csv
- 5c9590bdf401a9fb  maps/render_stage8b_interactive.py          (prior interactive prototype's renderer — reference, not input to modify)

> Re-derive every frozen figure below at disk. If one differs, report the
> measured value and the difference. Do not tune to match.

MEASURED BASELINE (orchestrator, 2026-11-25): graph node_type census =
OWNER 39,209 / RECIPIENT 2,318 / LICENSE-NAME 1,683 / LOBBYIST 515 /
E6-TITLE-ENTITY 42. edge_type census = PRACTITIONER-DYAD 96,901 /
CLUSTER-CO-ADDRESS 4,042 / NAME-EXACT-WEAK 42. Raw nodes.csv 1.9MB +
edges.csv 11MB — too heavy to ship raw to a browser as-is.

## PRIMARY OBJECTIVE
Build, under maps/site/, a self-contained static interactive site for the
Ward 44 model: a 21-precinct choropleth map with toggleable data layers, a
per-precinct dossier panel, and a link-graph explorer over the gated
linkage graph. The site must open from `file://` (no server, no CDN, no
build tooling beyond Python stdlib + geopandas/matplotlib already
installed). A site that renders no map, or an explorer over invented graph
data, FAILS regardless of report quality.

## GOALS (dependency order)
- G1 DATA BUNDLE — one `build_site.py` (maps/) reads the FROZEN INPUTS and
  writes a derived bundle into maps/site/data/: precinct GeoJSON (M1
  polygons + master/signals/ACS/factions attributes joined on ward_precinct),
  transit GeoJSON, ward boundary, and a graph bundle derived from
  nodes.csv/edges.csv: compact adjacency (node_id -> typed edge list) plus a
  normalized lowercase name index (entity_string -> node_ids) and
  per-node source_datasets carried through. Ships the graph as a compact
  binary-ish JSON you can keep under ~15MB total; if larger, index the
  edges by node so the client fetches only the selected node's neighborhood
  from a precomputed partition. Report the final bundle byte size.
- G2 MAP VIEW — site opens on the 21-precinct map: layer toggles for every
  numeric column in the precinct tables (election tallies/shares, swing,
  renter share, 311 rate, income, value-per-m2, portfolio reductions where
  precinct-assignable), each with its legend and data vintage label verbatim
  from tables/ provenance (UNOFFICIAL 2026 labels must not be dropped).
  ESTIMATE/APPORTIONED and ESTIMATE(street-grid) flags carried into
  tooltips. Transit overlay toggle.
- G3 DOSSIER PANEL — click a precinct: panel shows all joined table values
  for that precinct (side-by-side with the map never hidden), flags
  4B-only precincts (3, 9, 12) as "outside Subdistrict 4A — not data, never
  zero" where the column is 4A-scoped, and links any precinct-referencing
  rows (institutions mapped_precincts, faction assignment).
- G4 LINK-GRAPH EXPLORER — name search over the normalized index
  (fuzzy prefix ok); selecting a node draws its neighborhood (typed, colored
  by edge_type) on a canvas/force layout with degree-bounded expansion
  (client may fetch neighbor lists from the precomputed partition); node
  detail shows entity_string, node_type, source_datasets, evidence_row_id
  links; cross-link: from a precinct dossier to that precinct's
  address_key rows in cluster_geography and the clusters' member nodes.
- G5 CLOSE — determinism: `build_site.py` re-run byte-identical on the
  bundle (geojson serialization deterministic: sort keys, fixed precision);
  a README-SITE.md at maps/site/ documents open-from-file instructions,
  data provenance per panel, and the bundle census.

## RULING CONTEXT (do not reopen)
- INTERNAL-ONLY: owner/donor named detail MAY appear. But the site is
  NEVER deployed, hosted, or copied out of the repo; no external network
  calls at runtime; no CDN scripts.
- Static single bundle; no server process, no npm, no Python server in the
  final deliverable.
- Graph data comes ONLY from the gated linkage-graph artifacts + the two
  names-register-derived inputs frozen above. The 1,037MB disk-only
  register.csv is NOT an input (GitHub 100MB limit artifact; shas live in
  register.csv.sha256).
- Editorial/messaging scope is unchanged: this is a MODEL artifact, not
  campaign copy.

## ACCEPTANCE (each with falsifier)
- [ ] Site opens via `file://` in a browser, map renders 21 precincts;
      FALSIFIER: screenshot at maps/site/verify/ shows a precinct count
      other than 21 or a blank map.
- [ ] Every numeric precinct column toggleable with legend + vintage
      label; FALSIFIER: any table column absent from the toggle list, or a
      2026 UNOFFICIAL render shown without its label.
- [ ] Dossier panel returns exactly the joined row values for a clicked
      precinct; FALSIFIER: panel value differs from the same row of the
      source CSV (check precinct 44-019: $19.8M reduction, top-20 rank 1).
- [ ] Graph explorer resolves a known name (e.g. "FRIENDS OF BENNETT
      LAWSON" as RECIPIENT node) to node ids whose edge count reconciles
      with edges.csv; FALSIFIER: neighborhood edge count differs from an
      awk/cut recompute on edges.csv by more than 0.
- [ ] Bundle census in README-SITE.md matches disk: node/edge counts
      43,767/100,985, byte sizes, per-precinct row join = 21/21 with
      column-level non-null census; FALSIFIER: any census number not
      reproduced by an independent one-liner the report must include.
- [ ] Determinism: two consecutive `build_site.py` runs produce byte-
      identical data bundles (sha256 recorded in the report); FALSIFIER:
      any sha differs across runs.
- [ ] No runtime network dependency: site loads with networking disabled;
      FALSIFIER: any http(s) reference reachable only online.

## NON-GOALS
- No deployment, hosting, DNS, or share link.
- No new data capture; no re-derivation of upstream tables.
- No modification of gated artifacts (read-only inputs).
- No redesign of the static PNG map bundle (maps/*.png stays).
- No login/auth layer (file:// local artifact).

## DEFECT LEDGER (known at authoring; each mapped)
1. NAME-EXACT-WEAK edges are weak inference — the explorer must render
   them as a distinct weak-edge visual class; FIXED in G4 spec, not a
   deferral.
2. node_type role classes predate the names-register's 8 role classes
   (OWNER/PRACTITIONER/DONOR/LOBCLIENT/LOBBYIST/RESPONDENT/TRUSTEE/
   CONTACT-APPLICANT); the site shows graph node_type verbatim and the
   register-roles enrichment is a NAMED DEFERRAL (post-v1, needs a
   node->register-name join spec).
3. precinct-level portfolio reductions exist only for 2,345 ASSIGNED +
   939 APPROX-BOUNDARY pins; 758 NOT-ASSIGNED pins yield precinct cells
   that must read "partial coverage" not zero; FIXED in G2/G3 tooltip
   spec.
4. prototype_interactive.html (3.3MB) predates this charge and is left in
   place untouched; superseded by maps/site/ on completion; NAMED
   DEFERRAL: one-line README note in maps/ when the site gates.
5. cluster_geography e3_latlon_pairs may be empty for some clusters —
   explorer cross-links must tolerate empty lists without rendering a
   phantom map pin; FIXED in G4 spec.
