# T13D deed capture — Wave 1 summary

Facts only. Grantee of record is not beneficial owner. Every name match is a LEAD, never an identity.

## Capture census

- Wave-1 universe: 138 distinct pin10 (all 1:1 pin14); fetched: 138; ZERO-DOCS: 14; FAILED fetch rows: 49.
- Result-page documents across fetched pins: 4669.
- In-scope document rows: 841 = DEED-CLASS 670 + DEED-CLASS-NEAR 171.
- Distinct detail pages saved: 647; NO-TEXT-LAYER documents: 0 ().
- EXCLUDED-CLASS documents counted, not captured: 3826.
- LATEST-DEED flags: 119 pins of 119 pins with >=1 dated DEED-CLASS row.

## Two-source count

- Result-page total vs page rows parsed, per pin, is carried in `chunk-log.csv` result-summary rows; in-scope deed rows vs distinct detail pages saved is the captured-document comparison. Shared documents are stored once and referenced from every pin row.

## Doc-type vocabulary actually returned (DEED-CLASS exact cells)

- DEED: 20
- DEED IN TRUST: 93
- QUIT CLAIM DEED: 148
- SPECIAL WARRANTY DEED: 43
- WARRANTY DEED: 366

## Grantee concentration (deed-class grantee-name occurrences)

- CHICAGO TITLE LAND TRUST CO TR: 26/1140 = 0.0228
- OSBORNE MARY ANN G: 6/1140 = 0.0053
- LA SALLE NATL BK TR: 5/1140 = 0.0044
- AMERICAN NATL B T CO CHG: 5/1140 = 0.0044
- LAKE VIEW T S BK TR: 5/1140 = 0.0044
- WROCINSKI CHIARA: 4/1140 = 0.0035
- WROCINSKI DANIEL: 4/1140 = 0.0035
- BANK RAVENSWD TR: 4/1140 = 0.0035
- MOSS JONATHAN P: 4/1140 = 0.0035
- OSBORNE MARY ANN G TRUST: 4/1140 = 0.0035

## Name-match leads (never identities)

- Match rows: 46; distinct grantee names matched: 46.
- LOBBYIST-CLIENT: 2 match rows.
- OWNER: 44 match rows.
- Every match row carries a collision_flag (NONE or MULTI-ENTITY-n/HIGH-FREQ-n/COMMON-NAME-SINGLE-TOKEN) and a lead_flag.

## Sell-through ordering counts (latest or dated deed vs wrecking permit issue date)

- DEMOLITION-BEFORE-SALE: 283 permit-deed pairs over 101 parcels.
- SALE-BEFORE-DEMOLITION: 641 permit-deed pairs over 115 parcels.
- SAME-DAY: 0 permit-deed pairs over 0 parcels.
- NULL-DATE: 0 permit-deed pairs over 0 parcels.
- Every bridge-derived pin row carries `T13L-[SS]-SITUS-SNAPSHOT`: the address is a situs snapshot, not a year-of-event assertion.

## Excluded-class census

- RELEASE: 1399
- MORTGAGE: 1374
- ASSIGNMENT: 502
- MODIFICATION: 94
- POWER OF ATTORNEY: 65
- LIS PENDENS: 53
- RECORD OF PAYMENT: 40
- LIEN: 39
- SUBORDINATION: 36
- AGREEMENT: 33
- MECHANICS LIEN: 30
- FINANCING STATEMENT: 18
- COURT DOC: 16
- AFFIDAVIT: 12
- LIS PENDENS FORECLOSURE: 12
- CONDOMINIUM DECLARATION: 11
- CORRECTION: 11
- PARTIAL RELEASE: 8
- TERMINATION: 7
- CERTIFICATE OF TITLE: 6
- ASSIGNMENT OF BENEFICIAL INT: 5
- AMENDMENT: 4
- FEDERAL LIEN: 4
- JUDGMENT: 4
- CONTRACT: 3
- EXTENSION: 3
- MEMORANDUM: 3
- NOTICE: 3
- RESTRICTION: 3
- AMENDED LIS PENDENS: 2
- CERTIFIED COPY: 2
- CONTINUING FINANCING STMT: 2
- EASEMENT: 2
- LETTER: 2
- PROMISSORY NOTE: 2
- RELEASE FED LIEN: 2
- REMOVAL: 2
- RESOLUTION: 2
- CERTIFICATE: 1
- CORRECTED MORTGAGE: 1
- DECLARATION: 1
- LEASE: 1
- LICENSE: 1
- ORDER: 1
- RELEASE PROBATE: 1
- TRANSFER ON DEATH INSTRUMENT: 1
- TRUST: 1
- VACATION: 1
