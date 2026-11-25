# CHARGE-ATTR-PORTFOLIO-GEOGRAPHY-v1 — precinct geography of reduction owners, practitioner geography, four-factor refresh (analysis, compute-only)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Scope (principal-approved items 5, 6 — one charge, one access mode; item 8
## (target-sheet four-factor refresh) WITHDRAWN by the principal 2026-11-25
## pending a math brainstorm — it lives in the repo history and returns as a
## separate charge after the weighting conversation)
Both items are pure computation over GATED artifacts. No network, no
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
   joins live in the withdrawn target-sheet charge).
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
(assigned / APPROX / out-of-bbox / no-match).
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

## AMENDMENT-1 (judge folds A-GEO/A-BASE/A-DETERM/A-CRS + minors; 2026-11-25)
Judge context: reviewed the pre-withdrawal text; A-D3-INPUTS and A-CROSSWALK
are VOID here (D3 withdrawn) — their factual findings are RECORDED, not
folded: the legacy crosswalk EXISTS (tables/crosswalk_legacy_to_2023.csv,
1b-gated, sha eb4a1f0083c82996eebf7a3edd2894a3ede7bef0c7a51baf2fd15c1414740cf9,
73 rows, 41/41 legacy precincts, weight-sum dev 4.5e-13) and ballot-measure
per-precinct returns EXIST (tables/bch_2024_w44_post.csv, 21 precinct rows +
referenda_2026_*). Both feed the FUTURE target-sheet charge after the
principal's math brainstorm — named here so that charge inherits pinned
inputs instead of re-discovering them.

A-GEO (MAJOR, folded): A0 probe records python version + import/version for
geopandas, shapely, pyproj. geopandas absent + shapely present → D1 proceeds
shapely-only (prepared-geometry/STRtree PIP — a real geometry library, not a
hand-rolled fallback). NOT-DONE only if BOTH absent. The claim "geopandas
available" is unverified and no longer relied on.

A-BASE (MAJOR, folded): precinct universe DECLARED per deliverable — D1
rollup + choropleths are CITYWIDE over the in-bbox geocoded set with an
in_ward44 flag from M4-ward44-boundary.geojson and counted non-ward
exclusions (R2); D2's precinct columns inherit D1's assignment. The
withdrawn D3's W44-21-precinct base clause leaves with it.

A-DETERM (MAJOR, folded): render determinism defined — the BINDING gate is
every CSV byte-identical on re-run; PNGs are rendered with metadata
suppressed (savefig(..., metadata={'Software': None, 'Creation Time': None}))
and any residual PNG diff is reported with a metadata-vs-pixel attribution,
never treated as data non-determinism.

A-CRS (MAJOR, folded): the 10 m approx-boundary distance test is computed in
projected CRS EPSG:26916 (Illinois East), tolerance fixed at 10.0 m; the PIP
itself may stay in geographic coordinates. Distance in degrees is prohibited.

A-MANIFEST (MINOR, folded): a source-manifest row is appended for the
deliverable set (row id PORTGEO-CAP, schema as dossier-2e/slices/
source_manifest.csv) listing every output file + sha.

## AMENDMENT-2 (continuation, 2026-11-25)
- Turn cap raised 30 → 60. First seat cap-killed at 30 mid-D1 validation.
- PRE-VERIFIED AT A0-B (cite, don't re-probe): ALL eight precondition shas
  MATCH (table in close-portfolio-geography.md stands); geopandas 1.2.0 /
  shapely 2.2.0 / pyproj 3.8.0 verified on ~/miniconda/bin/python — full
  geopandas lane, A-GEO discharged.
- RESUME CONTRACT: re-run the PIP build (no build script survived the cap
  kill; the run is cheap), then FIRST deliverable = the 939-within-10m
  ADJUDICATION: print the full distance distribution (deciles + counts),
  state both readings (projection slip vs genuine urban density), rule by
  the A-CRS mechanism (EPSG:26916, 10.0 m) with the distribution as
  evidence, and carry the ruling verbatim into pip_audit.csv as a
  `distance_ruling` column note before writing any other deliverable. All
  original terms (walls, NOT-DATA vocabulary, vision checks, determinism)
  verbatim.
