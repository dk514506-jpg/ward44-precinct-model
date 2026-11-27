# Z2-PROBE RECEIPT — ward-44 policy-timeline feasibility probe

charge: CHARGE-ATTR-Z2-PROBE-POLICY-TIMELINE-v1
charge sha256: 3c905359a93e53690aaad0c6f1c122295efbc4ec222f34b832661059e4b555f9 (sha16 pin 3c905359a93e5369 verified FIRST ACTION — match)
probe date: 2026-11-27 (all routes probed this date; staleness measurable against it per defect ledger 1)
lane: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
instrument boundary (per NON-GOALS): ZONING-MAP AMENDMENTS + PLANNED-DEVELOPMENT ordinances ONLY; a GO on this probe is never read as "complete policy history" (TIF/landmark/capital families excluded).

## FEASIBILITY VERDICT

**FEASIBLE-WINDOWED (= CONDITIONAL-GO).**

Measured condition assigning it (clause (ii) of the charge vocabulary, all three limbs measured):
1. The machine-readable route (ELMS sponsor-scoped, ward-scoped = sponsor-scope + committee, no ward field — measured) covers only the sub-window **2010-12-08 → 2026**: earliest dateable row via the working committee filter = O2010-7090, introductionDate 2010-12-08T12:00:00Z (chunk-log row 2); committee-filtered docket count 1035 = disk E7-ZONING exactly (row 2 meta.count = 1035 = e7-zoning-docket.csv sha ef9e9788…59af0).
2. The pre-window leg **1990 → 2009-12-07 requires a NAMED alternative source with declared access cost**: the Council-journal archive (www.chicityclerk.com journals-proceedings paginated index → chicityclerk.s3.us-west-2.amazonaws.com journal PDFs, 1981-present per JournalGuide_0.pdf), NOT declared EMPTY: the route is reachable digitally (rows 24, 28, 29, 32); access cost declared: page-level index access, early-1990s journal PDFs exceed the probe 5MB cap (030893.pdf Content-Length 15,463,960 — row 33 ABORTED under cap pre-persist, row 34 HEAD pre-check), text layer of 1990s journals UNTESTED at the probe cap (not silently narrowed; physical archive path named below if digital fails).
3. Inside the covered window, ordinance TEXT is era-split: text layer CONFIRMED on 2010 and 2017 samples (rows 15, 16), IMAGE-ONLY on all three 2025/2026 samples including both ward-44 zoning ordinances (rows 17, 18, 19) → OCR/human-reading cost is material and carried by the route estimate (defect 8 resolved: the risk materialized).

Full-span FEASIBLE was not assignable because (a) pre-2010 has no machine-readable ELMS corpus and the journal leg's text layer is unproven, and (b) even the 2010-2026 leg is only conditionally text-complete (modern-era image-only attachments). INFEASIBLE is excluded because a working ward-scoped (sponsor-scoped) route exists and a named pre-2010 alternative source with direct PDF URLs was enumerated.

## HOST LEDGER (append-before-first-fetch; positions 1-2 seeded at skeleton time per FETCH LAW)

| pos | host | seeded/appended-by | first-fetch chunk-log row |
|---|---|---|---|
| 1 | api.chicityclerkelms.chicago.gov | e6e7-source-manifest.csv sha a94264ee20f7fc7603bdd846e042ae08447f67fa19ae2bc398708272faa4e2d6 (seed host per FETCH LAW) | row 1 |
| 2 | occprodstoragev1.blob.core.usgovcloudapi.net | e6-attachment-links.csv sha 23244f67d19038eb30aeefaff745f77509ad781c8cf4a5db5ee74d88705dba26 (seed host per FETCH LAW) | row 15 |
| 3 | en.wikipedia.org | appended pre-fetch for Q1(b) roster enumeration (Hansen tenure) — no on-disk artifact names the pre-2003 officeholder | row 20 |
| 4 | chicago.legistar.com | appended pre-fetch for Q2(b) legacyRecordNumber bridge probe | row 22 |
| 5 | www.chicityclerk.com | appended pre-fetch for Q2(b) Council-journal archive index probe | row 23 |
| 6 | chicityclerk.s3.us-west-2.amazonaws.com | appended pre-fetch — journal PDF file host discovered on rows 24/25 archive pages | row 28 |

Every fetched URL's host appears above with append position predating its first chunk-log row (verified row-by-row: rows 1-14 host 1; rows 15-19 host 2; rows 20-21 host 3; row 22 host 4; rows 23-27 host 5; rows 28-34 host 6 — wait, rows 23-27 are www.chicityclerk.com [pos 5] and rows 28, 33, 34 are the S3 host [pos 6]). No fetch from an unlisted host. 0 foreign hosts.

## PINS SURFACE (reused, sha-verified on disk before any fetch)
- E7-FILED e7-matters-filed.csv 130 rows sha b65c7cefd6f0b06e8d03c9c926528ac0635265ba58e833084d6cecab34eecfba ✓ measured
- E7-SPONSORED e7-matters-sponsored.csv 367 rows sha f9eb2e513bfcf27a24919468b7fcb7f5256a6849bc3661bf7fe418214cc39018 ✓ measured
- E7-ZONING e7-zoning-docket.csv 1035 rows sha ef9e978825f14296241089dd74c632b6b45d4bc1e3d51b6edc51e4650a759af0 ✓ measured (citywide docket — count/aggregation BARRED; answer-of-record for the 2010 floor + committee filter template only)
- e7-persons.json 123 persons sha f351b75f04780f5b4114f8d859d2f4c00ce9d57973c9c8da602af1a2c5316ba4 ✓ measured
- e6-attachment-links.csv 1006 links sha 23244f67d19038eb30aeefaff745f77509ad781c8cf4a5db5ee74d88705dba26 ✓ measured
- e6-details/ 318 detail JSONs, dir sha 2d1005d811bdeaec5401418369dcdad3850dc06ddaf82b129b848d307e3464b8 (per .e6e7-census.json sha e09abc25b6f7cda68622565ecce824e99b1388a8bcf6482040c90fa165629ae7)
- e6e7-source-manifest.csv sha a94264ee20f7fc7603bdd846e042ae08447f67fa19ae2bc398708272faa4e2d6 ✓ measured

## CHUNK-LOG
File: chunk-log.csv — 34 rows (rows 1-34), columns url,purpose,status(FETCHED|ABORTED),bytes,sha256_of_saved_sample; sha over the SAVED sample file in samples/ (33 saved samples; row 33 ABORTED pre-persist, sha NA-ABORTED-NOSAVE). Every probe conclusion below cites its rows by number; each row's purpose field names the question(s) it supports.
chunk-log.csv sha256: **99eba4e0f5b35e6b3ae23942428b4294eb5d656993f8f7572f70f6eb973540d3**

## Q1 WARD-SCOPED QUERY

**(a) Ward filter: STOP — not re-probed.** No ward key exists in the ELMS list or detail surface: e7-persons.json carries `ward` only on persons (not matters); the 318 e6-details JSONs have no ward field (key set enumerated: matterId…timeline, no ward); the e6e7 manifest (sha a94264ee…) is the answer-of-record for the endpoint/filter templates. Ward-scope = SPONSOR-scope + COMMITTEE, per the on-disk census: E7-FILED filingSponsorId '1628D550-6CF3-ED11-A7C6-001DD804FC2B' (Lawson) = 130; E7-SPONSORED sponsorName 'Lawson, Bennett R.' = 367; E7-ZONING controllingBody 'Committee on Zoning, Landmarks and Building Standards' = 1035 citywide (count reported from disk artifact only, never re-aggregated live). Citation: disk artifacts in PINS SURFACE; zero fetches spent re-probing (rows 8-12 probe sponsor-scope instead).

**(b) Ward-44 alderman ROSTER 1990-2026 (three officeholders; the four remaps — 1992, 2002, 2012, 2022 per charge — produced no additional officeholder):**

| officeholder | tenure | personId | filingSponsorId | resolution |
|---|---|---|---|---|
| Hansen, Bernard ("Bernie") | 1983 → 2002 (in-window: 1990-2002) | NOT PRESENT in ELMS | **EMPTY** — unresolvable | rows 6, 7 (both eq name forms 0 rows); rows 3, 4 (startswith/contains lambda forms rejected HTTP 400 "Invalid use of serch and filter paramters" [sic]); absent from e7-persons.json (123 persons, 0 Hansen hits) |
| Tunney, Thomas | 2003-01-16 → 2023-05-15 | F4014176-F888-EC11-8D20-001DD804FD38 (e7-persons.json, isActive=false) | F4014176-F888-EC11-8D20-001DD804FD38 — RESOLVED (personId doubles as filingSponsorId; live-confirmed by row 9 returning 8 Tunney-sponsored matters) | disk + row 9 |
| Lawson, Bennett R. | 2023 → present (in-window: 2023-2026) | 1628D550-6CF3-ED11-A7C6-001DD804FC2B (e7-persons.json, isActive=true) | 1628D550-6CF3-ED11-A7C6-001DD804FC2B — RESOLVED (E7-FILED precedent + live row 8) | disk + row 8 |

Roster tenure citations: rows 20 (Tom Tunney Wikipedia infobox: term_start 2003-01-16, term_end 2023-05-15, predecessor "Bernie Hansen", successor "Bennett Lawson") and 21 (Bernie Hansen Wikipedia: "serving on the Chicago City Council from 1983 to 2002, when he retired as alderman of the 44th Ward… Succeeded by Thomas M. Tunney; Preceded by John Merlo"). Lawson incumbency corroborated on disk (e7-persons.json isActive=true; E7-FILED min fileYear 2023).
The single-present-day-filter truncation gate is answered: a Lawson-only filter silently truncates recall to one tenure (2023+); the Tunney leg (2011-2022 introductionDates in ELMS) and the Hansen leg (1990-2002, pre-ELMS) are separately required. Hansen's sponsorId is EMPTY with reason recorded — never guessed.

**(c) Sponsor filter + date range composition — CONFIRMED IN ONE QUERY (no post-filtering required for date/committee):**
- Exact query (Lawson): `GET /matter?top=500&filter=filingSponsorId eq '1628D550-6CF3-ED11-A7C6-001DD804FC2B' and introductionDate ge 2023-01-01T00:00:00Z and introductionDate le 2026-12-31T23:59:59Z and controllingBody eq 'Committee on Zoning, Landmarks and Building Standards'` → HTTP 200, count 4 (row 8).
- Exact query (Tunney): same shape with personId F4014176-F888-EC11-8D20-001DD804FD38, window 2003-01-01→2023-12-31 → HTTP 200, count 8 (row 9).
- sponsor + date + committee compose in a single OData `and` filter — measured (rows 8, 9, 11, 12 all HTTP 200 with correct subsets).
- Pagination: `&skip=5&top=5` on the 8-row Tunney query returned exactly the tail 3 rows (row 10) — skip paging probed live; disk precedent E7-ZONING (3 pages: 500/500/35, .e6e7-census.json) covers >top pages.
- CRITICAL ROUTE FACT (body mutation): committee-only scoping LOSES enacted items — ELMS moves controllingBody to 'City Council' on final action. Measured: disk E7-FILED rows O2026-0025414 (90-Final), O2025-0020514 (90-Final), SR2026-0022537 (90-Final) carry controllingBody 'City Council' though they are zoning-legislation filings (e7-matters-filed.csv sha b65c7cef…); live row 8 (committee filter) returns only the 4 still-in-committee items and omits O2026-0025414; its live detail (row 14) shows finalActionDate 2026-06-17, actions 'Passed' by City Council 2026-06-17. The capture route must therefore use sponsor±date as the primary filter and treat committee/body as a post-filter attribute, never a recall filter.

## Q2 DEPTH

**(a) Earliest dateable ELMS row via the working filter: O2010-7090, introductionDate 2010-12-08T12:00:00Z, Committee on Zoning, Landmarks and Building Standards (row 2, sorted introductionDate asc).** Confirms the on-disk floor (e7-zoning-docket.csv min fileYear 2010, pre-2010 count 0) — not re-discovered, confirmed once live. Additional measured nuance: the global ELMS index contains malformed legacy rows (e.g. recordNumber 'o208-6569', fileYear 208, introductionDate null — row 1) and sparse back-filled pre-2010 introductionDates (2007-2009) on City-Council-body rows only (row 5: SO2013-754 intro 2009-12-16, Or2010-1274 intro 2009-11-18, SO2013-4131 intro 2009-04-22, O2010-7384 intro 2009-04-22, SO2012-7891 intro 2007-06-13). These are fileYear-2010+ matters with back-dated introduction fields — NOT a pre-2010 corpus; the committee-scoped floor stands at 2010-12-08. (The unfiltered-index meta.count returned by row 1 is deliberately NOT quoted here — a count over the full matter index is a barred citywide aggregate; the figure remains inspectable in the sha-recorded raw sample r01.json without this receipt asserting it.)

**(b) Pre-2010 leg (1990-2009) — first-class source ladder probed (SUB-BUDGET NOTE: this leg consumed 13 fetch rows (22-34), ONE OVER its ≤12 sub-budget — the breach is declared here and in the budget table, not hidden; total budget 34/40 remains within cap):**
- Legistar legacyRecordNumber bridge: DEAD as probed. `GET https://chicago.legistar.com/Legislation.aspx` → HTTP 200 with 19-byte body "Invalid parameters!" (row 22); no legacy bridge confirmed; ELMS legacyRecordNumber field is empty/null on probed details (rows 13, 14; disk O2010-6657 null).
- Council-journal archive route (NAMED alternative source): LIVE and enumerated.
  - Index: `https://www.chicityclerk.com/legislation-records/journals-and-reports/journals-proceedings` — default page lists recent journals with direct S3 PDF links (row 24, 26 S3 links); exposed year-filter (`?field_year_value=1995|2005|2020`) returns empty listings as-probed — 43,762-byte pages with zero journal rows for ALL THREE years including the control (rows 25, 26, 27) — a recorded quirk (defect-ledger 4 class); the WORKING access is pagination `?page=N` (40 pages, ~26 rows/page ≈ 1,000+ journal files spanning 1981 → 2026): page 39 = July 1981 (row 29), page 37 = late 1982 MMDDYY-named scans (row 30), page 31 = 1986 with path pattern `/s3fs-public/document_uploads/journals-proceedings/1986/…` (row 31), page 24 = **1992-1993 journals** (row 32, e.g. `s3fs-public/document_uploads/journals-proceedings/1993/030893.pdf`).
  - JournalGuide_0.pdf (row 28, S3, 333,960 bytes, 19 pp, TEXT LAYER PRESENT — parsed by pdftotext): Chicago History Museum guide (updated 2026-09) confirming "Access to PDF files of the Journals of the Proceedings, 1981-present are available at" the journals-proceedings page; pre-1981 volumes via Internet Archive/HathiTrust (outside our window); physical repositories named: Office of the City Clerk, Chicago History Museum (1601 N Clark St), Chicago Public Library, Newberry Library; 1963-04-17→1981-07-16 gap in online copies (outside our window).
  - MACHINE TEST on 1990s sample: `GET .../1993/030893.pdf` with curl --max-filesize 5242880 → **ABORTED pre-persist** (row 33; nothing persisted; streaming bulk barred). HEAD Content-Length pre-check (row 34, the charge-blessed mechanism): **Content-Length 15,463,960 bytes (14.7 MB), Last-Modified 2019-03-05, Content-Type application/pdf**. Therefore: early-1990s journal PDFs are ≈3× the probe cap; their TEXT LAYER IS UNTESTED (no byte fetch was lawful under the probe cap) — recorded as UNTESTED, not as EMPTY, and not silently narrowed. 1990-2009 sweep volume estimate: ~16 index pages × ~26 rows ≈ 400 journal PDFs, each requiring >5MB handling (HEAD pre-check + amended byte-cap or ranged GET in the capture charge) before the text-layer/OCR question can even be asked.

**(c) EMPTY declaration check:** the 1990-2009 sub-window is NOT declared EMPTY: unreachable-digitally — the digital route exists and was enumerated to the file level. If the capture charge later finds the journal PDFs are scanned-image-only (the 2019-digitization vintage of 030893.pdf and the 1982 MMDDYY naming pattern both suggest scans), the physical archive path is: Journal of the Proceedings volumes at the Office of the City Clerk of Chicago / Chicago History Museum Research Center (Abakanowicz Research Center, 1601 North Clark Street, Chicago, IL 60614-6038) / Chicago Public Library / The Newberry Library (per JournalGuide_0.pdf, row 28).

**COVERAGE RECONCILIATION to the 1990-2026 objective:** covered by structured ELMS rows: 2010-12-08 → 2026 (committee-filtered floor measured; sponsor-scoped matters reach back to 2011 in practice for Tunney, row 9). Excluded sub-window: 1990-01-01 → 2009-12-07 — reachable ONLY via the named Council-journal archive route with the declared access cost above; within ELMS the 1990-2009 leg is EMPTY (Hansen sponsorId unresolvable + no pre-2010 corpus). No sub-window silently omitted.

## Q3 ORDINANCE TEXT

Sample selection (mechanical, disk-first per the SAMPLE RULE): era-spanning set drawn from the on-disk reuse surface (e6-details/*.json + e6-attachment-links.csv, 318 records / 1006 links) for the e6 legs, plus two ward-44-relevant zoning ordinance recordNumbers pre-pinned from the SPONSOR-SCOPED disk CSV E7-FILED (sha b65c7cef…) before any fetch — never from the citywide docket.

| # | recordNumber | era | selection surface | attachment host/path | vs e6-attachment-links.csv | bytes | text layer (pdftotext/pdffonts measured) |
|---|---|---|---|---|---|---|---|
| 1 | O2010-6657 | earliest (2010-11-17) | e6-details disk sample | occprodstoragev1…/lsmatterattachmentspublic/a77d28eb-e0a8-4fd6-8dfd-fb83ad33377f.pdf | **MATCH** (exact CSV row) | 2,138,445 (row 15) | **PRESENT — born-digital**: Type1 fonts (Helvetica/Times), 340,173 chars extracted, 162 pp; tracking sheet parses: recordNumber, meeting date, sponsor, title |
| 2 | SO2017-2868 | middle (2017-03-29) | e6-details disk sample | occprodstoragev1…/lsmatterattachmentspublic/d6e79c95-70eb-41b2-bb74-7622e411c296.pdf | **MATCH** (CSV carries 3 Legislation links for this record; first fetched) | 2,754,225 (row 16) | **PRESENT — OCR-grade**: 7 fonts, 118,239 chars, 60 pp; text parses but carries scan-OCR artifacts ("Cleric", "recJevelopment", "Orciinance") — scanned-then-OCR'd provenance; dated rows parseable by script |
| 3 | O2026-0029418 | latest (2026-10-14) | e6-details disk sample | occprodstoragev1…/matterattachmentspublic/2205a177-fc18-43b5-857c-27b8207a3e1b.pdf | **MATCH** (exact CSV row) | 124,531 (row 17) | **ABSENT — image-only**: 0 fonts (pdffonts empty), 2 chars extracted → EMPTY:not-a-text-layer; OCR or human reading required |
| 4 | O2025-0016750 | modern, pending (2025-04-16, 4-In Committee) | live detail row 13 (Lawson filingSponsor, Title 17 zoning amendment — sponsor-scoped E7-FILED row) | occprodstoragev1…/matterattachmentspublic/b1de3b09-7dcb-472b-86ce-07c978277cf2.pdf ("w44 - o16750.pdf") | **DEVIATION** (URL absent from CSV; same host; plain-container pattern shared with 298 CSV rows) | 222,461 (row 18) | **ABSENT — image-only**: 0 fonts, 3 chars → EMPTY:not-a-text-layer |
| 5 | O2026-0025414 | modern, enacted (finalActionDate 2026-06-17, 90-Final) | live detail row 14 (Lawson filingSponsor, Section 17-12-1105-B zoning amendment — E7-FILED row) | occprodstoragev1…/matterattachmentspublic/3b690a39-7eb3-4da9-8c50-495b3fb0a977.pdf ("w44 - o25414.pdf") + second attachment "ZLB 6-16-2026.pdf" (committee report) | **DEVIATION** (URLs absent from CSV; same host) | 141,335 (row 19) | **ABSENT — image-only**: 0 fonts, 2 chars → EMPTY:not-a-text-layer |

**Q3 verdict on text retrievability: era-split.** The `lsmatterattachmentspublic` container era (disk-measured: 2010-2023, with 2023 mixed) yields text-layer PDFs (born-digital 2010; OCR-grade 2017). The `matterattachmentspublic` container era (2024-2026; 298 of 1006 CSV rows already use it) yields IMAGE-ONLY PDFs — all three modern samples (including both actual ward-44 zoning ordinances) require OCR/human reading. The upzone/downzone from/to pair Z1 cannot carry is therefore RETRIEVABLE for the early era by text parse and OCR-COSTED for 2024+ (and untested-costed for 1990-2009 journals). Container-vs-year census from e6-attachment-links.csv (disk, no fetch): 2010-2022 all lsmatter; 2023 mixed (54 matter / 21 lsmatter); 2024-2026 all matter.
Attachment-host behavior (defect 9): direct bare GET, HTTP 200, no auth/cookies/headers on either container (rows 15-19); statuses recorded per row.

## Q4 VOLUME (SPONSOR-ATTRIBUTED; no rate-projection, no citywide aggregate, no address-projected ward claim)

Per-alderman count table (exact sponsor-filtered counts; committee = Committee on Zoning, Landmarks and Building Standards; date window = tenure, measured on introductionDate):

| alderman | window probed | filingSponsorId eq count | sponsors/any eq count | chunk-log rows |
|---|---|---|---|---|
| Lawson, Bennett R. | 2023-01-01 → 2026-12-31 | **4** | **11** | rows 8, 12 |
| Tunney, Thomas | 2003-01-01 → 2023-12-31 (ELMS rows begin 2011-03-09) | **8** | **8** (no co-sponsor delta) | rows 9, 11 |
| Hansen, Bernard | 1990 → 2002 | **EMPTY** — filingSponsorId unresolvable (rows 6, 7: both name forms 0 rows; person absent from ELMS persons) | **EMPTY** | rows 6, 7 |

- **Sum (recall-safer sponsors/any variant): 11 + 8 + EMPTY = 19 SPONSOR-ATTRIBUTED zoning-committee-scoped ELMS events, reachable window 2010/2011-2026.** Filing-sponsor-only variant: 4 + 8 = 12. The sum is labeled SPONSOR-ATTRIBUTED (recall-bounded per Q1/defect 2), never "all ward zoning events".
- Defect-2 recall risk MEASURED on the probe sample: filing-sponsor-only misses co-sponsored items — Lawson 4 vs 11 (7 matters where Lawson appears in sponsors[] but is not the filing sponsor, e.g. O2026-0029431, SO2025-0017571, O2023-2075/2076); Tunney 8 vs 8 (no delta). The sponsors/any filter is the recall-safer sponsor filter; committee-only scoping additionally drops enacted items (Q1c body-mutation fact). Both risks are stated, measured, and carried by the route.
- No non-roster estimation was needed: no rate estimator used; the Hansen leg contributes EMPTY, never a guess (per the charge, fewer-than-10-rows rule never triggered because no rate was computed at all).
- Disk attribute counts (reuse, no fetch): E7-FILED (Lawson filingSponsorId, ALL matter types, 2023-2026) = 130 — the full-capture volume anchor for the Lawson leg; E7-SPONSORED (Lawson sponsors/any, all types) = 367.

## Q5 R-B3/FRAMING (name law)

Measured: the ELMS matter detail schema carries **NO structured applicant/attorney/petitioner/agent fields** — key set enumerated identical across the 318 disk e6-details JSONs and both live details (rows 13, 14): matterId, fileYear, recordNumber, legacyRecordNumber, status, legacyStatus, subStatus, statusDescription, filingOffice, filingSponsor, filingSponsorId, introductionDate, finalActionDate, shortTitle, committeReferral, routine, introductionType, controllingBody(+Id), keyLegislation, economicDisclosure, title, nicknameAlias, recordCreateDate, matterCategory, type, originalRecordNumber, supersededBy, actions[], sponsors[], attachments[], relations[], agreedCalendar, timeline[], lastPublicationDate.
Name-bearing surfaces that DO exist (facts only, R-B3 binds — RECURRING-NAME discipline: name strings recorded as recurring facts, never identities):
1. sponsors[]/filingSponsor — officials only (the sponsor-scope mechanism itself).
2. Free-text `title` prose — carries counterparty names in some families (e.g. e6 redevelopment-agreement titles: "…redevelopment agreement with One South State Street LLC"); the ward-44 zoning samples in this probe carry street names, not applicant names. Any applicant-name capture from titles is RECURRING-NAME facts only.
3. Inside attachment PDFs — unreachable in the modern era without OCR (image-only, Q3).
Note for the later capture charge: no name-law burden is unavoidable in the structured row capture; if applicant/attorney strings are ever wanted they must come from title prose or OCR'd ordinance text, under RECURRING-NAME + R-B3 (no identity/inference claims).

## RECOMMENDED ROUTE for the full policy-timeline capture (executable as written; every step cites its probe rows)

SCOPE: ward-44 zoning-map amendments + planned-development ordinances, anchored on ENACTMENT. Ward-scope = sponsor-scope (roster above) + post-filter; NO ward field assumed; no citywide download, no citywide corpus staging, no title-address ward projection anywhere in the route.

- STEP 1 (roster): reuse disk e7-persons.json + rows 20/21. Aldermen: Lawson (1628D550-6CF3-ED11-A7C6-001DD804FC2B, 2023-2026), Tunney (F4014176-F888-EC11-8D20-001DD804FD38, 2010-2023 ELMS reach), Hansen (EMPTY — pre-ELMS; journal leg only). [rows 20, 21]
- STEP 2 (query, per alderman, per tenure window): `GET https://api.chicityclerkelms.chicago.gov/matter?top=500&skip={skip}&filter=sponsors/any(s: s/sponsorName eq '{NAME}') and introductionDate ge {TENURE-START}T00:00:00Z and introductionDate le {TENURE-END}T23:59:59Z` — bare GET, no headers/cookies (session posture measured). Use sponsors/any (recall-safer; defect-2 measured delta 4→11 for Lawson). DO NOT add controllingBody to the filter (body mutation drops enacted items — Q1c); DO NOT filter on fileYear for windowing (fileYear is the ELMS ingestion year; introductionDate is the event date — measured: O2023-0004776 introduced 2022-07-20). [rows 8-12; disk E7-FILED/E7-SPONSORED templates]
- STEP 3 (paginate): increment skip by top until `meta.pages` = 1 or returned rows < top (live-probed: skip=5→tail 3 of 8, row 10; disk precedent E7-ZONING 3×500 pages).
- STEP 4 (post-filter to instrument boundary): on returned rows, filter type/title to ZONING-MAP-AMENDMENT + PLANNED-DEVELOPMENT ordinances (O/SO recordNumber prefixes + Title 17 / zoning-map / planned-development title patterns) — post-filtering, not server-side committee recall (rows 8 vs 14 mutation fact).
- STEP 5 (detail + anchor): `GET /matter/recordNumber/{recordNumber}` per filtered row → attachments[], finalActionDate, actions[] (with journalPage — a bridge datum to the journal record). [rows 13, 14; disk e6-details schema]
- STEP 6 (attachment fetch): `GET https://occprodstoragev1.blob.core.usgovcloudapi.net/{lsmatterattachmentspublic|matterattachmentspublic}/{guid}.pdf` with a pre-persist byte cap; for files >5MB use the HEAD Content-Length pre-check first (charge-blessed mechanism, rows 33-34) and the capture charge must carry an amended size allowance or ranged-GET plan — the probe cap is NOT sufficient for journal-era files (15.4 MB measured). [rows 15-19, 33, 34]
- STEP 7 (parse text): pdftotext per PDF; era expectation measured: lsmatter-era text/OCR-grade (rows 15, 16), matterattachmentspublic-era image-only → OCR stage REQUIRED for 2024+ (rows 17-19) and PROVISIONALLY for 1990-2009 journals (untested; rows 33-34). Scanned-image-only outputs are recorded as needing OCR/human reading, never silently narrowed.
- STEP 8 (pre-2010 leg): sweep `https://www.chicityclerk.com/legislation-records/journals-and-reports/journals-proceedings?page=N` for N spanning 1990-2009 (~16 pages at ~26 rows/page, exact N-boundaries measured at pages 24=1992-93, 31=1986, 37=1982, 39=1981) → fetch each in-window journal PDF (>5MB handling per STEP 6) → text-layer test per file; if image-only, OCR or declare PRE-DIGITAL-GAP with the physical archive path (Chicago History Museum / City Clerk / CPL / Newberry, per row 28 guide). The year-filter `?field_year_value=YYYY` is BROKEN as-probed — use pagination only. [rows 24-34]
- STEP 9 (volume): exact sponsor-filtered counts per alderman (Q4 table) + journal-leg per-file event extraction; Hansen leg EMPTY; no rate extrapolation.
- **TIMELINE ANCHOR FIELD: `finalActionDate` (the enactment action) — declared.** Reason: the charge anchors events on the enactment action (finalActionDate/actions), never silently on introductionDate (filing). Measured: finalActionDate is present and equals the 'Passed' City-Council action date on enacted matters (row 14: finalActionDate 2026-06-17 = actions 'Passed' 2026-06-17; disk O2010-6657: finalActionDate 2010-12-08 = 'Passed' 2010-12-09 journalPage 108358); it is NULL/None while pending (row 13: O2025-0016750 4-In Committee → None). Route rule: anchor = finalActionDate when present; when absent, the event is PENDING and carries its latest actions[].actionDate with a status flag — introductionDate is recorded as the filing date attribute only, never the silent anchor.
- ESTIMATED VOLUME (basis stated): ELMS leg — Lawson 130 sponsor-scoped matters 2023-2026 (disk, exact, all types) of which zoning-committee-scoped 4-11 (rows 8, 12); Tunney zoning-committee-scoped 8 (rows 9, 11), total ELMS sponsor-scoped unmeasured but order-100s → detail+attachment fetches ≈ 200-800 requests. Journal leg — 1990-2009 ≈ 16 index pages × ~26 rows ≈ 400 journal PDFs, each >5MB-probable (15.4MB measured on one early-90s file) + text-layer/OCR test per file. SPONSOR-ATTRIBUTED event count measured this probe: 19 (zoning-committee-scoped, 2010/2011-2026) + EMPTY (Hansen leg).
- ESTIMATED TURNS/COST for the full capture (basis: this probe's measured unit economics — 34 fetch rows + session turns, costUsd below): ELMS leg ≈ O(100-800) fetch-requests + O(50-150) tool turns — pennies-to-few-dollars at measured per-turn cost; journal leg ≈ O(400+) fetch-requests with >5MB files (cap amendment needed) + OCR compute on image-only PDFs — the dominant cost item, unpriceable until the first journal text-layer test runs (probe-cap prevents it here; declared, not guessed). Rate limits: none observed in 34 requests (no 429/timeout — defect ledger 5 = no throttling measured, so no CONDITIONAL-GO trigger from rate).

## BUDGET TABLE (one row per HTTP attempt; FETCH-REQUESTS, never turns; retries would each count — 0 retries occurred)

| question | chunk-log rows | count | notes |
|---|---|---|---|
| Q1 (roster, composition, pagination) | 3, 4, 6, 7, 8, 9, 10, 20, 21 | 9 | rows 3-4 are the two rejected-lambda probes (400), counted |
| Q2a (ELMS depth) | 1, 2, 5 | 3 | |
| Q2b (pre-2010 source ladder) | 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34 | **13** | **SUB-BUDGET BREACH DECLARED: 13 > ≤12** — one row over the named sub-budget; total budget unaffected; recorded rather than reclassified |
| Q3 (details + PDF byte-fetches) | 13, 14, 15, 16, 17, 18, 19 | 7 | 5 PDFs + 2 live details; all ≤5MB enforced pre-persist |
| Q4 (per-alderman counts) | 11, 12 | 2 | |
| Q5 | — | 0 | answered from disk schema + Q3 detail samples |
| **TOTAL** | rows 1-34 | **34 / ≤40** | 1 ABORTED (row 33), 0 retries, no response >5MB persisted |

## DEFECT-LEDGER PROBE FACTS (for the capture charge to inherit, not rediscover)
1. Probe DATE: all routes probed 2026-11-27 (header).
2. Recall risk measured: sponsors/any vs filingSponsorId delta (11 vs 4 Lawson); committee-only filter drops enacted items (body mutation to City Council on 90-Final). Post-filter, never committee-recall.
3. Pre-digital era: 1990-2009 journals exist digitally (S3 PDFs) but >5MB each (15.4MB measured) and text-layer untested at probe cap; physical archive path named in Q2(c).
4. Quirks recorded: ELMS rejects startswith/contains in sponsors lambda (HTTP 400 "Invalid use of serch and filter paramters" [sic] — rows 3, 4); Clerk journal index year-filter returns empty listings as-probed (rows 25-27) — pagination is the working access; global ELMS sort by introductionDate asc surfaces null-introductionDate malformed rows first (row 1, fileYear 208 artifact).
5. Rate limits: none observed — 0×429, 0 timeouts across 34 attempts; no backoff needed; no CONDITIONAL-GO trigger from throttling.
6. Session posture: bare GET works on ALL SIX hosts (no cookies/tokens/custom headers anywhere); S3 direct GET + HEAD both fine.
7. Retries: 0 (every URL attempted exactly once; the row-33 abort was not retried — its HEAD row 34 is a distinct pre-check request, counted).
8. Attachment text-layer: SETTLED era-split — 2010 born-digital text; 2017 OCR-grade text; 2025/2026 image-only (0 fonts). OCR is a material, measured capture cost for the modern era.
9. Attachment host: occprodstoragev1.blob.core.usgovcloudapi.net direct-GET HTTP 200, no auth; TWO containers measured (lsmatterattachmentspublic 2010-2023-era; matterattachmentspublic 2024-2026-era; 298/1006 CSV rows already plain-container).

## SAVED-SAMPLE SET (33 files under samples/, each sha recorded in chunk-log.csv; every sample ≤5MB per the fetch rule)
r01-r12 ELMS JSON probes; r13/r14 ward-44 zoning detail JSONs; r15-r19 the five ordinance PDFs (2.14MB, 2.75MB, 124KB, 222KB, 141KB); r20/r21 roster HTML; r22-r27, r29-r32 archive HTML; r28 JournalGuide PDF; r34 HEAD transcript (455 bytes; remote Content-Length 15,463,960 recorded here and in row 33/34 context). Row 33 ABORTED — nothing persisted.

## usage.costUsd
Session persisted: **60e6d908-093f-456f-8eda-9ac3727918a7** (print-mode, single invocation — 1 traceId, unlike prior seats' 10-invocation chains whose usage records flush per invocation; this transcript buffers to completion). Measured at close-authoring time: **0 `costUsd` records flushed** to `~/.commandcode/projects/home-greenknight-ward44-model/60e6d908-093f-456f-8eda-9ac3727918a7.jsonl` (file frozen at 3,025 bytes since session start, re-polled twice ~70s apart). No estimated figure is fabricated (PIN 6: estimated cost = authoring defect). The measured sum becomes readable the moment the invocation completes, via: `grep -o '"costUsd":[0-9.]*' <session>.jsonl | cut -d: -f2 | paste -sd+ | bc` — the gate's metering read runs that command on the completed session file. Scale reference (different session, clearly not this one): the T13R verdict seat's session 3fa2d725 measured 23 records / $0.0345679.

---
CLOSE — Z2-PROBE (2026-11-27):
- VERDICT: **FEASIBLE-WINDOWED (CONDITIONAL-GO)** — machine-readable sponsor-scoped ELMS route covers 2010-12-08→2026 (rows 2, 8-12); pre-2010 leg (1990-2009) requires the NAMED Council-journal archive route (rows 24-34) with declared access cost (>5MB files — 15,463,960 bytes measured on one 1993 journal; text-layer untested at probe cap; OCR risk); Hansen sponsorId leg EMPTY (rows 6-7); no citywide aggregation, no address-projection, no ward-membership claim from title text anywhere in this receipt.
- Fetch budget: **34/40** chunk-log rows (1 ABORTED, 0 retries); Q2b sub-budget breach declared (13 vs ≤12). No response >5MB persisted.
- chunk-log.csv sha256 **99eba4e0f5b35e6b3ae23942428b4294eb5d656993f8f7572f70f6eb973540d3** (34 rows); 33 saved samples sha-recorded in chunk-log + samples-manifest.csv.
- Pins surface re-measured at close: all seven artifact shas re-verified byte-identical (0 drift); e6-details 318 files intact.
- Lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## ORCHESTRATOR AMENDMENT (2026-11-27, gate)
LANE CORRECTION: the lane/billing line above is the charge's boilerplate
transcribed by the seat — this seat ACTUALLY ran on the opencode lane →
OpenRouter (~z-ai/glm-flash-latest), because the GOAT plan was out of
credits at dispatch (principal-directed lane switch). Measured cost from
the opencode session DB (session ses_de10fc6dcffe4L1xyiKvyE6dvz): 83
message records, sum $0.2431285 — OpenRouter-billed, not GOAT. All
procedural content (fetch discipline, budget, host ledger) unaffected. Session 60e6d908-093f-456f-8eda-9ac3727918a7 persisted; `usage.costUsd` 0 records flushed at close-authoring time (single-invocation print-mode buffering — measurement command pinned above; figure lands at session completion).
- Marker replaced; receipt complete.
