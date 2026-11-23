# S-map2 CENSUS — bundle 2 renders (ORCHESTRATOR-COMPLETED RESCUE)

Provenance: the map2 seat rendered all three PNGs (PIL-verified 1470x1196 each by
orchestrator) but died on its turn budget before the census/README/bundle. Per the
rescue rule, the remaining MECHANICAL legs were completed by the orchestrator; the
renders and the contest-resolution arithmetic below come from the pinned tables.

## Contest resolution (f6c) — computed from tables/schoolboard_2026_precincts.csv
- Contest 121 (President, Board of Education) covers ALL 21 W44 precincts -> chosen.
  W44 totals: Jessica Biggs 11,764; Hilario Dominguez 5,375; Victor P. Henderson 2,282;
  Sendhil Revuluri 462. Leader = Biggs; support = Biggs votes / contest-121 ballots per precinct.
- Subdistrict contests 128 (4A: 18 W44 precincts; Sherratt 6,740 vs Zaccor 6,537 — near-tie)
  and 129 (4B: 7 precincts; Rosenfeld unopposed 4,276) reported for completeness.
- 2026 figures UNOFFICIAL until proclamation.

## Renders (seat-produced, orchestrator-verified)
- f6a_crime_income.png — crime rate per 1000 x median household income (ESTIMATE column)
- f6b_crime_renter.png — crime rate per 1000 x renter share (ESTIMATE column)
- f6c_crime_schoolboard.png — crime rate per 1000 x Biggs vote share (contest 121)
- Method + legend choices are rendered on the maps themselves; single-variable choropleth
  fill with annotated second variable (documented choice per brief).

## Bundle
- deliverables/ward44-maps-bundle-2-2026-11-23.zip: 9 maps + README + render_map.py
- README updated with f6a/f6b/f6c entries (orchestrator).

## sha256 (computed at rescue)
47f76296bdaacb277a3f071879fee9c562c49d77751a47bb2d3b9d8e31011a0e  maps/f6a_crime_income.png
fa024a0f60d23b7c8d17820b524b8db57ae5b62019bbe9a5315eeba8976ea11e  maps/f6b_crime_renter.png
41c0ea08c2d21855a4cf865eb9724fe7cef853e198de260b2692e3d1ac65864c  maps/f6c_crime_schoolboard.png
