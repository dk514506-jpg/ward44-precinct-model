# Seat SG-A — CAPTURE LEG — close

Charge: `attribution/CHARGE-ATTR-SERVICETOGIVE-SWEEP-v1.md`
Charge sha256 (full, verified FIRST ACTION): `0a00a3e108d6be8a578d574ad24f6bea9bc1c4d6768399eb74ae2ec712f06b33`
Pin: `0a00a3e108d6be8a` — MATCH.
Lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
Cap: 150 turns. Session persisted (no `--no-session`).
Seat scope: CAPTURE leg only. Seat B (analysis) NOT run — no crosswalk, no name matching, no date-ordering test, no baseline contrast.
Checkpoint: `T1 turns=29/150 proj=31` (29 tool turns observed / 29 elapsed; no idle turn; projection rounded up; well under cap, no write-first forced).

## A0 — FROZEN INPUT VERIFICATION

All 11 sha-pinned inputs verified at disk with full sha256; first 16 hex compared to the charge pins. 11 MATCH / 0 MISMATCH.

| pin (16) | file | verdict |
|---|---|---|
| 5955412374e0f334 | attribution/captures/isbe-filing-index.csv | MATCH |
| a9c25d20e5f86572 | attribution/captures/isbe-source-manifest.csv | MATCH |
| 2cf8030f978cffef | attribution/captures/isbe-d2-38699-contributors.csv | MATCH |
| 554c8289ea13ba2d | attribution/captures/e5-permits-ward44.csv | MATCH |
| fb1d50a53afab9a2 | attribution/captures/e3-business-licenses-ward44.csv | MATCH |
| d0f5168c01b54e0d | attribution/captures/e6-redev-agreements.csv | MATCH |
| b65c7cefd6f0b06e | attribution/captures/e7-matters-filed.csv | MATCH |
| f9eb2e513bfcf27a | attribution/captures/e7-matters-sponsored.csv | MATCH |
| eb4a1f0083c82996 | tables/crosswalk_legacy_to_2023.csv | MATCH |
| 24775f4d6f53cf45 | tables/w44_parcels_stage8.csv | MATCH |
| 82c1808ccd6999de | attribution/captures/geocache-cluster-addresses.csv | MATCH |

D2 text corpus at A0: 21 files = 17 `.pdf` + 17 `.txt` under
`dossier-2e/dossier-work/a-census/{raw/isbe_d2,work/txt}` (periods 2022-08-26 → 2026-09-30)
plus 2 `.pdf` + 2 `.txt` under `attribution/captures/isbe-filings/` and
`attribution/captures/isbe-d2-text/` (2026 Q2/Q3). The charge's "21 files" is a
pdf+txt file count over two directories, not 21 distinct filings; 17 distinct
38699 D-2 periods are present. Re-derived, not tuned.

## CENSUS — COUNT-THEN-BUILD

Count FIRST, build second. Every index row classified exactly once by this
precedence, recorded in `filing-census.csv` with a per-row reason:

1. `captured` — 38699 D-2 whose receipt schedule is on disk (17: 15 from this leg, 2 in-window from the prior ISBE capture).
2. `failed-with-trail` — attempted this seat and failed (0; no cadence refusal, no retry).
3. `on-paper` — `filed_date` declares "Filed on paper" and not captured (97).
4. `outside-window` — remainder (250): index `note=OUTSIDE-WINDOW` rows not captured (156), other-committee D-2 rows including the 2 pre-existing 18257 PDFs (out of seat scope, NOT fetched by this seat), non-D-2 report rows (A-1/D-1/Letter), and remaining electronic rows. No row was dropped.

| class | count |
|---|---:|
| captured | 17 |
| on-paper | 97 |
| failed-with-trail | 0 |
| outside-window | 250 |
| **total** | **364** |

DECLARED DISCREPANCY (not tuned): `isbe-filing-index.csv` has **365 physical lines** = 1 header + **364 data rows**. The charge's "365 filings" counts the header line. The four-class census therefore sums to exactly 364 data rows (= 365 lines); no orphan filing id and no fabricated row was added to reach 365. The prior `isbe-close.md` also records 364 index rows.

## CHUNK LOG

`chunk-log.csv`: 15 `PRE-LOGGED` rows, each written immediately before that filing's first network action, followed by 15 outcome rows. Machine check: 0 captures without a prior pre-log row. HTTP statuses: all 200 (14 targets 4 requests each: list, PDF, 2 itemized pages; one 2023-Q2 target has 3 requests: list, PDF, 1 itemized page). Retries 0. Cadence refusal: none — no stop condition, no retry storm. Committee name "Friends of Bennett Lawson" verified on every list page before fetch; no foreign-committee row fetched.

## CAPTURE RESULTS

15 filings captured under `raw/` (list HTML, D-2 PDF, itemized HTML pages) and `text/` (pdftotext -layout). All 15 PDFs begin `%PDF`. None are image-only.

Two-source count per filing (source 1 = Schedule A Part 1 receipt lines parsed from the PDF text; source 2 = the site's declared "This report has N itemized Individual Contributions totaling $X" on the itemized HTML page; third check = printed "1. Individual Contributions: a. Itemized" on the list page):

- count delta: **0 on all 15** (`capture-results.csv`)
- amount delta: **0.00 on all 15**
- new Part 1 receipts: **669 rows, $559,466.67**
- all-in 17-period corpus: **856 rows, $708,066.67** (669 new + 187 from the frozen 38699 contributor CSV, whose $148,600.00 was verified in `isbe-d2-close.md`)

Parse detail: Part 1 spans repeated per-page "PART 1: INDIVIDUAL CONTRIBUTIONS" headers; the terminator is any other `PART <n>` header (Part 2/6/8). One initial pass over-counted 2023-Q2 by 47 rows / $34,066.10 by reading into Part 6/8; corrected locally without re-fetch, final delta 0.

REPORTED, NOT HIDDEN: all 15 newly fetched PDFs are **byte-identical** (sha256) to the 15 pre-existing `dossier-2e/.../raw/isbe_d2/*.pdf` files, confirmed by set intersection 15/15. The charge's premise that donor recall is window-limited was stale on disk: the full 2022–2026 series was already present in dossier-2e. This leg re-retrieved the 15 rows the index marks `pdf_saved` blank / `OUTSIDE-WINDOW` so the v2 corpus exists under the required path with a live-source trail; it did not re-submit or alter any prior artifact.

## MANIFEST

`manifest.csv`: 77 rows covering every capture artifact (raw, text, chunk log, census, capture results), each with full sha256 and byte count. Self-referential `manifest.csv` and the evolving `close-sgA-capture.md` excluded by declared scope; falsifier check confirms no other unlisted file exists in the directory. Committee column is `38699` on all 77 rows — 0 foreign committee ids.

## PINS RECONCILIATION

1. METERING: this checkpoint `T1 turns=29/150 proj=31`; projections never exceeded cap; no silent breach; no scope expansion.
2. READ-ORDERING: index and source manifests read before any raw corpus; no raw file re-read after its first read; register.csv not read.
3. BATCHING: sha checks, census derivation, and page inspection batched into single shell calls; one fetch loop for 15 filings; no single-purpose wc/sha turns where a batch would do.
4. WRITE-FIRST: close skeleton written before capture; sections appended as completed; completion marker is the last line.
5. TIERING: capture leg on the assigned cmd GOAT flash lane; no judge/advisory pass; no router.
6. COST ACCOUNTING: session persisted; `usage.costUsd` read from the session ledger (below), not estimated.
7. CONTINUATION OVER RE-DISPATCH: a local parse defect was corrected from cached raw files; no data re-fetched, no re-dispatch.

## ACCEPTANCE

- [x] filing census sums to exactly 364 data rows across the four classes (= 365 physical lines incl. header); 0 orphan filing ids — charge's header-count discrepancy DECLARED above.
- [x] every captured file sha-pinned in `manifest.csv` (77 rows; 0 unlisted capture artifacts).
- [x] no non-38699 committee rows fetched (0 foreign committee ids in manifest; committee name verified per list page).
- [x] chunk log complete before-first-capture through last (15 pre-logs before 15 captures; 0 orphans).

## COST

- Lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
- Session ledger: `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/c2906759-555a-4946-8e68-61218a6dfacd.jsonl` (session id `c2906759-555a-4946-8e68-61218a6dfacd`, persisted).
- `usage.costUsd`: 0.022154876 USD summed over 29 usage records, measured at close assembly; append-only ledger continues accruing through the final receipt.

## VERDICT

**SGA-CAPTURE-CLEAN.** 15/15 target filings captured with pre-logged chunks and two-source count delta 0; census complete with the 365-line/364-row discrepancy declared; manifest sha-complete and 38699-only; no cadence refusal. Seat B not run. Capture gate ready for the analysis leg.

COMPLETE — SG-A CAPTURE CLOSE WRITTEN
