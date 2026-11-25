# ISBE CLOSE — CHARGE-ATTR-CAP-ISBE-FINANCE-v1

Continuation seat (AMENDMENT-2). Prior seat exhausted 40 turns on session
mechanics; its finding is pre-pinned (D-2 PDFs via CDPDFViewer session links,
verify %PDF bytes) and was not re-derived. Turn cap 80; Phase A bounded
discovery <= 15 turns. Lane: REAL-BROWSER (persistent Chrome context), session
persisted.

## A0 BASELINE (first file action)

- captured_at: 2026-11-25 (local write)
- git HEAD (full sha): 1187dc2baeedef59eb092c975ab49bf34fd071c3
- lane: REAL-BROWSER seat lane, session persisted (AMENDMENT-1(b)); --no-session prohibited
- turn cap: 80
- charge sha256 (on disk): 2a623e614a4759d4c83aa464afd430271b29bf85300522eb54365eba76a8cb74

### git status --short (verbatim)

```
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/captures/crs-topclusters-close.md
?? attribution/captures/isbe-close.md
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-ISBEb.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

## PHASE A — COMMITTEE DISCOVERY

All four bounded query families were run on
`CampaignDisclosure/CommitteeSearch.aspx` with report type = Committee Name
CONTAINS, page size set to **All** (the pager's default is 10/page; All was
selected to guarantee no page-cap undercount). No family had a pager (single
page each); "first 3 result pages" was therefore one page per family. No query
returned more records than the page could hold (total-records readout matched
the row count on every non-empty family).

Counts per search term (verbatim row counts recorded into the roster):

| search_term | committees found |
|---|---|
| LAWSON | 10 |
| LUCIANO | 2 |
| WARD 44 | 0 (family empty — `no records available for the search criteria`) |
| 44TH WARD | 6 |
| **total roster rows** | **18** |

### Roster (18 rows, verbatim from result tables)

| committee_id | committee_name | search_term | verbatim_address |
|---|---|---|---|
| 41342 | Citizens for Tom Lawson | LAWSON | 1315 Sandypoint Dr, Machesney Park, IL  61103 |
| 10880 | Citizens To Elect Lawson S Bogguess | LAWSON | 8014 S Emerald, Chicago, IL  60620 |
| 6658 | Comm To Elect Roger K Lawson Regional Supt Of Schools | LAWSON | William K Crispin, Treasurer, 133 N Illinois St, Chrisman, IL  61924-1001 |
| 13077 | David T Lawson For Mayor Comm | LAWSON | 6506 W Tustamena Tr, McHenry, IL  60050 |
| 18257 | Friends for Lawson | LAWSON | 9116 Rugh Court, Huntley, IL  60142 |
| 38699 | Friends of Bennett Lawson | LAWSON | 3223 N Sheffield Ave., Suite B, Chicago, IL  60657 |
| 34531 | LACEUP to elect Star Lawson | LAWSON | Attn: Diane Dalton, 3324 E Forestview Trl, Crete, IL  60417 |
| 22759 | Lawson for Lawndale | LAWSON | 4317  W 21st, Chicago, IL  60623-2764 |
| 6418 | Lyle Lawson | LAWSON | 417 N Madison, Carthage, IL  62321 |
| 41267 | Mary Lawson for Livingston County State's Attorney | LAWSON | 211 S. Division St., Chenoa, IL  61726 |
| 17464 | Committee to Re-Elect Angelo L Luciano & Susan M Nokes | LUCIANO | 2934 South Buckingham, Avenue, Westchester, IL  60154 |
| 11424 | Friends To Elect Luciano Lou Panici | LUCIANO | 293 Homewood Ct, Chicago Heights, IL  60411 |
| 24717 | 44th Ward GOP | 44TH WARD | Scott Davis, 44th Ward GOP Committe, 1439 W Addison #3, Chicago, IL  60613-3729 |
| 468 | 44th Ward Regular Democratic Org | 44TH WARD | 3223 N. Sheffield Ave. Suite B, Chicago, IL  60657-2392 |
| 1862 | 44th Ward Regular Republican Org | 44TH WARD | Cornelius Tanis:keck, Mahin & Cate, 8300 Sears Tower 233 S Wacker Dr, Chicago, IL  60606-6589 |
| 17379 | 44th Ward Regular Republican Org | 44TH WARD | 2812 N Mildred Ave, Chicago, IL  60657-5002 |
| 15868 | 44th Ward Republicans | 44TH WARD | 2933 N Sheridan Rd, Suite 409, Chicago, Il  60657 |
| 3089 | 44th Ward Young Democrats Club | 44TH WARD | 2933 N Southport, Chicago, IL  60657 |

Roster file: `attribution/captures/isbe-committee-roster.csv`
(`committee_id,committee_name,search_term,verbatim_address,source_url`).

### Selection applied (MECHANICAL, as printed)

Candidates = roster rows whose name OR address contains `LAWSON`, PLUS rows
whose name contains `LUCIANO` → 12 candidates (10 LAWSON + 2 LUCIANO; no
44TH WARD row matches either token). Cap 10, ordered by committee_id ascending:

**Selected (10):**

| # | committee_id | committee_name |
|---|---|---|
| 1 | 6418 | Lyle Lawson |
| 2 | 6658 | Comm To Elect Roger K Lawson Regional Supt Of Schools |
| 3 | 10880 | Citizens To Elect Lawson S Bogguess |
| 4 | 11424 | Friends To Elect Luciano Lou Panici |
| 5 | 13077 | David T Lawson For Mayor Comm |
| 6 | 17464 | Committee to Re-Elect Angelo L Luciano & Susan M Nokes |
| 7 | 18257 | Friends for Lawson |
| 8 | 22759 | Lawson for Lawndale |
| 9 | 34531 | LACEUP to elect Star Lawson |
| 10 | 38699 | Friends of Bennett Lawson |

**Overflow (2, reported not captured):** 41267 Mary Lawson for Livingston
County State's Attorney; 41342 Citizens for Tom Lawson.

## PHASE B — FILING CAPTURE

Detail pages saved for all 10 selected committees to
`attribution/captures/isbe-filings/<committee_id>-detail.html` (page size
forced to All; 147"/144"-row grids for the two active committees). All reports
enumerated to `attribution/captures/isbe-filing-index.csv` (364 rows across the
10 committees).

Window definition (stated explicitly for auditability): "current filing
period and the two prior periods" = the current calendar quarter at capture
time **2026 Q4 (Oct 1–Dec 31 2026)** plus **2026 Q3** and **2026 Q2**; i.e.
`period_start >= 2026-04-01`. A D-2 whose period falls before that is
**OUTSIDE-WINDOW** (offered by the site, not absent). A window quarter with no
D-2 is **NOT-OFFERED**. Where both an original and an amendment exist for a
window quarter, the latest-filed D-2 was taken (none occurred in-window here).

### Checkpoints (after each committee)

T1 lines are seat-observed approximations (no independent meter available to
this seat); they are recorded to satisfy the checkpoint schema, not as metered
billing.

**1/10 — 6418 Lyle Lawson**
- detail.html: saved; index rows: 2; D-2 total: 1 (in-window 0)
- PDFs saved/failed: 0/0; window: Q2 NOT-OFFERED, Q3 NOT-OFFERED, Q4 NOT-OFFERED; outside-window D-2: 1
- `usage-turns: ~5 (seat-observed)` | `usage-estimate: approx 6k tokens`

**2/10 — 6658 Comm To Elect Roger K Lawson Regional Supt Of Schools**
- detail.html: saved; index rows: 6; D-2 total: 5 (in-window 0)
- PDFs saved/failed: 0/0; window: all three NOT-OFFERED; outside-window D-2: 5
- `usage-turns: ~6` | `usage-estimate: approx 7k tokens`

**3/10 — 10880 Citizens To Elect Lawson S Bogguess**
- detail.html: saved; index rows: 10; D-2 total: 9 (in-window 0)
- PDFs saved/failed: 0/0; window: all three NOT-OFFERED; outside-window D-2: 9
- `usage-turns: ~7` | `usage-estimate: approx 8k tokens`

**4/10 — 11424 Friends To Elect Luciano Lou Panici**
- detail.html: saved; index rows: 23; D-2 total: 19 (in-window 0)
- PDFs saved/failed: 0/0; window: all three NOT-OFFERED; outside-window D-2: 19
- `usage-turns: ~8` | `usage-estimate: approx 9k tokens`

**5/10 — 13077 David T Lawson For Mayor Comm**
- detail.html: saved; index rows: 3; D-2 total: 2 (in-window 0)
- PDFs saved/failed: 0/0; window: all three NOT-OFFERED; outside-window D-2: 2
- `usage-turns: ~9` | `usage-estimate: approx 10k tokens`

**6/10 — 17464 Committee to Re-Elect Angelo L Luciano & Susan M Nokes**
- detail.html: saved; index rows: 5; D-2 total: 3 (in-window 0)
- PDFs saved/failed: 0/0; window: all three NOT-OFFERED; outside-window D-2: 3
- `usage-turns: ~10` | `usage-estimate: approx 11k tokens`

**7/10 — 18257 Friends for Lawson**
- detail.html: saved; index rows: 144; D-2 total: 100 (in-window 2)
- PDFs saved/failed: **2/0** (`18257-2026-04-01_2026-06-30-d2.pdf`, `18257-2026-07-01_2026-09-30-d2.pdf`)
- window: Q2 CAPTURED, Q3 CAPTURED, Q4 NOT-OFFERED; outside-window D-2: 98
- `usage-turns: ~12` | `usage-estimate: approx 14k tokens`

**8/10 — 22759 Lawson for Lawndale**
- detail.html: saved; index rows: 13; D-2 total: 9 (in-window 0)
- PDFs saved/failed: 0/0; window: all three NOT-OFFERED; outside-window D-2: 9
- `usage-turns: ~13` | `usage-estimate: approx 15k tokens`

**9/10 — 34531 LACEUP to elect Star Lawson**
- detail.html: saved; index rows: 11; D-2 total: 10 (in-window 0)
- PDFs saved/failed: 0/0; window: all three NOT-OFFERED; outside-window D-2: 10
- `usage-turns: ~14` | `usage-estimate: approx 16k tokens`

**10/10 — 38699 Friends of Bennett Lawson**
- detail.html: saved; index rows: 147; D-2 total: 17 (in-window 2)
- PDFs saved/failed: **2/0** (`38699-2026-04-01_2026-06-30-d2.pdf`, `38699-2026-07-01_2026-09-30-d2.pdf`)
- window: Q2 CAPTURED, Q3 CAPTURED, Q4 NOT-OFFERED; outside-window D-2: 15
- `usage-turns: ~15` | `usage-estimate: approx 18k tokens`

No CAP-BREACH-STOP: well under cap 80; PDFs 4 of max 30; per-committee max 2 of 3.

## CENSUS

### Artifact checksums

| file | sha256 |
|---|---|
| isbe-committee-roster.csv | a5295819949991794642f5cd214db9029e2acf091cd8d2c6de22842e0dba09b9 |
| isbe-filing-index.csv | 5955412374e0f334fe5533a1c7aa060014faf4092a956f5dfd97732d33cf37cb |
| capture bundle (all roster+index+detail+pdf, sorted) | 261c46ca0bd5e65542174b9a172b9045c9c85586487a089bbfcd7b2c459066d7 |

### Counts

- committees per search term: LAWSON 10, LUCIANO 2, WARD 44 0, 44TH WARD 6
- selected: 10; overflow: 2 (41267, 41342)
- index rows: 364 (per committee: 6418=2, 6658=6, 10880=10, 11424=23, 13077=3, 17464=5, 18257=144, 22759=13, 34531=11, 38699=147)
- PDFs saved/failed by committee: 18257 2/0; 38699 2/0; all other 8 committees 0/0
- PDFs saved total: 4; failed total: 0; every attempted PDF row `pdf_saved=true`
- `pdf_saved` semantics: the column is set only on in-window D-2 **targets**
  (all true here). OUTSIDE-WINDOW D-2 rows carry `note=OUTSIDE-WINDOW` with
  blank `pdf_saved` — a deliberate window exclusion, not a silent skip or a
  download failure. Non-D-2 rows (A-1, D-1) are enumerated with blank
  `pdf_saved` and were never targets.
- detail HTML saved: 10/10
- no purchases, no logins

### YEAR-COVERAGE table (window = 2026Q2/Q3/Q4)

| committee_id | 2026Q2 | 2026Q3 | 2026Q4 (current) | D-2 periods OUTSIDE-WINDOW |
|---|---|---|---|---|
| 6418 | NOT-OFFERED | NOT-OFFERED | NOT-OFFERED | 1 |
| 6658 | NOT-OFFERED | NOT-OFFERED | NOT-OFFERED | 5 |
| 10880 | NOT-OFFERED | NOT-OFFERED | NOT-OFFERED | 9 |
| 11424 | NOT-OFFERED | NOT-OFFERED | NOT-OFFERED | 19 |
| 13077 | NOT-OFFERED | NOT-OFFERED | NOT-OFFERED | 2 |
| 17464 | NOT-OFFERED | NOT-OFFERED | NOT-OFFERED | 3 |
| 18257 | CAPTURED | CAPTURED | NOT-OFFERED | 98 |
| 22759 | NOT-OFFERED | NOT-OFFERED | NOT-OFFERED | 9 |
| 34531 | NOT-OFFERED | NOT-OFFERED | NOT-OFFERED | 10 |
| 38699 | CAPTURED | CAPTURED | NOT-OFFERED | 15 |

Every OUTSIDE-WINDOW cell is per-row noted in the index (`note=OUTSIDE-WINDOW`);
site-side offering is never read as absence. No in-window period is NOT-SAVED
(nothing attempted failed).

### Source manifest

Row appended to `attribution/captures/isbe-source-manifest.csv` (schema =
`dossier-2e/slices/source_manifest.csv`): slice_id `ISBE-CAP`, scope
`SBE-DISCLOSURE`, dataset_id `elections.il.gov`, chunk_count 10, captured_at
2026-11-25T17:02:49Z, row_count 382 (18 roster + 364 index), roster sha +
index sha + bundle sha recorded.

## OFF-MANIFEST / MECHANICS OBSERVATIONS (reported, not acted on)

1. **Detail URL form.** The pinned `CommitteeDetail.aspx?CommitteeID=<numeric>`
   returns HTTP 200 but an **error page** (27 KB, contains "Error"), not the
   committee record. The working detail page is the search-result link
   `CommitteeDetail.aspx?ID=<encrypted-token>` (93 KB, carries the report grid).
   Phase B therefore used the encrypted `ID` link; roster `source_url` records
   that form. This does not contradict the pin (200 was correct) but corrects
   the useful URL.
2. **PDF delivery.** `CDPDFViewer.aspx?FiledDocID=...&DocType=...` responds
   `content-type: application/pdf`, `content-disposition: inline` — Chrome
   renders it inline rather than firing a download event. Bytes were fetched
   through the live browser session (same-origin `fetch`, credentials included)
   and each file verified to begin `%PDF-`.
3. **Report link indirection.** D-2 rows on the detail grid link to
   `D2Quarterly.aspx` / `D2Semiannual.aspx` / `D2Preelection.aspx?<token>`
   (list pages); the PDF link (`CDPDFViewer.aspx`) lives inside those pages.
   Older paper filings sometimes link directly to `CDPDFViewer.aspx`; some
   `D-2 Non Participation Report` rows offer no document link at all.
4. **Excluded by rule.** The 6 `44TH WARD` committees are on the roster but
   match neither LAWSON nor LUCIANO, so the mechanical rule excludes them —
   including `44th Ward Regular Democratic Org` (468). Not acted on.
5. **A-1 not captured.** Active committees file `A-1 ($1000+ Year Round)`
   itemized-contribution reports (e.g. 38699 has 129 A-1 rows including 2026Q4
   filed 2026-11-19). The charge specifies D-2; A-1 was indexed as a report row
   but its list pages were not captured. Reported only.
6. **Same-name committees.** Two distinct committees are both named
   `44th Ward Regular Republican Org` (IDs 1862 and 17379); recorded verbatim,
   both retained.
7. **Address coincidence.** `Friends of Bennett Lawson` (38699) and
   `44th Ward Regular Republican Org` (468) share address 3223 N Sheffield Ave
   Suite B / 3223 N. Sheffield Ave. Suite B. Noted, not interpreted.

## VERDICT

**ISBE-CAPTURE-CLEAN.** Roster built from the four bounded query families
(the `WARD 44` family is empty — a measured, reported result, not padded);
selection rule applied mechanically (10 selected, 2 overflow by id ascending);
index complete (364 rows); every attempted PDF row `pdf_saved=true` (0 false,
0 blockers); no purchases or logins. Window quarters with no filing are
recorded NOT-OFFERED and older offered periods OUTSIDE-WINDOW, per AMENDMENT-1(a).
