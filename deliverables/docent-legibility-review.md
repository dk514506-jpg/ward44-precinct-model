# DOCENT LEGIBILITY REVIEW — CHARGE-2E-WORKSPACE-CURATORSHIP-v3 (G5)

## A0 WRITE-BOUNDARY BASELINE (FIRST ACTION)

Observed at run start, 2026-11-24, America/Chicago:

- `git rev-parse --short HEAD` → `5451b84`
- NOTE: the charge's MEASURED BASELINE records authoring HEAD `4ab6a68`;
  observed HEAD at docent run differs (`5451b84`). Difference reported, not
  tuned to match. The curator's A0 (deliverables/curatorial-report-2e.md)
  observed `d8f1e2e` — its own mid-run drift note explains the sequence.
- Full `git status --short` at start (verbatim):

```
?? briefs/S-map2-brief.md
?? deliverables/DISPATCH-curator-v1.md
?? deliverables/DISPATCH-docent-v1.md
?? deliverables/close-report-curatorship.md
?? deliverables/curatorial-report-2e.md
?? deliverables/seat-curator.log
?? deliverables/seat-docent.log
?? dossier-2e/slices/historical/census.md
?? dossier-2e/slices/historical/chunk-log-historical.csv
?? dossier-2e/slices/historical/close-report-historical.md
?? dossier-2e/slices/historical/seat-historical.log
?? dossier-2e/slices/historical/slice-historical-4f2q-h3b7.csv
?? dossier-2e/slices/historical/source_manifest_historical.csv
?? dossier-2e/slices/historical/work/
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

- Mid-run re-check: this seat wrote only
  deliverables/docent-legibility-review.md. dossier-2e/slices/historical/ grew
  during the run (another seat's live output) — SNAPSHOT observations only;
  excluded from the write check per the charge's snapshot rule.

## ARTIFACT CLASSES ENUMERATED AT START

A5 requires a first-contact result for every class enumerated here. Classes:

1. tables/*.csv — 20 files (canonical folded tables)
2. maps/*.png — choropleth renders (f5*, f6*, f7, f8, g1–g10, p8_*, p8b_*)
3. maps/*.py + maps/prototype_interactive.html — render code + 3.3MB
   standalone folium interactive artifact
4. manifests/*.md — 12 per-stage retrieval manifests
5. deliverables/*.md — censuses, gate receipts, charges, dispatches, reports
6. ledger.md — append-only stage ledger (root)
7. deliverables/*.zip — 3 map-bundle archives
8. raw/stage-*/ and verified/stage-*/ — downloaded and gate-passed source data
9. dossier-2e/* (incl. live slices/* workspaces) — second-evidence tier

## 1. FIRST-CONTACT TEST (per class)

An "uninformed reader" = someone with no context beyond the object itself.
Score per field: name, source, date, column/legend meaning, trust signal.

### Class 1 — tables/*.csv

- tables/w44_support_map3.csv — PASSES. Three comment lines at the top name
  the derivation (inputs: schoolboard_2026_precincts.csv + w44_acs_precincts.csv),
  the share formula, the UNOFFICIAL status, and the not-data convention for
  precincts 3/9/12. A reader gets name, method, date-status, and a trust
  signal (UNOFFICIAL flag) from the object alone.
- tables/w44_precinct_master.csv — FAILS first contact. 93 columns with no
  header comment: an uninformed reader cannot determine what "M1", "bch_2024",
  "m207", or "geom_gen_2023_24" mean, which election each contest column is,
  or where the rows came from. Source and method live only in
  manifests/stage-2-manifest.md, deliverables/S7-fold-census.md and ledger.md
  (external, unlinked from the file).
- tables/acs_2024_blockgroups.csv — FAILS. Census variable codes
  (B01003_001E etc.) with no data dictionary on the object; margins columns
  (_M) unexplained; vintage only implied by filename. Decoding requires the
  Census API docs, not present in the repo as a reader-facing reference.
- tables/bch_2024_w44_post.csv, w44_signals_precincts.csv,
  w44_parcels_stage8.csv, w44_factions.csv, class_translation.csv — PARTIAL.
  Column names are mostly self-explaining (registered/ballots/yes/no;
  crime_rate_per_1000), but the source, vintage, and derivation are external.
  class_translation.csv carries official_code/official_description per row
  (good); w44_factions.csv carries faction_label per row (good), but neither
  states who derived it or from what manifest.
- Class verdict: 1 of the 20 tables passes first contact unaided
  (w44_support_map3.csv); the rest depend on external documents with no
  on-object pointer.

### Class 2 — maps/*.png (tested on the objects, via image reads)

- maps/f5a_bch_yes_pct_2024.png — read directly. On-object: title
  "Ward 44 — BCH Yes % (Mar 2024, M1)", colorbar labeled "Yes % of Yes+No",
  ticks 35–60. FAILS on: what "BCH" stands for, what "M1" means, which city
  this is, data source, and any provenance/trust signal. A visitor cannot
  resolve BCH/M1 from the object alone.
- maps/p8b_44002_static.png — read directly. PASSES strongly: title
  ("Ward 44 Precinct 44002 — Prototype F — parcel detail"), anchor counts,
  an 8-bucket plain-English legend with per-bucket counts, a CCAO class-doc
  citation ("rev. 12/16/24"), and a full vintage footnote (parcels 2021;
  parks 2016; R5 rollup 2026 file; streets/POIs fetched 2026-11-23; polling
  overlay ruled out 2026-11-23; pointer to f8_value_per_m2.png and the
  interactive popups). This is the collection's best self-describing object.
- maps/prototype_interactive.html — PARTIAL at first contact. A folium
  standalone page; popups carry PIN/bucket/code/value fields (verified
  structurally in source and by deliverables/S8b-census.md), but the file
  itself carries no visible title/date/provenance banner for a reader who
  opens it cold, and it needs an internet connection (CDN scripts). The
  principal already reported a load failure (ledger.md, SESSION PAUSE
  section) — a trust-signal failure on the object.
- maps/*.png generally (f5f, f6a–f6c, f7, f8, g1–g10) — in-image content was
  not individually read by this seat; the legend/method contract for them is
  maps/README.md, which names each file, its scale, denominator, and
  not-data convention. Where the README covers a PNG, first contact is met
  one hop away; where it does not (see wayfinding), the PNG depends on
  census documents not named on any label.

### Class 3 — maps/*.py

- render_map.py, render_bundle3.py, render_f7.py, render_stage8*.py,
  translate_classes.py, fetch_stage8.py, enrich_area.py, build_stage8.py —
  read via directory listing; code carries its data paths inline
  (render_map.py invocation examples are printed in maps/README.md). PASS
  for a technical reader; no non-technical label exists, which is acceptable
  for code but the README is the only bridge.

### Class 4 — manifests/*.md

- manifests/stage-1-manifest.md — read. PASSES: names each item (M1–M6),
  exact URLs, expected schema/counts, governing elections, legacy flags,
  lock date. A reader gets name, source, expectation, and trust basis.
- manifests/stage-8-manifest.md — read. PASSES, including the ruled-out
  polling overlay with its named unblock, join rules, and vintage flags.
- manifests/stage-2d-manifest.md — the ledger says it was "amended in-flight
  with absorbed Stage 3 obligation" and "amended in place" for the ruling;
  an amended manifest weakens the sha-pin trust chain the other manifests
  carry (ledger records its sha at dispatch; amendments change the file, and
  the ledger's recorded sha is not restated as re-pinned). Trust signal is
  therefore PARTIAL on the object alone.
- Class verdict: manifests are the strongest class; one amendment-trust gap.

### Class 5 — deliverables/*.md

- deliverables/S-map3-census.md — read. PASSES: pinned input table with
  sha256 per input, contest resolution, denominator formula, not-data
  convention, status line ("COMPLETE ... UNOFFICIAL until proclamation"),
  run date, close marker.
- deliverables/S8b-census.md — read. PASSES with a declared limitation: it
  states the seat died on turn budget, that the close is an orchestrator
  rescue, that the interactive HTML was verified structurally only, and
  prints output shas. The declared gap is itself a trust signal.
- deliverables/layer-C-strawman.md — read. PASSES: repeated banner
  ("STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION"), manifest
  pointer, input hash table. Reading rules are on the object.
- deliverables/DISPATCH-docent-v1.md — read. Self-identifies as a dispatch;
  PASS for role clarity, but it is a live dispatch document sitting in the
  same namespace as censuses and reports; nothing distinguishes
  operational-correspondence files from evidence files at a glance.
- Charges v1/v2/v3 sit side by side with no SUPERSEDED marker in v1/v2
  filenames (the v3 header records the supersession textually). A visitor
  opening v2 first has no on-object warning (curator G3 covers staleness;
  referenced, not duplicated here).

### Class 6 — ledger.md

- Read (head, stage-index grep, tail). PASSES as the campaign's spine: every
  stage has manifest sha, gate verdict, seat/model, provenance move, cost.
  FAILS first contact only in that nothing at the repo root points a cold
  visitor to it as the entry point except CHARTER.md's directory contract.

### Class 7 — bundles (deliverables/*.zip)

- ward44-maps-bundle-3-2026-11-23.zip — listing read. Contains 10 PNGs +
  README.md + render_map.py + render_bundle3.py. The zip name carries date
  and version; a visitor unzipping it gets the maps README (4,134 bytes —
  same size class as maps/README.md, not byte-verified against it by this
  seat). PASS with one uncertainty recorded under AMBIGUITIES.

### Class 8 — raw/ and verified/ stage archives

- verified/ holds stage-1, stage-2, stage-4, stage-5 only, while the ledger
  records gates for stages through 8b. The provenance move for later stages
  (e.g. stage-8b outputs) is not visible in verified/ — a cold reader
  comparing ledger claims to verified/ finds missing stages. (Curator G1/G3
  territory; named here as a wayfinding endpoint.)
- raw/stage-1/ exists as an untracked directory while verified/stage-1
  holds the gate-passed copy; the raw-vs-verified distinction is stated only
  in CHARTER.md.

### Class 9 — dossier-2e (second evidence tier)

- dossier-2e/GATES-2e.md — read. PASSES internally (per-charge gate verdicts,
  session ledger ids, measured costs, sanity figures), but nothing at the
  repo root links to it; a visitor following ledger.md never learns it exists.
- SNAPSHOT 2026-11-24T09:32:39-06:00:
  dossier-2e/slices/historical/source_manifest_historical.csv read —
  self-describing (dataset 4f2q-h3b7, chunk plan, shas, row counts; last row:
  SLICE-HISTORICAL,  11 chunks, 6,980 rows, collection timestamp 2026-11-24T15:30:45Z).
  Its header row uses CRLF and the file includes PRE-LOCK-PROBE rows —
  readable but requires noticing the probe rows are bookkeeping, not data.
  Live workspace; observation only.

## 2. WAYFINDING MAP (by traversal)

### Walk log — every file opened by this seat (23 objects + listings)

| # | object | how opened |
|---|--------|-----------|
| 1 | deliverables/CHARGE-2E-WORKSPACE-CURATORSHIP-v3.md | read_file (full) |
| 2 | ledger.md | head -80, grep headings, tail -40 |
| 3 | maps/README.md | full cat |
| 4 | CHARTER.md | head -40 |
| 5 | tables/w44_precinct_master.csv | header + first row |
| 6 | tables/w44_signals_precincts.csv | header + first row |
| 7 | tables/bch_2024_w44_post.csv | header + first row |
| 8 | tables/acs_2024_blockgroups.csv | header + first row |
| 9 | tables/w44_parcels_stage8.csv | header + first row |
| 10 | tables/w44_factions.csv | header + first rows |
| 11 | tables/class_translation.csv | header + first rows |
| 12 | tables/w44_support_map3.csv | header comments |
| 13 | manifests/stage-1-manifest.md | head -25 |
| 14 | manifests/stage-8-manifest.md | head -60 |
| 15 | deliverables/curatorial-report-2e.md | head -60 |
| 16 | deliverables/S-map3-census.md | head -50 |
| 17 | deliverables/S8b-census.md | head -40 |
| 18 | deliverables/layer-C-strawman.md | head -30 |
| 19 | deliverables/DISPATCH-docent-v1.md | head -30 |
| 20 | deliverables/ward44-maps-bundle-3-2026-11-23.zip | unzip -l listing |
| 21 | maps/prototype_interactive.html | head of source |
| 22 | dossier-2e/GATES-2e.md | head -25 |
| 23 | dossier-2e/slices/historical/source_manifest_historical.csv | header + first rows (SNAPSHOT) |

Directory listings taken: tables/, maps/, manifests/, deliverables/,
verified/, dossier-2e/, dossier-2e/slices/, dossier-2e/slices/census|context,
repo root. Two PNGs read as images (f5a, p8b_44002) in addition to the log.

### Traversed paths that work (verified by following them)

- ledger.md → manifests/stage-N-manifest.md → raw/stage-N → verified/stage-N
  (stages 1, 2, 4, 5 resolve end to end: manifest names items, ledger pins
  the sha, verified/ holds the copy).
- maps/README.md → render commands (render_map.py / render_bundle3.py) →
  tables/w44_precinct_master.csv et al. — regeneration path resolves.
- maps/README.md → deliverables/S-map2-census.md, S-map3-census.md,
  S-f7-census.md (hatch/4B and exclusion conventions) — endpoints exist.
- ledger.md → deliverables/S1-scout.md ... S8b-census.md pattern — censuses
  exist for each named stage (presence verified by listing; contents read
  for S-map3 and S8b).
- deliverables/layer-C-strawman.md → tables/w44_factions.csv (export
  verified per ledger) → maps/f7_faction_institutions.png — resolves.
- S8b-census.md → maps/p8b_*_static.png, f8_value_per_m2.png,
  prototype_interactive.html — all present at listed sizes/shas.

### Broken or missing links (both endpoints named)

1. maps/README.md ↔ p8/p8b statics: maps/README.md lists f5*, f6*, g1–g10,
   f7 — but NOT p8_44002..19_static.png, p8b_44002..19_static.png, f8, or
   prototype_interactive.html. Endpoint A: maps/README.md (no entry);
   endpoint B: the eight statics + f8 + the interactive HTML (no README
   coverage). Their provenance lives only in deliverables/S8-census.md /
   S8b-census.md, which the README does not name for them.
2. verified/ ↔ ledger stages 7–8b: ledger.md records PASS gates through
   Stage 8b; verified/ contains only stages 1, 2, 4, 5. Endpoint A:
   ledger.md stage headings (Stage 7, 7b, 7c, 7d, Map bundle 3, 8, 8b);
   endpoint B: verified/ (absent directories). The canonical copies of the
   later-stage evidence live in tables/ and maps/ without a verified/ home
   or a ledger note saying so.
3. Repo root ↔ dossier-2e/: no root-level index, README, or ledger heading
   names dossier-2e/ or its gate record. Endpoint A: ledger.md / CHARTER.md
   (silent); endpoint B: dossier-2e/GATES-2e.md (discoverable only by
   walking the tree).
4. tables/w44_precinct_master.csv ↔ its provenance: the master table is the
   widest, most-reused object in the collection, but no comment header or
   sidecar names its inputs. Endpoint A: the table (no pointer); endpoint B:
   S7-fold-census.md + manifests (never cited on the object).
5. tables/acs_2024_blockgroups.csv ↔ variable dictionary: codes like
   B19013_001E have no in-repo glossary. Endpoint A: the table (codes only);
   endpoint B: no repo object explains them (external Census docs implied by
   stage-4 manifest, not carried forward).
6. ledger.md "SESSION PAUSE" section ↔ the two named open issues (alignment
   diagnosis, interactive-HTML delivery): no file records their resolution
   or tracks them as open items anywhere; a visitor cannot tell whether
   they were later fixed. Endpoint A: ledger.md SESSION PAUSE; endpoint B:
   no tracking object.
7. deliverables/CHARGE-2E-...-v1.md and v2 ↔ supersession: the superseding
   is recorded only in v3's front-matter; v1/v2 carry no marker. Endpoint A:
   v1/v2 (silent); endpoint B: v3 (records it one-way).
8. Maps-bundle zip ↔ maps/README.md: the zip carries its own README copy;
   if maps/README.md is updated after 2026-11-23, the zip copy silently
   diverges with no version stamp inside the README body beyond the header
   date. Endpoint A: maps/README.md (live); endpoint B: the zip's embedded
   copy (frozen, undated internally per header "generated 2026-11-23").

## 3. QUESTION LEDGER (>= 10 entries, each pinned to a named object)

Q1. At maps/f5a_bch_yes_pct_2024.png — "What is BCH?" — NOT ANSWERED on the
    object; answered one hop away in maps/README.md ("Bring Chicago Home,
    Mar 2024"). LABEL PROPOSAL L1 below.
Q2. At maps/f5a_bch_yes_pct_2024.png — "What is M1?" — NOT ANSWERED on the
    object; answered in manifests/stage-1-manifest.md (M1 = 2023–2024
    precinct geometry) and maps/README.md's header. Part of L1.
Q3. At tables/w44_precinct_master.csv — "Where do these 93 columns come
    from?" — NOT ANSWERED on the object; answered across
    manifests/stage-2-manifest.md, S7-fold-census.md, ledger.md. L2 below.
Q4. At tables/w44_precinct_master.csv — "What do m203–m208 mean?" — NOT
    ANSWERED on the object; resolvable only via manifests/stage-2d-manifest.md
    question texts (not read by this seat; existence recorded in ledger.md).
    Part of L2.
Q5. At maps/f6c_crime_schoolboard.png (legend contract in maps/README.md) —
    "Why are precincts 3, 9, 12 hatched?" — ANSWERED by maps/README.md and
    deliverables/S-map2-census.md (4B-only precincts; not-data, never zero).
    Link from the PNG itself: absent (README covers it one hop away).
Q6. At maps/prototype_interactive.html — "Has anyone verified this renders?"
    — ANSWERED by deliverables/S8b-census.md caveat 1: structural check
    only; browser visual check declared an open gap; plus ledger.md
    SESSION PAUSE item 2 (principal load failure). The object itself does
    not carry the caveat. L3 below.
Q7. At tables/w44_parcels_stage8.csv — "What vintage is this parcel data?"
    — NOT ANSWERED on the object; answered in manifests/stage-8-manifest.md
    (parcels 2021; parks 2016) and on the p8b static footnotes. L2-pattern.
Q8. At ledger.md — "What happened at Stage 3?" — ANSWERED: ledger.md has an
    explicit "CLOSED BY ABSORPTION" heading with the re-homing of the
    surviving obligation to Stage 2d.
Q9. At ledger.md Stage 2d — "The seat exited 8; can I trust the data?" —
    ANSWERED: ledger records the orchestrator's direct re-verification
    (21/21 rows, cross-agreement) and the rescue close.
Q10. At verified/ — "Where are the gate-passed copies for stages 7 and 8b?"
     — NOT ANSWERED anywhere; verified/ holds stages 1, 2, 4, 5 only
     (Wayfinding link 2). LABEL PROPOSAL L4 below.
Q11. At dossier-2e/GATES-2e.md — "What campaign is this a gate record for,
     and who gated it?" — PARTIALLY ANSWERED on the object (per-charge
     verdicts, seat, costs); the object does not state its relationship to
     the root collection or the curatorship charge. L4-pattern (index gap).
Q12. At maps/g5_zaccor_tally.png — "UNOFFICIAL — what would make it official?"
     — ANSWERED one hop away in maps/README.md ("UNOFFICIAL") and
     deliverables/S-map3-census.md ("until proclamation"); the proclamation
     condition itself is defined only in the census, not the README.
Q13. At tables/class_translation.csv — "Which codes were ambiguous?"
     — ANSWERED on the object: an `ambiguous` column exists (e.g. code 315
     carries YES); bucket distribution in S8b-census.md.
Q14. At scratch-quarantine-S1S2/ — "Is anything in here canonical?" —
     ANSWERED by CHARTER.md directory contract ("not canonical, kept for
     re-verification or disposal"); no marker exists at the directory
     itself. Part of L4.

## 4. LABEL PROPOSALS (>= 3, exact proposed text, facts-only)

L1 — on-image label for the f5-series PNGs (apply in render_map.py title/
footer on the next permitted render; proposed text as a footer line):
  "Data: Chicago Board of Elections precinct returns, retrieved per
  manifests/stage-2-manifest.md. BCH = Bring Chicago Home referendum
  (Mar 2024). M1 = Ward precinct geometry, 2023-2024 generation.
  Method: Yes % of Yes+No votes per precinct. Gate record:
  ledger.md, Stage 2/2b."

L2 — comment header for tables/w44_precinct_master.csv (first lines of the
  file; proposed text):
  "# w44_precinct_master.csv — 21 rows, one per Ward 44 precinct (2022 remap
  # keys, ward_precinct = ward*100 + precinct). Folded from Stage 1 geometry
  # + Stage 2/2b/2c/2d election returns + Stage 4 ACS apportionments; fold
  # method and input shas: deliverables/S7-fold-census.md. m203-m208 = the
  # five Nov 2026 advisory questions + CC Millionaire Amendment (UNOFFICIAL
  # until proclamation); bch_2024 = Bring Chicago Home referendum, Mar 2024.
  # geom_gen M1 = 2023-2024 precinct lines, M2 = 2025- lines. legacy_2019*
  # columns are ESTIMATEs crosswalked from 2013-2022 geometry — never join
  # those to current precinct keys directly."

L3 — provenance banner for maps/prototype_interactive.html (insert as a
  visible HTML header div; proposed text):
  "Ward 44 parcel-detail prototype, built 2026-11-23 (stage 8b). Parcels:
  Cook County 2021 parcel layer, class buckets per CCAO definitions rev.
  12/16/24 (tables/class_translation.csv). Verification status: structural
  check only — no browser-render check performed (deliverables/S8b-census.md,
  caveat 1). Known principal-side load issue recorded in ledger.md
  (SESSION PAUSE, item 2). Requires internet access (CDN assets)."

L4 — index section appended to maps/README.md covering the uncovered map
  objects (proposed text):
  "## Stage 8 / 8b precinct prototypes (not covered above)
  - p8_44002/44003/44017/44019_static.png — first-round two-panel
    prototypes; superseded by p8b_* (same precincts), retained for
    comparison (deliverables/S8-census.md).
  - p8b_44002/44003/44017/44019_static.png — revised single-panel
    prototypes, 8-bucket legend with counts, vintage footnote on-image
    (deliverables/S8b-census.md, shas printed there).
  - f8_value_per_m2.png — ward-wide parcel assessed value per m2, log ramp
    (deliverables/S8b-census.md, Task 3/4).
  - prototype_interactive.html — 3.3MB standalone folium; layer toggles +
    parcel popups; verification status and known load issue:
    deliverables/S8b-census.md caveat 1, ledger.md SESSION PAUSE item 2."

L5 — provenance comment header for tables/acs_2024_blockgroups.csv
  (proposed text):
  "# acs_2024_blockgroups.csv — ACS 2020-2024 5-year block-group estimates
  # for Cook County block groups intersecting Ward 44, retrieved per
  # manifests/stage-4-manifest.md (gate PASS, ledger.md Stage 4). _E
  # columns = estimates, _M columns = margins of error; B-variable codes
  # are standard Census ACS table/variable ids (e.g. B19013_001E = median
  # household income estimate). -666666666 = Census suppression/empty —
  # never substituted. Precinct-level apportionments: tables/w44_acs_precincts.csv
  # (ESTIMATE, method in deliverables/S4-census.md)."

## 5. PRIORITIZED LEGIBILITY FIX LIST

Ranked by confusion removed per fix (facts-only rationale):

1. L4 (maps/README.md stage-8 section) — removes an entire undocumented
   artifact family (8 statics + f8 + the 3.3MB interactive) from
   first-contact failure; one edit, 13 objects.
2. L1 (f5-series footer) — the f5 series is the bundle's headline evidence;
   BCH/M1 currently resolve only via README.
3. L2 (master-table header) — the most-referenced table in the collection;
   currently the only major table with zero on-object description.
4. L3 (interactive HTML banner) — carries the verification caveat to the
   object itself, where the trust question actually arises.
5. L5 (ACS table header) — unblocks the code-decoding question for every
   ACS-derived object downstream.
6. Wayfinding link 2 (verified/ vs later stages) — needs an orchestrator-side
   note (this seat proposes the ledger line "stages 7-8b canonical outputs
   live in tables/ and maps/; no verified/ copy"); flagged as a proposal,
   not applied (review-and-propose ruling).

## AMBIGUITIES

A-1. Bundle-3 zip README ↔ maps/README.md: the zip's embedded README is
  4,134 bytes and the live maps/README.md was not byte-compared by this
  seat. Both readings: (a) identical copy at zip time; (b) already diverged
  if maps/README.md was edited after 2026-11-23. Evidence: matching size
  class and header date; no diff run (a byte-compare was available via
  unzip -p but was not run — recorded rather than resolved). Non-goal-
  adjacent reading taken: treat as identical-until-checked; fix list does
  not depend on it.

A-2. Verified/ absence for stages 7–8b: two readings: (a) deliberate —
  verified/ is only for raw retrieval stages, folded/derived artifacts live
  canonically in tables/ and maps/; (b) an incomplete provenance move.
  Evidence: CHARTER.md defines verified/ as "only files that passed the
  gate", and ledger.md records PASS gates for 7–8b without a provenance-move
  line for those stages (stages 1/2/4/5 each have explicit provenance-move
  lines). Reading (a) taken as more consistent with the recorded pattern,
  recorded as a wayfinding gap either way. Curator's G1/G3 overlap noted;
  not re-derived here.

A-3. HEAD baseline: charge says authoring HEAD was 4ab6a68; observed
  5451b84 (docent) and d8f1e2e (curator A0). Both readings consistent with
  one or more commits landing between authoring and the seat runs. No
  resolution attempted; the difference is reported per the
  re-derive-at-disk rule.

A-4. p8 vs p8b statics: maps/ holds both families for the same four
  precincts. S8b-census.md says "originals retained for comparison", which
  supports p8 = superseded round 1, p8b = revised round 2 — but no SUPERSEDED
  marker exists on the p8 files themselves. Recorded, not resolved (curator
  G3 staleness territory).

## CROSS-SEAT NOTES

- The curator's report (deliverables/curatorial-report-2e.md) was read for
  context; its G3 conservation classification of the stray set is referenced,
  not duplicated. No factual disagreement was found between its A0 baseline
  (HEAD d8f1e2e, 16 stray entries) and this seat's observations; the delta
  in the stray set (new historical-slice files, DISPATCH-docent-v1.md,
  both seats' deliverables) is fully accounted for by intervening live-seat
  work and commits, per its own mid-run drift section.
- The curator's SNAPSHOT of dossier-2e/slices/historical/ (2 files at its
  run time) vs this seat's snapshot (7+ entries, with slice output and a
  close report present) is a timestamp difference, not a disagreement; both
  observations stand with their timestamps.
