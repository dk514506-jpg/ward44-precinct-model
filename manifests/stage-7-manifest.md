# STAGE 7 MANIFEST — FOLD (locked 2026-11-23)

## Objective
Assemble the canonical precinct-keyed ward model from all verified stage inputs,
render the first maps, and produce the fold census. NO editorial judgment, NO
campaign recommendations — data assembly and verification only.

## Inputs (all pinned in verified/stage-*/ and tables/)
Geometry: M1 (2023-24 precincts), M2 (2025-), M4 (ward boundary), M5 (blocks 2020)
Crosswalk: tables/crosswalk_legacy_to_2023.csv
Elections: verified/stage-2 E1,E2,E3,E4,E6,E7 CSVs + tables/bch_2024_w44_post.csv
2026: tables/referenda_2026_wide.csv, schoolboard, turnout
ACS: tables/acs_2024_blockgroups.csv
Signals: verified/stage-5 R1-R7
Institutions: deliverables/S6-scout.md (boundary descriptions, verbatim)
Swing: tables/swing_bch_to_surcharge.csv

## Fold outputs (tables/)
F1  w44_precinct_master.csv — ONE ROW PER CURRENT PRECINCT (44001-44021):
    joined columns: 2019 legacy shares (via crosswalk weights, legacy-flagged),
    2023 aldermanic ballots, 2023 runoff, 2024 GE ballots + major contest shares,
    BCH yes%/no%, 2026: turnout, all six measure yes%/no%, school-board President
    shares, registration (2024 + 2026 + anomaly flags), ballot-base flags
    (incl. 44008 reg/ballots anomaly, 44004/44008 recut flag)
F2  w44_acs_precincts.csv — ACS block-group estimates apportioned to precincts
    via area-overlap weights (M5 blocks dissolve -> BG polygons; method = Stage 1b;
    per-BG weights normalized; ward-straddling BGs weighted by in-ward area share;
    derived: renter_share, bachelor_plus_share, median income (area-median approx
    labeled ESTIMATE), units-in-structure mix). Every derived column labeled.
F3  w44_signals_precincts.csv — 311/crime/permits aggregated to precinct via
    point-in-polygon (lat/lon -> M1/M2 precincts; record which generation);
    counts + per-1000-resident rates (ESTIMATE using F2 population)
    bike-route length per precinct (from R4, clipped)
F4  w44_institutions.csv — org, category, status, url, boundary description
    verbatim, mapped precinct list where boundary is mappable (ESTIMATE label)
F5  maps/ — render_map.py (the one reusable script per charter) + FIRST RENDERS:
    (a) BCH yes% 2024 (b) surcharge yes% 2026 (c) swing (d) renter share
    (e) 311 rate. PNG, precinct choropleths, ward boundary outline. Verify each
    PNG is a real rendered image (non-trivial size, PIL-open check).

## Method rules
- Every join key: ward_precinct. Legacy joins ONLY through the crosswalk.
- No silent drops: report row counts at every join; unmatched = declared.
- M1 for 2023/24-era, M2 for 2026-era columns; recut flag on 44004/44008.
- ESTIMATE(method) labels on all apportioned values; MEASURED(source) elsewhere.
- maps/render_map.py must run headless (Agg backend) on ~/miniconda python.

## Acceptance
- F1: 21 rows, zero unmatched keys, every column source-attributed in the census
- F2: weights documented; per-BG mass conservation within 1e-6; ESTIMATE labels
- F3: counts reconcile to stage-5 raw totals (crime 7684 etc.); point-in-polygon
  unmatched points reported ( shoreline/lake points expected — declare, don't drop silently)
- F5: five PNGs render and open; render script reusable (runs on a test column)
- deliverables/S7-fold-census.md: per-output method, joins, counts, shas; close marker `S7-OK`
