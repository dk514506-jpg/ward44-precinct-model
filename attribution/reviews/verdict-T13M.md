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
