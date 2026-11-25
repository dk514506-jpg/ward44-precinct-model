# e15-close — CHARGE-ATTR-CAP-E15-VIOLATIONS-v1

Pure capture against LOCKED scout source `6br9-quuz` (Ordinance Violations),
ward 44 all-time. No joins, no filters beyond `ward=44`, no interpretation.

## A0 — baseline (first action, verbatim)

- Working directory: `/home/greenknight/ward44-model`
- `git rev-parse HEAD` = `fda5cd37d32b824d04156aa9e03715bace477f86`
- `git status --short` (full, verbatim):

```
?? $COMMANDCODE_SCRATCHPAD/
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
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
?? logs/CAP-D2EXTRACT.log
?? logs/CAP-D2EXTRACTb.log
?? logs/CAP-E15.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/CAP-PORTGEOb.log
?? logs/CAP-PORTGEOd.log
?? logs/CAP-PORTGEOe.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

- Nothing tidied, staged, committed, or deleted before capture.

## CHECKPOINT 0 — A0 written (write-first)

- status: DONE
- artifact: `attribution/captures/e15-close.md` (this file, A0 section)
- next resume point: format probe + expected-count measurement
- usage-turns: 2 / 15 (self-metered; session-persisted lane, no `--no-session`)
- usage-estimate: ~3k tokens (approximate)

## Format probe — first data action (2026-11-25T19:23:39Z)

- URL: `https://data.cityofchicago.org/resource/6br9-quuz.csv?$limit=1` — HTTP 200, attempt 1
- header (verbatim, 22 native columns): `"id","docket_number","nov_number","address","street_number","street_direction","street_name","street_type","ward","issuing_department","hearing_date","case_disposition","imposed_fine","admin_costs","last_modified_date","violation_date","violation_code","violation_description","respondents","latitude","longitude","location"`
- row (verbatim):

```
"f0abd0364e6b33f2a42401cc09a41c7eebd31a74","25BT02274A","25T0722643","6441 S CLAREMONT AVE","6441","S","CLAREMONT","AVE","16","Buildings","2026-07-14T00:00:00.000","Liable","2000","40","2026-11-24T23:40:16.000","2025-05-16T09:00:00.000","002071","Remove work performed without permit and restore building or site to original construction. (13-32-130, 13-32-290)","DANIELITO VALENTIN","41.7761963761","-87.682058757","
,  
(41.77619637609297, -87.68205875702174)"
```

- Second probe, the exact 21-column capture select with `$limit=1` — HTTP 200, attempt 1; row (verbatim, no `location` field):

```
"f0abd0364e6b33f2a42401cc09a41c7eebd31a74","25BT02274A","25T0722643","6441 S CLAREMONT AVE","6441","S","CLAREMONT","AVE","16","Buildings","2026-07-14T00:00:00.000","Liable","2000","40","2026-11-24T23:40:16.000","2025-05-16T09:00:00.000","002071","Remove work performed without permit and restore building or site to original construction. (13-32-130, 13-32-290)","DANIELITO VALENTIN","41.7761963761","-87.682058757"
```

- FORMAT CHECK: shape row matches the scout V3 reference (id `f0abd036…`, ward `16`, `Buildings`, description `(13-32-130, 13-32-290)`, respondents `DANIELITO VALENTIN`, violation_date `2025-05-16T09:00:00`); all 21 selected columns present in the native header, no column drift. `location` is native but NOT selected (per spec). No FORMAT-MISMATCH-STOP.
- AMENDMENT-1 A1 flag: the 21-column select = the locked 17 + 4 native address-component fields (`street_number`, `street_direction`, `street_name`, `street_type`); flagged addition to the LOCKED sketch.

## Expected count / size gate

- `$select=count(*)&$where=ward=44` → `"count"` / `"8713"`, HTTP 200, attempt 1. **E_t = 8713** (measured at capture time, 2026-11-25T19:23:39Z).
- Scout prior = **8,713** (W1, gate-verified live re-query 2026-11-25); E_t − prior = **0**. No upward drift; no A2 downward-revision signal.
- Size gate: E_t 8,713 ≤ 20,000 → PASS; no SIZE-GATE-STOP.

## CHECKPOINT 1 — download complete (write-first)

- status: DONE
- artifact: `attribution/captures/e15-ordinance-violations-ward44.csv`
- sha256: `64f52de91802313910a5bc1c3d0a1730ff28c9969ff9b5a7ccbc21cba297da52`
- bytes: 4,015,519
- page 0: HTTP 200, attempt 1, 0 retries; 8,713 rows (< 50,000 = short page) → pagination complete; page sum 8,713
- header: 21 fields, byte-match to locked select; bad-width rows 0; ward values {44}
- next resume point: census
- usage-turns: 5 / 15
- usage-estimate: ~6k tokens (approximate)
## Census (measured at disk)

- source file: `attribution/captures/e15-ordinance-violations-ward44.csv`
- captured_at (file mtime, UTC): `2026-11-25T19:24:14Z`
- sha256: `64f52de91802313910a5bc1c3d0a1730ff28c9969ff9b5a7ccbc21cba297da52`
- bytes: 4,015,519
- header verbatim as field record: `id,docket_number,nov_number,address,street_number,street_direction,street_name,street_type,ward,issuing_department,hearing_date,case_disposition,imposed_fine,admin_costs,last_modified_date,violation_date,violation_code,violation_description,respondents,latitude,longitude`
- rows: 8,713
- EXPECTED-COUNT E_t: 8,713; paginated rows − E_t = 0 (verbatim delta: 8713 − 8713 = 0)
- scout prior: 8,713; E_t − prior = 0 (recorded as prior, no revision signal)
- page sum: 8,713 (page 0 only; short page terminated pagination)
- distinct `id`: 8,713; duplicate id rows: 0
- `violation_date` min: `2000-04-11T09:00:00.000`; max: `2026-09-15T09:00:00.000`; non-empty: 8,712; empty: 1
- `hearing_date` min: `2008-01-11T00:00:00.000`; max: `2027-01-14T00:00:00.000`; non-empty: 8,713; empty: 0
- `last_modified_date` min: `2012-05-13T22:00:00.000`; max: `2026-11-17T15:48:34.000`; non-empty: 8,713; empty: 0

### Empty-field census per column (empty CSV string count)

| column | empty | non-empty |
|---|---:|---:|
| id | 0 | 8,713 |
| docket_number | 0 | 8,713 |
| nov_number | 0 | 8,713 |
| address | 0 | 8,713 |
| street_number | 0 | 8,713 |
| street_direction | 0 | 8,713 |
| street_name | 0 | 8,713 |
| street_type | 328 | 8,385 |
| ward | 0 | 8,713 |
| issuing_department | 0 | 8,713 |
| hearing_date | 0 | 8,713 |
| case_disposition | 228 | 8,485 |
| imposed_fine | 0 | 8,713 |
| admin_costs | 0 | 8,713 |
| last_modified_date | 0 | 8,713 |
| violation_date | 1 | 8,712 |
| violation_code | 0 | 8,713 |
| violation_description | 0 | 8,713 |
| respondents | 0 | 8,713 |
| latitude | 3 | 8,710 |
| longitude | 3 | 8,710 |

### `case_disposition` value census (raw counts only; 7 distinct)

| case_disposition | count |
|---|---:|
| Liable | 3,661 |
| Non-Suit | 2,832 |
| Not Liable | 1,045 |
| Default | 662 |
| Continuance | 254 |
| (empty) | 228 |
| Adjudication Performance / Other | 31 |

### `violation_code` value census (raw counts only; 487 distinct)

| violation_code | count |
|---|---:|
| 190019 | 575 |
| 070024 | 458 |
| 061014 | 362 |
| 196029 | 297 |
| 002011 | 252 |
| 070014 | 244 |
| 002022 | 167 |
| 062024 | 166 |
| 198019 | 145 |
| 138106 | 129 |
| 074024 | 122 |
| 015062 | 118 |
| 197019 | 112 |
| 073014 | 110 |
| 200000 | 108 |
| 104035 | 107 |
| 065014 | 106 |
| 065034 | 103 |
| 220096 | 100 |
| 002021 | 96 |
| 197087 | 93 |
| 063014 | 90 |
| 101015 | 90 |
| 106015 | 88 |
| 064014 | 87 |
| 200057 | 83 |
| 104015 | 82 |
| EV1110 | 82 |
| 190029 | 81 |
| 200055 | 80 |
| 074014 | 79 |
| 138056 | 79 |
| 067014 | 75 |
| 132016 | 75 |
| 067024 | 74 |
| 134016 | 73 |
| 199029 | 64 |
| 079014 | 59 |
| EV1111 | 56 |
| 241000 | 54 |
| 241001 | 54 |
| 102015 | 53 |
| 077014 | 52 |
| 031023 | 51 |
| 231801 | 46 |
| 062034 | 42 |
| 107035 | 41 |
| 197079 | 41 |
| 073024 | 40 |
| 076034 | 40 |
| 132046 | 40 |
| 220036 | 39 |
| 171027 | 38 |
| 200014 | 37 |
| 134026 | 36 |
| 014012 | 35 |
| 069014 | 35 |
| 251010 | 34 |
| 103015 | 33 |
| 061034 | 30 |
| 194029 | 29 |
| 069034 | 28 |
| 073044 | 28 |
| 076044 | 28 |
| 131026 | 28 |
| 104025 | 27 |
| 104075 | 26 |
| 107015 | 26 |
| 190020 | 26 |
| 220029 | 26 |
| 041063 | 25 |
| 068014 | 25 |
| 076024 | 25 |
| 101025 | 25 |
| 002071 | 24 |
| 105015 | 24 |
| 200015 | 24 |
| 003042 | 23 |
| 552 | 23 |
| 006012 | 22 |
| 009101 | 22 |
| 012022 | 22 |
| 063024 | 22 |
| 140016 | 22 |
| 194019 | 22 |
| 220023 | 22 |
| 220101 | 22 |
| 005042 | 21 |
| 061024 | 21 |
| 066034 | 21 |
| 231803 | 21 |
| 196019 | 20 |
| 076014 | 19 |
| 105035 | 19 |
| 220084 | 19 |
| 039013 | 18 |
| 061074 | 18 |
| 065024 | 18 |
| 138066 | 18 |
| 138086 | 18 |
| 154027 | 18 |
| 220027 | 18 |
| 010012 | 17 |
| 040053 | 17 |
| 104055 | 17 |
| 131016 | 17 |
| 134036 | 17 |
| 171017 | 17 |
| 220064 | 17 |
| 220091 | 17 |
| 011012 | 16 |
| 060000 | 16 |
| 070034 | 16 |
| 194039 | 16 |
| 076054 | 15 |
| 157047 | 15 |
| 004012 | 14 |
| 015012 | 14 |
| 071014 | 14 |
| 141016 | 14 |
| 170017 | 14 |
| 197039 | 14 |
| 220066 | 14 |
| 005012 | 13 |
| 005062 | 13 |
| 105055 | 13 |
| 105085 | 13 |
| 160017 | 13 |
| 200012 | 13 |
| 220025 | 13 |
| 232011 | 13 |
| 002061 | 12 |
| 009104 | 12 |
| 060001 | 12 |
| 066024 | 12 |
| 220020 | 12 |
| 239010 | 12 |
| 031013 | 11 |
| 046013 | 11 |
| 078014 | 11 |
| 107025 | 11 |
| 220094 | 11 |
| 002010 | 10 |
| 140026 | 10 |
| 220018 | 10 |
| 220085 | 10 |
| 252010 | 10 |
| 017012 | 9 |
| 062014 | 9 |
| 200089 | 9 |
| 231804 | 9 |
| 073054 | 8 |
| 131036 | 8 |
| 138026 | 8 |
| 159057 | 8 |
| 196039 | 8 |
| 220093 | 8 |
| 253010 | 8 |
| 004032 | 7 |
| 009105 | 7 |
| 063034 | 7 |
| 066014 | 7 |
| 073034 | 7 |
| 075014 | 7 |
| 133016 | 7 |
| 136016 | 7 |
| 139016 | 7 |
| 220033 | 7 |
| 231810 | 7 |
| 253012 | 7 |
| 258020 | 7 |
| 031033 | 6 |
| 071024 | 6 |
| 076084 | 6 |
| 103035 | 6 |
| 108015 | 6 |
| 136026 | 6 |
| 193110 | 6 |
| 200022 | 6 |
| 220001 | 6 |
| 220019 | 6 |
| 220037 | 6 |
| 220100 | 6 |
| 231010 | 6 |
| 232040 | 6 |
| 232050 | 6 |
| 240117 | 6 |
| 253013 | 6 |
| 253020 | 6 |
| 001020 | 5 |
| 002111 | 5 |
| 009102 | 5 |
| 012012 | 5 |
| 016012 | 5 |
| 079024 | 5 |
| 140036 | 5 |
| 158017 | 5 |
| 164037 | 5 |
| 164057 | 5 |
| 169017 | 5 |
| 192019 | 5 |
| 200016 | 5 |
| 200033 | 5 |
| 200091 | 5 |
| 200093 | 5 |
| 220016 | 5 |
| 220017 | 5 |
| 220026 | 5 |
| 220039 | 5 |
| 220092 | 5 |
| 220097 | 5 |
| 231802 | 5 |
| 232010 | 5 |
| 234002 | 5 |
| 240040 | 5 |
| 251050 | 5 |
| 002091 | 4 |
| 003012 | 4 |
| 044013 | 4 |
| 063044 | 4 |
| 10282811 | 4 |
| 105025 | 4 |
| 134046 | 4 |
| 153017 | 4 |
| 155017 | 4 |
| 197089 | 4 |
| 200013 | 4 |
| 220024 | 4 |
| 220030 | 4 |
| 220056 | 4 |
| 220089 | 4 |
| 237020 | 4 |
| 240065 | 4 |
| 240170 | 4 |
| 240213 | 4 |
| 240252 | 4 |
| 240281 | 4 |
| 252050 | 4 |
| 001010 | 3 |
| 002020 | 3 |
| 002031 | 3 |
| 002081 | 3 |
| 008012 | 3 |
| 009012 | 3 |
| 061044 | 3 |
| 072014 | 3 |
| 105045 | 3 |
| 110105 | 3 |
| 111025 | 3 |
| 134056 | 3 |
| 134076 | 3 |
| 135016 | 3 |
| 137026 | 3 |
| 152017 | 3 |
| 156017 | 3 |
| 159017 | 3 |
| 200017 | 3 |
| 200020 | 3 |
| 200036 | 3 |
| 200045 | 3 |
| 220004 | 3 |
| 220010 | 3 |
| 220057 | 3 |
| 220065 | 3 |
| 220088 | 3 |
| 220090 | 3 |
| 220099 | 3 |
| 221884 | 3 |
| 231807 | 3 |
| 233024 | 3 |
| 234032 | 3 |
| 234052 | 3 |
| 235030 | 3 |
| 240086 | 3 |
| 240192 | 3 |
| 240268 | 3 |
| 256010 | 3 |
| 3032 | 3 |
| 754 | 3 |
| 003052 | 2 |
| 005022 | 2 |
| 007012 | 2 |
| 009100 | 2 |
| 015022 | 2 |
| 015072 | 2 |
| 021032 | 2 |
| 034023 | 2 |
| 076064 | 2 |
| 077024 | 2 |
| 121010 | 2 |
| 1332010 | 2 |
| 1340090 | 2 |
| 134066 | 2 |
| 151137 | 2 |
| 157037 | 2 |
| 168017 | 2 |
| 193105 | 2 |
| 199019 | 2 |
| 200011 | 2 |
| 200028 | 2 |
| 200031 | 2 |
| 200071 | 2 |
| 220003 | 2 |
| 220009 | 2 |
| 220011 | 2 |
| 220015 | 2 |
| 220034 | 2 |
| 220045 | 2 |
| 220055 | 2 |
| 220072 | 2 |
| 220086 | 2 |
| 220098 | 2 |
| 221811 | 2 |
| 221827 | 2 |
| 221857 | 2 |
| 221864 | 2 |
| 221875 | 2 |
| 221889 | 2 |
| 221895 | 2 |
| 233026 | 2 |
| 233030 | 2 |
| 233036 | 2 |
| 234018 | 2 |
| 234044 | 2 |
| 236040 | 2 |
| 237044 | 2 |
| 2385 | 2 |
| 240050 | 2 |
| 240077 | 2 |
| 240087 | 2 |
| 240127 | 2 |
| 240131 | 2 |
| 240157 | 2 |
| 240190 | 2 |
| 240212 | 2 |
| 240222 | 2 |
| 240223 | 2 |
| 240230 | 2 |
| 240275 | 2 |
| 251020 | 2 |
| 251080 | 2 |
| 252020 | 2 |
| 256030 | 2 |
| 258030 | 2 |
| 4288127A | 2 |
| 436110D | 2 |
| 436120C | 2 |
| 001002FR | 1 |
| 001060 | 1 |
| 001910 | 1 |
| 002148FR | 1 |
| 004022 | 1 |
| 005032 | 1 |
| 006022 | 1 |
| 006052 | 1 |
| 009052 | 1 |
| 009103 | 1 |
| 010022 | 1 |
| 010032 | 1 |
| 015042 | 1 |
| 019012 | 1 |
| 021053 | 1 |
| 032013 | 1 |
| 032035 | 1 |
| 036023 | 1 |
| 040063 | 1 |
| 060002 | 1 |
| 061054 | 1 |
| 069024 | 1 |
| 076074 | 1 |
| 100303 | 1 |
| 10282816 | 1 |
| 103025 | 1 |
| 104065 | 1 |
| 111065 | 1 |
| 111095 | 1 |
| 114015 | 1 |
| 1332033 | 1 |
| 137056 | 1 |
| 138046 | 1 |
| 140046 | 1 |
| 154017 | 1 |
| 155027 | 1 |
| 157017 | 1 |
| 157027 | 1 |
| 159027 | 1 |
| 163027 | 1 |
| 164027 | 1 |
| 165017 | 1 |
| 193000 | 1 |
| 193019 | 1 |
| 193029 | 1 |
| 193338 | 1 |
| 197049 | 1 |
| 200003 | 1 |
| 200010 | 1 |
| 200024 | 1 |
| 200034 | 1 |
| 200039 | 1 |
| 200043 | 1 |
| 200046 | 1 |
| 200048 | 1 |
| 200059 | 1 |
| 200070 | 1 |
| 200074 | 1 |
| 220005 | 1 |
| 220006 | 1 |
| 220007 | 1 |
| 220012 | 1 |
| 220014 | 1 |
| 220035 | 1 |
| 220038 | 1 |
| 220043 | 1 |
| 220044 | 1 |
| 220053 | 1 |
| 220067 | 1 |
| 220080 | 1 |
| 220083 | 1 |
| 220087 | 1 |
| 220102 | 1 |
| 221801 | 1 |
| 221808 | 1 |
| 221813 | 1 |
| 221818 | 1 |
| 221819 | 1 |
| 221829 | 1 |
| 221836 | 1 |
| 221839 | 1 |
| 221844 | 1 |
| 221887 | 1 |
| 221890 | 1 |
| 221891 | 1 |
| 231020 | 1 |
| 231030 | 1 |
| 231040 | 1 |
| 231808 | 1 |
| 234028 | 1 |
| 234048 | 1 |
| 236020 | 1 |
| 236090 | 1 |
| 237014 | 1 |
| 237018 | 1 |
| 237058 | 1 |
| 238010 | 1 |
| 238020 | 1 |
| 239020 | 1 |
| 2394 | 1 |
| 240066 | 1 |
| 240076 | 1 |
| 240080 | 1 |
| 240081 | 1 |
| 240094 | 1 |
| 240096 | 1 |
| 240110 | 1 |
| 240116 | 1 |
| 240118 | 1 |
| 240119 | 1 |
| 240129 | 1 |
| 240141 | 1 |
| 240142 | 1 |
| 240149 | 1 |
| 240155 | 1 |
| 240156 | 1 |
| 240158 | 1 |
| 240171 | 1 |
| 240182 | 1 |
| 240185 | 1 |
| 240187 | 1 |
| 240188 | 1 |
| 240191 | 1 |
| 240214 | 1 |
| 240216 | 1 |
| 240221 | 1 |
| 240226 | 1 |
| 240227 | 1 |
| 240228 | 1 |
| 240236 | 1 |
| 240254 | 1 |
| 240277 | 1 |
| 251040 | 1 |
| 258010 | 1 |
| 301051 | 1 |
| 3029 | 1 |
| EV1100 | 1 |
| EV1120 | 1 |
| EV1210 | 1 |
| EV1310 | 1 |

### `issuing_department` value census (raw counts only; 1 distinct)

| issuing_department | count |
|---|---:|
| Buildings | 8,713 |

## Acceptance inputs

- rows == E_t exactly (8,713 == 8,713): PASS
- probe row quoted verbatim above: PASS
- census complete (sha, delta, prior, page sum, distinct id, date min/max, 21-column empty census, case_disposition + violation_code raw counts, header verbatim): PASS

## CHECKPOINT 2 — census written (write-first, after census)

- status: DONE
- artifact: `attribution/captures/e15-close.md` (census section above)
- census source sha256: `64f52de91802313910a5bc1c3d0a1730ff28c9969ff9b5a7ccbc21cba297da52`
- rows 8,713 == E_t 8,713 (delta 0); E_t − scout prior 8,713 = 0
- next resume point: source-manifest append + final verification
- usage-turns: 8 / 15
- usage-estimate: ~10k tokens (approximate)

## Source-manifest append

Row id `E15-VIOL` appended to `attribution/captures/e15-source-manifest.csv`,
schema as `dossier-2e/slices/source_manifest.csv` (11 columns), 1 chunk, no
chunking in the capture itself.

## Facts recorded, not corrected or interpreted

- Publication tail: `violation_date` max `2026-09-15T09:00:00.000` vs
  `last_modified_date` max `2026-11-17T15:48:34.000` — measured source property.
- `issuing_department='Buildings'` on all 8,713 rows (8,713/8,713) — measured
  redundant filter; capture made WITHOUT it, department column carried.
- `hearing_date` max `2027-01-14T00:00:00.000` — raw source value, recorded verbatim.
- Raw empty counts carried: `violation_date` 1, `street_type` 328,
  `case_disposition` 228, `latitude` 3, `longitude` 3.
- `location` is native in the probe header but intentionally not selected
  (21-column locked select).
- A1: 21 columns = locked 17 + 4 native address-component fields; flagged
  addition to the LOCKED sketch.
- `22u3-xenr` and the scout's REJECTED list were NOT probed (cite-don't-probe).
- Off-manifest findings: none. No files touched outside `attribution/captures/`.
  No git commits, no deletions. Session persisted (no `--no-session`).

## Acceptance verdict

**CAPTURE-CLEAN** — paginated rows 8,713 == E_t 8,713 exactly; probe row quoted
verbatim; census complete (sha256, delta verbatim, scout prior recorded, page
sum, distinct `id`, date min/max, empty-field census for all 21 columns,
`case_disposition` + `violation_code` raw value censuses, header verbatim as
field record). No ROW-DELTA-STOP, SIZE-GATE-STOP, FORMAT-MISMATCH-STOP, or
CAP-BREACH-STOP.
