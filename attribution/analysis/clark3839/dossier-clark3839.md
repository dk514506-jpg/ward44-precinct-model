# DOSSIER — 3839 N Clark St / Clark St Apts LLC sequence

Charge: `attribution/CHARGE-ATTR-CLARK3839-SERVICETODONATION-v1.md`
Charge sha256: `55d3347b16936943e133163bf837e451ea340b33096294f15cb5b8d04b1fbf23` (sha16 pin `55d3347b16936943` verified first action).
Seat: C3839 (capture + dossier), cmd/GOAT lane. Owner identity: RESOLVED per charge — not re-derived.

## Scope and method

- Owner identity is taken as resolved: CLARK APARTMENTS LLC = CLARK APTS LLC, principals Robert & John Mangan via the 2018 lobbyist client registration; Northside Properties as management/leasing arm. Source: gated `attribution/analysis/targeted-clark/entity-resolution-clark.md` (§RESOLUTIONS, §ADDENDUM). No re-derivation performed.
- CAPTURE 1 (executed): county-wide Socrata dataset `ydr8-5enu`, address-scoped `$where=street_number='3839' AND street_name='CLARK ST' AND street_direction='N'`, full history, all permit types, contact slots 1–5. Result retained as `permits-3839-n-clark.csv` (6 rows).
- CAPTURE 2 (gated, NOT re-fetched): CRS deed/trust chain cited from `entity-resolution-clark.md` — both PIN tables, 24 document details, deed doc 1616219145. On-disk count of 24 `crs-doc-*.txt` files agrees with the artifact's stated 24; two-sourced.
- CAPTURE 3 (executed): filing index enumerated first (count-then-build). Committee 38699 has 17 D-2 periods in `isbe-filing-index.csv`; 2 were in-window and already captured by ISBE-CAP, 15 were OUTSIDE-WINDOW and were fetched this run from `D2Quarterly.aspx` → `CDPDFViewer.aspx`, each PDF verified to begin `%PDF-` and converted with `pdftotext -layout`. All 17 Schedule A texts were swept for MANGAN variants, entity strings, and Northside Properties.
- Read-ordering: `wave-manifest.csv`, `isbe-source-manifest.csv`, `e5-source-manifest.csv`, `isbe-filing-index.csv`, and the gated artifact were read before raw texts. `register.csv` (1.86M lines) was never loaded; `register-index.csv` was used for the 29-row MANGAN cross-check.
- Determinism: parsed outputs are byte-identical functions of retained raw files; fetch date (2026-11-26) and source sha256 are recorded in `source-manifest-clark3839.csv` and `isbe-d2-allperiods/allperiods-manifest.csv`.

## Fetched captures and provenance

| Artifact | Row count | sha256 (first 16) | Provenance |
| --- | --- | --- | --- |
| `permits-3839-n-clark.csv` | 6 | e7e0e556498a0fa3 | Socrata `ydr8-5enu`, fetched 2026-11-26; full sha in source manifest |
| `isbe-d2-allperiods/` (15 PDF + 15 TXT) | 15 periods | see `allperiods-manifest.csv` | ISBE `D2Quarterly.aspx`/`CDPDFViewer.aspx`, fetched 2026-11-26; all `%PDF-` verified |
| `donations-mangan-certified.csv` | 8 | 2e0fcde2f31b8c7d | Local parse of 17 retained D-2 Schedule A texts; source file + line per row |
| `attribution/captures/isbe-d2-text/38699-*.txt` (2) | 2 periods | b6a1116bd6fc4def / 401d2262299a1f04 | ISBE-CAP manifest (2026-11-25) |
| `entity-resolution-clark.md` (gated citation) | 24 doc details | b5f9a691d0222e27 | Gated 2026-11-25 artifact; cited, not re-fetched |

Two-sourced counts: permits 6 CSV rows = Socrata `count(1)` 6 (JSON endpoint, same `$where`); CRS 24 doc-detail files on disk = 24 stated in gated artifact (plus both PIN result tables). D-2 coverage: 17 periods enumerated = 2 in-window + 15 fetched; 15/15 PDF checks passed; 933 Schedule A date+amount lines parsed across the 17 texts.

## Timeline table

Full table with per-row source and fetch date: `timeline-clark3839.md` (21 rows). Sequence in brief:

- 2016-06-01 deed purchase (CLARK APTS LLC from BALAIS CONSUELO O, $675,000) → 2016-06-10 PTAX-203 → 2018 Mangan care-of lobbyist registration.
- 2019-06-05 demolition application → 2019-08-09 demolition permit issued → 2019-09 ZBA minutes (month-level, archived copy) → 2019-07-03/2020-01-27 new construction application/issue.
- 2021-10-12 easy permit → 2022-02-16 elevator permit.
- 2022-08-30 committee 38699 organized → donations 2022-09-28 through 2026-06-23 (8 rows, $4,500 total).
- Later service-dated permits: 2023-04-17 electrical, 2024-10-18 renovation/alteration.

Measured baseline correction: the charge's statement that the ward-44 e5 capture contains no rows for 3839 N Clark is not supported by disk. All six permit IDs are present there with `ward=44` (verified by `permit_` field parse). The timeline records this as a fact and relies on no absence.

## Donation record — all periods, all variants

Committee: 38699 (Friends of Bennett Lawson). Periods searched: all 17 D-2 periods from 2022-08-26 to 2026-09-30 (the committee's D-1 was filed 2022-08-30; no earlier D-2 exists). Name variants swept: `MANGAN` (case-insensitive, all occurrences), `Mangan, John`, `Mangan, John W`, `Mangan, Robert`, entity strings `CLARK APTS LLC` / `CLARK APARTMENTS LLC`, and `Northside Properties`. Address cross-check: 1607 W Waveland Ave, Chicago IL 60613.

| Date received | Donor as filed | Amount | Period | Source line |
| --- | --- | --- | --- | --- |
| 2022-09-28 | Mangan, John | $500 | 2022-08-26 to 2022-09-30 | D-2 text line 366 |
| 2022-09-28 | Mangan, Robert | $500 | 2022-08-26 to 2022-09-30 | D-2 text line 371 |
| 2022-12-02 | Mangan, John W | $400 | 2022-10-01 to 2022-12-31 | D-2 text line 720 |
| 2023-05-14 | Mangan, Robert | $200 | 2023-04-01 to 2023-06-30 | D-2 text line 120 |
| 2023-07-16 | Mangan, John W | $400 | 2023-07-01 to 2023-09-30 | D-2 text line 239 |
| 2024-04-26 | Mangan, John W (employer Mangan Homes; occupation Real Estate) | $1,000 | 2024-04-01 to 2024-06-30 | D-2 text line 301 |
| 2025-08-03 | Mangan, Robert | $500 | 2025-07-01 to 2025-09-30 | D-2 text line 290 |
| 2026-06-23 | Mangan, Robert (employer Mangan Builders Inc.; occupation Property Manager) | $1,000 | 2026-04-01 to 2026-06-30 | D-2 text line 413 |

Certified total: $4,500 across 8 individual contributions. Zero contributions were found under the LLC strings or Northside Properties. Full verbatim blocks, aggregates, and file/line refs are in `donations-mangan-certified.csv`.

Corrections to the charge's provisional list (each traceable to the adjacent Schedule A block):

- "John Mangan $1,000 (2022-09-13)" — the 2022-09-13 $1,000 block belongs to **LTF Properties**, 3555 N. Clark Street, Chicago IL 60657 (2022 Q3 text lines 362–365). The Mangan, John block is 2022-09-28, $500 (line 366).
- "John W $250 (2022-10-28)" — the 2022-10-28 $250 block belongs to **Lustig, Jackie**, 3040 N Clifton, Chicago IL 60657 (2022 Q4 text lines 716–718). The Mangan, John W block is 2022-12-02, $400 (line 720).
- Five additional Mangan rows were not in the provisional list: 2022-12-02 $400, 2023-05-14 $200, 2023-07-16 $400, 2024-04-26 $1,000, and 2025-08-03 $500 (the provisional list had 3 rows correctly describing Mangan blocks, plus the 2 misattributions above).

## Hypothesis test

Fixed outcome vocabulary: DONATION-PRECEDES-SERVICE / DONATION-FOLLOWS-SERVICE / NO-DONATION-FOUND / INDETERMINATE.

Outcome: **DONATION-FOLLOWS-SERVICE**.

Measured basis: purchase 2016-06-01, demolition permit issued 2019-08-09, new construction issued 2020-01-27 all precede the earliest Mangan donation row 2022-09-28. Donations recur at seven later dates through 2026-06-23. Two later service-dated permits (2023-04-17, 2024-10-18) fall between donation dates; the sequence is reported as measured, without assigning any single permit as the occasion of any donation. The dossier makes no claim beyond the date order and the outcome label.

## Baseline / single-case status

Captured D-2 contributor tables for committees 38699 and 18257 contain non-Chicago addresses (36 of 187 rows in the gated 38699 Q2/Q3 2026 extract). No captured row links such an address to a completed city service event at that address in this corpus; the names register's 29 MANGAN-index rows are lobbyist-client, owner, contact, and respondent roles, not donation-service pairs. Second-example status: **SINGLE-CASE** — the corpus does not support a second give-after-service example; none is asserted.

Cross-thread check: `Blue Raven Campaigns, LLC` (3000 N. Sheridan, Chicago IL 60657) appears as a consulting-purpose payee row in 12 of the 17 D-2 texts. No Mangan-named row shares that string or address; distinct-thread status retained, no entity overlap asserted.

## Framing (PRINCIPAL-SET)

Verbatim from the charge (authority section):

> FRAMING IS FIXED BY THE PRINCIPAL: the hypothesis is GRATITUDE/RECIPROCITY-AS-STRATEGY (the owner donated in appreciation for time and attention — exemplary of a servicing-the-business-community fundraising model, and of a priorities difference vs Kalen Luciano). The charge investigates the TIMELINE and the DONATION RECORD as facts; it explicitly does NOT frame any illegality.

Interpretation belongs to the principal/orchestrator. This dossier reports facts and the fixed outcome label only.

## Declared gaps

- OPENCORP-NO-KEY (gated artifact): no state-registry member/manager confirmation; zero requests made; not re-attempted.
- A-1 ($1000+ Year Round) itemized reports exist for committee 38699 in the filing index but were scoped out by the charge (D-2 specified); their list pages were not captured. Donations after 2026-09-30 are therefore not covered; 2026 Q4 D-2 was NOT-OFFERED as of the 2026-11-25 filing index.
- Committee 18257's 98 OUTSIDE-WINDOW D-2 periods were not captured; it serves only as the captured baseline (2026 Q2/Q3).
- ZBA entries are month-level from archived minutes; no exact meeting day is asserted.
- No attempt was made to re-fetch the gated CRS chain or to load `register.csv` in full.

DOSSIER-COMPLETE
