# T13-DC deed-chain summary

Facts only. A recurring grantee name is a RECURRING-NAME fact, never an identity; no intent or beneficial-owner claim is made. R-B3 binds.

## Reconciliation

- CSV rows: 841 = 650 distinct (pin10,doc_number) chain links + 191 exact-key duplicate rows collapsed (of which 35 rows differ only in latest_deed_flag; no chain-fact field differs). Every chain row traces to at least one CSV row (source_csv_lines carried).
- Universe pins: 138; pins with CSV rows: 122; ZERO-DOCS-CHAIN pins: 16 (placeholders counted separately, excluded from timing and flip denominators).
- Shared documents: 3 (0905849063; 2109119033; 2204501002); each pin's link counted once, per-grantee parcel credit deduped within pin.
- Capped pins enumerated mechanically from chunk-log TRUNCATION-SUSPECT/PAGE-SIZE-CAP reason codes: 6 (1420113007, 1420113010, 1420113042, 1420121011, 1420124014, 1420310019). Concentration shares touching these pins are LOWER BOUNDS.

## Chain completeness

- TRUNCATION-SUSPECT: 6 pins
- ZERO-DOCS-CHAIN: 16 pins
- NEAR-ONLY-NO-LATEST: 3 pins
- CHAIN-GAP-DECLARED: 79 pins
- COMPLETE: 34 pins
- NEAR-ONLY-NO-LATEST pins: 1420310023, 1420318002, 1420318004
- CHAIN-GAP-DECLARED ordered adjacent pairs: 160 over 84 pins (5 of them carry a higher-precedence label under the declared order TRUNCATION-SUSPECT > ZERO-DOCS-CHAIN > NEAR-ONLY-NO-LATEST > CHAIN-GAP-DECLARED > COMPLETE); earliest captured deed year is carried on every chain row. A gap is a missing captured document class, not an ownership inference.
- Multi-permit pins: 9; each anchor is the earliest date under the declared bridge-first/CSV-token rule, and all 9 match the earliest CSV wrecking_permits date. Token pin 1420311011 uses N2975507:2026-10-28 from the CSV cell (absent from the bridge).

## Accumulation verdict (pre-registered rule)

- Denominator: 1084 NAME-NORM v1 normalized grantee attributions over 138 parcels (distinct links, both classes, ZERO-row pins contribute zero).
- Top-1/3/5/10 cumulative shares: 0.018450 / 0.032288 / 0.041513 / 0.059963 of 1084.
- PRE-REGISTERED RULE: top-5 >=40% CONCENTRATED / <25% DIFFUSE / else MIXED. Top-5 = 45/1084 = 0.041513 -> **DIFFUSE**. Rule applied as fixed; not re-tuned.
- RECURRING-NAME: CHICAGO TITLE LAND TRUST CO TR — 20 attributions, 17/138 parcels, collision_flag=NONE
- RECURRING-NAME: CHICAGO TITLE TRUST CO — 9 attributions, 9/138 parcels, collision_flag=NONE
- RECURRING-NAME: LAKE VIEW T S BK TR — 6 attributions, 4/138 parcels, collision_flag=NONE
- RECURRING-NAME: AMERICAN NATL B T CO CHG — 5 attributions, 5/138 parcels, collision_flag=NONE
- RECURRING-NAME: BANK RAVENSWD TR — 5 attributions, 3/138 parcels, collision_flag=NONE
- Secondary (non-binding): distinct parcels per grantee / 138 carried on every NAME row; all NAME rows carry collision_flag.

## Acquisition timing

- AFTER-DEMOLITION: 213/650 = 0.327692
- LE-1Y: 98/650 = 0.150769
- 1-3Y: 25/650 = 0.038462
- 3-7Y: 29/650 = 0.044615
- GT-7Y: 285/650 = 0.438462
- UNBANDED: 0/650 = 0.000000
- ZERO-DOCS chains excluded from denominators: 16 pins. UNBANDED links: 0. AFTER-DEMOLITION links (recorded after anchor): 213.
- Share of links recorded within 3 years before anchor (LE-1Y + 1-3Y): 0.189231; more than 7 years before: 0.438462. First-deed lags: n=122, median=7288 days, min=-4064, max=14448.
- Timing verdict: reported as count shares above; no intent or signature claim is made from these shares.

## Flip census

- Qualifying adjacent purchase/resale pairs (both dated, 0-1095 days, grantor-name overlap): 192 over 87 parcels; both DEED-CLASS and DEED-CLASS-NEAR eligible, class carried; single-deed chains ineligible by construction. Counts only, no speculation claim.

## OPEN items (declared, not fetched)

- OPEN-CAPPED: 6 capped pins may under-count earliest deeds; named fetch = CRS Search/ResultByPin full sorted result walk plus Document/Detail for every missing doc_number on those pins.
- OPEN-PREDIGITAL: deeds outside CRS index depth surface as CHAIN-GAP-DECLARED; named fetch = Cook County Clerk historical deed index for the named gap pins' earliest captured deed years.
- OPEN-FINANCING: mortgages and assignments are outside the DEED-CLASS vocabulary; named fetch = CRS Document/Detail for excluded-class documents on the gap pins.
- OPEN-IDENTITY: grantee-name recurrence and collisions cannot resolve entities; named fetch = Illinois Secretary of State business entity registry (NOT executed; R-B3 forbids identity claims).
- OPEN-ZERO-DOCS: 16 universe pins have no CSV deed rows; named fetch = non-CRS county archive search by pin10 (NOT executed).

Acceptance: independent pass and determinism results are recorded in close-T13DC-deedchain.md.
