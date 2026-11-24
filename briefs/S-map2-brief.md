# BRIEF — MAP BUNDLE 2 (three bivariate crime renders)

Read /home/greenknight/ward44-model/manifests/stage-7-manifest.md only for input
provenance context; your deliverables are defined HERE.

## Inputs (pinned)
- tables/w44_signals_precincts.csv (crime counts/rates per precinct)
- tables/w44_acs_precincts.csv (median_hh_income_est, renter_share_est)
- tables/schoolboard_2026_precincts.csv (candidate votes per precinct)
- maps/render_map.py (existing single-column renderer — extend, don't break)
- Ward geometry per the fold (verified/stage-1 M1)

## Tasks
1. RESOLVE school-board contests for W44 first: from schoolboard_2026_precincts.csv,
   determine which contest(s) include ward 44 precincts (by ward column) and list
   the candidates with their W44-wide vote totals. If the ward's precincts span
   multiple subdistrict contests, report that and pick the contest(s) covering the
   MOST W44 precincts; state the choice. "Support" = candidate vote share within
   precinct ballots for that contest. If two candidates dominate, render the
   leader's share; report the runner-up gap per precinct in the census.
2. Render three maps to maps/, same house style as f5a-f5f (Agg, PIL-verify):
   - f6a_crime_income.png    — bivariate: crime rate per 1000 (choropleth fill)
     with median household income as a labeled/annotated overlay per precinct
     OR a proper 2-var color scheme if cleanly implementable; choose ONE method,
     keep it legible, document the choice in the census.
   - f6b_crime_renter.png    — same treatment, crime rate x renter share.
   - f6c_crime_schoolboard.png — crime rate x school-board leader vote share.
3. Update maps/README.md with the three new entries.
4. Bundle: deliverables/ward44-maps-bundle-2-2026-11-23.zip (all 9 maps + README
   + render script). Also write the three PNGs individually (they get attached
   to chat directly — Obsidian/zips are not the delivery path this time).

## Deliverable
deliverables/S-map2-census.md: contest resolution + method choices + shas.
Close: last line `MAP2-OK`. Max ~40 turns. No cleanup.
