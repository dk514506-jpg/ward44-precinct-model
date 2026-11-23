# BRIEF — MAP BUNDLE 3: candidate support maps (all transit-overlaid)

## Inputs (pinned)
- tables/schoolboard_2026_precincts.csv (UNOFFICIAL)
- tables/w44_transit_points.csv (in_ward flag; 118 in-ward: 114 bus + 4 rail)
- tables/w44_acs_precincts.csv (renter_share_est, median_hh_income_est)
- maps/render_map.py conventions; ward geometry per fold

## Renders (10 total, all with transit overlay: bus dots + 4 labeled rail stations,
## same convention as f5f; add a one-line legend entry "transit: bus stops / rail")
President contest (121, all 21 precincts):
  g1_biggs_tally.png       — Biggs votes, absolute tally choropleth
  g2_biggs_pct.png         — Biggs vote share % of contest ballots
  g3_dominguez_tally.png   — Dominguez votes
  g4_dominguez_pct.png     — Dominguez share %
Subdistrict 4A (contest 128, 18 of 21 precincts; precincts 4400? NOT in 4A -> grey
  hatch + label "outside Subdistrict 4A", declared in census):
  g5_zaccor_tally.png      — Zaccor votes
  g6_zaccor_pct.png        — Zaccor share % of 4A ballots
  g7_sherratt_tally.png    — Sherratt votes
  g8_sherratt_pct.png      — Sherratt share %
Bivariate (Zaccor-focused):
  g9_zaccor_vs_renter.png  — Zaccor share % x renter share of residents (ESTIMATE col)
  g10_zaccor_vs_income.png — Zaccor votes (tally) x median household income (ESTIMATE col)
  (bivariate method: your choice, keep legible, document in census)

## Method rules
- Tally maps: sequential scale on votes; % maps: share of ballots cast in that
  precinct for that contest (denominator stated in the legend/census).
- 4A maps: the 3 non-4A precincts are NOT-DATA (grey), never zero.
- Per-precinct tallies from candidate votes column; ballots denominator from the
  contest's per-precinct vote sums OR turnout ballots if consistent — state which.
- Discrepancies (votes > ballots etc.) reported verbatim, not adjusted.
- Update maps/README.md; zip all 10 + README + script as
  deliverables/ward44-maps-bundle-3-2026-11-23.zip.
- deliverables/S-map3-census.md: per-map method, denominators, shas, discrepancies.
- Close: last line `MAP3-OK`. Max ~70 turns. No cleanup.
