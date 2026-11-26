# TIMELINE — 3839 N Clark St

Charge: `CHARGE-ATTR-CLARK3839-SERVICETODONATION-v1.md` (sha256
`55d3347b16936943e133163bf837e451ea340b33096294f15cb5b8d04b1fbf23`, sha16 pin verified first action).
Seat C3839, cmd/GOAT lane. All dates below trace to a fetched row or to the
cited gated artifact. Month-level entries are labeled as such.

## MEASURED BASELINE CORRECTION

The charge states the ward-44 e5 capture "correctly contains no rows" for
3839 N Clark. Disk check contradicts this: all six address-scoped permits
appear in `attribution/captures/e5-permits-ward44.csv` with
`street_number=3839`, `street_name=CLARK ST`, `street_direction=N`,
`ward=44` (verified by `permit_` field parse: B100823811, 100817949,
100944003, 100959101, B101010782, 101053956). The parcel is therefore
present in the ward-44-filtered capture as filed; no absence is relied on.

| Date | Event | Source / row ref | Fetch date | Notes |
| --- | --- | --- | --- | --- |
| 2016-06-01 | Warranty deed purchase: grantor BALAIS CONSUELO O → grantee CLARK APTS LLC, $675,000 | `attribution/analysis/targeted-clark/entity-resolution-clark.md` §RESOLUTIONS; gated `crs-doc-401583705.html/.txt` (doc 1616219145) | 2026-11-25 (gated artifact) | Deed chain gated; cited, NOT re-fetched. Direct conveyance, no trust number. |
| 2016-06-10 | PTAX-203 buyer of record CLARK APARTMENTS LLC recorded; consideration $675,000; declaration id 20160501606633 | gated artifact §MECHANISM-STATEMENTS; doc 1616219145D | 2026-11-25 (gated artifact) | Registry-string variant of the same collateral. |
| 2018 (registration year) | Lobbyist client registration "CLARK APARTMENTS LLC C/O ROBERT & JOHN MANGAN", 1607 W Waveland Ave; filed 2019-01-18 | `attribution/analysis/targeted-clark/lobbyist-clients-mangan-clark.csv` line 3; gated artifact ADDENDUM | 2026-11-25 (gated artifact) | OFFICIAL-FILING-CARE-OF tier. Year is a filing year, not a day. |
| 2019-06-05 | Wrecking/demolition permit application started (B100823811) | `attribution/analysis/clark3839/permits-3839-n-clark.csv` row 1 (Socrata id 3042116) | 2026-11-26 | "WRECK AND REMOVE A 2 STORY MASONRY MULTI UNIT RESIDENCE AND A DETACHED FRAME GARAGE". |
| 2019-07-03 | New-construction permit application started (100817949) | `permits-3839-n-clark.csv` row 2 (Socrata id 3032834) | 2026-11-26 | Nine residential units, garage, gymnasium. |
| 2019-08-09 | Wrecking/demolition permit issued (B100823811) | `permits-3839-n-clark.csv` row 1 | 2026-11-26 | Permit status COMPLETE; owner contact CLARK APARTMENTS LLC. |
| 2019-09 (month-level) | ZBA case 463-19-Z (3839 N Clark) minutes | gated artifact LANE 3A; `targeted-clark/zba-sep2019-minutes.pdf` (archived copy, snapshot 20250310045950) | 2026-11-25 (gated artifact) | Archived copy cited; live-copy fetch not attempted. |
| 2020-01-27 | New-construction permit issued (100817949) | `permits-3839-n-clark.csv` row 2 | 2026-11-26 | Reported cost $625,000; GC MANGAN BUILDERS, INC. |
| 2021-10-12 | Easy-permit-process permit issued (100944003) | `permits-3839-n-clark.csv` row 3 (Socrata id 3217189) | 2026-11-26 | Alternative code approval on permit 100817949. |
| 2022-02-16 | Elevator-equipment permit issued (100959101) | `permits-3839-n-clark.csv` row 4 (Socrata id 3239381) | 2026-11-26 | Owner contact CLARK APARTMENTS, LLC. |
| 2022-08-30 | Committee 38699 (Friends of Bennett Lawson) D-1 Statement of Organization filed | `attribution/captures/isbe-filing-index.csv` line 365 | 2026-11-25 (ISBE-CAP) | Committee's earliest filing; no 38699 D-2 exists before the 2022-08-26 period. |
| 2022-09-28 | Donation: Mangan, John — $500 | `donations-mangan-certified.csv` line 366; D-2 2022-08-26_2022-09-30 text line 366 | 2026-11-26 | 1607 W Waveland Ave, Chicago IL 60613. First Mangan donation found. |
| 2022-09-28 | Donation: Mangan, Robert — $500 | `donations-mangan-certified.csv` line 371; D-2 2022-08-26_2022-09-30 text line 371 | 2026-11-26 | Same address. |
| 2022-12-02 | Donation: Mangan, John W — $400 | `donations-mangan-certified.csv`; D-2 2022-10-01_2022-12-31 text line 720 | 2026-11-26 | Same address. |
| 2023-04-17 | Electrical-upgrade permit issued (B101010782; application 2023-03-28) | `permits-3839-n-clark.csv` row 5 (Socrata id 3314834) | 2026-11-26 | 1200 AMP service upgrade to the nine-dwelling building. |
| 2023-05-14 | Donation: Mangan, Robert — $200 | `donations-mangan-certified.csv`; D-2 2023-04-01_2023-06-30 text line 120 | 2026-11-26 | Same address. |
| 2023-07-16 | Donation: Mangan, John W — $400 | `donations-mangan-certified.csv`; D-2 2023-07-01_2023-09-30 text line 239 | 2026-11-26 | Same address. |
| 2024-04-26 | Donation: Mangan, John W — $1,000 (employer Mangan Homes; occupation Real Estate) | `donations-mangan-certified.csv`; D-2 2024-04-01_2024-06-30 text line 301 | 2026-11-26 | Same address. |
| 2024-10-18 | Renovation/alteration permit issued (101053956; application 2024-06-25) | `permits-3839-n-clark.csv` row 6 (Socrata id 3382442) | 2026-11-26 | Six-unit addition; fifteen apartments total; reported cost $1,200,000. |
| 2025-08-03 | Donation: Mangan, Robert — $500 | `donations-mangan-certified.csv`; D-2 2025-07-01_2025-09-30 text line 290 | 2026-11-26 | Same address. |
| 2026-06-23 | Donation: Mangan, Robert — $1,000 (employer Mangan Builders Inc.; occupation Property Manager) | `donations-mangan-certified.csv`; `attribution/captures/isbe-d2-text/38699-2026-04-01_2026-06-30.txt` line 413 | 2026-11-25 (ISBE-CAP) | Also in gated `isbe-d2-38699-contributors.csv` line 54. |

TIMELINE-COMPLETE
