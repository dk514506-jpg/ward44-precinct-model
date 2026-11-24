# CLOSE REPORT — CHARGE-2E-SLICES-CENSUS-v1

Seat: retrieval seat (census leg), workspace `dossier-2e/slices/census/`
Closed: 2026-11-24
Status: **DONE — LIVE CLOSE (key available)**

## Goal status

| Goal | Status | Evidence |
|---|---|---|
| G1 REQUEST MANIFEST | DONE | `source_manifest_census.csv` — 5 rows, written before the first HTTP request, updated after each capture with sha256 + row_count |
| G2 CAPTURE | DONE | 5 request groups captured, all HTTP 200 JSON, all response bodies persisted under `artifacts/` |
| G3 OUTPUT | DONE | `w44_context_census.csv` — 460 rows, 23 distinct tract GEOIDs, 4 labeled vintages |
| G4 CLOSE REPORT | DONE | this file |

## Acceptance

| Item | Result |
|---|---|
| A1 — exactly 23 distinct tract GEOIDs | **PASS** — 23 derived from `tables/acs_2024_blockgroups.csv` (53 blockgroup rows → 23 distinct 11-char tract prefixes), printed before any call; no tuning. Output distinct-GEOID count = 23. |
| A2 — labeled vintage + source_dataset on every row; gaps carry EMPTY + reason | **PASS** — 0 unlabeled rows; 1 declared-gap row (see below); every value row carries vintage and source_dataset |
| A3 — fixed-string key grep returns 0 hits | **PASS** — in-process fixed-string scan over all 13 files in the seat: `hits=0` (`leak-scan-summary.txt`) |
| A4 — manifest precedes captures; every capture listed with sha | **PASS** — skeleton manifest written at line 130 before the request loop at line 213; each artifact's sha256 and row_count appended after its capture |
| A5 — no Socrata, no donor data, no writes outside `slices/census/` | **PASS** — no sales/address/PTAX artifacts; all 9 files I wrote are inside the seat; verified by timestamp triage that `slices/work/`, `chunk-log.csv`, `seat-donor.log`, `source_manifest.csv` belong to the parallel donor seat, not this one |

## Captures (manifest-listed, sha-verified)

| request_id | vintage | dataset | vars | records | sha256 (prefix) |
|---|---|---|---|---|---|
| CEN-2010SF1 | 2010 | dec/sf1 | P001001, H004001, H004002, H004003, H004004 | 1319 | 1ade16ed… |
| CEN-2020PL | 2020 | dec/pl | P1_001N | 1332 | 7e39a82d… |
| CEN-2020DHC-H4 | 2020 | dec/dhc | H4_001N, H4_002N, H4_003N, H4_004N | 1332 | b58e6c21… |
| CEN-ACS2014-5YR | 2010-2014 | acs/acs5 | B25064_001E, B19013_001E, B25003_001E, B25003_003E | 1319 | e90ab4b2… |
| CEN-ACS2024-5YR | 2020-2024 | acs/acs5 | same four | 1332 | 8d72c9bf… |

`row_count` = data records excluding the header row. All 5 requests are county-scoped
(`for=tract:*&in=state:17+county:031`) and filtered to the 23 derived GEOIDs at load,
never by editing the GEOID list.

## Output shape

460 rows = 23 tracts × 20 tract-vintage-variable cells:
- 2010 SF1: 5 variables
- 2020 PL: 1
- 2020 DHC H4: 4
- 2010-2014 ACS: 4 + 1 derived
- 2020-2024 ACS: 4 + 1 derived

Columns: `geoid, vintage, variable, value, source_dataset, reason`.
`renter_share` is labeled `derived` (B25003_003E / B25003_001E); value is the
unrounded ratio to 6 decimals.

## Correctness cross-checks (independent of the API's own arithmetic)

- **2010 tenure identity**: H004001 = H004002 + H004003 + H004004 holds for all 23 tracts (0 mismatches). This confirms the four variables are the tenure block, not an occupancy block.
- **2020 tenure identity**: H4_001N = H4_002N + H4_003N + H4_004N holds for all 23 tracts (0 mismatches). This confirms DHC H4 is tenure, and that H3 occupancy was correctly excluded.
- **2024 ACS tract total vs source blockgroups**: B25003_001E per tract equals the sum of `acs_2024_blockgroups.csv` B25003_001E over that tract's blockgroups for all 23 tracts (0 mismatches). The tract universe and geocode join are therefore self-consistent.
- **Coverage**: every one of the 5 calls returned a record for all 23 target tracts (missing = 0 each). D2 (2010-vintage ACS GEOID resolution) did not fire — all 23 2014-vintage tract GEOIDs resolved.

## Declared gaps

1. `17031060500` / `2020-2024` / `B25064_001E` — raw response value `-666666666`
   (Census "no data / not applicable" annotation for median contract rent).
   Written as EMPTY value with reason `census annotation -666666666 (no data / not applicable)`.
   Not substituted, not backfilled. RAW value preserved in `artifacts/CEN-ACS2024-5YR.json`.

No other annotation cells occur in the 23 target tracts across all five captures
(verified by exhaustive scan of the joined artifacts: exactly 1 annotation cell).

## Key handling

- `CENSUS_API_KEY` was read **only** via `os.environ` inside `capture_census.py` and `leak_scan.py`.
- The key was never passed as a command-line argument, never echoed, never printed.
- The keyed request URL was assembled in memory inside the process and handed straight to `urllib`; no keyed URL was written to any file or log. The script also carries a redaction guard that would rewrite any occurrence of the key in a response body before persistence — it fired 0 times (Census does not echo the key).
- Post-run in-process scan of every file in the seat: `key_leak_files=0`; independent fixed-string scan: `hits=0`.
- **Near-miss log: none.** No point at which the key was about to be placed on a command line, in a log line, or in a persisted URL.

## Ambiguities / notes for the orchestrator

- `variables` in the manifest is a semicolon-joined list; `geoids_path` records the absolute
  path of `geoids_tracts.csv` (the derived, printed 23-GEOID list), which is itself kept on disk
  as the audit trail for the tract universe.
- `renter_share` is emitted per ACS vintage only (2020-2024 and 2010-2014), labeled `derived`,
  because B25003 exists in ACS but not in the decennial tenures captured here.
- Launch-script and scan source (`derive_geoids.py`, `capture_census.py`, `leak_scan.py`)
  are left in place as the reproducibility record; the seat was not cleaned.
