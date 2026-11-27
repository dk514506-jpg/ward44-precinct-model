# VERDICT — Seat T13-DCQ (charge QA judge, deed-chain analysis charge)

Subject: `attribution/CHARGE-ATTR-T13DC-DEEDCHAIN-v1.md` (charge sha16 `482ffb7d2c73393c` per ledger)
Header verdict: **SOUND-WITH-AMENDMENTS**

## LANE / BILLING (verbatim per brief)

This seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan, model commandcode/meta/muse-spark-1.3-contributor. Not OpenRouter, not Nous, not Xiaomi.

## METERING

T1 turns≈16/40 at verdict authoring (read-only census + sha verification, batched). Session persisted. Measured `usage.costUsd` from this seat's persisted cmd session transcript (`~/.commandcode/projects/home-greenknight-ward44-model/651d7430-9d50-4051-824c-df759e580307.jsonl`, `"costUsd"` records summed, no estimates): 23 records, $0.022337 measured; turn count ~18/40 at verdict write.

## METHOD

Judged the CHARGE TEXT ONLY (analysis not run). Verified every cited artifact on disk: schemas + row censuses of `deeds-parcels-wave1.csv` (841 rows), `documents-catalog.csv`, `chunk-log.csv` (2,040 rows), `deeds-summary.md`, `wave1-universe.csv` (138 pins), `t13r-placed-wrecking-address-bridge.csv` (509 rows, `issue_year` column present), `t13n-normalization-rules.csv`, T13N close name-match law, T13R PINS. All shas re-measured with sha256sum. Key measured facts used as evidence throughout: 841 rows = only 650 distinct (pin10, doc_number) keys (191 exact-duplicate extra rows over 184 keys, all byte-identical in class/date/names); 122 pins with rows vs 138 universe = 16 ZERO-row pins; 119 pins carry a LATEST-DEED flag, 3 row-pins have none (all NEAR-only: 1420310023, 1420318002, 1420318004); 387 rows have multi-name (`;`) grantee cells; 9 pins carry >1 distinct wrecking permit across their rows; csv permit-years agree with bridge years on all 121 shared pins (0 disagreements); token pin 1420311011 has 10 csv rows but is ABSENT from the bridge; 3 detail docs are shared across pin pairs; chunk-log cap-code rows exist for 6 pins (see Axis A).

## AXIS A — EXECUTABILITY: FAIL (fixable; amendments A1, A5, A6, A9)

- **A-FAIL-1 (blocking): frozen input sha invalid.** Charge lines 33–34 pin chunk-log sha `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efb12ac63b6bc1de5242fea067ae` — 79 hex chars, not a valid sha256. Measured file sha is `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49` (differs in final 16). The seat's FIRST ACTION (verify sha) FAILS against the real file. Must fix (A1).
- **A-FAIL-2: duplicate-row handling unnamed.** 191 of 841 rows are exact duplicates of another row on the same (pin10, doc_number) key. "The ordered deed sequence" (lines 45–47) does not say whether duplicates are chain links (chain sums to 841, double-counting deeds) or collapsed (chain sums to 650 distinct links). An autonomous seat improvises here. Must fix (A5).
- **A-FAIL-3: multi-permit anchor source unnamed.** "Earliest wrecking permit on the pin" (line 48–49) names the aggregation (earliest — good) but not the source column: csv `wrecking_permits` cell (`permit:YYYY-MM-DD`) vs bridge `issue_year`. They agree on all 121 shared pins, but the token pin exists ONLY in csv cells — a bridge-only seat strands it. 9 pins have >1 distinct permit. Must fix (A6).
- **A-FAIL-4: composite sell-through keys unreferenced.** The csv carries `sell_through_ordering` (`permit:DEMOLITION-BEFORE-SALE`) per row; the charge neither reuses nor excludes it while asking for a re-derived timing analysis. Seat must guess whether to cross-check. Minor; folded into A6.
- **A-PASS: chain sort key** ("recorded_date asc, Doc Number tiebreak") is nearly mechanical; needs only numeric-vs-lexicographic tiebreak and NULL-DATE rule (0 blanks measured, rule retained) — folded into A5. Year extraction from bridge columns is obtainable (`issue_year` verified present); token permit year obtainable from csv cells (verified `N2975507:2026-10-28` on all 10 token rows).

## AXIS B — SPEC COMPLETENESS: FAIL (fixable; amendments A4, A7, A8, A9)

- **B-FAIL-1 (pre-registration integrity): decision-rule denominator undefined.** Lines 75–79: "top-5 grantees hold ≥40% of chain-deeds" — % of WHAT is not operational: 841 raw rows (inflated by 191 exact dups)? 650 distinct (pin,doc) links? DEED-CLASS only (670) or +NEAR (841)? Parcel counts (output 2's own grain is "distinct demolished parcels purchased")? Composite cells (387 rows, 1,400 raw name mentions; top raw name 28/1400 = 2.0%) — split per name or one vote per row? Each reading moves the share by several points around fixed thresholds, so the verdict IS tunable after seeing data. Must fix (A4).
- **B-FAIL-2: flip window undefined.** Lines 64–66: "purchase → resale within ≤3 years" names neither the date pair (recorded_date→recorded_date presumed, not stated), the day count (≤1095 days inclusive?), nor the linkage rule (must the reseller's grantor-name overlap the prior grantee-name, or is any next deed a "resale"?). Adjacent-chain-pair + normalized-name-overlap rule required (A7).
- **B-FAIL-3: chain labels not mechanically assignable.** COMPLETE is the untriggered default (fine); TRUNCATION-SUSPECT cites "the 4 capped pins" but chunk-log cap-code rows (TRUNCATION-SUSPECT/PAGE-SIZE-CAP, kind `sort-reconcile`) exist for SIX pins (1420113007, 1420113010, 1420113042, 1420121011, 1420124014, 1420310019) while the close narrates four capped result pages — hardcoding "4" bakes in a miscount. CHAIN-GAP-DECLARED ("visible … discontinuity", lines 52–53) is subjective with no comparison rule. No label exists for the 16 ZERO-row pins or the 3 NEAR-only-no-latest pins. Must fix (A9: code-driven capped rule, normalized-adjacent-pair gap trigger, two new labels).

## AXIS C — ACCEPTANCE FALSIFIABILITY: PARTIAL (fixable; amendments A8, A10)

- **C-PART-1: NO-FETCH check is one-sided as written.** "Any new crs.* request in this seat's session ledger" (lines 91–92) is the right ledger but the wrong pattern specificity: name the grep (`crs.cookcountyclerkil.gov`, `ResultByPin`, `Document/Detail`, `Additional`) and add the chunk-log audit (no new PLANNED rows). Fix in A10.
- **C-PART-2: 841-reconciliation is unidirectional and contradicts dedup.** "Sum of chain rows = 841" forces duplicates INTO chains. Replace with a bidirectional bucket rule: every csv row lands in exactly one class (chain link / exact-duplicate-of / zero-row-pin exclusion) and every chain row traces to ≥1 csv row (A8).

## AXIS D — RISK & DEFECT COVERAGE: PARTIAL (fixable; amendments A9, A11)

- Existing ledger covers financing-exclusion, DEED-IN-TRUST trustees, same-name collision flags, truncated-pin lower bounds — all real. **Material gaps missing:** (1) 191 exact-duplicate rows inflating any deed-counted denominator; (2) 387 composite multi-name grantee cells with no split rule (the largest quantitative hole); (3) 16 ZERO-row universe pins with no chain label or denominator treatment; (4) 3 shared detail docs across pin pairs (2204501002 on 1420323007/1420323008; 2109119033 and 0905849063 on 1420326013/1420326014) — chain rows legitimately repeat across pins, per-grantee parcel credits must dedupe within pin; (5) single-deed chains (flip-ineligible by construction, unstated); (6) gap detection needs the normalized-name comparison rule (NAME-NORM v1) stated, not implied. Fixed by A4/A7/A9/A11.

## AXIS E — COST/TOKEN DISCIPLINE: PASS (note)

Cap 70 for an 841-row, 5-output deterministic analysis is plausible: the closest precedent (T13N, similar census + independent verifier) peaked at projection 30/70. Standing PINS-7 (incorporated by reference, line 97) already provide write-first, batching, read-ordering, and micro-continuation-over-redispatch. Note (no amendment): seat should log checkpoints at chains-built / recurrence / independent-verify; no new authority needed.

## AXIS F — SCOPE DISCIPLINE: FAIL (fixable; amendments A1, A2, A3)

- Wave-2 exclusion, non-goals, and parent-read-only are airtight as written. Join-target pinning is LEAKY: (1) chunk-log sha invalid + stale (A1); (2) `t13n-normalization-rules.csv` carried with NO sha (measured `1489c1a2fd5797bf77d7966a3cc2b4d95b04c3a3d75f4d9fdcc21b9f…`, full value in A2); (3) the wrecking-year bridge — required by the reference brief ("confirm the bridge CSV carries them") and verified present — is NOT a frozen input and has NO sha in the charge (measured `32fe4d41…ed8a`, matches the T13D gate MATCH); (4) `wave1-universe.csv` (needed for the 138 denominator and zero-row enumeration) is NOT listed or pinned (measured `ea62d579…f9f9198fc7c065e7fc5e1d`, matches T13D close §WAVE-1 UNIVERSE). The grantee-recurrence join needs no file beyond these. Fix in A1–A3.

## AMENDMENTS (apply in order; line refs to the 118-line charge file)

**A1 — Fix chunk-log sha (blocking; Axis A/F).** Old text (lines 33–34):
`attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv sha256`
`    69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efb12ac63b6bc1de5242fea067ae`
Why: 79 hex chars (invalid sha256); measured file sha differs. Seat's first action fails otherwise.
Replacement:
`attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv sha256`
`    69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49`

**A2 — Pin the name-law sha (Axis F).** Old text (lines 37–38):
`5. attribution/analysis/t13n-ownership/t13n-normalization-rules.csv`
`   (NAME-NORM v1, applied verbatim)`
Why: join law carried without a pin; seat cannot detect drift.
Replacement:
`5. attribution/analysis/t13n-ownership/t13n-normalization-rules.csv`
`   sha256 1489c1a2fd5797bf77d7966a3cc2b4d95b04c3a3d75f4d9fdcc21b9c32e25b83`
`   (NAME-NORM v1, applied verbatim; measured to match T13N close)`

**A3 — Add the two missing frozen inputs (Axis F).** Old text (lines 39–41):
`6. The saved text dumps under captures/crs-deeds-wrecking-v1/ (grantor/`
`   grantee extraction may be re-checked against them; no re-parse of`
`   html needed beyond what the frozen CSVs carry)`
Why: wrecking-year source (bridge) and 138-universe source are join targets without pins.
Replacement: same lines 39–41 unchanged, then append:
`7. attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv`
`   sha256 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a`
`   (wrecking issue-year source: issue_year column; token pin 1420311011`
`   absent here — its year comes from the csv wrecking_permits cell per A6)`
`8. attribution/captures/crs-deeds-wrecking-v1/wave1-universe.csv`
`   sha256 ea62d57900341f79ea368b71676fcf404c42c59c61f9f9198fc7c065e7fc5e1d`
`   (138-pin universe; universe-minus-csv-pins enumerates ZERO-DOCS chains)`
`9. The saved text dumps under captures/crs-deeds-wrecking-v1/ (grantor/`
`   grantee extraction may be re-checked against them; no re-parse of`
`   html needed beyond what the frozen CSVs carry)`
And renumber old item 6's references accordingly (no other charge text cites item numbers).

**A4 — Operationalize the decision-rule denominator (Axis B; pre-registration integrity).** Old text (lines 75–79):
`- PRE-REGISTERED DECISION RULE (before computation): the accumulation`
`  readout is CONCENTRATED iff the top-5 grantees hold ≥40% of`
`  chain-deeds across the 138 parcels; DIFFUSE iff top-5 hold <25%;`
`  else MIXED, reported with the number. The rule is fixed here so the`
`  verdict cannot be tuned after seeing the data.`
Why: "chain-deeds" admits ≥4 readings spanning the thresholds (841 raw rows vs 650 distinct links vs parcel counts; composite-cell split rule).
Replacement:
`- PRE-REGISTERED DECISION RULE (before computation): collapse the 841`
`  csv rows to distinct (pin10, doc_number) chain links (650 expected;`
`  191 exact-duplicate rows excluded by count per A8); explode each`
`  link's grantee cell on ";" into one attribution per NAME-NORM-v1`
`  normalized name (both DEED-CLASS and DEED-CLASS-NEAR links included,`
`  class carried per attribution). Denominator = total normalized`
`  grantee attributions across the 138-parcel universe (ZERO-row pins`
`  contribute zero). The readout is CONCENTRATED iff the top-5`
`  normalized grantee names hold ≥40% of attributions; DIFFUSE iff`
`  top-5 hold <25%; else MIXED, reported with the number. Secondary`
`  readout (non-binding): distinct parcels per grantee / 138. The rule`
`  is fixed here so the verdict cannot be tuned after seeing the data.`

**A5 — Mechanical chain construction: dedup + sort key (Axis A).** Old text (lines 45–47):
`   1. t13dc-pin-chains.csv: per pin10, the ordered deed sequence`
`      (recorded_date asc, Doc Number tiebreak) — doc_number, doc_type,`
Why: duplicates and tiebreak grain unnamed.
Replacement:
`   1. t13dc-pin-chains.csv: per pin10, the ordered deed sequence built`
`      from distinct (pin10, doc_number) links only (exact-duplicate rows`
`      collapsed, count reported per A8; recorded_date parsed M/D/YYYY`
`      asc, NULLS LAST — 0 blanks expected, rule retained; tiebreak`
`      numeric Doc Number asc, then doc_class DEED-CLASS before`
`      DEED-CLASS-NEAR) — doc_number, doc_type,`

**A6 — Wrecking-year source + multi-permit rule (Axis A).** Old text (lines 47–49):
`      consideration, years_before_`
`      wrecking (wrecking issue year − recorded year, earliest wrecking`
`      permit on the pin). Chains carry their own completeness label:`
Why: source column unnamed; token pin only in csv cells.
Replacement:
`      consideration, years_before_`
`      wrecking (issue_year − recorded year, integer years; anchor = the`
`      pin's earliest wrecking permit: bridge issue_year where the pin`
`      is present, else the earliest date in the csv wrecking_permits`
`      cell — the token-pin rule, covering 1420311011/N2975507; the 9`
`      multi-permit pins take the earliest by this rule, no exceptions).`
`      Chains carry their own completeness label:`

**A7 — Mechanical flip definition (Axis B).** Old text (lines 64–66):
`   4. t13dc-flip-census.csv: parcels whose chain shows purchase →`
`      resale within ≤3 years (declared window), with the buyer→seller`
`      name pair — the speculation census, counts only.`
Why: date pair, day count, and linkage rule unnamed.
Replacement:
`   4. t13dc-flip-census.csv: parcels whose chain shows purchase →`
`      resale within ≤3 years (≤1095 days, recorded_date of deed d1 to`
`      recorded_date of the next deed d2 in the same pin's ordered chain,`
`      both dated; linkage requires the normalized grantor-name set of d2`
`      to intersect the normalized grantee-name set of d1; both`
`      DEED-CLASS and DEED-CLASS-NEAR eligible, class carried;`
`      single-deed chains ineligible by construction), with the`
`      seller→buyer name pair (seller = overlapping normalized name,`
`      buyer = grantee of d2) — the speculation census, counts only.`

**A8 — Bidirectional reconciliation with dedup accounting (Axis C).** Old text (lines 88–90):
`- [ ] Chain reconciliation: sum of chain rows = 841 pin-doc rows from`
`       deeds-parcels-wave1.csv exactly (no row invented, none dropped;`
`       exclusions counted per class). FALSIFIER: any count gap.`
Why: unidirectional; forces duplicates into chains.
Replacement:
`- [ ] Chain reconciliation (bidirectional): every one of the 841 csv`
`       rows lands in exactly one bucket — chain link (650 distinct`
`       (pin10, doc_number) keys expected), exact-duplicate-of a chain`
`       link (191 expected, counted), or ZERO-DOCS-chain pin (16 pins,`
`       placeholder rows counted separately); and every chain row traces`
`       to ≥1 csv row. FALSIFIER: any csv row unbucketed, any chain row`
`       untraceable, or any bucket count drifting from expected without`
`       a declared reason.`

**A9 — Mechanical chain labels + new classes (Axis B/D).** Old text (lines 50–53):
`      permit on the pin). Chains carry their own completeness label:`
`      COMPLETE / TRUNCATION-SUSPECT (the 4 capped pins from T13D's`
`      declared deviation) / CHAIN-GAP-DECLARED (a visible grantor-grantee`
`      name discontinuity the captured docs cannot bridge — counted, not`
`      guessed).`
Why: hardcoded "4" miscounts the chunk log; gap trigger subjective; zero-row and NEAR-only pins unlabeled.
Replacement:
`      permit on the pin). Each chain carries exactly one completeness`
`      label, assigned mechanically: TRUNCATION-SUSPECT iff the pin has`
`      any chunk-log row with reason_code TRUNCATION-SUSPECT or`
`      PAGE-SIZE-CAP (code-driven, not a hardcoded count); ZERO-DOCS-CHAIN`
`      iff the universe pin has no csv rows (16 expected; excluded from`
`      timing/flip denominators, counted); NEAR-ONLY-NO-LATEST iff its`
`      rows carry no LATEST-DEED flag (3 expected); CHAIN-GAP-DECLARED at`
`      any ordered adjacent pair (both dated, non-first deed) where the`
`      normalized grantor set is disjoint from the prior link's`
`      normalized grantee set, with the earliest captured deed year`
`      stated; else COMPLETE. Gap labels mark completeness, never`
`      ownership inference.`

**A10 — Operationalize the NO-FETCH falsifier (Axis C).** Old text (lines 91–92):
`- [ ] Zero network fetches. FALSIFIER: any new crs.* request in this`
`       seat's session ledger.`
Why: pattern and ledger unnamed; chunk-log side channel open.
Replacement:
`- [ ] Zero network fetches. FALSIFIER: the seat's persisted session`
`       transcript matches crs.cookcountyclerkil.gov|ResultByPin|`
`       Document/Detail|Additional(%3FIndex)?Index, or the capture`
`       chunk-log gains any row beyond the frozen sha. Re-checking saved`
`       text dumps and HTML on disk is allowed and is not a fetch.`

**A11 — Shared-doc recurrence rule (Axis D; new defect entry).** Append to DEFECT LEDGER (after line 118):
`5. Shared documents across pins (3 measured: 2204501002 on`
`   1420323007/1420323008; 2109119033 and 0905849063 on`
`   1420326013/1420326014): the same deed legitimately appears in two`
`   pins' chains. Per-grantee parcel credits dedupe within pin (one`
`   parcel credit per normalized grantee per pin); deed-counted shares`
`   count each pin's link once with the shared doc_number cited.`
Why: recurrence join double-counts otherwise.

**A12 — Timing-lag units (Axis B).** Old text (lines 59–62):
`   3. t13dc-acquisition-timing.csv: for each pin, the lag from each`
`      deed in its chain to the wrecking permit year, with`
Why: "lag … to the wrecking permit year" admits year-difference vs day-difference readings, shifting band membership.
Replacement:
`   3. t13dc-acquisition-timing.csv: for each pin, the lag from each`
`      deed in its chain to the wrecking permit (anchor per A6: lag_days`
`      = issue_date − recorded_date in days; ZERO-DOCS chains excluded,`
`      undated deeds → UNBANDED counted class), with`

## WHAT IS SOUND (no change needed)

Objective and NO-FETCH law; frozen pins for deeds-parcels (verified MATCH), documents-catalog (verified MATCH), deeds-summary (verified MATCH); NAME-NORM verbatim discipline with per-row collision flags; pre-registered thresholds (40/25) with anti-tuning intent; 138-parcel universe framing for recurrence; non-goals and parent-read-only; cap-70 plausibility with standing PINS-7 continuation.

## JUDGE-COMPLETE
