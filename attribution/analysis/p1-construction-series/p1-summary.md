# P1 summary — construction/renovation value series (ward 44 axis)

Facts only (R-B3). Declared construction values are applicant-stated;
no cost-truth claim, no narrative, no cross-corpus join beyond the axis.
Every corridor-year statement inherits the axis caveat: class =
2026-situs, not year-of-permit (NOT the year-of-permit address class).

## Gate

- Charge `attribution/CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1.md` sha256
  `a70c5252dab0ce4e4d1f6aeadf8415f6b2e9b2be100f3972b8946f004e7fc9ad`
  (sha16 pin `a70c5252dab0ce4e` MATCH).
- 6 frozen/parent files sha256-verified at gate; chunk-log
  `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv` sha256
  `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49`
  unchanged gate to close; zero network fetches.
- 18,336 e5 rows; 9 permit_type values; 0 unmapped; 0 blank issue_dates.

## Census (exact-string mapping applied as written)

| permit_type | class | n |
|---|---|---:|
| `PERMIT - NEW CONSTRUCTION` | NEW-CONSTRUCTION | 975 |
| `PERMIT - RENOVATION/ALTERATION` | ALTERATION | 3786 |
| `PERMIT - WRECKING/DEMOLITION` | DEMOLITION-ADJACENT | 653 |
| `PERMIT – EXPRESS PERMIT PROGRAM` | OTHER-CHANNEL | 5456 |
| `PERMIT - EASY PERMIT PROCESS` | OTHER-CHANNEL | 4395 |
| `PERMIT - SIGNS` | OTHER-WORK | 1945 |
| `PERMIT - ELEVATOR EQUIPMENT` | OTHER-WORK | 630 |
| `PERMIT - SCAFFOLDING` | OTHER-WORK | 364 |
| `PERMIT - REINSTATE REVOKED PMT` | OTHER-WORK | 132 |

Class totals: NEW-CONSTRUCTION=975 / ALTERATION=3786 / DEMOLITION-ADJACENT=653 / OTHER-WORK=3071 / OTHER-CHANNEL=9851 / UNMAPPED=0; grand total 18,336.
EXPRESS (en-dash) and EASY are OTHER-CHANNEL process channels, never
reclassified as construction/alteration from work_description.

## Per-year series readout (caveat: class = 2026-situs, not year-of-permit)

Each year row sums all corridor buckets (incl. UNASSIGNED-*) and all
permit classes; `cost_present_n` is the mean denominator; blanks and
present-zero values are never imputed.

| year | permit_n | cost_present_n | cost_blank_n | cost_zero_n | cost_sum | cost_mean |
|---|---:|---:|---:|---:|---:|---:|
| 2006 | 307 | 211 | 96 | 0 | 3075280.99 | 14574.791422 |
| 2007 | 348 | 268 | 80 | 0 | 1722545.00 | 6427.406716 |
| 2008 | 917 | 892 | 25 | 28 | 107335911.74 | 120331.739619 |
| 2009 | 998 | 968 | 30 | 34 | 79390761.05 | 82015.249019 |
| 2010 | 1010 | 999 | 11 | 31 | 39391073.17 | 39430.503674 |
| 2011 | 912 | 883 | 29 | 31 | 42366456.00 | 47980.131370 |
| 2012 | 1086 | 1052 | 34 | 30 | 83049947.00 | 78944.816540 |
| 2013 | 1052 | 1030 | 22 | 26 | 208633567.70 | 202556.861845 |
| 2014 | 1101 | 1065 | 36 | 35 | 171512109.00 | 161044.233803 |
| 2015 | 1050 | 1032 | 18 | 20 | 298897918.55 | 289629.766037 |
| 2016 | 1173 | 1139 | 34 | 20 | 507136858.22 | 445247.461124 |
| 2017 | 1117 | 1089 | 28 | 35 | 228703247.84 | 210012.165142 |
| 2018 | 1137 | 1111 | 26 | 34 | 162063715.54 | 145871.931179 |
| 2019 | 1040 | 1011 | 29 | 22 | 123329497.30 | 121987.633333 |
| 2020 | 847 | 830 | 17 | 13 | 206098507.44 | 248311.454747 |
| 2021 | 818 | 809 | 9 | 12 | 102535931.45 | 126744.043820 |
| 2022 | 801 | 794 | 7 | 20 | 111943412.13 | 140986.665151 |
| 2023 | 700 | 687 | 13 | 18 | 237581703.00 | 345824.895197 |
| 2024 | 656 | 599 | 57 | 11 | 95311577.91 | 159117.826227 |
| 2025 | 647 | 565 | 82 | 11 | 114965539.96 | 203478.831788 |
| 2026 | 619 | 550 | 69 | 22 | 154175358.80 | 280318.834182 |

## Corridor × class readout (caveat: class = 2026-situs, not year-of-permit)

| corridor | permit_class | permit_n | cost_present_n | cost_sum |
|---|---|---:|---:|---:|
| CORRIDOR-COMMERCIAL | ALTERATION | 729 | 729 | 196666455.00 |
| CORRIDOR-COMMERCIAL | NEW-CONSTRUCTION | 63 | 63 | 181333599.00 |
| CORRIDOR-COMMERCIAL | OTHER-CHANNEL | 732 | 732 | 30115037.00 |
| CORRIDOR-COMMERCIAL | OTHER-WORK | 80 | 80 | 8633948.49 |
| OTHER | ALTERATION | 1139 | 1139 | 330101152.00 |
| OTHER | DEMOLITION-ADJACENT | 2 | 2 | 39750.00 |
| OTHER | NEW-CONSTRUCTION | 179 | 179 | 326162655.00 |
| OTHER | OTHER-CHANNEL | 1732 | 1732 | 115223535.26 |
| OTHER | OTHER-WORK | 194 | 194 | 40766348.00 |
| RESIDENTIAL-STREET | ALTERATION | 998 | 998 | 181199667.00 |
| RESIDENTIAL-STREET | DEMOLITION-ADJACENT | 1 | 1 | 20000.00 |
| RESIDENTIAL-STREET | NEW-CONSTRUCTION | 146 | 146 | 225443590.00 |
| RESIDENTIAL-STREET | OTHER-CHANNEL | 1547 | 1547 | 63036332.88 |
| RESIDENTIAL-STREET | OTHER-WORK | 133 | 133 | 19289317.41 |
| UNASSIGNED-MULTI | ALTERATION | 29 | 29 | 46224727.00 |
| UNASSIGNED-MULTI | NEW-CONSTRUCTION | 17 | 17 | 57659839.00 |
| UNASSIGNED-MULTI | OTHER-CHANNEL | 6 | 6 | 490076.00 |
| UNASSIGNED-MULTI | OTHER-WORK | 1 | 1 | 60700.00 |
| UNASSIGNED-NO-PIN | ALTERATION | 888 | 888 | 412711671.00 |
| UNASSIGNED-NO-PIN | DEMOLITION-ADJACENT | 650 | 649 | 8754109.17 |
| UNASSIGNED-NO-PIN | NEW-CONSTRUCTION | 570 | 570 | 709662408.00 |
| UNASSIGNED-NO-PIN | OTHER-CHANNEL | 5832 | 5081 | 84495053.90 |
| UNASSIGNED-NO-PIN | OTHER-WORK | 2663 | 2663 | 39823518.68 |
| UNCLASSIFIABLE-ADDRESS | ALTERATION | 3 | 3 | 1092000.00 |
| UNCLASSIFIABLE-ADDRESS | OTHER-CHANNEL | 2 | 2 | 215430.00 |

UNASSIGNED-NO-PIN and UNASSIGNED-MULTI are first-class corridor buckets,
never dropped or backfilled. Street appears only as a declared secondary
split column (`street_secondary`) in `p1-value-series.csv`, never a key.

## Demolition-band cross-reference (counts only)

From `t13-year-contrast.csv` and `t13-precinct-year-demolition.csv`
(the two year-dimensioned artifacts); no causal or narrative claim.

| year | wrecking_permits_n | description_demolition_permits_n | e19_transitions_n |
|---|---:|---:|---:|
| 2006 | 68 | 67 | 1 |
| 2007 | 41 | 42 | 1 |
| 2008 | 46 | 59 | 0 |
| 2009 | 14 | 19 | 0 |
| 2010 | 16 | 23 | 1 |
| 2011 | 16 | 24 | 0 |
| 2012 | 39 | 50 | 1 |
| 2013 | 39 | 48 | 0 |
| 2014 | 54 | 62 | 0 |
| 2015 | 46 | 58 | 0 |
| 2016 | 36 | 47 | 0 |
| 2017 | 18 | 27 | 0 |
| 2018 | 33 | 39 | 0 |
| 2019 | 41 | 54 | 0 |
| 2020 | 22 | 39 | 0 |
| 2021 | 24 | 38 | 17 |
| 2022 | 11 | 20 | 6 |
| 2023 | 26 | 43 | 11 |
| 2024 | 14 | 26 | 15 |
| 2025 | 16 | 24 | 15 |
| 2026 | 33 | 40 | 15 |

Band years present in both the e5 year set and the year-dimensioned
artifacts: 21 years (2006–2026). Precinct-year artifact: 25 distinct precincts,
year coverage 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026. These are counts only, not a construction/demolition ratio.

## OPEN (named, never resolved by assertion)

- Declared construction values are self-reported at application; no cost-truth claim.
- EXPRESS/EASY are process channels; no work-class inference from work_description.
- Axis class = 2026 situs, not year-of-permit address class (year-of-address caveat).
- Issue year = permit year; pipelining effects named, not modeled.
- Blank reported_cost (752 rows) stays blank; 453 present literal zeros are as-published.
- Blank/zero reported_cost and multi-PIN lists are enumerated failure classes;
-   partial-on-axis multi-PIN lists resolve to UNASSIGNED-MULTI rather than force a class.
- Multi-PIN permits with pins spanning classes are UNASSIGNED-MULTI, never split-double-counted.
- Off-axis or blank PIN lists are UNASSIGNED-NO-PIN; no axis backfill.
- permit_status blank on many rows; status is never an inclusion basis.
- demolition bands are counts only; no causal claim linking them to construction value.
- no cross-corpus joins beyond the n2 axis; no land-use, market or cost-truth layer.
- UNMAPPED bucket is 0 on this frozen corpus but retained and counted for drift.

