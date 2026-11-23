# STAGE 2d CENSUS — BCH 2024 per-precinct Yes/No via BoE results form (POST / download)

STATUS: COMPLETE. 21/21 Ward 44 precincts carry Yes/No; all cross-checks pass. Question-text
obligation discharged from secondary transcriptions with the official-source GAP declared (§6).

Seat: 2d (micro-continuation). Manifest: `manifests/stage-2d-manifest.md`. Network used only
against `chicagoelections.gov` (+ `app.chicagoelections.gov` mirror), the BoE blob host,
`chicagoballot.org`, and `bringchicagohome.org`.

**Provenance note (read first).** The data work was completed by the prior 2d seat, which died
at its 60-turn cap before writing this census; `logs/S2d.log` retains only a 240-byte, two-line
truncation tail (no recipe). The request recipe in §1 is therefore **transcribed from the
preserved response artifacts in `raw/stage-2d/`**, not re-derived by re-running any request.
No data was re-fetched, re-parsed, or altered for the Yes/No figures; the only new arithmetic
is the Stage 2b turnout agreement in §3 and the summary stats in §2.

---

## 1. Method / working request recipe

**Recovered from the saved artifacts (filenames encode the request dimensions):**

- Results page: `/elections/results/208` — the March 19, 2024 nonpartisan primary, as in the manifest.
- Contest id: **382** — the BCH question ("Amending the Real Estate Transfer Tax"). Encoded in
  `bch-208-contest382-citywide.xls` and `bch-208-contest382-ward44.xls`.
- Scope: ward **44**, precincts **1..21** (all of Ward 44).
- Two distinct exports were captured from the same page:
  1. a **contest export** (Yes/No by precinct) — citywide and ward-44 slices;
  2. a **turnout export** (`turnout-208-ward44.xls`) — registered/ballots by precinct.
- Response format: Excel 97-2003 (`.xls`, OLE2/BIFF8, "Untitled Spreadsheet"), i.e. the
  template's spreadsheet download. Files were converted to CSV locally with LibreOffice
  (`soffice --headless --convert-to csv`) for parsing; the `.xls` originals are preserved.

**Evidence artifacts (preserved, hashed):**

| file | bytes | sha256 |
|---|---|---|
| `raw/stage-2d/bch-208-contest382-citywide.xls` | 176,640 | `d61105134fffd1bc5c253685c0c16a236bf9e49ab5216a4ceecc84d8aa179a73` |
| `raw/stage-2d/bch-208-contest382-ward44.xls` | 7,168 | `b65d8f510eee075c5f635adb8b59c0a2190b3434854a28362cbaf32d33d85e2c` |
| `raw/stage-2d/turnout-208-ward44.xls` | 102,400 | `c4b30da963895c1f7189679ecca3bb6dd695ff4a3a8940d0a472ae9e3f6cabc5` |

**Example response round-trip (Ward 44, precinct 01 — retained artifact):**
```
Precinct,Total Voters,Yes,%,No,%
1,476,299,62.82%,177,37.18%
```
which produced CSV row `44,01,44001,1575,515,299,177` (registered/ballots merged from Stage 2b,
see §2/§5). `Total Voters` (476) = Yes+No on the question; `ballots` (515) = total ballots cast.

**Not recoverable:** the exact HTTP method/headers/POST body the prior seat used are not in the
truncated log and cannot be reconstructed without re-running requests (out of scope). The
artifact filenames and the manifest establish the page (`/208`), contest (`382`), ward (`44`)
and precinct range (`1..21`); the round-trip payload is evidenced by the saved `.xls`. This gap
is declared rather than fabricated — see §5(A).

---

## 2. Per-precinct table

Machine-readable source of record: **`tables/bch_2024_w44_post.csv`** (21 rows, §4).
Yes/No are verbatim from the contest export; `registered`/`ballots` are the Stage 2b turnout
columns (matching E3 exactly — §3). `export_tv` is the export's `Total Voters` (ballots on the
question); `undervotes = ballots − export_tv`.

| pct | registered | ballots | yes | no | export_tv | undervotes |
|---:|---:|---:|---:|---:|---:|---:|
| 01 | 1575 | 515 | 299 | 177 | 476 | 39 |
| 02 | 1226 | 426 | 140 | 262 | 402 | 24 |
| 03 | 1371 | 618 | 253 | 310 | 563 | 55 |
| 04 | 1837 | 793 | 269 | 434 | 703 | 90 |
| 05 | 1259 | 518 | 294 | 180 | 474 | 44 |
| 06 | 1262 | 440 | 209 | 202 | 411 | 29 |
| 07 | 1435 | 466 | 273 | 149 | 422 | 44 |
| 08 | 1471 | 449 | 265 | 147 | 412 | 37 |
| 09 | 1890 | 663 | 267 | 359 | 626 | 37 |
| 10 | 1861 | 604 | 269 | 306 | 575 | 29 |
| 11 | 1462 | 444 | 170 | 245 | 415 | 29 |
| 12 | 1552 | 676 | 312 | 296 | 608 | 68 |
| 13 | 1617 | 535 | 284 | 211 | 495 | 40 |
| 14 | 1535 | 502 | 252 | 218 | 470 | 32 |
| 15 | 1691 | 668 | 347 | 266 | 613 | 55 |
| 16 | 1781 | 614 | 267 | 308 | 575 | 39 |
| 17 | 1824 | 661 | 324 | 284 | 608 | 53 |
| 18 | 1257 | 395 | 199 | 174 | 373 | 22 |
| 19 | 1770 | 566 | 261 | 269 | 530 | 36 |
| 20 | 1052 | 342 | 164 | 157 | 321 | 21 |
| 21 | 1789 | 667 | 366 | 253 | 619 | 48 |
| **Σ** | **32,517** | **11,562** | **5,484** | **5,207** | **10,691** | **871** |

Summary stats: 21 precincts; turnout 11,562 / 32,517 = 35.56%; Yes 5,484, No 5,207
(Yes = 51.30% of Yes+No); 871 ballots cast on the ballot did not vote on this question.

---

## 3. Cross-checks

All 21 rows, computed on the existing files (new arithmetic only):

**3a. Bounds — PASS**
- `yes + no ≤ ballots`: **21/21** (strictly less in every precinct; 871 undervotes total).
- `ballots ≤ registered`: **21/21** (no 2024 registration/ballot anomaly in W44; contrast the
  2026 export — §5(E)).

**3b. Export internal consistency — PASS**
- Per-precinct `yes`/`no` in the contest export equal the CSV `yes`/`no`: **21/21**.
- Per-precinct `export_tv == yes + no`: **21/21** (the export's "Total Voters" is ballots on the
  question; no undervote is hidden inside it).
- Ward Totals row: Yes 5,484 + No 5,207 = 10,691 = printed Ward 44 `Total Voters`; matches the
  column sums exactly.

**3c. Turnout agreement vs Stage 2b `tables/bch_2024_precincts.csv` — PASS (exact)**
Both `registered` and `ballots` agree in **21/21** precincts with delta **0** each; column sums
both **32,517 / 11,562**. No column was adjusted.

**3d. Citywide reconcile — PASS**
Contest export citywide Total Votes = **354,382** (Yes 169,492 / No 184,890), reproducing the
E5 Summary Report / Stage 2b citywide figures exactly.

---

## 4. Outputs

- **`tables/bch_2024_w44_post.csv`**
  - schema: `ward,precinct,ward_precinct,registered,ballots,yes,no`
  - rows: 21 (+ header); **663 bytes**
  - sha256: **`cfa06826ebe5bca571200270b3b805f51fa058b18395af9b288c7b6b17b6fdac`**
  - `precinct` zero-padded 2-digit (`01`..`21`); `ward_precinct` zero-padded 5-digit
    (`44001`..`44021`).
- Supporting evidence (not outputs, preserved): the three `.xls` artifacts in
  `raw/stage-2d/`, hashes in §1.

---

## 5. Findings / deviations

**A. Log truncated; recipe reconstructed.** `logs/S2d.log` is a 240-byte, two-line tail
("Every printed percentage reproduces…" + the 60-turn cap warning). The prior seat died at the
turn cap before writing the recipe. §1 is transcribed from the saved `.xls` artifacts; the exact
request headers/body are not recoverable and are declared missing rather than invented.

**B. Export "Total Voters" = ballots on the question, not total turnout.** For every precinct
`export_tv == yes + no` (21/21) and is smaller than the total `ballots` from Stage 2b; the
difference is the count of ballots that skipped the question (871 across W44; 21–90 per
precinct). Reported, not adjusted. Consequently the CSV keeps Stage 2b `ballots` and does not
equate it to the export's `Total Voters`.

**C. Column provenance.** `registered`/`ballots` in the output are the Stage 2b/E3 turnout
columns (they reproduce E3 with delta 0); `yes`/`no` are the BoE contest export. The two sources
are consistent per §3.

**D. Auxiliary turnout export anomaly (reported, not used).** `turnout-208-ward44.xls` lists,
per precinct, a `Ballots Cast` that sums to **236** for Ward 44 — two orders of magnitude below
the 11,562 total ballots — while its `Registered Voters` sum (32,517) matches E3 exactly. Its
meaning/label cannot be verified from the truncated log, and it was **not** used for turnout.
Recorded verbatim; the output turnout comes from Stage 2b.

**E. No `ballots > registered` in W44 (2024).** All 21 precincts satisfy the bound. (This
contrasts with the 2026 export, where 10 precincts — including W44 pct 8 — show ballots >
registered per the Stage 2c census; that is a separate election and not used here.)

---

## 6. QUESTION TEXT (Stage 3 absorbed obligation)

### 6.0 Source trail / GAP declaration

- **2026 official proclamation — NOT RETRIEVED (GAP).** Re-probe of
  `https://cboeprod.blob.core.usgovcloudapi.net/prod/2026-11/Proc-2026-11-03.pdf` returned
  **HTTP 404 `BlobNotFound`** ("The specified blob does not exist", 2026-11-23T15:51Z).
  The Board home page states the Nov 3, 2026 Proclamation of Official Election Results "will
  take place by Tuesday, November 24" — i.e. **not yet posted** as of this census (2026-11-23).
- **`/elections/results/42` question text — NOT RETRIEVED (GAP).** `chicagoelections.gov` and
  `app.chicagoelections.gov` each returned **HTTP 504 upstream timeout** on repeated attempts
  (text and HTML). `chicagoelections.gov/elections/results` and
  `results.chicagoelections.gov/results/ElectionSummary.html` likewise timed out.
- **Fallback used (verbatim "Exact ballot wording").** `https://chicagoballot.org/questions`
  (nonpartisan, sourced Chicago ballot guide) fetched **HTTP 200** on 2026-11-23. Its
  "Exact ballot wording" blocks are transcribed below **verbatim**. These are a **secondary
  transcription**, not the official BoE proclamation; the official source remains a GAP until
  the proclamation posts.
- **BCH 2024.** `verified/stage-2/E5-proc-2024-03-19-bch.pdf` contains **only the 5-word short
  title** `Amending the Real Estate Transfer Tax` — no question body (verified across the full
  extracted text). Full Ballot Question 1 text below is transcribed **verbatim** from
  `https://www.bringchicagohome.org/ballot-question-1-language` (HTTP 200, 2026-11-23,
  campaign reproduction of the official ballot language). The official-PDF extraction is a
  **GAP** (trail: E5 has title only); the title is verbatim from E5.

### 6.1 Nickname → official label → text confirmation

| manifest nickname | form id (file id) | E8s/2c official short label | full-text match |
|---|---|---|---|
| vacant-property charge = 208 Land Owners | 208 (`00198`) | ADVISORY QUESTION REGARDING CHICAGO LAND OWNERS | "Vacant property charge" ✓ |
| ICE-cost = 206 Midway Blitz | 206 (`00196`) | Chicago Cost Recovery from Midway Blitz | "Midway Blitz cost recovery" ✓ |
| gunshot = 204 | 204 (`00194`) | Restart Chicago Gunshot Detection | "Restart gunshot detection" ✓ |
| school-funding surcharge = 207 | 207 (`00197`) | ADVISORY QUESTION REGARDING MILLIONAIRES SURCHARGE | "Millionaire surcharge for schools" ✓ |
| IL surcharge advisory = 203 | 203 (`00193`) | The Cook County Millionaire Amendment for Property Tax Relief | "Millionaire Amendment" (Cook County) ✓ |
| BCH = Mar 2024 transfer tax | contest 382 (Mar 2024) | Amending the Real Estate Transfer Tax | Ballot Question 1 ✓ |

**Naming caveat.** Manifest nickname "IL surcharge advisory" for 203 is imprecise: 203 is the
**Cook County** advisory *on the Illinois* millionaire amendment (50% property-tax relief, 50%
education). Nickname "school-funding surcharge" for 207 matches the **Chicago Public Schools**
advisory to use millionaire-surcharge revenue for schools. Both short labels above are quoted
verbatim from Stage 2c §3 / E8s.

### 6.2 Five 2026 measures — exact ballot wording (secondary transcription, verbatim)

**203 — Cook County: Millionaire Amendment**
> Shall Illinois adopt the Millionaire Amendment for Property Tax Relief and Education, which would enact a 3% income tax surcharge only on millionaires and use 50% of this new revenue to provide property tax relief for residential and commercial taxpayers and 50% to improve state funding for public education?

**204 — City of Chicago: Restart gunshot detection**
> Should the City of Chicago restart the use of gunshot detection technology that informs first responders when gunshots are detected?

**206 — City of Chicago: Midway Blitz cost recovery**
> Shall the City of Chicago pursue all lawful means to recover financial compensation from the federal government for the costs and economic harm caused by the Donald Trump administration's violent, militarized ICE operations, including the Midway Blitz operation led by Greg Bovino, to recover lost tax revenue, public safety response costs, and services provided to residents and families affected by those operations?

**207 — Chicago Public Schools: Millionaire surcharge for schools**
> Shall Illinois use revenue from a surcharge on millionaires to increase funding to public schools?

**208 — Chicago Public Schools: Vacant property charge**
> Should the City of Chicago require owners of long-term vacant or undeveloped commercial or investment properties to pay an additional annual charge that would support Chicago Public Schools?

*(Out of scope note: a sixth 2026 question, 205 = "Permanent Chicago Festival Space," exists in
E8/Stage 2c but is not among the five named measures; its exact wording at the same source is
"Should Chicago develop a permanent festival and outdoor event space for large-scale events?" —
recorded for completeness only.)*

### 6.3 BCH 2024 — Ballot Question 1 (secondary transcription, verbatim)

Short title in E5 (verbatim): **`Amending the Real Estate Transfer Tax`**

Full text (bringchicagohome.org reproduction of the official ballot language):

> Shall the City of Chicago impose:
> (1) a real estate transfer tax decrease of 20% to establish a new transfer tax rate of $3 for every $500 of the transfer price, or fraction thereof, for that part of the transfer price under $1,000,000 to be paid by the buyer of the real estate transferred unless the buyer is exempt from the tax solely by operation of state law, in which case the tax is to be paid by the seller; AND
> (2) a real estate transfer tax increase of 166.67% to establish a new transfer tax rate of $10 for every $500 of the transfer price or fraction thereof, for that part of the transfer price between $1,000,000 and $1,500,000 (inclusive) to be paid by the buyer of the real estate transferred unless the buyer is exempt from the tax solely by operation of state law, in which case the tax is to be paid by the seller; AND
> (3) a real estate transfer tax increase of 300% to establish a new transfer tax rate of $15 for every $500 of the transfer price, or fraction thereof, for that part of the transfer price exceeding $1,500,000 to be paid by the buyer of the real estate transferred unless the buyer is exempt from the tax solely by operation of state law, in which case the tax is to be paid by the seller?

> The current rate of the real estate transfer tax is $3.75 per $500 of the entire transfer price, or fraction thereof, and the revenue is used for general corporate purposes. The revenue from the increase (the difference between revenue generated under the increased rate and the current rate) is to be used for the purpose of addressing homelessness, including providing permanent affordable housing and the services necessary to obtain and maintain permanent housing in the City of Chicago.

---

S2D-OK
