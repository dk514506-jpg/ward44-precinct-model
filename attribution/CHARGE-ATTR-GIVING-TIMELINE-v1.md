---
charge_id: CHARGE-ATTR-GIVING-TIMELINE-v1
issued: 2026-11-26
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-26: understand donors' TIMELINE OF
  GIVING to test correlation between working with Lawson (a service event)
  and donating afterward. STAGED — NOT DISPATCHED; the principal's request
  for this analysis is the dispatch order.
addressee seat: one analysis seat, cmd GOAT lane, tencent/hy4-flash
status: STAGED → DISPATCHED under principal's 2026-11-26 order
stage: /home/greenknight/ward44-model/attribution/analysis/giving-timeline/

## PRIMARY OBJECTIVE
For every donor in the gated crosswalk, build the giving timeline relative
to their own service events and measure whether giving correlates with
service: before/after structure, latency, recurrence, and cohort contrasts.
COMPUTE-ONLY over gated artifacts — no capture, no network.

## FROZEN INPUTS (verify sha FIRST ACTION; mismatch = STOP)
- servicetogive-crosswalk.csv sha256 258d68282ffd770b (481 rows; service
  events with dates + row refs + donor keys)
- donor-universe.csv sha256 63acba3aad803e5c (856 donation rows, 17 periods)
- donations-mangan-certified.csv (8 certified rows, positive control)
- attribution/captures/isbe-d2-38699-contributors.csv (frozen 187-row table)
- attribution/captures/isbe-filing-index.csv (period boundaries)
> Re-derive all figures at disk; report differences; do not tune.

## ANALYSES (all measured, facts-only; correlation language limited to
'donation follows service' / 'donation precedes service' / ordering facts)
1. PER-DONOR TIMELINE TABLE: for each of the 49 exact-key donors: all
   service event dates (from crosswalk) + all donation dates/amounts
   (donor-universe), sorted; each donor labeled by the fixed vocabulary.
2. LATENCY DISTRIBUTION: for donors whose FIRST donation FOLLOWS their
   earliest service event: days from first service to first donation;
   histogram (30/90/365-day buckets) + median. Same for latest-service to
   each subsequent donation (repeat-giving latency).
3. BEFORE/AFTER STRUCTURE: donors who gave BEFORE any captured service
   event vs AFTER; donors whose giving STARTS within 12 months after their
   first service event; donors with pre-service giving who CONTINUED
   after service.
4. AMOUNT BEHAVIOR: first-donation vs later-donation amounts per donor
   (escalation/repeat/no-repeat classes); aggregate $ before vs after
   first service.
5. SERVICE-DENSITY COINCIDENCE: donations in the same calendar quarter as
   a service event (permit issued / license issued / matter filed) —
   count + donor list; coincidences are counted facts only.
6. COHORT CONTRAST: the 195 TWO-LEG donors vs the 174 individual +
   205 corporate donor-universe keys with NO service match — donation
   rate, median amount, recurrence rate. This is the within-corpus
   contrast that answers the principal's question without other-committee
   data.
7. MANGAN ANCHOR: reproduce the certified 8-row sequence in the timeline
   frame (service 2016→2024, giving 2022→2026, first gift 2 years +
   ~3 months after demolition permit issuance).

## ACCEPTANCE (falsifier each)
- [ ] Timeline table traces every date to donor-universe/crosswalk row
      refs. FALSIFIER: any date without provenance.
- [ ] Mangan control reproduces 8/8 in the timeline frame. FALSIFIER:
      control mismatch.
- [ ] Every aggregate (histograms, medians, rates) re-derivable by one
      independent pass quoted in the close. FALSIFIER: any unre-derivable
      figure.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Facts-only scan clean; correlation claims limited to ordering facts
      and cohort contrasts; no causal verbs.

## NON-GOALS
No capture; no other-committee data (ruled out of scope 2026-11-26); no
graph rebuild; no editorial memo. The 272 SURNAME-LEVEL-UNRESOLVED rows are
EXCLUDED from all aggregates (counted as excluded, never merged).

## PINS
Standing TOKEN-COST-PINS block applies verbatim (metering, read-ordering,
batching, write-first, tiering, cost accounting, continuation).
