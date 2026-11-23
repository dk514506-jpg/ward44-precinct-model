# STAGE 4 CENSUS — ACS 2024 5-year block-group retrieval (Ward 44)

STATUS: **COMPLETE** — 23/23 tract requests HTTP 200, 53 block-group rows folded.
One documented **coverage GAP** (`B08201`, `B25031` not published at block-group level);
no values synthesized, no gaps backfilled.

Seat: orchestrator-executed retrieval session. Manifest: `manifests/stage-4-manifest.md`
(sha256 `868a6c9a0903a800b892169c8819ec4e719b7c628b418cc8eeb20e3ff0714d78`).
Source: `https://api.census.gov/data/2024/acs/acs5`, one request per tract.
Probe date / retrieval date: **2026-11-23**.

Every raw response is saved under `raw/stage-4/`. Nothing outside the manifest was fetched
as data; the tract-level diagnostic in §6.1 is a probe only and is **not** in the table.

---

## 1. Retrieval set

The 23 geometry-correct Ward 44 tracts from `deliverables/S4-scout.md` §2b set B. One request
per tract, `for=block group:*&in=state:17 county:031 tract:<6-digit>`, key supplied only via
`CENSUS_API_KEY`.

| tract | HTTP | bytes | BG rows | raw file |
|---|---|---|---|---|
| 17031060400 | 200 | 1,223 | 3 | `raw/stage-4/acs_17031060400.json` |
| 17031060500 | 200 | 778 | 1 | `raw/stage-4/acs_17031060500.json` |
| 17031061000 | 200 | 779 | 1 | `raw/stage-4/acs_17031061000.json` |
| 17031061100 | 200 | 775 | 1 | `raw/stage-4/acs_17031061100.json` |
| 17031061200 | 200 | 773 | 1 | `raw/stage-4/acs_17031061200.json` |
| 17031061500 | 200 | 775 | 1 | `raw/stage-4/acs_17031061500.json` |
| 17031061901 | 200 | 1,434 | 4 | `raw/stage-4/acs_17031061901.json` |
| 17031061902 | 200 | 1,433 | 4 | `raw/stage-4/acs_17031061902.json` |
| 17031062000 | 200 | 1,005 | 2 | `raw/stage-4/acs_17031062000.json` |
| 17031062100 | 200 | 1,224 | 3 | `raw/stage-4/acs_17031062100.json` |
| 17031062200 | 200 | 1,000 | 2 | `raw/stage-4/acs_17031062200.json` |
| 17031062300 | 200 | 777 | 1 | `raw/stage-4/acs_17031062300.json` |
| 17031062400 | 200 | 774 | 1 | `raw/stage-4/acs_17031062400.json` |
| 17031062900 | 200 | 1,229 | 3 | `raw/stage-4/acs_17031062900.json` |
| 17031063000 | 200 | 1,219 | 3 | `raw/stage-4/acs_17031063000.json` |
| 17031063100 | 200 | 998 | 2 | `raw/stage-4/acs_17031063100.json` |
| 17031063200 | 200 | 1,896 | 6 | `raw/stage-4/acs_17031063200.json` |
| 17031063301 | 200 | 1,226 | 3 | `raw/stage-4/acs_17031063301.json` |
| 17031063302 | 200 | 1,439 | 4 | `raw/stage-4/acs_17031063302.json` |
| 17031063303 | 200 | 979 | 2 | `raw/stage-4/acs_17031063303.json` |
| 17031063400 | 200 | 1,001 | 2 | `raw/stage-4/acs_17031063400.json` |
| 17031831900 | 200 | 1,006 | 2 | `raw/stage-4/acs_17031831900.json` |
| 17031832000 | 200 | 781 | 1 | `raw/stage-4/acs_17031832000.json` |
| **total** | **23/23 200** | **24,524** | **53** | 23 files |

Per-request status is also appended to `logs/S4-retrieval.log` (key redacted, `key=<KEY>`).

---

## 2. Output

`tables/acs_2024_blockgroups.csv` — 53 data rows + header, 39 columns:
`geoid, tract, block_group` + 36 variable columns, sorted by `geoid`.

- `geoid` = 12-digit block-group GEOID (`state+county+tract+block group`)
- `tract` = 11-digit tract GEOID
- `block_group` = 1-digit census block group
- UTF-8, LF, comma-separated, no comment line (ACS is official data, not UNOFFICIAL like Stage 2c).

| item | variables requested | status |
|---|---|---|
| D1 Population | `B01003_001E` (+ `_001M`) | populated |
| D2 Tenure | `B25003_001E,_002E,_003E` (+ `_001M,_002M,_003M`) | populated |
| D3 Median HH income | `B19013_001E` (+ `_001M`) | populated, with NA sentinels |
| D4 Education 25+ | `B15003_001E,_022E,_023E,_025E` | populated |
| D5 Household vehicles | `B08201_001E,_002E,_003E` | **all null — GAP, see §6.1** |
| D6 Units in structure | `B25024_001E` … `_011E` (11) | populated |
| D7 Median gross rent | `B25064_001E` | populated, with NA sentinels |
| D7 Rent by bedrooms | `B25031_001E` … `_007E` (8) | **all null — GAP, see §6.1** |

Margin-of-error columns are suffixed `M` and are explicitly scoped to D1–D3 only, per the
manifest: `B01003_001M`, `B25003_001M`, `B25003_002M`, `B25003_003M`, `B19013_001M`.
No other variable has an MOE column in this table.

---

## 3. Acceptance checks

| check | result |
|---|---|
| 53 expected BG rows (±2) | **PASS** — exactly 53 rows, 53 unique GEOIDs |
| every tract 200 or documented GAP | **PASS** — 23/23 = HTTP 200; no request-level GAP |
| no synthesized values | **PASS** — nulls preserved as empty; sentinels preserved verbatim |
| MOE columns labeled | **PASS** — 5 `_M` columns, D1–D3 only |
| key redaction: repo scan = 0 hits | **PASS** — 40-char key, 347 files scanned (incl. `.git`), **0 hits** |

Supporting checks:

- 53 unique `geoid` values; 0 duplicates; 23 distinct tracts.
- Every raw response header is identical to the requested variable order plus
  `state,county,tract,block group`; row counts per file match the JSON array lengths.
- Per-row arithmetic (all 53 rows, 0 exceptions):
  - tenure `_002E + _003E == _001E`
  - units-in-structure `_002E … _011E` sum `== _001E`
  - education `_022E + _023E + _025E <= _001E`
- Ward total (unapportioned, all 53 BGs): population **66,065**; households **38,461**
  (ratio 1.72, plausible).

---

## 4. sha256 of output

```
00d8a48e435c60d7499debbfb5a444e14ba711f0c49f54a16681bd9df6b73630  tables/acs_2024_blockgroups.csv
```

File size 7,546 bytes; 54 lines (header + 53).

---

## 5. Provenance

- Raw directory: `raw/stage-4/` — 23 files, 24,524 bytes total.
- Filenames are exactly `acs_<11-digit tract>.json` as the manifest specifies.
- Raw bodies are the **unmodified** API JSON arrays (header + rows); no post-processing.
- The CSV is a deterministic projection of the raw files: header-mapped by variable name
  (not by position), sorted by `geoid`.

---

## 6. Findings / anomalies (reported, not tuned)

### 6.1 MATERIAL — `B08201` and `B25031` are not published at block-group level

All 10 requested columns from these two tables are `null` in every one of the 53 rows
(`B08201_001E/002E/003E`, `B25031_001E`…`_007E`). The requests still returned HTTP 200;
the API returns `null` for variables unavailable at the requested geography.

Diagnostic probe (not saved, not used in the table), confining to tract `060400`
(GEOID 17031060400):

| geography | `B08201_001E` | `B25031_001E` | `B25064_001E` (control) |
|---|---|---|---|
| tract 060400 | 1,578 | 1,991 | 1,991 |
| block groups 1–3 | `null` | `null` | 1,866 / 2,536 / 2,815 |

Interpretation: the tables exist and carry values, but ACS 2024 5-year does **not** tabulate
them at block group (level 150). This is a publication-coverage GAP, not an HTTP or key
failure. Scout §1d inferred BG availability from group-metadata HTTP 200; metadata proves the
group exists, not that every table in it is published at every geography.

Handling: columns retained (manifest says one column per variable), values left empty.
**No tract-level values were upsampled into block groups.** If D5 or D7-by-bedrooms is
required at BG resolution, that needs a principal ruling on an alternative table or an
explicit tract-level (off-manifest) retrieval; this seat did neither.

### 6.2 Sentinel values in median tables (verbatim, not adjusted)

ACS negative sentinels appear in 9 cells, concentrated in 5 block groups. They are legitimate
API values and are carried through unchanged.

| geoid | variable | value | meaning |
|---|---|---|---|
| 170310605001 | `B25064_001E` | -666666666 | estimate not available |
| 170310619024 | `B19013_001E` | -666666666 | estimate not available |
| 170310619024 | `B25064_001E` | -666666666 | estimate not available |
| 170310619024 | `B19013_001M` | -222222222 | MOE not available |
| 170310623001 | `B19013_001M` | -333333333 | MOE sentinel (open-ended median interval) |
| 170310632001 | `B19013_001E` | -666666666 | estimate not available |
| 170310632001 | `B19013_001M` | -222222222 | MOE not available |
| 170310633013 | `B19013_001E` | -666666666 | estimate not available |
| 170310633013 | `B19013_001M` | -222222222 | MOE not available |

**Beware downstream:** summing or averaging `B19013_001E`/`B25064_001E` across block groups
will be poisoned by sentinels. Stage 4b apportionment must treat them as null (and medians
are not apportionable by area weight anyway; use count tables for aggregation).

### 6.3 Zero-population block group

`170310619024` has population **0**. Its income and rent medians are the NA sentinel — an
internally consistent result, not a retrieval defect. Retained, not dropped.

### 6.4 Special 8xxx tracts verified

The two retained special-range tracts are **not** empty or trivially small:

| tract | BG | population |
|---|---|---|
| 17031831900 | 1 | 1,282 |
| 17031831900 | 2 | 1,709 |
| 17031832000 | 1 | 1,874 |

Retained. (The other two 8xxx tracts from the scout's 30-tract superset are outside the
geometry-correct 23 and were not requested.)

### 6.5 `B25024_011E` (mobile homes) sums to zero

All 53 rows report 0, while the structure components sum exactly to `B25024_001E` in every
row. Legitimate result for this housing stock; retained.

### 6.6 Row-count reconciliation

53 BGs returned across the 23 tracts, matching the scout's measured "total BGs available
inside the 23 tracts = 53". The scout's **51** figure is the subset touching the ward;
the 2-BG difference is BGs inside in-ward tracts but not intersecting M4. Those rows are
retained (they are in-manifest) and will naturally receive zero apportionment weight in
Stage 4b.

---

## 7. Reproducibility

Retrieval and fold were driven by scripts held outside the repository (scratchpad), reading
the key from `CENSUS_API_KEY` only. Re-running is deterministic for the same raw files; the
API itself may revise estimates in future vintages. To reproduce offline, fold
`raw/stage-4/acs_*.json` in filename order with header-name mapping.

Key handling: key stored at `~/.census_api_key` (mode 600, outside repo) and passed as an
environment variable. It never entered a request log, a raw file, the CSV, or this
deliverable. Redaction scan: 347 repo files inspected, exact-string match **0**.

---

## 8. Notes for the gate

- Manifest sha256 recorded above was computed from the in-repo manifest at retrieval time;
  re-hash at gate if the manifest is amended.
- `raw/stage-4/` is **not** copied to `verified/stage-4/` — that is the orchestrator's gate
  action per the charter, not the seat's.
- Open decision: whether to accept D5 and D7-by-bedrooms as declared GAPs (current table) or
  authorize a tract-level retrieval. No data has been fetched for a fallback.

S4-CENSUS-OK
