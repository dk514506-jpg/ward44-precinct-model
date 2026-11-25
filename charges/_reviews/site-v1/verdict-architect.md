# ARCHITECT REVIEW — CHARGE-W44-SITE-v1

## 1. VERDICT
NOT-CONFORMANT. All 14 frozen-input hashes match, the G1→G5 dependency order is
coherent, and the ~15MB budget is achievable with dictionary encoding. But the
G1/G4 data contract is wrong for the frozen graph: `edges.csv` is not a
`node_id`-keyed edge list, so the specified adjacency build and its acceptance
test cannot produce a truthful explorer. The precinct→portfolio cross-link has
no frozen join key, and the `file://` partition-fetch mechanism cannot work in
browsers. These are architecture defects, not polish; the principal's intent
(map + dossier + explorer, internal-only, static file://) is unchanged and can
be met by the amendments below.

## 2. FINDINGS
- BLOCKER — G1 DATA BUNDLE / G4 LINK-GRAPH EXPLORER: "compact adjacency
  (node_id -> typed edge list)" cannot be built from `edges.csv` as written.
  Measured with a CSV-aware parse: only 42/100,985 rows (NAME-EXACT-WEAK) have
  both endpoints in `nodes.csv` `node_id`. All 4,042 CLUSTER-CO-ADDRESS rows
  have `source_ref` = address_key and `target_ref` = a `|`-joined set of owner
  entity strings (one row is a hyperedge, not a binary edge). All 96,901
  PRACTITIONER-DYAD rows have a practitioner string as `source_ref`; 96,710 of
  those strings are not in the node universe (practitioner is not a frozen
  node_type). Only 27,883/43,767 nodes are touched by any `node_id` endpoint;
  "FRIENDS OF BENNETT LAWSON" (N0042767, and N0042768) has degree 0. The
  explorer would render an empty neighborhood for most searchable names, or
  would have to invent nodes the charge forbids.
- BLOCKER — ACCEPTANCE (graph): the named seed "FRIENDS OF BENNETT LAWSON" is
  a real RECIPIENT node but has no edges, so "resolves … whose edge count
  reconciles with edges.csv" exercises nothing. The stated recompute method
  (`awk`/`cut`) is itself invalid on these files: naive comma splitting
  mis-reads quoted `entity_string` fields (it yields 39,070 OWNER instead of
  39,209). A csv-aware recompute is required for the falsifier to mean
  anything.
- BLOCKER — G1/G4 ("client may fetch neighbor lists from the precomputed
  partition"): a `file://` page cannot `fetch()`/XHR sibling files under
  Chrome/Firefox (opaque-origin/CORS restrictions), and ES-module dynamic
  import is likewise blocked. A partition-by-node design that assumes runtime
  fetch ships an explorer that opens to an empty graph. The bundle must be
  loaded by classic `<script>` tags or embedded in the document, with the
  adjacency index built in memory at load.
- BLOCKER — G4 cross-link / G2 reduction layer: `cluster_geography.csv` has
  no `precinct`/`ward_precinct` column, only `pin10_list`; `top20_cluster_collapsed_v2.csv`
  has no pin10 or precinct column. Therefore "from a precinct dossier to that
  precinct's address_key rows" and "portfolio reductions where
  precinct-assignable" have no defined join under frozen inputs. The only
  local pin10→ward_precinct crosswalk is `tables/w44_parcels_stage8.csv`
  (5,231 rows, sha 24775f4d6f53cf45; it covers all 5,133 cluster pins and all
  21 precincts), which is not frozen. The acceptance example is also false at
  disk: rank 1 is "TAXPAYER OF" at $25,393,802; no 44-019 cell or $19.8M
  figure exists in any frozen table. A build seat following the charge would
  have to fabricate the showcase value.
- MAJOR — G2 MAP VIEW: none of the frozen precinct tables carries a vintage
  or provenance column; the verbatim labels live in `maps/README.md`,
  `deliverables/S-map3-census.md`, and the header comments of
  `tables/w44_schoolboard_4a_precincts.csv` (non-frozen). "Verbatim from
  tables/ provenance" is therefore unbuildable and unverifiable. Strictly
  numeric columns total 118 (master 82, signals 14, ACS 22), including
  mechanical flags and IDs; `population_est` appears in both signals and ACS.
  Without table-qualified layer IDs and an explicit "which columns are
  mappable" list, the 118-toggle UI is incoherent and silent collisions
  mislabel data.
- MAJOR — G3 DOSSIER PANEL: the 4B-only rule is stated for "4A-scoped
  columns" but no frozen column is identified as 4A-scoped. The master's
  `sbp_2026_*` columns carry real values for 44003/44009/44012 (contest 121,
  all 21 precincts); suppressing them as "not data" would destroy valid data.
  Contest 128 (Subdistrict 4A, 18 precincts) is in the non-frozen
  `tables/w44_schoolboard_4a_precincts.csv`. The charge needs an explicit
  column whitelist, not a precinct-wide blanket rule.
- MAJOR — G4 evidence links: `evidence_row_id` means three different things.
  CLUSTER rows resolve to `cluster_geography.address_key` (4,042/4,042); WEAK
  rows are two node anchors; PRACTITIONER-DYAD rows are
  `owner|source_dataset|practitioner` composites whose source table
  (`practitioner_by_owner.csv`) is not frozen. A single "evidence_row_id link"
  UI would imply deep-linkability that does not exist for 96,901 rows.
- MAJOR — G4 information architecture (precinct → portfolio → owners → donors):
  the frozen graph has only 3 OWNER–RECIPIENT NAME-EXACT-WEAK edges and no
  contribution/donation edges; the 1,037MB names register is explicitly not an
  input. The advertised donor end of the chain cannot be shown as an evidenced
  relationship. The site must stop at "name-level weak match" (labeled as
  such) or name the donor leg as a deferral; it must not imply attribution.
- MINOR — G1 architecture: shipping per-node adjacency duplicates each dyad
  edge and its long composite evidence string; measured raw JSON is ~12.7MB
  (edges 10.15MB, nodes 1.73MB, lowercase name index 0.84MB) before geometry,
  and would exceed 15MB with duplication. Dictionary encoding all 174,700
  distinct strings yields ~10.8MB total, so one canonical edge table + a
  load-time in-memory `Map` is the correct partition here. The cited
  `render_stage8b_interactive.py` is a folium/OSM-tile renderer (network
  dependency); it is useful for join/tooltip conventions only, not as the
  offline site base.
- MINOR — G2 transit overlay: 442 rows split 114 in-ward bus / 4 in-ward rail
  / 324 out-of-ward bus / 5 out-of-ward rail. The charge does not say whether
  the overlay filters `in_ward=True`; the prior README's legend implies it
  does. Pin the filter and legend text to avoid an off-ward-point clutter
  problem.

## 3. POINTS OF IMPROVEMENT
1. Amend G1 adjacency text to: "Ship one canonical derived graph bundle:
   `strings.json` (all distinct endpoint/evidence/type strings, index-coded),
   `nodes.json` ([node_id, string_index, node_type, source_datasets]), and
   `edges.json` ([edge_type_code, source_string_index, target_string_index,
   evidence_string_index]). In a classic `<script>` (no `fetch`, no ES module
   import), build an in-memory `Map` from resolved endpoint key → incident edge
   indices. Resolve endpoints in this order: node_id verbatim; entity_string
   exact match; casefold match for search only (never merge node types);
   `|`-split CLUSTER target_ref into one link per member owner string. Keep
   practitioner strings as labeled non-node endpoints, not new node types, and
   exclude them from the 43,767 node census."
2. Amend G4: "Neighborhood expansion starts only from a `nodes.csv` node.
   Non-node endpoints render as typed chips ('practitioner — not a graph node',
   'address_key — cluster hyperedge') and are not searchable as nodes. Degree
   cap: 40 first-hop links, paged in batches of 20; each CLUSTER member link
   carries its own evidence_row_id. WEAK edges keep the distinct dashed/weak
   class and carry the literal 'WEAK — name match only, no identity claim'
   label. Per node show entity_string, node_type, source_datasets verbatim."
3. Replace the graph acceptance seed with two seeds: "N0038220 (OWNER) must
   show 136 node-id edge endpoints at disk, recomputed with `csv.DictReader`
   (not awk/cut), and N0042767 (FRIENDS OF BENNETT LAWSON, RECIPIENT) must show
   degree 0 with an explicit 'no gated edges' state. Both counts must match the
   bundle census exactly." Publish the csv-aware recompute one-liner in
   README-SITE.md.
4. Replace both fetch clauses in G1/G4 with: "All graph data is loaded at page
   start via classic `<script src=data/...>` tags or inlined data; no runtime
   `fetch`, XHR, ES-module import, CDN, or server. If a single script exceeds
   practical size, split by node-id range into numbered JS shards that assign
   `window.__W44_GRAPH[n]` and load them with sequential `<script>` injection."
5. Add to FROZEN INPUTS: `24775f4d6f53cf45 tables/w44_parcels_stage8.csv`
   (pin10 → ward_precinct crosswalk) and define G4 cross-link as
   "precinct → pin10 (crosswalk) → address_key (cluster_geography) → member
   owners → nodes". Add: "top20 rows without a pin10 path are rendered as
   'portfolio figure — precinct not assignable', never zero and never assigned
   by owner-name guess." Replace the 44-019/$19.8M falsifier with rank 1 =
   TAXPAYER OF, $25,393,802, listed as unassignable unless the crosswalk proves
   otherwise.
6. Add G1 `labels.json` requirement: one table-qualified layer id per numeric
   column (118 strict-numeric columns; `signals.population_est` vs
   `acs.population_est` distinct), each carrying a verbatim vintage string and
   ESTIMATE flag copied from the pinned provenance docs; build fails on a
   missing label. Freeze the provenance source(s) by sha so "verbatim" is
   reproducible.
7. Add G3 whitelist: "4A-only columns are exactly those from the pinned
   contest-128-derived table (18 rows); precincts 44003/44009/44012 show
   'outside Subdistrict 4A — not data, never zero' only for those columns.
   `sbp_2026_*` (contest 121) remains populated for all 21 precincts."
8. Add G4 evidence rule: "CLUSTER evidence links to `cluster_geography` by
   address_key; WEAK evidence shows both node anchors; PRACTITIONER-DYAD
   evidence displays verbatim with the note 'source row not bundled'." Add an
   empty-coordinate rule (already in defect ledger 5): no map pin when
   `e3_latlon_pairs` is empty (3,935/4,042 rows).
9. Add to G5 determinism: sort object keys, fixed 6-decimal coordinate
   precision, stable string indices assigned in lexicographic order, and
   record sha256 of every data file across two consecutive runs.
10. Add the campaign-chain boundary: "The site ends at name-level WEAK matches;
    no donor attribution is rendered from the frozen graph." If the donor leg
    is wanted, raise it as a NAMED QUESTION for the principal, not a build-seat
    inference.

## 4. WHAT IS MISSING
- An endpoint-resolution contract for `edges.csv` (three incompatible key
  schemes) and a decision on whether practitioner/cluster endpoints are
  surfaced as non-node chips.
- A pinned verbatim vintage/flag dictionary for 118 layer columns, with
  table-qualified IDs.
- A frozen pin10→precinct crosswalk and a pin10 key in the reductions input if
  precinct-level portfolio figures are to be shown.
- Falsifiable seeds with disk-measured expected counts, including a genuine
  zero-degree case; a csv-aware recompute command.
- A `file://`-compatible load path (classic script/inlined data) and an
  offline assertion in README-SITE.md.
- An explicit 4A-scoped column whitelist; a source for contest-128 values if
  that layer is wanted.
- Per-edge-type evidence link targets and a "source not bundled" state.
- A stated boundary for the precinct → portfolio → owners → donors chain:
  donor attribution is not supported by the frozen graph.
- NAMED QUESTION (intent unaffected, principal must rule): may
  `tables/w44_parcels_stage8.csv` be added as a frozen crosswalk input? Without
  it, defect-ledger item 3 ("partial coverage" reductions) and G4's precinct
  cross-link cannot both be met.

## 5. BASIS
Files read/verified at disk (sha256 first 16):
- `e27d09c72f431563` charges/CHARGE-W44-SITE-v1.md (pinned; MATCH)
- `76966d106cbc5e8d` charges/_reviews/site-v1/brief-architect.md
- All 14 FROZEN INPUTS in the charge verified MATCH, including:
  `94bd5c3188a821bf` nodes.csv, `ba4f00fe8026c1b8` edges.csv,
  `303f741a9a5cc110` cluster_geography.csv,
  `67b2c9f936113ed5` top20_cluster_collapsed_v2.csv,
  `56bf77016501732a` w44_precinct_master.csv,
  `6e5f133fcb25e213` w44_signals_precincts.csv,
  `2b0836ce72ab3c9a` w44_acs_precincts.csv,
  `365b7b13fcc72820` w44_factions.csv,
  `a89ca175cfee844c` w44_institutions.csv,
  `9232082a64470c42` w44_transit_points.csv,
  `5c9590bdf401a9fb` maps/render_stage8b_interactive.py
- `71384a9739b591ed` attribution/analysis/linkage-graph/close-linkage-graph.md
  (edge/node contracts, R1-R6, node-id construction, census)
- `427c6db78208fa3e` attribution/analysis/linkage-graph/build_linkage_graph.py
  (exact edge-write code, lines 250-321)
- `6ec693210569b555` maps/README.md (vintage/legend conventions, 4A/4B text)
- `24775f4d6f53cf45` tables/w44_parcels_stage8.csv (non-frozen crosswalk)
- `e6463b97a87cadb9` tables/w44_schoolboard_4a_precincts.csv (non-frozen 4A)
- Measured: nodes 43,767 / edges 100,985; node_type census matches charge
  exactly under csv-aware parse; CLUSTER target pipes cover 5,133 pins;
  strict-numeric columns 82/14/22.

REVIEW-COMPLETE
