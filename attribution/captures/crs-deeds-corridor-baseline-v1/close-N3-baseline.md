# CLOSE — Seat N3 corridor-baseline deed capture (CHARGE-ATTR-N3-CORRIDOR-BASELINE-CAPTURE-v1)

STATUS: CLOSED (skeleton written before first fetch; completion marker added last).

## LANE / BILLING (verbatim from brief)

This seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## CHARGE PIN

- Charge: `attribution/CHARGE-ATTR-N3-CORRIDOR-BASELINE-CAPTURE-v1.md`
- sha256 measured: `1450dfb58a4e55d2190364293ef840101e4bb9d395508ab3f82ac419bdc6531c`
- sha16 pin: `1450dfb58a4e55d2` — MATCH (verified as first action).

## INPUT / PARENT GATES (verified before first fetch; re-checked at close: 0 drift)

| artifact | sha256 measured | authority | result |
|---|---|---|---|
| attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv | 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b | charge pin 95be4f54…397b | MATCH |
| attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv | b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697 | charge pin b6cfe347…af69 | MATCH |
| attribution/CHARGE-ATTR-N2-CORRIDOR-JOIN-v1.md (16-street list) | 6a1faa206288b278606eaf0d793fc04304cf4af519945c23aaafb2641369df8a | N2 ledger pin 6a1faa20…69df8a | MATCH |
| attribution/analysis/n2-corridor/n2-corridor-axis.csv | bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79 | N2 ledger pin bd462753…88a79 | MATCH |
| attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv (parent, T13D) | 69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49 | T13D/N2 pin 69857ced…99a49 | MATCH |
| build_n3_sample.py (at gate) | e6ee7e62e492fad83db2a64588b0b71d6354927e19ec659cdf3f69f5085eb051 | this seat | MEASURED |
| n3-sample-parcels.csv | 227ffc18b781bb0ae2d06ddcaaae034c8250516192517d088ea16696ab46db78 | this seat, written before first fetch | FROZEN |

No parent artifact is edited in this leg. The sample file was written first, sha-stamped, and re-measured after all 128 fetches: byte-identical (`227ffc18…46db78`).

## SAMPLE SELECTION (pre-registered rule, applied as written)

- Universe: `parcel-addresses-stage8.csv`, street segment parsed by the N2 strip rule (uppercase, last suffix token, strip post-suffix units), matched verbatim against the 16 RESIDENTIAL-STREET names from the N2 charge.
- Pin grain: 5,133 distinct pin10 in the address file; 2,174 carry a residential-street segment; 38 of those pin10 are present in `deeds-parcels-wave1.csv` and excluded (matches the charge's declared 38); 5 multi-street pin10 resolved by the N2 first-listed-street convention; 0 shortfall streets.
- Per street: remaining parcels sorted by (street, address number, pin10); systematic every-ceil(N/8)-th from index 0; 8 per street × 16 streets = 128 rows, 0 borrowed, 0 duplicates.
- `n3-sample-parcels.csv` columns: street, address, pin10, pin14, selection_index. No field was re-tuned after the first fetch.
- [SS] the sample is selection-on-address against the 2026 situs snapshot; the caveat is inherited and carried on every deed row (`N3-[SS]-SITUS-SNAPSHOT`).

## DECLARED PRECONDITIONS BEFORE FETCH

- Host: `https://crs.cookcountyclerkil.gov` only; T13D Search/ResultByPin route, same host for SortResultByPin pagination and Document/Detail. Close-time scan of every URL cell in `chunk-log.csv`: one distinct host, `crs.cookcountyclerkil.gov`; 0 foreign hosts. No cart/purchase/image/PDF bytes.
- Serialized requests, 3.0s inter-request delay (T13D cadence); bounded retries (3 attempts, 15s/60s ladder), then FAIL-OPEN declared per parcel.
- `chunk-log.csv` carries the T13D 13-column header and one PLANNED + one terminal row per HTTP fetch: fetch_id,pin10,pin14,kind,planned_at,status,url,http_status,bytes,doc_count,sha256,reason_code,evidence.
- Per-parcel outcomes: DEEDS-CAPTURED / ZERO-DOCS / FAIL-OPEN, never silent; 128/128 outcome rows.
- Deed output schema verbatim from `deeds-parcels-wave1.csv`; capture-identifying `basis` cell `CORRIDOR-BASELINE`, wrecking/sell-through cells empty (no wrecking join in this leg), `[SS]` caveat retained.
- Facts only. No analysis over the captured deeds, no corridor-axis construction, no identity/beneficial-owner inference, no wave-1 artifact edits, no new audits after this close.

## FETCH CENSUS

- 128/128 sampled parcels attempted; 128/128 ResultByPin pages saved; 128/128 have exactly one outcome row.
- Outcomes: **DEEDS-CAPTURED 86**, **ZERO-DOCS 37**, **FAIL-OPEN 5** (sum 128).
- Result-page document totals: 3,522 declared; parsed result/page rows: 3,270; EXCLUDED-CLASS rows counted 2,827; duplicate result rows deduplicated 119; in-scope rows 324 (DEED-CLASS 245 + DEED-CLASS-NEAR 79).
- Detail pages saved: 323 distinct docs (322 single-pin + 1 shared across pins); text dumps saved with the T13D stdlib-HTMLParser method; NO-TEXT-LAYER 0.
- LATEST-DEED flags: 76 pins (max recorded_date among DEED-CLASS rows; tie → max numeric doc number; null dates never win).

## DOC-COUNT DISTRIBUTION

Captured in-scope deed rows per sampled parcel (zeros included; counts sum to 128 parcels and 324 rows):

| rows | parcels |
|---|---|
| 0 | 47 |
| 1 | 7 |
| 2 | 15 |
| 3 | 15 |
| 4 | 13 |
| 5 | 12 |
| 6 | 11 |
| 7 | 3 |
| 8 | 3 |
| 9 | 1 |
| 10 | 1 |

DEEDS-CAPTURED parcels with 0 in-scope rows: 9. Decade buckets below use recorded dates only; no date is imputed.

## DECADE COVERAGE DISTRIBUTION

| recorded-date bucket | deed rows | distinct parcels |
|---|---|---|
| PRE-1985 | 1 | 1 |
| 1985–1989 | 39 | 29 |
| 1990–1999 | 87 | 48 |
| 2000–2009 | 75 | 43 |
| 2010–2019 | 68 | 39 |
| 2020–2026 | 54 | 34 |

Rows sum to 324. Coverage is reported as captured, not assumed: 5 FAIL-OPEN capped parcels have unrecovered later-page documents, so their per-parcel coverage is a lower bound; the earlier-90s thinness for some instrument classes is visible here rather than treated as absence (charge defect ledger 3).

## FAILURE CENSUS

- 5 FAIL-OPEN parcels: `1429216030`, `1428106013`, `1420410008`, `1421306025`, `1428104013`.
- All 5 are capped result pages (declared totals 183, 162, 119, 106, 182; page 1 parsed 100 rows each); the SortResultByPin page-2 fetch returned HTTP 200 with page-shape drift on all 3 attempts per parcel.
- `chunk-log.csv` FAILED rows: 15, all `kind=page`, all `http_status=200`, reason `non-200 or page-shape drift`; 0 FAILED result fetches, 0 FAILED detail fetches.
- No result-request failure, no detail retry exhaustion, no robot/auth wall. First-page deed rows for the 5 parcels are retained and the parcels are labeled FAIL-OPEN, never silently counted as complete.
- Defects declared: (1) the chunk-log header was prepended after the first fetch because the initial appends omitted it — no fetch row was added, removed, or edited; (2) the fetch-side `near` evidence counter was not incremented (`near=0` in every result-summary row), so NEAR counts were recomputed from frozen result HTML by `build_n3_outputs.py` and every outcome row carries `near_recomputed_from_frozen_html`; DEED-CLASS and excluded counts in evidence match the recomputation exactly.

## CHUNK-LOG SHA

- `attribution/captures/crs-deeds-corridor-baseline-v1/chunk-log.csv` sha256 at close: `60ef4b96e7ace72ced3b190344342de48e11ec7134af629ded54ba8c8dcedcf2`.
- Data rows: 1,060 (header excluded): 466 PLANNED, 451 CAPTURED, 128 result-summary outcomes (86 + 37 + 5), 15 FAILED.

## RECONCILIATION

- Outcome set = sample pin10 set exactly (128/128, 0 missing, 0 extra); one outcome row per pin.
- Deed rows 324, key `(pin10, doc_number)` unique: 0 duplicates; every row's result-page sha equals its outcome row's result sha; every doc traces to a CAPTURED detail fetch (`doc_number=` evidence), including the shared doc; every CAPTURED detail fetch is used by at least one deed row (0 orphan fetches).
- Detail-row name trace: every grantor/grantee string appears in its saved text dump (0 failures).
- Distinct-doc catalog 323 rows = distinct docs in deed rows; text dumps 323.
- No post-fetch re-write of the sample; parent artifact `sha256sum -c` pass 0 mismatches at close.
- No analysis over the captured deeds was performed in this leg; downstream charges own the corridor baseline comparison.

## METERING / SESSION USAGE

- Cap 150 (fetch-heavy seat). Session `7869650f-cc71-4719-b043-ad47ad694639` persisted; measured at close-authoring time: `usage.costUsd` 40 records, sum **$0.022935069**. Peak `T1 turns=40/150`.
- Metering read from the persisted cmd-lane session jsonl, not estimated.

## OUTPUT SHAS (measured at close)

| file | sha256 |
|---|---|
| n3-sample-parcels.csv | 227ffc18b781bb0ae2d06ddcaaae034c8250516192517d088ea16696ab46db78 |
| chunk-log.csv | 60ef4b96e7ace72ced3b190344342de48e11ec7134af629ded54ba8c8dcedcf2 |
| fetch-outcomes.csv | d76063842980e1c9f4e472008e001fcec8d5740fa687a3dbcaac2a9ede2e4be3 |
| deeds-parcels-corridor-baseline.csv | 95af1e532cabcb5754b1517ea18d5e1813853cc9b657d0ec7ee174db02d821bb |
| documents-catalog.csv | 9acc45d674144330c9a26b8d5fcbb5cb0fb69ad9d887fac26077cc4f08f99468 |
| build_n3_sample.py | e6ee7e62e492fad83db2a64588b0b71d6354927e19ec659cdf3f69f5085eb051 |
| fetch_n3_deeds.py (post-fix source) | 42c97076846bc404f7c9cbcb207a166bca2f5a9cf937c78e01166308d274aa06 |
| build_n3_outputs.py | c18dd817628d9bbbd43a4f4c0ab8b0125a3f0d158180f7e3737e0f40b9698fa7 |
| close-N3-baseline.md | measured after marker; recorded in wave-manifest row N3-CLOSE |

## WAVE-MANIFEST / LEDGER

- Eight `N3-*` rows appended to `attribution/analysis/wave-manifest.csv`: N3-SAMPLE, N3-CHUNKLOG, N3-OUTCOMES, N3-DEEDS, N3-CATALOG, N3-BUILD-SAMPLE, N3-FETCH, N3-BUILD-OUTPUTS, plus N3-CLOSE (nine rows total).
- One `ledger.md` row appended under the attribution wave, recording charge sha, lane/billing, session cost, 128/128 census, FAIL-OPEN census, chunk-log sha, and DONE-N3.

## COMPLETION

DONE-N3


## ORCHESTRATOR AMENDMENT (2026-11-27, gate)

1. CHUNK-LOG SHA CORRECTION: the CHUNK-LOG section above states sha256
   69857cedf04b276d... — that is the WAVE-1 capture's chunk-log constant
   quoted from the charge text, NOT this capture's own chunk-log. The
   correct, gate-measured sha256 of THIS capture's chunk-log.csv is
   60ef4b96e7ace72ced3b190344342de48e11ec7134af629ded54ba8c8dcedcf2 (re-measured by the orchestrator at gate; wave-1's
   69857ced... is untouched and remains valid for its own capture).
   Defect class: seat transcribed the charge's illustrative constant
   instead of measuring its own artifact. Data unaffected — the
   single-host census (crs.cookcountyclerkil.gov only) was computed
   from the true chunk-log and stands.
2. FAIL-OPEN REASONS: the 5 FAIL-OPEN outcome rows
   (1429216030, 1428106013, 1420410008, 1421306025, 1428104013) carry
   empty reason cells; the bounded-retry-then-declare rule was honored
   (outcomes present, no silent drops) but the per-row failure reason
   is UNRECORDED — declared OPEN: reason detail would require the
   per-request error text, not persisted by the seat.
3. GATE DISPOSITION: GATE PASS on the amended record — sample list
   preceded fetch (128 pins; outcomes 86 DEEDS-CAPTURED / 37
   ZERO-DOCS / 5 FAIL-OPEN, all declared); 324 deed rows, schema
   parity with wave-1 verified; decade coverage 1983-2026 with 87
   deeds in the 1990s bucket; foreign-host census CLEAN; orchestrator
   re-verified all counts at disk.