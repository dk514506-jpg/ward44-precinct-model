# E3 Business Licenses Ward 44 — Capture Close

CHARGE-ATTR-CAP-E3-LICENSES-v1

## A0 baseline (first file action)

- git HEAD (full sha): 26e64f3bf050339722bbbcc72b46d422447fdafb
- git status --short (verbatim):

```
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
?? logs/CAP-E3.log
?? logs/CAP-E6E7.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

## EXPECTED-WARD44-COUNT (recorded before pagination)

- count(*) = 1419  ← acceptance comparator (A-E3-COUNT-KEY)
- count(license_id) = 1419  ← null census (license_id nulls = 0)
- magnitude guard: 0 < 1419 <= 48,888  → PASS
- count-query URL (count(*)):
  `https://data.cityofchicago.org/resource/uupf-x98q.csv?$select=count(*)&$where=ward%20=%2044`
- count-query URL (count(license_id)):
  `https://data.cityofchicago.org/resource/uupf-x98q.csv?$select=count(license_id)&$where=ward%20=%2044`
- HTTP: 200 / 200

## Checkpoints

### Page 1 (offset=0, limit=50000)
- pages done: 1
- cumulative rows: 1419
- HTTP statuses: 200
- retries: 0
- target-file line count (wc -l): 1420
- page rows: 1419 (< 50000 → short page → pagination complete)
- usage-turns: 5
- usage-estimate: ~40k tokens
- projected-cap-breach: false

## Census

- sha256 of target file: `fb1d50a53afab9a2348c16c8cc71884e0811e2a93d132ccfe3e1627cdbf0d28e`
- Total rows: 1419
- EXPECTED-WARD44-COUNT (measured before pagination): 1419
- Row check: 1419 == 1419 → MATCH (no ROW-DELTA-STOP)
- Header verbatim, exact 22 column names:

```
id,license_id,account_number,site_number,legal_name,doing_business_as_name,address,city,state,zip_code,ward,precinct,license_code,license_description,license_number,application_type,license_start_date,expiration_date,date_issued,license_status,latitude,longitude
```

- Distinct `license_id`: 1419
- Distinct `legal_name`: 894
- Empty-field census per column:

```
id: 0
license_id: 0
account_number: 0
site_number: 0
legal_name: 0
doing_business_as_name: 0
address: 0
city: 0
state: 0
zip_code: 0
ward: 0
precinct: 7
license_code: 0
license_description: 0
license_number: 0
application_type: 0
license_start_date: 1
expiration_date: 0
date_issued: 0
license_status: 0
latitude: 35
longitude: 35
```

- Page rows sum arithmetic: 1419 (page 1) = 1419 total → TRUE

## Verdict

**CAPTURE-CLEAN**

- row count 1419 == EXPECTED-WARD44-COUNT 1419 exactly
- header matches select list byte-for-byte
- page sum (1419) == total (1419)
- sha256 recorded
- EXPECTED-WARD44-COUNT with its count-query URL recorded in this census

