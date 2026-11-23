# Ward 44 Map Bundle — generated 2026-11-23
All renders are precinct choropleths of Chicago Ward 44 (21 precincts, 2023-2024
geometry) unless noted. Regenerate any column with: python maps/render_map.py
(~/miniconda/bin/python; data from tables/w44_precinct_master.csv et al.)

## Univariate renders (stage 5 / 7)

- f5a_bch_yes_pct_2024.png      — Bring Chicago Home Yes%, Mar 2024
- f5b_surcharge_yes_pct_2026.png — Millionaires Surcharge advisory Yes%, Nov 2026 (UNOFFICIAL)
- f5c_swing_surcharge_minus_bch.png — swing, surcharge minus BCH, percentage points
- f5d_renter_share.png          — renter share of households (ACS 2020-24, apportioned ESTIMATE)
- f5e_311_rate_per_1000.png     — 311 service requests per 1000 residents, 24 months
- f5f_transit_points.png        — OSM bus stops (114 in-ward) + CTA rail stations (4, labeled)

## Bivariate renders (stage 7 map bundle 2)

Method for all three: 3x3 bivariate choropleth. Each variable is split into rank
terciles (21 precincts -> 7 per class, ties broken by value then precinct id), and
each precinct is filled with the joint-class colour from a fixed 9-colour palette
(x = crime rate, low->high left to right; y = second variable, low->high bottom to
top). Precinct numbers are annotated in each polygon; the tercile break values are
printed under the map. No data is hatched tan.

- f6a_crime_income.png         — crime rate per 1,000 residents x median household income (ACS 2020-24, apportioned ESTIMATE)
- f6b_crime_renter.png         — crime rate per 1,000 residents x renter share of households
- f6c_crime_schoolboard.png    — crime rate per 1,000 residents x school-board 4A leader vote share
                                 (Subdistrict 4A, contest 128; precincts 3, 9 and 12 are 4B-only
                                 and therefore hatched — see deliverables/S-map2-census.md)

Bivariate example:
    ~/miniconda/bin/python maps/render_map.py \
      --table tables/w44_signals_precincts.csv --column crime_rate_per_1000 --geometry M1 \
      --bivariate-table tables/w44_acs_precincts.csv --bivariate-y median_hh_income_est \
      --output maps/f6a_crime_income.png --annotate \
      --x-label "crime rate per 1,000 residents" --y-label "median household income (\$)"

## Map Bundle 3 — candidate support (transit-overlaid, 2026 UNOFFICIAL)

All ten maps use M1 (2023-2024) precinct geometry, the W44 boundary outline, and the
pinned transit overlay (`tables/w44_transit_points.csv`): 114 in-ward bus stops (blue
circles) and 4 labeled rail stations (red squares — Addison, Belmont, Southport,
Wellington). Legend entry: **transit: bus stops / rail**.

Tally maps use a sequential votes scale (YlOrRd); share maps use a sequential
percentage scale (YlGnBu). Share denominator = candidate votes divided by that
precinct's contest candidate-vote sum (contest 121 = four candidates; contest 128 =
three candidates). Subdistrict 4A covers 18 of 21 precincts; precincts 3, 9 and 12 are
4B-only and are drawn grey hatched with "outside Subdistrict 4A" — not data, never
zero. Full method and discrepancies: `deliverables/S-map3-census.md`.

- g1_biggs_tally.png       — Biggs votes, Board President (contest 121, all 21 precincts)
- g2_biggs_pct.png         — Biggs share of contest-121 ballots
- g3_dominguez_tally.png   — Dominguez votes, Board President
- g4_dominguez_pct.png     — Dominguez share of contest-121 ballots
- g5_zaccor_tally.png      — Zaccor votes, Subdistrict 4A (contest 128, 18 precincts)
- g6_zaccor_pct.png        — Zaccor share of 4A ballots
- g7_sherratt_tally.png    — Sherratt votes, Subdistrict 4A
- g8_sherratt_pct.png      — Sherratt share of 4A ballots
- g9_zaccor_vs_renter.png  — bivariate: Zaccor share x renter share (ACS ESTIMATE)
- g10_zaccor_vs_income.png — bivariate: Zaccor votes x median household income (ACS ESTIMATE)

Bivariate method follows f6a–f6c: 3x3 rank terciles, 18 valid 4A precincts (6 per
class), grey hatch for the 3 non-4A precincts; third-break values printed under each
map. Regenerate all ten with:

    ~/miniconda/bin/python maps/render_bundle3.py

## F7 — factions x institution coverage (transit-overlaid)

Single map, M1 (2023-2024) geometry. Precincts are coloured by the six Layer C
factions (A-F) exported verbatim from `deliverables/layer-C-strawman.md` §1.2 to
`tables/w44_factions.csv` (Okabe-Ito colorblind-safe palette; legend maps colour
to faction id + analytical label). The five LIVE residential associations (ELVN,
SELVN, CLVN, SNA, WLVN) are drawn as dashed outlines = union of their F4
`mapped_precincts`, labelled at the union centroid; these are
ESTIMATE(street-grid) boundaries, not surveyed lines. Chambers (Northalsted,
Lakeview East, Lakeview Roscoe Village) are stars at commercial-corridor nodes.
Transit overlay follows the f5f convention (114 in-ward bus stops + 4 labeled
rail stations). Dissolved/absorbed and zero-overlap institutions are listed as
excluded in `deliverables/S-f7-census.md`.

- f7_faction_institutions.png — Layer C factions x institution coverage
