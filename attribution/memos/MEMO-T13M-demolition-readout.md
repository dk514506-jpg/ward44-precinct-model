# MEMO-T13M — Demolition & Disinvestment Readout (ward 44)

Status: AUTHORED (skeleton written first; sections appended; claim-trace appendix and completion marker last).
Charge: CHARGE-ATTR-T13M-MEMO-v1, sha16 pin `7adc8b8dc41a7abc`, verified FIRST ACTION (match).
Seat M (author). Reviewer seat R is separate; this memo is not self-reviewed.

## Question (binding)

Does physical destruction (wrecking/demolition permits, folded 512-permit placed basis) in ward 44 concentrate — by precinct, by time, and by owner-cluster — and does demolition precede renovation transitions (E19), consistent with a buy-demolish-redevelop cycle rather than scattered decline?

**Short answer.** Destruction concentrates sharply by precinct and moderately by time: on the 512-basis, two precincts carry 29.1% of placed wrecking and five carry 60.4%. It does **not** yet concentrate demonstrably by owner-cluster — the gated tables do not carry demolition ownership, so that lens is OPEN. On E19, transitions are **6.8×** more likely to sit on a demolition-placed pin than first-yes onsets are, which is *consistent with* a redevelopment corridor but does **not** establish that demolition *precedes* renovation — the contrast is pin co-location, not a signed time lag. The one thing the data clearly refutes is "scattered decline."

## Basis and standing caveats (read before every number)

- **Placed (512) basis.** 512 wrecking permits placed by address: **3 token + 509 bridge** — the 512-basis. It is 78.4% of the **653** all-wreck wrecking rows (653-basis); the rest are unplaced (28 ambiguous, 113 no-hit; §Match census).
- **Situs-snapshot caveat [SS].** Every bridge-derived figure below resolves the permit's address against the **2026** assessor situs snapshot, not year-of-issue geography. A bridge placement says the address resolves to that parcel *today*, not at permit issue. 509 of 512 placed rows are bridge-derived, so this caveat attaches to essentially every placement figure. Tagged **[SS]** inline.
- **Basis labels are never mixed.** Placement figures are 512-basis only; the 653 all-wreck count is labeled when used; E19 figures are 600-first-yes / 97-transition basis; the 18,336-permit corpus is used only as an exposure denominator and is labeled.
- **Rates carry denominators.** Every share states X of Y. No bare count is dressed as a rate.
- **No causal language beyond "consistent with."** C3839 is a pattern instance, single-case, and is cited as such.

## Match census (what "placed" means)

Of 650 token-less wrecking rows, 509 bridge to a stage-8 parcel address (78.3%), 28 are ambiguous multi-pin10 (counted, **not** placed), 113 have no bridge hit (unplaced). Keyword-only demolition slice: 17 of 21 placed (81.0%). [SS]. Source: `t13r-match-census-{wrecking-tokenless,keyword-slice}.csv`.

## E1 CONCENTRATION — VERDICT: **PASS** (precinct and time); owner-cluster **OPEN**

**By precinct (512-basis, 21 precincts).** Top two: **44016 = 75/512 (14.7%)** and **44002 = 74/512 (14.5%)** — matching the delta-table expectation of ~74 each [SS]. Top five: 44016 75, 44002 74, 44019 58, 44010 57, 44009 45 = **309/512 (60.4%)** [SS]. Uniform share for two of 21 precincts is 9.5% (expected 48.8 permits); observed 149 is **3.1×** the uniform expectation, and top-five is 2.5× its 23.8% uniform share [SS]. Four precincts (44003, 44004, 44008, 44012) place **0** wrecking.

**By time (512-basis, median year 2014).** Placement is front-loaded and banded, not flat: **2006–2008 = 130/512 (25.4%)** against a 14.3% uniform expectation for 3 of 21 years, and **2012–2015 = 148/512 (28.9%)** against 19.0% [SS]. Recent years run **below** uniform: 2021–2026 = 88/512 (17.2%) vs 28.6% expected. [SS].

**By owner-cluster — OPEN.** No gated table carries demolition-permit ownership clustering; E20 is a donor↔owner **name-match** census on the 38699 donor universe (25/150 owner-only = 16.7%, 4/150 lobbyist-client-only, 0 both, 121/150 neither), which is adjacent to — not a measure of — destruction ownership. Treating it as demolition-owner concentration would be a basis error. Resolving capture named at §What one more capture would buy.

## E2 TIMING — VERDICT: **PASS** (quantification); directional precedence **OPEN**

Across all 28 contrast years (summed, not a single row): **transition pins sit on placed wrecking 59/97 (60.8%)** while **first-yes pins sit on placed wrecking 54/600 (9.0%)** — a proportion ratio of **6.8×** [SS, E19 basis]. On the union/keyword basis the same shape holds: transitions 64/97 (66.0%) vs first-yes 70/600 (11.7%). Transitions-with-wrecking are concentrated in 2021–2026 (15,5,7,8,9,12 pins per year = 56 of the 59 crossings; 79 transitions occurred in those years), i.e. the recent transition wave is demolition-adjacent [SS].

**Honest limit inside the PASS.** The crossing counts are **pin-set membership**, not time order: a 97-event transition and a placed-wrecking permit counting on the same pin does not order them in time. So the table quantifies *co-location*, and the "demolition **precedes** renovation" half of the question is **OPEN**, not answered here. This is a join-definition fact, not a data defect.

## E3 PRECEDENCE-WITH-DISTANCE — VERDICT: **OPEN**

No gated table carries a signed demolition→renovation-transition lag. The E19 timing table carries distance to the nearest **any-permit** year (median 1 year; 61 of 83 distance-valued cells at 0–1) and nearest **owner-change** year — neither is wrecking→transition. Producing the lag here would be a per-pin join across reference inputs, i.e. new computation barred by the charge. **Named capture that would resolve it:** a pin-level precedence table joining each placed wrecking pin's `issue_year` to that pin10's `first-yes`/`change_year` (signed lag in years), then reporting median + GT1-style buckets (`≤0`, `1–3`, `4–7`, `>7`). Inputs already exist (`t13r-placed-wrecking-address-bridge.csv` + `e19-renovation-onsets.csv`); this seat is barred from computing it.

## E4 HONEST-NULL — VERDICT: **PASS** (each claim states its refutation)

- **Precinct concentration is partly exposure, not pure targeted destruction.** 44002 holds only 373/18,336 (2.0%) of ward-44 permits but 74/512 (14.5%) of placed wrecking; its within-precinct wrecking rate is 74/373 (19.8%) vs the ward 512/18,336 (2.8%). 44016 is 682/18,336 (3.7%) of permits and 75/512 (14.7%) of wrecking (rate 11.0%). But rates do **not** simply track counts: 44010 is 57/338 (16.9%) on a small permit base, while 44011 is 34/455 (7.5%). **Refutation, stated:** the precinct skew is *consistent with* concentration but is not separable from parcel-mix/permit-mix here; no significance test is performed, and a within-stratum rate test is not available on these tables. [SS].
- **The E19 contrast could be corridor co-location, not precedence.** Pins that get demolished are plausibly the same pins that get renovated (§E2 limit); 17 distinct pins appear in both the transition and first-yes sets (a set count the memo derives across the two gated E19 pin tables; C20). **Refutation, stated:** 59/97 vs 54/600 is consistent with a redevelopment corridor and is equally consistent with demolition and renovation sharing the same eligible parcels. It cannot distinguish the two without the signed-lag capture in §E3.
- **Not scattered decline.** Both null checks fail to restore uniformity: top-two 3.1× uniform, and the transition contrast 6.8×. If destruction were scattered, both would sit near uniform. They do not. [SS].

## Owner-cluster lens

Adjacent, not binding: the 38699 donor↔owner name census (E20) finds **25 of 150** distinct donors matching an owner-universe name (16.7%) and **4 of 150** matching a lobbyist-client name (2.7%), overlap 0. This is a *donor* population match, used only to show a demolition-owner→donor link is *findable*, not to size destruction ownership. No conclusion about owner-cluster destruction is drawn from it.

## What one more capture would buy

1. **Signed demolition→renovation lag** (§E3) — converts E2/E3 from co-location to precedence; the single highest-value capture, and the inputs are already gated.
2. **Demolition-permit ownership** (owner name per wrecking permit, or deed/grantee on the parcel at issue) — turns the owner-cluster lens from OPEN to measurable and tests whether a few actors drive the 512-basis concentration.
3. **Year-of-issue geography** (as-of situs per permit year) — retires the [SS] caveat and lets bridge placement be read as permit-time location.

## C3839 pattern instance (single case, not proof)

3839 N Clark — deed purchase 2016-06-01, demolition permit issued 2019-08-09, new construction issued 2020-01-27, donations 2022-09-28 → 2026-06-23 — is **one** buy-demolish-rebuild-then-give sequence. It is cited only as a *pattern instance* consistent with the ward-level contrast above. **Single-case limitation:** the corpus holds no second give-after-demolition example, so C3839 cannot establish a mechanism or a rate. (Source: `attribution/analysis/clark3839/dossier-clark3839.md`.)

## Bottom line for the decision

The 512-basis data **supports** reading ward-44 demolition as concentrated (precinct + time-band) and demolition-adjacent to the recent renovation-transition wave — **consistent with** a buy-demolish-redevelop cycle. It **cannot yet support**: (a) the precedence claim (co-location ≠ ordering), (b) any owner-cluster claim, (c) treating bridge placement as permit-time geography. The cheapest lift to decision-grade is the signed-lag join; the decisive lift is demolition ownership.

## Claim-trace appendix

Every numeric claim above, mapped to a pinned artifact and row key. Artifacts: **U** = `t13f-precinct-year-demolition-union.csv` (sha 33ec28…); **E** = `t13f-e19-contrast.csv` (sha 2bc2f3…). Row keys: U = `(precinct,year)`; E = `(year,metric)`.

| # | Claim | Artifact | Row key / derivation |
|---|---|---|---|
| C1 | 512 placed = 3 token + 509 bridge | U | sum `wrecking_placed_n`, `wrecking_token_n`, `wrecking_bridge_n` over precincts 44001–44021, all years |
| C2 | 653 all-wreck wrecking rows | U | sum `wrecking_permits_n`, rows `precinct=ALL-WARD44`, years 2006–2026 |
| C3 | 512 is 78.4% of 653 | arithmetic | 512/653 from C1, C2 |
| C4 | 18,336 permits corpus | U | sum `permits_n`, rows `ALL-WARD44`, years 2006–2026 |
| C5 | 44016 = 75/512; 44002 = 74/512 | U | sum `wrecking_placed_n` over years, `precinct=44016` / `44002` |
| C6 | 44019 58, 44010 57, 44009 45; top-5 309 (60.4%) | U | sum `wrecking_placed_n` per those precincts; 309/512 |
| C7 | uniform 2/21 = 9.5% (48.8); 149 = 3.1× | arithmetic | 2/21, 512·2/21, 149/512 ÷ (2/21) |
| C8 | 2006–2008 = 130 (25.4%); 2012–2015 = 148 (28.9%); 2021–2026 = 88 (17.2%) | U | sum `wrecking_placed_n` over those year ranges (real precincts) |
| C9 | median placed year 2014 | E | `metric=WRECKING-PLACED-N`, cumulative of column `n` by `year`; 256th–257th of 512 fall in 2014 |
| C10 | 59/97 vs 54/600 = 6.8× | E | sum over years of `TRANSITION-PINS-WITH-WRECKING-PLACED-N` = 59; `E19-TRANSITIONS-N` = 97; `FIRST-YES-PINS-WITH-WRECKING-PLACED-N` = 54; `RENOVATION-FIRST-YES-PINS-N` = 600 |
| C11 | union-basis 64/97 vs 70/600 | E | `TRANSITION-PINS-WITH-UNION-PLACED-N` = 64; `FIRST-YES-PINS-WITH-UNION-PLACED-N` = 70 |
| C12 | transitions-with-wrecking by year 2021–2026: 15,5,7,8,9,12 | E | `TRANSITION-PINS-WITH-WRECKING-PLACED-N` at years 2021–2026 |
| C13 | permit-distance median 1; 61/83 cells at 0–1 | `condition-transitions/e19-transition-event-timing.csv` | rows `record_type=CELL,event_type=PERMIT`, column `distance_years`,`n` |
| C14 | 509/650 bridge (78.3%); 28 ambiguous; 113 no-hit | `t13r-match-census-wrecking-tokenless.csv` | rows `match_status` = PLACED-ADDRESS-BRIDGE 509, AMBIGUOUS 28, ADDRESS-NO-BRIDGE-HIT 113 |
| C15 | keyword 17/21 placed (81.0%) | `t13r-match-census-keyword-slice.csv` | `match_status=PLACED-ADDRESS-BRIDGE` 17 |
| C16 | 44002 rate 74/373 (19.8%); 44016 75/682 (11.0%); 44010 57/338 (16.9%); 44011 34/455 (7.5%); ward 512/18,336 (2.8%) | U | `permits_n` and `wrecking_placed_n` sums per precinct |
| C17 | permit shares 373/18,336 (2.0%), 682/18,336 (3.7%) | U | `permits_n` per precinct ÷ C4 |
| C18 | E20 25/150, 4/150, 0, 121/150 | `owner-donor-bridge/e20-match-census.csv` | rows `axis=MATCH-CLASS`, cells OWNER-ONLY / LOBBYIST-CLIENT-ONLY / BOTH / NEITHER (denominator 150) |
| C19 | C3839 dates | `clark3839/dossier-clark3839.md` | §Timeline (deed 2016-06-01, demo 2019-08-09, new-constr 2020-01-27, donation range 2022-09-28–2026-06-23) |
| C20 | §E4 line 46: "17 pins appear in both the transition and first-yes sets" | attribution/analysis/condition-transitions/e19-transition-event-timing.csv (sha256 6a6bbc79ca6c0d089ac70000d501771e2a69d8bc9cb4c5820cf7dab6c209d040) + attribution/analysis/condition-transitions/e19-renovation-onsets.csv (sha256 2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126) | distinct pin10 where record_type=TRANSITION (95 pins) intersected with distinct pin10 where record_type=FIRST-YES-PIN (600 pins) = 17 |

Derived values not tabulated above (ratios, percentages, medians) are arithmetic on the cited cells only; no statistic outside these tables is introduced. C20 is a distinct-pin10 set intersection across the two E19 pin tables named therein; it is a set-cardinality count, not a rate or estimate.

## Completion marker

DONE-T13M
