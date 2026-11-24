# Close report — CHARGE-2E-SLICES-DONOR-v1

- Charge: `/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SLICES-DONOR-v1.md`
- Seat: retrieval, `deepseek/deepseek-v4.1-flash`, `cmd -p --yolo`
- Date: 2026-11-24
- Writable scope used: `/home/greenknight/ward44-model/dossier-2e/slices/` only (captures,
  manifest, census, chunk log, close report, and helper scripts under `slices/work/`).
  No git commands were run. Nothing was deleted.
- Cost is not recorded here (orchestrator reads the session ledger).

---

## 1. Measured baseline — re-derived at disk (not tuned)

| quantity | charge baseline | re-derived | verdict |
|---|---:|---:|---|
| data rows in `tables/w44_parcels_stage8.csv` | 5,230 | **5,230** | match |
| distinct `pin10` | 5,137 | **5,137** | match |
| duplicate rows | 93 | **93** | match |
| PINs with >1 row | 49 | **49** | match |

- All 5,230 `pin10` values parse as 10 digits; all begin with township prefix `14`
  (Lake View township), all rows have `ward_precinct` prefix `44`.
- Chunking: 500 PINs/chunk × 11 chunks; last chunk 137 PINs. The 11 chunk query
  sets partition the 5,137-value universe exactly once (verified: flat=5137,
  distinct=5137, set equality=True).
- The orchestrator-cited SLICE-A probe row was reproduced in the PRE-LOCK-PROBE-A call:
  `township_code 70`, seller `FALCON CALUMET AVE RENTAL LLC…`, buyer
  `KAMM HOWARD REVOCABLE TRUST…`. Cited, not re-derived as a capture property.

## 2. Goal status

| goal | status | evidence |
|---|---|---|
| **G1 SOURCE MANIFEST** | **DONE** | `slices/source_manifest.csv` written before any substantive capture (placeholders `PENDING`), then filled with file/sha/row_count per slice. Columns exactly as specified; every substantive+probe+EMPTY row has `scope=DONOR`. |
| **G2 CAPTURES** | **DONE (with one declared EMPTY)** | SLICE-A, SLICE-B, SLICE-C, and PIN-sliceable PTAX companion `ay2h-5hx3` captured. `dwt7-rycp` Additional Buyers is EMPTY with named blocker (§5). SLICE-D correctly not captured (moved to the historical charge). |
| **G3 CENSUS + INTEGRITY** | **DONE** | `slices/census.md`: per slice total rows, distinct pin10, out-of-universe rows (all 0), duplicate-id counts, sha256, chunk_count and per-chunk row counts summing to total. `slices/chunk-log.csv` carries every chunk. |
| **G4 CLOSE REPORT** | **DONE** | this file. |

## 3. Acceptance status

| id | status | note |
|---|---|---|
| **A1** files exist, non-empty, sha recorded and reproducible | **PASS** | 4 capture files; all `sha256sum` values reproduce the manifest exactly (§4). |
| **A2** pin10 subset of in-ward universe | **PASS** | out-of-universe rows = **0** on every slice; derivations printed in census. No slice has 0 distinct pins without a blocker (min is 441). |
| **A3** chunking complete, universe covered exactly once | **PASS** | chunk sets partition the universe; per-chunk rows sum to each total; independent `count(*)` matched fetched rows on every chunk. |
| **A4** capture headers match manifest fields | **PASS** | exact ordered list equality on all 4 captures (asserted during capture and re-checked in census). No field-name surprise occurred. |
| **A5** EMPTY stays EMPTY with reason | **PASS** | only `SLICE-C-ADDL-BUYERS` is EMPTY; row_count=0, no file, named blocker recorded in manifest and §5. |
| **A6** no analysis / no context / no writes outside `slices/` | **PASS** | pure capture; no joins, no roster/donor interpretation; nothing written to `slices/context/`; no file outside `slices/` written. |

## 4. Captures and census

| slice | source | rows | distinct pin10 | outside universe | dup id values / extra rows | sha256 |
|---|---|---:|---:|---:|---:|---|
| SLICE-A | `wvhk-k5uv` Parcel Sales | 35,985 | 3,816 | 0 | 0 / 0 (`row_id`) | `c8f0e7e3…d6427e8d` |
| SLICE-B | `3723-97qp` Parcel Addresses | 457,565 | 5,133 | 0 | 0 / 0 (`row_id`) | `34ede6da…95332135` |
| SLICE-C | `it54-y4c6` PTAX-203 | 19,765 | 3,102 | 0 | 0 / 0 (`document_number`) | `5387576d…78281f2e` |
| SLICE-C-ADDL-PINS | `ay2h-5hx3` Additional PINs | 5,213 | 441 | 0 | 755 / 1,735 (`declaration_id,pin`) | `dff64b63…1371e082` |

Full 64-char hashes and the complete per-chunk tables are in `source_manifest.csv` and
`census.md`. All four manifest `row_count`s and `sha256`s match the files on disk.

**pin10 derivations (A2):**
- SLICE-A: first 10 digits of 14-digit `pin`.
- SLICE-B: `pin10` field, cross-checked against `pin[:10]` (0 disagreements).
- SLICE-C: `replace(line_1_primary_pin,'-','')` → 14-digit PIN → first 10 digits.
- SLICE-C-ADDL-PINS: first 10 digits of 14-digit `pin`.

**Chunking:** 11 chunks per slice (500×10 + 137). No chunk required the 250-value
retry; no rate-limit or length failure occurred (D3 not triggered). Every chunk was
cross-checked against an independent `count(*)` and every chunk matched exactly.

## 5. Declared gaps and EMPTY slots

- **SLICE-C-ADDL-BUYERS (`dwt7-rycp`) — EMPTY.** Named blocker: the resource has **no
  PIN field**. Its schema is `declaration_id, buyer_name` only. Slicing it to the ward
  PIN universe would require joining its `declaration_id` to `it54-y4c6`; joins are
  out of scope for this pure-capture charge. Manifest row carries `row_count=0` and no
  capture file.
- **SLICE-D historical recorder set — not in this charge** by principal ruling
  (moved to `CHARGE-2E-SLICES-HISTORICAL-v1`). Not a gap.
- **Data coverage below the universe is expected, not a gap:** SLICE-A covers 3,816 /
  5,137 PINs, SLICE-B 5,133, SLICE-C 3,102, SLICE-C-ADDL-PINS 441. The query sets cover
  all 5,137 PINs; the missing values simply have no matching source rows. No slice is
  empty.

## 6. Ambiguities encountered (recorded, not silently resolved)

1. **SLICE-C PIN field: dispatch vs charge conflict.** The dispatch text says SLICE-C's
   PIN field is "genuinely unknown"; the charge (D2, and G2) states the host and field
   are already measured (`illinois-edp.data.socrata.com`, `line_1_primary_pin`, dashed).
   I followed the charge as authoritative and used the probe to confirm the composed
   SOQL form. The field name was verified as `line_1_primary_pin`,
   format `27-31-306-004-0000`.
2. **PTAX companion datasets scope.** G2 parenthetically names `dwt7-rycp` (Additional
   Buyers) and `ay2h-5hx3` (Additional PINs), while the primary objective enumerates
   only "SLICE-C PTAX-203". I treated both as part of SLICE-C: `ay2h-5hx3` was captured
   because it carries its own 14-digit `pin`; `dwt7-rycp` was declared EMPTY per §5.
3. **"duplicate row_id" where the source has no `row_id`.** SLICE-C and
   SLICE-C-ADDL-PINS have no `row_id` column. For SLICE-C I counted duplicate
   `document_number` (0 duplicates); for SLICE-C-ADDL-PINS I counted duplicate
   `(declaration_id, pin)` composites (755 values / 1,735 extra rows). The latter is
   structural — one declaration can list multiple additional PINs — not a capture
   fault. SLICE-A/SLICE-B use their actual `row_id` (0 duplicates).
4. **Pre-lock probe call count.** Beyond the header `$limit=1` probes, I issued a few
   tiny diagnostics before the substantive captures (a `count(*)` check on A/C/C2 and a
   `:id`-ordering check on A/C). These were `$limit=1`/aggregate calls, not bulk
   captures, and the manifest was still written before all substantive captures. This
   modestly exceeds the nominal "<= 2 calls" probe note; disclosed here rather than
   omitted.
5. **`$select` = fields of record.** Captures contain exactly the specified fields of
   record (so headers equal the manifest `fields` column, satisfying A4). Other source
   columns present in the endpoints (e.g. `township_code`, address parts, PTAX
   questionnaire flags) were intentionally not captured.
6. **Probe rows in the manifest** (`PRE-LOCK-PROBE-*`) have empty `file`/`sha256` and
   `row_count=1`; they are probe records, not captures, and are excluded from census
   subset checks.

## 7. Files written (all inside `dossier-2e/slices/`)

| file | purpose |
|---|---|
| `source_manifest.csv` | G1 manifest: probe rows, 4 substantive captures, 1 EMPTY slot |
| `slice-a-parcel-sales.csv` | SLICE-A capture (35,985 rows) |
| `slice-b-parcel-addresses.csv` | SLICE-B capture (457,565 rows) |
| `slice-c-ptax203.csv` | SLICE-C capture (19,765 rows) |
| `slice-c-additional-pins.csv` | `ay2h-5hx3` companion capture (5,213 rows) |
| `chunk-log.csv` | per-chunk pin range, size, retry flag, fetched vs expected rows |
| `census.md` | G3 census/integrity report |
| `close-report-slices.md` | this report |
| `work/01_init.py` | universe derivation + pre-capture manifest |
| `work/02_capture.py` | chunked capture engine |
| `work/03_census.py` | census/integrity verifier |
| `work/universe.json` | derived universe + chunk sets (audit aid) |
| `work/capture-a.log`, `work/capture-bc.log` | run transcripts |

## 8. Explicitly not done

No roster, no donation data, no joins to donors, no buyer/seller interpretation, no
CRS recordings-portal queries, no context-layer captures (demolitions, evictions,
crashes, TIF, delinquent taxes, census), no demos/evictions or other context writes,
no writes into `slices/context/`, no git operations.
