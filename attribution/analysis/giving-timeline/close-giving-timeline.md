# SEAT GT1 CLOSE — GIVING-TIMELINE ANALYSIS

Status: COMPLETE (skeleton written first; sections appended; marker last)

## Charge and pin
- Charge: `attribution/CHARGE-ATTR-GIVING-TIMELINE-v1.md`, sha256 `a5f026fe4af5143adf02f84ec8a5057e945285b222056bd58ad8a5d4e5a03e06`; sha16 pin `a5f026fe4af5143a` verified by `sha256sum` as the FIRST ACTION, match.
- Scope: compute-only over gated artifacts; no fetch, no network, no other-committee data, no graph rebuild, no editorial memo.

## Lane and billing
- Lane/billing (verbatim from brief): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## Meter
- `T1 turns=31/80 proj=31` at close-authoring snapshot (assistant-turn count read from the persisted session ledger; 80 is the standing flash-tier seat cap; no different cap in the seat brief). No breach, no scope expansion; write-first held.

## Frozen-input verification
- `servicetogive-crosswalk.csv` sha256 `258d68282ffd770b2416ef55d182dd37c0106bf3f123ba7bde9f8048134f0282` (sha16 `258d68282ffd770b`; 481 rows), match.
- `donor-universe.csv` sha256 `63acba3aad803e5cba1e10ed49bf860d81a84e907b5bb8105747ae78c0c8c565` (sha16 `63acba3aad803e5c`; 856 rows), match.
- Other gated inputs read only: `donations-mangan-certified.csv` (8 rows), `isbe-d2-38699-contributors.csv` (187 rows), `isbe-filing-index.csv` (365 physical lines; 17 committee-38699 D-2 periods, 147 committee-38699 rows in total), `permits-3839-n-clark.csv` (6 rows), gated 3839 timeline artifact (2016 rows cited).
- Indices, manifests and the charge were read before the frozen CSVs; the large name register was never loaded.

## Definitions and exclusion
- EXCLUDED from every aggregate: all 272 `SURNAME-LEVEL-UNRESOLVED` crosswalk rows. They are counted as excluded and never merged into any donor key. The 14 `ONE-LEAD-ONLY` rows carry a service ref and no donation leg; they are counted in census only and appear in no donation aggregate.
- Retained: 195 `EXACT-NORMALIZED` rows / 49 distinct donor keys. Service events are deduplicated by donor key plus `service_row_ref`; donation events by donor key plus `file:line`. Crosswalk donation refs resolve to donor-universe rows with 0 misses.
- Donor label uses the fixed vocabulary against the donor's earliest service date: all donations later = `DONATION-FOLLOWS-SERVICE`; all earlier = `DONATION-PRECEDES-SERVICE`; mixed or same-day = `INDETERMINATE`; no dated pair = `NO-DATE-ORDERING-POSSIBLE`. Row-level labels are carried separately and are not merged away when they differ from the donor-level label.
- Latency buckets are `1-30`, `31-90`, `91-365`, `>365` days. First-gift latency runs from earliest service to first donation. Repeat latency runs from latest service to each donation that is both after the latest service and after the donor's first donation; an all-post-latest-service series is also reported.
- Same-quarter coincidence means a donation and a permit-issued, license-issued or matter-filed service event in the same calendar quarter. Coincidences are counted facts only.
- Amount classes: `NO-REPEAT` (one donation), `REPEAT-ESCALATION` (a later amount above the first), `REPEAT-NO-ESCALATION` (all later amounts at or below the first). Cohort contrast is keyed on 49 exact-service donors versus donor-universe keys with no exact service match; unresolved surname rows are not treated as matches.

## Outputs
All paths relative to `attribution/analysis/giving-timeline/`:
- `gt1-timeline-events.csv` (318 rows), `gt1-donor-labels.csv` (49)
- `gt1-latency-summary.csv` (15), `gt1-latency-observations.csv` (124)
- `gt1-before-after.csv` (15)
- `gt1-amount-classes.csv` (49), `gt1-amount-aggregates.csv` (8)
- `gt1-same-quarter-pairs.csv` (15), `gt1-same-quarter-donors.csv` (6)
- `gt1-cohort-contrast.csv` (4)
- `gt1-mangan-anchor-events.csv` (17), `gt1-mangan-anchor-checks.csv` (14)
- `gt1-independent-pass.csv` (23), `gt1-run-checks.csv` (12), `gt1-output-sha256.csv` (14)
- `build_giving_timeline.py` (724 lines, sha256 `6006bb540f18de848f1749f0d4e602b957d99a23db564155bca1290cf60d4306`)
- 16 `GT1-*` rows appended to `attribution/analysis/wave-manifest.csv`; one GT1 row appended to `ledger.md`.

## Analyses 1-7 results
1. TIMELINE: 318 event rows across 49 donors, each with a source ref (0 missing); 195 two-leg rows behind them. Row-level labels are 110 donation-follows-service, 74 donation-precedes-service, 11 indeterminate; donor-level labels are 25 follows, 20 precedes, 4 indeterminate. Divergent row labels within a donor are preserved in `gt1-donor-labels.csv`, not averaged away.
2. LATENCY: 25 donors have a first donation after their first service event; median 3565 days (min 8, max 6963), buckets 1 / 1 / 2 / 21 over `1-30` / `31-90` / `91-365` / `>365`. Repeat-giving series: 42 donations across 14 donors from latest service, median 3531 days (min 76, max 6871), buckets 0 / 1 / 3 / 38. All donations after latest service: 57 across 20 donors, median 3180 days, buckets 0 / 1 / 5 / 51.
3. BEFORE/AFTER: 24 of 49 donors have at least one donation before their earliest service date; 25 have all donations after it; 20 all before it; 4 are mixed/same-day. 4 donors start giving within 12 months after first service. 4 donors with pre-service giving also have a later donation after earliest service, and 4 have a later donation after latest service. Donation rows relative to first service: 49 before ($50,250.00), 75 after ($64,400.00), 0 same-day.
4. AMOUNTS: 22 donors `NO-REPEAT`, 14 `REPEAT-ESCALATION`, 13 `REPEAT-NO-ESCALATION`. Median first amount among 27 repeat donors is $1,000.00; median of 75 later amounts is $1,000.00.
5. SAME QUARTER: 15 donation/service pairs across 6 donors, with both row refs on every pair — 3505 CLARK INC 5, GUTHRIES TAVERN 3, PRIMOS LLC 4, KASS MANAGEMENT 1, SUPERA ASSET MANAGEMENT 1, ZRD LLC 1. Service classes on exact rows: permit-issued 116, license-issued 74, matter-filed 4.
6. COHORT CONTRAST: exact-key donors — 49 keys, 124 donation rows, median donation row $1,000.00, median donor total $1,500.00, recurrence 27/49 = 0.551020, total $114,650.00. No-exact-service-match donors — 421 keys, 732 donation rows, median donation row $500.00, median donor total $700.00, recurrence 158/421 = 0.375297, total $593,416.67; split 250 individual / 171 corporate. The charge premise of 174 individual + 205 corporate no-match keys differs from disk (250 + 171); reported as a premise difference, not tuned. The `keys_with_donation_rate` field is 49/49 and 421/421 by construction of the donor universe, not a measured rate difference.
7. MANGAN ANCHOR: 8 of 8 certified rows reproduced in the timeline frame ($4,500.00 total; giving 2022-09-28 through 2026-06-23). Service side: two 2016 property-chain entries (2016-06-01, 2016-06-10), six permit issue dates from 2019-08-09 through 2024-10-18, and one committee-filing row with filing-index ref `isbe-filing-index.csv:365`. 17 D-2 periods verified; all 8 certified dates fall inside a committee-38699 period; the contributors table carries 1 Mangan row at line 54. First gift is 1146 days (3y1m19d) after demolition permit issue 2019-08-09: the charge's 2-years-plus-about-3-months wording is a premise difference, reported and not tuned.

## Acceptance and determinism
- Provenance: 318/318 timeline events carry a source ref; crosswalk donation refs resolve 0 misses against `donor-universe.csv`. Falsifier not met.
- Control: 8/8 Mangan rows reproduced in both the primary pass and the independent pass, $4,500.00. Falsifier not met.
- Independent re-derivation: a separate in-memory sqlite pass recomputes 23 metrics (counts, row classes, sums, latency sets, quarter pairs, control) — 23/23 match; rows are in `gt1-independent-pass.csv`. Falsifier not met.
- Determinism: two consecutive full builds produced byte-identical output shas (14 manifest rows, 0 drift); hash table in `gt1-output-sha256.csv`. Falsifier not met.
- Facts-only scan: 0 hits across the 14 CSV outputs and this close file; only ordering facts and cohort contrasts are claimed, with no causal verbs. Falsifier not met.

## PINS reconciliation
1. METERING — `T1 turns=31/80 proj=31`; no silent breach, no write-first cutoff, no scope expansion.
2. READ-ORDERING — charge, DATA-MAP, wave-manifest and standing pins read first; frozen CSVs accessed by index refs; the large name register never loaded.
3. BATCHING — hash, census, control and ledger passes were bundled into batched shell calls.
4. WRITE-FIRST — this close skeleton was on disk before any output was written; sections were appended and this marker is appended last.
5. TIERING — cmd/GOAT lane per brief; no advisory pass, no router.
6. COST ACCOUNTING — session persisted; measured `usage.costUsd` recorded below; no estimate.
7. CONTINUATION OVER RE-DISPATCH — no cap death occurred; no re-dispatch or re-submission.

## Cost accounting
- Measured from `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/5bf782e2-e28d-4296-9b41-e28cdd415422.jsonl` (session `5bf782e2-e28d-4296-9b41-e28cdd415422`): `usage.costUsd` 31 records, sum $0.024155222, last $0.001050283 (snapshot at close-authoring time). Measured, not estimated.

## Completion marker
DONE-GT1
