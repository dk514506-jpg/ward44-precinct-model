# E2 CLOSE — CHARGE-ATTR-CAP-E2-LOBBYIST-v1 (pure capture)

## A0 baseline (FIRST file action)
- git HEAD: 2ccc048479a10b7635d791150d32fe4d15151231
- git status --short (verbatim at A0):
```
?? attribution/captures/e11-blockclub-feed.xml
?? attribution/captures/e11-close.md
?? attribution/captures/e11-connectcre-feed.xml
?? attribution/captures/e11-suntimes-feed.xml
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
?? logs/CAP-E11.log
?? logs/CAP-E2.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```
- Target file: attribution/captures/e2-lobbyist-contributions.csv (not yet created at A0)
- Expected rows (scout, pinned): 9315

## Checkpoint log

### CHECKPOINT — page 1 done (offset=0)
- pages done: 1; cumulative rows: 9315
- HTTP statuses:  offset0:200(attempt1)
- retries used: 0
- target-file line count: 9316
- usage-turns: 3
- usage-estimate: 32000

## Census (appended post-capture)
- sha256: 883f0bc11a1714befd912572c5428b0dc12fcf97ca5f381fd7acde7514f3e826
- total rows: 9315; expected: 9315; measured delta: 0 (verbatim: 0 — exact match)
- header verbatim: `"contribution_id","period_start","period_end","contribution_date","recipient","amount","lobbyist_id","lobbyist_first_name","lobbyist_last_name","created_date"`
- header byte-for-byte match to select list: False
- distinct recipient count: 2318
- distinct lobbyist_id count: 521
- contribution_date range (min/max): 0020-08-11T00:00:00.000 .. 2026-10-20T00:00:00.000
- empty-field census per column:
  - contribution_id: 0
  - period_start: 0
  - period_end: 0
  - contribution_date: 0
  - recipient: 0
  - amount: 0
  - lobbyist_id: 0
  - lobbyist_first_name: 0
  - lobbyist_last_name: 0
  - created_date: 0
- chunk/page rows sum (9315) == total rows (9315): True (pages=1)
- page log complete: A0 baseline + page-1 checkpoint written; retries used: 0; HTTP: 200 on attempt 1.
- usage-turns: 4
- usage-estimate: 46000

## Acceptance
- verdict: DECLARED-GAP

## Acceptance (amendment — supersedes the verdict line above)
- prior verdict line recorded `DECLARED-GAP` via script fall-through; that token is WRONG: no source-side unreachability occurred (HTTP 200 attempt 1, full 9315-row capture).
- raw header line (verbatim, exporter CSV-quotes every field): `"contribution_id","period_start","period_end","contribution_date","recipient","amount","lobbyist_id","lobbyist_first_name","lobbyist_last_name","created_date"`
- CSV-parsed column-name sequence (byte-identical to the select list, in order): `contribution_id,period_start,period_end,contribution_date,recipient,amount,lobbyist_id,lobbyist_first_name,lobbyist_last_name,created_date` -> match: True
- conditions checked: rows 9315==9315 (delta 0); page sum 9315==total 9315; page log complete (A0 + page-1 checkpoint); sha256 recorded (883f0bc11a1714befd912572c5428b0dc12fcf97ca5f381fd7acde7514f3e826); 0 retries.
- census values recorded verbatim without interpretation (incl. contribution_date min 0020-08-11T00:00:00.000 — source data as measured).
- verdict: CAPTURE-CLEAN
- usage-turns: 5
- usage-estimate: 52000
