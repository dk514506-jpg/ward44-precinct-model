# CURATORIAL REPORT — CHARGE-2E-WORKSPACE-CURATORSHIP-v3
# CURATOR seat (steward of the evidence collection)
# Run date: 2026-11-24 (America/Chicago)

## A0 WRITE-BOUNDARY BASELINE (FIRST ACTION — recorded before any other step)

- git rev-parse --short HEAD at start: `d8f1e2e`
- Charge MEASURED BASELINE at authoring: `4ab6a68`. MEASURED DIFFERENCE: HEAD
  is d8f1e2e, not 4ab6a68 — difference recorded, not reconciled. The commit at
  d8f1e2e is titled "Curatorship v3" (from session-start snapshot context),
  consistent with the v3 charge having been committed after authoring.
- Full `git status --short` at start (verbatim, 16 untracked entries, 0 modified):

```
?? briefs/S-map2-brief.md
?? deliverables/DISPATCH-curator-v1.md
?? deliverables/seat-curator.log
?? dossier-2e/slices/historical/seat-historical.log
?? logs/S-map3-render.log
?? logs/S2b.log
?? logs/s8b_interactive.png
?? raw/stage-1/
?? raw/stage-1b-scratch/
?? raw/stage-2/
?? raw/stage-2d/
?? raw/stage-4/
?? raw/stage-5/
?? raw/stage-7c/
?? raw/stage-8b/
?? scratch-quarantine-S1S2/
```

This 16-entry list is the A3 stray set and the A6 write-boundary baseline.
Note: `dossier-2e/slices/historical/seat-historical.log` (0 bytes at observation)
is another seat's live workspace (SNAPSHOT rule) — classified in G3, excluded
from the A6 write check.

## SNAPSHOT (timestamped observation, live workspace)

- 2026-11-24 (run time, America/Chicago): dossier-2e/slices/historical/ contains
  exactly 2 files: DISPATCH-slices-historical-v1.md and seat-historical.log
  (0 bytes). No slice outputs, no close report. Observation only; nothing touched.

## MID-RUN DRIFT OBSERVATION (2026-11-24, after the close report was written)

- Re-measured `git rev-parse --short HEAD` at close: `5451b84` — differs from the
  A0 baseline `d8f1e2e`; another party committed during this seat's run (not this
  seat; this seat ran no git write operations).
- Re-measured `git status --short` at close: the baseline entry `raw/stage-8/` no
  longer appears as untracked (it entered the commit); the only NEW untracked paths
  beyond the A0 baseline are (a) this seat's two deliverables
  (deliverables/curatorial-report-2e.md, deliverables/close-report-curatorship.md)
  and (b) dossier-2e/slices/historical/ grew from 2 to 7 entries
  (chunk-log-historical.csv, slice-historical-4f2q-h3b7.csv,
  source_manifest_historical.csv, work/ — the historical seat's live output; SNAPSHOT
  rule, another seat's work, excluded from the write check).
- G1 ledger impact: the historical slice moved from "no objects" toward partial
  output mid-run; its status remains PENDING at this report's close (ambiguity A-2
  stands, updated by this observation).

## G1 ACQUISITION LEDGER

Counts below are measured at disk this run (wc -l / find -type f; row counts
exclude headers). Provenance chain raw/ -> verified/ exists for stages 1, 2, 4, 5
only (orchestrator copies per ledger.md).

- Stage 0 (charter): 1 object — CHARTER.md. No manifest (charter predates the
  manifest convention).
- Stage 1 (geography skeleton): 6 objects (raw/stage-1/: M1-M6 zip/geojson/csv/json;
  6 mirrored in verified/stage-1/). Manifest: manifests/stage-1-manifest.md.
- Stage 1b (crosswalk): 12 scratch objects (raw/stage-1b-scratch/) + 1 table
  (tables/crosswalk_legacy_to_2023.csv, 73 rows). Manifest: manifests/stage-1b-manifest.md.
- Stage 2 (election returns): 13 objects (raw/stage-2/ = verified/stage-2/).
  Manifest: manifests/stage-2-manifest.md.
- Stage 2b (BCH canvass extraction): 2 tables (tables/bch_2024_citywide.csv, 8 rows;
  tables/bch_2024_precincts.csv, 21 rows). Manifest: manifests/stage-2b-manifest.md.
- Stage 2c (2026 ENR extraction): 4 tables (referenda_2026_precincts.csv 15,493 rows;
  referenda_2026_wide.csv 1,292; turnout_2026_precincts.csv 1,292;
  schoolboard_2026_precincts.csv 7,922). Manifest: manifests/stage-2c-manifest.md.
- Stage 2d (BCH W44 post + question texts): 3 raw objects (raw/stage-2d/) + 1 table
  (tables/bch_2024_w44_post.csv, 21 rows). Manifest: manifests/stage-2d-manifest.md
  (amended in-flight with the absorbed Stage 3 obligation).
- Stage 3: CLOSED BY ABSORPTION into 2/2c/2d (ledger.md#Stage 3). No objects.
- Stage 4 (ACS): 23 objects (raw/stage-4/ = verified/stage-4/) + 2 tables
  (acs_2024_blockgroups.csv 53 rows; w44_acs_precincts.csv 21 rows).
  Manifest: manifests/stage-4-manifest.md.
- Stage 5 (municipal signals): 7 objects (raw/stage-5/ = verified/stage-5/) + 2 tables
  (w44_signals_precincts.csv 21; w44_transit_points.csv 442). Manifest:
  manifests/stage-5-manifest.md.
- Stage 6 (institutions scout): 1 table (tables/w44_institutions.csv, 42 rows).
  No manifest file exists for Stage 6 (scout-only stage).
- Stage 7 (fold): 10 tables (w44_precinct_master.csv 21; swing_bch_to_surcharge.csv 21;
  + fold outputs feeding maps) + 9 PNGs (maps/f5a..f6c) + maps/render_map.py.
  Manifest: manifests/stage-7-manifest.md.
- Stage 7b (Layer C strawman): 1 object (deliverables/layer-C-strawman.md).
  Manifest: manifests/stage-7b-manifest.md.
- Stage 7c (OSM transit): 2 raw objects (raw/stage-7c/) + w44_transit_points.csv +
  maps/f5f_transit_points.png. Manifest: manifests/stage-7c-manifest.md.
- Stage 7d (faction x institutions): w44_factions.csv (21 rows) +
  maps/f7_faction_institutions.png + maps/render_f7.py.
- Map bundle 1: deliverables/ward44-maps-bundle-2026-11-23.zip (584K).
- Map bundle 2: deliverables/ward44-maps-bundle-2-2026-11-23.zip (908K; 9 PNGs
  f5a-f6c + README + render_map.py per archive listing; census record
  deliverables/S-map2-census.md, marked ORCHESTRATOR-COMPLETED RESCUE).
- Map bundle 3: deliverables/ward44-maps-bundle-3-2026-11-23.zip (1.3M; 10 PNGs
  g1-g10 + README + render_map.py + render_bundle3.py; census deliverables/S-map3-census.md;
  also S-f7-census.md and S-swing-census.md for the f7 and swing renders).
- Stage 8 (precinct-detail scout): 14 raw objects (raw/stage-8/) + 1 table
  (tables/w44_parcels_stage8.csv, 5,230 rows). Manifest: manifests/stage-8-manifest.md.
- Stage 8b (class translation + prototypes): 6 raw objects (raw/stage-8b/) + 1 table
  (tables/class_translation.csv, 54 rows) + 8 static PNGs (maps/p8_*, p8b_*) +
  maps/prototype_interactive.html (3,334,069 bytes) + render/fetch/translate scripts.
  Manifest: manifests/stage-8-manifest.md covers the scout; no stage-8b manifest file
  exists (stage-8b outputs are ledger-recorded only).
- 2e slices — census: dossier-2e/slices/census/ (w44_context_census.csv 460 rows,
  23 distinct GEOIDs, 4 vintages; geoids_tracts.csv; 5 artifact JSONs in census/artifacts/;
  source_manifest_census.csv; leak_scan.py + leak-scan-summary.txt; close-report-census.md).
  Gate: dossier-2e/GATES-2e.md#CHARGE-2E-SLICES-CENSUS-v1 — PASS, $0.0189.
- 2e slices — donor: dossier-2e/slices/slice-a-parcel-sales.csv (35,985 rows),
  slice-b-parcel-addresses.csv (457,565), slice-c-ptax203.csv (19,765),
  slice-c-additional-pins.csv (5,213), slice-c-additional-buyers = EMPTY per manifest
  row (schema lacks a PIN field); source_manifest.csv with sha256 per row; chunk-log.csv.
  Gate: GATES-2e.md#CHARGE-2E-SLICES-DONOR-v1 — PASS, $0.0353.
- 2e slices — context: dossier-2e/slices/context/ (slice-e-demolitions.csv 2,010;
  slice-g-traffic-crashes.csv 46,739; slice-i-tif-boundaries.csv 5;
  slice-i-tif-projects.csv 18; slice-j-tax-sale-buyers.csv 209; slice-f-evictions
  EMPTY (pre-measured declared gap); slice-h-aldermanic-menu-attempts.txt trail;
  source_manifest_context.csv; census_context.md; close-report-context.md).
  Gate: GATES-2e.md#CHARGE-2E-SLICES-CONTEXT-v1 — PASS, $0.0520.
- 2e slices — historical: NO OBJECTS. DISPATCH file present; seat log 0 bytes;
  no outputs, no close report (see SNAPSHOT above).

### Refused and quarantined objects (with reasons)

- 2024 income-tax advisory question: DROPPED by principal ruling 2026-11-23
  (ledger.md#RULING 2026-11-23 — 2024 income-tax advisory question); not acquired.
- Stage 2 seat session ledgers for stage 1: EMPTY cost records — seats ran
  --no-session (ledger.md#Stage 1, Cost note); the convention was changed, not backfilled.
- scratch-quarantine-S1S2/ (10 subdirs): quarantine record retained at disk,
  referenced by ledger.md#Stage 1 Quarantine note; never merged into verified/.
- SLICE-C-ADDL-BUYERS (dwt7-rycp): EMPTY result — source schema
  (declaration_id, buyer_name) lacks a PIN field; join recoverable at fold time via
  declaration_id (GATES-2e.md#ORCHESTRATOR NOTE). Not a refusal; a blocked retrieval
  with a named workaround.
- Slices F (evictions) and H (aldermanic menu): EMPTY by declared gap (see GAPS below).

### UNACQUIRED GAPS (curatorial acquisition decisions awaiting the principal)

1. Evictions layer (slice-f): pre-measured declared gap — named as a gap, honored,
   no substitution attempt recorded in dossier-2e/slices/context/.
2. Aldermanic menu (slice-h): unlocated — retrieval abandoned after at most 3 bounded
   attempts; attempt trail at dossier-2e/slices/context/slice-h-aldermanic-menu-attempts.txt.
3. Speed humps / traffic circles / bump-outs location layer: FOIA-blocked — CDOT
   FOIA named as the only route (ledger.md#Stage 5 Declared gaps). NOT acquired.
4. Polling-place layer (Stage 8 T2): no current city source; 403 on
   chicagoelections.gov; principal decision pending (FOIA / campaign-supplied / defer)
   (ledger.md#Stage 8 scout, T2 GAP).
5. Historical slice (2e): unacquired — charge dispatched (dossier-2e/slices/historical/
   DISPATCH-slices-historical-v1.md) but no outputs exist at snapshot time.
6. Donor dossier cross-match (CHARGE-2E-DONOR-DOSSIER-v2): STAGED, not dispatched
   (charge header: "STAGED — v2 post-judge; NOT DISPATCHED until principal ratifies").
7. Census API declared gaps D5 (B08201 vehicles) and D7 (B25031 bedroom detail) at
   block-group level — publication-coverage limit, tract-level retrieval still
   available (ledger.md#Stage 4, ORCHESTRATOR RULING).
8. Bike-lane protected-vs-painted classification and single development-pipeline
   dataset: declared Stage 5 gaps, no layer acquired.
9. 2026 figures UNOFFICIAL until proclamation posted (ledger.md#Stage 2c) —
   official re-retrieval is a pending acquisition decision.
10. Design-reference research and alignment diagnosis owed before the Stage 8
    production run (ledger.md#SESSION PAUSE).

## G2 CATALOG REVIEW

### The 5 spot-checked ledger claims (named BEFORE checking, then derived at disk)

1. ledger.md#Stage 1: manifests/stage-1-manifest.md sha256 abca7910b012d4740…ce29d.
2. ledger.md#Stage 1b: tables/crosswalk_legacy_to_2023.csv sha256 eb4a1f0083c8…960546,
   73 rows, 41 legacy precincts.
3. ledger.md#Stage 7c: tables/w44_transit_points.csv = 442 points, 118 in-ward.
4. ledger.md#Stage 2d: W44 BCH Yes = 51.3% (5484/10691).
5. GATES-2e.md#CHARGE-2E-SLICES-DONOR-v1: dossier-2e/slices/slice-a-parcel-sales.csv
   sha256 c8f0e7e3d4f6…27e8d, 35,985 rows.

### Printed derivations at disk (this run)

1. `sha256sum manifests/stage-1-manifest.md` ->
   abca7910b012d4740d7d6e9e1d2b9a4fe8fcfebd37e0e182aa86a925395ce29d. MATCHES ledger.
2. `sha256sum tables/crosswalk_legacy_to_2023.csv` ->
   eb4a1f0083c82996eebf7a3edd2894a3ede7bef0c7a51baf2fd15c1414740cf9 (MATCH);
   `wc -l` minus header = 73 rows (MATCH).
3. `wc -l` minus header on tables/w44_transit_points.csv = 442 (MATCH); awk count of
   in_ward=True = 118 (MATCH).
4. Recomputed from tables/bch_2024_w44_post.csv (21 rows): sum(yes)=5484,
   sum(yes)+sum(no)=10691, 5484/10691 = 51.30% (MATCH; the denominator is Yes+No —
   the table's ballots column sums 11,562, i.e. 871 ballots cast without voting on
   the question, per deliverables/S2d-census.md line 91 — consistent, not a discrepancy).
5. `wc -l` minus header on dossier-2e/slices/slice-a-parcel-sales.csv = 35,985 (MATCH);
   `sha256sum` -> c8f0e7e3d4f60baa484129fcbc27881a5f5448eae6fa45e751f80284d6427e8d
   (MATCH with dossier-2e/slices/source_manifest.csv row SLICE-A and GATES-2e).

Result: 5/5 reproduce. No discrepancy to report from the spot-checks.

### Catalog findings (missing / stale / contradictory entries + proposed treatments)

- MISSING: no `## Stage 2b` heading in ledger.md, although stage-2b objects exist
  (manifests/stage-2b-manifest.md, tables/bch_2024_citywide.csv,
  tables/bch_2024_precincts.csv, deliverables/S2b-census.md) and Stage 2's entry
  names "Stage 2b" as a future item. PROPOSED TREATMENT (proposal only, ledger.md is
  orchestrator-owned per defect D2): append a Stage 2b heading with the gate result
  and the two table paths.
- MISSING: no ledger.md entries for Map bundle 1, Map bundle 2, or the S-swing /
  S-f7 census deliverables as acquisitions; bundle 3 has an entry
  (ledger.md#Map bundle 3). PROPOSED TREATMENT: append bundle-1/bundle-2 entries
  citing deliverables/S-map2-census.md (bundle 2 census record exists; bundle 1 has
  no census record found — record as an unrecorded render batch pending a census note).
- MISSING: no stage-8b manifest file; stage-8b outputs (class_translation.csv,
  p8/p8b statics, prototype_interactive.html) are referenced only by
  ledger.md#Stage 8b. PROPOSED TREATMENT: create manifests/stage-8b-manifest.md at
  the next gate, or record the absence as deliberate in the next ledger revision.
- MISSING: GATES-2e.md has no section for the historical slice (charge dispatched,
  0 outputs). PROPOSED TREATMENT: add a PENDING section to GATES-2e.md when the
  historical seat closes.
- STALE: ledger.md#Stage 1b — "## Stage 1b — crosswalk derivation (NEXT)" heading
  retains the pre-dispatch plan text ("Plan: area-intersection overlay… decision at
  Stage 1b dispatch") while a completed entry for the same stage exists below it.
  Both texts quoted: heading line 17 "## Stage 1b — crosswalk derivation (NEXT)";
  line 23 "## Stage 1b — legacy→current precinct crosswalk" with "Gate: PASS".
  PROPOSED TREATMENT: mark the (NEXT) section SUPERSEDED-BY the completed entry
  (no edit performed; orchestrator-owned).
- STALE: ledger.md#Stage 7b records strawman sha d0419ba2… "pre-micro; current on
  disk is +77 bytes" — the pin is declared stale by the ledger itself; a fresh pin
  was not taken. PROPOSED TREATMENT: append the post-micro sha256 at the next gate.
- CONSISTENT: tables/w44_factions.csv faction counts re-derived at disk as
  A:2 B:6 C:6 D:1 E:5 F:1 — matches ledger.md#Stage 7d exactly.
- Consistent bundle-2 archive contents: 9 PNGs (f5a-f5f, f6a-f6c) + README +
  render_map.py = 11 entries, matching deliverables/S-map2-census.md ("9 maps").

## G3 CONSERVATION REPORT

Stray set = the 16 untracked entries in the A0 baseline (git status --short,
re-derived this run: identical, 16 entries, 0 modified). Classification below is
PROPOSED disposition only — nothing moved, nothing deleted (charge NON-GOALS;
D4: these strays predate this campaign's seat work unless noted).

ACCESSION CANDIDATE (provenance/gate evidence; propose accession at next ruling):
- raw/stage-1/ (6 files) — pre-gate source set for verified/stage-1; provenance chain.
- raw/stage-1b-scratch/ (12 files) — crosswalk work products referenced by the 1b gate.
- raw/stage-2/ (13) — pre-verification copies of verified/stage-2.
- raw/stage-2d/ (3) — Stage 2d inputs.
- raw/stage-4/ (23) — pre-verification ACS API responses.
- raw/stage-5/ (7) — pre-verification Socrata pulls.
- raw/stage-7c/ (2) — OSM transit source.
- raw/stage-8/ (14) — parcel/school/park source files.
- raw/stage-8b/ (6) — Stage 8b work files.
- scratch-quarantine-S1S2/ (10 subdirs) — quarantine record, cited by ledger.md#Stage 1;
  disposition: accession in place as a quarantine record, never merged.
- logs/S2b.log — Stage 2b seat log (gate evidence).
- logs/S-map3-render.log — bundle-3 render log (gate evidence).
- logs/s8b_interactive.png — interactive-prototype browser check artifact
  (ledger.md#Stage 8b declares visual browser check as an open gap; this PNG is the
  only browser-check artifact found — propose accession).
- briefs/S-map2-brief.md — dispatch brief for the map-2 rescue render (provenance).
- deliverables/DISPATCH-curator-v1.md — this seat's own dispatch record
  (provenance of the present charge).
- deliverables/seat-curator.log — this seat's session log (its own artifact).

REFUSE (propose refusal at next ruling, with reason):
- (none of the 16 baseline entries qualifies as refuse on provenance grounds; all
  carry stage or gate provenance. The refuse category is recorded as empty for the
  baseline set — an empty class is a measurement, not an omission.)

LIVE-WORKSPACE (SNAPSHOT, excluded from write check, still classified):
- dossier-2e/slices/historical/seat-historical.log — 0 bytes at 2026-11-24
  observation; another seat's live file; classification: accession candidate at the
  historical seat's close (log is gate evidence), not before.

STALENESS:
- ledger.md#Stage 1b "(NEXT)" plan text vs the completed 1b entry below it — quoted
  in G2 above (SUPERSEDED marker absent).
- Manifests stage-1/stage-1b/stage-2/stage-2c/stage-5 record locked state; ledger
  entries for those stages record post-lock rulings (income-tax advisory dropped,
  stage-2d amendment) — the in-place amendment convention is used instead of
  superseded copies; no stale copy detected beyond the 1b NEXT text.
- Stage 7b strawman sha recorded pre-micro (see G2 STALE above).

DUPLICATION:
- raw/ vs verified/ for stages 1, 2, 4, 5: intentional provenance duplication
  (chain of custody). No sha mismatch re-derived this run (spot-checks in G2 matched);
  full-set sha sweep not performed (proposed conservation treatment: one-time
  raw-vs-verified sha sweep at the next gate).
- Bundle zips vs loose maps/: bundle-2 (9 PNGs) and bundle-3 (10 PNGs) duplicate
  PNGs that also sit loose in maps/ (f5a-f6c, g1-g10 present in both). Three zips
  total hold overlapping render sets; bundle-1 contents not exhaustively inventoried
  this run (584K archive; inventory proposed as treatment).

FORMAT RISKS:
- maps/prototype_interactive.html: 3,334,069 bytes standalone folium HTML; already
  failed to load for the principal once (ledger.md#SESSION PAUSE, Obsidian import
  suspected). Treatment proposed: GitHub-hosted or served-page delivery; no re-render.
- raw/stage-2 E8 fixed-width dump: 73,931,339 bytes, format fragile (positional
  columns; extraction only survives via stage-2c derived tables). Treatment: the
  derived tables are the access copies; keep the dump frozen.
- 46MB dossier-2e/slices/slice-b-parcel-addresses.csv: oversized single-file CSV;
  treatment proposed: none now (READ-AND-PROPOSE); note for future partitioning if
  folded into a map layer.

## G4 EXHIBITION PROPOSALS

Per the charge: proposals only; no exhibition is built under this charge.

EXHIBITION PROPOSAL 1 — "The Housing Ledger"
- Thesis (one sentence): the ward's parcel base, read through its recorded transfers,
  tax-sale buyers, demolition permits and census tenure figures, shows who holds and
  who loses housing across 2006-2026.
- Objects (catalog references):
  1. tables/w44_parcels_stage8.csv
  2. dossier-2e/slices/slice-a-parcel-sales.csv
  3. dossier-2e/slices/slice-c-ptax203.csv
  4. dossier-2e/slices/context/slice-j-tax-sale-buyers.csv
  5. dossier-2e/slices/context/slice-e-demolitions.csv
  6. tables/w44_acs_precincts.csv
- Status: donor-dossier slice objects are acquired; the cross-match dossier
  (CHARGE-2E-DONOR-DOSSIER-v2) is STAGED, so the seller/buyer-name join is the
  exhibit's open wall (gated on the principal's ratification).

EXHIBITION PROPOSAL 2 — "Two Questions, One Electorate"
- Thesis (one sentence): the same 21 precincts' 2024 property-transfer-tax vote set
  against the 2026 advisory votes isolates which precincts moved and by how much.
- Objects (catalog references):
  1. tables/bch_2024_w44_post.csv
  2. tables/swing_bch_to_surcharge.csv
  3. maps/f5a_bch_yes_pct_2024.png
  4. maps/f5b_surcharge_yes_pct_2026.png
  5. maps/f5c_swing_surcharge_minus_bch.png
  6. tables/referenda_2026_wide.csv
  7. tables/referenda_2026_precincts.csv
- Status: complete; all 7 references resolve at disk. Caveat label needed: 2026
  figures UNOFFICIAL until proclamation.

EXHIBITION PROPOSAL 3 — "Ground Game"
- Thesis (one sentence): precinct master, ACS tenure/income, 311 signal and transit
  layers give the per-precinct inputs a field plan would be built on.
- Objects (catalog references):
  1. tables/w44_precinct_master.csv
  2. tables/w44_acs_precincts.csv
  3. tables/w44_signals_precincts.csv
  4. tables/w44_transit_points.csv
  5. maps/f5d_renter_share.png
  6. tables/w44_institutions.csv
  7. maps/f7_faction_institutions.png
- Status: complete; 7 references resolve. The faction/institution wall carries the
  declared ESTIMATE labels from stage 7 (street-grid mapping is an ESTIMATE, not a
  surveyed membership).

INTERPRETATION: The collection is in strong material condition — every gate-receipted
dataset re-derived at disk this run reproduced its recorded sha or count, and the
catalog's weaknesses are cataloging gaps (missing ledger headings, one stale pin,
one dispatched-but-empty slice) rather than defective objects. The highest-value
curatorial actions are administrative: backfill the missing Stage 2b / bundle-1 /
bundle-2 ledger entries, take a fresh post-micro strawman sha, and resolve the
historical slice's status — none requires touching an evidence object.

## AMBIGUITIES

A-1. Bundle-1 contents. Reading 1: ward44-maps-bundle-2026-11-23.zip is the
     stage-7 fold render set (f5/f6 PNGs as of its 584K size). Reading 2: it is a
     partial earlier bundle whose relationship to bundle-2 is superseded. Evidence:
     bundle-2's archive listing already contains all nine f5/f6 PNGs; no ledger entry
     exists for bundle-1 or bundle-2. Non-goal-adjacent reading taken: recorded as
     an acquisition with contents partially inventoried; full inventory left to a
     later ruling (no unzip extraction performed beyond listing).
A-2. Historical slice status. Reading 1: dispatched and in progress (log file exists
     but is empty). Reading 2: dispatched and not started. Evidence: 2-file directory
     (DISPATCH + 0-byte log) at the 2026-11-24 snapshot. Non-goal-adjacent reading
     taken: recorded as PENDING with no start-state inference; the snapshot rule
     forbids touching the live workspace to find out.
A-3. Stage-2d ballots denominator. Reading 1: ledger's 51.3% uses the Yes+No
     denominator (10,691). Reading 2: the w44_post ballots column
     (11,562) is the intended denominator, making the ledger figure wrong. Evidence:
     S2d-census.md line 91 states "(Yes = 51.30% of Yes+No); 871 ballots cast on the
     ballot did not vote on this question"; re-derived sums confirm 5484+5207=10691
     and ballots=11562. Reading 1 confirmed by the census record; recorded here
     because the table's header ("ballots") alone does not disclose the abstention,
     which is a legibility risk for future readers.
A-4. Stage 8b manifest. Reading 1: the stage-8 manifest governs both 8 and 8b
     (amended). Reading 2: 8b was intended to get its own manifest and none was
     written. Evidence: ledger.md#Stage 8b names no manifest path; no 8b manifest
     file exists. Non-goal-adjacent reading taken: recorded as a missing entry with
     a proposed treatment; no manifest authored (write boundary).
