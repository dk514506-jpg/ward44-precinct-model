# E5 CLOSE — CHARGE-ATTR-CAP-E5-PERMITS-v1

## A0 BASELINE (first file action)

- captured_at: 2026-11-25T09:20:00Z (approx; local write)
- git HEAD (full sha): 5267bb6b3750b516fd11d738ff7a8c13da551e99
- target file: `attribution/captures/e5-permits-ward44.csv` (not yet created)
- scout manifest sha256 verified: `34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca` == pinned ✓

### git status --short (verbatim)

```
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
?? logs/CAP-E5.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

## EXPECTED-WARD44-COUNT

- query: `$select=count(*)&$where=ward = 44` on ydr8-5enu.csv
- HTTP 200; body: `"count"\n"18336"`
- EXPECTED-WARD44-COUNT = 18336
- magnitude guard band (0 < n <= 781,420): **PASS**
- size-gate projection: 18,336 rows << ~500,000 cap → no SIZE-GATE-STOP

## CHECKPOINTS

### PAGE 1 (offset 0, limit 50000) — SHORT PAGE → capture complete
- pages done: 1 / 1
- cumulative rows: 18,336
- HTTP statuses: 200 (page 1); 200 (count query)
- retries: 0
- target-file line count: 18,337 (1 header + 18,336 data)
- bytes: 9,008,797
- short-page condition: 18,336 < 50,000 → stop, no further offsets
- T1 usage-turns: 3
- T1 usage-estimate: ~22k tokens

## CENSUS (appended after capture)

- file: `attribution/captures/e5-permits-ward44.csv`
- sha256: `554c8289ea13ba2d29d8f5af0caa0419b74fec782c7d7e5c8e15f0284897a66e`
- captured_at: 2026-11-25T15:21:10Z
- total data rows: 18,336
- EXPECTED-WARD44-COUNT: 18,336
- delta: **0 (none)** — row count equals recorded count exactly
- header: 46 columns; matches select list byte-for-byte: **TRUE**

### Header verbatim (46 columns)
```
id,permit_,permit_status,permit_type,application_start_date,issue_date,street_number,street_direction,street_name,work_type,work_description,reported_cost,pin_list,ward,latitude,longitude,contact_1_type,contact_1_name,contact_2_type,contact_2_name,contact_3_type,contact_3_name,contact_4_type,contact_4_name,contact_5_type,contact_5_name,contact_6_type,contact_6_name,contact_7_type,contact_7_name,contact_8_type,contact_8_name,contact_9_type,contact_9_name,contact_10_type,contact_10_name,contact_11_type,contact_11_name,contact_12_type,contact_12_name,contact_13_type,contact_13_name,contact_14_type,contact_14_name,contact_15_type,contact_15_name
```

### Identifiers / coverage
- distinct `permit_` count: 18,336 (all unique in ward slice)
- distinct `pin_list` values: 3,701 incl. blank (3,700 non-empty) — sparse, informational; NOT a join key
- rows with at least one non-empty `contact_N_name`: 18,260 / 18,336

### Contact-type value census — `contact_1_type`
| value | count |
|---|---|
| ELECTRICAL CONTRACTOR | 4345 |
| OWNER | 3239 |
| CONTRACTOR-GENERAL CONTRACTOR | 1749 |
| OWNER OCCUPIED | 1186 |
| SIGN CONTRACTOR | 1082 |
| OWNER AS GENERAL CONTRACTOR | 1054 |
| SELF CERT ARCHITECT | 981 |
| EXPEDITOR | 879 |
| ARCHITECT | 788 |
| CONTRACTOR-ELECTRICAL | 712 |
| CONTRACTOR-ELEVATOR | 622 |
| MASONRY CONTRACTOR | 497 |
| TENT CONTRACTOR | 243 |
| CONTRACTOR-PLUMBER/PLUMBING | 162 |
| BUILDING OWNER | 118 |
| APPLICANT | 118 |
| STRUCTURAL ENGINEER | 114 |
| CONTRACTOR-VENTILATION | 105 |
| (empty) | 76 |
| EXPEDITER | 75 |
| TENANT | 60 |
| OWNER AS ARCHITECT | 37 |
| OWNER AS ARCHITECT & CONTRACTR | 29 |
| PLUMBING CONTRACTOR | 19 |
| MASON - BRICK AND CONCRETE | 16 |
| OTHER CONTRACTOR | 12 |
| CONTRACTOR-REFRIGERATION | 8 |
| MASON - BRICK ONLY | 5 |
| CONTRACTOR-HEATING | 2 |
| MASON - CONCRETE ONLY | 2 |
| ELEVATOR MECHANIC CONTRACTOR | 1 |

### Contact-type union across all N (non-empty only, counts only)
OWNER 9355; APPLICANT 7890; CONTRACTOR-GENERAL CONTRACTOR 7710; ELECTRICAL CONTRACTOR 4881; CONTRACTOR-ELECTRICAL 4553; MASONRY CONTRACTOR 3896; EXPEDITOR 3371; ARCHITECT 3342; CONTRACTOR-PLUMBER/PLUMBING 3229; CONTRACTOR-VENTILATION 2415; OWNER OCCUPIED 2312; CONTRACTOR-REFRIGERATION 1677; OWNER AS GENERAL CONTRACTOR 1282; SIGN CONTRACTOR 1243; SELF CERT ARCHITECT 1119; WEB APPLICANT 897; CONTRACTOR-ELEVATOR 623; GENERAL CONTRACTOR 613; EXPEDITER 562; WRECKING CONTRACTOR 552; STRUCTURAL ENGINEER 492; TENT CONTRACTOR 324; APPLICANT’S REPRESENTATIVE 316; PLUMBING CONTRACTOR 264; MASON CONTRACTOR 224; REGISTERED DESIGN PROFESSIONAL 151; BUILDING OWNER 118; TENANT 80; MASON - BRICK AND CONCRETE 59; OWNER AS ARCHITECT & CONTRACTR 57; OWNER AS ARCHITECT 55; MASON - CONCRETE ONLY 54; CONTRACTOR-HEATING 43; OTHER CONTRACTOR 35; MASON - BRICK ONLY 19; RESIDENTAL REAL ESTATE DEV 15; PRIVATE ALARM CONTRACTOR 14; OWNER RESPONSIBLE FOR WORK 10; PROFESSIONAL ENGINEER 9; CONTRACTOR-WRECKING 3; ELEVATOR MECHANIC CONTRACTOR 2; RESP 1; OTHER SUBCONTRACTOR (REFRIGERATION) 1.

### Empty-field census per contact column (of 18,336 rows)
| N | contact_N_type empty | contact_N_name empty |
|---|---|---|
| 1 | 76 | 76 |
| 2 | 985 | 985 |
| 3 | 6304 | 6304 |
| 4 | 12441 | 12441 |
| 5 | 14738 | 14738 |
| 6 | 15801 | 15801 |
| 7 | 16353 | 16353 |
| 8 | 17077 | 17077 |
| 9 | 17656 | 17656 |
| 10 | 18092 | 18092 |
| 11 | 18309 | 18309 |
| 12 | 18332 | 18332 |
| 13 | 18336 | 18336 |
| 14 | 18336 | 18336 |
| 15 | 18336 | 18336 |

### Arithmetic check
- page rows (1 page × 18,336) sum: 18,336 == total rows 18,336 → **TRUE**

### Source manifest
- appended to `attribution/captures/e5-source-manifest.csv` (schema as dossier-2e/slices/source_manifest.csv), row id `E5-CAP`, 11 columns.

## OFF-MANIFEST FINDINGS
- none acted on. Noted only: ward slice has 18,260/18,336 rows with at least one named contact; contact_13/14/15 entirely empty.

## VERDICT
**CAPTURE-CLEAN** — row count (18,336) == EXPECTED-WARD44-COUNT (18,336) exactly; header matches select list byte-for-byte (46 cols); page sum == total; magnitude guard passed; sha256 recorded.
