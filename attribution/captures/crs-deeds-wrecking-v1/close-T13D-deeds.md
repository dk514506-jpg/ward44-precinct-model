# CLOSE — Seat T13-D deed capture leg (CHARGE-ATTR-T13D-DEEDS-v1)

STATUS: IN PROGRESS (skeleton written before first fetch; completion marker added last).

## LANE / BILLING (verbatim from brief)

This seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## CHARGE PIN

- Charge: `attribution/CHARGE-ATTR-T13D-DEEDS-v1.md`
- sha256 measured: `6f9bdb4c9a017fd74cb0d4baf253f5416b2a33486fe7b6db5748453420089c77`
- sha16 pin: `6f9bdb4c9a017fd7` — MATCH (verified as first action).

## INPUT GATES (all verified before first fetch)

| input | sha256 measured | pinned/authority | result |
|---|---|---|---|
| attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv | 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a | charge 32fe4d41…ed8a | MATCH |
| tables/w44_parcels_stage8.csv | 24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3 | charge 24775f4d…907b3 | MATCH |
| attribution/captures/isbe-d2-38699-contributors.csv (E20 donor) | 2cf8030f978cffef5a18722bf96716dcb16d3f552257b6d895733378c04a9645 | e20-close / wave-manifest | MATCH |
| dossier-2e/dossier-work/d-ownership/owner_year.csv (E20 owner) | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 | e20-close / wave-manifest | MATCH |
| attribution/captures/lob-clients-full.csv (E20 lobbyist-client) | af82e50042039afd9f377c12c7c7d61eb6283167e792d3563854a56b9ddadb0e | e20-close / wave-manifest | MATCH |
| attribution/analysis/t13n-ownership/t13n-operator-census.csv | 23d60d1f17b2999df1410211faf079823a45d5c366ed58f755e0017b9b95aedb | T13N-CENSUS manifest | MATCH |
| attribution/analysis/t13n-ownership/t13n-operator-census-normalized-basis.csv | 16f94f10d7072ef1f9d80eb2d8113c6a6a0cb9ad39d497ad69d7ba85aa33a055 | T13N-CENSUS-NORM manifest | MATCH |
| attribution/analysis/t13n-ownership/t13n-name-match-census.csv | 138e180c0f79d55bb7d24bce1c5a3881d731e1030437516c21ea3e8d7db08533 | T13N-MATCH manifest | MATCH |
| attribution/analysis/t13n-ownership/t13n-name-match-summary.csv | 0dbc4bc5113d0d9a74401a9c0381b0079628d84c081f99ed086501c684fddc42 | T13N-MATCH-SUM manifest | MATCH |
| attribution/analysis/t13n-ownership/t13n-normalization-rules.csv | 1489c1a2fd5797bf77d7966a3cc2b4d95b04c3a3d75f4d9fdcc21b9c32e25b83 | T13N-RULES manifest | MATCH |
| attribution/analysis/t13n-ownership/t13n-operator-by-precinct.csv | f62682cf760803d28aa0dc5b3d0e068a16c70530f04f49304499d5b189f08ee3 | T13N-PRECINCT manifest | MATCH |
| attribution/analysis/t13n-ownership/build_t13n_ownership.py | 81a98807dcf45687c8e13c12cb40a2dc1064bbbbad2f26e49e962d7716e39c4f | T13N-SCRIPT manifest | MATCH |
| attribution/analysis/t13n-ownership/verify_t13n_independent.py | c473dba5a6ad6651c277d8c1359bba3d6a8cea562b1438520edc1839234d97a8 | T13N-VERIFY manifest | MATCH |
| attribution/analysis/t13n-ownership/t13n-open-capture-spec.md | 9440fb5cc28b92ae7ecafd7f85cb62a2e8ef01d5e074cb59e8fdc77654264f5d | T13N-SPEC manifest | MATCH |
| attribution/analysis/t13n-ownership/close-T13N.md | c8dcc4162e07e35337e898ca963f9b1faf254b7a67b0942519d9679957567481 | T13N-CLOSE manifest | MATCH |
| precedent: 261 files under crs-topclusters/ + targeted-clark/ | aggregate sha of `gate-input-shas.txt`: PENDING | per-file list in `gate-input-shas.txt` | VERIFIED, no pins supplied by charge |

No unnamed or mismatched universe file. All inputs read-only; no parent artifact edited.

## DECLARED PRECONDITIONS BEFORE FETCH

- Host: `https://crs.cookcountyclerkil.gov` only. No cart, purchase, image or PDF bytes.
- Request shape reused verbatim from E8 close: `GET /Search/ResultByPin?id1=<14-digit PIN>` from a fresh cookie jar (no token needed); trust follow-ups only via `POST /Search/Additional?Index=%23collapse7` → `GET /Search/ResultByTrustNum`; grantee/trust fields only from `GET /Document/Detail`. Retry ladder: one retry @15s, one more @60s on 5xx/timeout; third failure = FAILED with blocker. Deviations: NONE declared at this point.
- Politeness: 3.0s inter-request delay, strictly sequential (E8 cadence).
- DEED-CLASS exact-cell vocabulary (case-folded, whitespace-collapsed, longest-match wins): DEED; WARRANTY DEED; QUIT CLAIM DEED; TRUSTEE DEED; SPECIAL WARRANTY DEED; CORRECTION DEED; EXECUTOR/ADMINISTRATOR DEED; DEED IN TRUST. Near variants → DEED-CLASS-NEAR (captured, counted separately, never LATEST-DEED). All other types → EXCLUDED-CLASS census.
- LATEST-DEED: max recorded_date among DEED-CLASS rows; tie → max numeric Doc Number; blank recorded_date → NULL-DATE, never wins.
- Two-source count: result-page row count vs captured document count, with closed reason codes TRUNCATION-SUSPECT / SHARED-DOC / ZERO-DOCS / PAGE-SIZE-CAP / OTHER.
- Text-layer law: image-only docs → NO-TEXT-LAYER with doc ids; OCR OPEN, no guessing.
- Text dump method: precedent HTML-text-dump (targeted-clark `.txt` artifacts); dump tool named at close.

## WAVE-1 UNIVERSE (recomputed at run)

- 138 distinct pin10, all resolving to exactly one stage-8 pin14 (0 MULTI-PIN14, 0 missing); 70 in 44016, 68 in 44002. `wave1-universe.csv` sha `ea62d57900341f79ea368b71676fcf404c42c59c61f9f9198fc7c065e7fc5e1d` (138 data rows).
- Bridge rows in the two precincts: 148 over 137 distinct pins; token pin 1420311011 adds wrecking permit N2975507 (2026-10-28) → **149 wrecking permits measured**, against the charge text's "148 permits". The operative set (138 pins / 137 bridge-distinct + token / 1:1 pin14) matches; the one-permit arithmetic discrepancy is declared here, not silently reconciled. No pin outside the set was fetched.
- Charge's sha16 pin and every frozen input sha verified before the first network action; per-file gating evidence in `gate-input-shas.txt` sha `27d4630af5cac7b211b1ab6be2c08db68f10d4efaa22776d7c20422a23beef49` (261 precedent files + all named universe/rule/census files). Final `sha256sum -c` pass: 0 mismatches.

## CHECKPOINTS / METERING (cap 150)

Turn counts and spend are read from the persisted session ledger (`usage.costUsd`, session `dfb1915f-7c9f-48d0-815f-5e62887c0ee5`), not estimated.

- C0: skeleton and gate evidence written before first network action; T1 turns=10/150 proj=10; spend pending at that point.
- CP10: pins=10/138 failed=0 zero=0 docs=73; T1 turns=39/150 proj=39; spend $0.026209.
- CP20: pins=20/138 failed=3 zero=0 docs=121; T1 turns=43/150 proj=43; spend $0.028341.
- CP30: pins=30/138 failed=6 zero=0 docs=155; T1 turns=43/150 proj=43; spend $0.028341.
- CP40: pins=40/138 failed=6 zero=0 docs=197; T1 turns=48/150 proj=48; spend $0.030787.
- CP50: pins=50/138 failed=6 zero=0 docs=235; T1 turns=48/150 proj=48; spend $0.030787.
- CP60: pins=60/138 failed=9 zero=0 docs=271; T1 turns=48/150 proj=48; spend $0.030787.
- CP70: pins=70/138 failed=9 zero=0 docs=319; T1 turns=48/150 proj=48; spend $0.030787.
- CP80: pins=80/138 failed=9 zero=0 docs=353; T1 turns=51/150 proj=51; spend $0.032164.
- CP90: pins=90/138 failed=9 zero=0 docs=410; T1 turns=51/150 proj=51; spend $0.032164.
- CP100: pins=100/138 failed=12 zero=0 docs=468; T1 turns=51/150 proj=51; spend $0.032164.
- CP110: pins=110/138 failed=12 zero=0 docs=525; T1 turns=54/150 proj=54; spend $0.033915.
- CP120: pins=120/138 failed=12 zero=0 docs=575; T1 turns=54/150 proj=54; spend $0.033915.
- CP130: pins=130/138 failed=12 zero=0 docs=608; T1 turns=54/150 proj=54; spend $0.033915.
- CP138: pins=138/138 failed=12 (main sweep) zero=0 docs=641 at sweep exit; T1 turns=54/150 proj=54; spend $0.033915. Analysis tail and pagination repair ran in the pre-authorized micro-continuation inside the same persisted session.
- Read-ordering: charge/manifest/gate indices first; raw result/detail HTML only for the pinned 138 pins; the 18,336-row permit corpus was read only for the token permit date check. Batching: one shell call per multi-pass census; no single-purpose wc/sha turns. Write-first: this close skeleton plus chunk-log header existed before the cold probe; sections appended as completed; marker last.
- Resume contract honoured: a pin with a CAPTURED result row and saved sha-verified page was never re-fetched; continuation steps started from the chunk log. Fetch seat exited 0 (`s0i9e1jn`, 03:37:19Z–04:21:27Z). Final metering at close authoring: T1 turns=112/150 proj=112; `usage.costUsd` 112 records, sum **$0.068375103** measured.
- Session persisted (no `--no-session`). Lane/billing as recorded verbatim above.

## CAPTURE CENSUS

- Pins fetched 138/138; 0 held out; ZERO-DOCS 14 pins (measured outcomes, not FAILED); 0 pins outside Wave-1.
- Saved: 827 HTML files (138 ResultByPin + 647 distinct deed/near Document/Detail + 42 pagination/sort pages) and 648 text dumps; capture-dir bytes 32,786,651. No cart, purchase, image or PDF bytes fetched.
- Result-page rows across fetched pins: 4,669 (shares repeated rows: 841 in-scope rows, 647 distinct detail docs). In-scope rows: 841 = DEED-CLASS 670 + DEED-CLASS-NEAR 171. EXCLUDED-CLASS counted 3,826, never captured.
- DEED-CLASS exact cells actually returned (longest-match wins): WARRANTY DEED 366, QUIT CLAIM DEED 148, DEED IN TRUST 93, SPECIAL WARRANTY DEED 43, DEED 20. NEAR bucket contains variants such as TRUSTEES DEED / CORRECTED DEED, captured and counted separately.
- NO-TEXT-LAYER: 0 documents. OCR OPEN, not performed.
- FAILED rows: 49 = 12 initial `page=2` shape attempts (HTTP 200 but AJAX partial lacked the full-page shape) + 36 sort-lane HTTP 500 retries + 1 interrupted sort row closed at cap. Every one has a reason code and terminal state; no silent drops.
- Chunk log: 2,040 rows, 1,020 PLANNED / 1,020 terminal; 0 unresolved PLANNED, 0 orphan terminals, 0 off-list delta codes. `chunk-log.csv` sha `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efb12ac63b6bc1de5242fea067ae`.

## DECLARED DEVIATIONS

- Precedent reuse: `GET /Search/ResultByPin?id1=<14-digit PIN>` from a fresh cookie jar, `GET /Document/Detail?dId=<b64>&hId=<hash>`, 3.0s strictly sequential delay, 15s/60s retry ladder, and the stdlib HTMLParser text dump all reused from E8/targeted-clark. The dumper reproduces precedent `crs-doc-116787275.txt` byte-identically (sha `6bb1004a1d3085f1e7d21b381de658b01d5164d807094963e65f525e7a262ebf`). No trust POST lane was needed; no other host used.
- Pagination: four result pages were capped at 100 rows against declared totals 128/112/103/112. The amended `page` mechanism was probed: `page=2` with the site's `sr=` parameter returns a full 100-row sorted page but ignores `page`, so full pagination was impossible. The repair enumerated the site's own `/Search/SortResultByPin` sort links (AlphaDocNumber, DateRecorfded, DateExecuted, DocTypeDescription × asc/desc) per capped pin; six newly found distinct deeds were backfilled through `/Document/Detail`. Reason codes: PAGE-SIZE-CAP for two pins, TRUNCATION-SUSPECT for two (one has no new distinct records). This is a declared deviation from the amendment's page-walk mechanism, on the same host, with no purchase flow.
- Name extraction reads only the Name cell of Grantors/Grantees tables, preserving verbatim whitespace; trust-number, legal-description and "Prior Documents" cells are excluded. Page-label artifacts found in an earlier pass were removed before the final build.

## ANALYSIS TAIL

- `deeds-parcels-wave1.csv` sha `b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697`: 841 rows (pin10 × Doc Number), one physical copy per shared document, 119 pins with one LATEST-DEED flag each; blank recorded dates never win; bridge rows carry `T13L-[SS]-SITUS-SNAPSHOT`.
- `deeds-owner-name-match.csv` sha `1a581e0bd085858c9648cc96f5fee4631d3ffc947c9f7ae697d7eb4be2af0d1e`: 46 LEAD rows (44 OWNER, 2 LOBBYIST-CLIENT, 0 DONOR); collision flags 40 NONE, 4 MULTI-ENTITY-2, 1 MULTI-ENTITY-4, 1 MULTI-ENTITY-5;HIGH-FREQ-5; every row carries `lead_flag=NAME-MATCH-LEAD-NOT-IDENTITY`. NAME-NORM v1 applied verbatim from the frozen T13N rules; no fuzzy/initial/suffix folding.
- `deeds-summary.md` sha `03c1219d3238ba31c8d77d72231cb3cdf63d9edcdb1cf100f325da0d1d25d746`: census, vocabulary, excluded-class census, grantee concentration (top share 26/1,140 = 0.0228), sell-through counts (283 demolition-before-sale pairs over 101 parcels; 641 sale-before-demolition pairs over 115 parcels; 0 same-day; 0 null-date), and the lead list.
- `documents-catalog.csv` sha `8239152b58b774576636348a6c0c2d0ac1f5f3493fd8e08865c357cdc5682acc`: 647 distinct documents with page/text shas and text-layer state.
- Frozen scripts: `fetch_crs_deeds.py` sha `d2373b0453f9bda4fb943204f64565c1d13abb250346347178e594285856a30f`; `build_t13d_outputs.py` sha `08703fd16bf704381b8931e6a95369b4b956198b1c30b4e5f157078bd240a6c4`; `verify_t13d.py` sha `240467b213535df56e809d2a5334e9a79e8d7e9b65b74d7d1cb67e540f528be2`; `finalize_chunk_log.py` sha `b5491deabb9d94d4b9fc2e0d75865adc3e667b87bbbe5f992804ae8494c13486`; `repair_pagination.py` sha `048bf3709f04bb04c233c8497a7dd2862e2e4e0097e2f4a9b673d01e76fed633`; `repair_sorts.py` sha `e8c8ace24bd95cd1764dd94c5776a5485db56b98e4ae4d94a486dfb677fa49e6`; `backfill_details.py` sha `abc33f7e32dc657474a4a151540cbad897eb9b80ff999741c84fff11c07b63b6`.

## VERIFICATION

- `verify_t13d.py` (frozen sha above): VERDICT PASS — 0 unresolved/orphan chunk rows, 0 off-list delta codes, 0 out-of-wave pins, 0 pin14 mismatches, 0 name-trace failures across ALL 841 rows, 0 unflagged leads, 1 LATEST-DEED per pin.
- Determinism: two consecutive builder passes re-parsing saved HTML/text produced byte-identical CSVs/MD; 0 sha drift (parcel/name-match/summary/catalog shas above). Name-match rows are leads only; no identity or beneficial-owner claim.
- Parent artifacts: final `sha256sum -c gate-input-shas.txt` — all inputs OK; no parent file edited. No git commit made.

## CLOSE

DONE-T13D
