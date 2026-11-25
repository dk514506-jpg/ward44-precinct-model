## A0 baseline (first file action)
recorded_at: 2026-11-25T13:55:20Z
git HEAD (full sha): 56550dad95be1872304ee5f47cefe3421ce10bb5
git status --short:
  ?? attribution/reviews/judge-prompt-cap-e1-continuation.md
  ?? attribution/reviews/judge-prompt-cap-e1.md
  ?? attribution/reviews/judge-verdict-cap-e1-continuation.md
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
  ?? logs/CAP-E1.log
  ?? logs/JUDGE-CAP-E1.log
  ?? logs/JUDGE-CAP-E1b.log

## Universe verification (first action)
universe.json sha256: e00805ba6f4ba7ef822d3a1f107732725d1f05d9e29a953c6fac9617d1df58ed
expected sha256:      e00805ba6f4ba7ef822d3a1f107732725d1f05d9e29a953c6fac9617d1df58ed
verify: MATCH

## Checkpoint (turn 5)
- chunks_done: 3/11
- cumulative_rows: 62941
- http_statuses_seen: {'200': 3}
- retries_used: 0
- target_file_lines: 62942
- usage-turns: 5
- usage-estimate: ~95k cumulative prompt+output tokens (best-effort: full conversation context re-read per turn, incl. tool outputs)
- projection: 1.67 turns/chunk x 11 chunks = 18.3 total turns projected vs cap 45 -> OK

## Checkpoint (turn 6)
- chunks_done: 6/11
- cumulative_rows: 172413
- http_statuses_seen: {'200': 7}
- retries_used: 0
- target_file_lines: 172414
- usage-turns: 6
- usage-estimate: ~115k cumulative prompt+output tokens (best-effort: full conversation context re-read per turn, incl. tool outputs)
- projection: 1.00 turns/chunk x 11 chunks = 11.0 total turns projected vs cap 45 -> OK

## Checkpoint (turn 7)
- chunks_done: 9/11
- cumulative_rows: 420901
- http_statuses_seen: {'200': 14}
- retries_used: 0
- target_file_lines: 420902
- usage-turns: 7
- usage-estimate: ~130k cumulative prompt+output tokens (best-effort: full conversation context re-read per turn, incl. tool outputs)
- projection: 0.78 turns/chunk x 11 chunks = 8.6 total turns projected vs cap 45 -> OK

## Final checkpoint (end of run) (turn 8)
- chunks_done: 11/11
- cumulative_rows: 457565
- http_statuses_seen: {'200': 16}
- retries_used: 0
- target_file_lines: 457566
- usage-turns: 8
- usage-estimate: ~140k cumulative prompt+output tokens (best-effort)
- projection: 0.73 turns/chunk x 11 chunks = 8.0 total turns projected vs cap 45 -> OK
- run_state: capture loop ended (see census/verdict sections below)

## Census
- target file: attribution/captures/e1-mailing-address-supplement.csv
- sha256: e1269fca90cfa4f42d09b5c0c59dedc0f70503ee74e48cb6cf95473c731348af
- total rows (csv-parsed): 457565
- expected (SLICE-B precedent): 457565
- measured delta: 0 (no delta)
- line-count cross-check (wc): 457566 lines = 1 header + 457565 rows (no embedded newlines)
- header (verbatim): pin,pin10,year,mail_address_full,mail_address_city_name,mail_address_state,mail_address_zipcode_1,owner_address_full,owner_address_city_name,owner_address_state,owner_address_zipcode_1
- header matches select list byte-for-byte: True
- distinct pin10 (capture): 5133 (expected 5133)
- distinct pin10 (universe): 5137 (printed alongside per A-PIN10)
- 4 known-absent pin10 recorded by value: 1420999001, 1421999001, 1428999001, 1429999001; present in capture: none (confirmed absent)
- empty mail_address_full: 6429 (1.41%) [scout citywide nulls 2,656,842 — informative context only]
- empty owner_address_full: 4981 (1.09%) [scout citywide nulls 2,166,951 — informative context only]
- chunk rows sum: 457565; total rows: 457565; equal: True
- chunk log complete (11 chunks, all http 200, no FAILED): True
- per-chunk rows vs SLICE-B precedent (informative): c0:20166vs20166=; c1:21830vs21830=; c2:20945vs20945=; c3:25784vs25784=; c4:27085vs27085=; c5:56603vs56603=; c6:82235vs82235=; c7:59696vs59696=; c8:106557vs106557=; c9:28952vs28952=; c10:7712vs7712=
- off-manifest findings: none (only HTTP 200s; header as expected; no extra columns)

## VERDICT: CAPTURE-CLEAN
- gate row_count_exact: PASS
- gate header_byte_match: PASS
- gate chunk_sum_equals_total: PASS
- gate distinct_pin10: PASS

