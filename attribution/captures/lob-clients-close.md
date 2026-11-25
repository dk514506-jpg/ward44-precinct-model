# CHARGE-ATTR-CAP-LOB-CLIENTS-v1 — close file

## A0 baseline (recorded FIRST, before any data action)

- git HEAD (full sha): `1187dc2baeedef59eb092c975ab49bf34fd071c3`
- `git status --short` (full):

```
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/captures/crs-topclusters-close.md
?? attribution/captures/crs-topclusters-summary.csv
?? attribution/captures/crs-topclusters/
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
?? logs/CAP-GEO.log
?? logs/CAP-ISBE.log
?? logs/CAP-ISBEb.log
?? logs/CAP-LOB.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

## FIRST DATA ACTION — count-before-capture (EXPECTED-COUNT)

- Query URL: `https://data.cityofchicago.org/resource/g8p5-y4m5.csv?$select=count(*)`
- HTTP status: 200 (attempt 1, no retries)
- Response (verbatim):

```
"count"
"22467"
```

- EXPECTED-COUNT: **22467**
- Magnitude guard `0 < EXPECTED-COUNT <= 1000000`: **PASS**
- 500,000-row SIZE-GATE projection: 22467 < 500000 → full capture expected to fit in one 50,000-row page (no size-gate stop anticipated).

## CHECKPOINT — page 0 (write-first)

- Query URL: `https://data.cityofchicago.org/resource/g8p5-y4m5.csv?$select=*&$order=:id&$limit=50000&$offset=0`
- pages done: 1 (offset 0)
- cumulative rows: 22467
- HTTP statuses: page 0 = 200
- retries: 0 (no 5xx encountered)
- line count (target file): 22468 (22467 data rows + 1 header)
- page length 22467 < 50000 → short page → pagination complete (no offset 50000 page needed)
- usage-turns: 11/20
- usage-estimate: ~11k tokens (approximate, session-persisted cmd lane)
- burn-rate CAP-BREACH-STOP rule: CAP-BREACH-STOP if projected turns exceed the 20-turn cap; current projection (11/20, capture effectively complete) is within cap → continue.

## CENSUS

- sha256(target file): `af82e50042039afd9f377c12c7c7d61eb6283167e792d3563854a56b9ddadb0e`
- total rows: 22467; EXPECTED-COUNT: 22467; delta: `0` (verbatim: `total == EXPECTED-COUNT`)
- Header verbatim (full field list / schema record): `"year","client_id","name","address_1","address_2","city","state","zip","country","created_date","active"`
- field count: 11; bad-width rows: 0
- Distinct client/entity-name (`name`) values: 8367 (informational)
- Rows carrying a 'C/O' pattern in any field: 928 (case-sensitive `C/O` and case-insensitive `c/o` both = 928)
- Empty-field census per column: `year=0, client_id=0, name=0, address_1=0, address_2=14810, city=0, state=0, zip=0, country=0, created_date=1902, active=0`
- Page sum: 22467 (page 0) == total 22467
- Gate independent count re-run: HTTP 200, count = 22467 → matches EXPECTED-COUNT (two-source at gate: PASS)
- Source manifest row appended: `attribution/captures/lob-clients-source-manifest.csv`, row id `LOB-CLIENTS-CAP`, scope `DONOR`, dataset `g8p5-y4m5`, pages 1, captured_at `2026-11-25T16:56:25Z`, file `lob-clients-full.csv`, sha256 above, row_count 22467.

## VERDICT

CAPTURE-CLEAN

Rationale: count-before-capture EXPECTED-COUNT = 22467 within magnitude guard; full capture returned 22467 rows in one short page; header byte-match; total rows == EXPECTED-COUNT exactly (delta 0); page sum == total; gate independent count re-run agrees (two-source at gate). No join/filter/interpretation/dedup applied. No retries needed. No size-gate, chunk-failure, or cap-breach condition triggered.
