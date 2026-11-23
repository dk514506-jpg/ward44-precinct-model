# S2 SCOUT — Precinct-level election returns for Ward 44

Scout mode: READ-ONLY. No data file was retained. Verification below is by
metadata, `$limit`/byte-range probes, row counts on streamed responses, and
catalog reads. All probes executed 2026-11-23.

Facts taken as given from Stage 1: Ward 44 = 21 precincts (keys 44001-44021)
under the 2023-2024 geometry (`6piy-vbxa`); 41 legacy precincts
(44001-44041) under 2013-2022 geometry (`nvke-umup`).

**Probe caveat (recorded for the charter's cost/provenance discipline).**
`results.chicagoelections.gov/results/DetailExport.txt` ignores a negative
HTTP Range and returned the full 73,931,339-byte body once. The buffer was
deleted immediately; only its head bytes, line counts, and `grep -c` counts
were used. No rows were folded, sampled, or retained. Everything else below
is a header, a short range, a streamed line count, or a metadata read.

---

## Status summary

| # | Election | Verdict | Best source | Precinct-level? | Format |
|---|---|---|---|---|---|
| 1 | Feb 28 2023 municipal general (W44 alderman + mayor) | **CONFIRMED** | Chicago Elections Archive CSV; official BoE proclamation PDF | Yes (21 W44 rows; 1,291 citywide) | CSV (gzip on wire); PDF |
| 2 | Apr 4 2023 mayoral runoff | **CONFIRMED** | Chicago Elections Archive CSV; official BoE proclamation PDF | Yes (1,291 citywide) | CSV (gzip); PDF |
| 3a | Mar 19 2024 presidential primary (offices) | **CONFIRMED** | ISBE per-authority CSV | Yes ("Ward 01 Precinct 01") | CSV |
| 3b | Mar 19 2024 Bring Chicago Home | **CONFIRMED (interactive/PDF)** | BoE 2024 NON results page + official proclamation; Treasurer Tableau maps | Yes (form selector; 1,291/1,291) | HTML form POST; PDF; Tableau |
| 3c | Mar 19 2024 income-tax advisory | **NOT FOUND** | — | — | — |
| 4 | Nov 5 2024 general | **CONFIRMED** | ISBE per-authority CSV; official BoE proclamation | Yes | CSV; PDF |
| 5 | Nov 3 2026 general + six city/CPS questions | **CONFIRMED (unofficial)** | BoE ENR DetailExport / per-election page | Yes (2,582 rows per Yes/No question = 1,291 x 2) | fixed-width text; HTML |
| 5b | Official Nov 2026 proclamation | **GAP** | not yet posted (results still "Unofficial") | — | — |
| 6 | Feb 26 2019 municipal (Tunney races) | **CONFIRMED** | Chicago Elections Archive CSV; official BoE proclamation | Yes (41 legacy W44 rows) | CSV (gzip); PDF |
| 7 | Nov 2026 school board | **CONFIRMED — same ballot file** | BoE ENR DetailExport / per-election page | Yes | fixed-width text; HTML |
| — | Cook County Clerk precinct canvasses | **GAP for W44** | suburban Cook only, explicitly excludes Chicago | No | XLSX |
| — | Chicago Data Portal election returns | **GAP** | no returns datasets in catalog | — | — |
| — | ISBE Nov 2026 general | **GAP (not posted)** | dropdown tops out at 2026 GP | — | — |

---

## 1. Feb 28 2023 municipal general — CONFIRMED

**Official (PDF, precinct-level tabulation).**
- `https://app.chicagoelections.gov/documents/proclamations/Proc-2023-02-28.pdf`
  → HTTP 206, `application/pdf`, magic `%PDF-1.6`. Title: *"TABULATED STATEMENT
  OF THE RETURNS ... HELD IN EACH OF THE PRECINCTS IN ALL THE WARDS"*.
- Alternate long-form name:
  `https://app.chicagoelections.gov/documents/general/Proclamation%20of%20Final%20Results%20for%20the%20February%2028%2C%202023%20Municipal%20Election.pdf`
  → HTTP 206, `application/pdf`, `%PDF-1.7`.
- BoE results page: `https://chicagoelections.gov/elections/results/241`
  (contest/ward/precinct selectors; official summary preview `.../media/421`).

**Machine-readable (CSV).** Chicago Elections Archive, election key **241**:
- 44th Ward Alderperson (race **57**):
  `https://chicago-elections-archive.us-east-1.linodeobjects.com/results/241/57.csv`
- Mayor (race **11**):
  `https://chicago-elections-archive.us-east-1.linodeobjects.com/results/241/11.csv`

Probe evidence:
```
241/57.csv  HTTP 206, text/csv (gzip on wire); streamed line count = 22
  header: id,ward,precinct,registered,ballots,total,BENNETT R. LAWSON,BENNETT R. LAWSON Percent
  rows:   44001,44,1,,,561,561,100.0  ... /  44021 (21 Ward-44 precincts)
241/11.csv  streamed line count = 1292  (1,291 precincts + header)
  header: id,ward,precinct,registered,ballots,total,<candidate>,...,<candidate> Percent
```

**Precinct-level?** Yes. The 44th Ward file is exactly the 21 current Ward 44
precincts. The mayoral file is all 1,291 city precincts, keyed `id` +
`ward` + `precinct`.

---

## 2. Apr 4 2023 mayoral runoff — CONFIRMED

**Official (PDF).**
- `https://app.chicagoelections.gov/documents/proclamations/Proc-2023-04-04.pdf`
  → HTTP 206, `application/pdf`, `%PDF-1.7`.
- BoE results page: `https://chicagoelections.gov/elections/results/242`
  (official summary preview `.../media/424`).

**Machine-readable (CSV).** Archive election key **242**, Mayor race **11**:
- `https://chicago-elections-archive.us-east-1.linodeobjects.com/results/242/11.csv`
  → HTTP 206, gzip CSV; streamed line count **1292** (1,291 + header).
  Header: `id,ward,precinct,registered,ballots,total,BRANDON JOHNSON,PAUL VALLAS,...`
  First row: `01001,1,1,,,779,533,246,68.42,31.58`.

**Coverage note.** W44 had **no aldermanic runoff** (Lawson won outright), so
the only Ward-44 contest in this election is the citywide mayoral race. The
archive labels this election `4/3/23`; the BoE page and proclamation say
**April 4, 2023**. Treat the archive date as a display typo.

---

## 3. Mar 19 2024 primary — CONFIRMED in parts

### 3a. Presidential primary + all offices — ISBE per-authority CSV

Election id **65** = `2024 GENERAL PRIMARY` in ISBE's dropdown.

```
https://www.elections.il.gov/Downloads/ElectionOperations/ElectionResults/65/65-105-CITY%20OF%20CHICAGO-COOK-2024GP.csv
```
Probe: HTTP 206, `application/octet-stream`; streamed until first match:
```
"105","0","CITY OF CHICAGO","100","JOSEPH R BIDEN JR","120","PRESIDENT","Ward 01 Precinct 01","1427","11","Democratic","309"
```
Header (from a 601-byte range probe):
```
"JurisdictionID","JurisContainerID","JurisName","EISCandidateID","CandidateName",
"EISContestID","ContestName","PrecinctName","Registration","EISPartyID","PartyName","VoteCount"
```
- **Precinct-level?** Yes — `PrecinctName` is `Ward NN Precinct NN`, one row per
  precinct per candidate, with `Registration` and `VoteCount`.
- **Coverage:** federal, state, county, judicial, ward committeeperson.
- **Does NOT include** Chicago local referenda. A tail (last 60 KB) probe found
  no `BRING` / `TRANSFER TAX` / `INCOME` strings.

### 3b. Bring Chicago Home — CONFIRMED, but not via ISBE

- BoE 2024 nonpartisan results page: `https://chicagoelections.gov/elections/results/208`
  (contest/ward/precinct selectors; precinct-level display). The form fields
  `contest`/`ward`/`precinct` were verified on the 2026 page, which uses the
  same Drupal results template; `/208` itself was read as rendered text, not
  submitted.
- Official proclamation: `https://www.chicagoelections.gov/media/834`
  → redirects to
  `https://cboeprod.blob.core.usgovcloudapi.net/prod/2024-04/Proc-2024-03-19_0.pdf`
  (HTTP 200, `application/pdf`, 30 pages, official).
  The canvass names the question **"Amending the Real Estate Transfer Tax"**
  and reports: `1291 of 1291 precincts reported — Yes 169,492 (47.83%) /
  No 184,890 (52.17%)`. The document title states tabulation
  *"in each of the precincts in all of the wards"*.
- Cook County Treasurer precinct maps: see section 8.

### 3c. Income-tax advisory question — NOT FOUND

The official March 19, 2024 canvass lists the citywide referendum (BCH) plus
only ward-specific questions: South Shore CBA (W07), new police districts
(W13/W23), 25th Ward property-tax assistance, 13th Police District reopening
(W36), Lakefront National Park (W49). **No income-tax advisory question
appears on the Chicago ballot.** This may be a brief/manifest conflation with
the 2026 millionaire-surplus advisory (section 5, contest 207).

---

## 4. Nov 5 2024 general — CONFIRMED

**Machine-readable (CSV).** ISBE election id **66** = `2024 GENERAL ELECTION`:
```
https://www.elections.il.gov/Downloads/ElectionOperations/ElectionResults/66/66-105-CITY%20OF%20CHICAGO-COOK-2024GE.csv
```
Probe: HTTP 206; streamed until first match:
```
"105","0","CITY OF CHICAGO","3405","Kamala D. Harris","120","PRESIDENT AND VICE PRESIDENT","Ward 01 Precinct 01","1409","11","Democratic","1009"
```
Same 12-column schema as 3a. Precinct-level for all Chicago contests.

**Official (PDF).**
- `https://cboeprod.blob.core.usgovcloudapi.net/prod/2024-11/Proc-2024-11-05.pdf`
  → HTTP 206, `application/pdf`, `%PDF-1.6`.
- BoE results page: `https://chicagoelections.gov/elections/results/41`
  (official summary preview `.../media/1337`).

**Cook County Clerk is NOT a W44 source.** Its precinct canvasses are
suburban-only; see section 9.

---

## 5. Nov 3 2026 general — CONFIRMED (unofficial), precinct-level

The BoE election-night reporting (ENR) site is the current election:
`https://results.chicagoelections.gov/`

### 5a. Bulk machine-readable endpoint — fixed-width text

```
https://results.chicagoelections.gov/results/DetailExport.txt
```
Probe: HTTP 206, `text/plain`; **73,931,339 bytes**. Head 1,500-byte range:
```
1000000000000001000000142601015Totals ... Ward 01 Precinct 01 ... 01
1000000000000002000000144201027Totals ... Ward 01 Precinct 02 ... 01
```
Rows are **fixed-width**, not CSV. Each row carries a contest/candidate (or
`Totals`), an option (`Yes`/`No` or candidate name), and the precinct label
`Ward NN Precinct NN`. Turnout rows carry registration and ballots.

Question-level coverage, measured by `grep -c` on the full body:
```
Restart Chicago Gunshot Detection                     2582   (= 1,291 precincts x Yes/No)
The Cook County Millionaire Amendment for Property Tax Relief  2582
ADVISORY QUESTION REGARDING MILLIONAIRES SURCHARGE    2582
ADVISORY QUESTION REGARDING CHICAGO LAND OWNERS       2582
Board of Education (all school-board contests)       10678
President, Board of Education                         5164
```
Also available:
- `https://results.chicagoelections.gov/results/SummaryExport.txt`
  → HTTP 200, `text/plain`, **103,574 bytes**. Fixed-width citywide totals by
  contest; **not precinct-level**.
- `https://results.chicagoelections.gov/results/Summary%20Report%20(2%20Column).pdf`
  → HTTP 200, `application/pdf`, 47,463 bytes. Citywide summary, "Unofficial
  Results".
- `https://results.chicagoelections.gov/results/ElectionSummary.html`
  (HTML; Cloudflare 403 to curl; indexed content shows 1,291/1,291 precincts).

### 5b. Per-election, precinct-addressable page

`https://chicagoelections.gov/elections/results/42` (2026 General Election).
The page contains a real Drupal form:
```
<form action="/elections/results/42" method="post" id="election-results-form">
  <select name="contest"> ... 220 options ...
  <select name="ward">    ALL   (values populated client-side)
  <select name="precinct">ALL   (values populated client-side)
```
So a precinct query is `POST https://chicagoelections.gov/elections/results/42`
with `contest`, `ward`, `precinct`. (Form structure and field names confirmed;
an actual POST was not executed in this scout pass.)

### 5c. The five brief measures, mapped to official 2026 contest ids

Official labels (contest option values from the page):

| Brief name | Official contest label | id |
|---|---|---|
| Vacant-property charge | `ADVISORY QUESTION REGARDING CHICAGO LAND OWNERS` | **208** |
| ICE-cost compensation | `Chicago Cost Recovery from Midway Blitz` | **206** |
| Gunshot technology | `Restart Chicago Gunshot Detection` | **204** |
| Millionaire surcharge to fund schools | `ADVISORY QUESTION REGARDING MILLIONAIRES SURCHARGE` | **207** |
| IL millionaire surcharge advisory | `The Cook County Millionaire Amendment for Property Tax Relief` | **203** |
| *(sixth city/CPS question, off-brief)* | `Permanent Chicago Festival Space` | **205** |

All five brief measures (and the sixth) are in `DetailExport.txt` at all
1,291 precincts. Mapping is by official label; the exact ballot-question text
must be resolved at Stage 3 per charter rule 4.

Note: `manifests/` currently contains only stage-1 and stage-1b, so the five
brief names came from the seat brief, not from a manifest. The table above is
the candidate mapping, not yet a confirmed nickname resolution.

### 5d. Official proclamation — GAP

Probed `https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-11/Proc-2026-11-03.pdf`,
`.../2026-12/Proc-2026-11-03.pdf`, and `...-Final.pdf` — all HTTP 404.
As of 2026-11-23 the ENR page still says **"Unofficial Results"** (100% of
precincts reported). Stage 2 should treat the 2026 figures as unofficial until
the proclamation appears.

---

## 6. Feb 26 2019 municipal (Tunney races) — CONFIRMED, LEGACY

**Machine-readable (CSV).** Archive election key **210**:
- 44th Ward Alderman (race **56**):
  `https://chicago-elections-archive.us-east-1.linodeobjects.com/results/210/56.csv`
- Mayor (race **9**):
  `https://chicago-elections-archive.us-east-1.linodeobjects.com/results/210/9.csv`

Probe: `210/56.csv` HTTP 206, gzip CSV; streamed line count **42** (41 legacy
Ward-44 precincts + header). Header:
```
id,ward,precinct,registered,ballots,total,TOM TUNNEY,AUSTIN BAIDAS,ELIZABETH SHYDLOWSKI,... Percent
```
First rows: `44001,44,1,...`, `44002,44,2,...` … through `44041`.
Runoff page: election key **220** (`2019 Municipal Runoffs`, April 2, 2019).

**Official (PDF).**
- `https://app.chicagoelections.gov/documents/proclamations/Proc-2019-02-26.pdf`
  → HTTP 206, `application/pdf`, `%PDF-1.6`.
- `https://app.chicagoelections.gov/documents/proclamations/Proc-2019-04-02.pdf`
  → HTTP 206, `application/pdf`, `%PDF-1.6`.
- BoE pages: `/elections/results/210` and `/elections/results/220`.

**Legacy flag.** 41 keys (44001-44041), old geography. Never join to current
`ward_precinct` without the Stage 1b crosswalk.

---

## 7. Nov 2026 school board — CONFIRMED, same ballot file

The 2026 general results form lists Chicago school-board contests alongside
the city questions:
- `121` — `President, Board of Education`
- `122`-`141` — `Member, Board of Education, Subdistrict 1A` through `10B`

`DetailExport.txt` contains `President, Board of Education` (5,164 option rows)
and the subdistrict contests (`Board of Education` total 10,678). These are on
the **same** 2026 general ballot file as the measures — no separate file is
needed.

---

## 8. Cook County Treasurer referendum portal — CONFIRMED portal, no direct file

The Treasurer's referendum data page embeds Tableau:
- 2020-2024: `https://www.cookcountytreasurer.com/thefewdecideforthemanyviewthedata.aspx`
  → Tableau view
  `https://public.tableau.com/views/CookCountyReferenda/CookCountyReferenda2020-2023`
- 2020-2025 (includes **precinct-level 2024 referendum maps**):
  `https://www.cookcountytreasurer.com/voterturnout2024viewthedata.aspx`
  → Tableau view
  `https://public.tableau.com/views/CookCountyReferendums2020to2024_17425068507040/PastReferendums`

Page text: *"Tabs display ... precinct-level 2024 referendum maps ... Each page
has a download button."* The maps are interactive Tableau; there is **no
stable direct CSV/GeoJSON URL** exposed. Verdict: CONFIRMED as a precinct-level
**view**, GAP as a machine-readable endpoint. The official BoE canvass (3b)
is the cleaner authority for BCH.

---

## 9. Cook County Clerk precinct canvasses — files CONFIRMED, W44 coverage GAP

Files (all HTTP 206, `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`,
ZIP magic `504b0304`):

| Election | URL |
|---|---|
| Mar 17 2026 primary | `.../2026-04/precinct-canvass_20260407132729785.xlsx` |
| Nov 5 2024 general | `.../2026-01/precinct-canvass_20241105.xlsx` |
| Mar 19 2024 primary | `.../2026-01/precinct-canvass---031924.xlsx` |
| Apr 4 2023 | `.../2026-01/precinct-canvass_20230404.xlsx` |
| Feb 28 2023 | `.../2026-01/precinct-canvass---022823.xlsx` |

(base host `https://www.cookcountyclerkil.gov/sites/default/files/`; index page
`https://www.cookcountyclerkil.gov/elections/results-and-election-data/election-data/precinct-canvasses`)

**They do not cover City of Chicago precincts.** Three independent confirmations:
1. Cook County open-data description for the Clerk's precinct layer:
   *"Not included are the City of Chicago Election Precincts which are
   maintained by the Chicago Board Of Elections."*
2. The Clerk's results apps are titled *"Suburban Cook County Election
   Results"* and link *"City of Chicago results are available here."*
3. The Nov 2026 suburban results page reports **1,430 precincts**; Chicago
   alone has **1,291**, so these are disjoint sets.

Verdict for W44: **GAP** — use BoE/ISBE, not the Clerk canvass.

---

## 10. Illinois State Board of Elections — CONFIRMED for state-run elections

Index: `https://elections.il.gov/electionoperations/DownloadVoteTotals.aspx`
and `https://www.elections.il.gov/electionoperations/votetotalsearch.aspx`.

Election-id map (from the dropdown):
```
69  2026 GENERAL PRIMARY
68  2025 CONSOLIDATED ELECTION
66  2024 GENERAL ELECTION
65  2024 GENERAL PRIMARY
64  2023 CONSOLIDATED ELECTION
62  2022 GENERAL ELECTION
61  2022 GENERAL PRIMARY
58  2020 GENERAL ELECTION
55  2019 CONSOLIDATED ELECTION
...
```
Chicago file URL pattern:
```
https://www.elections.il.gov/Downloads/ElectionOperations/ElectionResults/{id}/{id}-105-CITY%20OF%20CHICAGO-COOK-{CODE}.csv
```
(`105` = City of Chicago jurisdiction; `CODE` = `2024GP`, `2024GE`, `2026GP`, …)

Confirmed:
- **2024 GP** (id 65) → HTTP 206, precinct-level, includes `PRESIDENT`.
- **2024 GE** (id 66) → HTTP 206, precinct-level, includes `PRESIDENT AND VICE PRESIDENT`.
- **2026 GP** (id 69) → HTTP 206, precinct-level (sample row `Ward 06 Precinct 21`).

Not available:
- **2023 Consolidated** (id 64) Chicago file → HTTP 404.
- **2019 Consolidated** (id 55) Chicago file → HTTP 404.
- **2026 General** → no dropdown entry; ids 70/71 with `2026GE`/`2026G` → HTTP 404.
  ISBE's precinct database has not posted the Nov 2026 general as of this probe.

---

## 11. Chicago Data Portal — GAP for returns

Socrata catalog (`https://api.us.socrata.com/api/catalog/v1?domains=data.cityofchicago.org&q=...`):
- `q=election` → 35 hits, all boundaries / green roofs / LSC districts / surveys.
- `q=election%20results` → 7 hits, none are election returns.
- `q=precinct%20results` → 1 hit (`v6vf-nfxy`, 311 Service Requests).

The portal publishes **geometry only** (`6piy-vbxa`, `i8fv-xe4b`, `nvke-umup`,
`p293-wvbd`); no Chicago election-returns dataset exists in the catalog.
Verdict: **GAP**.

---

## 12. Chicago Elections Archive — CONFIRMED secondary source

`https://chicagoelectionsarchive.org/` — open-source (MIT) volunteer project,
data at `https://chicago-elections-archive.us-east-1.linodeobjects.com/`.
It documents known data issues (turnout >100%, missing precincts) and is
derived from official results. Use for 2019/2023 CSV convenience and as a
cross-check; the BoE PDFs remain the authority.

Coverage found (metadata block on the election pages):
```
210  2019 Municipal General   2/26/2019   94 races
220  2019 Municipal Runoffs   4/2/2019    18 races
241  2023 Municipal General   2/28/2023   88 races
242  2023 Municipal Runoff    4/3/23*     16 races   (*display typo; really 4/4/2023)
230/240/250 2020 primaries   251 2020 General
252-255 2022 primaries       156 2022 General
```
**No 2024, 2025, or 2026 elections are present** (metadata stops at the 2023
runoff). Verdict: CONFIRMED for 2019/2023; GAP for 2024+.

Data URL patterns:
- results: `https://chicago-elections-archive.us-east-1.linodeobjects.com/results/{election}/{race}.csv`
- geometry: `https://chicago-elections-archive.us-east-1.linodeobjects.com/precincts-{vintage}.geojson`
  (`precincts-2019.geojson`, `precincts-2021.geojson`, `precincts-2023.geojson`
  all HTTP 206; gzip on wire).

CSV schema:
```
id,ward,precinct,registered,ballots,total,<candidate>,...,<candidate> Percent
```
- `id` = 5-digit zero-padded composite (`44001` = ward 44, precinct 01)
- `ward` = unpadded (`44`)
- `precinct` = unpadded (`1`)
- 2023 files: 21 W44 rows; 2019 files: 41 W44 rows.

---

## 13. How precinct keys appear (measured)

| Source | Ward | Precinct | Composite key | Notes |
|---|---|---|---|---|
| ISBE CSV | embedded in `PrecinctName` | embedded | `Ward 01 Precinct 01` | zero-padded 2+2; no separate fields |
| BoE ENR `DetailExport.txt` | embedded | embedded | `Ward 01 Precinct 01` | fixed-width |
| BoE per-election form | `ward` field | `precinct` field | POST pair | option values populated client-side |
| Archive CSV (2019/2023) | `ward` = `44` | `precinct` = `1` | `id` = `44001` | precinct unpadded; id is ward*1000+pct |
| Geometry `6piy-vbxa` | `ward` (`"44.0"` in JSON) | `precinct` | `ward_precinct` = `44001` | S1 join warning stands |
| Legacy `nvke-umup` | `ward` = `"44"` | `precinct` = `"11"` | `full_text` = `44011` | 41 W44 precincts |

Ward 44 key inventory (unchanged): 2023-2024 and 2025- geometry = 21 keys
(44001-44021); legacy = 41 keys (44001-44041). Same key set does **not** mean
same geometry for the 2025 file (W44 pct 4/8 recut, per S1).

---

## 14. Off-list precinct turnout / registration / geometry (reported, not fetched)

| Resource | One line |
|---|---|
| ISBE per-authority CSV, ids 65/66/69 | `Registration` + `VoteCount` per `Ward NN Precinct NN` — precinct registration and ballots, no extra file needed. |
| BoE `results/DetailExport.txt` | Per-precinct `Totals` rows carry registration and ballots; same file as the 2026 returns. |
| BoE Turnout Maps | `https://chicagoelections.gov/districts-maps/turnout-maps` — HTML (403 to curl), precinct turnout maps. |
| BoE election-results archive index | `https://chicagoelections.gov/elections/results` — all elections 2000-present, with proclamation links. |
| ISBE Downloadable Vote Totals | `https://elections.il.gov/electionoperations/DownloadVoteTotals.aspx` — index of all per-election files. |
| Chicago Elections Archive geometry | `.../precincts-2019.geojson`, `...-2021.geojson`, `...-2023.geojson` — precinct geometry per election vintage (gzip). |
| Cook County Clerk registration statistics / street index | `https://www.cookcountyclerkil.gov/elections/results-and-election-data/election-data` — **suburban** registration stats. |
| Cook County Clerk turnout history | Same page — comparative suburban turnout, 35 years. |
| Clerk results apps | `results324.cookcountyclerkil.gov`, `results1124.cookcountyclerkil.gov`, `results1126.cookcountyclerkil.gov` — suburban interactive, precinct-searchable. |

---

## 15. Search trails for the GAPs

- **Chicago returns on Data Portal:** catalog queries `election`,
  `election results`, `precinct results` on `data.cityofchicago.org`; 35/7/1
  hits respectively, none are returns. No Socrata returns dataset.
- **ISBE 2026 general:** dropdown tops at `2026 GENERAL PRIMARY` (69); probed
  ids 70/71 with `2026GE`/`2026G` on the Chicago jurisdiction path — 404.
- **ISBE 2023/2019 municipal:** ids 64/55 Chicago files — 404 (municipal
  elections are not in ISBE consolidated files).
- **Clerk Chicago coverage:** county catalog description explicitly excludes
  City of Chicago; results apps say "Suburban Cook County"; 1,430 vs 1,291
  precinct count.
- **Treasurer direct file:** Tableau embed only; "download button" is a UI
  action, no stable CSV/GeoJSON URL.
- **2026 official proclamation:** `cboeprod .../2026-11/`, `.../2026-12/`
  variants — 404; ENR still "Unofficial".
- **2024 income-tax advisory:** absent from the official 2024 primary canvass
  contest list; only BCH + ward-specific questions.
- **Archive 2024+:** metadata block has no election with year >= 2024.

---

## 16. Implications for the Stage 2 manifest (not a retrieval)

1. **2019 / 2023:** archive CSVs are the cheap, tidy route (21/41 rows for
   W44; 1,291 for citywide mayor). Pair each with the official BoE PDF for
   provenance. Legacy-flag all 2019 rows.
2. **2024 GP / GE:** ISBE Chicago CSVs are the cleanest machine source
   (12-column, precinct-level, registration included). BCH is **not** in them;
   use BoE page 208 plus the 2024 proclamation, or the Treasurer Tableau.
3. **2026:** BoE `DetailExport.txt` (73.9 MB fixed-width) is the only bulk
   precinct source; alternatively POST the `/elections/results/42` form per
   contest/ward/precinct. It contains all six city/CPS questions and the
   school-board races. Record "UNOFFICIAL" until the proclamation posts.
4. **Do not use** Cook County Clerk canvasses for W44, and do not expect a
   Socrata returns dataset.
5. **Key discipline:** ISBE/BoE use `Ward NN Precinct NN`; archive uses
   `id`/`ward`/`precinct`. Normalize to the Stage 1 `ward_precinct` key
   (44001-44021 current; 44001-44041 legacy) and never join legacy silently.

S2-SCOUT-OK
