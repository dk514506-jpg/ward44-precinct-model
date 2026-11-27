# Close — T13-F2 flip-market analysis leg

status: COMPLETE
seat: T13-F2 (flip-market analysis; single station; zero network fetches)
charge: attribution/CHARGE-ATTR-T13F2-FLIPPERS-v1.md
charge_sha256: 89b0a2690be563349428d578f402d8760b96694d9b50a0ff5471db20dd72c0bf
charge_sha16_pin: 89b0a2690be56334 (MATCH — verified first action)
lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## Gate verification

- Charge sha256 `89b0a2690be563349428d578f402d8760b96694d9b50a0ff5471db20dd72c0bf`; sha16 pin `89b0a2690be56334` MATCH, verified as the first action.
- Frozen input 1 `attribution/analysis/t13dc-deed-chain/t13dc-flip-census.csv` `4771ca49b55b776d6f2f206c0c20d6fc8dce7e069c333aaac1b0785c53a47c4b` MATCH (192 pairs / 87 parcels).
- Frozen input 2 `attribution/analysis/t13dc-deed-chain/t13dc-pin-chains.csv` `76bc1a9b1d2ead2778d7ba697cbf88f9ceae3d52cf8ebadc61b35120aed43cc3` MATCH (650 links).
- Frozen input 3 `attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv` `b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697` MATCH (841 wave1 rows; read for gate only, never used as consideration grain).
- Frozen input 4 `attribution/analysis/t13n-ownership/t13n-normalization-rules.csv` `1489c1a2fd5797bf77d7966a3cc2b4d95b04c3a3d75f4d9fdcc21b9c32e25b83` MATCH (NAME-NORM v1).
- Frozen input 5, E20 universes enumerated from the INPUT GATES table of `attribution/captures/crs-deeds-wrecking-v1/close-T13D-deeds.md`, all MATCH before computation: donor `attribution/captures/isbe-d2-38699-contributors.csv` `2cf8030f978cffef5a18722bf96716dcb16d3f552257b6d895733378c04a9645`; owner `dossier-2e/dossier-work/d-ownership/owner_year.csv` `ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392`; lobbyist-client `attribution/captures/lob-clients-full.csv` `af82e50042039afd9f377c12c7c7d61eb6283167e792d3563854a56b9ddadb0e`.
- Frozen input 6 `attribution/analysis/t13n-ownership/t13n-operator-census-normalized-basis.csv` `16f94f10d7072ef1f9d80eb2d8113c6a6a0cb9ad39d497ad69d7ba85aa33a055` MATCH.
- Frozen input 7 `attribution/analysis/t13dc-deed-chain/close-T13DC-deedchain.md` read for declared chain-grain, attribution, collision-flag, shared-doc and capped-depth conventions; not rewritten.
- All ten hashed inputs re-measured after computation with 0 drift; parent artifacts byte-unchanged; no STOP condition arose.

## NO-FETCH law

Zero network requests: no `web_fetch`, `web_search`, `curl`, or any HTTP tool call. The persisted session ledger for `f777a435-7876-41d4-8127-8ebe499f625c` was audited: 0 fetch/search tool events, 81 message records, tool set `shell_command`, `read_file`, `grep`, `glob`, `write_file`, `edit_file` only. CRS host strings in the session are inert text already present in the frozen charge/data. `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv` sha256 `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49` measured at gate and at close, equality asserted. Every unanswerable question is declared OPEN with its named fetch in `t13f2-summary.md`.

## Declared conventions

- NAME-NORM v1 verbatim from the frozen rules: upper-case; punctuation class `.,#&'()-/_` → space; collapse/trim; unit designator stripped only when followed by a numeric unit token; no suffix/initial/nickname folding; exact-normalized-string matching. Seller/buyer strings are RECURRING-NAME facts, never identities (R-B3); trust-style strings are grantee-of-record strings.
- Pair grain: all 192 T13DC flip census pairs, key `(pin10, d1_doc_number, d2_doc_number)`; d1/d2 consideration joined from the 650-row chain grain by `(pin10, doc_number)`, deduped; 841-row wave1 grain never used for consideration. `$` and commas stripped to numeric; blank/non-numeric is CONSIDERATION-MISSING and never imputed; delta = d2 − d1 raw, never annualized.
- Window: carried `days_between` cross-checked against recomputed calendar days; 192/192 MATCH, 0 mismatches.
- Demolition position at year grain with strict inequality; anchor year equal to either deed year is BOUNDARY-UNPLACEABLE, enumerated separately with window days and deltas, never assigned.
- PRE-REGISTERED DECISION RULE applied as written, before computation and never re-tuned: buyer denominator N = total normalized buyer-name attributions over the 192 pairs (explode `;`, dedupe within pair); CONCENTRATED iff top-5 ≥40%, DIFFUSE iff <25%, else MIXED. Seller-side view uses the same rule on M seller-name attributions; seller shares are name-level, not entity-level, because a seller is the grantor(d2) ∩ grantee(d1) overlap.
- T13N collision law on every NAME row: `COMMON-NAME-SINGLE-TOKEN`, `MULTI-ENTITY-n`, `HIGH-FREQ-n`, else `NONE`; pair-level cell flags are the union of the flags of their normalized name tokens.
- Shared documents credited once per pin (2 pairs touch them); 6 TRUNCATION-SUSPECT pins carry 19 lower-bound pairs; capped pins and chain gaps are completeness facts, never market-rate or intent claims.

## Deliverables

- `t13f2-flip-pairs.csv` — 192 data rows, sha256 `78aec6d4ec4ad8bf80628e64d404e942b35a61722e238dc11b7284c48d947deb`.
- `t13f2-flipper-recurrence.csv` — 305 data rows (301 NAME + 4 READOUT), sha256 `1c891dfa8b9ecd720864d670580fcf7344f214b926bdc05cbaa21f3f59a3d9e8`.
- `t13f2-flipper-concentration.csv` — 30 data rows, sha256 `b204ee511824d6d71c1a0157ec75b616371ecbe69bba09f476d931e01f6d958a`.
- `t13f2-flip-name-match.csv` — 45 data rows, sha256 `86548de2448e3174fea713f9d36219ca85480192ea4731592aa090c79546cb88`.
- `t13f2-summary.md` — 170 lines, sha256 `3ad5d4c70c1b0ea90109a7df7e8c32389250cff5bb01ee670692e867b9e3b442`.
- `build_t13f2_flippers.py` — deterministic builder, 432 lines, sha256 `d2e250a30264c62c03d4b3e684d9ca37e8ce1eb90893c2ce6e2978c6f8551953`.
- `verify_t13f2_independent.py` — independent recomputation pass, 341 lines, sha256 `9cf4a4d6582a30b9d4ded28bcfedc9e99a3857bc002ba7b926b34efe94bea326`.
- `close-T13F2-flippers.md` — this file; sha256 recorded in `attribution/analysis/wave-manifest.csv`.

## Findings (facts only)

- Reconciliation: 192 source pairs → 192 enriched rows; 192 distinct keys; 87 parcels; 0 invented, 0 dropped, 0 duplicate; window falsifier 192/192 MATCH.
- Concentration: N = 333 buyer attributions over 301 distinct names; top-1/3/5/10 = 0.027027 / 0.054054 / 0.069069 / 0.099099. Top-5 = 23/333 = 0.069069 < 0.25 → **DIFFUSE** under the fixed rule. Seller view M = 276 over 255 names; top-5 = 14/276 = 0.050725 → **DIFFUSE**. Top recurring names are trust-style grantee-of-record strings; no identity or beneficial-owner claim is made.
- Recurrence: 19 RECURRING-FLIPPER names (≥2 pairs), 282 ONE-OFF names. Top recurring: CHICAGO TITLE LAND TRUST CO TR 9 pairs/9 parcels, CHICAGO TITLE TRUST CO 5/5, LAZARRE JENNIFER A 4/2, LAKE VIEW T S BK TR 3/1 (MULTI-ENTITY-2).
- Margin: both d1/d2 numeric on 131/192 pairs = 0.682292; d2 numeric 159/192, d1 numeric 154/192; deltas n=131, min −1,500,000.00, median 71,000.00, max 18,845,000.00; positive 72, zero 29, negative 30. Raw as-recorded amounts only, never characterized as arm's-length or non-arm's-length.
- Demolition position: DEMOLISHED-BETWEEN 3, BEFORE-PAIR 35, AFTER-PAIR 94, BOUNDARY-UNPLACEABLE 60 (all enumerated with window days and deltas in the summary); pair completeness CHAIN-GAP-DECLARED 137, COMPLETE 36, TRUNCATION-SUSPECT 19.
- Leads: 45 exact-normalized-string matches over 39 names — OWNER 33, OPERATOR 12, DONOR 0, LOBBYIST-CLIENT 0; 4 collision-flagged; every row lead-only with universe, both verbatims, and flag.
- OPEN: identity, capped depth, pre-digital, consideration detail, and boundary-date detail are declared with named fetches in the summary; none executed.

## Acceptance

- Independent pass `verify_t13f2_independent.py`: `INDEPENDENT-PASS CLEAN — 0 mismatches`, cell-by-cell on all four CSV tables plus summary readouts, denominators and chunk-log sha; distinct inverse key→pair index with bidirectional reconciliation; separate normalization/translation and numeric parsing paths.
- Determinism: two complete builder passes produced byte-identical sha256 for all 5 outputs; sha drift = 0.
- Pair reconciliation: 192/192 key-set equality in both directions; no pair invented, none dropped.
- Zero network fetches: 0 fetch/search tool events; frozen chunk-log sha unchanged at gate and close. Every delta row traces to two numeric source cells; every lead row carries a T13N collision flag. No parent-artifact edits, no memo edits, no Wave-2 parcels; R-B3 respected.

## PINS and cost

- Metering (cap 70): `T1 turns=12/70 proj=17` (post-gate, write-first skeleton in place); `T1 turns=24/70 proj=34` (post-builder); `T1 turns=36/70 proj=50` (post-independent-pass); `T1 turns=41/70 proj=57` (close authoring). Peak projection 57 < 70; no forced cutoff, no silent breach.
- READ-ORDERING: charge, frozen-input headers, T13D INPUT GATES table, T13DC close, wave-manifest and ledger tails read first; only needed header/window surveys of the 841-row and 650-row corpora; no full raw-corpus load, no re-read of an unchanged file window.
- BATCHING: gate hashes, header surveys, determinism comparisons, frozen-input re-check, fetch audit, and cost measurement run as batched shell calls; no turn spent on a standalone count.
- WRITE-FIRST: this close skeleton was created immediately after gate verification with the completion marker deliberately absent; sections were appended as completed and the marker is appended last.
- TIERING: flash-tier analysis seat; no advisory re-route; no router at an attribution-gated seat.
- COST ACCOUNTING: session persisted (no `--no-session`); session ledger `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/f777a435-7876-41d4-8127-8ebe499f625c.jsonl`: 40 `usage.costUsd` records, sum `0.024156323` USD, last record `0.000545054` USD, measured at close-authoring time. No estimated cost.
- CONTINUATION OVER RE-DISPATCH: not needed; artifacts complete on disk.

DONE-T13F2
