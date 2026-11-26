# Close — T13-R placement-gap leg (Assessor parcel-address bridge)

status: COMPLETE
seat: T13-R (capture → analysis, sequential pipeline)
charge: attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
charge_sha256: ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74
charge_sha16_pin: ce477628f02a3011 (MATCH — verified first action)
lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

This is an ADDENDUM layer over T13-B. T13-B outputs are byte-unchanged and
authoritative; T13-R outputs add address-bridge placement facts only.

## Gate verification
- charge sha256 `ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74`; sha16 `ce477628f02a3011` MATCH (first action).
- Frozen input 1 `attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv` sha256 `def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329` MATCH (18,336 rows).
- Frozen input 2 `tables/w44_parcels_stage8.csv` sha256 `24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3` (5,137 distinct pin10 over 5,230 rows).
- Frozen input 3 `attribution/analysis/t13-demolition/t13-placement-census.csv` sha256 `c3edbd6c84fef5db2144553d53bd9064367309f0743707d31d7ff5a2e1820300` MATCH; all T13B outputs byte-unchanged (`git status` clean).

## CAPTURE — assessor-parcel-addresses-v1
- Endpoint `https://datacatalog.cookcountyil.gov/resource/3723-97qp.json` (Assessor — Parcel Addresses). DECLARED DEVIATION: the live dataset's actual columns are `pin, pin10, year, prop_address_full, prop_address_city_name, prop_address_state, prop_address_zipcode_1` (plus mail_*/owner_* siblings). The charge's column names (`tax_year, property_address, ...`) are conceptual; the frozen output maps `year→tax_year`, `prop_address_full→property_address`, `prop_address_city_name→property_city`, `prop_address_state→property_state`, `prop_address_zipcode_1→property_zip`, and keeps `pin, pin10` verbatim.
- FILTER: `$where=pin10 in('<p>',...)` over the 5,137-value stage-8 pin10 universe, chunked at 200 pin10/chunk = 26 chunks. Countywide table NOT downloaded (count probe = 50,672,323 rows; nothing outside the pin10 filter was fetched).
- Chunk log `attribution/captures/assessor-parcel-addresses-v1/chunk-log.csv`: 26 PLANNED rows written BEFORE each slice fetch, each followed by its CAPTURED row; 26/26 chunks verified PLANNED-before-CAPTURED by timestamp. Every chunk `delta=0`.
- Two-source count: sum of 26 `$select=count(*)` probes = 457,565; sum of rows actually fetched = 457,565; DELTA = 0 (no diagnosis required).
- Multiple tax years: 5,129 of 5,133 returned pin10 carry >1 tax_year (2006–2026). Rule applied: keep the LATEST tax_year per pin10; within that year keep every DISTINCT address row (1,051 pin10 have >1 distinct situs address, e.g. corner parcels) so no bridge candidate is silently dropped. Superseded older-tax-year rows = 439,378; exact-duplicate rows at the latest year = 0. 4 universe pin10 returned no row (counted as `pin10_universe_missing=4`).
- FROZEN OUTPUT `attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv`: 18,187 data rows, sha256 `95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b`. Raw fetched rows cached to `raw-rows.jsonl.gz` (457,565 rows) so derivation is offline-reproducible.
- Capture determinism: re-derivation from the cached raw rows reproduced the identical sha `95be4f54…37b`.

## ANALYSIS — declared normalization rules
Rules declared BEFORE matching (frozen in `t13r-normalization-rules.csv`):
- case-fold to upper; strip punctuation `.,#` to spaces; collapse whitespace.
- strip unit designators `#, APT, APARTMENT, UNIT, STE, SUITE, FL, FLOOR` and the token following them.
- directional expansion ONLY per the declared table (N/NORTH→NORTH, S→SOUTH, E→EAST, W→WEST, NE/NW/SE/SW→…; no others).
- street-name suffix canonicalization ONLY per the declared table (AVE/AVENUE/AV→AVE, ST/STREET→ST, PL/PLACE→PL, PKWY/PARKWAY/PKY→PKWY, RD/ROAD→RD, DR/DRIVE→DR, CT/COURT→CT, BLVD/BOULEVARD→BLVD, LN/LANE→LN, TER/TERR/TERRACE→TER, WAY→WAY, CIR/CIRCLE→CIR).
- Assessor trailing-unit stripping is deterministic: after a recognised street SUFFIX, all trailing tokens are treated as unit and discarded; without a suffix, trailing UNIT_TOKEN-shaped tokens are discarded (at least one street-name word always retained).
- Canonical key = `NUMBER|DIRECTIONAL|NAME|SUFFIX`. JOIN IS EXACT-NORMALIZED-STRING EQUALITY ONLY. No fuzzy matching, no geocoding, no coordinate inference.
- A key hitting >1 distinct pin10 = AMBIGUOUS (counted, never placed). A key hitting a pin10 whose stage-8 rows carry >1 precinct = AMBIGUOUS-PIN10-PRECINCT-COLLISION (counted, never placed). Any row whose normalization is not covered by the tables stays UNPLACED.

## Match-rate census — 650 token-less wrecking permit-type rows
| match_status | n | share |
|---|---|---|
| PLACED-ADDRESS-BRIDGE | 509 | 0.783077 |
| AMBIGUOUS-ADDRESS-MULTI-PIN10 | 28 | 0.043077 |
| ADDRESS-NO-BRIDGE-HIT | 113 | 0.173846 |
| AMBIGUOUS-PIN10-PRECINCT-COLLISION | 0 | 0.000000 |
| BRIDGE-PIN10-NOT-IN-STAGE8 | 0 | 0.000000 |
| NO-ADDRESS-TOKEN | 0 | 0.000000 |
| NORMALIZATION-NOT-COVERED | 0 | 0.000000 |
| TOTAL | 650 | 1.000000 |

Description-keyword-only demolition slice (permit_type ≠ wrecking, `demoli|wreck` in work_description, no PIN10 token = 21 rows), reported separately: PLACED-ADDRESS-BRIDGE 17, ADDRESS-NO-BRIDGE-HIT 4, all other buckets 0; total 21.

## Precinct-year wrecking share (addendum)
`t13r-precinct-year-wrecking-addendum.csv`: precinct × issue-year rows for placed permits, splitting `wrecking_by_pin_token_n` (T13B) from `wrecking_by_address_bridge_n` (T13R). Placed wrecking permits now total 512 (3 token + 509 bridge). CAVEAT (defect ledger 3): assessor addresses are situs snapshots from the latest tax_year (2026); year-of-address is NOT asserted, so a bridge placement says the address currently resolves to that parcel, not that it did at permit issue. Even a 2006-issue wrecking permit resolves against the 2026 situs snapshot.

## Delta table vs T13B 3-permit baseline
| metric | n | note |
|---|---|---|
| WRECKING-PLACED-T13B | 3 | pin10-token placements (44016=1, 44019=2) |
| WRECKING-PLACED-BY-ADDRESS-BRIDGE-T13R | 509 | exact normalized-address joins |
| WRECKING-PLACED-TOTAL-T13R | 512 | T13B token + T13R bridge |
| WRECKING-TOKENLESS-TOTAL | 650 | baseline |
| WRECKING-TOKENLESS-UNPLACED-T13R | 113 | remain UNPLACED (no bridge hit) |
| WRECKING-TOKENLESS-AMBIGUOUS-T13R | 28 | counted, not placed |

Per-precinct delta (`t13r-precinct-delta-vs-t13b.csv`): every ward-44 precinct gains bridge placements except 44003, 44004, 44008, 44012 (0 wrecking either way); largest additions 44002 +74, 44016 +74 (1 token + 74 bridge), 44010 +57, 44019 +56. CAVEAT: delta carries the situs-snapshot caveat from defect ledger 3; it is a placement-count delta, not a year-of-address assertion.

## Census-only pass — 1,736 UNPLACED-PIN10-NOT-IN-STAGE8
`t13r-unplaced-pin10-not-in-stage8-census.csv` — how many rows in this class bridge to a stage-8 pin via property_address (declared contradiction count, NO reclassification):
| address_bridge_status | n | share |
|---|---|---|
| PLACED-ADDRESS-BRIDGE | 580 | 0.334101 |
| AMBIGUOUS-ADDRESS-MULTI-PIN10 | 124 | 0.071429 |
| ADDRESS-NO-BRIDGE-HIT | 1032 | 0.594470 |
| others | 0 | 0.000000 |
| TOTAL | 1736 | 1.000000 |

DECLARED CONTRADICTION COUNT = 580: these rows carry a PIN10 token that is NOT in stage-8, yet their situs address resolves (exact-normalized) to a stage-8 pin10/precinct. Census only — none reclassified; T13B keeps them UNPLACED-PIN10-NOT-IN-STAGE8.

## Acceptance (falsifier each)
- [x] Two-source row count equal: 457,565 = 457,565, delta 0. FALSIFIER (silent count mismatch): not triggered.
- [x] Independent pandas pass (`verify_t13r_independent.py`) reproduces the match-rate census and the placed-row set with 0 mismatches; placed set symmetric-difference = 0; per-bucket census equal. VERDICT PASS.
- [x] Determinism: two full analysis builds byte-identical (9/9 CSV shas equal); capture derivation re-run byte-identical. FALSIFIER (sha drift): 0.
- [x] No row placed by fuzzy/geocode/coordinate inference: every placed row traces to an exact normalized-address hit; independent exact-string replay of all 509 placed rows had replay_fail = 0. FALSIFIER: not triggered.
- [x] AMBIGUOUS and UNPLACED counted, never dropped: placed 509 + ambiguous 28 + unplaced 113 = 650; full 18,336 partition reconciles (7,696 token + 5,191 bridge + 1,014 address-ambiguous + 2,697 no-hit + 1,736 not-in-stage8 + 2 multi-precinct = 18,336). FALSIFIER: not triggered.

## Determinism
- Analysis: two runs of `build_t13r_analysis.py` from pinned inputs → `diff` of sorted sha256 lists empty (all CSVs byte-identical).
- Capture: `derive()` re-run from cached `raw-rows.jsonl.gz` → identical output sha `95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b`.

| output | sha256 | data rows |
|---|---|---|
| `t13r-normalization-rules.csv` | ba31a9eb07aaf77519870f9c9f4156f6bee8c8463e5b593e50b5f725ba5b7ec1 | 53 |
| `t13r-match-census-wrecking-tokenless.csv` | a3478092facd77de4bc82aae94e67773072600eeb48d7106d74a63482028a9f6 | 7 |
| `t13r-match-census-keyword-slice.csv` | 693933d5715b9e9b55757130ae48a0bfa148b1a8196b615544095c3f4a86ffc4 | 7 |
| `t13r-placed-wrecking-address-bridge.csv` | 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a | 509 |
| `t13r-precinct-year-wrecking-addendum.csv` | 5feda438826889cecb55cf4559c440ad7918e9ca1ac0c1924285d7a2cfd66718 | 426 |
| `t13r-delta-vs-t13b.csv` | 8d6a9292d758b3c04eeb26415dd3418f320ea11e25736156330de6270ff09872 | 6 |
| `t13r-precinct-delta-vs-t13b.csv` | f4407a2852411bc0111a608777ac33d8af45f5a1f40eb4b626ae3839c09a309b | 21 |
| `t13r-unplaced-pin10-not-in-stage8-census.csv` | aadb5e53b7675720f0afb0b90a246777685ec47e780a1c01ae2dd471e4a85ffe | 7 |
| `t13r-partition-reconciliation.csv` | 0926a204a2628522924014fbbabd69bc25fd5d25d3adf77158413ba3ca2cef24 | 7 |

## PINS reconciliation
- Metering (cap 70, standing flash-tier seat cap): T1 turns=6/70 proj=20 (post-index, pre-capture); T1 turns=12/70 proj=26 (capture v1 + address-format probe); T1 turns=18/70 proj=32 (capture v2 with raw cache + analysis harness); T1 turns=24/70 proj=38 (analysis build + independent pass + determinism); T1 turns=28/70 proj=42 (close). Peak projection 42 < 70; no forced write-first cutoff, no silent breach.
- Read-ordering: charge, wave-manifest, T13B close + placement census, T13A close, chunk-log precedent, and stage-8 header read before raw permit/assessor corpora; `register.csv` never read; no file re-read after its first read this run.
- Batching: pin-universe + endpoint probe + count probes batched; capture diag + chunk-log ordering + output head batched; analysis build + independent pass + determinism + T13B-integrity batched into single calls.
- Write-first: this close skeleton written before any corpus read; sections appended as completed; completion marker written last.
- Tiering/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
- Cost accounting: session persisted (no `--no-session`); session ledger `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/49d95f97-cf89-4c5d-a0a8-ec0f9a2a0571.jsonl`: 40 `usage.costUsd` records, sum `0.045082842` USD, last record `0.002930742` USD. No estimated cost.
- Continuation: not needed; no cap death.

## Completion
ANALYSIS-CLEAN — DONE-T13R
