# P1 close — construction/renovation value series (ward 44 axis)

## Gate (first action)

- Charge: `attribution/CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1.md`,
  sha256 `a70c5252dab0ce4e4d1f6aeadf8415f6b2e9b2be100f3972b8946f004e7fc9ad`;
  sha16 pin `a70c5252dab0ce4e` verified FIRST ACTION — MATCH.
- All 6 frozen/parent files sha256-verified BEFORE any computation: 6/6
  MATCH. Re-measured at close: 6/6 MATCH, 0 drift — e5
  `554c8289…a66e`, n2 axis `bd462753…8a79`, t13-year-contrast
  `0b290108…aa16`, t13-precinct-year-demolition `22a1be46…d8c92`,
  chunk-log `69857ced…99a49`, charge `a70c5252…fc9ad`. The t13 band-year
  shas are recorded here at first read and are unchanged at close.
- `t13-precinct-universe.csv` carries no year column; retained only as a
  precinct roster, never used as a band-year source.
- Chunk-log (NO-FETCH seat, log not touched):
  `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv` sha256
  `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49`
  at gate AND at close — 0 change; equals the gate pin recorded on the
  N2/R1/V1/V2 analysis-seat charges.
- Parents byte-unchanged: no parent file was written by this seat.

## Lane / billing (verbatim, as directed)

This seat runs on the opencode lane via OpenRouter, model
openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi.

Session persisted; costUsd measured from the opencode DB. Charge pins:
Cap 60, flash tier. Write-first rule declaration written first; marker
last, in this close only.

### Metering

- `T1 turns=35/60 proj=~40` (close checkpoint, under cap; no projection
  breach, no silent overrun).
- `usage.costUsd` = `0.009348085499999999` (measured, close-authoring
  snapshot, opencode DB `session.cost`, session
  `ses_ddd1058daffemQmzg6xujNhmE7`, title `SEAT-P1-or`; tokens in 103,298 /
  out 15,392 / reasoning 10,779 / cache_read 1,370,420 / cache_write 0;
  DB model field `tencent/hy4-flash`, provider `openrouter`). Estimated
  cost is not asserted by this seat.

## Method executed (pre-registered, never re-tuned)

- `p1-rule-declaration.md` written FIRST; mapping table, join rule, year
  rule and cost rule declared there before any counted deliverable; applied
  as written. Byte-stable after write (`9756d3ff…470d67e` at first write
  and at close).
- Census: exact-string match on `permit_type`; the en-dash EXPRESS string
  `PERMIT – EXPRESS PERMIT PROGRAM` is matched verbatim (U+2013), never
  normalized. EXPRESS/EASY → OTHER-CHANNEL, never reclassified from
  `work_description`. Each of the 9 values maps to exactly one class;
  UNMAPPED retained and counted (0 on this corpus).
- Year = `year(issue_date)`; 0 blank issue_dates; 2006=307 … 2026=619.
- Corridor: pin10 = `digits(pin)[:10]` → n2 axis class. A permit is counted
  once. blank/single off-axis → UNASSIGNED-NO-PIN (10,603); multi all-on-axis
  same-class → that class (119); other multi → UNASSIGNED-MULTI (53).
  `street` is a declared secondary column only, never a grouping key.
- Cost: `Decimal` arithmetic; blank stays blank; present literal zero is
  present-but-zero; `cost_present_n` is the mean denominator in every cell.
- Demolition-band figures are counts only from the two year-dimensioned t13
  artifacts; no other demolition source read.
- NO-FETCH LAW held: zero web fetch/search/curl/HTTP/browser tool events;
  every input read from disk.

## Deliverables (under attribution/analysis/p1-construction-series/)

| file | data rows / lines | sha256 | run-1 = run-2 = run-3 |
|---|---:|---|---|
| `p1-rule-declaration.md` | 85 lines | `9756d3ff077dd7d2b648ceef97f69619cd5fa450f1bbfc0cd7a3386bc470d67e` | — (written first, byte-stable) |
| `p1-permit-class-census.csv` | 15 rows | `379ec5cb485a41d6c87c3c68b0cb06d9c566a78c597c2d142ea868e2859f8f88` | BYTE-IDENTICAL |
| `p1-value-series.csv` | 356 rows | `e0079b771e9182a200aca99f789d69cbc6a96a27536f2268a8d2ff159f38c789` | BYTE-IDENTICAL |
| `p1-summary.md` | 149 lines | `044d8b6e0c13f1c3aae7530613449c3ff22b3b355e3d0bd45aef92cfde3ca71a` | BYTE-IDENTICAL |
| `build_p1_construction_series.py` | 314 lines | `1b1b9bd71bf67ec49b72885e9129c714da0ead355bafeef5aac7495b9d12d10b` | — |
| `verify_p1_construction_series.py` | 246 lines | `193a68d2ddbae4f31ef0caf8c7a2869a480ffef446a7ea4389caf318814869ba` | — |
| `close-P1-construction-series.md` | — | measured after write | — |

Seven `P1-*` rows appended to `attribution/analysis/wave-manifest.csv`; one
`P1` row appended to `ledger.md`.

## ACCEPTANCE / censuses (falsifier results)

- [PASS] Conservation census: 18,336 e5 rows land in exactly one
  (year × corridor × permit_class) cell; 356 cells, 356 unique keys, no
  duplicate, no missing row; `permit_n` sum = 18,336. Per-year sums equal
  the e5 per-year counts for all 21 years (2006=307 … 2026=619); no
  bucket-sum gap. UNASSIGNED-NO-PIN 10,603 + axis 7,680 + UNASSIGNED-MULTI
  53 = 18,336.
- [PASS] Census conservation: 9 VALUE rows sum to 18,336; class totals
  NEW-CONSTRUCTION 975 / ALTERATION 3,786 / DEMOLITION-ADJACENT 653 /
  OTHER-WORK 3,071 / OTHER-CHANNEL 9,851 / UNMAPPED 0 = 18,336.
- [PASS] Cost discipline: `cost_present_n + cost_blank_n = permit_n` in
  every cell; totals present 17,584 / blank 752 / present-zero 453; all
  cost sums and means re-derived exactly with `Decimal`; mean blank iff
  `cost_present_n = 0`; no imputation; every mean states its denominator.
- [PASS] Determinism: three consecutive full builds produced byte-identical
  shas for all three data/out summary outputs + the write-first declaration
  (0 drift). Independent `verify_p1_construction_series.py` (stdlib, no
  build import): INDEPENDENT-PASS 52/52 checks, 0 failures — 6 parent shas
  + charge + chunk-log, write-first byte-stability, census counts/classes/
  totals, en-dash exact string, axis size, independent corridor re-derivation,
  series key uniqueness/equality/sortedness, per-cell count and cost fields,
  year conservation and charge anchors, corridor/class domains, UNASSIGNED
  totals, street-secondary discipline, cost denominators, summary caveat
  inheritance, band years, OPEN names, no network tokens, parent re-measure.
- [PASS] Zero network fetches; chunk-log sha unchanged gate→close; no
  fetch/search tool event in the persisted session.

## Cross-tab (two year-dimensioned t13 artifacts only)

- `t13-year-contrast.csv` band years 2006–2026: 21 rows carried as counts
  (`wrecking_permits_n`, `description_demolition_permits_n`,
  `e19_transitions_n`); no causal or ratio claim.
- `t13-precinct-year-demolition.csv`: precinct × year demolition shares,
  counted only as corroborating year-dimensioned source; no join beyond the
  axis.

## Walls held

- NO-FETCH absolute: zero web fetch/search/curl/HTTP/browser tool events;
  no network-host string in any P1 output; chunk-log re-measured at close
  equals the gate pin (0 change).
- Parent artifacts byte-unchanged: charge + 4 frozen inputs + chunk-log
  re-measured at close (6/6 MATCH); no parent file was written.
- R-B3 facts only: every figure is a count/sum/mean/basis, never an identity,
  owner, intent, use-improvement or market judgment; no causal language.
- Permit-class discipline: EXPRESS/EASY remain OTHER-CHANNEL on every row;
  en-dash exact-string; unmapped carried, never forced; mapping never re-tuned.
- Year-of-address caveat inherited in every corridor-year statement: class
  is the 2026-situs class, not the year-of-permit address class.
- OPEN named, never narrated: declared values self-reported (no cost-truth);
  pipelining effects named not modeled; blank/zero cost and multi-PIN lists
  enumerated as failure classes; partial-on-axis multi-PIN lists resolve to
  UNASSIGNED-MULTI; off-axis/blank PIN to UNASSIGNED-NO-PIN; permit_status
  not an inclusion basis; no cross-corpus join beyond the axis.

_Marker: close-P1-construction-series.md written last; reply DONE-P1._
