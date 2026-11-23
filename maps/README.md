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
- f6a_crime_income.png          — crime rate x median household income (bivariate)
- f6b_crime_renter.png          — crime rate x renter share (bivariate)
- f6c_crime_schoolboard.png     — crime rate x Biggs (Board President) vote share
