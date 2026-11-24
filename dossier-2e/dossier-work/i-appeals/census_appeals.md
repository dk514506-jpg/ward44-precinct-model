# CENSUS + INTEGRITY — APPEALS ward slice (WARD44)

Charge: CHARGE-2E-APPEALS-SCOUT-v1, goal G3.
Facts only. No analysis, no joins, no characterization.
Universe: 5,137 distinct pin10 (work/universe_pin10.txt, sha256 4132a47e...5bae).

## Capture 1 — SLICE-APPEALS-BOR-7PNY (Board of Review Appeal Decision History)

- dataset: 7pny-nedm, host datacatalog.cookcountyil.gov, provenance=official
- file: work/captures/slice-appeals-bor-7pny-nedm.csv
- sha256: 6406ddea358be9b5d52d87b338e83ab1fe2eccddef949c85cff69b992e1ab7e5
- bytes: 88,007,789
- rows: 120,697 (matches pre-capture count probe 120,697 exactly)
- columns: 41 (full metadata schema; all practitioner fields in header)
- PIN scope key: `pin10` (native 10-digit column)
- distinct pin10 in capture: 4,565
- rows outside the 5,137-pin universe: 0 (subset_ok = TRUE)
- duplicate primary key (`rowid`): 0 duplicate keys, 0 extra rows

Per-year row counts (16 years, contiguous 2010-2025):
| year | rows |
|------|------|
| 2010 | 6,185 |
| 2011 | 4,567 |
| 2012 | 9,603 |
| 2013 | 7,126 |
| 2014 | 5,296 |
| 2015 | 12,422 |
| 2016 | 5,388 |
| 2017 | 4,393 |
| 2018 | 14,316 |
| 2019 | 4,675 |
| 2020 | 3,698 |
| 2021 | 11,968 |
| 2022 | 6,378 |
| 2023 | 5,698 |
| 2024 | 13,815 |
| 2025 | 5,169 |
| TOTAL | 120,697 |

Practitioner-field fill rates (rows carrying a non-empty value; census only):
| field | filled | rate |
|-------|--------|------|
| appellant | 120,697 | 100.00% |
| appellant_address | 120,697 | 100.00% |
| appellant_city | 120,697 | 100.00% |
| appellant_state | 120,697 | 100.00% |
| appellant_zip | 111,063 | 92.02% |
| attorneycode | 120,697 | 100.00% |
| attny (Attorney ID) | 120,179 | 99.57% |
| attorney_firstname | 116,597 | 96.60% |
| attorney_lastname | 116,597 | 96.60% |
| attorney_firmname | 116,594 | 96.60% |

## Capture 2 — SLICE-APPEALS-ASSESSOR-Y282 (Assessor - Appeals)

- dataset: y282-6ig3, host datacatalog.cookcountyil.gov, provenance=official
- file: work/captures/slice-appeals-assessor-y282-6ig3.csv
- sha256: a3fdfc76291af5a384cf4f6eb56829cd2a09c2c466e2d80c288d5673b81cb44c
- bytes: 14,154,023
- rows: 42,070 (matches pre-capture count probe 42,070 exactly)
- columns: 25 (full metadata schema; agent_code + agent_name in header)
- PIN scope key: `pin` (14-char zero-padded; scoped by substring(pin,1,10))
- distinct pin10 in capture: 4,137
- rows outside the 5,137-pin universe: 0 (subset_ok = TRUE)
- duplicate primary key (`row_id`): 0 duplicate keys, 0 extra rows

Per-year row counts (11 years present in the WARD SLICE):
| year | rows |
|------|------|
| 1999 | 265 |
| 2000 | 7,241 |
| 2003 | 3 |
| 2004 | 1 |
| 2020 | 1 |
| 2021 | 10,642 |
| 2022 | 3,832 |
| 2023 | 2,203 |
| 2024 | 13,055 |
| 2025 | 3,288 |
| 2026 | 1,539 |
| TOTAL | 42,070 |

YEAR-COVERAGE NOTE (A4 declaration): the county-wide y282 source has 14 distinct
years (1999,2000,2001,2002,2003,2004,2014,2020,2021,2022,2023,2024,2025,2026). The
ward slice carries 11 of those. Source years 2001, 2002, 2014 are ABSENT from the
ward slice — and this was confirmed by a live zero-count probe on the ward universe
(`year='YYYY' AND substring(pin,1,10) in (<universe chunks>)` returned 0 for each):
    2001: 0
    2002: 0
    2014: 0
(work/year_zero_verify.txt). The absence is genuine in-ward, not a capture miss.
No silent missing year.

Practitioner-field fill rates (census only):
| field | filled | rate |
|-------|--------|------|
| agent_code | 33,662 | 80.01% |
| agent_name | 33,662 | 80.01% |

## Notes on the two layers

- 7pny-nedm carries the RICH practitioner layer: appellant (5 fields, separate) +
  attorney (attorneycode, attny, attorney_firstname, attorney_lastname,
  attorney_firmname — each a SEPARATE verbatim field, never merged/parsed).
- y282-6ig3 carries the AGENT layer: agent_code + agent_name (separate verbatim
  fields). No appellant/attorney fields in this dataset.
- All practitioner values captured AS FILED. No normalization, no dedupe of names,
  no inference. Analysis (if any) is Seat D's, not this seat's.
