# Census + integrity — donor slices (CHARGE-2E-SLICES-DONOR-v1)

Generated at disk from the capture files. No values interpreted.

## PIN universe derivation

- Input: `tables/w44_parcels_stage8.csv` (read-only).
- Data rows read: **5,230**.
- Distinct `pin10`: **5,137**.
- Duplicate rows: 93 across 49 duplicated PINs.
- Chunking: 500 PINs/chunk x 11 chunks (last chunk 137 PINs).
- Chunk partition covers the universe exactly once: **True** (flat=5137, distinct=5137).
- In-ward universe used for every subset check below is this 5,137-value set.

## Summary

| slice | file | rows | distinct pin10 | rows outside universe | dup id values / extra rows | sha256 (matches manifest) |
|---|---|---:|---:|---:|---:|---|
| SLICE-A | `slice-a-parcel-sales.csv` | 35,985 | 3,816 | 0 | 0 / 0 | YES |
| SLICE-B | `slice-b-parcel-addresses.csv` | 457,565 | 5,133 | 0 | 0 / 0 | YES |
| SLICE-C | `slice-c-ptax203.csv` | 19,765 | 3,102 | 0 | 0 / 0 | YES |
| SLICE-C-ADDL-PINS | `slice-c-additional-pins.csv` | 5,213 | 441 | 0 | 755 / 1735 | YES |

## Per-slice detail

### SLICE-A

- file: `slice-a-parcel-sales.csv` (4,318,273 bytes)
- rows: **35,985**; distinct pin10: **3,816** (universe 5,137)
- pin10 derivation: first 10 digits of 14-digit `pin`
- rows with pin10 outside in-ward universe: **0**
- unparseable pin values (not 10 digits after normalization): 0
- duplicate id check on row_id: 0 id values occur >1x; 0 extra rows.
- year span: 1999..2026 (29 distinct years)
- sha256: `c8f0e7e3d4f60baa484129fcbc27881a5f5448eae6fa45e751f80284d6427e8d`
- manifest sha256: `c8f0e7e3d4f60baa484129fcbc27881a5f5448eae6fa45e751f80284d6427e8d` -> MATCH
- manifest row_count: 35985 -> MATCH
- capture header == manifest fields: **YES**
- chunk rows sum: 35,985 -> MATCH
- chunk_count: 11 (per-chunk rows below)

| chunk | PINs | PIN range | rows |
|---:|---:|---|---:|
| 0 | 500 | 1420104001..1420124015 | 1,516 |
| 1 | 500 | 1420124016..1420304010 | 1,530 |
| 2 | 500 | 1420304011..1420323033 | 1,642 |
| 3 | 500 | 1420323035..1420408053 | 2,336 |
| 4 | 500 | 1420408054..1420420046 | 2,453 |
| 5 | 500 | 1420420049..1421308074 | 4,431 |
| 6 | 500 | 1421308075..1428105062 | 7,049 |
| 7 | 500 | 1428105063..1428120043 | 4,719 |
| 8 | 500 | 1428120044..1429209012 | 7,073 |
| 9 | 500 | 1429209013..1429227020 | 2,544 |
| 10 | 137 | 1429227021..1429999001 | 692 |

### SLICE-B

- file: `slice-b-parcel-addresses.csv` (47,926,968 bytes)
- rows: **457,565**; distinct pin10: **5,133** (universe 5,137)
- pin10 derivation: `pin10` field (cross-checked against first 10 digits of 14-digit `pin`)
- rows with pin10 outside in-ward universe: **0**
- unparseable pin values (not 10 digits after normalization): 0
- duplicate id check on row_id: 0 id values occur >1x; 0 extra rows.
- year span: 1999..2026 (28 distinct years)
- sha256: `34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135`
- manifest sha256: `34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135` -> MATCH
- manifest row_count: 457565 -> MATCH
- capture header == manifest fields: **YES**
- chunk rows sum: 457,565 -> MATCH
- chunk_count: 11 (per-chunk rows below)

| chunk | PINs | PIN range | rows |
|---:|---:|---|---:|
| 0 | 500 | 1420104001..1420124015 | 20,166 |
| 1 | 500 | 1420124016..1420304010 | 21,830 |
| 2 | 500 | 1420304011..1420323033 | 20,945 |
| 3 | 500 | 1420323035..1420408053 | 25,784 |
| 4 | 500 | 1420408054..1420420046 | 27,085 |
| 5 | 500 | 1420420049..1421308074 | 56,603 |
| 6 | 500 | 1421308075..1428105062 | 82,235 |
| 7 | 500 | 1428105063..1428120043 | 59,696 |
| 8 | 500 | 1428120044..1429209012 | 106,557 |
| 9 | 500 | 1429209013..1429227020 | 28,952 |
| 10 | 137 | 1429227021..1429999001 | 7,712 |

### SLICE-C

- file: `slice-c-ptax203.csv` (2,737,745 bytes)
- rows: **19,765**; distinct pin10: **3,102** (universe 5,137)
- pin10 derivation: `replace(line_1_primary_pin,'-','')` -> 14-digit pin, then first 10 digits
- rows with pin10 outside in-ward universe: **0**
- unparseable pin values (not 10 digits after normalization): 0
- duplicate id check on document_number (surrogate; no row_id column in this capture): 0 id values occur >1x; 0 extra rows.
- rows with `line_1_county` != 'Cook': 0
- sha256: `5387576de7b47e941beb06f8c23eb061aa74bbb7a24af40cafdfc3be78281f2e`
- manifest sha256: `5387576de7b47e941beb06f8c23eb061aa74bbb7a24af40cafdfc3be78281f2e` -> MATCH
- manifest row_count: 19765 -> MATCH
- capture header == manifest fields: **YES**
- chunk rows sum: 19,765 -> MATCH
- chunk_count: 11 (per-chunk rows below)

| chunk | PINs | PIN range | rows |
|---:|---:|---|---:|
| 0 | 500 | 1420104001..1420124015 | 874 |
| 1 | 500 | 1420124016..1420304010 | 918 |
| 2 | 500 | 1420304011..1420323033 | 981 |
| 3 | 500 | 1420323035..1420408053 | 1,394 |
| 4 | 500 | 1420408054..1420420046 | 1,501 |
| 5 | 500 | 1420420049..1421308074 | 2,424 |
| 6 | 500 | 1421308075..1428105062 | 3,349 |
| 7 | 500 | 1428105063..1428120043 | 2,445 |
| 8 | 500 | 1428120044..1429209012 | 4,065 |
| 9 | 500 | 1429209013..1429227020 | 1,417 |
| 10 | 137 | 1429227021..1429999001 | 397 |

### SLICE-C-ADDL-PINS

- file: `slice-c-additional-pins.csv` (247,289 bytes)
- rows: **5,213**; distinct pin10: **441** (universe 5,137)
- pin10 derivation: first 10 digits of 14-digit `pin`
- rows with pin10 outside in-ward universe: **0**
- unparseable pin values (not 10 digits after normalization): 0
- duplicate id check on (declaration_id, pin) composite: 755 id values occur >1x; 1735 extra rows.
- sha256: `dff64b63fe940e7ca81cb80dbb5d915aa036916873332883991d02d51371e082`
- manifest sha256: `dff64b63fe940e7ca81cb80dbb5d915aa036916873332883991d02d51371e082` -> MATCH
- manifest row_count: 5213 -> MATCH
- capture header == manifest fields: **YES**
- chunk rows sum: 5,213 -> MATCH
- chunk_count: 11 (per-chunk rows below)

| chunk | PINs | PIN range | rows |
|---:|---:|---|---:|
| 0 | 500 | 1420104001..1420124015 | 111 |
| 1 | 500 | 1420124016..1420304010 | 121 |
| 2 | 500 | 1420304011..1420323033 | 83 |
| 3 | 500 | 1420323035..1420408053 | 173 |
| 4 | 500 | 1420408054..1420420046 | 62 |
| 5 | 500 | 1420420049..1421308074 | 659 |
| 6 | 500 | 1421308075..1428105062 | 2,527 |
| 7 | 500 | 1428105063..1428120043 | 676 |
| 8 | 500 | 1428120044..1429209012 | 616 |
| 9 | 500 | 1429209013..1429227020 | 129 |
| 10 | 137 | 1429227021..1429999001 | 56 |

## EMPTY slot

- **SLICE-C-ADDL-BUYERS** (`dwt7-rycp`, PTAX-203 Additional Buyers): EMPTY. Named blocker: the resource has no PIN field — its schema is `declaration_id, buyer_name` only. PIN-slicing it to the ward universe would require an out-of-scope join on `declaration_id` to `it54-y4c6`; this charge performs no joins. No capture file was produced; manifest row carries row_count=0.

## Notes

- `SLICE-C` source PINs are dashed (`line_1_primary_pin`); normalization strips dashes to a 14-digit PIN, then takes the first 10 digits. No dashed values leaked into the pin10 sets.
- `SLICE-B` carries multiple years per PIN; the large row count is expected (defect D1) and is reported separately from the distinct-PIN count.
- Every chunk was fetched with `$order=:id`, `$limit=50000`, `$offset` pagination, and an independent `count(*)` cross-check; no chunk needed the 250-value retry (see `chunk-log.csv`).
- No donor/roster analysis, no joins, no context-layer captures were performed.

