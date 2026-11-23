# STAGE 4 MANIFEST — ACS 2024 5-year block-group retrieval (DRAFTED, AWAITING API KEY)

## Blocking input
- Census API key: EMPTY — awaiting principal registration at
  https://api.census.gov/data/key_signup.html (free; key arrives by email).
  DO NOT DISPATCH this manifest until the key exists. The key is a secret:
  passed to the seat via environment variable CENSUS_API_KEY only, never
  written into any committed file, never printed in logs.

## Source (scout-confirmed)
Base: https://api.census.gov/data/2024/acs/acs5
Syntax: get=<vars>&for=block%20group:*&in=state:17%20county:031%20tract:<6-digit>&key=$CENSUS_API_KEY

## Items
D1  Population:            B01003_001E
D2  Tenure:                B25003_001E, B25003_002E, B25003_003E
D3  Median HH income:      B19013_001E
D4  Education (25+):       B15003_001E, B15003_022E, B15003_023E, B15003_025E
D5  Household vehicles:    B08201_001E, B08201_002E, B08201_003E
D6  Units in structure:    B25024_001E ... B25024_011E
D7  Median gross rent:     B25064_001E, B25031_001E ... B25031_007E
    (add _001M/_002M margins for D1-D3 only, keep column count sane)

Retrieval set: the 23 geometry-correct tracts (deliverables/S4-scout.md §2b set B):
17031060400,17031060500,17031061000,17031061100,17031061200,17031061500,
17031061901,17031061902,17031062000,17031062100,17031062200,17031062300,
17031062400,17031062900,17031063000,17031063100,17031063200,17031063301,
17031063302,17031063303,17031063400,17031831900,17031832000
One request per tract (23 requests), saved as raw/stage-4/acs_<tract>.json.
 tract 8xxx specials: verify population; zero/small is a legitimate result — record, don't drop.

## Output
- tables/acs_2024_blockgroups.csv: geoid, tract, block_group, + one column per variable
- deliverables/S4-census.md: per-request HTTP status, row counts, anomalies,
  sha256 of output. Key never appears anywhere in the deliverable.

## Acceptance
- 53 expected BG rows (±2); every tract returns 200 or a documented GAP
- no synthesized values; margins-of-error columns labeled
- key redaction verified: grep -r the key string across repo = 0 hits
