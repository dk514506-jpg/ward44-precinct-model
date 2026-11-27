# Close — T13-L signed-lag leg (demolition→renovation lag)

status: COMPLETE
seat: T13-L (single analysis station; all inputs gated)
charge: attribution/CHARGE-ATTR-T13L-LAG-v1.md
charge_sha256: bdd94b8bed3b8a14db3a8cc2532b99e1d3a30697cdb184d7550b877df24b774c
charge_sha16_pin: bdd94b8bed3b8a14 (MATCH — verified first action)
lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

Parent artifacts (T13B / T13R / T13F / MEMO-T13M) are byte-unchanged and
authoritative. This seat is an analysis addendum only; the memo is NOT edited.

Path note: the brief cited `attribution/attribution/CHARGE-ATTR-T13L-LAG-v1.md`;
the charge is at `attribution/CHARGE-ATTR-T13L-LAG-v1.md` and its sha256 matches
the pin exactly, so the doubled path segment is a brief typo, not a gate failure.

## Gate verification
- Charge sha256 `bdd94b8bed3b8a14db3a8cc2532b99e1d3a30697cdb184d7550b877df24b774c`;
  sha16 `bdd94b8bed3b8a14` MATCH (first action).
- Frozen input 1 `attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv`
  sha256 `32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a` MATCH (509 data rows).
- Frozen input 2 `attribution/analysis/condition-transitions/e19-renovation-onsets.csv`
  sha256 `2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126` MATCH (600 FIRST-YES-PIN + 30 ONSET-YEAR rows).
- Frozen input 3 `attribution/analysis/condition-transitions/e19-transition-event-timing.csv`
  sha256 `6a6bbc79ca6c0d089ac70000d501771e2a69d8bc9cb4c5820cf7dab6c209d040` MATCH (97 TRANSITION + 38 CELL rows).
- Frozen input 4 `attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv`
  sha256 `def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329` MATCH (18,336 data rows; issue-year source for the 3 token-placed wrecking rows).
- Reference `tables/w44_parcels_stage8.csv` sha256 `24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3` (5,230 rows, 5,137 distinct pin10) — used only to resolve token-placed wrecking rows (T13B logic).
- Parent artifacts: `git status --porcelain` over t13-demolition, t13r-pin-placement,
  t13f-fold, condition-transitions, memos → empty (byte-unchanged).

## Declared conventions (BEFORE computation)
- SIGN: lag = renovation event year − earliest wrecking permit issue year.
  lag > 0 ⇒ wrecking precedes the renovation event; lag ≤ 0 ⇒ event at or before wrecking.
- GRAIN: year-only; no month/day. A lag of 0 is not same-day.
- WRECKING SET: 3 token-placed wrecking permits (T13B rule: valid 10-digit pin_list
  token resolving to a single stage-8 precinct) + 509 bridge-placed wrecking permits
  (input 1) = 512 permits over 469 distinct pin10.
- EARLIEST WRECKING YEAR is primary per pin; latest wrecking year is a declared
  sensitivity column, never swapped silently (defect ledger 2).
- MULTI-TRANSITION PIN: 2 pins carry two TRANSITION rows (1429202004, 1429204037).
  Earliest change_year is primary lag_transition; all change_years are listed; the
  latest change_year is a declared sensitivity column.
- EVENT TYPES: FIRST-YES and TRANSITION are reported separately, never averaged.
- DENOMINATORS: non-intersecting placed pins are counted, never dropped.
- MEDIAN: order statistic; even n ⇒ arithmetic mean of the two central values.
- BUCKETS: ≤0 / 1–3 / 4–7 / >7 years; shares over the set's non-null lag count.
- [SS]: bridge-derived rows carry the situs-snapshot caveat until T13G retires it.

## Table 1 — pin join (`t13l-pin-join.csv`, 97 data rows)
One row per distinct placed-wrecking pin10 intersecting FIRST-YES, TRANSITION, or both.
Columns carry both event and wrecking years, so every lag traces to its own pair;
`lag_*_latest_wrecking` and `lag_transition_latest_transition` are the declared
sensitivity columns; `situs_snapshot` tags bridge rows [SS]; `multi_wrecking_pin`
flags pins with >1 wrecking permit.

- Intersections: FIRST-YES 54 pins; TRANSITION 58 pins; both 15; either 97.
- Non-intersecting placed pins: 372 (denominator, not dropped).
- Basis labels: BRIDGE on bridge-derived pins ([SS]); TOKEN on token-only pins
  (1420109030, 1420116004, 1420311011). 1 of the 3 token pins intersects E19
  (1420116004, FIRST-YES 2012, lag −14).
- Multi-wrecking: 40 of 469 placed pins carry >1 wrecking permit (max 4).
- Multi-transition placed pin: 1429204037 (change years 2002;2006 → primary lag −24,
  latest-transition lag −20).

## Table 2 — signed-lag distribution (`t13l-lag-distribution.csv`, 5 rows)
| set | n | median | min | max | ≤0 | 1–3 | 4–7 | >7 |
|---|---|---|---|---|---|---|---|---|
| FIRST-YES primary | 54 | -14.5 | -27 | 17 | 51 (0.944444) | 0 | 0 | 3 (0.055556) |
| TRANSITION primary | 58 | 1 | -24 | 19 | 2 (0.034483) | 46 (0.793103) | 7 (0.120690) | 3 (0.051724) |
| SENS FIRST-YES latest-wrecking | 54 | -14.5 | -27 | 17 | 51 | 0 | 0 | 3 |
| SENS TRANSITION latest-wrecking | 58 | 1 | -24 | 15 | 2 | 47 | 7 | 2 |
| SENS TRANSITION latest-transition | 58 | 1 | -20 | 19 | 2 | 46 | 7 | 3 |
Denominators are stated per row (54 FIRST-YES pins, 58 TRANSITION pins).

## Table 3 — precedence census (`t13l-precedence-census.csv`, 7 rows)
| set | denominator pins | lag > 0 (wrecking first) | lag ≤ 0 (event at/before wrecking) | lag = 0 |
|---|---|---|---|---|
| FIRST-YES | 54 | 3 (0.055556) | 51 (0.944444) | 0 |
| TRANSITION | 58 | 56 (0.965517) | 2 (0.034483) | 0 |
Reconciliation block: NON-INTERSECTING-PLACED-PINS 372; PLACED-PINS-DISTINCT 469;
PLACED-WRECKING-PERMITS 512; MULTI-WRECKING-PINS 40 (max 4 permits/pin).

## Table 4 — delta note (`t13l-delta-note.md`, 69 lines)
Proposal only: what §E2/E3 would inherit if re-run (signed distribution for E3;
per-set lag>0 / ≤0 counts for E2; 59 pin-year events vs 58 distinct pins reconciled).
Memo byte-unchanged; amendment is a separate principal-gated step.

## Acceptance (falsifier each)
- [x] Independent pass reproduces every table with 0 mismatches.
  `verify_t13l_independent.py` re-derives from raw inputs via a separate code path:
  97 rows verified, mismatch count 0. FALSIFIER (mismatch): not triggered.
- [x] Determinism byte-identical re-runs: two full builds → `diff` of the three CSV
  sha lists empty (0 drift). FALSIFIER (sha drift): 0.
- [x] Pin-join row set reconciles: intersecting 97 + non-intersecting 372 = 469
  distinct placed pins (= declared distinct count; the charge's "512" is the permit
  count, 512 = 3 token + 509 bridge over 469 pins, multi-permit census 40, max 4).
  FALSIFIER (any gap): no gap.
- [x] Every lag traces to an explicit (wrecking_year, event_year) pair on its own row;
  the independent pass re-subtracted all 112 populated lag cells → 0 trace fails.
  FALSIFIER (unexplained lag): not triggered.

## Determinism
Two runs of `build_t13l_lag.py` from pinned inputs, sorted sha256 lists diff empty.

| output | sha256 | data rows |
|---|---|---|
| `t13l-pin-join.csv` | ce05f7ad7654cf5048a7e5013a50909057910dc32124ad024e6fdf503ad584ae | 97 |
| `t13l-lag-distribution.csv` | 94e51c1c9531e2194d6945871448e89dbbb0fa5f1f0ddfc0c38a276beaa8176c | 5 |
| `t13l-precedence-census.csv` | 86b58adc370b15418410890068b75b185d27d9504c579ea99bfdf3780b93d76c | 7 |
| `t13l-delta-note.md` | 9c068505f499f2a06903e4c7e18df97162d6312e3e7d4f50259f784477e8372b | 69 lines |
| `build_t13l_lag.py` | 7b1d474f405a52e56d4831ddcf2fddb6e580ad32a13aa980342ba585b96dbc97 | 267 lines |
| `verify_t13l_independent.py` | bb7a903b3893c619fef2c88f7521f59e2721966f451e299ad9164e31ebfba16b | 186 lines |

## PINS reconciliation (cap 70)
- Metering: T1 turns=8/70 proj=24 (post-gate verification + skeleton); T1 turns=16/70
  proj=26 (build + independent pass); T1 turns=24/70 proj=28 (determinism + close).
  Peak projection 28 < 70; no forced write-first cutoff, no silent breach.
- Read-ordering: charge, T13R charge, T13R build/close, T13F E19 contrast, and
  wave-manifest read before raw corpora; `register.csv` never touched; no idle re-reads
  (the four frozen inputs are streamed only by the build — twice, because determinism
  requires two full runs — and by the independent verifier).
- Batching: gate shas + input headers in one call; probe + manifest/ledger reads in one
  call; metadata (charge sha, output shas, parent status) and session-cost lookups
  batched; build + inspection in one call; determinism + spot checks in one call.
- Write-first: close skeleton written before any corpus computation; sections appended
  as completed; completion marker last.
- Tiering/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan.
  Not Nous, not OpenRouter, not Xiaomi.
- Cost accounting: session persisted (no `--no-session`); session ledger
  `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/0fa14ca5-91ec-4b98-8c79-e15ea2b8d60b.jsonl`:
  23 `usage.costUsd` records, sum `0.029285256` USD, last record `0.001193424` USD
  (measured at close-authoring time). No estimated cost.
- Continuation: not needed; no cap death.

## Completion
ANALYSIS-CLEAN — DONE-T13L
