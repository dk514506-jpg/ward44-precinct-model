---
charge_id: CHARGE-ATTR-T13L-LAG-v1
issued: 2026-11-26
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-26 approval of all three named
  T13M follow-up captures ("All three are approved"). This is charge 1 of
  3: the signed demolition→renovation lag. STAGED — NOT DISPATCHED;
  dispatch awaits explicit principal order.
addressee seat: one analysis seat (single station; all inputs gated)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/

## PRIMARY OBJECTIVE
Convert MEMO-T13M's OPEN precedence question into a measured signed
distribution: for every pin that appears in both the placed-wrecking set
and the E19 renovation sets, compute the signed lag (renovation event
year − wrecking permit issue year) and report median + GT1-style
buckets. This resolves memo §E2/E3's co-location-vs-precedence limit.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv
   sha256 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a
   (509 bridge-placed wrecking rows: permit id, pin10, issue year)
2. attribution/analysis/condition-transitions/e19-renovation-onsets.csv
   sha256 2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126
   (600 FIRST-YES-PIN rows with first-yes year)
3. attribution/analysis/condition-transitions/e19-transition-event-timing.csv
   sha256 6a6bbc79ca6c0d089ac70000d501771e2a69d8bc9cb4c5820cf7dab6c209d040
   (97 TRANSITION rows with change_year)
4. attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv
   sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329
   (issue-year source for token-placed wrecking rows; 18,336 rows)

## ANALYSIS (pre-registration)
- analysis/t13l-lag/:
  1. t13l-pin-join.csv: one row per distinct placed-wrecking pin10
     (token-placed 3 + bridge-placed 509) that intersects the first-yes
     set, the transition set, or both — columns: pin10, wrecking basis
     label, wrecking issue_year (earliest wrecking permit year on the
     pin; all wrecking permits on the pin listed), first_yes_year,
     transition_change_year, lag_first_yes (first_yes_year −
     earliest_wrecking_year), lag_transition (change_year −
     earliest_wrecking_year), multi-wrecking-pin flag.
  2. t13l-lag-distribution.csv: signed-lag distribution for (a) lag vs
     first-yes and (b) lag vs transition, each as median, min, max, and
     the pre-registered buckets ≤0 / 1–3 / 4–7 / >7 years, with counts
     and shares (denominators stated).
  3. t13l-precedence-census.csv: the precedence readout — how many
     intersecting pins have lag > 0 (wrecking before renovation), lag
     ≤ 0 (renovation at or before wrecking), per set; this is the
     number that upgrades or refutes memo §E2's OPEN.
  4. t13l-delta-note.md: what changes in MEMO-T13M if §E2/E3 verdicts
     were re-run on these numbers — a proposal only; the memo itself is
     NOT edited (amendment is a separate principal-gated step).
- SIGNS AND CONVENTIONS declared before computation: lag > 0 means
  wrecking precedes the renovation event; year-only resolution (no
  month/day); earliest wrecking year per pin when a pin carries several;
  both E19 event types reported separately, never averaged.
- Pins in the placed-wrecking set with no E19 intersection are counted
  (the non-intersecting denominator), never dropped.

## ACCEPTANCE (falsifier each)
- [ ] Independent pass reproduces every table with 0 mismatches.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Pin-join row set reconciles: intersecting pins + non-intersecting
      placed pins = 512 distinct placed pins (or the declared distinct
      count, with the multi-permit census shown). FALSIFIER: any gap.
- [ ] Every lag value traces to an explicit (wrecking_year,
      event_year) pair on its own row. FALSIFIER: an unexplained lag.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 70. No new capture; no memo edit; no inference language beyond
count/lag facts.

## DEFECT LEDGER
1. YEAR-ONLY resolution: lags near 0 are year-grain; a lag of 0 does
   not mean same-day, and the tables must not be read at finer grain.
2. Multi-wrecking-pin convention (earliest wrecking year) is declared,
   not discovered; a later-wrecking variant is reported as a sensitivity
   column, never swapped silently.
3. Bridge-derived pins inherit the situs-snapshot caveat until T13G
   retires it; the lag tables carry the [SS] tag on bridge rows.
