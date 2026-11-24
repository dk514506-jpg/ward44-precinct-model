# Census — CHARGE-2E-SLICES-HISTORICAL-v1

- Dataset: `4f2q-h3b7` — Foreclosures, Mortgages, and Quit Claim Deeds, 2013 through March 27, 2015
- Endpoint: `https://datacatalog.cookcountyil.gov/resource/4f2q-h3b7.csv`
- Scope: `HISTORICAL` (narrative-history layer; not an input to dossier acceptance)
- Capture file: `slice-historical-4f2q-h3b7.csv`
- Captured: 2026-11-24 (11 chunks of ≤500 in-ward PINs; no retry triggered)
- Row counts here are logical CSV records (the `location` field contains embedded
  newlines, so `wc -l` is not a valid row count).

## G2 size gate — measured before capture

| measurement | value |
|---|---|
| county-wide row count (`$select=count(*)`) | **511,173** |
| PIN field (`$limit=1` header) | `pin` |
| PIN format | 18-character dashed, e.g. `17-09-301-010-1088` (all 6,980 captured rows match) |
| first-500-PIN chunk count (composed-form probe) | 387 |
| full field list | `pin, document_number, document_type, recorded_date, execution_date, consideration_amount, street, city, state, zip_code, location` |

Gate decision: a PIN-compatible field exists and the measured ward estimate
(387 rows × 5137/500 ≈ 3,975; actual 6,980) is far below the 200,000 rule-of-thumb.
**Gate PASSED → capture performed.**

## Universe (re-derived at disk, not tuned)

| quantity | charge baseline | re-derived | verdict |
|---|---:|---:|---|
| data rows in `tables/w44_parcels_stage8.csv` | 5,230 | **5,230** | match |
| distinct `pin10` | 5,137 | **5,137** | match |
| all pin10 values 10-digit | — | 5,137 / 5,137 | ok |

Chunk sets: 500 × 10 + 137 = 11 chunks covering the 5,137-value universe exactly once.

## pin10 derivation (printed BEFORE the subset test, per A2)

`pin10 = replace(pin, '-', '')[:10]`
Example: `pin = 17-09-301-010-1088 → 1709301010`.

The `pin` field is 18 characters with four dashes. The query normalizes with
`replace(pin,'-','')` before `substring(...,1,10)`; a substring applied directly to
the dashed form would match 0 rows silently. The composed form executed on every
chunk and on the count probe.

## Capture census

| property | value |
|---|---|
| logical rows | **6,980** |
| non-empty | **YES** |
| distinct `pin10` | **2,009** |
| distinct full `pin` | 5,351 |
| distinct `document_number` | 6,153 |
| rows whose pin10 is outside the 5,137 universe | **0** |
| subset of in-ward universe | **TRUE** |
| capture header equals manifest `fields` | **TRUE** |
| recorded_date range | 2013-01-02 → 2015-03-27 |
| sha256 | `ef0936dbf2e46c7a6e815312cda386840089daf47faaf3b9b1f309b6033d816c` |

`sha256sum slice-historical-4f2q-h3b7.csv` reproduces the manifest value exactly.

## Per-chunk table (all count-matched independently)

Every chunk was cross-checked with an independent `$select=count(*)` on the same
PIN set before writing; `expected_rows == fetched_rows` on all 11 chunks.

| chunk | first pin10 | last pin10 | pins | retry | rows |
|---|---|---|---:|---|---:|
| 01 | 1420104001 | 1420124015 | 500 | N | 387 |
| 02 | 1420124016 | 1420304010 | 500 | N | 381 |
| 03 | 1420304011 | 1420323033 | 500 | N | 412 |
| 04 | 1420323035 | 1420408053 | 500 | N | 530 |
| 05 | 1420408054 | 1420420046 | 500 | N | 501 |
| 06 | 1420420049 | 1421308074 | 500 | N | 809 |
| 07 | 1421308075 | 1428105062 | 500 | N | 1,076 |
| 08 | 1428105063 | 1428120043 | 500 | N | 1,087 |
| 09 | 1428120044 | 1429209012 | 500 | N | 1,147 |
| 10 | 1429209013 | 1429227020 | 500 | N | 501 |
| 11 | 1429227021 | 1429999001 | 137 | N | 149 |
| **total** | | | **5,137** | | **6,980** |

Full per-chunk detail: `chunk-log-historical.csv`.

## Document types present (counts only, no interpretation)

| document_type | rows |
|---|---:|
| MORTGAGE | 6,106 |
| QUIT CLAIM DEED | 653 |
| LIS PENDENS FORECLOSURE | 107 |
| CORRECTED MORTGAGE | 82 |
| CORRECTED QUIT CLAIM DEED | 27 |
| AMENDED LIS PENDENS FORECLOSURE | 4 |
| CORRECTED LIS PENDENS FORECLOSURE | 1 |

## Structural note: duplicate `document_number`

827 rows share a `document_number` with another row (6,980 rows / 6,153 distinct
numbers). This is expected structurally: one recorded instrument can be attached to
multiple parcels, and the capture is parcel-keyed. It is not a capture fault and no
rows were dropped. No de-duplication was performed (pure capture).
