# LAYER C STRAWMAN — Ward 44 plank placement model

> **STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION**

This document is a strawman placement model for the principal's editing. It is not a
recommendation, not a messaging document, and not a substitute for the principal's
judgment. Every placement claim below is an analytical statement about which model
columns give a plank a measured foothold in a data-defined faction. No new campaign
position is introduced; the five planks are exactly the principal's fixed set.

## Provenance and reading rules

> **STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION**

**Manifest.** `manifests/stage-7b-manifest.md` (locked 2026-11-23, principal-authorized).

**Inputs.** All Stage 7 fold outputs and the swing table:

| input | file | sha256 |
|---|---|---|
| F1 master | `tables/w44_precinct_master.csv` | `56bf77016501732aba70ebbc5c921cc43713d8d575724baceb6827ff101e5778` |
| F2 ACS | `tables/w44_acs_precincts.csv` | `2b0836ce72ab3c9ac8f4dbbd70502e571b4020ae30506de6eb9b7e26527cf3fb` |
| F3 signals | `tables/w44_signals_precincts.csv` | `6e5f133fcb25e213a9cbcb915b7f18afa8ba89d66d17d1db03d69a38ea32c180` |
| F4 institutions | `tables/w44_institutions.csv` | `a89ca175cfee844c9101cbaa0028f52e563c4e664540672f069bf41a7055b37c` |
| swing | `tables/swing_bch_to_surcharge.csv` | `c2734142ca1e738907950cc4a2355c8a4a3885a2081418f451ddd41ca79b92cf` |

The F1–F4 hashes are the Stage 7 fold hashes recorded in `deliverables/S7-fold-census.md`;
the swing hash is the S-swing hash recorded in `deliverables/S-swing-census.md`.

**Campaign plank text.** `deliverables/S7b-plank-intake.md` (extracted verbatim
2026-11-23 from `https://www.kalenfor44.com/`; hash recorded in
`deliverables/S7b-census.md`). The five headings as published are: Affordable Housing;
Safe Streets; People-Powered Government; Public Safety; Stand Up to Corporate Interests.

**Fixed plank set and equal structural weight.** The matrix below uses the principal's
five planks in the principal's order, with no emphasis ordering. Each plank gets the same
section depth, the same three line types, and the same six faction rows. No plank is
ranked above another.

**Definitions used in every table and cell.**

- **Pooled** percentage = Σ numerator ÷ Σ denominator across the faction's member
  precincts, not the mean of precinct shares.
- **Range** = the minimum and maximum of the named precinct column within the faction.
- **Faction** = a data-pattern group of precincts, not an official neighborhood or ward
  boundary. Faction membership is derived and is not itself a model column; every
  placement claim cites the underlying F1/F2/F3/F4 or swing column.
- **Evidence** = the measured column or columns that give the plank a foothold.
- **TENSION** = a measured column that cuts against the plank in that faction.
- **EDITORIAL-OPEN-QUESTION** = the data gap that prevents a stronger claim. It is a
  question for the principal, not a proposal.

**Data conditions carried forward.** All 2026 figures are **UNOFFICIAL** until the Board
of Elections proclamation posts (S2d §6.0). BCH is the March 2024 primary; the 2026
measures are from the November 2026 general; they are different electorates, so
`swing_sur_minus_bch` is a cross-election difference, not a panel. `44004` and `44008`
are `APPROX (2025 recut)` in the swing table; `44008` has `reg_2026` 736 against
`ballots_2026` 1,220 (ratio 1.658), so its registration slot is unreliable (F1 finding 2;
S-swing §5). ACS columns ending `_est` are **ESTIMATE**; income `250001` is the ACS
top-code; F4 `mapped_precincts` is **ESTIMATE(street-grid)**. F3 counts are
**MEASURED** point-in-polygon; 315 crime points (4.1%) are unassigned and declared.
Legacy 2019 columns are not used in this strawman.

---

## 1. Faction map (draft)

> **STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION**

### 1.1 Derivation

I grouped the 21 precincts on eleven columns: `renter_share_est`,
`median_hh_income_est`, `median_gross_rent_est`, `unit_share_50plus_est`,
`unit_share_1detached_est`, `bch_2024_yes_pct`, `m207_yes_pct`,
`ge_2024_president_harris_pct`, `crime_rate_per_1000`, `s311_rate_per_1000`, and
`bike_route_m`. After standardizing each column, Ward-linkage hierarchical clustering
produced a six-group partition. I kept k=6 because k=5 merged the single-detached
Southport/Roscoe precinct into the low-density belt and k=7 split the two lakefront
high-rise precincts; k=6 is the smallest partition that preserves both. I then checked
named landmarks against the M1 precinct polygons by point-in-polygon. Every precinct is
assigned exactly once. The labels are analytical shorthand, not official boundaries.

**Correlations used as context (descriptive Pearson r, n=21; no causal claim):**

| pair | r | columns |
|---|---:|---|
| renter share ↔ BCH Yes% | +0.82 | `renter_share_est`, `bch_2024_yes_pct` |
| median household income ↔ BCH Yes% | −0.61 | `median_hh_income_est`, `bch_2024_yes_pct` |
| median gross rent ↔ BCH Yes% | −0.71 | `median_gross_rent_est`, `bch_2024_yes_pct` |
| 1-detached unit share ↔ BCH Yes% | −0.59 | `unit_share_1detached_est`, `bch_2024_yes_pct` |
| BCH Yes% ↔ 207 Yes% | +0.65 | `bch_2024_yes_pct`, `m207_yes_pct` |
| crime rate ↔ 207 Yes% | +0.36 | `crime_rate_per_1000`, `m207_yes_pct` |
| 50+ unit share ↔ 311 rate | −0.78 | `unit_share_50plus_est`, `s311_rate_per_1000` |
| crime rate ↔ bike-route metres | +0.56 | `crime_rate_per_1000`, `bike_route_m` |
| BCH Yes% ↔ swing | −0.839 | S-swing §4 (swing is constructed from BCH; not independent) |

### 1.2 Composition, tenure, income, rent, and building stock

| faction | member precincts | `population_est` sum | renter share (pooled) | owner share (pooled) | `median_hh_income_est` range | `median_gross_rent_est` range | `unit_share_50plus_est` range | `unit_share_1detached_est` range | `unit_share_3to4_est` range |
|---|---|---:|---:|---:|---|---|---|---|---|
| A — Lakefront high-rise shore | 44003, 44004 | 5,584.2 | 45.54% | 54.46% | 82,321–87,436 | 2,048–3,501 | 0.901–0.906 | 0.013–0.023 | 0.000–0.003 |
| B — East Lakeview dense-renter core | 44001, 44007, 44008, 44012, 44015, 44017 | 16,817.7 | 78.15% | 21.85% | 74,003–113,954 | 1,700–2,260 | 0.513–0.771 | 0.000–0.024 | 0.000–0.018 |
| C — Northalsted / central renter corridor | 44005, 44006, 44014, 44018, 44020, 44021 | 14,346.1 | 75.17% | 24.83% | 96,250–135,625 | 1,606–2,348 | 0.141–0.244 | 0.014–0.047 | 0.089–0.370 |
| D — Wrigleyville entertainment-adjacent | 44013 | 3,595.3 | 71.06% | 28.94% | 121,332 | 2,211 | 0.149 | 0.017 | 0.337 |
| E — Low-density residential belt | 44009, 44010, 44011, 44016, 44019 | 15,151.5 | 56.00% | 44.00% | 117,330–181,354 | 2,071–2,304 | 0.007–0.148 | 0.050–0.169 | 0.261–0.456 |
| F — Southport/Roscoe detached-home enclave | 44002 | 1,996.7 | 45.07% | 54.93% | 250,001 | 2,342 | 0.016 | 0.261 | 0.322 |

Renter and owner shares are derived from `renter_households_est`, `owner_households_est`,
and `households_est`. The 250,001 income is the ACS top-code, not a measured point.

### 1.3 Electoral profile

| faction | `bch_2024_yes_pct` pooled (range) | `m203_yes_pct` pooled | `m207_yes_pct` pooled | `m204_yes_pct` pooled | `m208_yes_pct` pooled | `swing_sur_minus_bch` range |
|---|---|---|---|---|---|---|
| A | 41.23 (38.26–44.94) | 72.23 | 74.58 | 73.79 | 78.09 | +25.74 to +39.05 |
| B | 57.98 (51.32–64.69) | 77.59 | 78.75 | 66.14 | 80.72 | +7.97 to +27.08 |
| C | 55.62 (50.85–62.03) | 79.68 | 81.26 | 59.09 | 83.87 | +20.68 to +30.48 |
| D | 57.37 | 82.75 | 82.84 | 59.13 | 83.60 | +25.47 |
| E | 45.35 (40.96–49.25) | 70.91 | 73.34 | 64.32 | 77.44 | +25.71 to +33.47 |
| F | 34.83 | 67.34 | 69.80 | 66.26 | 76.92 | +34.97 |

`m203` = Cook County Millionaire Amendment advisory; `m204` = restart gunshot detection;
`m207` = Millionaires Surcharge for schools; `m208` = vacant-property charge for schools.
All 2026 columns are **UNOFFICIAL**. `44004` and `44008` are `APPROX (2025 recut)`.

### 1.4 Signals and turnout

| faction | `crime_rate_per_1000` range | `s311_rate_per_1000` range | `permit_rate_per_1000` range | `bike_route_m` sum | 2026 turnout (`ballots_2026`/`reg_2026`) |
|---|---|---|---|---:|---|
| A | 38.9–42.0 | 164.4–200.1 | 8.2–14.1 | 0.0 | 74.82% (2,134/2,852) |
| B | 33.5–83.6 | 209.6–564.0 | 13.2–25.0 | 816.9 | 84.11% raw (7,441/8,847); 76.70% excluding 44008 (6,221/8,111) |
| C | 117.9–447.0 | 524.6–947.4 | 11.1–30.5 | 3,561.7 | 77.73% (6,321/8,132) |
| D | 299.3 | 480.9 | 49.8 | 141.8 | 74.79% (1,228/1,642) |
| E | 56.7–209.2 | 504.4–657.8 | 22.0–34.2 | 1,924.3 | 66.52% (6,098/9,167) |
| F | 62.6 | 706.7 | 26.5 | 448.3 | 72.59% (874/1,204) |

Rates use the F2 `population_est` denominator; bike-route metres are M2-clipped. The B
raw turnout is inflated by the 44008 registration slot; the 76.70% figure excludes that
precinct and is the comparable figure.

### 1.5 Defining issue profiles

**A — Lakefront high-rise shore (44003, 44004).** Belmont Harbor is 9 m from the 44003
polygon and Diversey Harbor 366 m from 44004. `unit_share_50plus_est` is 0.901–0.906, the
highest pair in the ward, with pooled renter share 45.54% and owner share 54.46%.
`median_gross_rent_est` reaches 3,501 in 44004, the ward maximum. The faction has the
lowest `crime_rate_per_1000` (38.9–42.0) and the lowest `s311_rate_per_1000`
(164.4–200.1), and `bike_route_m` is 0.0 in both precincts. BCH Yes is 41.23% pooled
(38.26–44.94); the 2026 tax measures (`m203`, `m207`, `m208`) run 72.23–78.09%. F4 coverage: SELVN maps 44003;44004;
LVCC maps all 21; Lakeview East Chamber maps 19 precincts including both. The profile is
high-rise, mixed-tenure, low-service-load lakefront; the 2024 property-transfer mechanism
is the low reading against its 2026 tax-measure support.

**B — East Lakeview dense-renter core (44001, 44007, 44008, 44012, 44015, 44017).** This
is the largest faction by `population_est` (16,817.7) and by households. Pooled renter
share is 78.15% and owner share 21.85%; `median_hh_income_est` is 74,003–113,954 and
`median_gross_rent_est` 1,700–2,260. `unit_share_50plus_est` is 0.513–0.771 and
`unit_share_1detached_est` 0.000–0.024. Broadway/Roscoe is inside 44015. BCH Yes is
57.98% pooled (51.32–64.69), the highest of the six factions; the 2026 tax measures (`m203`, `m207`, `m208`) run
77.59–80.72%. Crime is low (33.5–83.6) and 311 is moderate (209.6–564.0).
`bike_route_m` totals 816.9, concentrated in 44015 (773.3). 44008 is APPROX (2025 recut)
and its `reg_2026` 736 is below `ballots_2026` 1,220. F4 coverage: ELVN maps
44001;44012;44015; SELVN maps 44007;44008;44017; LVCC maps all 21. The profile is a
high-rise renter base with the strongest 2024 progressive-tax baseline.

**C — Northalsted / central renter corridor (44005, 44006, 44014, 44018, 44020, 44021).**
44005 contains the Halsted/Briar Boystown legacy core; 44021 contains Halsted/Belmont,
Broadway/Belmont, and Nettelhorst School; 44018 contains Halsted/Wellington,
Broadway/Wellington, and Advocate Illinois Masonic. Pooled renter share is 75.17% and
owner share 24.83%; `median_hh_income_est` is 96,250–135,625 and `median_gross_rent_est`
1,606–2,348. The building stock is low-rise renter: `unit_share_3to4_est` 0.089–0.370,
`unit_share_5to9_est` 0.166–0.287, and `unit_share_50plus_est` only 0.141–0.244. BCH Yes
is 55.62% (50.85–62.03); the 2026 tax measures (`m203`, `m207`, `m208`) run 79.68–83.87%. The faction carries the
ward's highest `crime_rate_per_1000` (117.9–447.0), highest `s311_rate_per_1000`
(524.6–947.4), and largest `bike_route_m` total (3,561.7). 2026 turnout is 77.73%. F4
coverage: ELVN maps 44005;44020;44021; SELVN maps 44006;44018; CLVN maps 44014; LVCC,
SSAC, P&Z, and the 19th Police District Council map all 21. The profile is a low-rise
renter/LGBT/entertainment-service corridor with the highest measured service load and the
lowest pooled support for the gunshot-detection measure (`m204_yes_pct` 59.09).

**D — Wrigleyville entertainment-adjacent (44013).** This single precinct contains
Wrigley Field; Center on Halsted is 42 m from the polygon; Clark/Addison and
Sheffield/Addison are inside. Pooled renter share is 71.06% and owner share 28.94%;
`median_hh_income_est` is 121,332 and `median_gross_rent_est` 2,211.
`unit_share_1detached_est` is 0.017, `unit_share_3to4_est` 0.337, and
`unit_share_50plus_est` 0.149. BCH Yes is 57.37%; the 2026 tax measures (`m203`, `m207`, `m208`) run 82.75–83.60%. It
has the highest `permit_rate_per_1000` (49.8), `crime_rate_per_1000` 299.3,
`s311_rate_per_1000` 480.9, and `bike_route_m` 141.8. 2026 turnout is 74.79%. F4
coverage: ELVN maps 44013; LVCC and the ward-wide bodies map all 21;
**Lakeview Urbanists (DISCLOSED ASSET)** publishes only a ward list and its
`mapped_precincts` is blank. The
profile is entertainment-adjacent, high-permit, low-rise renter. Wrigleyville and the
northern Northalsted corridor overlap in this one polygon, so the label is analytical, not
a boundary claim.

**E — Low-density residential belt (44009, 44010, 44011, 44016, 44019).** 44010 contains
Clark/Belmont and Clark/Roscoe; 44011 contains Racine/Addison; 44016 contains
Southport/Addison; 44009 is at Clark/Wellington; 44019 is nearest Lake View High School
and Irving Park/Clark. Pooled renter share is 56.00% and owner share 44.00%;
`median_hh_income_est` is 117,330–181,354 and `median_gross_rent_est` 2,071–2,304. The
stock is low-density: `unit_share_1detached_est` 0.050–0.169, `unit_share_3to4_est`
0.261–0.456, and `unit_share_50plus_est` only 0.007–0.148. BCH Yes is 45.35%
(40.96–49.25), with all five precincts below 50; the 2026 tax measures (`m203`, `m207`, `m208`) run 70.91–77.44%, the
lowest pooled `m203`/`m207` after F. 2026 turnout is 66.52%, the lowest of the six
factions. F4 coverage intersecting E: SNA maps 44011;44016;44019; WLVN maps 44016;
CLVN maps 44009; ELVN includes 44010;44011;44019; LVCC maps all 21. Only 44010 is
owner-majority (`owner_households_est` 746.804 of `households_est` 1,336.291 = 55.9%);
the "homeowner-majority enclave" label is verified for one precinct, not the faction. The
profile is a low-density, high-income residential belt that is the physical incidence of
four-flat/courtyard legalization and the second-lowest pooled `bch_2024_yes_pct` after F.

**F — Southport/Roscoe detached-home enclave (44002).** The centroid is near
Roscoe/Southport, and Roscoe/Southport is inside the polygon. The precinct has the ward's
highest `unit_share_1detached_est` (0.261), highest `median_hh_income_est` (250,001; ACS
top-code), and owner share 54.93%; pooled renter share is 45.07%,
`median_gross_rent_est` 2,342, and `unit_share_50plus_est` 0.016. BCH Yes is 34.83%,
`m203_yes_pct` 67.34, and `m207_yes_pct` 69.80, all ward lows; the swing is +34.97, the
largest non-recut swing. `crime_rate_per_1000` is 62.6, `s311_rate_per_1000` 706.7,
`permit_rate_per_1000` 26.5, and `bike_route_m` 448.3. 2026 turnout is 72.59%. F4
coverage: WLVN maps 44002; LVCC maps all 21; Lakeview Roscoe Village Chamber maps 44002
(and 44016 in E). The profile is a detached-home, high-income enclave with the ward's lowest
`bch_2024_yes_pct`, `m203_yes_pct`, and `m207_yes_pct` values and the largest measured swing to the
income-surcharge mechanism.

---

## 2. Plank 1 — Affordable Housing / Upzoning

> **STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION**

### 2.1 Program of record (verbatim, intake §Affordable Housing)

- Proactively upzone Lakeview, such as expanding the Broadway upzoning into the 44th
  Ward, to allow more homes and businesses throughout the neighborhood
- Legalize four-flats, courtyard buildings, and other housing options city-wide to enable
  gentle density everywhere
- Remove aldermanic prerogative from the city's planning process, ensuring consistent
  standards for housing development citywide
- Increase funding and streamline the approval process for affordable housing
- Establish strong renter protections and expand legal assistance for tenants facing
  eviction

### 2.2 Plank–faction matrix

| faction | Evidence (model column = value) | TENSION (model column = value) | EDITORIAL-OPEN-QUESTION |
|---|---|---|---|
| A | `renter_share_est` 0.376 (44003) and 0.526 (44004); `median_gross_rent_est` 2,048–3,501; `population_est` 5,584.2. A renter and high-rent base exists. | `bch_2024_yes_pct` pooled 41.23 (38.26–44.94), the 2024 transfer-tax measure whose text allocates revenue to homelessness/affordable housing (S2d §6.3); `owner_households_est` pooled 54.46%; `unit_share_2units_est` 0.000–0.002, so four-flat legalization has almost no existing stock here. | No F1/F2 column measures support for upzoning, four-flats, or rent burden; the retrieved ACS core layer has median rent, not rent burden. |
| B | `renter_share_est` pooled 78.15 (0.717–0.881); `population_est` 16,817.7; `median_gross_rent_est` 1,700–2,260; `bch_2024_yes_pct` pooled 57.98 (51.32–64.69), the highest pooled BCH of the six factions. | `unit_share_2units_est` 0.000–0.015 and `unit_share_3to4_est` 0.000–0.018: the four-flat/courtyard instrument has little existing stock; `unit_share_50plus_est` 0.513–0.771 means most units are in 50+ buildings. 44008 is `APPROX (2025 recut)` and its `reg_2026` 736 is below `ballots_2026` 1,220. | No column measures upzoning support or rent burden; the 44008 recut limits 2024/2026 comparison. |
| C | `renter_share_est` pooled 75.17 (0.695–0.835); `unit_share_3to4_est` 0.089–0.370; `unit_share_5to9_est` 0.166–0.287; `unit_share_2units_est` 0.005–0.050; `median_gross_rent_est` 1,606–2,348. This is the low-rise renter corridor where four-flat/courtyard legalization has existing stock. | `bch_2024_yes_pct` 50.85–62.03, with four of six below 55 (44006 50.85, 44014 53.62, 44018 53.35, 44020 51.09); pooled 55.62. The property-transfer funding mechanism is not uniformly supported. | No column measures support for four-flats or courtyard buildings; F4 `mapped_precincts` gives CLVN 44009;44014 and ELVN 44001;44005;44010;44011;44012;44013;44015;44019;44020;44021, but no column measures zoning positions. |
| D | `permit_rate_per_1000` 49.79, the ward maximum; `unit_share_3to4_est` 0.337; `renter_share_est` 0.711; `median_hh_income_est` 121,332; `population_est` 3,595.3. Active redevelopment and low-rise stock. | `bch_2024_yes_pct` 57.37, above 55 but below the adjacent 44005 62.03 and 44021 59.13; `crime_rate_per_1000` 299.28; `s311_rate_per_1000` 480.90; `unit_share_1detached_est` 0.017, so there is little detached stock and the precinct is already 71.06% renter. | Single precinct; Wrigley Field event load is not in any column; no column measures upzoning support. |
| E | `unit_share_1detached_est` 0.050–0.169; `unit_share_2units_est` 0.054–0.148; `unit_share_3to4_est` 0.261–0.456; `median_hh_income_est` 117,330–181,354; pooled `renter_share_est` 56.00. This is the building stock the instrument applies to. | `bch_2024_yes_pct` 40.96–49.25, with all five below 50; pooled 45.35; `owner_households_est` pooled 44.00%; only 44010 is owner-majority (55.9%). The manifest's own BCH < 55 threshold applies to all five precincts. | Tenure is not homeowner-majority in four of five; no column on lot size, historic district, or zoning; the "homeowner enclave" label is verified only for 44010. |
| F | `unit_share_1detached_est` 0.261, the ward maximum; `median_hh_income_est` 250,001 (ACS top-code); `owner_households_est` 54.93% pooled; `unit_share_3to4_est` 0.322; `population_est` 1,996.7. Detached-home stock is the clearest physical incidence. | `bch_2024_yes_pct` 34.83, the ward minimum; `m203_yes_pct` 67.34 and `m207_yes_pct` 69.80, both ward minima; `swing_sur_minus_bch` +34.97, the largest non-recut swing. The measured funding signal is the weakest in the ward. | Single precinct; ACS income is top-coded at 250,001; no column on lot size or landmark status. |

### 2.3 Section note

The matrix separates two questions that the data can answer separately: whether the
plank's *building-type* instrument has a physical incidence, and whether its *funding*
mechanism has measured support. The physical incidence is clearest in C, E, and F
(`unit_share_3to4_est` 0.089–0.456 and `unit_share_1detached_est` 0.050–0.261); the 2024
funding signal is weakest in E and F (`bch_2024_yes_pct` 40.96–49.25 and 34.83). A and B
have the renter base but little four-flat stock. No column in F1–F4 measures support for
upzoning, and the retrieved ACS core layer has no rent-burden table. Those are the
principal's editing questions.

---

## 3. Plank 2 — Safe Streets

> **STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION**

### 3.1 Program of record (verbatim, intake §Safe Streets)

- Redesign streets with common sense, low-cost infrastructure that will make our streets
  safer for those walking, biking, taking transit, and driving.
- Add bus shelters, benches, and solar lighting to all major bus stops in the ward
- Expand open streets programs like Dine Out on Broadway to other commercial corridors and
  make them more frequent
- Introduce an ordinance to tax vehicles by weight and dedicate those funds to improving
  transit and safe streets infrastructure

### 3.2 Plank–faction matrix

| faction | Evidence (model column = value) | TENSION (model column = value) | EDITORIAL-OPEN-QUESTION |
|---|---|---|---|
| A | `bike_route_m` 0.0 in both precincts; `s311_rate_per_1000` 164.4–200.1, the ward minimum; `crime_rate_per_1000` 38.9–42.0, the ward minimum; `population_est` 5,584.2. Low measured street-service load. | `bike_route_m` 0.0 gives the infrastructure column no foothold; `bch_2024_yes_pct` pooled 41.23, and the vehicle-weight element is a tax instrument. | No crash or injury column; no bus-stop layer; S5 declares that speed humps, traffic circles, and bump-outs have no location layer and that bike-lane class (protected vs painted) is absent. |
| B | `bike_route_m` 816.9 m total (44015 773.3; 44012 43.6); `s311_rate_per_1000` 209.6–564.0; `renter_share_est` 78.15; `crime_rate_per_1000` 33.5–83.6. Measured bike infrastructure and a renter base. | `bike_route_m` 0.0 in four of six precincts (44001, 44007, 44008, 44017); `bch_2024_yes_pct` 57.98. The measured network is absent in most of the faction. | No crash or injury column; no bus-stop layer; 44008 is `APPROX (2025 recut)`; ACS B08201 vehicles are a declared gap (S4 census). |
| C | `bike_route_m` 3,561.7 m total, the ward maximum (44021 1,468.3; 44018 1,194.3; 44005 407.0); `s311_rate_per_1000` 524.6–947.4, the ward maximum; `crime_rate_per_1000` 117.9–447.0, the ward maximum. Infrastructure plus service and crash-proxy load. | `crime_rate_per_1000` 447.02 and `s311_rate_per_1000` 824.42 in 44021 coexist with `bike_route_m` 1,468.3; high 311 load may reflect street or sanitation conditions, not support for redesign. `bch_2024_yes_pct` 55.62, with four of six below 55. No vehicle-ownership column for the weight-tax element. | No crash or injury column; no bus-stop layer; no vehicle-ownership column; S5 gaps apply. |
| D | `crime_rate_per_1000` 299.28; `permit_rate_per_1000` 49.79, the ward maximum; `bike_route_m` 141.8; `s311_rate_per_1000` 480.9; `population_est` 3,595.3. Event and construction street load. | `bike_route_m` 141.8 is modest against 44021 1,468.3 and 44018 1,194.3; `permit_rate_per_1000` 49.79 indicates construction and curb conflict; `bch_2024_yes_pct` 57.37. No crash column. | Event-day pedestrian and vehicle volumes are not in F1–F4; single precinct; no crash or bus-stop column. |
| E | `bike_route_m` 1,924.3 m total (44019 912.2; 44016 564.9; 44011 447.2; 44009 and 44010 0.0); `s311_rate_per_1000` 504.4–657.8; `crime_rate_per_1000` 56.7–209.2; `unit_share_1detached_est` 0.050–0.169. Measured bike mileage on the western and northern corridors. | `bch_2024_yes_pct` 45.35 pooled (40.96–49.25); 44011 has `crime_rate_per_1000` 209.17 and the lowest BCH 40.96; 44009 and 44010 have `bike_route_m` 0.0. Tax-funded redesign is weakest where the corridor mileage is absent. | No crash or injury column; no bus-stop layer; no vehicle-ownership column; S5 gaps apply. |
| F | `bike_route_m` 448.32; `s311_rate_per_1000` 706.67; `crime_rate_per_1000` 62.60; `median_hh_income_est` 250,001; `unit_share_1detached_est` 0.261. The Southport corridor has measured bike mileage and high 311. | `bch_2024_yes_pct` 34.83, the ward minimum; the vehicle-weight element is a tax instrument in the most tax-averse precinct; `crime_rate_per_1000` 62.60 is low, so the safety-need signal is weak. | No crash or injury column; no vehicle-ownership column; single precinct. |

### 3.3 Section note

F3 has infrastructure (`bike_route_m`) and service load (`s311_rate_per_1000`,
`crime_rate_per_1000`), but no crash, injury, bus-stop, or vehicle-ownership column. The
campaign text's own safety rationale cites crash data (intake §Safe Streets); that data
is not in the Stage 7 fold. The matrix therefore places the plank on infrastructure and
service-load proxies only. S5's declared gaps (no speed hump/traffic circle/bump-out
location layer; no protected-vs-painted bike-lane class) bound the claim. The
vehicle-weight element has no measured vehicle-ownership denominator because ACS B08201
is a declared gap (S4 census).

---

## 4. Plank 3 — People-Powered Government

> **STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION**

### 4.1 Program of record (verbatim, intake §People-Powered Government)

- Implement participatory budgeting to allow residents to decide how to spend discretionary
  funds in the ward
- Open up the ward office to monthly ward nights throughout Lakeview to listen to
  constituents needs and concerns
- Support efforts to introduce Rank-Choice Voting, ensuring more representative election
  results

### 4.2 Plank–faction matrix

| faction | Evidence (model column = value) | TENSION (model column = value) | EDITORIAL-OPEN-QUESTION |
|---|---|---|---|
| A | `ballots_2026` 2,134 ÷ `reg_2026` 2,852 = 74.82% turnout; `s311_rate_per_1000` 164.4–200.1, the ward minimum. The only measured civic-engagement and service-load columns are moderate turnout and low service load. | 74.82% turnout is below B's 76.70% (excluding 44008) and C's 77.73%; `bch_2024_yes_pct` 41.23. Low service load and below-average participation are a weak measured base for participatory budgeting. | No column measures support for participatory budgeting, ward nights, or Rank-Choice Voting; S6 records no ward-run participatory-budgeting structure (GAP); F4 maps the ward-wide bodies to all 21 precincts. |
| B | `ballots_2026` 7,441 ÷ `reg_2026` 8,847 = 84.11% raw (76.70% excluding 44008; 6,221 ÷ 8,111); `s311_rate_per_1000` 209.6–564.0. F4 `mapped_precincts` puts ELVN on 44001;44012;44015 and SELVN on 44007;44008;44017. | The raw 84.11% is inflated by 44008's `reg_2026` 736 against `ballots_2026` 1,220; the comparable 76.70% is below C's 77.73%. `bch_2024_yes_pct` 57.98. No participatory-budgeting column. | No column measures participatory-budgeting or Rank-Choice Voting support; F4 mapping is ESTIMATE(street-grid); no member rosters. |
| C | `s311_rate_per_1000` 524.6–947.4, the ward maximum; `ballots_2026` 6,321 ÷ `reg_2026` 8,132 = 77.73%. F4 `mapped_precincts` puts ELVN on 44005;44020;44021, SELVN on 44006;44018, CLVN on 44014, and the 19th Police District Council on all 21. Dense civic and service infrastructure. | `crime_rate_per_1000` 447.02 and `s311_rate_per_1000` 824.42 in 44021: high service load may indicate service failure rather than civic capacity. `bch_2024_yes_pct` 55.62. No participatory-budgeting column. | No column measures participatory-budgeting or Rank-Choice Voting support; no meeting-attendance or membership data; F4 mapping is ESTIMATE(street-grid). |
| D | `ballots_2026` 1,228 ÷ `reg_2026` 1,642 = 74.79%; `s311_rate_per_1000` 480.9. F4 `mapped_precincts` puts ELVN on 44013. **Lakeview Urbanists (DISCLOSED ASSET)** has `mapped_precincts` blank (ward-list-only; S6 §3.1). | 74.79% turnout; single precinct; `bch_2024_yes_pct` 57.37. No participatory-budgeting column. | No column measures participatory-budgeting or Rank-Choice Voting support; **Lakeview Urbanists (DISCLOSED ASSET)** publishes no street-line boundary, so its capacity cannot be mapped to this precinct. |
| E | `ballots_2026` 6,098 ÷ `reg_2026` 9,167 = 66.52%, the ward minimum; `s311_rate_per_1000` 504.4–657.8. F4 `mapped_precincts` intersecting E puts SNA on 44011;44016;44019, WLVN on 44016, CLVN on 44009, and ELVN on 44010;44011;44019. | 66.52% turnout is the lowest of the six factions; `bch_2024_yes_pct` 45.35; only 44010 is owner-majority. Low measured participation is a weak base for participatory budgeting. | No column measures participatory-budgeting or Rank-Choice Voting support; no membership or attendance data; F4 mapping is ESTIMATE(street-grid). |
| F | `ballots_2026` 874 ÷ `reg_2026` 1,204 = 72.59%; `s311_rate_per_1000` 706.67. F4 `mapped_precincts` intersecting F puts WLVN on 44002 and Lakeview Roscoe Village Chamber on 44002 (44016 is in E); LVCC maps all 21. | `bch_2024_yes_pct` 34.83, the ward minimum; 72.59% turnout; single precinct. High 311 load coexists with the lowest tax support. | No column measures participatory-budgeting or Rank-Choice Voting support; single precinct; no membership data. |

### 4.3 Section note

The Stage 7 fold contains no direct column for this plank's instruments. F1–F4 contain no column that
measures support for participatory budgeting, ward nights, or Rank-Choice Voting. The
only measured civic-engagement columns are turnout (`ballots_2026`, `reg_2026`) and
service-request volume (`s311_rate_per_1000`); F4's `mapped_precincts` shows which civic
bodies have an estimated precinct footprint. The matrix reports those proxies and marks
the rest open. S6 also records that no ward-run participatory-budgeting structure was
found (GAP), so there is no administrative baseline column either.

---

## 5. Plank 4 — Public Safety via Non-Police Investment

> **STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION**

### 5.1 Program of record (verbatim, intake §Public Safety)

- Increase funding for free public mental healthcare and the Crisis Assistance Response
  and Engagement (CARE) program
- Expand youth employment and mentorship opportunities that are proven to reduce crime
- Advocate for the Parking Alternative Response Team (PART) ordinance to reassign parking
  enforcement to the Department of Finance, creating a model for other alternative
  first-response programs

### 5.2 Plank–faction matrix

| faction | Evidence (model column = value) | TENSION (model column = value) | EDITORIAL-OPEN-QUESTION |
|---|---|---|---|
| A | `crime_rate_per_1000` 38.9–42.0 and `s311_rate_per_1000` 164.4–200.1, both ward minima; `population_est` 5,584.2. The measured public-safety load is the lowest in the ward. | `m204_yes_pct` 73.79, the ward maximum, is a counter-signal to a non-police framing; `bch_2024_yes_pct` 41.23 cuts against tax-funded expansion; the low crime and 311 load give the weakest need signal. | No column measures mental-health, youth-employment, CARE, or PART demand or capacity. |
| B | `s311_rate_per_1000` 209.6–564.0; `renter_share_est` 78.15; `population_est` 16,817.7. A large renter base with moderate service load. | `crime_rate_per_1000` 33.5–83.6 is low, so the public-safety need signal is weak; `m204_yes_pct` 66.14 is above C and D (59.09 and 59.13); 44008 is `APPROX (2025 recut)`. No police-response-time column. | No column measures mental-health, youth-employment, CARE, or PART demand or capacity. |
| C | `crime_rate_per_1000` 117.9–447.0, the ward maximum; `s311_rate_per_1000` 524.6–947.4, the ward maximum; `m204_yes_pct` 59.09, the ward minimum; F4 `mapped_precincts` puts the 19th Police District Council on all 21. Highest measured need and lowest support for the police-tech counter-measure. | 44021 has `crime_rate_per_1000` 447.02 and `s311_rate_per_1000` 824.42; 44011 in E has 209.17 with `bch_2024_yes_pct` 40.96, so high crime does not uniformly travel with tax support; within C, 44006 has `bch_2024_yes_pct` 50.85. No CARE or youth column. | No column measures mental-health, youth-employment, CARE, or PART demand or capacity; the 19th Police District Council mapping is ward-wide, not precinct-specific. |
| D | `crime_rate_per_1000` 299.28; `s311_rate_per_1000` 480.9; `m204_yes_pct` 59.13, near the ward minimum; `permit_rate_per_1000` 49.79, the ward maximum. Entertainment-adjacent need and low police-tech support. | `crime_rate_per_1000` 299.28 but `bch_2024_yes_pct` 57.37 and `m204_yes_pct` 59.13; single precinct. `permit_rate_per_1000` 49.79 suggests construction and nightlife load, not necessarily non-police response demand. | No column measures mental-health, youth-employment, CARE, or PART demand or capacity; event-day crime is not separable. |
| E | `crime_rate_per_1000` 56.7–209.2; 44011 is 209.17; `s311_rate_per_1000` 504.4–657.8. Mixed measured need. | The one high-crime precinct, 44011 (`crime_rate_per_1000` 209.17), is the most tax-averse (`bch_2024_yes_pct` 40.96); the other four are 56.7–124.6. Tax-funded non-police investment has its weakest support where the need is highest in this faction; `m204_yes_pct` 64.32 also sits above the C and D low-support readings (59.09 and 59.13). | No column measures mental-health, youth-employment, CARE, or PART demand or capacity. |
| F | `crime_rate_per_1000` 62.60 and `s311_rate_per_1000` 706.67; `population_est` 1,996.7. Measured service-request load. | `bch_2024_yes_pct` 34.83 is the ward minimum; `m204_yes_pct` 66.26 is above C and D; `crime_rate_per_1000` 62.60 weakens the safety-need signal. Single precinct. | No column measures mental-health, youth-employment, CARE, or PART demand or capacity. |

### 5.3 Section note

The strongest measured need signal in F1/F3 is the crime rate, and the strongest measured
counter-signal to a non-police framing is `m204_yes_pct` (restart gunshot detection). The
two do not align simply: A has the lowest crime and the highest `m204` support (73.79),
while C and D have the highest crime and the lowest `m204` support (59.09 and 59.13). The
plank's actual instruments — mental health, youth employment, CARE, PART — have no column
in the Stage 7 fold. The matrix therefore cannot place them on service demand; it can
only place the framing against crime load and the police-tech counter-measure. That is
the principal's editing gap.

---

## 6. Plank 5 — Anti-Corporate / Public Financing

> **STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION**

### 6.1 Program of record (verbatim, intake §Stand Up to Corporate Interests)

- Reject all corporate donations
- Advocate for local progressive taxes to fund government services, relieving everyday
  Chicagoans of unfair tax burdens
- Establish public financing for Chicago elections through a program that matches and
  multiplies small contributions to give everyday people more power in the democratic
  process

### 6.2 Plank–faction matrix

| faction | Evidence (model column = value) | TENSION (model column = value) | EDITORIAL-OPEN-QUESTION |
|---|---|---|---|
| A | `bch_2024_yes_pct` pooled 41.23 (38.26–44.94); `m207_yes_pct` 74.58; `m203_yes_pct` 72.23; `swing_sur_minus_bch` +25.74 to +39.05 (44004 is the maximum; `APPROX` recut); `median_hh_income_est` 82,321–87,436. The mechanism split is largest here. | BCH 41.23 (property transfer) against `m207_yes_pct` 74.58 (income surcharge): the same faction rejects the property-transfer mechanism but supports the income-surcharge mechanism. `owner_households_est` pooled 54.46%. The 44004 swing is `APPROX (2025 recut)`. | No column measures corporate-donation positions or public-financing support; BCH and m207 are different elections and electorates; 2026 is UNOFFICIAL. |
| B | `bch_2024_yes_pct` pooled 57.98 (51.32–64.69), the ward maximum; `m207_yes_pct` 78.75; `m203_yes_pct` 77.59; `swing_sur_minus_bch` +7.97 to +27.08; `renter_share_est` 78.15. The highest baseline progressive-tax support. | The faction with the highest BCH support has the smallest swings (44008 +7.97, `APPROX`; 44007 +18.34; 44001 +19.36); `bch_2024_yes_pct` 57.98 is already high. No corporate or public-financing column. | No column measures corporate-donation positions or public-financing support; 44008 is `APPROX (2025 recut)`; 2026 is UNOFFICIAL. |
| C | `bch_2024_yes_pct` 55.62 (50.85–62.03); `m207_yes_pct` 81.26, the ward maximum; `m203_yes_pct` 79.68; `swing_sur_minus_bch` +20.68 to +30.48 (44020 +30.48; 44006 +29.58); `renter_share_est` 75.17. Strong 2026 progressive-tax support. | BCH 55.62 is modest and four of six precincts are below 55; 44021 has `crime_rate_per_1000` 447.02 with `bch_2024_yes_pct` 59.13. No corporate or public-financing column. | No column measures corporate-donation positions or public-financing support; 2026 is UNOFFICIAL. |
| D | `bch_2024_yes_pct` 57.37; `m207_yes_pct` 82.84; `m203_yes_pct` 82.75; `swing_sur_minus_bch` +25.47; `median_hh_income_est` 121,332. Strong 2026 support. | Single precinct; BCH 57.37 is modest; `permit_rate_per_1000` 49.79 indicates development intensity but not tax support. No corporate or public-financing column. | Single precinct; no column measures corporate-donation positions or public-financing support; 2026 is UNOFFICIAL. |
| E | `bch_2024_yes_pct` 45.35 (40.96–49.25); `m207_yes_pct` 73.34, the ward minimum; `m203_yes_pct` 70.91, the ward minimum; `swing_sur_minus_bch` +25.71 to +33.47; `median_hh_income_est` 117,330–181,354. The lowest 2026 support; still a majority Yes. | `bch_2024_yes_pct` 40.96–49.25, all below 50; `m207_yes_pct` 73.34 is the lowest pooled; `owner_households_est` pooled 44.00%. The anti-corporate tax placement is weakest here on the measured baseline, though the 2026 measures still pass. | No column measures corporate-donation positions or public-financing support; 2026 is UNOFFICIAL. |
| F | `bch_2024_yes_pct` 34.83, the ward minimum; `m207_yes_pct` 69.80, the ward minimum; `m203_yes_pct` 67.34, the ward minimum; `swing_sur_minus_bch` +34.97, the largest non-recut swing; `median_hh_income_est` 250,001. The starkest mechanism split. | The lowest baseline support and the largest swing; `owner_households_est` 54.93%; `unit_share_1detached_est` 0.261. The property-transfer mechanism is weakest here, and the income-surcharge swing is largest. No corporate or public-financing column. | Single precinct; ACS income is top-coded; no column measures corporate-donation positions or public-financing support; 2026 is UNOFFICIAL. |

### 6.3 Section note

The largest measured divergence in the fold is between the 2024 property-transfer measure
and the 2026 income-surcharge measures, and the divergence is largest where the 2024 base
is lowest. Ward-wide, BCH Yes is 51.30% and the 2026
surcharge is 77.56%, a +26.26-point difference (S-swing §3). The precinct-level
correlation between BCH Yes and the swing is −0.839 (S-swing §4), and the pattern is
visible in A (+39.05 in 44004), E (+33.47 in 44011), and F (+34.97 in 44002). The matrix
does not convert that into a message. It records that the *mechanism* is measured while
corporate-donation and public-financing support are not.

---

## 7. Naming and register notes (facts only)

> **STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION**

**Lake View vs Lakeview.** The City of Chicago community area is named **Lake View**.
The campaign site uses **Lakeview** throughout (intake). F4 preserves both forms in
organization names: "Lake View Citizens' Council", "Lake View High School", "Lake View
Presbyterian Church", "Central Lake View Neighbors", "East Lake View Neighbors", "South
East Lake View Neighbors", "South Lakeview Neighbors", "West Lakeview Neighbors",
"Lakeview East Chamber of Commerce", "Lakeview Roscoe Village Chamber of Commerce", and
**Lakeview Urbanists (DISCLOSED ASSET)**. This strawman uses "Lakeview" for the
neighborhood and preserves organization names as published. It does not treat either
form as a position.

**Northalsted vs Boystown.** F4/S6 records the current business alliance as **Northalsted
Business Alliance**. S6 §2.1 records that "Boystown"/"Boys Town" is the historical
colloquial name and that the district was designated Chicago's gay neighborhood in 1997.
This strawman uses "Northalsted" for the corridor and "Boystown legacy core" only for the
S6-quoted landmark in 44005. The double name is a naming fact, not a placement claim.

**Wrigleyville.** "Wrigleyville" is a neighborhood name around Wrigley Field, not a
Chicago community area. 44013 contains Wrigley Field by point-in-polygon. The label
"Wrigleyville entertainment-adjacent" is analytical and refers to that single polygon,
not to an official boundary.

**Lakeview East.** F4 records the Lakeview East Chamber boundary as "from Diversey
Parkway, North to Irving Park Road. From The Lake, West to Racine Ave." and maps 19
precincts. The chamber name is a service-area name; it is not the community-area name.

**Southport Corridor.** F4 records the Southport Neighbors Association boundary as
"Addison Street north to Irving Park Road and Clark Street west to Ashland Avenue" and
maps 44011;44016;44019. "Southport Corridor" is a commercial-corridor usage, not an
official community area.

**Central Lake View.** F4 records the CLVN boundary as "the north side of Diversey to the
south side Belmont and the east side of Racine to the west side of Halsted" and maps
44009;44014. S6 §2.3 records that no separate "Central Lake View Chamber" exists.

---

## 8. Declared data conditions and limitations

> **STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION**

1. **2026 is UNOFFICIAL.** `m203`–`m208` are from the November 2026 general and remain
   unofficial until the Board of Elections proclamation posts (S2d §6.0).
2. **BCH and the 2026 measures are different elections.** BCH is the March 2024 primary;
   `swing_sur_minus_bch` is a cross-election difference, not a panel or an individual-level
   change.
3. **Recut precincts.** 44004 and 44008 changed geometry between M1 and M2; their 2023/24
   columns are M1-measured and their 2026 columns M2-measured. Both are `APPROX (2025
   recut)` in the swing table. 44008's `reg_2026` 736 is below `ballots_2026` 1,220, so
   its registration slot is unreliable; the B turnout is reported both raw and excluding
   44008.
4. **ACS is ESTIMATE.** All `_est` columns are area-overlap apportionments; medians are
   area-weighted medians of block-group medians, not true precinct medians; the 250,001
   income is a top-code. The ACS BG area covers 99.434% of the M4 ward area.
5. **F4 mapping is ESTIMATE(street-grid).** `mapped_precincts` is a centroid-in-polygon
   approximation from street-line descriptions; edges near a street line can be off by
   one precinct. Corridor-only, ward-list-only, citywide, and GAP records are unmapped.
   **Lakeview Urbanists (DISCLOSED ASSET)** is ward-list-only and has
   `mapped_precincts` blank.
6. **F3 counts are MEASURED with declared unmatched points.** 315 crime points (4.1%),
   20 311 points, and 2 permit points could not be assigned; rates use the F2
   `population_est` denominator. Bike routes are M2-clipped; precinct totals can differ
   from the ward clip by a small geometry residual.
7. **No crash, injury, bus-stop, vehicle-ownership, rent-burden, mental-health,
   youth-employment, CARE, PART, corporate-donation, public-financing, or
   participatory-budgeting column exists in the Stage 7 fold.** Those absences are
   reported as EDITORIAL-OPEN-QUESTIONs, not backfilled.
8. **No 2019 legacy column is used.** The legacy 2019 columns are ESTIMATE
   (crosswalk-allocated) and are not needed for the six-faction placement model.
9. **No individual-level or member-level data.** The model is precinct-aggregate only.
   F4 carries organization names and published boundaries; it contains no member rosters
   or donor data.

---

## 9. Closing note

> **STRAWMAN — FOR PRINCIPAL EDITING — NOT A RECOMMENDATION**

This strawman does not draft slogans, does not propose messaging, and does not rank the
five planks. It records, for each plank and each data-defined faction, the columns that
support a placement, the columns that cut against it, and the columns that do not exist.
The principal's edit is the next step; the census for this draft is
`deliverables/S7b-census.md`.
