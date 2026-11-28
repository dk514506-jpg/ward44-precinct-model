# V2 close — vacant-lot / parking-lot inventory (ward 44 axis)

## Gate (first action)

- Charge: `attribution/CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1.md`, sha256
  `ab8037a87086f966ce32e5993b29eae5142e141d287eca60752d5c14cb3180cb`;
  sha16 pin `ab8037a87086f966` verified FIRST ACTION — MATCH.
- All 8 frozen-input files sha256-verified BEFORE any computation: 8/8 MATCH,
  0 mismatches. Re-measured at close: 8/8 MATCH, 0 drift (N4 geojson
  `2cbdd23d…` + taxpin `f4dc9147…`; B1 by-pin `8ab05abe…` + geojson
  `26d77ebf…`; n2 axis `bd462753…`; e13 `84c6c79b…`; deeds wave1
  `b6cfe347…`; t13 year-contrast `0b290108…`).
- DEPENDENCY GUARDS satisfied: N4 parcel-geometry layer GATED (close-N4
  present; its two outputs pinned above; N4 area_m2 / EPSG:6454 declared
  there); B1 building-footprint layer GATED (close-B1 present; its two
  outputs pinned above; "N4 dependency GATED" recorded there). Both gated
  before this seat — no partial run.
- Chunk-log (NO-FETCH seat, no ledger touched):
  `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv` sha256
  `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49`
  at gate AND at close — 0 change.

## Lane / billing (verbatim, as directed)

This seat runs on the opencode lane via OpenRouter, model
openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi
local CLI.

Session persisted; costUsd measured from the opencode DB. Charge pins:
Cap 60, flash tier. Write-first rule declaration written first; completion
marker written last, in this close only.

### Metering

- `T1 turns=17/60 proj=~30` (gate checkpoint, under cap).
- `T1 turns=35/60 proj=~41` (close checkpoint, under cap; no projection
  breach, no silent overrun).
- `usage.costUsd` = `0.010048574000000003` (measured, close-authoring
  snapshot, opencode DB `session.cost`, session
  `ses_ddf386ee2ffe5H0QahlGS50lRs`; tokens in 82,329 / out 15,576 /
  reasoning 16,583 / cache_read 1,765,813 / cache_write 0; DB model field
  `tencent/hy4-flash`, provider `openrouter`, brief lane line verbatim).
  Estimated cost is not asserted by this seat.

## Method executed (pre-registered, never re-tuned)

- `v2-rule-declaration.md` written first; threshold `PARKING_RATIO_THRESHOLD
  = 0.05` and both EMPTY anchors declared there before any counted
  deliverable; applied as written. Write-first file byte-stable after write
  (`4d4b0bdb…97d` at first write and at close).
- Universe = 5,133 axis PIN10 (n2 axis, caveat line skipped); every axis PIN
  accounted once. B1 and N4 join to axis PIN10 with 0 axis pins unmatched.
- Ratio = B1 `footprint_area_m2_sum` / N4 sum of `area_m2` per pin10 (49
  multi-part pins summed, never split), EPSG:6454 ground coverage, not
  GFA/parcel; ft²/m² never mixed.
- VACANT anchor EMPTY (`no-vacant-class-source`): no PA5-S5-A2 source
  reachable at disk; e13 measured 21 distinct classes, all 202–297
  residential, no 1xx vacant-land class. Footprint-absence universe reported
  as PROXY cohort only, never labeled VACANT.
- PARKING anchor EMPTY (`no-parking-class-source`): e13 class census has no
  parking-indicative class; e14 "parking fields" rung RETIRED (not frozen;
  measured `parking` nonblank 0/1,553, `parkingsf` 5/1,553). Below-threshold
  cohort counted, ratio-only, never labeled.
- e13 class-year rule: latest numeric year per pin14 (card breaks ties),
  pin14→pin10 = first 10 digits, smallest pin14 across units; blank kept
  blank. Precinct rule: N4 `ward_precinct` of max-area feature per pin10,
  ties to lexicographically smallest; 2 straddlers declared.
- Demolition cross-tab over frozen inputs 5–6 only; no other demolition
  source read.
- NO-FETCH LAW held: zero network requests; every input read from disk.

## Deliverables (under attribution/analysis/v2-vacant-land/)

| file | data rows / lines | sha256 | run-1 = run-2 = run-3 |
|---|---:|---|---|
| `v2-rule-declaration.md` | 134 lines | `4d4b0bdb5aeb7b4c51df0a03e051340323c359401d097235d782f7e4554ef97d` | — (written first, byte-stable) |
| `v2-class-census.csv` | 21 rows | `2cbe63f1250babb6885b356d0d7443e449e0bbb36f53a3938d12f31a656943ce` | BYTE-IDENTICAL |
| `v2-vacant-parcels.csv` | 5,133 rows | `d475946d8961ec130ea109750bbefac643c85e37392d5b947d66c59238e1afa3` | BYTE-IDENTICAL |
| `v2-parking-parcels.csv` | 5,133 rows | `26d50ec82e2900b6760f00a1495a74f6f3917363f5df9777e256fbb861935e1c` | BYTE-IDENTICAL |
| `v2-summary.md` | 114 lines | `6edb7602570678aa21a9369fa9d1f8e3144e9bc821de147cdbfe6d14ca03dd94` | BYTE-IDENTICAL |
| `build_v2_vacant_land.py` | 302 lines | `8358603616fcafdec0a0f85ab8d2da8cab38dbdb2ddc17a3198e299ccce6f534` | — |
| `verify_v2_vacant_land.py` | 149 lines | `c737ad9daafe284b675cdae0ff58b8389f5de109bd5eb433152eea575a90a683` | — |
| `close-V2-vacant-land.md` | — | measured after write | — |

Eight `V2-*` rows appended to `attribution/analysis/wave-manifest.csv`; one
`V2` row appended to `ledger.md`.

## ACCEPTANCE / censuses (falsifier results)

- [PASS] Every axis PIN exactly once: 5,133 unique pin10 in each of
  `v2-vacant-parcels.csv` and `v2-parking-parcels.csv`, both pin sets equal
  the 5,133 axis pin set; statuses BUILT 4,468 / VACANT 0 /
  PARKING-SUSPECT 0 / UNRESOLVED 665 = 5,133. No silent PIN.
- [PASS] Vacancy class-anchored: VACANT label count 0 under the EMPTY class
  anchor; 0 footprint-absent non-vacant-class PIN labeled VACANT; EMPTY anchor
  string carried on every row. UNRESOLVED reason census:
  `NO-FOOTPRINT;NO-VACANT-CLASS-SOURCE;FOOTPRINT-ABSENCE-PROXY` = 665.
- [PASS] Parking anchor EMPTY on every row; e14 rung RETIRED on every row;
  0 PARKING-SUSPECT labels. 676 pins have ratio < 0.05 (counted, ratio-only,
  never labeled); footprint present 4,468, absent 665.
- [PASS] Determinism: three consecutive full builds produced byte-identical
  shas for all four data/summary outputs (0 sha drift); run manifests diff
  clean. Independent `verify_v2_vacant_land.py` (stdlib, no build import):
  INDEPENDENT-PASS 41/41 checks, 0 failures — 8 frozen re-measurements +
  charge + chunk-log, e13 vocabulary, axis/vacant/parking set equality and
  uniqueness, status domain/conservation, both EMPTY anchors, no-footprint
  not-VACANT, ratio recompute per pin, below-threshold count, class-census
  row sum (83,588) and no-vacant/no-parking membership, corridor/precinct
  conservation, wrecking coverage (122), teardown cohort empty, band years
  (28), summary tokens, write-first no-marker + byte-stability.
- [PASS] Zero network fetches; chunk-log sha unchanged gate→close.

## Cross-tab (frozen inputs 5–6 only)

- Wrecking-placement pin10 in `deeds-parcels-wave1.csv`: 122 (all in axis).
- Teardown-lot cohort = wrecking pin10 labeled VACANT: 0 (VACANT EMPTY);
  counted, no causal language.
- `t13-year-contrast.csv` band years 1999–2026 (28 rows) carried with
  `wrecking_permits_n`, `description_demolition_permits_n`, and
  `teardown_lot_pins_n` = 0 per year.

## Walls held

- NO-FETCH absolute: zero web fetch/search/curl/HTTP/browser tool events;
  no network-host string in any V2 output; chunk-log re-measured at close
  equals the gate pin (0 change).
- Parent artifacts byte-unchanged: charge + 8 frozen inputs + chunk-log
  re-measured at close (10/10 MATCH); no parent file was written.
- R-B3 facts only: every figure is a count/area/ratio/basis, never an
  identity, owner, intent, use-improvement, or market judgment; no causal
  language. e14 parking fields retired, never quoted.
- Class-anchor discipline: footprint absence alone never produced a VACANT
  or PARKING-SUSPECT label; the EMPTY anchors are declared, not weakened.
- OPEN named, never narrated: no vacant-class source (PA5-S5-A2) and no
  parking-class source reachable; e14 parking retired; no land-use layer
  (parking is a proxy); e19 per-PIN onsets absent at disk (only the
  aggregate `e19_transitions_n` column of input 6) — named secondary view,
  not computed; footprint vintage gaps (defect 1) and vacant-class tax lag
  (defect 3) counted as ambiguity, never resolved by assertion.

_Marker: close-V2-vacant-land.md written last; reply DONE-V2._
