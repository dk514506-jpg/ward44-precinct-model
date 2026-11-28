# V2 summary — vacant / parking-lot inventory (ward 44 axis)

Facts only. Class anchors EMPTY under declared rules; no causal,
use-improvement, or market judgments. R-B3 binds where names appear.

## Basis

- Universe: 5133 axis PIN10, each exactly once. N4 5230 polygon features,
  N4 area_m2 in EPSG:6454 consumed from N4 (ground coverage, not GFA).
- footprint_ratio = B1 footprint_area_m2_sum / N4 area_m2; threshold 0.05.
- VACANT anchor: EMPTY:no-vacant-class-source (0 vacant-land class codes in e13; no class source reachable).
- PARKING anchor: EMPTY:no-parking-class-source; e14 rung RETIRED (not frozen).

## Ward-wide counts

| status | pins |
|---|---:|
| BUILT | 4468 |
| VACANT | 0 |
| PARKING-SUSPECT | 0 |
| UNRESOLVED | 665 |
| total | 5133 |

- footprint present: 4468; footprint absent: 665.
- VACANT labeled: 0 (class anchor EMPTY).
- PARKING-SUSPECT labeled: 0 (parking anchor EMPTY).
- Ratio strictly below 0.05: 676 pins (counted, ratio-only, never labeled).
- UNRESOLVED reason census:
  - (none) : 4468
  - NO-FOOTPRINT;NO-VACANT-CLASS-SOURCE;FOOTPRINT-ABSENCE-PROXY : 665

## By corridor

| corridor | BUILT | VACANT | PARKING-SUSPECT | UNRESOLVED | total |
|---|---:|---:|---:|---:|---:|
| CORRIDOR-COMMERCIAL | 544 | 0 | 0 | 201 | 745 |
| OTHER | 1930 | 0 | 0 | 266 | 2196 |
| RESIDENTIAL-STREET | 1978 | 0 | 0 | 192 | 2170 |
| UNCLASSIFIABLE-ADDRESS | 16 | 0 | 0 | 6 | 22 |

## By precinct

| precinct | BUILT | VACANT | PARKING-SUSPECT | UNRESOLVED | total |
|---|---:|---:|---:|---:|---:|
| 44001 | 40 | 0 | 0 | 5 | 45 |
| 44002 | 385 | 0 | 0 | 31 | 416 |
| 44003 | 16 | 0 | 0 | 21 | 37 |
| 44004 | 30 | 0 | 0 | 16 | 46 |
| 44005 | 144 | 0 | 0 | 31 | 175 |
| 44006 | 134 | 0 | 0 | 17 | 151 |
| 44007 | 65 | 0 | 0 | 5 | 70 |
| 44008 | 73 | 0 | 0 | 14 | 87 |
| 44009 | 494 | 0 | 0 | 20 | 514 |
| 44010 | 347 | 0 | 0 | 35 | 382 |
| 44011 | 338 | 0 | 0 | 64 | 402 |
| 44012 | 58 | 0 | 0 | 8 | 66 |
| 44013 | 295 | 0 | 0 | 36 | 331 |
| 44014 | 266 | 0 | 0 | 60 | 326 |
| 44015 | 70 | 0 | 0 | 9 | 79 |
| 44016 | 473 | 0 | 0 | 58 | 531 |
| 44017 | 116 | 0 | 0 | 12 | 128 |
| 44018 | 184 | 0 | 0 | 92 | 276 |
| 44019 | 477 | 0 | 0 | 44 | 521 |
| 44020 | 222 | 0 | 0 | 27 | 249 |
| 44021 | 241 | 0 | 0 | 60 | 301 |

## Demolition-band cross-tab (frozen inputs 5-6 only)

- Wrecking-placement pin10 in deeds wave1: 122 (all in axis).
- Teardown-lot cohort = wrecking pin10 that are VACANT: 0 (VACANT anchor EMPTY).
- Band years from t13-year-contrast.csv (28 rows, 1999-2026); counted, no causal claim.

| year | wrecking_permits_n | description_demolition_permits_n | teardown_lot_pins_n |
|---|---:|---:|---:|
| 1999 | 0 | 0 | 0 |
| 2000 | 0 | 0 | 0 |
| 2001 | 0 | 0 | 0 |
| 2002 | 0 | 0 | 0 |
| 2003 | 0 | 0 | 0 |
| 2004 | 0 | 0 | 0 |
| 2005 | 0 | 0 | 0 |
| 2006 | 68 | 67 | 0 |
| 2007 | 41 | 42 | 0 |
| 2008 | 46 | 59 | 0 |
| 2009 | 14 | 19 | 0 |
| 2010 | 16 | 23 | 0 |
| 2011 | 16 | 24 | 0 |
| 2012 | 39 | 50 | 0 |
| 2013 | 39 | 48 | 0 |
| 2014 | 54 | 62 | 0 |
| 2015 | 46 | 58 | 0 |
| 2016 | 36 | 47 | 0 |
| 2017 | 18 | 27 | 0 |
| 2018 | 33 | 39 | 0 |
| 2019 | 41 | 54 | 0 |
| 2020 | 22 | 39 | 0 |
| 2021 | 24 | 38 | 0 |
| 2022 | 11 | 20 | 0 |
| 2023 | 26 | 43 | 0 |
| 2024 | 14 | 26 | 0 |
| 2025 | 16 | 24 | 0 |
| 2026 | 33 | 40 | 0 |

## OPEN (named, never fabricated here)

- No vacant-land class source reachable; no parking-indicative class source.
- e14 parking fields retired (not frozen; parking 0/1553, parkingsf 5/1553 nonblank).
- No land-use / improvement / market layer; parking is a proxy only.
- e19 per-PIN condition onsets: no artifact at disk (aggregate e19_transitions_n
  exists in input 6); named secondary view, not computed.
- Footprint vintage gaps: missing footprint on a built-class parcel is a layer
  artifact; residual ambiguity counted (defect 1).
- Vacant-class tax status can lag actual use (defect 3).

