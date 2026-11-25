# VERDICT — ENGINEER — CHARGE-W44-SITE-v1

Charge sha256 verified FIRST ACTION: `e27d09c72f43156378a335c22da82ff2ff68e20e64f48e87f716fb0aacd7340f` = pinned prefix `e27d09c72f431563`. All 14 FROZEN INPUTS re-hashed at disk; every prefix matches. Charge shape, censuses (43,767 nodes / 100,985 edges), and raw byte claims (1.88 MB / 11.02 MB) are accurate.

## 1. VERDICT

**CONFORMANT-WITH-CONDITIONS** — structurally sound and buildable in intent, but **not dispatchable as written**. A builder cannot execute G2/G3/G4 from the charge alone without guessing: five data sources required by the goals are outside the FROZEN INPUTS manifest, the graph's edge endpoints have three different schemas and are not resolved by the charge, and the partition/`fetch` fallback cannot run under `file://`. Apply C1–C7 before dispatch.

## 2. FINDINGS

### BLOCKERS

**B1 — BLOCKER — FROZEN INPUTS / G1, G2, G3, G4: five required sources are not frozen.**
G1 says `build_site.py` "reads the FROZEN INPUTS". The following files are required by the goals and are on disk, but absent from the manifest:

| goal | feature | file on disk | sha256[16] | bytes |
|---|---|---|---|---|
| G2/G3 | portfolio reductions by precinct ($19.8M @ 44019) | `attribution/analysis/portfolio-geography/precinct_rollup.csv` | `6e3e0c235a7479a1` | 40,839 |
| G3/G4 | 2,345 ASSIGNED + 939 APPROX-BOUNDARY pins; precinct↔cluster join | `attribution/analysis/portfolio-geography/pip_audit.csv` | `0cddeea38ef22e5d` | 707,511 |
| G3 | Subdistrict 4A (contest 128), 4B-only 3/9/12 | `tables/w44_schoolboard_4a_precincts.csv` | `e6463b97a87cadb9` | 3,209 |
| G2 | swing layer | `tables/swing_bch_to_surcharge.csv` | `c2734142ca1e7389` | 1,170 |
| G2 | value-per-m² precinct layer | `tables/w44_parcels_stage8.csv` (only source; parcel-level) | `24775f4d6f53cf45` | 434,844 |

Measured: `grep 19806313` across every frozen input returns nothing; the $19.8M exists only in `precinct_rollup.csv`. `swing_*` and `value_per_m2` do not exist in `w44_precinct_master.csv`, `w44_signals_precincts.csv`, or `w44_acs_precincts.csv`. Why it matters: the builder must either violate G1 (read unfrozen files) or silently omit layers the acceptance requires — both fail the "accurate model" test.

**B2 — BLOCKER — G1/G4: "adjacency (node_id -> typed edge list)" is not constructible as one graph; the three edge types have different endpoints.**
Measured on `edges.csv`:
- `PRACTITIONER-DYAD` (96,901): `target_ref` is an `N…` node id for **all 96,901** and resolves 100%. `source_ref` is **never** a node id: 11,414 empty, 64,729 the literal placeholder `" | "`, 20,758 other text; only 191 (0.20%) match any `entity_string`. There is no second node endpoint — the other side is encoded inside `evidence_row_id` (e.g. `"1014 W. ROSCOE LLC|BOR_DECISIONS| | "`).
- `CLUSTER-CO-ADDRESS` (4,042): `source_ref` is an address_key/cluster_id (not a node); `target_ref` is a `|`-joined member list. Exploded, **41,443 / 41,443** member tokens match `nodes.entity_string` exactly, and all 4,042 edges have ≥1 resolvable member — so this type *is* resolvable, but only as cluster→member, not node→node.
- `NAME-EXACT-WEAK` (42): `source_ref` and `target_ref` are both `N…` ids; 42/42 resolve.

Consequences a naive builder hits: exact `source_ref`→`entity_string` join resolves 191/100,985 (0.19%); `target_ref`→`entity_string` resolves 730/100,985 (0.72%). 15,884 of 43,767 nodes are unreferenced by edge ids alone (4,505 after adding cluster membership). Referenced node types are OWNER 96,932 / LOBBYIST 23 / LICENSE-NAME 16 / RECIPIENT 14 — **no RECIPIENT is ever a PRACTITIONER-DYAD target**, so the campaign chain "precinct → portfolio → owners → donors" has no donor leg in this graph. Why it matters: without an endpoint-resolution table the explorer either drops 99.96% of edges or draws one-sided/self edges.

**B3 — BLOCKER — G1/G4: the partition/`fetch` fallback cannot run from `file://`, and 43,767 per-node files is not a usable partition.**
G1: "if larger, index the edges by node so the client fetches only the selected node's neighborhood from a precomputed partition." G4: "client may fetch neighbor lists from the precomputed partition." Chrome 158 and Firefox 161 both treat `file://` as an opaque origin and block `fetch()`/`XHR` to sibling files by default; a `type="module"` import is likewise blocked. Only classic `<script src="…">` loads. 43,767 individual JSON files is also impractical. Why it matters: the stated fallback architecture defeats the PRIMARY OBJECTIVE ("must open from file://").

### MAJOR

**M1 — MAJOR — ACCEPTANCE #3: the falsifier's value and rank are not in the frozen inputs, and "top-20 rank 1" is wrong.**
Measured `precinct_rollup.csv`: `44019,304,278,19806313.00,1447,TRUE,DATA` — 44019 is precinct **rank 1** by `reduction_certified_dollars` among the 21 ward precincts. But `top20_cluster_collapsed_v2.csv` rank 1 is `TAXPAYER OF,25393802`, not 44-019. The acceptance sentence conflates a precinct rollup with the owner top-20. Why it matters: a builder checking "top-20 rank 1 for 44-019" will conclude the artifact is wrong.

**M2 — MAJOR — ACCEPTANCE #4: the named example node is orphaned.**
`FRIENDS OF BENNETT LAWSON` = `N0042767` (`RECIPIENT`, e2). Measured edge rows containing it: **0**. `grep -ic 'FRIENDS OF BENNETT LAWSON' edges.csv` = 0 (edges use ids, not names). Testing this node passes the literal "differs by 0" falsifier trivially while defeating the intent (a meaningful neighborhood). Why it matters: the only concrete graph test is dead.

**M3 — MAJOR — G2: "every numeric precinct column" is ~115 toggles with no definition and no provenance source.**
Measured: `w44_precinct_master.csv` 92 columns (83 parse numeric, incl. 3 identifier columns), `w44_signals_precincts.csv` 15 numeric, `w44_acs_precincts.csv` 23 numeric → ~112–115 real toggles after removing the duplicated `ward_precinct`. "Numeric" is undefined (flags are `Y/N`; `ge_2024_state_rep_contest`/`winner` are text). Worse, "legend and data vintage label verbatim from tables/ provenance (UNOFFICIAL 2026 …)" has no machine-readable source in `tables/`: the UNOFFICIAL status lives only in `maps/README.md` and `deliverables/*.md`. Why it matters: completeness and vintage labeling are both unverifiable.

**M4 — MAJOR — G3: the 4A/4B handling targets columns that are not in any frozen input.**
`w44_precinct_master.csv` carries Board **President** columns (`sbp_2026_*`, contest 121), not Subdistrict **4A** (contest 128). The 4A data is `tables/w44_schoolboard_4a_precincts.csv` (unfrozen), which omits precincts 3/9/12 by design. Why it matters: "flags 4B-only precincts (3, 9, 12) … where the column is 4A-scoped" is vacuous against the frozen set — no 4A column exists to scope.

**M5 — MAJOR — G4: the precinct→`cluster_geography` cross-link has no join key in the frozen inputs.**
`cluster_geography.csv` columns are `cluster_id,address_key,pin10_count,pin10_list,…,e3_latlon_pairs`; there is **no `precinct_id`** and **no node-id column**. The precinct mapping exists only in `pip_audit.csv` (`cluster_id → precinct_id`), which is unfrozen. Measured: 4,042/4,042 clusters join `cluster_geography`↔`pip_audit`; 3,284 have a precinct (2,345 + 939). The "clusters' member nodes" are derivable via `edges.csv` where `source_ref = cluster_id`, exploding `target_ref` (100% name match), but the charge does not say this. Why it matters: the advertised dossier→cluster→members chain is unbuildable as written.

**M6 — MAJOR — ACCEPTANCE: 6 of 7 falsifiers lack exact commands; one is visual, not machine-checkable.**
Only the sha/census items are reproducible. "screenshot … shows a precinct count other than 21" cannot be asserted from a PNG; determinism gives no path/hash command; "no runtime network dependency" gives no grep; "column-level non-null census" is undefined. Headless Chrome **is** present (`google-chrome 158`, `firefox 161`; `playwright` Python not installed), so the screenshot is executable — but only if the charge supplies the command and a DOM/JS assertion. Why it matters: acceptance is not falsifiable by a script.

**M7 — MAJOR — G1: "compact binary-ish JSON" is undefined, and the 15 MB budget is not the real risk.**
Measured plausible bundle: precinct GeoJSON 33,447 B at 6 dp (9.7 KB simplified); adjacency (target id + type + evidence index) 1,526,898 B; distinct `evidence_row_id` strings 5,458,304 B; name index 1,182,035 B; node metadata 930,543 B → **~9.1 MB with interned evidence, ~3.7 MB without**. So 15 MB is arithmetically comfortable. The missing decision is whether `evidence_row_id` (5.2 MB of unique text) ships at all and how it is "linked". Why it matters: the spec's stated fallback is triggered by a size that won't occur, while the real ambiguity (evidence payload) is unspecified.

**M8 — MAJOR — `cap: 35 turns`: not realistic for the section inventory as written.**
Inventory: G1 bundle (joins across 5 frozen + 5 missing inputs, geometry from zip, graph), G2 (~115 toggles + legends + vintages), G3 dossier + 4A/4B + cross-links, G4 search + force layout + 3 edge types, G5 determinism + README, plus 7 acceptance checks. Realistic execution is 40–50 turns; 35 is reachable only after C1–C7 remove discovery. Why it matters: the build will exhaust turns mid-G4 and gate incomplete.

### MINOR

- **m1 — G1:** M1's join key is `ward_preci`, not `ward_precinct`; say "rename `ward_preci`→`ward_precinct`". Measured: `ward==44` → 21 rows, values `44001…44021`, EPSG:4326, 21 Polygons.
- **m2 — G2:** `w44_transit_points.csv` has 442 rows but only **118** `in_ward=True` (114 bus + 4 rail). Specify the filter or the overlay plots 324 out-of-ward points.
- **m3 — RULING CONTEXT:** "the two names-register-derived inputs frozen above" is ambiguous; the manifest contains `nodes.csv`/`edges.csv` plus linkage artifacts, and only `register.csv.sha256` is referenced.
- **m4 — DEFECT LEDGER #4:** the prototype is not a safe template: `prototype_interactive.html` (3,334,069 B) loads Leaflet/jQuery/Bootstrap/FontAwesome from CDNs and OSM tiles (`tile.openstreetmap.org`). Reusing it fails "no CDN / no runtime network". State explicitly that it is not to be copied.
- **m5 — G5:** determinism must exclude any generated-at timestamp and forbid set/dict iteration order; "byte-identical" is not achievable otherwise.
- **m6 — G4:** 40 `entity_string` values are duplicated (e.g. `BIJAN ZANUBI` → `N0000243`,`N0006708`); the name index must return a list (charge says `node_ids`, good) and search must not assume uniqueness.
- **m7 — G2/G3:** `precinct_rollup.csv` has **36** `in_ward44=TRUE` rows, including non-44 precincts (`32005,43004,46002,47022,…`); joining without `precinct_id LIKE '44%'` adds 15 out-of-ward rows.
- **m8 — G3:** the five `flag_*` columns are `Y/N`, not numeric; the dossier spec ("all joined table values") should name them so they are not dropped by a numeric-only renderer.

## 3. POINTS OF IMPROVEMENT

Concrete, executable amendments. Proposed text is literal.

**C1 — Freeze the missing support inputs (mandatory; resolves B1, M1, M4, M5, M7).** Append to FROZEN INPUTS, with measured prefixes:

```
- 6e3e0c235a7479a1  attribution/analysis/portfolio-geography/precinct_rollup.csv (36 in_ward44 rows; 21 are 44xxx)
- 0cddeea38ef22e5d  attribution/analysis/portfolio-geography/pip_audit.csv          (2,345 ASSIGNED + 939 APPROX-BOUNDARY + 758 NOT-ASSIGNED)
- e6463b97a87cadb9  tables/w44_schoolboard_4a_precincts.csv                          (contest 128; 3/9/12 absent by design)
- c2734142ca1e7389  tables/swing_bch_to_surcharge.csv                                (swing_sur_minus_bch; 44004/44008 = APPROX 2025 recut)
- 24775f4d6f53cf45  tables/w44_parcels_stage8.csv                                    (parcel-level; only value_per_m2 source)
```
And add: "Join `precinct_rollup.csv` only on `precinct_id` ∈ `44001`–`44021`; the other 15 `in_ward44=TRUE` rows are out-of-ward precincts where ward-44 owners hold property."

**C2 — Replace "adjacency node_id -> typed edge list" with this endpoint-resolution table (mandatory; resolves B2).**

```
EDGE RESOLUTION (build_site.py must implement exactly this):
- NAME-EXACT-WEAK (42):    node(source_ref N-id) --weak--> node(target_ref N-id). 42/42 resolve.
- PRACTITIONER-DYAD (96,901): node(target_ref N-id) with a typed EVENT half-edge.
    source_ref is NOT a node: '' (11,414), ' | ' (64,729), or text (20,758).
    Render as an owner-event edge labelled by the dataset prefix of evidence_row_id
    (ASSESSOR_APPEALS, BOR_DECISIONS, …). Never invent a second node.
- CLUSTER-CO-ADDRESS (4,042): synthetic address-cluster node id `C:<source_ref>`
    --member--> node(lookup_entity_string(token)) for each token in
    target_ref.split('|')   (41,443 tokens; 100% exact match; 40 names map to >1 id).
Expected adjacency census to assert: 42 node↔node + 96,901 owner-event + 4,042 cluster
+ 41,443 membership links; 4,505 nodes have degree 0 (render an explicit "no edges in
gated graph" state, never a phantom neighbor).
```
Also add to G4: "`evidence_row_id` is displayed as an opaque provenance string; there is no evidence table in the frozen set, so no hyperlink target may be implied."

**C3 — Replace the partition/`fetch` design with a `file://`-safe load (mandatory; resolves B3, M7).**
Proposed G1 text: "Emit one classic-JavaScript data file `maps/site/data/bundle.js` (`window.W44 = {…}`), loaded with `<script src>`; never `fetch`, `XHR`, `import`, or `type=module`. Budget: ~9 MB with interned `evidence_row_id`, ~4 MB without; 15 MB is a hard ceiling, not a target. If it exceeds 15 MB, split by `node_id` hash into ≤64 classic scripts loaded on demand by inserting `<script>` tags — not by per-node files and not by `fetch`." Add G4: "Delete 'client may fetch neighbor lists from the precomputed partition'."

**C4 — Fix the two dead acceptance examples (mandatory; resolves M1, M2).**
Replace ACCEPTANCE #3 with: "Dossier for 44019 equals `precinct_rollup.csv` row: `reduction_certified_dollars = 19806313.00`, `pin10_count = 304`, `owner_string_count = 1447` (precinct rank 1 among 44xxx). Separately, `top20_cluster_collapsed_v2.csv` rank 1 is `TAXPAYER OF`, `25393802`." Replace #4 example with a live node and exact counts:
```
node N0014818 'FULTON GRACE REALTY': PRACTITIONER-DYAD 10, CLUSTER membership 3, NAME-EXACT-WEAK 1.
FALSIFIER (run verbatim):
python3 -c "import csv;n='N0014818';e='FULTON GRACE REALTY';r=list(csv.DictReader(open('attribution/analysis/linkage-graph/edges.csv')));print(sum(1 for x in r if x['edge_type']=='PRACTITIONER-DYAD' and x['target_ref']==n),sum(1 for x in r if x['edge_type']=='CLUSTER-CO-ADDRESS' and e in x['target_ref'].split('|')),sum(1 for x in r if x['edge_type']=='NAME-EXACT-WEAK' and n in (x['source_ref'],x['target_ref'])))"
```
Keep `N0042767` as an explicit orphan test: expected degree 0.

**C5 — Add a machine-readable column provenance manifest (mandatory; resolves M3, M4).**
Add to FROZEN INPUTS a new authored file `tables/COLUMN-PROVENANCE.csv` with columns `table,column,kind(numeric|categorical|flag|id),vintage,status,note`, covering every column of master/signals/ACS/4A plus derived `swing_sur_minus_bch`, `value_per_m2`, and `reduction_certified_dollars`. Status vocabulary: `OFFICIAL`, `UNOFFICIAL 2026`, `ESTIMATE(ACS apportioned)`, `ESTIMATE(street-grid)`, `APPROX (2025 recut)` for 44004 and 44008, `OUTSIDE 4A — not data, never zero` for precincts 3/9/12. Then G2 can require "legend vintage = `COLUMN-PROVENANCE.status` verbatim" and the toggle list can be generated from `kind=numeric` (expected ~112). Without this file, "verbatim from tables/ provenance" is unexecutable.

**C6 — Give exact commands for the remaining falsifiers (mandatory; resolves M6).**
```
map renders:      google-chrome --headless --disable-gpu --screenshot=maps/site/verify/map.png \
                    --window-size=1200,900 "file://$PWD/maps/site/index.html"
                  plus a DOM assertion: the page sets window.__W44.precinctsRendered and
                  window.__W44.toggleCount; assert 21 and the manifest length via --dump-dom.
determinism:      python maps/build_site.py && (cd maps/site/data && sha256sum * | sort | sha256sum) > /tmp/a
                  python maps/build_site.py && (cd maps/site/data && sha256sum * | sort | sha256sum) > /tmp/b
                  diff /tmp/a /tmp/b   # must be empty; bundle must contain no timestamp
no network:       grep -RInE 'https?://|//cdn|fetch\(|XMLHttpRequest|type="module"' maps/site \
                    --include='*.html' --include='*.js'   # only doc/comment URLs allowed
census:           README-SITE.md must list (column, non_null) for every column of each frozen
                  precinct table; falsifier = one python csv.reader pass reproducing each pair.
```
Also state that the site must expose `window.__W44` (precinct count, toggle manifest, node count) so screenshot + DOM checks are machine-checkable.

**C7 — Raise the cap or pre-resolve (mandatory; resolves M8).** Either set `cap: 50`, or apply C1–C6 and keep 35 with a turn plan: G1 8, G2 7, G3 5, G4 10, G5 5. As written, 35 will gate mid-explorer.

**C8 — Precision fixes (cheap).** In G1: "rename M1 key `ward_preci` → `ward_precinct` (21/21, 44001–44021)". In G2: "transit overlay = `in_ward=True` only (118 of 442: 114 bus + 4 rail)". In G5: "bundle contains no generated-at field; iterate sorted keys; coordinates at 6 dp." In G2: add `swing_sur_minus_bch` and `value_per_m2` explicitly to the layer list, sourced per `COLUMN-PROVENANCE.csv`.

**C9 — Value-per-m² needs a defined aggregation or a descope.** `w44_parcels_stage8.csv` is parcel-level; a precinct layer requires a stated rule (e.g. median `value_per_m2` over R5 parcels, minimum-n gate). Either (a) add that rule to G1/G2 and freeze the parcel file (C1), or (b) drop "value-per-m²" from G2's layer list — it is not a column in any precinct table.

**C10 — Register the donor-leg absence as a named limit, not a hidden gap.** Add to G4/README-SITE: "The gated graph is predominantly owner↔event and cluster↔owner; RECIPIENT nodes have 14 total references and no PRACTITIONER-DYAD target. The explorer must not imply a donor network the data does not contain." This preserves intent while keeping the model honest.

## 4. WHAT IS MISSING

- **A frozen manifest for the five support inputs** (C1). Without it, G1's "reads the FROZEN INPUTS" and G2/G3's feature list are mutually exclusive.
- **Any edge-endpoint resolution spec** (C2). This is the single largest build-time guess; the charge names an adjacency it cannot construct.
- **A machine-readable column→vintage→status table** (C5). The UNOFFICIAL/ESTIMATE/APPROX labels exist only in prose in `deliverables/*.md`; nothing in `tables/` carries them.
- **Exact falsifier commands** for map render, determinism, no-network, toggle completeness, and non-null census (C6).
- **Definitions** of "numeric column", "the precinct tables", and "column-level non-null census".
- **A stated aggregation for value-per-m²** at precinct level, or its removal (C9).
- **An expected-degree/orphan state**: 4,505 nodes have no edges after cluster resolution; the UI spec does not say what to render (C2).
- **A definition of the `evidence_row_id` "link"**: no evidence table is frozen, so it can only be a string, not a hyperlink (C2).
- **A donor/recipient leg**: the graph has no meaningful RECIPIENT connectivity (14 references, 0 PDYAD targets). Either name this limit (C10) or the site will imply a donor network that isn't there.
- **A mechanical internal-only guard**: the privacy posture is a ruling, not a control; nothing in the charge prevents `maps/site/data/` being copied out. This changes fixed intent if amended, so it is a **NAMED QUESTION** to the principal, not a condition: "Should the build emit a `DO-NOT-DEPLOY.md` + a check that no owner/donor fields leave the repo, or is posture-only acceptable?"

## 5. BASIS

Charge under review:
- `charges/CHARGE-W44-SITE-v1.md` — sha256 `e27d09c72f43156378a335c22da82ff2ff68e20e64f48e87f716fb0aacd7340f` (pinned prefix matches).

Frozen inputs actually re-hashed at disk (all prefix-match):
- `verified/stage-1/M1-precincts-2023-2024.zip` `989f6930ae4fed30`
- `verified/stage-1/M4-ward44-boundary.geojson` `cccea265973d05b5`
- `tables/w44_precinct_master.csv` `56bf77016501732a`
- `tables/w44_signals_precincts.csv` `6e5f133fcb25e213`
- `tables/w44_acs_precincts.csv` `2b0836ce72ab3c9a`
- `tables/w44_factions.csv` `365b7b13fcc72820`
- `tables/w44_institutions.csv` `a89ca175cfee844c`
- `tables/w44_transit_points.csv` `9232082a64470c42`
- `attribution/analysis/linkage-graph/nodes.csv` `94bd5c3188a821bf`
- `attribution/analysis/linkage-graph/edges.csv` `ba4f00fe8026c1b8`
- `attribution/analysis/linkage-graph/cluster_geography.csv` `303f741a9a5cc110`
- `attribution/analysis/linkage-graph/entity_events_yearly.csv` `9e53d207d5461a84`
- `attribution/analysis/top20-reductions-v2/top20_cluster_collapsed_v2.csv` `67b2c9f936113ed5`
- `maps/render_stage8b_interactive.py` `5c9590bdf401a9fb`

Unfrozen files probed (measured shas, not part of the charge):
- `attribution/analysis/portfolio-geography/precinct_rollup.csv` `6e3e0c235a7479a1`
- `attribution/analysis/portfolio-geography/pip_audit.csv` `0cddeea38ef22e5d`
- `tables/w44_schoolboard_4a_precincts.csv` `e6463b97a87cadb9`
- `tables/swing_bch_to_surcharge.csv` `c2734142ca1e7389`
- `tables/w44_parcels_stage8.csv` `24775f4d6f53cf45`
- `tables/w44_support_map3.csv` `19f09d8bfd16da69`
- `deliverables/layer-C-strawman.md` `c16dd757d54a9dcd`
- `deliverables/S-map3-census.md` `4153cfdc93c983ef`

Other files read/inspected: `maps/README.md`; `maps/prototype_interactive.html` (size + CDN refs); directory listings of `tables/`, `maps/`, `deliverables/`, `attribution/analysis/portfolio-geography/`. Tools: `geopandas`/`pandas` (M1 schema, CRS, 21/21 join), Python `csv` (census, join rates, byte arithmetic), `google-chrome --version` 158, `firefox --version` 161. No files were modified except this verdict.

REVIEW-COMPLETE
