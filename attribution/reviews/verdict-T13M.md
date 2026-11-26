# VERDICT-T13M — Seat R independent review of MEMO-T13M-demolition-readout.md

**BLIND DECLARATION.** Seat R (reviewer leg) read NO author close (`attribution/memos/close-t13M-memo.md`) and NO sibling review file. This verdict was formed solely from the memo under review and the pinned artifacts listed below, recomputed independently. Model-family separation per dispatch record (commit 46ff357): author deepseek ≠ reviewer glm-5.3-flash.

Charge: CHARGE-ATTR-T13M-MEMO-v1 — full sha256 `7adc8b8dc41a7abca5e36e7f5e120c0e30e14265413c40522a05e9b669969c15`, verified FIRST ACTION; sha16 pin `7adc8b8dc41a7abc` MATCH.
Pinned artifacts verified before any read:
- `t13f-precinct-year-demolition-union.csv` sha256 `33ec284efc56edada5d7589c2070c9a99d23554827429811781991616d0ca385` MATCH
- `t13f-e19-contrast.csv` sha256 `2bc2f329fe931bc3d422fb2843a74b6f21fee13da5a04d077d81aa7cd5393520` MATCH
- `t13r-match-census-wrecking-tokenless.csv`, `t13r-match-census-keyword-slice.csv`, `e19-transition-event-timing.csv`, `e20-match-census.csv`, `dossier-clark3839.md` — read as-is from gated paths (no sha pin in brief).

## Header table

| Claims checked | PASS | DISCREPANT |
|---|---|---|
| 23 | 22 | 1 |

(19 claim-trace appendix rows C1–C19 + 3 supplementary body-claim recomputations + 1 untraceable-number check.)

## Per-claim evidence rows (recomputed from pinned artifact rows)

Artifact keys: **U** = `t13f-precinct-year-demolition-union.csv` (skip 1 caveat line), **E** = `t13f-e19-contrast.csv`, **T** = `e19-transition-event-timing.csv`, **MT/MK** = match censuses, **E20** = `e20-match-census.csv`, **D3839** = `dossier-clark3839.md`.

| ID | Memo claim | Artifact recomputation | Result |
|---|---|---|---|
| C1 | 512 placed = 3 token + 509 bridge | U sums over 44001–44021 all years: placed=512, token=3, bridge=509 | PASS |
| C2 | 653 all-wreck rows | U `wrecking_permits_n` ALL-WARD44 2006–2026 = 653 | PASS |
| C3 | 512 = 78.4% of 653 | 512/653 = 78.407% | PASS |
| C4 | 18,336 permit corpus | U `permits_n` ALL-WARD44 2006–2026 = 18,336 | PASS |
| C5 | 44016 = 75/512; 44002 = 74/512 | U per-precinct sums: 44016=75, 44002=74 | PASS |
| C6 | 44019=58, 44010=57, 44009=45; top-5 = 309 (60.4%) | U sums 58/57/45; top5=309, 60.35%; ranked top-5 set is exactly {44016,44002,44019,44010,44009} | PASS |
| C7 | uniform 2/21=9.5% (48.8); 149=3.1×; top-5 2.5× of 23.8% | 9.52%; 48.76; top2=149 → 3.056×; 23.81% → 2.535× | PASS |
| C8 | 2006–08=130 (25.4%); 2012–15=148 (28.9%); 2021–26=88 (17.2%) | U real-precinct year-band sums: 130 (25.39%), 148 (28.91%), 88 (17.19%) | PASS |
| C8b | band uniform expectations 14.3/19.0/28.6 | 3/21=14.29%, 4/21=19.05%, 6/21=28.57% | PASS |
| C9 | median placed year 2014 | E `WRECKING-PLACED-N` cumulative: thru-2013=237, thru-2014=281; 256th–257th of 512 both in 2014 | PASS |
| C10 | 59/97 (60.8%) vs 54/600 (9.0%) = 6.8× | E sums: tw=59, tn=97 (60.82%), fw=54, fn=600 (9.00%), ratio=6.758× | PASS |
| C11 | union basis 64/97 (66.0%) vs 70/600 (11.7%) | E sums: transition-union=64 (65.98%), firstyes-union=70 (11.67%) | PASS |
| C12 | 2021–26 transitions-with-wrecking 15,5,7,8,9,12 = 56 of 59; 79 transitions | E per-year values [15,5,7,8,9,12], sum=56; E19-TRANSITIONS-N 2021–26 = 79 | PASS |
| C13 | permit-distance median 1; 61 of 83 at 0–1 | T CELL/event_type=PERMIT distance-valued n=83 (0×15, 1×46 → 61 at 0–1); median=1 | PASS |
| C14 | 509/650 bridge (78.3%); 28 ambiguous; 113 no-hit | MT: PLACED-ADDRESS-BRIDGE=509/650 (78.31%), AMBIGUOUS-ADDRESS-MULTI-PIN10=28, ADDRESS-NO-BRIDGE-HIT=113 | PASS |
| C15 | keyword 17/21 placed (81.0%) | MK: PLACED-ADDRESS-BRIDGE=17/21 (80.95%) | PASS |
| C16 | 44002 74/373 (19.8%); 44016 75/682 (11.0%); 44010 57/338 (16.9%); 44011 34/455 (7.5%); ward 512/18,336 (2.8%) | U sums: 373/682/338/455 permits; rates 19.84/11.00/16.86/7.47/2.79% | PASS |
| C17 | 373/18,336 (2.0%); 682/18,336 (3.7%) | 2.03% / 3.72% | PASS |
| C18 | E20 25/150 (16.7%), 4/150 (2.7%), 0 both, 121/150 | E20 MATCH-CLASS rows: OWNER-ONLY 25/150 (16.67%), LOBBYIST-CLIENT-ONLY 4/150 (2.67%), BOTH 0, NEITHER 121/150 | PASS |
| C19 | C3839 dates | D3839 §Timeline: deed 2016-06-01, demolition permit issued 2019-08-09, new construction issued 2020-01-27, donations 2022-09-28 → 2026-06-23; single-case status matches | PASS |
| S1 | §E1: four precincts (44003,44004,44008,44012) place 0 | U per-precinct sums: zero set = exactly [44003,44004,44008,44012], no fifth | PASS |
| S2 | §E2: "all 28 contrast years" | E carries 28 year-blocks (1999–2026) | PASS |
| S3 | §Basis: remainder = 28 ambiguous + 113 no-hit of 653 | 653 − 512 = 141 = 28 + 113 (C14 rows) | PASS |
| D1 | §E4 (memo line 46): "17 pins appear in both the transition and first-yes sets" | **UNTRACEABLE.** No claim-trace appendix row maps this number; no pinned artifact carries a transition∩first-yes pin-overlap statistic (E is year×metric aggregates; T is event-distance cells; censuses carry no pin-set intersection). Not recomputable from gated tables. | **DISCREPANT** |

## Guardrail sweep

| Sweep | Result | Evidence |
|---|---|---|
| (a) Situs-snapshot caveat on every bridge-derived figure | **PASS** | Global declaration at §Basis ("read before every number", tag scope stated: 509 of 512 placed rows bridge-derived); inline **[SS]** present on every downstream claim-bearing passage: §Match census, §E1 precinct, §E1 time (2×), §E2 ([SS, E19 basis]), §E4 (2×). E20 and C3839 figures are not bridge-derived and correctly carry no tag. No claim anywhere reads bridge placement as permit-time geography. |
| (b) Denominator on every share/rate | **PASS** | Every share stated X of Y: 149/512→29.1% ("on the 512-basis"), 309/512→60.4%, 75/512, 74/512, 130/512, 148/512, 88/512, 59/97, 54/600, 64/97, 70/600, 74/373, 75/682, 57/338, 34/455, 512/18,336, 373/18,336, 682/18,336, 509/650, 17/21, 25/150, 4/150, 121/150. No bare count dressed as a rate found. |
| (c) No causal language beyond "consistent with" | **PASS** | "consistent with" used at the four inferential points (short answer, §E4 ×2, bottom line); §E2 explicitly refuses precedence ("pin co-location, not a signed time order"); "demolition-adjacent" is co-location wording; "not scattered decline" is a stated refutation, not a mechanism claim. |
| (d) C3839 as pattern instance + single-case limitation at every citation | **PASS** | Cited at §Basis bullet ("pattern instance, single-case, cited as such") and §C3839 section ("one … sequence"; "cannot establish a mechanism or a rate"). Dossier's own SINGLE-CASE status agrees. Bottom line does not lean on C3839. |
| (e) No mixed-basis number | **PASS** | 512-basis vs 653-basis labeled at every joint use (78.4% of 653); 18,336 corpus declared exposure-denominator-only; E19 figures labeled 600/97 basis; union/keyword basis labeled in §E2. No number found spanning bases without a label. |

## Verdict discipline (four pre-registered expectations)

| Section | Ends with | Evidence present | OPEN names capture | Result |
|---|---|---|---|---|
| E1 CONCENTRATION | PASS (precinct+time); owner-cluster **OPEN** | Yes — top-two/top-five shares with denominators, year bands, zero-precinct set | Yes — owner-cluster OPEN points to §What-one-more-capture item 2 (demolition-permit ownership) | PASS |
| E2 TIMING | PASS (quantification); directional precedence **OPEN** | Yes — 59/97 vs 54/600 summed across all years, union basis, per-year crossings | Yes — precedence OPEN resolved by §E3 named capture | PASS |
| E3 PRECEDENCE-WITH-DISTANCE | **OPEN** | Yes — states no gated table carries the signed lag; per-pin join barred as new computation | Yes — named capture: pin-level signed-lag join (`t13r-placed-wrecking-address-bridge.csv` + `e19-renovation-onsets.csv`), median + GT1 buckets (≤0, 1–3, 4–7, >7) | PASS |
| E4 HONEST-NULL | PASS | Yes — three refutations each stated with numbers (exposure/partial-corridor/null-restoration) | n/a | PASS |

## PINS reconciliation (reviewer cap 40)

- Lane/billing (verbatim): "this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi."
- Metering: `T1 turns=13/40 proj=~119k` (13 assistant turns through verdict write; peak recorded session input 118,678 tokens at last metered turn — recorded, not estimated).
- Batching: pinned-artifact reads and directory listings executed in batched parallel calls (largest batch 5 calls); recomputation executed as a single scripted pass over the pinned CSVs.
- Read-ordering: charge sha verified first action; artifact shas verified before any artifact read; censuses/timing/dossier read before derived work; no corpus loaded (`register.csv` never touched).
- Session persisted: session `baeee085-bf55-4ac9-8926-9a35d58505fa`; session `usage.costUsd` recorded = **0.05282495** (sum of the 11 per-turn usage records in the persisted session log at verdict write — metered, never estimated).
- Continuation over re-dispatch: no re-dispatch occurred; single session.

## Final

VERDICT: DISCREPANT — 1 discrepancy:
- **D1** (memo line 46, §E4): "17 pins appear in both the transition and first-yes sets" is an unsourced number — no claim-trace appendix row, no pinned artifact carries transition∩first-yes pin-set overlap, and it is not derivable from the pinned aggregates. Charge acceptance falsifier "an unsourced number" applies. All 19 appendix claims and all other checked body numbers recompute PASS; all five guardrails PASS; verdict discipline PASS. Adjudication of D1 per the standing adjudicator cycle.

---

## ADJUDICATION — D1 (Seat T13-MA)

Adjudicator seat T13-MA. Lane/billing (verbatim, as charged): "this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi." Verified at disk, this session.

### FINDING

**D1 is NOT upheld on its stated ground ("unsourced / underived / not recomputable from gated tables"); it IS upheld only as a narrow claim-trace completeness defect.** Split ruling: the reviewer's charge that the number is unsourced/erroneous is REJECTED (the value 17 is correct and derivable), while the narrower finding that the number carries no claim-trace row is SUSTAINED. The sentence as filed is allowed to stand, with a trace row added.

Three sub-claims make up D1's "UNTRACEABLE" row (verdict line 48). Adjudicated one by one:

- **(a) "No claim-trace appendix row maps this number" — TRUE.** Appendix rows C1–C19 (memo lines 73–91) carry no row for a transition∩first-yes pin-overlap. Confirmed by full read of memo lines 67–93.
- **(b) "No pinned artifact carries a transition∩first-yes pin-overlap *statistic*" — TRUE literally, MISLEADING materially.** No gated file carries a precomputed OVERLAP/BOTH/INTERSECT metric (checked `t13f-e19-contrast.csv` metrics list and both E19 CSVs). But the two E19 artifacts carry the pin **sets** at row level, from which the overlap is a direct count.
- **(c) "Not recomputable from gated tables" — FALSE.** The number recomputes to exactly **17** at disk:
  - `attribution/analysis/condition-transitions/e19-transition-event-timing.csv` sha256 `6a6bbc79ca6c0d089ac70000d501771e2a69d8bc9cb4c5820cf7dab6c209d040` → 97 `record_type=TRANSITION` rows, **95 distinct `pin10`**.
  - `attribution/analysis/condition-transitions/e19-renovation-onsets.csv` sha256 `2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126` → 600 `record_type=FIRST-YES-PIN` rows, **600 distinct `pin10`**.
  - |distinct TRANSITION `pin10` ∩ distinct FIRST-YES-PIN `pin10`| = **17** (identical under the row-count convention: 17 TRANSITION rows whose pin is also a first-yes pin; the 2 duplicate transition pins are neither in the first-yes set, so row-count = distinct-count = 17).

Both artifacts are gated/sha-pinned: onsets.csv is frozen input #4 in `CHARGE-ATTR-T13F-FOLD-v1.md` and pinned in `CHARGE-ATTR-TIER1-WAVE-v1.md`; timing.csv is frozen input #4 of T13F and cited at memo C13. The memo also names onsets.csv at memo line 41 as an existing gated input. The reviewer's verdict rests its DISCREPANT on leg (c); leg (c) is factually wrong. **The true value is 17 — exactly the numeral the memo prints.** The author did not fabricate or mis-type; the number is correct.

What remains genuinely defective is **provenance, not value**: the memo prints a cross-table set count (a per-pin join result) as a flat inference-grade fact, with (i) no appendix row and (ii) no in-line pointer to the second input table. That is a real authoring defect under the charge's own acceptance falsifier ("Every numeric claim traces to a pinned artifact row"), but it is a trace defect, not an unsourced/wrong number.

**Internal-consistency note (aggravating but not disabling):** memo §E3 (line 41) calls a "per-pin join across reference inputs" a "new computation barred by the charge," yet §E4 (line 46) asserts the result of a per-pin set intersection across two of those same inputs. The number is derivable; the inconsistency is that the seat presented the join result without acknowledging it as its own derivation. This is why the trace row (REMEDY 1) and a one-clause attribution (REMEDY 2) are required — not a strike.

**Transposition check (brief):** NOT a transposition. There are three distinct, coincidentally-equal 17s in this line — (i) T13B: "17 first-yes pins have a description-demolition PIN token" (`close-t13B-analysis.md` line 34; `t13-year-contrast.csv`); (ii) T13F: "17 bridge-placed keyword-only demolition rows" (`close-t13F-fold.md` lines 26/35); (iii) the pin-overlap 17 verified here. The memo's sentence states (iii), and (iii) is true at 17. The numeral collision is a latent hazard (see DEFECT-LEDGER) but the printed value is correct for the printed claim.

### REMEDY (mechanical; executable by a micro-seat; do NOT strike the sentence)

Operate on `attribution/memos/MEMO-T13M-demolition-readout.md`. The disputed value is CORRECT (17); the fix is to trace it, not remove it.

1. **Insert new appendix row C20** immediately after the C19 row (which is line 91; insert as a new line before the blank line 92). Insert this exact line (single line, no wrapping, no inline backticks):

```
| C20 | §E4 line 46: "17 pins appear in both the transition and first-yes sets" | attribution/analysis/condition-transitions/e19-transition-event-timing.csv (sha256 6a6bbc79ca6c0d089ac70000d501771e2a69d8bc9cb4c5820cf7dab6c209d040) + attribution/analysis/condition-transitions/e19-renovation-onsets.csv (sha256 2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126) | distinct pin10 where record_type=TRANSITION (95 pins) intersected with distinct pin10 where record_type=FIRST-YES-PIN (600 pins) = 17 |
```

2. **Amend memo line 46** by replacing the exact substring:

   `17 pins appear in both the transition and first-yes sets.`

   with:

   `17 distinct pins appear in both the transition and first-yes sets (a set count the memo derives across the two gated E19 pin tables; C20).`

   (Number unchanged; adds derivation attribution and trace pointer. The paragraph's argument — that co-location cannot be separated from precedence without the signed-lag capture — still stands and is unaffected.)

3. **Append one clarifying note** to line 93 (the derived-values note), replacing:

   `Derived values not tabulated above (ratios, percentages, medians) are arithmetic on the cited cells only; no statistic outside these tables is introduced.`

   with the same sentence plus: ` C20 is a distinct-pin10 set intersection across the two E19 pin tables named therein; it is a set-cardinality count, not a rate or estimate.`

Do **NOT** alter any other line. **Do NOT strike the clause.** The clause is factually correct; striking it would delete a true statement and weaken the honest-null argument for no evidentiary gain.

Verification for the micro-seat (deterministic, must reproduce 17):
```
cd attribution/analysis/condition-transitions
awk -F, 'NR>1&&$1=="TRANSITION"{print $2}'  e19-transition-event-timing.csv | sort -u > /tmp/tp
awk -F, 'NR>1&&$1=="FIRST-YES-PIN"{print $2}' e19-renovation-onsets.csv    | sort -u > /tmp/fp
comm -12 /tmp/tp /tmp/fp | wc -l     # expect: 17
```

### BASIS (own at-disk evidence)

- shas re-computed this session and MATCH the values recorded in `close-t13F-fold.md` line 18:
  `6a6bbc79ca6c0d089ac70000d501771e2a69d8bc9cb4c5820cf7dab6c209d040  e19-transition-event-timing.csv`
  `2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126  e19-renovation-onsets.csv`
- `e19-transition-event-timing.csv`: 136 lines = header + 97 TRANSITION + 38 CELL; 95 distinct TRANSITION pin10; duplicate transition pins `1429202004`, `1429204037` (neither is a first-yes pin).
- `e19-renovation-onsets.csv`: 631 lines = header + 600 FIRST-YES-PIN + 30 ONSET-YEAR; 600 distinct first-yes pin10; zero duplicate first-yes pins.
- Intersection (distinct) = 17; intersection (transition-row count) = 17.
- The 17 pins, with first-yes year vs transition change_year (shows they are the same parcels at different evidence points, i.e. genuine co-location, not a self-consistent-time artifact):
  `1420217011 1999→2026, 1420311028 2003→2003, 1420314010 1999→2023, 1420319015 1999→2021, 1420319029 1999→2024, 1420322032 1999→2024, 1420330010 1999→2026, 1420407027 2003→2003, 1420417005 1999→2025, 1420417006 1999→2025, 1420420055 1999→2022, 1420423015 1999→2022, 1428105015 1999→2026, 1429206037 1999→2021, 1429210008 1999→2023, 1429227015 1999→2026, 1429230003 2000→2025`.
- Of the 17, 16 have `permit_event_status=WITH-EVENTS` and 1 `WITHOUT-EVENTS` (consistent with the claim being about pin-set membership, not permit-timing).
- Bound on the argument (why the number is legitimate but not decisive): the decisive co-location quantity would be overlap of *wrecking-placed* transitions with *wrecking-placed* first-yes pins. The wrecking-placed first-yes **pin set is NOT in any gated artifact** (`t13f-e19-contrast.csv` carries only the count 54, not pin identities), so THAT overlap is not derivable and remains OPEN — exactly as memo §E3 states. The derivable 17 is the full-set overlap; it is correct and honest for the sentence as written.
- Alternate convention check (does not change the ruling): restricting transitions to `permit_event_status=WITH-EVENTS` (81 distinct pins) ∩ first-yes = 16 — a different quantity; the memo states the full-set overlap, whose value is 17. No convention yields a number ≠17 for the sentence as written.

### DEFECT-LEDGER-ENTRY

**General form — DEFECT CLASS: "UNTRACED CROSS-TABLE SET COUNT PRESENTED AS GATED FLAT FACT."** An inference-grade seat prints the cardinality of a join/set-operation across two pinned tables as a bare fact with (i) no claim-trace appendix row and (ii) no in-line pointer to the second table, and without marking it as the seat's own derivation. The numeral may be perfectly correct (as here, =17) yet be provenance-invisible: a reviewer cannot recompute it from the memo's cited rows alone, and it is numerically vulnerable to same-corpus collisions.

**Detection rule (for the standing reviewer/adjudicator sweeps):**
1. Any numeral in inference-grade prose whose recomputation requires a table NOT named in the memo's claim-trace appendix → require a C-row before PASS.
2. Any numeral whose derivation is a set intersection / join across ≥2 tables → require both shas in the C-row.
3. Any numeral in a line whose value also appears as a different quantity in the same corpus (here, three 17s) → collision flag; require explicit restatement of which 17.

**Blast radius — claims that inherit the class:**
- **Within MEMO-T13M:** only C20 is missing; all other 19 appendix claims (C1–C19) map to gated rows and recompute (reviewer PASS confirmed; adjudicator spot-check of C9/C10/C13/C16 consistent). No other body claim is an untraced cross-table set count. The E4 honest-null ARGUMENT does not inherit the defect: it stands on the 59/97 vs 54/600 contrast and the §E2 co-location limit, independent of the 17.
- **Within the reviewer artifact:** `verdict-T13M.md` line 48 inherits a reviewer-leg defect — its leg (c) "not recomputable from gated tables" is false. This ADJUDICATION supersedes that leg; the DISCREPANT label on D1 as a *wrong/unsourced number* is withdrawn; the *untraced-row* finding is sustained.
- **Downstream consumers at risk:** any later memo / decision brief that re-quotes "17 pins in both sets" (a) inherits an untraced numeral unless it cites C20, and (b) faces a live three-way-17 collision — T13B (description-demolition-token pins = 17), T13F (keyword-only bridge placements = 17), and this pin-overlap (= 17) — such that a future transposition among them would be **numerically invisible** and catchable only by re-deriving the set operation, never by eyeballing the digit. Recommendation: any future use of "17" in the T13 line must name which 17 and cite the C-row or source table.
- **Defect severity:** LOW (value correct; argument unaffected) with HIGH collision-risk amplification (silent transposition hazard). Fix is one appendix row + one attribution clause; no strike.

**Metering (T1):** turns=24/40; peak session input ≈ 48,074 tokens (metered at last read, not estimated). Session persisted; session log `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/a2879a30-f4ec-4372-9442-b4c3f4b6e7da.jsonl`; `usage.costUsd` (sum of usage records at this ruling-write read) = **0.04201419**.

ADJUDICATION-COMPLETE
