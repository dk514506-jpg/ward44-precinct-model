# Close — T13-DC deed-chain analysis leg

status: COMPLETE
seat: T13-DC (analysis; single station; zero network fetches)
charge: attribution/CHARGE-ATTR-T13DC-DEEDCHAIN-v1.md
charge_sha256: 08ecd66301ef1c7884d87fdfd17485c41c3bdd573cc001219c65d3a5f8a7302c
charge_sha16_pin: 08ecd66301ef1c78 (MATCH — verified first action)
lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## Gate verification

- Charge sha256 `08ecd66301ef1c7884d87fdfd17485c41c3bdd573cc001219c65d3a5f8a7302c`; sha16 pin `08ecd66301ef1c78` MATCH, verified as the first action.
- Frozen input 1 `attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv` sha256 `b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697` MATCH (841 rows).
- Frozen input 2 `attribution/captures/crs-deeds-wrecking-v1/documents-catalog.csv` sha256 `8239152b58b774576636348a6c0c2d0ac1f5f3493fd8e08865c357cdc5682acc` MATCH (647 distinct docs).
- Frozen input 3 `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv` sha256 `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49` MATCH.
- Frozen input 4 `attribution/captures/crs-deeds-wrecking-v1/deeds-summary.md` sha256 `03c1219d3238ba31c8d77d72231cb3cdf63d9edcdb1cf100f325da0d1d25d746` MATCH.
- Frozen input 5 `attribution/analysis/t13n-ownership/t13n-normalization-rules.csv` sha256 `1489c1a2fd5797bf77d7966a3cc2b4d95b04c3a3d75f4d9fdcc21b9c32e25b83` MATCH.
- Frozen input 6 `attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv` sha256 `32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a` MATCH.
- Frozen input 7 `attribution/captures/crs-deeds-wrecking-v1/wave1-universe.csv` sha256 `ea62d57900341f79ea368b71676fcf404c42c59c61f9f9198fc7c065e7fc5e1d` MATCH (138 pins).
- Frozen input 8: saved text dumps and HTML under `captures/crs-deeds-wrecking-v1/` used read-only; no re-parse, no fetch. All seven hashed inputs re-checked after computation — 0 drift. Parent artifacts byte-unchanged. No STOP condition arose.

## NO-FETCH law

Zero network requests: no `web_fetch`, `web_search`, `curl`, or any HTTP tool call was made. The persisted session transcript contains literal CRS URL strings only as inert text returned from reading the frozen `chunk-log.csv`, the charge, and the ledger, plus constants in the local build script; 0 web fetch/search tool events were recorded. The chunk-log sha is unchanged. Every unanswerable question is declared OPEN with a named fetch in `t13dc-summary.md`.

## Declared conventions (before computation)

- NAME-NORM v1 verbatim: case-fold UPPER; declared punctuation class `.,#&'()-/_` → space; collapse/trim; unit designator stripped only when followed by a numeric unit token; no suffix/initial/nickname folding; exact-normalized-string matching. Recurring names are RECURRING-NAME facts, never identities (R-B3).
- Chain grain: distinct `(pin10, doc_number)` links; exact-key duplicate rows collapsed with source line numbers and counts carried (`source_csv_rows`/`source_csv_lines`). 35 of the 191 extra rows differ only in `latest_deed_flag`; no chain-fact field differs. Chain order: recorded date ascending (NULLS LAST, 0 blanks measured), then numeric Doc Number ascending (non-numeric token docs after numeric docs, lexicographic), then DEED-CLASS before DEED-CLASS-NEAR.
- Anchor: earliest wrecking permit date for the pin from the bridge when present, else earliest date in the CSV `wrecking_permits` cell (token pin 1420311011 / N2975507). All 9 multi-permit pins match the earliest CSV date under this rule. `years_before_wrecking = issue_year − recorded year`; `lag_days = anchor issue_date − recorded_date`.
- Completeness label: exactly one per pin, precedence TRUNCATION-SUSPECT (mechanical chunk-log reason codes, 6 pins) > ZERO-DOCS-CHAIN (16) > NEAR-ONLY-NO-LATEST (3) > CHAIN-GAP-DECLARED > COMPLETE. Gap pairs are recorded separately so higher-precedence pins retain their gap facts; `earliest_captured_deed_year` is carried on every chain row. Gaps are completeness facts, never ownership inferences.
- Attribution: explode each distinct link's grantee cell on `;`, normalize each token, dedupe within link, carry doc class. Total attributions = 1,084 over the 138-parcel universe; ZERO-row pins contribute zero.
- Collision flags per T13N law: `MULTI-ENTITY-n` where n = distinct verbatim grantee strings folding to the normalized name, `HIGH-FREQ-n` where n ≥ 5, `COMMON-NAME-SINGLE-TOKEN` for one-token names, else `NONE`. Every NAME row carries a flag.
- Timing bands: AFTER-DEMOLITION (lag < 0), LE-1Y (0–365), 1–3Y (366–1095), 3–7Y (1096–2555), GT-7Y (>2555), UNBANDED (undated); shares over all 650 links. ZERO-DOCS pins excluded from denominators and counted separately.
- Flip linkage: adjacent ordered links, both dated, 0–1095 days, d2 normalized grantor set intersects d1 normalized grantee set; both classes eligible; seller = overlap names, buyer = d2 grantees. Counts only.
- PRE-REGISTERED DECISION RULE applied as fixed, not re-tuned: CONCENTRATED iff top-5 normalized grantee names hold ≥40% of attributions, DIFFUSE iff <25%, else MIXED.

## Deliverables

- `t13dc-pin-chains.csv` — 650 data rows, sha256 `76bc1a9b1d2ead2778d7ba697cbf88f9ceae3d52cf8ebadc61b35120aed43cc3`.
- `t13dc-grantee-recurrence.csv` — 930 data rows (925 NAME + 4 TOP readout + 1 TOTAL readout), sha256 `49c2fa8edef1df96e6226288d91fb28a33932431840fc72a1ddbf502a86bc688`.
- `t13dc-acquisition-timing.csv` — 658 data rows, sha256 `0d22a1ab6ed53d67a5a199b0f92a89ad35ff8419afe6e5836c15ffee834931e9`.
- `t13dc-flip-census.csv` — 192 data rows, sha256 `4771ca49b55b776d6f2f206c0c20d6fc8dce7e069c333aaac1b0785c53a47c4b`.
- `t13dc-summary.md` — 59 lines, sha256 `a62d7f4d11a4fbcc1ab419ec015034420b09216c8701b3649209d89cc8e282b2`.
- `build_t13dc_deed_chain.py` — deterministic builder, sha256 `aa50c2bc1a0df3b005e9c67ac490f99245299bb2b8809270cf5c1b980f2a2471`.
- `verify_t13dc_independent.py` — independent recomputation pass, sha256 `912594312eac7e39ff40c37169dbd85600094d8c4fc6b6a1b2314ff3f9e1c5a7`.
- `close-T13DC-deedchain.md` — this file; sha256 recorded in `wave-manifest.csv`.

## Findings (facts only)

- Reconciliation: 841 CSV rows = 650 chain links + 191 exact-key duplicates; 16 ZERO-DOCS pins counted separately; 138 universe pins; 3 shared documents (`0905849063`, `2109119033`, `2204501002`) each credited once per pin.
- Chain labels: TRUNCATION-SUSPECT 6, ZERO-DOCS-CHAIN 16, NEAR-ONLY-NO-LATEST 3, CHAIN-GAP-DECLARED 79, COMPLETE 34. 160 gap pairs over 84 pins; 5 gap-bearing pins carry a higher-precedence label.
- Accumulation verdict: top-1/3/5/10 = 0.018450 / 0.032288 / 0.041513 / 0.059963 of 1,084. Top-5 = 45/1,084 = 0.041513 < 0.25 → **DIFFUSE** under the pre-registered rule. Top recurring names are trust-style grantee-of-record strings; no identity or beneficial-owner claim is made.
- Timing: AFTER-DEMOLITION 213/650 = 0.327692; LE-1Y 98/650 = 0.150769; 1–3Y 25/650 = 0.038462; 3–7Y 29/650 = 0.044615; GT-7Y 285/650 = 0.438462; UNBANDED 0/650. Within 3 years before anchor = 0.189231, >7 years = 0.438462. First-deed lags n=122, median 7,288 days, min −4,064, max 14,448 days. Shares are counts, not an intent claim.
- Flip census: 192 qualifying adjacent pairs over 87 parcels; both deed classes carried; single-deed chains ineligible by construction.
- Capped pins' concentration contributions are LOWER BOUNDS (6 pins, mechanical enumeration). OPEN items: capped depth, pre-digital index, excluded financing classes, entity identity, ZERO-DOCS archive — each named with its fetch in the summary.

## Acceptance

- Independent pass `verify_t13dc_independent.py`: 0 mismatches across all 4 CSV tables (cell-by-cell), summary readouts verified, duplicate-field check clean (only `latest_deed_flag`), shared-doc set verified. Verdict PASS.
- Determinism: two full builder passes produced byte-identical sha256 for all 5 outputs; sha drift = 0.
- Bidirectional chain reconciliation: 650 + 191 = 841; every chain row traces to ≥1 CSV row via `source_csv_lines`; ZERO-DOCS placeholders counted separately (16); no invented or dropped rows; label census 6+16+3+79+34 = 138.
- Zero network fetches: 0 fetch/search tool events; frozen chunk-log sha unchanged.
- Every chain labeled; every NAME row collision-flagged. No parent-artifact edits; no memo edits; no Wave-2 parcels; R-B3 respected.

## PINS and cost

- Metering (cap 70): `T1 turns=11/70 proj=16` (post-gate, pre-build); `T1 turns=18/70 proj=26` (post-build, pre-verifier); `T1 turns=26/70 proj=37` (post-independent-pass); `T1 turns=35/70 proj=49` (final rebuild and close authoring). Peak projection 49 < 70; no forced write-first cutoff, no silent breach.
- READ-ORDERING: charge and wave-manifest/ledger headers read first; frozen CSV headers and only the needed windows of chunk-log/ledger read; no full raw-corpus load, no re-read of an unchanged file window.
- BATCHING: hash checks, header surveys, determinism checks, and cost/fetch audits run as batched shell calls; no turn spent on a standalone count.
- WRITE-FIRST: this close skeleton was created immediately after gate verification with the completion marker deliberately absent; sections were appended as completed; marker appended last.
- TIERING: flash-tier analysis seat; no advisory re-route.
- COST ACCOUNTING: session persisted (no `--no-session`); session ledger `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/1be0e500-0d79-4a50-bd49-36af818d3ea9.jsonl`: 36 `usage.costUsd` records, sum `0.02806418` USD, last record `0.000492958` USD, measured at close-authoring time. No estimated cost.
- CONTINUATION OVER RE-DISPATCH: not needed; artifacts complete on disk.

DONE-T13DC
