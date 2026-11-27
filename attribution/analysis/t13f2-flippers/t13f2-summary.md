# T13-F2 — flip-market analysis readout

Charge: CHARGE-ATTR-T13F2-FLIPPERS-v1; sha256 89b0a2690be563349428d578f402d8760b96694d9b50a0ff5471db20dd72c0bf. Zero network fetches; all facts from the gated corpus.

## Reconciliation and falsifiers

- 192 T13DC flip pairs → 192 enriched rows; distinct reconciliation keys (pin10,d1_doc_number,d2_doc_number) = 192; 0 gaps in either direction; 0 invented pairs; 87 distinct parcels.
- Carried days_between vs recomputed calendar days: 192/192 MATCH, 0 mismatches (window falsifier clean).
- Chain grain: 650 distinct (pin10,doc_number) links, every d1/d2 doc joined; 841-row wave1 grain never used. 2 pairs touch a shared document; 19 pairs sit on TRUNCATION-SUSPECT pins (lower-bound facts).

## Concentration verdict (pre-registered, applied as written)

- Denominator = total buyer-name attributions N = 333 over the 192 pairs (explode ';', NAME-NORM v1, dedupe within pair); distinct buyer names = 301.
- Buyer top-1/3/5/10 = 9/333 = 0.027027; 18/333 = 0.054054; 23/333 = 0.069069; 33/333 = 0.099099.
- **DIFFUSE** — top-5 share 0.069069 under CONCENTRATED >=0.40 / DIFFUSE <0.25 / else MIXED. Not re-tuned.
- Secondary seller view: denominator M = 276; distinct seller names = 255; top-1/3/5/10 shares 0.018116 / 0.036232 / 0.050725 / 0.086957; **DIFFUSE**.
- Seller-side shares are name-level, not entity-level: a seller is the grantor(d2) ∩ grantee(d1) overlap and may be one of several grantors on d2.

## Flipper recurrence census

- Distinct normalized buyer names = 301; RECURRING-FLIPPER (>=2 pairs) = 19 names; ONE-OFF = 282 names.
- Top recurring buyer names (RECURRING-NAME facts, never identities):
- CHICAGO TITLE LAND TRUST CO TR — 9 pairs, 9 parcels, collision_flag=NONE
- CHICAGO TITLE TRUST CO — 5 pairs, 5 parcels, collision_flag=NONE
- LAZARRE JENNIFER A — 4 pairs, 2 parcels, collision_flag=NONE
- LAKE VIEW T S BK TR — 3 pairs, 1 parcels, collision_flag=MULTI-ENTITY-2
- AMERICAN NATL B T CO CHGO TR — 2 pairs, 2 parcels, collision_flag=NONE
- BANK RAVENSWD TR — 2 pairs, 2 parcels, collision_flag=NONE
- CAFFREY LIAM P TRUST — 2 pairs, 2 parcels, collision_flag=NONE
- GORDON SCOTT M — 2 pairs, 1 parcels, collision_flag=NONE
- HOURIHANE DAVID — 2 pairs, 1 parcels, collision_flag=NONE
- KOHLER RANDOLPH T — 2 pairs, 1 parcels, collision_flag=NONE

## Margin picture (raw; never annualized, never imputed)

- Both d1 and d2 consideration numeric: 131/192 = 0.682292; d2 numeric 159/192 = 0.828125; d1 numeric 154/192 = 0.802083. Blanks are CONSIDERATION-MISSING, never filled.
- Numeric deltas (d2 − d1): n=131, min=-1500000.00, median=71000.00, max=18845000.00; positive=72, zero=29, negative=30.
- As-recorded consideration may be $0 or nominal for quit-claims/trust transfers; a small delta is not characterized as an arm's-length or non-arm's-length transfer.

## Demolition-position census (year grain, strict inequality)

- DEMOLISHED-BETWEEN: 3/192 = 0.015625
- DEMOLISHED-BEFORE-PAIR: 35/192 = 0.182292
- DEMOLISHED-AFTER-PAIR: 94/192 = 0.489583
- BOUNDARY-UNPLACEABLE: 60/192 = 0.312500
- BOUNDARY-UNPLACEABLE = anchor year equal to d1_year or d2_year; counted separately with their window days and deltas, never silently assigned. No intent or beneficial-owner claim.
- Boundary sensitivity population (n=60; pin10, d1 doc, d2 doc, anchor year, d1 year, d2 year, window days, delta USD):
- 1420113003, 1601149206, 1721449051, 2016, 2016, 2017, 569, 1545000.00
- 1420113007, 0835231057, 0903418019, 2009, 2008, 2009, 48, CONSIDERATION-MISSING
- 1420113007, 0903418019, 1101431123, 2009, 2009, 2011, 710, CONSIDERATION-MISSING
- 1420113013, 0730542003, 1000457096, 2007, 2007, 2010, 795, CONSIDERATION-MISSING
- 1420113028, 1226918012, 1420418034, 2014, 2012, 2014, 666, CONSIDERATION-MISSING
- 1420113028, 1420418034, 1616733022, 2014, 2014, 2016, 693, 1400000.00
- 1420113041, 0614540160, 0805122111, 2008, 2006, 2008, 636, CONSIDERATION-MISSING
- 1420113041, 0805122111, 0809133018, 2008, 2008, 2008, 40, CONSIDERATION-MISSING
- 1420113042, 2006345087, 2126507460, 2020, 2020, 2021, 568, 3489000.00
- 1420113047, 1519122024, 1614449015, 2015, 2015, 2016, 318, 1565000.00
- 1420121002, 1319942014, 1611841059, 2013, 2013, 2016, 1014, 1970000.00
- 1420124014, 1414129031, 1601249269, 2014, 2014, 2016, 601, 1975000.00
- 1420124015, 1536219073, 1605556286, 2016, 2015, 2016, 58, CONSIDERATION-MISSING
- 1420124027, 1305042118, 1418118017, 2013, 2013, 2014, 496, CONSIDERATION-MISSING
- 1420124048, 1215904114, 1215904115, 2012, 2012, 2012, 0, CONSIDERATION-MISSING
- 1420125005, 1416441000, 1623141001, 2014, 2014, 2016, 797, -583300.00
- 1420125007, 1722149099, 1822849343, 2017, 2017, 2018, 372, 1950000.00
- 1420125010, 1233841048, 1431835057, 2012, 2012, 2014, 711, 1980000.00
- 1420126006, 1233126177, 1428033044, 2012, 2012, 2014, 680, 2095000.00
- 1420302021, 2318433194, 2422514432, 2023, 2023, 2024, 406, 296000.00
- 1420310018, 1330241067, 1510742016, 2013, 2013, 2015, 535, 1875000.00
- 1420311026, 1602718014, 1830934043, 2016, 2016, 2018, 1013, 1825000.00
- 1420318036, 0616342064, 0634726155, 2006, 2006, 2006, 184, CONSIDERATION-MISSING
- 1420319028, 1319742000, 1503733009, 2013, 2013, 2015, 570, 1577500.00
- 1420319029, 2312840045, 2415020217, 2023, 2023, 2024, 387, 2075000.00
- 1420319030, 1516322055, 1516322058, 2015, 2015, 2015, 0, 33962.00
- 1420319032, 1532322040, 1814449224, 2015, 2015, 2018, 917, CONSIDERATION-MISSING
- 1420319039, 0526341180, 0626933066, 2006, 2005, 2006, 371, CONSIDERATION-MISSING
- 1420319039, 0626933066, 0734135178, 2006, 2006, 2007, 437, CONSIDERATION-MISSING
- 1420322014, 1015534106, 1108439086, 2010, 2010, 2011, 294, CONSIDERATION-MISSING
- 1420322018, 0527127095, 0805841098, 2008, 2005, 2008, 882, -130000.00
- 1420322018, 0805841098, 0912505047, 2008, 2008, 2009, 433, 1485000.00
- 1420322024, 0903755011, 1017954022, 2009, 2009, 2010, 507, 1320500.00
- 1420322029, 1328829084, 1427355030, 2014, 2013, 2014, 350, 1673000.00
- 1420322039, 1817706121, 2105520214, 2018, 2018, 2021, 974, 18845000.00
- 1420323007, 1005712068, 1103533043, 2010, 2010, 2011, 343, 1473500.00
- 1420323008, 1017404054, 1218035008, 2012, 2010, 2012, 736, CONSIDERATION-MISSING
- 1420323011, 1417134068, 1417522002, 2014, 2014, 2014, 4, CONSIDERATION-MISSING
- 1420323016, 0421105321, 0703942059, 2007, 2004, 2007, 924, 0.00
- 1420323016, 0707342132, 0917347046, 2007, 2007, 2009, 831, 1766000.00
- 1420323018, 2116746097, 2306933102, 2021, 2021, 2023, 632, -25000.00
- 1420323020, 1403722032, 1518916029, 2014, 2014, 2015, 517, 1760000.00
- 1420326013, 0428216173, 0710733024, 2007, 2004, 2007, 921, CONSIDERATION-MISSING
- 1420326013, 0710733024, 0905849063, 2007, 2007, 2009, 682, CONSIDERATION-MISSING
- 1420326014, 0603004165, 0710041190, 2007, 2006, 2007, 435, 135000.00
- 1420326014, 0710041190, 0905849063, 2007, 2007, 2009, 689, CONSIDERATION-MISSING
- 1420326015, 1236201042, 1324841041, 2013, 2012, 2013, 252, CONSIDERATION-MISSING
- 1420326020, 1422010000, 1520549033, 2014, 2014, 2015, 350, 1580000.00
- 1420326030, 1526733031, 1620815129, 2015, 2015, 2016, 306, 1575000.00
- 1420327006, 2114101200, 2216028010, 2021, 2021, 2022, 384, 680000.00
- 1420327009, 2033204001, 2134912007, 2021, 2020, 2021, 383, -173000.00
- 1420327029, 2318046005, 2502720272, 2023, 2023, 2025, 578, 745000.00
- 1420327030, 2120301225, 2216104116, 2021, 2021, 2022, 323, 637000.00
- 1420327041, 1516610049, 1613401060, 2015, 2015, 2016, 333, CONSIDERATION-MISSING
- 1420330006, 1335704025, 1429649027, 2014, 2013, 2014, 304, 1650000.00
- 1420330010, 2509322031, 2521022260, 2025, 2025, 2025, 117, CONSIDERATION-MISSING
- 1420330010, 2521022260, 2617619008, 2025, 2025, 2026, 331, CONSIDERATION-MISSING
- 1420330014, 1413241061, 1526655134, 2014, 2014, 2015, 499, 1511000.00
- 1420330015, 1307222012, 1335455032, 2013, 2013, 2013, 282, 1625000.00
- 1420330018, 0601002270, 0733705033, 2006, 2006, 2007, 692, 1105000.00
- Completeness labels on pairs: CHAIN-GAP-DECLARED 137; COMPLETE 36; TRUNCATION-SUSPECT 19.
- Pair-level collision flags (buyer cell): MULTI-ENTITY-2 8; NONE 184.
- Pair-level collision flags (seller cell): MULTI-ENTITY-2 8; NONE 184.

## Lead list (LEADS ONLY)

- Exact-normalized-string matches: 45 rows over 39 distinct flipper names; DONOR 0; LOBBYIST-CLIENT 0; OPERATOR 12; OWNER 33; 4 collision-flagged rows.
- A name match is a lead derived from a recurring name string; it is never an identity, beneficial-owner, or intent claim (R-B3). Trust-style strings are grantee-of-record strings.
- Flipper names with leads:
- ENGLE SARAH (BOTH) ↔ OPERATOR: universe_verbatim=ENGLE SARAH; collision_flag=NONE
- HOURIHANE DAVID (BOTH) ↔ OPERATOR: universe_verbatim=HOURIHANE DAVID; collision_flag=NONE
- LENZKE LORETTA (BOTH) ↔ OPERATOR: universe_verbatim=LENZKE LORETTA; collision_flag=NONE
- 1230 W HENDERSON LLC (SELLER) ↔ OPERATOR: universe_verbatim=1230 W HENDERSON LLC; collision_flag=NONE
- 3243 N LAKEWOOD LLC (SELLER) ↔ OPERATOR: universe_verbatim=3243 N LAKEWOOD LLC; collision_flag=NONE
- 3312 N LAKEWOOD LLC (SELLER) ↔ OPERATOR: universe_verbatim=3312 N LAKEWOOD LLC; collision_flag=NONE
- 3426 N SOUTHPORT LLC (SELLER) ↔ OPERATOR: universe_verbatim=3426 N SOUTHPORT LLC; collision_flag=NONE
- 3538 N JANSSEN LLC (SELLER) ↔ OPERATOR: universe_verbatim=3538 N JANSSEN LLC; collision_flag=NONE
- BARRETT HOMES LLC (SELLER) ↔ OPERATOR: universe_verbatim=BARRETT HOMES LLC; collision_flag=NONE
- DOUBLING DOWN LLC (SELLER) ↔ OPERATOR: universe_verbatim=DOUBLING DOWN LLC; collision_flag=NONE
- GVP GREENVIEW LLC (SELLER) ↔ OPERATOR: universe_verbatim=GVP GREENVIEW LLC; collision_flag=NONE
- SUBURBAN HOME LLC (SELLER) ↔ OPERATOR: universe_verbatim=SUBURBAN HOME LLC; collision_flag=NONE
- 1323 HENDERSON LLC (BOTH) ↔ OWNER: universe_verbatim=1323 HENDERSON LLC; collision_flag=NONE
- 1324 W SCHOOL LLC (BOTH) ↔ OWNER: universe_verbatim=1324 W SCHOOL LLC; collision_flag=NONE
- 3744 N JANSSEN HCP LLC (BOTH) ↔ OWNER: universe_verbatim=3744 N JANSSEN HCP LLC; collision_flag=NONE
- HEFFERNAN BLDR LLC (BOTH) ↔ OWNER: universe_verbatim=HEFFERNAN BLDR LLC; collision_flag=NONE
- CHICAGO TITLE TRUST CO (BUYER) ↔ OWNER: universe_verbatim=CHICAGO TITLE TRUST CO; collision_flag=NONE
- FLANGOLD DEV LLC (BUYER) ↔ OWNER: universe_verbatim=FLANGOLD DEV LLC; collision_flag=NONE
- MPCC PROPERTIES LLC (BUYER) ↔ OWNER: universe_verbatim=MPCC PROPERTIES LLC; collision_flag=NONE
- PP PARTNERS (BUYER) ↔ OWNER: universe_verbatim=PP PARTNERS; collision_flag=MULTI-ENTITY-2
- SOUTHPORT 3452 LLC (BUYER) ↔ OWNER: universe_verbatim=SOUTHPORT 3452 LLC; collision_flag=NONE
- SOUTHPORT ASSETS LLC (BUYER) ↔ OWNER: universe_verbatim=SOUTHPORT ASSETS LLC; collision_flag=NONE
- 1230 W HENDERSON LLC (SELLER) ↔ OWNER: universe_verbatim=1230 W HENDERSON LLC; collision_flag=NONE
- 1233 W ROSCOE LLC (SELLER) ↔ OWNER: universe_verbatim=1233 W ROSCOE LLC; collision_flag=NONE
- 1317 W MELROSE LLC (SELLER) ↔ OWNER: universe_verbatim=1317 W MELROSE LLC; collision_flag=NONE
- 1321 W MELROSE LLC (SELLER) ↔ OWNER: universe_verbatim=1321 W MELROSE LLC; collision_flag=NONE
- 1321 W SCHOOL LLC (SELLER) ↔ OWNER: universe_verbatim=1321 W SCHOOL LLC; collision_flag=NONE
- 3235 LAKEWOOD LLC (SELLER) ↔ OWNER: universe_verbatim=3235 LAKEWOOD LLC; collision_flag=NONE
- 3312 N LAKEWOOD LLC (SELLER) ↔ OWNER: universe_verbatim=3312 N LAKEWOOD LLC; collision_flag=NONE
- 3426 N SOUTHPORT LLC (SELLER) ↔ OWNER: universe_verbatim=3426 N SOUTHPORT LLC; collision_flag=NONE
- 3446 JANSSEN LLC (SELLER) ↔ OWNER: universe_verbatim=3446 JANSSEN LLC; collision_flag=NONE
- 3637 N LAKEWOOD LLC (SELLER) ↔ OWNER: universe_verbatim=3637 N LAKEWOOD LLC; collision_flag=NONE
- 3637 N WAYNE LLC (SELLER) ↔ OWNER: universe_verbatim=3637 N WAYNE LLC; collision_flag=NONE
- 3643 N WAYNE LLC (SELLER) ↔ OWNER: universe_verbatim=3643 N WAYNE LLC; collision_flag=NONE
- 3708 N JANSSEN LLC (SELLER) ↔ OWNER: universe_verbatim=3708 N JANSSEN LLC; collision_flag=NONE
- 3723 N GREENVIEW LLC (SELLER) ↔ OWNER: universe_verbatim=3723 N GREENVIEW LLC; collision_flag=NONE
- 3753 N GREENVIEW LLC (SELLER) ↔ OWNER: universe_verbatim=3753 N GREENVIEW LLC; collision_flag=NONE
- BARRETT HOMES LLC (SELLER) ↔ OWNER: universe_verbatim=BARRETT HOMES LLC; collision_flag=MULTI-ENTITY-5;HIGH-FREQ-5
- BLOOMFIELD WOLFRAM LLC (SELLER) ↔ OWNER: universe_verbatim=BLOOMFIELD WOLFRAM LLC; collision_flag=MULTI-ENTITY-2
- DOUBLING DOWN LLC (SELLER) ↔ OWNER: universe_verbatim=DOUBLING DOWN LLC; collision_flag=NONE
- DRUMMIN DEV INC (SELLER) ↔ OWNER: universe_verbatim=DRUMMIN DEV INC; collision_flag=NONE
- EIRPOL LLC (SELLER) ↔ OWNER: universe_verbatim=EIRPOL LLC; collision_flag=MULTI-ENTITY-2
- GVP GREENVIEW LLC (SELLER) ↔ OWNER: universe_verbatim=GVP GREENVIEW LLC; collision_flag=NONE
- MARTINUCCI SERGIO (SELLER) ↔ OWNER: universe_verbatim=MARTINUCCI SERGIO; collision_flag=NONE
- MIDDLEFORK CAP LLC (SELLER) ↔ OWNER: universe_verbatim=MIDDLEFORK CAP LLC; collision_flag=NONE

## OPEN items (declared, not fetched)

- OPEN-IDENTITY: recurring seller/buyer names and collision flags cannot resolve entities; named fetch = Illinois Secretary of State business entity registry (NOT executed; R-B3 forbids identity claims).
- OPEN-CAPPED: TRUNCATION-SUSPECT pins may hide earlier deeds, so pair windows and deltas are lower bounds; named fetch = CRS Search/ResultByPin full sorted result walk plus Document/Detail for every missing doc_number on those pins.
- OPEN-PREDIGITAL: CHAIN-GAP-DECLARED pairs may predate the captured index depth; named fetch = Cook County Clerk historical deed index for the named gap pins' earliest captured deed years.
- OPEN-CONSIDERATION: blank or non-numeric consideration is CONSIDERATION-MISSING; named fetch = CRS Document/Detail image review for the named doc_numbers (NOT executed).
- OPEN-BOUNDARY: anchor year equal to a deed year is unplaceable at year grain; named fetch = original wrecking permit issue date detail and deed execution-date detail for the boundary pairs (NOT executed).

Acceptance: pair reconciliation, determinism, and independent-pass results are recorded in close-T13F2-flippers.md.
