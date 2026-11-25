# CHARGE-ATTR-PORTFOLIO-GEOGRAPHY-v1 — precinct geography of reduction owners, practitioner geography, four-factor refresh (analysis, compute-only)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Scope (principal-approved items 5, 6, 8 — one charge, one access mode)
All three items are pure computation over GATED artifacts. No network, no
new retrieval, no characterization. Output tree:
`attribution/analysis/portfolio-geography/`.

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Preconditions (A0, fail-closed, sha-verified against the gated closes)
- `attribution/analysis/cluster-portfolio/cluster_portfolio.csv` (4,042) +
  `pin10_cluster_map.csv` — vs close-cluster-portfolio.md
- `attribution/captures/geocache-cluster-addresses.csv` (4,041) +
  `geocache-unmatched.csv` — vs geocache-close.md + gate appendix
- `dossier-2e/dossier-work/d-ownership/owner_year.csv` (407,797) +
  `appeal_reductions.csv` (405,582) — vs the dossier gate records
- `attribution/behavior/practitioner_by_owner.csv` (96,901) +
  `practitioner_overlap.csv` (401) — vs the 2e gate records
- `verified/stage-1/M2-precincts-2025.zip` (current precinct geometry) and
  `verified/stage-1/M4-ward44-boundary.geojson` — the ONLY geometry sources;
  never download or substitute geometry
- Any sha mismatch = PRECONDITION-FAIL-STOP.
- Environment note: python3 lacks numpy — use `~/miniconda/bin/python`
  (geopandas available there; verify import at A0 and report if absent —
  a missing geopandas is NOT-DONE with the blocker named, never a silent
  centroid fallback).

## D1 — PRECINCT GEOGRAPHY OF REDUCTION OWNERS (item 5)
Mechanical, facts-only:
1. Join cluster addresses → precinct: point-in-polygon of the geocache
   lat/lon against the 2025 precinct geometry, BBOX-FILTERED to
   Chicago/Cook County first (the gate appendix mandates this: 270 cache
   rows are true out-of-state mailing addresses — they are EXCLUDED from
   the PIP lane and counted in their own row; never forced to a precinct).
   Point-in-polygon results within ~10 m of a boundary are flagged
   APPROX-BOUNDARY, not silently assigned (skill ruling). Reversed lon/lat
   order is checked explicitly before any assignment (axis-swap guard).
2. Per-precinct rollup: pin10 count, cluster count, total
   `reduction_certified_dollars` (from cluster_portfolio; non-additivity of
   co-owner aggregates carried verbatim per its census), owner-string count.
3. Legacy-geography note: all joins are to 2025 precincts; no pre-2025
   return is blended without the crosswalk (out of scope here — returns
   joins live in the target sheet, D3).
4. Deliverables: `precinct_rollup.csv` (one row per precinct:
   precinct_id, pin10_count, cluster_count, reduction_certified_dollars,
   owner_string_count), `pip_audit.csv` (per-cluster: matched/match_status,
   in_bbox flag, precinct_id or NOT-ASSIGNED reason, approx-boundary flag),
   `precinct_choropleth_reduction.png` (precinct choropleth of
   reduction_certified_dollars with legend, NOT-DATA precincts grey,
   denominator stated) and `precinct_choropleth_owner_count.png`. VISION
   CHECK: open each PNG and confirm legend, categories, and boundary
   legibility before declaring the deliverable (file-size checks do not
   count).

## D2 — PRACTITIONER GEOGRAPHY (item 6)
Mechanical, facts-only:
1. Join `practitioner_by_owner.csv` owner strings to clusters via the
   owner_year join (owner_name → cluster owner_names membership). A
   practitioner's geography = the union of their owners' clusters. A
   practitioner keyed to multiple owners aggregates per-owner rows with the
   `nonadditive_note` carried — never summed into a false total.
2. Per-practitioner: distinct pin10s, distinct clusters, distinct precincts
   (from D1's assignment), decision_row_count / win / flat / loss as carried
   columns (verbatim, non-additive flagged).
3. Top table: `practitioner_geography.csv` — one row per practitioner_key
   (401 rows from the overlap file + any practitioner in by_owner not in
   overlap, counted separately, never merged). Columns: practitioner_key,
   attorney/firm/agent verbatim strings, role_class, distinct_owner_strings,
   distinct_pin10s, distinct_clusters, distinct_precincts, decision rows
   with per-outcome columns and nonadditive_note.
4. Concentration census (counts only): how many practitioners operate in
   >=2 precincts; the max-spread practitioner by distinct_precincts with
   their owner list verbatim.

## D3 — TARGET-SHEET FOUR-FACTOR REFRESH (item 8)
Mechanical refresh of the four factors over the NEW data, on the 2025
precinct base. This is a TABLE, not a strategy document — the weighting
itself stays with the principal; this charge ships UNWEIGHTED factor
columns and prints every rank driver:
1. Persuadability (election history): from the gated stage-2 returns files
   (`verified/stage-2/E1-2023-aldermanic-w44.csv` + mayoral/GE files as
   present on disk) — per-precinct contest columns, turnout, movement.
   LEGACY-geography elections are flagged, never blended (skill ruling);
   if the 2013-2022 crosswalk is absent from disk, those contests ship as
   NOT-JOINABLE rows, never approximated.
2. Mobilization value (issue-Yes with soft turnout): if ballot-measure
   per-precinct returns exist on disk, join them; if absent, the column
   ships NOT-DATA — never improvised from demographics.
3. Reachability: precinct counts of geocoded OWNER clusters (from D1) +
   practitioner precincts (from D2) + institution/reachability columns
   ONLY if they already exist in gated stage artifacts; otherwise NOT-DATA.
4. Cost (density/walkability): from gated census/shapefile artifacts only;
   else NOT-DATA.
- Deliverable: `target_sheet_refresh.csv` — one row per 2025 precinct;
  every factor column carries a VALUE or the literal NOT-DATA token; a
  `rank_drivers` column names which columns produced any ordering shown.
  NO overall ranking column is emitted (weighting = principal's call);
  if the principal's prior weighting exists in a gated artifact, reproduce
  it as a SEPARATE clearly-labeled column with its source sha.

## R walls (verbatim)
R1: facts only — no characterization of owners, donors, practitioners, or
the alderman anywhere in the deliverables. R2: flag-not-filter — every
exclusion (bbox, APPROX, NOT-JOINABLE) is a counted column, never a silent
drop. R3: no beneficial-owner inference; trust/LLC strings verbatim. R4:
non-additive aggregates carry their nonadditive_note; never present a summed
co-owner figure as a person's total. R5: no ranking by flag count; the only
rankings in the deliverable are the principal-supplied weighting (if any)
reproduced with provenance. R6: NOT-DATA is a first-class value — absence is
reported, never improvised. R7: the editorial layer is the principal's.

## First action (A0 baseline)
Close file (`attribution/analysis/portfolio-geography/close-portfolio-geography.md`)
records git HEAD (full sha) + full `git status --short` + ALL precondition
sha verifications FIRST, then the A0 geopandas-import check.

## Checkpoint blocks
After each deliverable: rows written, columns, usage-turns / usage-estimate
+ burn-rate CAP-BREACH-STOP at the next deliverable boundary.

## Census
sha256 of every deliverable; per-file row counts; PIP audit counts
(assigned / APPROX / out-of-bbox / no-match); NOT-DATA column census for D3;
determinism: re-run the build script to a clean output dir and report
byte-identical or the diff.

## Acceptance (verdict vocabulary)
GEOGRAPHY-CLEAN (preconditions sha-verified; every precinct row carries a
value or NOT-DATA; PIP audit complete; PNGs vision-checked; determinism
pass) | PRECONDITION-FAIL-STOP | NOT-DATA-DECLARED (a factor column ships
NOT-DATA with the named missing artifact — a normal, reported outcome) |
CAP-BREACH-STOP.

## SHARED RULES (verbatim)
Write-first cadence after every deliverable; batch shell per turn; no
network probes; no exploration beyond named files; do not tidy anything
outside the output tree (except the source-manifest append if any); no git
commits; no deletions; off-manifest findings REPORTED, never acted on;
checkpoints are the resume surface.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 30.
