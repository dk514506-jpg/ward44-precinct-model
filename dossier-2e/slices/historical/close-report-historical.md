# Close report — CHARGE-2E-SLICES-HISTORICAL-v1

- Charge: `/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SLICES-HISTORICAL-v1.md`
- Seat: retrieval (optional charge), persisted session
- Date: 2026-11-24
- Writable scope used: `/home/greenknight/ward44-model/dossier-2e/slices/historical/` only.
  No git commands were run. Nothing was deleted. No writes outside `slices/historical/`.
- Cost is not recorded here (orchestrator reads the session ledger).
- Outcome: **CAPTURED** (size gate passed; not a skip).

---

## 1. G2 SIZE GATE — measured and printed first

Run before any capture, with the results below.

| measurement | value |
|---|---|
| county-wide row count (`$select=count(*)`) | **511,173** |
| PIN field (`$limit=1`) | **`pin`** |
| PIN format observed | **18-char dashed**, e.g. `17-09-301-010-1088` |
| composed-form probe (`replace`/`substring`, first 500 PINs) | 387 rows returned, form accepted |
| full field list | `pin, document_number, document_type, recorded_date, execution_date, consideration_amount, street, city, state, zip_code, location` |

Decision: a PIN-compatible field is present, and the ward-slice estimate
(387 × 5137/500 ≈ 3,975; actual **6,980**) is far below the 200,000 rule of thumb.
**Gate PASSED.** No SKIP-BY-MEASUREMENT.

## 2. Goal status

| goal | status | evidence |
|---|---|---|
| **G1 SOURCE MANIFEST** | **DONE** | `source_manifest_historical.csv` written before any substantive capture (capture row `PENDING`), then filled with file/sha/row_count. Same donor schema plus `measured_size` on probe rows. `scope=HISTORICAL` on every row. |
| **G2 SIZE GATE** | **DONE** | numbers in §1; manifest probe rows record count=511,173 and composed-form probe=387. |
| **G3 CAPTURE** | **DONE** | `slice-historical-4f2q-h3b7.csv`, 6,980 rows, 11 chunks, no retry needed, composed `replace`/`substring` form used on every query. |
| **G4 CENSUS + CLOSE** | **DONE** | `census.md` (rows, distinct pin10, sha256, derivation before subset test) + this file. |

## 3. Acceptance status

| id | status | note |
|---|---|---|
| **A1** size gate ran, numbers printed | **PASS** | count=511,173; field=`pin`; both printed in §1 and recorded in the manifest. Capture occurred (not a skip). |
| **A2** sha reproduces; non-empty; dash-stripped pin10 derivation printed before subset test; pin10 ⊆ 5,137 universe | **PASS** | sha256 `ef0936db…3d816c` reproduces via `sha256sum`; 6,980 rows ≠ 0; derivation `replace(pin,'-','')[:10]` printed in `census.md` §"pin10 derivation" before the result; out-of-universe rows = **0**; subset TRUE. |
| **A3** skip branch | **N/A** | charge captured; the skip falsifiers do not apply. |
| **A4** no donor-charge overlap; no file outside `slices/historical/` | **PASS** | only `4f2q-h3b7` captured; no parcel-sales/addresses/PTAX files; every write is under `slices/historical/`. |

## 4. Capture and census summary

| property | value |
|---|---|
| rows | **6,980** |
| distinct `pin10` | **2,009** |
| distinct full `pin` | 5,351 |
| distinct `document_number` | 6,153 |
| rows outside 5,137 universe | **0** |
| header equals manifest fields | TRUE |
| recorded_date range | 2013-01-02 → 2015-03-27 |
| chunk count | 11 (500×10 + 137) |
| retries at 250 | 0 |
| sha256 | `ef0936dbf2e46c7a6e815312cda386840089daf47faaf3b9b1f309b6033d816c` |

Vintage boundary matches the dataset description exactly (through 2015-03-27); no
extension beyond the stated window. Every chunk was independently count-checked
(`expected_rows == fetched_rows` on all 11), full detail in `chunk-log-historical.csv`.
The 827 rows sharing a `document_number` are structural (one instrument attached to
multiple parcels), disclosed in `census.md`; no de-duplication was performed.

## 5. Ambiguities encountered (recorded, not silently resolved)

1. **Row counting vs. `wc -l`.** The source `location` field contains embedded
   newlines, so the capture has more physical lines than logical records. All counts
   in this charge are logical CSV records (6,980), and the manifest `row_count` is
   logical. `wc -l` is not a valid check for this file.
2. **Fields of record not enumerated in the charge.** G1 requires a `fields` column
   but the charge does not list a subset. I captured the entire 11-column schema so
   the capture header equals the manifest `fields` exactly. No source column was
   dropped.
3. **One probe call returned HTTP 400.** The initial per-chunk count used the same
   `$order=:id` parameter as row fetches; Socrata rejects ordering on an aggregate.
   I re-issued the count without `$order` and it succeeded. This is a call-shape
   correction inside the pre-lock probe, not a rejection of the composed
   `replace`/`substring` form — that form was accepted on every subsequent call.
4. **Ward-size estimate vs. actual.** The gate estimate extrapolated from the first
   500-PIN chunk (387 → ≈3,975 rows); actual ward rows are 6,980 because later chunks
   (6–9) carry multi-unit parcel clusters. The gate decision is unaffected (both are
   far below 200,000).
5. **`location` captured verbatim.** The field is a multi-line display string
   (address + lat/long), preserved exactly as served. It is not interpreted; no
   coordinates were parsed, reformatted, or validated.

## 6. Files written (all under `dossier-2e/slices/historical/`)

| file | purpose |
|---|---|
| `source_manifest_historical.csv` | G1 manifest: 3 probe rows + 1 capture row, with `measured_size` |
| `slice-historical-4f2q-h3b7.csv` | capture, 6,980 logical rows |
| `chunk-log-historical.csv` | per-chunk pin range, size, retry flag, expected vs fetched rows |
| `census.md` | G4 census/integrity report |
| `close-report-historical.md` | this report |
| `work/01_init.py` | universe derivation + pre-capture manifest |
| `work/02_capture.py` | chunked capture engine (append-per-chunk) |
| `work/03_census.py` | census / subset verifier |
| `work/04_finalize.py` | manifest fill from census values |
| `work/universe.json` | derived 5,137 universe + 11 chunk sets |
| `work/census.json` | census values used to fill the manifest |
| `work/capture-historical.log` | capture transcript |

## 7. Explicitly not done

No donor joins, no interpretation of names or document types, no parcel-sales /
parcel-address / PTAX captures, no context-layer captures, no CRS portal queries,
no git operations, no writes outside `slices/historical/`.
