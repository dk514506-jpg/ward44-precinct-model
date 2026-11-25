# CHARGE-ATTR-LINKAGE-GRAPH-v1 — entity-linkage network + temporal/geographic/indicator layers (compute-only; composite analyses A–D)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. This file is the seat prompt body; it begins with a non-`---` text
character.

## PRECONDITION (hard)
This charge consumes the cluster-portfolio outputs (CHARGE-ATTR-CLUSTER-PORTFOLIO-v1,
in flight at authoring). DISPATCH IS BLOCKED until that charge is GATED PASS.
At first action, verify
`attribution/analysis/cluster-portfolio/pin10_cluster_map.csv` and
`cluster_portfolio.csv` exist AND their sha256 values match the gated close
file `attribution/analysis/cluster-portfolio/close-cluster-portfolio.md`.
Missing or sha-mismatched → PRECONDITION-FAIL-STOP (write the close file with
the blocker, deliver nothing else).

## Scope note (principal-approved composite analyses)
This charge executes **A (entity-linkage network), B (temporal co-occurrence
per actor), C (geographic co-location), D (shell-entity indicator screen)**.
**E (committee-money window) is CLOSED-BY-ABSORPTION into
CHARGE-ATTR-LAWSON-RECORD-v1 deliverable D3** (same join: E2 gifts ×
sponsored-matter introduction dates at ±90/±365-day windows, flag-not-filter)
— recomputing it here would duplicate a gated deliverable; this charge's
node/edge outputs may CITE D3's rows by evidence_row_id. Absorption recorded
here and in the close file, per the absorption-protocol pattern.

## Discovery basis (all inputs frozen and gated; cite, don't re-probe)
FIRST ACTION: verify every input sha256 at disk (cluster-portfolio outputs
against their gated close file; the rest against the table below). Mismatch
= SHA-MISMATCH-STOP.

| input | sha256 | rows | used by |
|---|---|---|---|
| attribution/captures/e1-mailing-address-supplement.csv | e1269fca…348af | 457,565 | A |
| dossier-2e/dossier-work/d-ownership/owner_year.csv | ba217009…3392 | 407,797 | A, B, D |
| dossier-2e/dossier-work/d-ownership/appeal_reductions.csv | 525c5ef3…e691 | 405,582 | B |
| attribution/captures/e2-lobbyist-contributions.csv | 883f0bc1…e826 | 9,315 | A, B |
| attribution/captures/e3-business-licenses-ward44.csv | fb1d50a5…0d28e | 1,419 | A, B, C |
| attribution/captures/e6-redev-agreements.csv | (verify at disk) | 318 | A, B, C |
| attribution/captures/e7-matters-sponsored.csv | (verify) | 367 | B |
| attribution/behavior/practitioner_by_owner.csv | 51239c05… (verify full sha at disk from the gated close) | 96,901 | A |
| attribution/analysis/cluster-portfolio/pin10_cluster_map.csv | (verify vs gated close) | 5,133 | A, C |
| attribution/analysis/cluster-portfolio/cluster_portfolio.csv | (verify vs gated close) | (per gate) | A, D |

Gated facts carried: E2 has NO employer column; E6 developer name is in
`title` free text (213/318 titles carry a street address); E3 has no
individual holder column; sponsorType only ever 'Sponsor'; 31 E2 rows carry
pre-2000 contribution_date (measured artifact, carried uninterpreted); 35
E3 rows lack lat/lon.

## MECHANICAL RULES (printed; outputs ship UNFILTERED with flags)
R1 NODE UNIVERSE: nodes are exact strings, typed by source:
   OWNER (owner_year owner_name, non-BLANK), LICENSE-NAME (E3 legal_name +
   doing_business_as_name), LOBBYIST (E2 first+last), RECIPIENT (E2
   recipient), E6-TITLE-ENTITY (E6 titles — the string before the first
   occurrence of ' to provide' or ' for TIF', mechanical split; parse
   failures counted, never guessed). Strings are NOT merged across types;
   the same byte string appearing in two types is TWO nodes plus a
   NAME-EXACT-WEAK edge.
R2 EDGE TYPES (every edge row cites evidence_row_id in its source dataset):
   - CLUSTER-CO-ADDRESS (strong): two OWNER nodes whose pins share a
     cluster_id in the gated cluster map. Edge rows at CLUSTER level (one
     row per cluster listing member owner-string set), not pairwise
     explosion.
   - ADDR-EXACT (strong): an E6 title-extracted street triple matches an
     E3 address triple or an owner_year property_address triple
     (case-insensitive triple: number + direction + street token).
   - NAME-EXACT-WEAK (weak): exact case-insensitive string across different
     node types. The token WEAK is part of the edge_type value in every row.
   - PRACTITIONER-DYAD (strong): a (practitioner, owner) pair present in
     practitioner_by_owner.csv.
R3 B TEMPORAL LAYER: for each entity string that appears in >=2 event
   datasets, an event table: dataset, event_date (contribution_date /
   date_issued / introductionDate / year for reductions — year-granular
   rows carry `granularity=YEAR`), event_row_id. Output: one CSV per
   granularity; NO sequence claims beyond the printed ordering; interval
   columns (days between consecutive dated events) are computed and
   shipped, uninterpreted.
R4 C GEOGRAPHIC LAYER: address-triple co-location table — for each
   cluster_portfolio row: address_key, member pin10 count, property street
   names (from owner_year property_address, verbatim, value_counts), E6
   title-address matches, E3 license addresses at matching triples. Pins'
   lat/lon: E3/E5 only (35 E3 rows lack it — counted). NO polygon join in
   this charge: the choropleth render is a separate map-pipeline follow-on
   (the C table carries pin10 lists, which is what the render consumes).
R5 D INDICATOR SCREEN (flags as columns, unfiltered, per cluster/node):
   - single_address_cluster (pin10_count == 1)
   - first_appearance_year (min year of the owner string in owner_year)
   - owner_sequence_change (per pin10: the owner-year sequence changes
     string at year t -> t+1 — from owner_year, mechanical diff; count per
     cluster)
   - trust_flag (owner string contains 'TRUST', case-insensitive — a
     naming-pattern flag, NOT a legal finding)
   - street_pattern_flag (inherited from cluster_portfolio's R6 screen)
   - llc_suffix_flag (owner string ends in LLC/LTD/INC/Corp., mechanical)
   Flags are columns. No composite "shell score". No ranking by flag count
   in this charge.
R6 FACTS-ONLY + NO IDENTITY RESOLUTION (same walls as LAWSON-RECORD R5/R6):
   zero characterization language; name edges always carry WEAK; no
   beneficial-owner inference; the close file states the facts-only scan
   ran + hit count, never the stems.

## Deliverables (all under attribution/analysis/linkage-graph/)
1. `nodes.csv` — `node_id,entity_string,node_type,source_datasets`
2. `edges.csv` — `edge_type,source_ref,target_ref,evidence_row_id` (R2)
3. `entity_events_dated.csv` / `entity_events_yearly.csv` (R3)
4. `cluster_geography.csv` (R4)
5. `indicator_flags.csv` (R5, one row per cluster + per flagged node)
6. `build_linkage_graph.py` (deterministic, no network)
7. close file `close-linkage-graph.md`

## Determinism check
Re-execute the script from a clean copy; all outputs byte-identical; both
sha sets recorded.

## First action (A0 baseline + precondition check)
Close file records: git HEAD (full sha), full `git status --short`, the
precondition verification result, and all input sha verifications.

## Checkpoint blocks (write-first; append after each deliverable)
Each append: deliverable done, row counts, T1 lines (`usage-turns:`,
`usage-estimate:`). Burn-rate rule with CAP-BREACH-STOP at the next
deliverable boundary.

## Census (close file)
- sha256 of every deliverable + determinism double-sha table.
- Node census: count by node_type; distinct entity_string count; strings
  appearing in >=2 types (count — these are the NAME-EXACT-WEAK sources).
- Edge census: count by edge_type; CLUSTER-CO-ADDRESS clusters covered vs
  cluster_portfolio total.
- Events: entities with >=2 datasets (count); dated vs year-granular event
  counts.
- Geography: clusters with >=1 E6 title-address match (count); E3 matches;
  pins without lat/lon carried.
- Indicators: value_counts of each flag (counts only).
- Facts-only scan: ran + hit count (never the stems).
- Absorption note: E recorded as CLOSED-BY-ABSORPTION with the D3
  cross-reference.

## Acceptance (verdict vocabulary — use exactly these tokens)
- LINKAGE-CLEAN: precondition verified; all input shas verified; node/edge
  censuses complete; determinism byte-identical; no characterization hits;
  every edge row carries evidence_row_id.
- PRECONDITION-FAIL-STOP: cluster-portfolio outputs missing or sha-mismatched
  → write the blocker, deliver nothing else, end.
- COUNT-DELTA-STOP: any input row count differs from its gated value →
  stop, write both figures verbatim, end.
- SHA-MISMATCH-STOP: any input sha mismatch → stop and report.
- CAP-BREACH-STOP: T1 projection exceeds the turn cap → stop at the next
  deliverable boundary with the resume point recorded.

## SHARED RULES (verbatim)
- Write-first cadence: append close-file checkpoints after each deliverable.
- Batch shell commands per turn; no open-ended exploration beyond this
  charge's named files.
- Do not clean, tidy, or modify any input file. Other seats may be live;
  their workspaces are snapshots, never tidied.
- No git commits. No deletions. No network access.
- Off-manifest findings are REPORTED in the close file, never acted on.
- The checkpoints are your resume surface — keep them current.

## Cost gate
Compute-only, GOAT-billed cmd lane, session persisted (--no-session
prohibited). Turn cap: 40.

## AMENDMENT-1 (judge folds A1–A4 + R-1..R-5, 2026-11-25)
A1 (R2 ADDR-EXACT triple derivation pinned): E6 titles parse via
LAWSON-RECORD R2's amended regex (case-insensitive, suffix-normalization
map); E3 `address` and owner_year `property_address` parse to the SAME
(number, direction, street-name-token-excluding-type-suffix) shape,
case-insensitive. Per-row parse_ok flag; per-source failure counts in the
census; failures counted, never guessed.
A2 (R2 CLUSTER-CO-ADDRESS row shape pinned): one row per cluster for ALL
clusters (singletons included); source_ref = cluster_id; target_ref =
member owner-string set (non-BLANK owner_year strings of member pins),
deduped, sorted ascending, '|'-joined (cluster-portfolio R4 convention);
evidence_row_id = cluster_id.
A3 (R3 event keying + R5 sequences pinned): (a) an E2 row emits an event
for its LOBBYIST string AND its RECIPIENT string; (b) E6 events attach to
the row's own extracted title entity (introductionDate; split-failed rows
counted, no event); (c) E7 events attach to node strings exactly matching
`filingSponsor` (case-insensitive; non-matching rows counted, no events
invented); (d) appeal_reductions events reach entity strings ONLY via the
owner_year (pin10, year) join — one event per (owner string, reduction row)
incidence, multiplicity carried, never resolved; event_row_id = composite
(pin10, year, stage); (e) R5 owner_sequence_change: per pin10,
year-ascending sequence of NON-BLANK owner strings (BLANK rows excluded),
counting adjacent-row string changes.
A4 (Census): parse-failure accounting added — E6 title split-failure count
(judge basis: 276/318 titles match neither split marker) + ADDR-EXACT
parse-failure counts for E3 and owner_year.
R-1: split tie-break = earliest occurrence of either marker (moot here:
0 both-marker titles measured).
R-2: e1's role in the input table is provenance/source_datasets only — no
deliverable consumes an e1 column.
R-3: R4's "E3/E5 lat/lon" wording is scope-only: E3 in this charge; E5
named for the map-pipeline follow-on (E5 not an input here).
R-4: the close file documents node_id construction and NAME-EXACT-WEAK
orientation: lexicographic by (node_type, entity_string).
R-5: llc_suffix_flag is case-insensitive (stated explicitly).


## AMENDMENT-2 (totality posture, judge 2026-11-25 — CITE-AS-GATED + EXCLUDE-WITH-REASON)
The post-authoring gated estate is REPRESENTED by citation and explicit exclusion, NOT by ingestion.
The charge's 10-input universe is UNCHANGED. No new node type, no new edge type, no new deliverable.
(a) CITED-AS-GATED (figures may be cited by evidence_row_id / gated-close reference in the close census
and node source_datasets; never recomputed, never re-emitted as graph rows): LAWSON D3 gift windows
(3,586 +/-90d / 13,218 +/-365d); E20 bridge census (150 donors: 121 NEITHER / 25 OWNER-ONLY /
4 LOBBYIST-CLIENT-ONLY / 0 BOTH); E21 practitioner_geography practitioner-to-precinct spreads;
E19 permit-timing finding (73.5% within 1yr); E16 concentration/gradient figures; pip_audit assignment
counts (2,345 ASSIGNED / 939 APPROX-BOUNDARY / 758 NOT-ASSIGNED); E17/E18 disposition ledgers (counts
only). (b) OPTIONAL SAFE INGEST (no schema change): geocache coordinates joined on existing
address_key for R4 rows; unmatched/Tie counted, never guessed; bbox-filter before any render per gate
observation c0e2ec7. (c) EXCLUDED-WITH-REASON (MUST NOT node-ify, extends R6): W-1 — E15 `respondents`
and E5 contact-name fields are person names under E17/E18 exclusion walls: no RESPONDENT/APPLICANT
nodes, no edges keyed on them (E15 address triples may inform R4 co-location ONLY via the existing
ADDR-EXACT shape, unattributed to respondents); W-2 — D2 donor strings are not graph nodes (E20
exact-string R1-R4 + LAWSON D3 already gate donor identity and gift timing; NAME-EXACT-WEAK MUST NOT
re-emit fenced matches); W-3 — no edge/node annotation with E22 block-group/pin rates or appeal-success
associations (ECOLOGICAL-ASSOCIATION ONLY; the controlled null t=-0.015, p=0.988 MUST NOT be
re-interpreted as entity signal). (d) Census: close file carries a TOTALITY table — per excluded
artifact: gated row count, gate commit, one-line reason (CITE / WALL / DUPLICATE / DERIVED-SIBLING).


## AMENDMENT-3 (OOM recovery, 2026-11-25 — resume contract)
The v1 build seat was OOM-KILLED by the user-slice memory cgroup
(CONSTRAINT_MEMCG at ~4.1GB anon-rss; kernel log verified) — an
infrastructure death, not a work failure. Survivors at disk:
`attribution/analysis/linkage-graph/` nodes.csv (43,767 rows), edges.csv
(100,986 rows), build_linkage_graph.py, close (Checkpoint 1 done: A0 +
precondition PASS + 10/10 input shas verified).
- RESUME CONTRACT: sha-verify the existing build script; the seat AUTHORED
  it and may amend it. REQUIRED mechanism fix: chunked/streaming execution —
  pandas read_csv with chunksize, incremental node/edge writes, peak RSS
  kept well below the cgroup limit; never hold the full join space in
  memory at once.
- REBUILD from scratch is correct (CPU cost ~52s; the partial outputs are
  deterministic intermediates, not trusted state). Do NOT resume-append into
  the partial CSVs; overwrite.
- Checkpoint cadence unchanged; after the rebuild, run the determinism
  re-run (clean-dir byte-identical) as the acceptance requires.
- Memory discipline applies to the determinism re-run as well.
- All AMENDMENT-2 terms (cite-and-exclude, W-1/W-2/W-3, TOTALITY census)
  verbatim.
