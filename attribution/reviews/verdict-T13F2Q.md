# VERDICT — Seat T13-F2Q (QA judge, flipper analysis charge)

Header verdict: SOUND-WITH-AMENDMENTS

Subject: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-T13F2-FLIPPERS-v1.md
Charge sha256 (verified FIRST ACTION): 1a7e04c2bd54051b6897d18423668d91c977f0c309e75307cd3a48ba22f
sha16 prefix 1a7e04c2bd54051b MATCH — review proceeds.
Lane/billing (verbatim per brief): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan, model meta/muse-spark-1.3-contributor. Not OpenRouter, not Nous, not Xiaomi.

Method: charge text judged only (analysis not run). All frozen inputs located and schema-checked read-only; joins test-computed against disk (192/192 doc-key hits); concentration arithmetic recomputed from the frozen flip census (333 buyer attributions, 276 seller attributions over 192 pairs). No charge text edited; no fetches made (this verdict used local reads + python only).

## A. EXECUTABILITY — CONDITIONAL PASS (needs A2/A3/A4/A8 pins)

What resolves cleanly today:

- 192-pair grain exists: t13dc-flip-census.csv has 192 data rows, zero blank buyer/seller/date cells; (pin10, d1_doc_number) and (pin10, d2_doc_number) both hit t13dc-pin-chains.csv (pin10, doc_number) keys 192/192. Reconciliation from frozen inputs alone is countable.
- Anchor years exist and are per-pin constant: pin-chains anchor_issue_year is populated on all 650 rows with zero multi-year pins and zero blanks. The charge never names this column (see A2).
- Consideration column exists in two frozen inputs (pin-chains.consideration, "$"-formatted, 110/650 blank; wave1.consideration). The charge never says which join supplies d1/d2 consideration (see A4).
- Seller overlap is precomputed: flip-census seller_overlap_names is populated on all 192 rows (58 multi-name). The charge's "seller (overlap name)" step does not say carry-verbatim vs recompute (see A3).
- days_between is precomputed in the flip census. "Window days" as an enrichment step without a carry-or-recompute rule invites silent divergence (see A3).
- Name-match key columns are unnamed: donor file key is donor_name_verbatim, owner file key is owner_year.owner_name (non-blank), lobbyist file key is lob-clients-full.name, operator basis key is name_normalized. None of this is in the charge (see A8). Without A8 the seat improvises the single most error-prone join in the charge.

No fetch is needed for any step once these pins land. As written the seat must guess on five join/column choices — hence amendments, not unsoundness.

## B. SPEC COMPLETENESS — FAIL AS WRITTEN (A1 BLOCKING; A5/A6 required)

B1. Decision-rule denominator is arithmetically incoherent (BLOCKING, see A1). The charge fixes denominator = "the 192 qualifying flip pairs (each pair counted once)" while simultaneously crediting "one attribution per name" per multi-name buyer cell. Measured on the frozen census: 93/192 buyer cells are multi-name, producing 333 buyer attributions; 58/192 seller cells are multi-name, producing 276 seller attributions. A numerator counted in attributions over a denominator counted in pairs mixes units: shares can exceed 100% (ceiling 333/192 = 173%), and the 40%/25% thresholds lose their T13DC meaning. The T13DC precedent the charge claims to mirror used total attributions (1,084) as its denominator, not pair count. The rule is computable under either reading (measured top-5 = 23/192 = 12.0% or 23/333 = 6.9% — both DIFFUSE), but a pre-registered rule whose units the seat must choose at runtime is not a pre-registered rule. A1 fixes the denominator to total buyer-name attributions.

B2. Seller-side secondary view has no denominator at all ("same rule, seller names"). Same fix rides in A1 (denominator = total seller-name attributions, measured 276 on frozen data).

B3. DEMOLISHED-BEFORE-PAIR and DEMOLISHED-AFTER-PAIR have no assignment triggers. Only BETWEEN is defined (anchor year strictly between d1 and d2 years). Strict inequality also orphans the equality cases (anchor year == d1 or d2 year): they are neither between, before, nor after. A5/A6 supply the triggers and place equality cases in the boundary note by construction.

B4. Boundary sensitivity note population is undefined ("near-boundary" has no distance). A6 defines it as the strict-inequality-unplaceable equality set, which is exactly the population the year-grain defect class creates.

## C. ACCEPTANCE FALSIFIABILITY — PASS WITH A9/A11 HARDENING

- Independent-reproduction and determinism falsifiers (0 mismatches, sha drift) are two-sided and mechanical. Pass.
- 192-pair bidirectional reconciliation is countable from frozen inputs alone: output rows keyed (pin10, d1_doc_number, d2_doc_number) must equal the flip-census key set exactly. Pass in substance; A11 names the key so the independent pass has noUk choice to make.
- NO-FETCH check as written ("ledger audit for source-host requests; chunk-log sha unchanged") is under-operationalized: the source host string is never named, the prohibited tool events are never enumerated, and no expected chunk-log sha (or gate-vs-close equality rule) is pinned. T13DC's close shows the operational form (named tool events, inert-text carve-out, frozen chunk-log sha re-check). A9 ports that form across.
- Name-match/consideration falsifier ("unflagged lead or imputed consideration") is mechanical. Pass.

## D. RISK & DEFECT COVERAGE — STRONG BUT TWO CLASSES MISSING (A10)

Ledger items 1–5 correctly name: overlap-seller ambiguity, $0/nominal consideration, multi-name attribution, year-grain boundary, trust-string collisions. Missing and material:

- D1. Shared-document flip pairs. T13DC measured 3 shared doc_numbers each credited once per pin. A flip pair whose d1 or d2 is a shared doc needs the same per-pin discipline in the margin/consideration enrichment, or one deed's consideration is double-counted across pins. The charge cites shared-doc discipline in the analysis section but the defect ledger never names flip pairs touching shared docs as a failure class.
- D2. Truncated-chain flip pairs. 6 pins are TRUNCATION-SUSPECT (capped depth); a pair on such a pin may have a d1 that is not the true prior deed, so its window/delta is a lower-bound fact, not a market fact. ZERO-DOCS pins cannot form pairs (fine, implicit), but the capped-depth class must be explicit since window-days and deltas are the charge's core outputs.

Coverage-rate reporting for consideration (110/650 chain blanks upstream) is already required via the summary's "coverage rate" line — no amendment needed beyond A4's MISSING-counting rule.

## E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT

Cap 70 against measured precedent: T13DC (650 links, builder + independent verifier + close) closed at ~35 turns / $0.028 with peak projection 49; T13N closed peak projection 30 under the same cap. This charge is strictly smaller (192 rows, 5 outputs, joins verified 192/192 pre-dispatch, no corpus reads beyond streaming CSVs). Cap 70 is plausible with headroom for the determinism re-run and the independent pass. Continuation-over-re-dispatch and metering/write-first/batching/read-ordering all inherit via "PINS 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.md" (verified present: T13R PINS items 1–7 cover metering, read-ordering, batching, write-first, tiering, cost accounting, continuation). Session-persisted costUsd measurement is explicitly required. Continuation path adequate.

## F. SCOPE DISCIPLINE — PASS WITH A7 CLARIFICATION

Wave-2 exclusion, non-goals (no identity/beneficial-owner/intent, no memo edits, no parent edits), and parent-read-only posture are airtight. Six of seven frozen inputs are pinned by path + sha. Input 5 (E20 universes "as enumerated in the T13D close gate table") is resolvable but not self-contained: the resolving table exists and DOES enumerate all three files by path and sha (close-T13D-deeds.md INPUT GATES rows: isbe-d2-38699-contributors.csv 2cf8030f…; owner_year.csv ba217009…; lob-clients-full.csv af82e500… — all three files confirmed present at those paths), but the charge never gives the path of the T13D close itself, and the seat must guess it (actual: attribution/captures/crs-deeds-wrecking-v1/close-T13D-deeds.md). A7 removes the guess. Note the 75 MB owner_year.csv streams (PINS read-ordering already bars full loads) — no new rule needed. Operator universe (input 6) is pinned explicitly; normalization rules (input 4) likewise. No scope leak found.

## AMENDMENTS (apply as patch against the real file's line wrapping)

A1 (BLOCKING — decision-rule denominator; § ANALYSIS item 4 / decision-rule paragraph). Exact text to change: "denominator = the 192 qualifying flip pairs (each pair counted once); a buyer entity = one normalized name from the d2 grantee cell (a pair with multiple buyer names contributes one attribution per name, mirroring the T13DC attribution rule). CONCENTRATED iff the top-5 buyer names hold ≥40% of pair attributions; DIFFUSE iff top-5 hold <25%; else MIXED." Why: numerator (attributions, measured 333 on frozen data) and denominator (pairs, 192) are different units; shares can exceed 100% and the T13DC-mirroring claim is false (T13DC used 1,084 attributions). Replacement: "denominator = total buyer-name attributions N over the 192 pairs: explode each pair's d2 grantee cell on ";", normalize each token NAME-NORM v1, dedupe within the pair, count one attribution per surviving name (mirroring the T13DC attribution rule, whose denominator was likewise total attributions). Buyer share = top-k attributions / N. CONCENTRATED iff the top-5 buyer names hold ≥40% of N; DIFFUSE iff top-5 hold <25% of N; else MIXED. The seller-side secondary view uses denominator = total seller-name attributions M (explode seller_overlap_names on ";", normalize, dedupe within pair) with the same 40%/25% cutoffs."

A2 (§ ANALYSIS item 1, demolition position). Exact text to change: "demolition position: DEMOLISHED-BETWEEN (wrecking anchor year strictly between d1 and d2 years)". Why: anchor source file/column unnamed; d1/d2 year derivation unnamed. Replacement: "demolition position, with wrecking anchor year = anchor_issue_year carried from t13dc-pin-chains.csv via (pin10) join (constant per pin) and d1/d2 years = calendar year of the carried d1/d2 recorded dates: DEMOLISHED-BETWEEN (anchor year strictly between d1 and d2 years)".

A3 (§ ANALYSIS item 1, pair identity fields). Exact text to change: "the 192 pairs enriched per pair — parcel, d1/d2 doc numbers and dates, window days, seller (overlap name)". Why: all four already exist precomputed in the flip census (doc numbers, recorded dates, days_between, seller_overlap_names — verified populated 192/192); silent recompute risks divergence. Replacement: "the 192 pairs enriched per pair — parcel (pin10), d1/d2 doc numbers and recorded dates carried verbatim from the flip census, window days = carried days_between cross-checked against recomputed calendar-day d2_recorded_date − d1_recorded_date (FALSIFIER on any mismatch), seller = seller_overlap_names carried verbatim (split on ";" only inside the seller-side attribution view per A1)".

A4 (§ ANALYSIS item 1, consideration). Exact text to change: "d1/d2 consideration (numeric where present; blank counted CONSIDERATION-MISSING, never imputed), consideration delta where both numeric (reported raw, never annualized)". Why: source join unnamed (two frozen inputs carry consideration at different grains). Replacement: "d1/d2 consideration joined from t13dc-pin-chains.consideration via (pin10, d1_doc_number) / (pin10, d2_doc_number) (chain grain, deduped — never the 841-row wave1 grain): strip "$" and commas to numeric; blank or non-numeric counted CONSIDERATION-MISSING, never imputed. Consideration delta = d2 − d1 where both numeric (reported raw, never annualized)".

A5 (§ ANALYSIS item 1, demolition labels). Exact text to change: "DEMOLISHED-BEFORE-PAIR, DEMOLISHED- AFTER-PAIR — counts only, no intent language." Why: no assignment triggers; equality cases orphaned. Replacement: "DEMOLISHED-BEFORE-PAIR (anchor year earlier than both deed years), DEMOLISHED-AFTER-PAIR (anchor year later than both deed years); a pair whose anchor year equals either deed year is placed in neither and falls in the boundary sensitivity note (A6) — counts only, no intent language."

A6 (defect ledger item 4). Exact text to change: "a pair straddling the demolition year is placed by strict inequality, and near-boundary pairs are counted in a boundary sensitivity note, never silently assigned." Why: "near-boundary" population undefined. Replacement: "placement uses strict inequality, and the boundary sensitivity note population is exactly the pairs with anchor_year equal to d1_year or d2_year (the strict-inequality-unplaceable set), counted separately with their window days and deltas, never silently assigned to BEFORE/AFTER."

A7 (§ FROZEN INPUTS item 5). Exact text to change: "The E20 universe files as enumerated in the T13D close gate table (donor / owner / lobbyist-client, each by path + sha recorded there)". Why: the close's own path is unnamed so the seat must guess which close file holds the gate table. Replacement: "The E20 universe files as enumerated in the INPUT GATES table of attribution/captures/crs-deeds-wrecking-v1/close-T13D-deeds.md (donor / owner / lobbyist-client, each by path + sha recorded there; the seat records the three paths + shas in its gate check before any computation and stops on mismatch)".

A8 (§ ANALYSIS item 4, name-match). Exact text to change: "normalized flipper (buyer and seller) names matched against the donor/owner/lobbyist universes and the operator census — LEADS ONLY, every row collision-flagged." Why: match-key column per universe unnamed — the most error-prone join in the charge. Replacement: "normalized flipper (buyer and seller) names matched exact-normalized-string-only (NAME-NORM v1, no fuzzy/initial/suffix folding) against donor_name_verbatim in the donor file, owner_name (non-blank) in owner_year.csv, name in lob-clients-full.csv, and name_normalized in the operator census — LEADS ONLY (never identities), every row carrying its universe, both verbatims, and its T13N collision flag."

A9 (§ ACCEPTANCE NO-FETCH + § NO-FETCH LAW). Exact text to change: "Zero network fetches (ledger audit for source-host requests; chunk-log sha unchanged). FALSIFIER: any fetch event." Why: host string, prohibited events, and sha-equality rule unnamed. Replacement: "Zero network fetches: no web_fetch, web_search, curl, or any HTTP tool call; the only network-host strings in the session are inert text already present in frozen inputs (crs.cookcountyclerkil.gov). The seat re-measures attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv sha256 at gate and at close and asserts equality. FALSIFIER: any fetch/search tool event or any chunk-log sha change."

A10 (defect ledger, append items 6–7). Exact text to change: "5. Trust-style buyer strings (land trusts) are the collision-prone class here exactly as in T13DC; MULTI-ENTITY-n flags govern." Why: two material flip-analysis failure classes unnamed (shared docs; capped-depth pairs). Replacement: "5. Trust-style buyer strings (land trusts) are the collision-prone class here exactly as in T13DC; MULTI-ENTITY-n flags govern. 6. Shared-document pairs: the 3 T13DC shared doc_numbers are credited once per pin; a flip pair touching a shared doc carries per-pin consideration/margin, never pooled across pins. 7. Capped-depth pairs: on the 6 TRUNCATION-SUSPECT pins a pair's d1 may not be the true prior deed, so its window days and delta are lower-bound facts carried with the pin's completeness label, never market-rate claims."

A11 (§ ACCEPTANCE reconciliation). Exact text to change: "Pair reconciliation: every one of the 192 T13DC flip pairs lands in exactly one enriched row; no pair invented, none dropped. FALSIFIER: any count gap (bidirectional)." Why: join key unnamed for the independent pass. Replacement: "Pair reconciliation on key (pin10, d1_doc_number, d2_doc_number): every one of the 192 T13DC flip pairs lands in exactly one enriched row; no pair invented, none dropped. FALSIFIER: any key-set gap in either direction."

## COST / METERING

Session ledger /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/1ab90c74-e8de-447e-8d4b-6708be96f3f3.jsonl (the authoring seat's file, current judge work appended in-session): measured usage.costUsd records summed at verdict-writing time; cap-70 turn discipline held (read-only local passes, batched shells, no corpus re-reads). Model meta/muse-spark-1.3-contributor on the cmd lane throughout. Measured judge cost: session ledger sum 0.0199678 USD across 14 costUsd records at stop time (measured, never estimated).

JUDGE-COMPLETE
