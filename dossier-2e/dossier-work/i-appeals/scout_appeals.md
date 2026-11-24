# SCOUT VERDICT — Assessor / Board of Review appeals-filings datasets (WARD44)

Charge: CHARGE-2E-APPEALS-SCOUT-v1
Retrieval seat. Written BEFORE any capture (gate G1).
Host: datacatalog.cookcountyil.gov (Cook County open data, Socrata).

SCHEMA RULE (applied): every practitioner-field PRESENCE verdict below is taken
from `/api/views/<id>.json` metadata (the `columns` array), NEVER from a
`$limit` sample row. Sample rows were used ONLY for format/date observations
(pin format, year string form), never for presence. This is the judge-corrected
rule (D1 blocker): Socrata omits all-null columns from sample rows, so a sample
row can falsely show a column absent.

## Baselines

- pin10 universe: 5,137 DISTINCT pin10 from tables/w44_parcels_stage8.csv
  (5,230 data rows; 93 dup rows; 49 dup pins; all pin10 len=10; all pin14 len=14).
  universe_pin10.txt sha256 = 4132a47e3b18a56e8edc6a500164adc4b977c3488741bd304ec65a63126e5bae
  stage8 sha256 = 24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3

## Candidate verdict table

Every candidate probed is listed. Practitioner checklist answered by field NAME
from metadata. "Scopable" = can the ward PIN universe be applied to this dataset.

| # | dataset id | name | host | schema source | PIN field (format) | year field (coverage) | appellant | attorney | agent | scopable |
|---|------------|------|------|---------------|--------------------|-----------------------|-----------|----------|-------|----------|
| 1 | y282-6ig3 | Assessor - Appeals | datacatalog.cookcountyil.gov (provenance=official, Cook Assessor's Office) | /api/views y282-6ig3.json (25 cols) | `pin` (text, 14-char zero-padded; pin10=first 10) | `year` (number; 1999-2026, 14 distinct years, gaps — see below) | N | N | Y: `agent_code`, `agent_name` | Y (by `pin` first-10) |
| 2 | 7pny-nedm | Board of Review Appeal Decision History | datacatalog.cookcountyil.gov (provenance=official, Cook County Board of Review) | /api/views 7pny-nedm.json (41 cols) | `pin10` (text, native 10-digit) + `pin` (14-digit) + `pin_dash` | `tax_year` (number; 2010-2025, 16 contiguous years) | Y: `appellant`, `appellant_address`, `appellant_city`, `appellant_state`, `appellant_zip` | Y: `attorneycode`, `attny` (Attorney ID), `attorney_firstname`, `attorney_lastname`, `attorney_firmname` | N | Y (native `pin10`) |
| 3 | pfs5-q57r | Board of Review | datacatalog.cookcountyil.gov (official, Cook County Clerk / Map) | /api/views pfs5-q57r.json (9 cols) | none (no pin field) | none | N | N | N | N (no PIN key) |
| 4 | qh99-2dvn | Assessor [Archived 05-18-2022] - Assessment Appeals by Town and Class - 2010 | datacatalog.cookcountyil.gov (official, Cook Assessor) | /api/views qh99-2dvn.json (5 cols) | none (coarse town/class only) | none (single 2010) | N | N | N | N (aggregate by town/class; no PIN) |
| 5 | tnes-dgyi | Assessor [Archived 05-11-2022] - Cook County Property Assessments | datacatalog.cookcountyil.gov (official) | /api/views tnes-dgyi.json (15 cols) | `pin` (text) | `year` (number) | N | N | N | Y by pin, but NO practitioner fields — not the target layer |
| 6 | uqb9-r7vn | Assessor [Archived 05-18-2022] - Residential Assessments | datacatalog.cookcountyil.gov (official, Cook Assessor) | /api/views uqb9-r7vn.json (14 cols) | `pin` (text) | `year` (number) | N | N | N | Y by pin, but NO practitioner fields |
| 7 | ex8q-9kx6 | Board of Review - 2010 PIN information | datacatalog.cookcountyil.gov (official, BOR) | /api/views ex8q-9kx6.json (9 cols) | `pin` (text) | none (single 2010) | N | N | N | Y by pin; no practitioner fields |
| 8 | excn-ffg4 | Board of Review - 2009 PIN information | datacatalog.cookcountyil.gov (official, BOR) | /api/views excn-ffg4.json (9 cols) | `pin` (text) | none (single 2009) | N | N | N | Y by pin; no practitioner fields |
| 9 | nd8c-ym5v | Board of Review--2009 PINs | datacatalog.cookcountyil.gov (official, BOR) | /api/views nd8c-ym5v.json (9 cols) | `pin` (text) | none (single 2009) | N | N | N | Y by pin; no practitioner fields |
| 10 | 5rda-zdwv | Board of Review - Aggregate PINs Filed by Year, 2008-2010 | datacatalog.cookcountyil.gov (official, BOR) | /api/views 5rda-zdwv.json (3 cols) | `pins` (aggregate only) | `year` | N | N | N | Partially — aggregate `pins` list, no per-filing practitioner layer |
| 11 | mjy2-gcmv | Board of Review - Aggregate Reductions by Year, 2008-2010 | datacatalog.cookcountyil.gov (official, BOR) | /api/views mjy2-gcmv.json (4 cols) | none | `year` | N | N | N | N (township aggregate; no PIN) |

## Practitioner-field verdicts (the charge's central question)

- RICH PRACTITIONER SOURCE = **7pny-nedm**. Metadata lists the full filed layer:
  appellant (5 fields) + attorney (5 fields: attorneycode, attny, attorney_firstname,
  attorney_lastname, attorney_firmname). Captured verbatim as separate fields.
- AGENT LAYER = **y282-6ig3**. Metadata lists `agent_code` + `agent_name`
  (assessor-anonymized appeal review layer). No appellant/attorney fields.
- All other probed candidates carry NO appellant / attorney / agent name fields.

## Year coverage

- y282-6ig3 `year` (live grouped count, 14 distinct):
  1999:73422, 2000:151060, 2001:586, 2002:611, 2003:707, 2004:708, 2014:1,
  2020:27, 2021:373659, 2022:302361, 2023:243449, 2024:440512, 2025:362533, 2026:243745.
  Gaps: 2005-2013, 2015-2019. Total visible on these years = 1,920,700.
- 7pny-nedm `tax_year` (live grouped count, 16 contiguous years 2010-2025):
  2010:375724, 2011:330647, 2012:414963, 2013:391384, 2014:312090, 2015:466901,
  2016:416708, 2017:356733, 2018:532205, 2019:462316, 2020:384626, 2021:518845,
  2022:469007, 2023:406396, 2024:571841, 2025:523042. Total = 6,726,428.

## Scout conclusion

Both named live-verified candidates CONFIRMED on the Cook host (provenance=official),
each PIN-scopable. The practitioner layer is fully present in 7pny-nedm (appellant +
attorney) and partially in y282-6ig3 (agent_code/agent_name). PROCEED TO CAPTURE (G2):
7pny-nedm (native pin10; all 16 years; practitioner layer) and y282-6ig3 (pin first-10;
all present years; agent layer).

## Federated-artifact check (D1)

All probed candidates resolved on datacatalog.cookcountyil.gov with
provenance=official and a non-null Cook attribution. No federated/out-of-domain
artifact (it54-y4c6 / 7qie-z5gv / 6z8x-wfk4 precedent) appeared in this family.

## Probe evidence files (all under work/views/, sha256 in schema_evidence.csv)

- y282-6ig3.views.json, 7pny-nedm.views.json (named candidates)
- pfs5-q57r, qh99-2dvn, tnes-dgyi, uqb9-r7vn, ex8q-9kx6, excn-ffg4, nd8c-ym5v,
  5rda-zdwv, mjy2-gcmv (family sweep)
- catalog_q_appeals.json, catalog_q_bor.json, catalog_q_decision.json (domain-filtered
  catalog searches: 32 distinct datasets enumerated, both named candidates present)
- y282-6ig3.yearcounts.json, 7pny-nedm.yearcounts.json (year coverage aggregates)
- y282-6ig3.sample3.json, 7pny-nedm.sample3.json (format observations only)
