> **FACTS ONLY — EDITORIAL LAYER BELONGS TO THE PRINCIPAL.**

# Donor–Development Dossier — Ward 44 (Ald. Bennett Lawson)

**Prepared under:** CHARGE-2E-DONOR-DOSSIER-v2 (contract; sha `8295b4984875ee725757301f9b15fe3feb3d1ada99af8b39c73bfa63411b02b9`)
and DISPATCH-2E-DONOR-DOSSIER-v1.
**Seat:** C — news tie-in, dossier assembly, close report (G4/G5/G6).
**Date of assembly:** 2026-11-24.
**Sources:** public record only — Illinois State Board of Elections (ISBE) D-2/A-1 filings,
Cook County open-data parcel slices, the City of Chicago lobbyist-contribution dataset
(`p9p7-vfqc`), and dated news coverage. No FOIA, no paid databases, no login-walled sources.

---

## 0. How to read this document

This dossier joins three public-record streams for each donor entity that has confirmed
property activity inside Ward 44:

1. **Donations** — itemized campaign-finance rows for *Friends of Bennett Lawson*
   (ISBE CommitteeID 38699), each carrying census ID, amount, date, and filing evidence ref.
2. **In-ward property** — parcel records from the frozen Cook County ward-44 slices, joined
   only on **exact** roster-string matches (case-insensitive, whitespace-collapsed; **no**
   fuzzy matching, no field correction). Each row carries PIN-10, ward precinct, and the
   provenance label of the source object it came from.
3. **News ties** — dated press coverage naming the entity and a named development, each with
   a URL, publication date, and one verbatim sentence. Ties that could not be fetched to a
   2xx body are **not** facts: they appear only in the UNVERIFIED TIER-2 appendix (§8).

**Provenance labels used on property rows**

- `PARCEL ADDRESS OWNER RECORD` — the parcel address file (SLICE-B) lists the entity as the
  owner/mail addressee of record for that PIN in that year. This is an assessor roll entry,
  **not** a deed or a permit.
- `PARCEL SALE` — the entity appears as buyer or seller on a recorded parcel sale (SLICE-A).
- `PTAX-203 TRANSFER` — the entity appears as a party on a PTAX-203 declaration of transfer
  (SLICE-C).
- `TAX-SALE LIEN PURCHASE` — the entity appears as a buyer at a Cook County tax sale
  (SLICE-J). *In this dataset this label yields zero rows (§7).*
- `HISTORICAL ACTIVITY (context only)` — recorder activity (mortgages, quit claims,
  foreclosures) on an already-matched PIN, used as context; **never** name-joined.

Every property row below traces to `tables/donor_property_hits.csv`; every donation row to
`tables/donor_census.csv`; every news row to `tables/donor_news_ties.csv` (promoted from the
Seat C workspace).

---

## 1. Scope and coverage limits (read before the sections)

**Donor universe.** The census covers the itemized donations to *Friends of Bennett Lawson*
that carry a real-estate signature under the charge's mechanical rule: 1,032 census rows
in total (933 D-2 itemized rows summing $802,166.67; 85 lobbyist-GIFT rows summing $58,450.00;
14 A-1 2026-Q4 early rows summing $17,700.00). The entity roster holds 95 rows over 71
distinct donors.

**Why only five entity sections.** The dossier gives a full section to every roster entity
with **confirmed in-ward property activity**. Exact-string joining of the roster against the
frozen donor-role parcel extracts yields confirmed activity for exactly **five** entities:
DLG Management, Peak Properties, GB Property Management, Jennifer Koehler, and John
Borovicka. Every other roster entity returned zero exact hits and is either covered in the
RESOLUTIONS section (§7, for the principal-named and ABSENT-DECLARED entities) or listed as
a near-miss in the tier-2 appendix (§8). This follows charge A6: sections exist only for
entities with confirmed hits, plus the mandatory RESOLUTIONS and tier-2 sections.

**Summary of confirmed entities**

| Entity | Roster | Donations (rows / total) | In-ward PINs | Exact hits | Verified news ties |
|---|---|---:|---:|---:|---:|
| DLG Management | R0024 | 6 / $13,500.00 | 5 | 79 | 6 |
| Peak Properties | R0074 | 1 / $500.00 | 6 | 41 | 6 |
| GB Property Management | R0005 | 1 / $5,000.00 | 1 | 12 | 0 |
| Jennifer Koehler | R0034 | 5 / $6,000.00 | 1 | 3 | 0 |
| John Borovicka | R0038 | 1 / $500.00 | 1 | 2 | 0 |

**What the in-ward property rows do and do not prove.**

- SLICE-B rows (the large majority) are **assessor parcel-address owner records** — the entity
  is the owner or mail addressee of record for that PIN in that tax year. They are **not**
  deeds and **not** permits. A SLICE-B row establishes that the entity's name is on the
  parcel record for that year; it does not by itself establish a purchase, sale, or
  development.
- SLICE-A (parcel sales) and SLICE-C (PTAX-203) rows are recorded transactions and name the
  entity as a party. John Borovicka is the only entity with such a row, and there he is the
  **seller**.
- Grain is PIN-10 (the parcel). A PIN-10 may carry multiple PIN-14 condominium units; the
  sections report the PIN-14 where the source row provides one.

**Coverage limits of the frozen slices.** The frozen donor-role slices are a **ward-44
extract** of the Cook County parcel data (all SLICE-B PIN-10s fall in township prefix `14`,
5,133 distinct PIN-10s). A property the entity owns **outside** Ward 44 will not appear, and
addresses not present in the extract read "not located in the frozen slice" rather than
"does not exist." This is why most named news developments key to
"NOT-LOCATED-IN-WARD44-SLICE": the news story can be true and the property still be outside
the extract. This is a stated coverage boundary, not a finding.

**Permit-name surface.** Per the charge's measured constraints, no verified permit dataset
in `ward44-model` carries applicant or owner names (R3-permits has 5 columns, no name field).
Permit-level attribution is therefore **absent by construction**, not omitted.

**Historical activity rows.** The recorder slice (SLICE-HISTORICAL) carries no party names
and is never name-joined. Its rows are attached, as labelled context only, to PINs already
matched by the donor-role join. They show mortgage, quit-claim, and foreclosure activity on
those PINs and say nothing about who the parties were.


## 2. DLG Management  (`R0024`)

### Donations

| Census ID | Donor of record | Employer (filing) | Amount | Date | Reporting period | Source kind | Evidence ref |
|---|---|---|---:|---|---|---|---|
| C0151 | Gassman, David | DLG Management | $6,000.00 | 10/19/2022 | 10/1/2022 to 12/31/2022 | ISBE-D2-P1-INDIVIDUAL | `M-A-D2-02:P1:row52` |
| C0352 | Gassman, David | DLG Management | $1,000.00 | 7/12/2023 | 7/1/2023 to 9/30/2023 | ISBE-D2-P1-INDIVIDUAL | `M-A-D2-05:P1:row13` |
| C0451 | Gassman, David | DLG Management | $2,500.00 | 4/29/2024 | 4/1/2024 to 6/30/2024 | ISBE-D2-P1-INDIVIDUAL | `M-A-D2-08:P1:row16` |
| C0515 | Gassman, David | DLG Management | $1,500.00 | 7/19/2024 | 7/1/2024 to 9/30/2024 | ISBE-D2-P1-INDIVIDUAL | `M-A-D2-09:P1:row17` |
| C0579 | Gassman, David | DLG Management | $1,000.00 | 3/28/2025 | 1/1/2025 to 3/31/2025 | ISBE-D2-P1-INDIVIDUAL | `M-A-D2-11:P1:row9` |
| C0669 | Gassman, David | DLG Management | $1,500.00 | 7/31/2025 | 7/1/2025 to 9/30/2025 | ISBE-D2-P1-INDIVIDUAL | `M-A-D2-13:P1:row18` |

**Total across 6 row(s): $13,500.00.**

*Attribution note:* the filings name the individual donor; the entity `DLG Management` is the employer-of-record on that row. The link is the filing's own employer field, verbatim — not an inferred relationship.

### In-ward property

79 exact-match parcel row(s) across 5 distinct PIN(s).

| PIN-10 | Address | Precinct | Years on roll | Rows | Provenance |
|---|---|---|---|---:|---|
| `1420426032` | 3238 N CLARK ST 1 | 44021 | 2007–2026 (20 yrs) | 20 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD] |
| `1420426033` | 3230 N CLARK ST 2 | 44021 | 2007–2026 (20 yrs) | 20 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD] |
| `1420426039` | 916 W BELMONT AVE B | 44021 | 2014–2026 (13 yrs) | 13 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD] |
| `1420427031` | 802 W BELMONT AVE | 44021 | 2014–2026 (13 yrs) | 13 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD] |
| `1421308036` | 720 W BUCKINGHAM PL | 44005 | 2014–2026 (13 yrs) | 13 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD]; PARCEL ADDRESS OWNER RECORD [OWNER-ADDRESS RECORD] |

**Precinct geography:**

- Precinct 44005 (Ward 44, precinct 5; 2026 registration 1283, 2026 ballots 1091). Lincoln Park / south Lakeview, Buckingham-Belmont corridor
- Precinct 44021 (Ward 44, precinct 21; 2026 registration 1644, 2026 ballots 1312). Lakeview central, Clark Street / Belmont corridor

**Historical recorder activity on matched PINs** — *context only, not name-joined; the recorder slice carries no party names.*

| PIN-10 | Document type | Document no. | Recorded | Consideration |
|---|---|---|---|---:|
| `1421308036` | MORTGAGE | 1433010051 | 2014-11-26 | $2,100,000.00 |

### News ties

- **Block Club Chicago**, 2026-02-19 — The Phoenix, 3611 N Halsted St (Lakeview, 188 units)  
  URL: https://blockclubchicago.org/2026/02/19/northalsted-apartment-project-with-188-units-heads-to-planning-commission/  
  Verbatim: “Chicago-based DLG Management is behind the proposal to build a 10-story mixed-use building with ground-floor retail and about 70 parking spaces.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.
- **Block Club Chicago**, 2026-02-19 — The Phoenix, 3611 N Halsted St (Lakeview, 188 units)  
  URL: https://blockclubchicago.org/2026/02/19/northalsted-apartment-project-with-188-units-heads-to-planning-commission/  
  Verbatim: “David Gassman, owner of DLG Management, is calling the apartment building The Phoenix, named after Phoenix Electrical Manufacturing, which was at the site until the building was demolished in 2024.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.
- **Chicago Tribune**, 2026-02-19 — The Phoenix, 3611 N Halsted St (Lakeview, 188 units)  
  URL: https://www.chicagotribune.com/2026/02/19/chicago-plan-commission-approves-lakeview-tower-and-hundreds-of-fulton-market-apartments/  
  Verbatim: “Builder DLG Development plans to create 188 units, including 38 affordable apartments, at 3611 N. Halsted St., and transform an adjacent alley into a public park.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.
- **Block Club Chicago**, 2024-08-15 — 1740 W North Shore Ave (Rogers Park, DLG->Casey Capital sale)  
  URL: https://blockclubchicago.org/2024/08/15/rogers-park-tenants-forced-out-by-big-rent-hike-as-area-faces-affordability-crisis-its-heartbreaking/  
  Verbatim: “This spring, Bastin and her neighbors received a notice from building owner DLG Management that the complex had been purchased by Casey Capital, a real estate company founded in 2020.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.
- **Block Club Chicago**, 2023-03-14 — 5035 N Sheridan Rd (Uptown, 77 units)  
  URL: https://blockclubchicago.org/2023/03/14/uptown-retail-building-to-be-replaced-with-77-apartments-ground-floor-commercial-space/  
  Verbatim: “Development firm DLG Management is behind the project.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.
- **Block Club Chicago**, 2022-04-19 — 1710 W Lunt Ave (Rogers Park, scrapped 20-unit rezoning)  
  URL: https://blockclubchicago.org/2022/04/19/rogers-park-development-scrapped-after-developer-alderwoman-cant-agree-on-plan-to-coexist-with-hare-krishna-temple-next-door/  
  Verbatim: “Instead of building a 13-unit addition onto the apartment building at 1710 W. Lunt Ave., developer David Gassman will rehab the structure into eight units, Ald. Maria Hadden (49th) said in an email newsletter.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.

---

## 3. Peak Properties  (`R0074`)

### Donations

| Census ID | Donor of record | Employer (filing) | Amount | Date | Reporting period | Source kind | Evidence ref |
|---|---|---|---:|---|---|---|---|
| C0218 | Peak Properties | — | $500.00 | 12/15/2022 | 10/1/2022 to 12/31/2022 | ISBE-D2-P1-INDIVIDUAL | `M-A-D2-02:P1:row119` |

**Total across 1 row(s): $500.00.**

### In-ward property

41 exact-match parcel row(s) across 6 distinct PIN(s).

| PIN-10 | Address | Precinct | Years on roll | Rows | Provenance |
|---|---|---|---|---:|---|
| `1420110020` | 1230 W GRACE ST | 44019 | 2016–2017 (2 yrs) | 2 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD] |
| `1420121002` | 3653 N GREENVIEW AVE HSE | 44016 | 2000–2002 (3 yrs) | 3 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD] |
| `1420327026` | 1214 W MELROSE ST | 44002 | 2000–2006 (7 yrs) | 7 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD] |
| `1420421029` | 3238 N CLIFTON AVE | 44010 | 2000–2012 (13 yrs) | 13 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD] |
| `1420424014` | 3221 N KENMORE AVE 1FRT | 44010 | 2000–2012 (13 yrs) | 13 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD] |
| `1429215024` | 1105 W WELLINGTON AVE | 44009 | 2000–2002 (3 yrs) | 3 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD] |

**Precinct geography:**

- Precinct 44002 (Ward 44, precinct 2; 2026 registration 1204, 2026 ballots 874). Lakeview east of Halsted, south of Belmont
- Precinct 44009 (Ward 44, precinct 9; 2026 registration 1847, 2026 ballots 1284). Lakeview east, Wellington-Diversey corridor
- Precinct 44010 (Ward 44, precinct 10; 2026 registration 2218, 2026 ballots 1299). Lakeview core, Clifton-Kenmore between Belmont and Addison
- Precinct 44016 (Ward 44, precinct 16; 2026 registration 1847, 2026 ballots 1288). Lakeview north, Greenview between Grace and Waveland
- Precinct 44019 (Ward 44, precinct 19; 2026 registration 1871, 2026 ballots 1245). Lakeview north, Grace Street corridor

**Historical recorder activity on matched PINs** — *context only, not name-joined; the recorder slice carries no party names.*

| PIN-10 | Document type | Document no. | Recorded | Consideration |
|---|---|---|---|---:|
| `1420121002` | MORTGAGE | 1319942015 | 2013-07-18 | $1,640,000.00 |
| `1420121002` | MORTGAGE | 1425941021 | 2014-09-16 | $4,800,000.00 |
| `1420327026` | MORTGAGE | 1301045043 | 2013-01-10 | $620,591.00 |

### News ties

- **Block Club Chicago**, 2019-05-14 — 3108-3116 N Milwaukee Ave (Avondale, 34-unit)  
  URL: https://blockclubchicago.org/2019/05/14/tenants-protest-eviction-from-avondale-apartment-building-but-management-says-its-time-for-market-rates/  
  Verbatim: “But Mike Zucker, CEO of that company, Peak Properties, defended the move, saying the tenants are “under paying” for rent.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.
- **Block Club Chicago**, 2019-06-18 — 3108-3116 N Milwaukee Ave (Avondale, 34-unit)  
  URL: https://blockclubchicago.org/2019/06/18/with-their-backs-against-the-wall-avondale-tenants-facing-eviction-sue-management/  
  Verbatim: “Mike Zucker, CEO of the property management company Peak Properties, one of the defendants named in the lawsuit, disputes the allegations.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.
- **Chicago Sun-Times**, 2019-04-22 — 3100 block N Milwaukee Ave (Milwaukee-Haussen Tenants Union)  
  URL: https://chicago.suntimes.com/news/2019/4/22/18623331/tenants-of-logan-square-building-organize-call-in-protest-against-landlords  
  Verbatim: “The building’s landlords are Herb Linn, a real estate lawyer at Pedersen & Houpt, and Mike Zucker, chief executive of Peak Properties, a real estate management company.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.
- **The Real Deal Chicago**, 2026-03-03 — Cross Street / Peak merger (9,000-unit portfolio)  
  URL: https://therealdeal.com/chicago/2026/03/03/cross-street-folds-peak-properties-into-residential-business/  
  Verbatim: “Peak, which manages more than 9,000 units across Chicago neighborhoods, will continue operating locally under its own name.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.
- **REBusinessOnline**, 2024-11-19 — Stewart School Lofts, 4525 N Kenmore (Uptown, 64 units)  
  URL: https://rebusinessonline.com/peak-properties-completes-64-unit-residential-conversion-of-historic-school-in-chicago/  
  Verbatim: “CHICAGO — Peak Properties has added Stewart School Lofts in Chicago’s Uptown neighborhood to its management portfolio.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.
- **Chicago YIMBY**, 2026-02-25 — 3121 N Sheridan Rd (Lake View, 296 units)  
  URL: https://chicagoyimby.com/2026/02/apartment-conversion-revealed-for-former-senior-living-in-lake-view.html  
  Verbatim: “The completed project will be managed by Peak Properties and leased by Cross Street.”  
  Development precinct: 44003; coincides with a matched donor PIN: NO.

---

## 4. GB Property Management  (`R0005`)

### Donations

| Census ID | Donor of record | Employer (filing) | Amount | Date | Reporting period | Source kind | Evidence ref |
|---|---|---|---:|---|---|---|---|
| C0849 | Berkowitz, Greg | GB Property Management | $5,000.00 | 9/8/2026 | 7/1/2026 to 9/30/2026 | ISBE-D2-P1-INDIVIDUAL | `M-A-D2-17:P1:row8` |

**Total across 1 row(s): $5,000.00.**

*Attribution note:* the filings name the individual donor; the entity `GB Property Management` is the employer-of-record on that row. The link is the filing's own employer field, verbatim — not an inferred relationship.

### In-ward property

12 exact-match parcel row(s) across 1 distinct PIN(s).

| PIN-10 | Address | Precinct | Years on roll | Rows | Provenance |
|---|---|---|---|---:|---|
| `1428111050` | 2928 N BROADWAY ST | 44018 | 2015–2026 (12 yrs) | 12 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD] |

**Precinct geography:**

- Precinct 44018 (Ward 44, precinct 18; 2026 registration 1247, 2026 ballots 923). Lakeview north along Broadway, Grace-Waveland

**Historical recorder activity:** none in the matched-PIN history slice for this entity.

### News ties

No verified news tie naming this entity in a development context was found in the sources searched. Negative search record is in the close report (the close report (declared gaps; AMBIGUITIES)).

---

## 5. Jennifer Koehler  (`R0034`)

### Donations

| Census ID | Donor of record | Employer (filing) | Amount | Date | Reporting period | Source kind | Evidence ref |
|---|---|---|---:|---|---|---|---|
| C0962 | Jennifer Koehler | — | $1,500.00 | 2023-03-22 | lobbyist contribution period 2023-01-01..2023-03-31 | LOBBYIST-GIFT | `M-A-P9P7:row15:contribution_id=1189732390` |
| C0982 | Jennifer Koehler | — | $1,000.00 | 2024-07-11 | lobbyist contribution period 2024-07-01..2024-09-30 | LOBBYIST-GIFT | `M-A-P9P7:row35:contribution_id=1394262713` |
| C0988 | Jennifer Koehler | — | $500.00 | 2024-10-08 | lobbyist contribution period 2024-10-01..2024-12-31 | LOBBYIST-GIFT | `M-A-P9P7:row41:contribution_id=2338987309` |
| C1002 | Jennifer Koehler | — | $1,500.00 | 2025-07-03 | lobbyist contribution period 2025-07-01..2025-09-30 | LOBBYIST-GIFT | `M-A-P9P7:row55:contribution_id=1103133734` |
| C1021 | Jennifer Koehler | — | $1,500.00 | 2026-06-22 | lobbyist contribution period 2026-04-01..2026-06-30 | LOBBYIST-GIFT | `M-A-P9P7:row74:contribution_id=760215731` |

**Total across 5 row(s): $6,000.00.**

### In-ward property

3 exact-match parcel row(s) across 1 distinct PIN(s).

| PIN-10 | Address | Precinct | Years on roll | Rows | Provenance |
|---|---|---|---|---:|---|
| `1420215046` | 1153 W GRACE ST 1N | 44019 | 2004–2006 (3 yrs) | 3 | PARCEL ADDRESS OWNER RECORD [MAIL-ADDRESS RECORD+OWNER-ADDRESS RECORD] |

**Precinct geography:**

- Precinct 44019 (Ward 44, precinct 19; 2026 registration 1871, 2026 ballots 1245). Lakeview north, Grace Street corridor

**Historical recorder activity on matched PINs** — *context only, not name-joined; the recorder slice carries no party names.*

| PIN-10 | Document type | Document no. | Recorded | Consideration |
|---|---|---|---|---:|
| `1420215046` | MORTGAGE | 1303133003 | 2013-01-31 | $196,000.00 |
| `1420215046` | QUIT CLAIM DEED | 1303133002 | 2013-01-31 | — |
| `1420215046` | QUIT CLAIM DEED | 1310531061 | 2013-04-15 | — |
| `1420215046` | MORTGAGE | 1311404036 | 2013-04-24 | $193,400.00 |
| `1420215046` | MORTGAGE | 1312255111 | 2013-05-02 | $174,000.00 |
| `1420215046` | CORRECTED MORTGAGE | 1315429089 | 2013-06-03 | $174,000.00 |
| `1420215046` | QUIT CLAIM DEED | 1315429088 | 2013-06-03 | — |
| `1420215046` | MORTGAGE | 1316235001 | 2013-06-11 | $194,450.00 |
| `1420215046` | MORTGAGE | 1317555039 | 2013-06-24 | $245,800.00 |
| `1420215046` | MORTGAGE | 1320735110 | 2013-07-26 | $174,000.00 |
| `1420215046` | MORTGAGE | 1324042104 | 2013-08-28 | $165,000.00 |
| `1420215046` | MORTGAGE | 1408647008 | 2014-03-27 | $197,669.00 |
| `1420215046` | MORTGAGE | 1412833067 | 2014-05-08 | $180,000.00 |
| `1420215046` | MORTGAGE | 1428855023 | 2014-10-15 | $146,700.00 |
| `1420215046` | MORTGAGE | 1434219070 | 2014-12-08 | $126,400.00 |
| `1420215046` | MORTGAGE | 1434219071 | 2014-12-08 | $7,500.00 |

### News ties

No verified news tie naming this entity in a development context was found in the sources searched. Negative search record is in the close report (the close report (declared gaps; AMBIGUITIES)).

---

## 6. John Borovicka  (`R0038`)

### Donations

| Census ID | Donor of record | Employer (filing) | Amount | Date | Reporting period | Source kind | Evidence ref |
|---|---|---|---:|---|---|---|---|
| C1007 | John Borovicka | — | $500.00 | 2025-07-29 | lobbyist contribution period 2025-07-01..2025-09-30 | LOBBYIST-GIFT | `M-A-P9P7:row60:contribution_id=1326897928` |

**Total across 1 row(s): $500.00.**

### In-ward property

2 exact-match parcel row(s) across 1 distinct PIN(s).

| PIN-10 | Address | Precinct | Years on roll | Rows | Provenance |
|---|---|---|---|---:|---|
| `1420412051` | *(no address in source row)* | 44011 | 2016–2016 (1 yrs) | 2 | PARCEL SALE; PTAX-203 TRANSFER |

**Precinct geography:**

- Precinct 44011 (Ward 44, precinct 11; 2026 registration 1384, 2026 ballots 982). Lakeview west, Racine-Southport, south of Addison

**Recorded transaction detail** (SLICE-A sale / SLICE-C PTAX-203):

- `1420412051` · Warranty · doc `1605546070` · recorded 2016-02-16 · consideration $557,500.00 · party field: `seller_name` · PARCEL SALE
- `1420412051` · Warranty Deed · doc `1605546070D` · recorded 2016-02-24 · consideration $557,500.00 · party field: `step_4_seller_name` · PTAX-203 TRANSFER

**Historical recorder activity on matched PINs** — *context only, not name-joined; the recorder slice carries no party names.*

| PIN-10 | Document type | Document no. | Recorded | Consideration |
|---|---|---|---|---:|
| `1420412051` | LIS PENDENS FORECLOSURE | 1328929091 | 2013-10-16 | — |
| `1420412051` | MORTGAGE | 1403047063 | 2014-01-30 | $249,600.00 |
| `1420412051` | MORTGAGE | 1414733077 | 2014-05-27 | $351,500.00 |
| `1420412051` | MORTGAGE | 1508239042 | 2015-03-23 | $351,000.00 |
| `1420412051` | QUIT CLAIM DEED | 1508239041 | 2015-03-23 | — |

### News ties

No verified news tie naming this entity in a development context was found in the sources searched. Negative search record is in the close report (the close report (declared gaps; AMBIGUITIES)).

---

## 7. RESOLUTIONS

One paragraph per entity the principal named, plus every roster entity whose resolution is 
ABSENT-DECLARED. Each paragraph states facts and the search trail only.

### 7.1 Peak Properties — CONFIRMED

**Donor.** "Peak Properties" is a donor of record: $500.00 received 12/15/2022, reporting 
period 10/1/2022–12/31/2022, census row `C0218`, filing evidence `M-A-D2-02:P1:row119` 
(Schedule A Part 1, Individual Contributions). The $500.00 is below the $1,000 A-1 threshold 
and appears as an itemized Schedule A row.

**In-ward property.** 41 exact-match parcel rows across 6 PINs, all from SLICE-B 
(parcel address owner records): `1420421029` (3238 N Clifton Ave, precinct 44010, 2000–2012), 
`1420424014` (3221 N Kenmore Ave, precinct 44010, 2000–2012), `1420327026` (1214 W Melrose St, 
precinct 44002, 2000–2006), `1420121002` (3653 N Greenview Ave, precinct 44016, 2000–2002), 
`1420110020` (1230 W Grace St, precinct 44019, 2016–2017), `1429215024` (1105 W Wellington Ave, 
precinct 44009, 2000–2002). Three historical mortgage records on matched PINs are included as 
context in the entity section above (§3).

**Variants tried (case-insensitive exact substring):** "Peak Properties" — found; 
"Peak Properties LLC", "Peak Properties, Inc.", "Peak Property", "Peak" — not found as 
separate donor strings. The legal-form suffix "LLC" appears in public listings but not in the 
filing; the roster evidence is the filing line (SOS registry unreachable — close report declared gaps).

**News.** Six verified ties (§3), each keyed to its development and, where the 
frozen ward-44 slice locates the address, to a precinct. No verified tie's development sits on 
a matched Peak PIN.

### 7.2 BJB Properties, Inc. — principal-ruled entity behind "JBJ"; CONFIRMED donor, ZERO in-ward hits in the frozen slices

**Principal ruling.** By principal ruling of 2026-11-24, the entity intended by "JBJ Properties" 
is **BJB Properties, Inc.** — the filings' exact string ("JBJ" is a transposition). The literal 
string "JBJ Properties" remains on record as measured: ABSENT-DECLARED (§7.3).

**Donor.** "BJB Properties, Inc." is a donor of record: $2,000.00 received 7/17/2024, reporting 
period 7/1/2024–9/30/2024, census row `C0507`, filing evidence `M-A-D2-09:P1:row9`. Roster row `R0003`.

**In-ward property — ZERO hits.** The exact string "BJB Properties, Inc." returns **no** match in 
any frozen DONOR-role slice (SLICE-A seller/buyer names, SLICE-B owner/mail address names, 
SLICE-C PTAX buyer/seller names, SLICE-J tax-sale buyers, dwt7-rycp additional buyers). The join 
basis is exact-string only (trim + whitespace-collapse + uppercase; no fuzzy, no field correction); 
a near-miss string **"BJB Partners"** and other variants were **not** joined. The zero is therefore 
a measured exact-string zero on the frozen slices, not an unperformed step.

**News.** Three verified ties naming BJB Properties, listed here with URL, date, and verbatim
sentence; plus one UNVERIFIED-RESOLUTION tie (a 2025 six-property refinance story, 403-blocked)
rendered only in the tier-2 appendix (§8.2). A separate tie naming "BJB Partners" (151 N
Michigan) was found but **not** attributed, because the strings differ and no records check
established identity.

- **The Chicago Reporter**, 2013-01 — Astor House, Rogers Park (SRO conversion)  
  URL: https://www.chicagoreporter.com/door-closes-astor-house-activist-born/  
  Verbatim: “Astor House was sold to a new owner in October 2012, and its units are now offered as rentals by BJB Properties, a North Side realtor known for turning single-room occupancy hotels into upscale high-rises.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.
- **Uptown Update**, 2013-04-23 — Hotel Chateau, 3838 N Broadway (Uptown SRO gut-rehab)  
  URL: https://www.uptownupdate.com/2013/04/chateau-hotel-update.html  
  Verbatim: “Ald. Cappleman recently convened a meeting with the Dept. of Family & Support Services, BJB Properties (the manager of 3838 N. Broadway, Ltd), Catholic Charities, and other social services to assist with the coordination of moving the residents in the 45 remaining units to safer and affordable housing.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.
- **Uptown Update**, 2013-02-04 — Abbott Hotel and four other Lake View SRO renovations  
  URL: https://www.uptownupdate.com/2013/02/patch-30-day-lease-termination-notices.html  
  Verbatim: “Behind five of those SRO building renovations, including Lake View’s Abbott Hotel, is BJB Properties LLC Principal Jamie Purcell.”  
  Development precinct: NOT-LOCATED-IN-WARD44-SLICE; coincides with a matched donor PIN: NA-OUTSIDE-SLICE.

### 7.3 JBJ Properties (literal string) — ABSENT-DECLARED

**Status.** No exact match for "JBJ Properties" (or an exact variant) exists in any queried source. 
Recorded as an absence under the no-fuzzy rule; not converted into a near-miss.

**Search trail.** Query date 2026-11-24. **5 distinct sources queried:** (1) 17 ISBE D-2 quarterly 
reports (2022-08-26..2026-09-30) + 10 A-1 2026Q4 early reports; (2) City of Chicago lobbyist-
contribution dataset `p9p7-vfqc` (85 rows naming LAWSON); (3) chicagopolitics.org aggregate; 
(4) the frozen Cook County parcel slices (SLICE-A/B/C), read-only; (5) general web search. 
**8 exact variants tried:** JBJ Properties; JBJ Property; JBJ Properties LLC; JBJ Properties, Inc.; 
JBJ Properties Inc; JBJ Properties L.L.C.; J.B.J. Properties; JBJ. Result: 0 matches. Full trail: 
`dossier-work/a-census/work/jbj-resolution-trail.md`.

**Near-misses recorded, not attributed:** "BJB Properties, Inc." ($2,000, 7/17/2024) and employer 
strings "JAB Real Estate" / "JAB Real Estate, Inc." are different exact strings.


### 7.4 Other ABSENT-DECLARED roster entities

None. The roster carries exactly one ABSENT-DECLARED row (R0095, the literal "JBJ Properties", §7.3). 
All other 94 roster rows are CONFIRMED donor rows.


---

## 8. UNVERIFIED TIER-2 APPENDIX

**Every row below is UNVERIFIED and is stated as NOT a fact.** These are near-miss string 
occurrences that were deliberately **not** joined (exact match is required; no fuzzy matching), 
plus the one 403-blocked news tie. 46 tier-2 near-miss rows follow, one line each.

### 8.1 Tier-2 near-miss rows (UNVERIFIED)

| # | Roster ID | Roster entity | Near-miss source string | Class | Occurrences | Slices / fields | Sample PIN-10s |
|---:|---|---|---|---|---:|---|---|
| 1 | R0026 | George Loukas Real Estate | GEORGE LOUKAS | SOURCE-SUBSET | 331 | SLICE-B+SLICE-C / mail_address_name+owner_address_name+step_4_seller_name | 1420228035, 1420400027, 1420400031, 1420400032, 1420400030 |
| 2 | R0026 | George Loukas Real Estate | LOUKAS GEORGE | SOURCE-SUBSET | 1 | SLICE-A / buyer_name | 1420402007 |
| 3 | R0092 | ICM Properties, Inc | ICM PROPERTIES | SOURCE-SUBSET | 184 | SLICE-B / mail_address_name+owner_address_name | 1420405012, 1420405013, 1420412006, 1420416023, 1420424010 |
| 4 | R0057 | Mangan Builders Inc. | MANGAN BUILDERS | SOURCE-SUBSET | 145 | SLICE-B / mail_address_name+owner_address_name | 1420110009, 1420110010, 1420220005, 1420220004, 1420125013 |
| 5 | R0056 | Mangan, John W | JOHN MANGAN | SOURCE-SUBSET | 4 | SLICE-B / mail_address_name+owner_address_name | 1429226050 |
| 6 | R0069 | O'Neill and Sons Construction | O'NEILL & SONS | SOURCE-SUBSET | 2 | SLICE-B / mail_address_name+owner_address_name | 1420406049 |
| 7 | R0080 | Beal Properties | BEAL PROPERTIES LLC | SOURCE-SUPERSET | 4 | SLICE-B / mail_address_name | 1428113027 |
| 8 | R0014 | Campise, Francis | FRANCIS AND DARIAN CAMPISE | SOURCE-SUPERSET | 1 | SLICE-A / buyer_name | 1420224005 |
| 9 | R0011 | Castleview Construction | CASTLEVIEW CONSTRUCTION,INC. | SOURCE-SUPERSET | 1 | SLICE-A / buyer_name | 1421311012 |
| 10 | R0016 | Cocagne, David | DAVID COCAGNE MANASI | SOURCE-SUPERSET | 19 | SLICE-B / mail_address_name+owner_address_name | 1420124033 |
| 11 | R0016 | Cocagne, David | DAVID J COCAGNE | SOURCE-SUPERSET | 2 | SLICE-A+SLICE-C / buyer_name+step_4_buyer_name | 1420124033 |
| 12 | R0016 | Cocagne, David | DAVID J. COCAGNE | SOURCE-SUPERSET | 2 | SLICE-A+SLICE-C / seller_name+step_4_seller_name | 1420124033 |
| 13 | R0075 | Compass | COMPASS PROPERTIES INC | SOURCE-SUPERSET | 1 | SLICE-A / seller_name | 1420409002 |
| 14 | R0075 | Compass | COMPASS PROPERTY MANAGEME | SOURCE-SUPERSET | 2 | SLICE-A / buyer_name | 1420410034, 1429203038 |
| 15 | R0075 | Compass | COMPASS PROPERTY MANAGEMENT, LLC | SOURCE-SUPERSET | 4 | SLICE-A+SLICE-C / seller_name+step_4_buyer_name+step_4_seller_name | 1429203038, 1420410034 |
| 16 | R0075 | Compass | COMPASS PROPERTY MGMT | SOURCE-SUPERSET | 39 | SLICE-B / mail_address_name+owner_address_name | 1420410034, 1429203038 |
| 17 | R0015 | JAB Real Estate | JAB REAL ESTATE  OPPOR | SOURCE-SUPERSET | 8 | SLICE-B / mail_address_name+owner_address_name | 1429206022 |
| 18 | R0038 | John Borovicka | JOHN L BOROVICKA | SOURCE-SUPERSET | 4 | SLICE-B / mail_address_name+owner_address_name | 1420412051 |
| 19 | R0047 | Landrosh, Patrick | PATRICK E LANDROSH AS TRU | SOURCE-SUPERSET | 1 | SLICE-A / seller_name | 1420225027 |
| 20 | R0047 | Landrosh, Patrick | PATRICK E LANDROSH AS TRUSTEE OF THE PATRICK LANDROSH TRUST DATED 2/24/2013 | SOURCE-SUPERSET | 1 | SLICE-C / step_4_seller_name | 1420225027 |
| 21 | R0047 | Landrosh, Patrick | PATRICK E. LANDROSH, AS T | SOURCE-SUPERSET | 1 | SLICE-A / seller_name | 1420225027 |
| 22 | R0047 | Landrosh, Patrick | PATRICK E. LANDROSH, AS TRUSTEE OF THE PATRICK E. LANDROSH TRUST DATED FEBRUARY 24, 2013 | SOURCE-SUPERSET | 1 | SLICE-C / step_4_seller_name | 1420225027 |
| 23 | R0058 | Mangan, Robert | ROBERT T MANGAN | SOURCE-SUPERSET | 1 | SLICE-C / step_4_seller_name | 1420117027 |
| 24 | R0065 | Michael Ezgur | MICHAEL H EZGUR ESQ | SOURCE-SUPERSET | 14 | SLICE-B / mail_address_name+owner_address_name | 1428203028 |
| 25 | R0074 | Peak Properties | PEAK PROPERTIES LLC | SOURCE-SUPERSET | 143 | SLICE-B / mail_address_name+owner_address_name | 1420302020, 1420305036, 1420317054, 1420331013, 1420421029 |
| 26 | R0081 | Silverstein, William | WILLIAM & THOMAS SILVERSTEIN | SOURCE-SUPERSET | 1 | SLICE-A / buyer_name | 1420410011 |
| 27 | R0089 | Voshel, Anne | ANNE B VOSHEL | SOURCE-SUPERSET | 36 | SLICE-B / mail_address_name+owner_address_name | 1428107053 |
| 28 | R0089 | Voshel, Anne | ANNE B.  VOSHEL | SOURCE-SUPERSET | 2 | SLICE-A+SLICE-C / seller_name+step_4_seller_name | 1428107053 |
| 29 | R0093 | Winick, Adam | ADAM P WINICK, AS TRUSTEE | SOURCE-SUPERSET | 1 | SLICE-A / seller_name | 1420229048 |
| 30 | R0093 | Winick, Adam | ADAM P. WINICK, TRUSTEE A.P.WINICK | SOURCE-SUPERSET | 1 | SLICE-A / buyer_name | 1421313031 |
| 31 | R0093 | Winick, Adam | ADAM WINICK, V. PRESID | SOURCE-SUPERSET | 4 | SLICE-B / mail_address_name+owner_address_name | 1420417052 |
| 32 | R0010 | Broderick, William | BRODERICK WILLIAM | TOKEN-SET-EQUAL | 1 | SLICE-A / seller_name | 1421311012 |
| 33 | R0014 | Campise, Francis | FRANCIS CAMPISE | TOKEN-SET-EQUAL | 5 | SLICE-A+SLICE-B / mail_address_name+owner_address_name+seller_name | 1420315021 |
| 34 | R0025 | Gassman, David | DAVID GASSMAN | TOKEN-SET-EQUAL | 95 | SLICE-B / mail_address_name+owner_address_name | 1421308037, 1421308036, 1420427031, 1420426039 |
| 35 | R0025 | Gassman, David | GASSMAN DAVID | TOKEN-SET-EQUAL | 1 | SLICE-A / buyer_name | 1420426039 |
| 36 | R0092 | ICM Properties, Inc | ICM PROPERTIES INC | TOKEN-SET-EQUAL | 619 | SLICE-B / mail_address_name+owner_address_name | 1420121032, 1420108013, 1420113022, 1420322007, 1420311013 |
| 37 | R0034 | Jennifer Koehler | KOEHLER JENNIFER | TOKEN-SET-EQUAL | 1 | SLICE-A / seller_name | 1420215046 |
| 38 | R0047 | Landrosh, Patrick | PATRICK LANDROSH | TOKEN-SET-EQUAL | 27 | SLICE-B / mail_address_name+owner_address_name | 1420225027 |
| 39 | R0057 | Mangan Builders Inc. | MANGAN BUILDERS INC | TOKEN-SET-EQUAL | 2 | SLICE-B / mail_address_name+owner_address_name | 1420124034 |
| 40 | R0056 | Mangan, John W | JOHN W MANGAN | TOKEN-SET-EQUAL | 6 | SLICE-C / step_4_seller_name | 1420110010, 1420110009, 1420125013 |
| 41 | R0056 | Mangan, John W | JOHN W. MANGAN | TOKEN-SET-EQUAL | 1 | SLICE-C / step_4_seller_name | 1420220004 |
| 42 | R0058 | Mangan, Robert | ROBERT MANGAN | TOKEN-SET-EQUAL | 23 | SLICE-A+SLICE-B+SLICE-C / buyer_name+mail_address_name+owner_address_name+step_4_buyer_name | 1420117027 |
| 43 | R0070 | Paris, Arthur | ARTHUR  PARIS | TOKEN-SET-EQUAL | 66 | SLICE-A+SLICE-B+SLICE-C / buyer_name+mail_address_name+owner_address_name+step_4_buyer_name | 1420220030, 1420220031 |
| 44 | R0076 | Pizer, Jonathan | JONATHAN PIZER | TOKEN-SET-EQUAL | 1 | SLICE-C-ADDL-BUYERS-RECOVERED / buyer_name | 1421306038 |
| 45 | R0081 | Silverstein, William | WILLIAM SILVERSTEIN | TOKEN-SET-EQUAL | 37 | SLICE-A+SLICE-B+SLICE-C / buyer_name+mail_address_name+owner_address_name+step_4_buyer_name+step_4_seller_name | 1420230002, 1421303044, 1428108019 |
| 46 | R0093 | Winick, Adam | ADAM WINICK | TOKEN-SET-EQUAL | 4 | SLICE-B / mail_address_name+owner_address_name | 1428102015 |

### 8.2 UNVERIFIED-RESOLUTION news ties

Per charge A5, a URL that resolves 403/bot-block is **not** a pass. Each such tie is marked 
UNVERIFIED-RESOLUTION, its curl transcript is preserved, and it appears here only.

- **UNVERIFIED** — Connect CRE, 2025-02-21: Six-property Fannie Mae refinance (244 E Pearson, 1036 N Dearborn, 320 N Michigan, 1246 W Pratt, 11 W Division, 1939 N Lincoln)  
  URL: https://www.connectcre.com/stories/lument-provides-111m-to-refi-chicago-mf-portfolio/  
  HTTP: 403 (Cloudflare managed challenge). 403 Cloudflare managed challenge (cf-mitigated: challenge) on 5 retries; transcript in news-raw/. Per charge A5 this tie is UNVERIFIED-RESOLUTION and is rendered ONLY in the tier-2 appendix, never as fact.  
  Candidate sentence (NOT verified against a 2xx body): “The transaction refinances existing bank debt for the sponsor BJB Properties, a Chicago-based owner-operator focused on long-term holds that currently owns and manages over 70 communities.”
