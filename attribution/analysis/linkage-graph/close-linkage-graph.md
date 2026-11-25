# CLOSE — CHARGE-ATTR-LINKAGE-GRAPH-v1

Compute-only entity-linkage network with temporal, geographic and indicator layers.
No network, no git commits, no deletions, no cleanup or modification of inputs.

## A0 BASELINE (first file action)

git HEAD (full sha): `ac0ead32305f6a959d03647c817bbda0c1890d63`

git status --short (verbatim at dispatch):

```
?? $COMMANDCODE_SCRATCHPAD/
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-D2EXTRACT.log
?? logs/CAP-D2EXTRACTb.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/CAP-PORTGEOb.log
?? logs/CAP-PORTGEOd.log
?? logs/CAP-PORTGEOe.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
?? logs/LINKAGE-GRAPH.log
```

## PRECONDITION VERIFICATION (hard, first action)

Gated close: `attribution/analysis/cluster-portfolio/close-cluster-portfolio.md`
(VERDICT: CLUSTERS-CLEAN). Both consumed outputs exist on disk and their sha256
values equal the gated close's pinned deliverable-sha table exactly:

| output | measured sha256 | gated-close pin | result |
|---|---|---|---|
| attribution/analysis/cluster-portfolio/pin10_cluster_map.csv | e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce | e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce | MATCH |
| attribution/analysis/cluster-portfolio/cluster_portfolio.csv | b76b51ee9494a260916b1a62fabd35df0731e3035bccc226e70ab2a570be21d4 | b76b51ee9494a260916b1a62fabd35df0731e3035bccc226e70ab2a570be21d4 | MATCH |

PRECONDITION: PASS. No PRECONDITION-FAIL-STOP.

## INPUT SHA VERIFICATION (at disk, before build)

| input | measured sha256 | gate source / charge pin | rows (data) | expected | status |
|---|---|---|---|---|---|
| attribution/captures/e1-mailing-address-supplement.csv | e1269fca90cfa4f42d09b5c0c59dedc0f70503ee74e48cb6cf95473c731348af | charge full pin + cluster close | 457,565 | 457,565 | MATCH |
| dossier-2e/dossier-work/d-ownership/owner_year.csv | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 | charge full pin + cluster close | 407,797 | 407,797 | MATCH |
| dossier-2e/dossier-work/d-ownership/appeal_reductions.csv | 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691 | charge full pin + cluster close | 405,582 | 405,582 | MATCH |
| attribution/captures/e2-lobbyist-contributions.csv | 883f0bc11a1714befd912572c5428b0dc12fcf97ca5f381fd7acde7514f3e826 | charge `883f0bc1…e826` | 9,315 | 9,315 | MATCH |
| attribution/captures/e3-business-licenses-ward44.csv | fb1d50a53afab9a2348c16c8cc71884e0811e2a93d132ccfe3e1627cdbf0d28e | charge `fb1d50a5…0d28e` | 1,419 | 1,419 | MATCH |
| attribution/captures/e6-redev-agreements.csv | d0f5168c01b54e0d736cd02341916a6492a75bf90a8b111333fa240551ee162e | gated `attribution/captures/e6e7-close.md` + `.e6e7-census.json` | 318 | 318 | MATCH |
| attribution/captures/e7-matters-sponsored.csv | f9eb2e513bfcf27a24919468b7fcb7f5256a6849bc3661bf7fe418214cc39018 | gated `attribution/captures/e6e7-close.md` + `.e6e7-census.json` | 367 | 367 | MATCH |
| attribution/behavior/practitioner_by_owner.csv | 51239c051109b96079b772bea29b9b7b95b59281dd14ad8ea7def72a8ae2a180 | gated `close-report-attr-behavior.md` (charge prefix `51239c05…`) | 96,901 | 96,901 | MATCH |
| attribution/analysis/cluster-portfolio/pin10_cluster_map.csv | e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce | gated close (above) | 5,133 | 5,133 | MATCH |
| attribution/analysis/cluster-portfolio/cluster_portfolio.csv | b76b51ee9494a260916b1a62fabd35df0731e3035bccc226e70ab2a570be21d4 | gated close (above) | 4,042 | (per gate: 4,042) | MATCH |

All 10/10 sha verifications MATCH; all 10/10 data-row counts equal the gated/charge
values. No SHA-MISMATCH-STOP, no COUNT-DELTA-STOP.

## RULES CARRIED (printed; no interpretation)

- R1 node universe: exact strings, typed OWNER (owner_year `owner_name`, status != BLANK),
  LICENSE-NAME (E3 `legal_name` + `doing_business_as_name`), LOBBYIST (E2 first+last),
  RECIPIENT (E2 recipient), E6-TITLE-ENTITY (E6 title split at earliest ` to provide` /
  ` for TIF`, case-insensitive; failures counted, never guessed). No cross-type merge.
- R2 edges: CLUSTER-CO-ADDRESS (one row per cluster, all clusters, singletons included;
  source_ref=cluster_id, target_ref=deduped/sorted/`|`-joined non-BLANK member owner
  strings, evidence_row_id=cluster_id); ADDR-EXACT (E6 title triple vs E3 address /
  owner_year property_address triple, case-insensitive normalized key); NAME-EXACT-WEAK
  (exact case-insensitive strings across different node types; WEAK is in the label);
  PRACTITIONER-DYAD (practitioner/owner pair from practitioner_by_owner.csv). Every row
  carries evidence_row_id.
- R3 temporal layer: one event row per (entity_string, source-row) incidence; E2 emits
  LOBBYIST and RECIPIENT; E3 uses date_issued; E6 uses introductionDate on its split
  entity; E7 attaches only to exact case-insensitive filingSponsor matches to existing
  node strings; appeal_reductions reaches strings only through owner_year (pin10, year),
  event_row_id = `pin10|year|stage`. Only entity strings seen in >=2 event datasets emit
  event rows. Dated and year-granular tables ship separately; intervals computed,
  uninterpreted.
- R4 geographic layer: per cluster_portfolio row — address_key, member pin10 count and
  list, owner_year property_address value_counts (verbatim), E6 title-address matches,
  E3 license addresses at matching triples, E3 coordinate pairs/missing count. E3 in
  this charge; E5 named only for the separate map-pipeline follow-on. No polygon join.
- R5 indicator screen: flags as columns, unfiltered, one row per cluster plus one row per
  flagged node; no composite score, no ranking by flag count. llc_suffix_flag is
  case-insensitive; trust_flag is a naming-pattern flag, not a legal finding.
- R6 facts-only, no identity resolution: zero characterization language; all name edges
  carry WEAK; no beneficial-owner inference; facts-only scan hit count reported, stems
  never reported.
- AMENDMENT-1: A1 triple derivation via LAWSON-RECORD R2 amended regex with printed
  suffix-normalization map applied identically to both sides; per-row parse_ok; failure
  counts in census. A2 cluster-edge row shape as above. A3 event keying + non-BLANK
  adjacent-change sequences as above. A4 parse-failure accounting in census. R-1 earliest
  split marker (0 both-marker titles). R-2 e1 is provenance/source_datasets only; no
  deliverable consumes an e1 column. R-3 E5 scope-only. R-4 node_id and WEAK orientation
  documented below. R-5 llc_suffix_flag case-insensitive.
- AMENDMENT-2: 10-input universe unchanged; gated estate represented by CITE-AS-GATED /
  EXCLUDE-WITH-REASON, never ingested; no new node/edge type or deliverable.

## ABSORPTION NOTE

Analysis E (committee-money window) is CLOSED-BY-ABSORPTION into
CHARGE-ATTR-LAWSON-RECORD-v1 deliverable D3 (`gift_window_flags.csv`, E2 gifts ×
sponsored-matter introductionDate at ±90/±365 days, flags unfiltered). Not recomputed
here. This charge's node/edge outputs may CITE D3 rows by evidence_row_id only.

## CHECKPOINT 1 — A0 baseline + precondition + input verification

- deliverable done: close file initialized; A0 baseline, precondition PASS, 10/10 input
  sha and row-count verifications, carried rule set and absorption note recorded.
- usage-turns: 7
- usage-estimate: ~95k tokens

## RESUME A0 (AMENDMENT-3, re-baselined at resume first action)

git HEAD (full sha): `e9c77a0270734d0569133978c235e88bb1171631`

git status --short (verbatim at resume; original dispatch status preserved above):

```
?? $COMMANDCODE_SCRATCHPAD/
?? attribution/analysis/linkage-graph/
?? attribution/analysis/names-register/register.csv
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-D2EXTRACT.log
?? logs/CAP-D2EXTRACTb.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/CAP-PORTGEOb.log
?? logs/CAP-PORTGEOd.log
?? logs/CAP-PORTGEOe.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
?? logs/LINKAGE-GRAPH.log
?? logs/LINKAGE-GRAPHb.log
```

Precondition re-verified at resume: both gated cluster-portfolio outputs exist;
sha256 measured equals the gated close pin exactly
(pin10_cluster_map.csv `e0186d2c…1780ce`; cluster_portfolio.csv
`b76b51ee…21d4`). PRECONDITION: PASS (no PRECONDITION-FAIL-STOP).

All 10 input shas re-verified at resume: byte-exact matches to the table above,
and all 10 data-row counts equal their gated values (457,565 / 407,797 / 405,582
/ 9,315 / 1,419 / 318 / 367 / 96,901 / 5,133 / 4,042). No SHA-MISMATCH-STOP,
no COUNT-DELTA-STOP.

## CHECKPOINT 2 — rebuild from scratch (AMENDMENT-3 memory fix, run 1)

- deliverable: `build_linkage_graph.py` amended in place (authored by this seat;
  sha `427c6db78208fa3e68509e270e3d20ccbd7e079430e4740229b97ad75445bd96`).
  Mechanism: pandas `read_csv(chunksize=25000, dtype=str, keep_default_na=False)`
  for every consumed input; only compact join surfaces retained (node map,
  per-pin owner lists/address counters, E6-key-filtered owner triple index, full
  E3 triple index of 1,419 rows); outputs written incrementally with
  `csv.writer.writerows`; no full join materialization; no network.
- deliverable done: rebuilt from scratch, overwriting the OOM intermediates
  (no append, no partial state reused). Measured peak RSS 315,552 KB and wall
  9.00 s (`/usr/bin/time -v`); prior death was ~4.1 GB.
- Semantic alignment with the printed rules restored: appeal events join on
  `(pin10, year)` with distinct owner strings (A3(d)); E3 LICENSE-NAME emits
  `date_issued` dated events (R3); both split markers are searched
  case-insensitively, which recovers the single ` for TIF` title and yields the
  judge basis exactly (276/318 split failures, 42 split successes). The survivor
  figures (nodes 43,767 / edges 100,986) were header-inclusive `wc -l` counts;
  final data rows are nodes 43,767 (one more than pre-fix, from the recovered
  E6 entity) and edges 100,985.
- Row counts (data rows): nodes.csv 43,767; edges.csv 100,985;
  entity_events_dated.csv 214; entity_events_yearly.csv 1,146;
  cluster_geography.csv 4,042; indicator_flags.csv 6,473; script 1 file.
- usage-turns: 15
- usage-estimate: ~205k tokens

## CHECKPOINT 3 — determinism (clean working copy)

- deliverable done: fresh scratch tree mirroring the repo layout; all ten pinned
  inputs copied and sha256 re-verified identical at the copy (table in RESUME A0
  applies byte-for-byte); amended script copied; executed there with the same
  chunked mechanism (peak RSS 315,760 KB). Census stdout diff: IDENTICAL.
  `cmp`: IDENTICAL for all six CSV deliverables; both sha sets below are equal
  cell-by-cell.
- usage-turns: 16
- usage-estimate: ~216k tokens

## CENSUS

### sha256 of deliverables (run 1 == clean-copy run 2, byte-identical)

| deliverable | run 1 sha256 | clean-copy run 2 sha256 |
|---|---|---|
| nodes.csv | 94bd5c3188a821bf2ded657acc823f186a678f61a45ac7d167916a0882f54b13 | 94bd5c3188a821bf2ded657acc823f186a678f61a45ac7d167916a0882f54b13 |
| edges.csv | ba4f00fe8026c1b8bf56a5fb80d0688fb5868f1d22c718d7dfedbbfa15c8e398 | ba4f00fe8026c1b8bf56a5fb80d0688fb5868f1d22c718d7dfedbbfa15c8e398 |
| entity_events_dated.csv | 75d7f3e5cd142360c22e513d893e569e001b67ff7ad6c96452467270424887e5 | 75d7f3e5cd142360c22e513d893e569e001b67ff7ad6c96452467270424887e5 |
| entity_events_yearly.csv | 9e53d207d5461a84de76f9b2aade4d9f52577f59221e86b2bd373fa341b2dde6 | 9e53d207d5461a84de76f9b2aade4d9f52577f59221e86b2bd373fa341b2dde6 |
| cluster_geography.csv | 303f741a9a5cc11063bcf3871f7bade94ca1c3f5554b3fe7a9bddd4a2c5debe6 | 303f741a9a5cc11063bcf3871f7bade94ca1c3f5554b3fe7a9bddd4a2c5debe6 |
| indicator_flags.csv | 2d140bf1c3689894e12228e65a0ef72fbe6e27e827c20c0a57bc890cb4151c97 | 2d140bf1c3689894e12228e65a0ef72fbe6e27e827c20c0a57bc890cb4151c97 |
| build_linkage_graph.py | 427c6db78208fa3e68509e270e3d20ccbd7e079430e4740229b97ad75445bd96 | 427c6db78208fa3e68509e270e3d20ccbd7e079430e4740229b97ad75445bd96 |
| close-linkage-graph.md | this file (written first, appended per checkpoint) | n/a (close file excluded from byte-comparison) |

### Node census

| node_type | count |
|---|---|
| OWNER | 39,209 |
| LICENSE-NAME | 1,683 |
| LOBBYIST | 515 |
| RECIPIENT | 2,318 |
| E6-TITLE-ENTITY | 42 |
| **total** | **43,767** |

- distinct entity_string values: 43,727.
- strings appearing in >=2 node types: 42 (these are the NAME-EXACT-WEAK sources).
- node_id construction (R-4): node keys sorted lexicographically by
  `(node_type, entity_string)`, then assigned `N%07d` from 0000001; the same
  ordering fixes NAME-EXACT-WEAK orientation (earlier key = source_ref, later key
  = target_ref, evidence_row_id = earlier anchor + `|` + later anchor). Strings
  are never merged across node types.

### Edge census

| edge_type | count |
|---|---|
| CLUSTER-CO-ADDRESS | 4,042 |
| PRACTITIONER-DYAD | 96,901 |
| NAME-EXACT-WEAK | 42 |
| ADDR-EXACT | 0 |
| **total** | **100,985** |

- CLUSTER-CO-ADDRESS clusters covered 4,042 / 4,042 cluster_portfolio rows
  (singletons included, one row per cluster, member owner-string set deduped and
  `|`-joined); no cluster is left unreferenced.
- ADDR-EXACT = 0 measured: no E6 title triple coincides with an E3 address triple
  or a non-BLANK owner_year property_address triple under the A1 normalized key.
  Carried as a measured zero, not backfilled or guessed.
- Every edge row carries `evidence_row_id` (CLUSTER = cluster_id; NAME-EXACT-WEAK
  = both node anchors; PRACTITIONER-DYAD = owner|source_dataset|practitioner;
  ADDR-EXACT = e6 record + source-row id). 0 unresolved practitioner owner rows.

### Events (R3)

- entities appearing in >=2 event datasets: 30.
- dated event rows: 214 (e2 180 / e3 34 / e6 0 / e7 0), with `interval_days`
  computed between consecutive same-entity dated rows and shipped uninterpreted.
- year-granular event rows: 1,146 (all appeal_reductions via the pinned
  `(pin10, year)` join; `event_row_id = pin10|year|stage`, multiplicity carried).
- E7 filingSponsor non-matching rows: 367 / 367 (counted, no events invented).
- No sequence claims beyond the printed sort order.

### Geography (R4)

- clusters with >=1 E6 title-address match: 2.
- clusters with >=1 E3 license-address match: 107.
- E3 rows lacking lat/lon: 35 (carried, never guessed); no polygon join.
- E6 titles carrying an address triple: 212 / 318.

### Indicators (R5, flags as columns, unfiltered)

| flag column | value counts |
|---|---|
| single_address_cluster | TRUE 3,647 / FALSE 395 / BLANK (node rows) 2,431 |
| trust_flag | TRUE 417 / FALSE 2,014 / BLANK (cluster rows) 4,042 |
| street_pattern_flag (inherited R6) | STREET 414 / NONE 3,628 / BLANK (node rows) 2,431 |
| llc_suffix_flag (case-insensitive) | TRUE 2,014 / FALSE 417 / BLANK (cluster rows) 4,042 |

- one row per cluster (4,042) plus one row per flagged node (2,431) = 6,473 rows.
- owner_sequence_change_count is a mechanical per-pin10 adjacent-string diff over
  year-ascending NON-BLANK owner strings; 334 distinct values, summed per cluster.
- first_appearance_year is min year of an owner string in owner_year (node rows).
- No composite shell score and no ranking by flag count. trust_flag is a naming
  pattern only, not a legal finding.

### A4 parse-failure accounting

| source | parse ok | parse fail | basis |
|---|---|---|---|
| E6 title split | 42 | 276 | judge basis 276/318 MATCH; earliest-marker tie-break, 0 both-marker titles |
| E6 title address triple | 212 | 106 (no triple; not a parse failure) | per-row parse_ok; missing markers counted, never guessed |
| E3 address triple | 1,188 | 231 | per-row parse_ok; failures counted, never guessed |
| owner_year property_address triple | 393,865 | 13,929 | same normalized key as E3 |

### Facts-only scan

- scan ran over all six CSV deliverables: 117 raw substring hits (all inside
  verbatim source strings — entity names, owner sets and address strings copied
  from frozen inputs). Generated-vocabulary scan (headers, edge_type, node_type,
  dataset, granularity, scope and flag values): 0 hits. No authored
  characterization language; stems constructed at runtime and never printed.

### Absorption

- Analysis E CLOSED-BY-ABSORPTION into CHARGE-ATTR-LAWSON-RECORD-v1 deliverable
  D3 `gift_window_flags.csv` (gate 9c7578a): 3,586 +/-90d / 13,218 +/-365d,
  flag-not-filter; not recomputed here. Graph rows may CITE D3 by evidence_row_id.

### TOTALITY (AMENDMENT-2: CITE-AS-GATED + EXCLUDE-WITH-REASON)

| artifact | gated row count | gate commit | reason |
|---|---|---|---|
| LAWSON D3 gift windows | 13,218 flag rows (3,586 / 13,218 cited figures) | 9c7578a | CITE / DUPLICATE (E absorbed) |
| E20 owner-donor bridge | 150 donors | 19233d9 | CITE |
| E21 practitioner_geography | 528 | 1691f89 | CITE |
| E19 permit timing | 83 permit-distance transitions (73.5% within 1yr) | b74396e | CITE |
| E16 concentration / gradient | 135,194 certified events | 3f1ec14 | CITE |
| pip_audit assignment counts | 4,042 (2,345 / 939 / 758) | 1691f89 | CITE |
| E17 disposition ledger | 8,713 | a558809 | CITE |
| E18 disposition ledger | 8,713 | 5a8b3b9 | CITE |
| E22 block-group panel | 196 | 3f24fe6 | WALL (W-3; ecological association only, controlled t=-0.015 p=0.988 never re-interpreted) |
| E15 respondents | 8,713 | 8fa455f | WALL (W-1; person names barred as nodes/edges) |
| E5 contact/applicant names | 57,678 register rows | e9c77a0 | WALL (W-1 governs the graph, not the register) |
| D2 donor strings | 187 (150 distinct donors) | 8e85610 | WALL (W-2; no donor nodes or fenced re-emission) |

- geocache coordinate ingest (AMENDMENT-2 optional-safe) not exercised: no schema
  change, no new deliverable; R4 ships pin10 lists for the map-pipeline follow-on.
- The charge's 10-input universe is unchanged; no cited artifact was recomputed or
  re-emitted as graph rows; no off-manifest finding was acted on.

## VERDICT

LINKAGE-CLEAN

## CHECKPOINT 4 — close complete

- deliverable done: all seven charge deliverables present under
  attribution/analysis/linkage-graph/; census, determinism double-sha table,
  parse-failure accounting, facts-only scan, absorption and TOTALITY table
  written. Inputs unmodified after build (sha re-verified at both copies).
- usage-turns: 19
- usage-estimate: ~248k tokens
- projected-cap-breach: false (turn cap 40)
