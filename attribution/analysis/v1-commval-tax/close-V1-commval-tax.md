# V1 close — commercial value + property-tax basis

## Gate (first action)

- Charge: `attribution/CHARGE-ATTR-V1-COMMVAL-TAX-BASIS-v1.md`, sha256
  `44f5cd816e611edad8e575a6d263f5735265cdf6a9885d77c27f68ade2405acf`;
  sha16 pin `44f5cd816e611eda` verified FIRST ACTION — MATCH.
- All 6 frozen inputs sha256-verified at gate BEFORE any computation (e14,
  e22 panel, e22 build script, M5 blocks, n2 axis, e22 close): 6/6 MATCH,
  0 mismatches. Re-measured at close (6/6 MATCH).
- Frozen input 7, the R1 crosswalk
  `attribution/analysis/r1-rent/r1-pin-block-crosswalk.csv`: present, sha256
  `4da090b2cbfa047f7b768d09024710cf1b4a3c3f662c0630267c85b7e0188671`,
  equal to the sha recorded at R1's gate in `close-R1-rent.md` (`DONE-R1`).
  Grain asserted as 12-digit block-GROUP geoid (R1-A1). DEPENDENCY GUARD
  satisfied; R1 was gated, never run in parallel with this seat.
- Gate AND close chunk-log sha256:
  `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv` =
  `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49`
  (MATCH at both measurements; 0 change).

## Lane / billing (verbatim, as directed)

This seat runs on the opencode lane via OpenRouter, model
openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi.

Session persisted; costUsd is lane-metered (opencode DB). No cost figure is
asserted by this seat from its tool surface. Charge pins: Cap 60, session
persisted, flash tier. Write-first skeleton written first; `DONE-V1` marker
written last, in this close only.

## Method executed (pre-registered, never re-tuned)

- Leg A: e14 × corridor (`keypin` → `pin10` = `digits(keypin)[:10]` → n2 axis
  `class`) × year (2021, 2024). Cell statistics are ROW-grain; blanks are
  excluded per field, never imputed. `taxpayer` is a presence COUNT only,
  never quoted (R-B3). Corridor = the established axis stratification; R1
  and V1 share these same e14 cells cell-for-cell.
- Per-year representative rule declared BEFORE pairing: for a (pin10, year)
  cell, the representative for a field is the first row by (keypin, file row
  index) among rows where that field is present. A pin enters the paired
  pool for `finalmarketvalue` iff it has a representative in BOTH 2021 and
  2024; it is then excluded from the unpaired pool under the same definition
  (xor). Delta = 2024 − 2021 as recorded; percent requires 2021 ≠ 0.
- Leg B: e22 panel rows at block-GROUP grain (12-digit geoid = M5
  `block_full[:12]`) annotated with corridor composition from the frozen R1
  crosswalk. APPROX-PRODUCT = `mean_certified_value × mean_effective_rate`,
  computed ONLY as the product of two published e22 panel means, labeled as
  an appeal-reduction proxy in every row; never restated as a tax bill, tax
  rate, or burden.
- NO-FETCH LAW held: zero network requests; every input read from disk.

## Deliverables (under attribution/analysis/v1-commval-tax/)

| file | data rows / lines | sha256 | run-1 = run-2 |
|---|---:|---|---|
| `v1-write-first.md` | 23 lines | `80180c9d13e587c7483afd179ab27662a6deff9dfe3646688d1f6c2c48426272` | — (written first) |
| `v1-commval-by-corridor.csv` | 10 rows | `d10f45cb90ed497eac136b794c8f99e60a6c03e24497104e0066a872f6d7799a` | BYTE-IDENTICAL |
| `v1-tax-basis-by-corridor.csv` | 196 rows | `52b6d61d5e603a8c7e26c551440daa4ecb90c69ba083e0787ee03a39c9c55d78` | BYTE-IDENTICAL |
| `v1-tax-gap-statement.md` | 40 lines | `5b0468749059a8c6a6cd06538a2561bcbdb2b9c6929eeda0d6835c895828eb80` | BYTE-IDENTICAL |
| `build_v1_commval_tax.py` | 477 lines | `78c6e85e0e9a44f76e9912503b92399448e8f08cc9ffbc8f433ba78b10b2dc4c` | — |
| `verify_v1_commval_tax.py` | 253 lines | `4226f17412bea0417ad024b9931f58a315418c25cb5f97c2e8ff149f1eba62e0` | — |
| `close-V1-commval-tax.md` | — | measured after write | — |

Seven `V1-*` rows appended to `attribution/analysis/wave-manifest.csv` and one
ledger row appended to `ledger.md`.

## Censuses (falsifier results)

- Leg A conservation: 1,553 / 1,553 e14 rows land in exactly one
  (corridor, year) cell; unresolvable 0. Per-year row counts as recorded
  (2021 761 / 2024 792); the `=ALL-CORRIDORS-TOTAL` row equals the sum of the
  four corridor rows at each year. `finalmarketvalue`, `incomemarketvalue`,
  `noi`, `caprate`, `egi` present-n/mean (fmv also median) recomputed
  cell-for-cell; `taxpayer` counted, never quoted.
- Paired census: 693 pin10s have any e14 row in both years; 649 have
  `finalmarketvalue` representatives in both years (paired pool). Pool xor:
  649 paired + 93 single-year fmv pins = 742 pins with fmv in at least one
  year; 0 overlap. Raw-dollar and percent deltas computed only where both
  years are numeric (zero-2021 cases counted, never divided); no imputation.
- Crosswalk coverage: 2,856 ASSIGNED + 2,277 UNASSIGNED = 5,133 axis pins;
  all assigned geoids exactly 12 digits; pin set equals the axis pin set.
- Leg B conservation: 196 panel rows reconciled across four labeled slices —
  WARD44_ONLY / INCLUDING_APPROX = 51 (PRIMARY); EXCLUDING_APPROX = 46 and
  all WARD44 = 97 (SENSITIVITY, never mixed into the primary);
  CITYWIDE_IN_UNIVERSE 52 / 47 (comparison BASELINE). Bidirectional key
  match to the panel = 0 mismatches; `n_parcels`, `mean_certified_value`,
  `mean_effective_rate`, `n_effective_rate_blank` reproduced cell-for-cell.
  APPROX-PRODUCT recomputed from the two published means; 0 blank products
  (no panel mean is blank in the primary slice), 4 panel rows carry a
  nonzero `n_effective_rate_blank` declared in-file.

## Determinism / independent verification

- Two consecutive full builds of the same procedure produced byte-identical
  shas for all three data outputs (0 sha drift); run-1 and run-2 sha256
  manifests diff clean.
- `verify_v1_commval_tax.py` (stdlib-only, no build import): INDEPENDENT-PASS,
  21 checks, 0 failures — 8 frozen-input re-measurements, crosswalk census
  and grain, leg-A cell recompute, paired/xor census and delta recompute,
  leg-B bidirectional reconciliation, slice census, APPROX-PRODUCT recompute,
  label-on-every-row, composition census, and gap-statement content.

## Walls held

- NO-FETCH LAW absolute: zero network requests — no web fetch/search, no
  curl, no HTTP/browser tool event. Every input read from disk. No
  network-host string appears in any V1 output.
- Chunk-log sha256 re-measured at close equals the gate pin; 0 change.
- Parent artifacts byte-unchanged: all 6 frozen inputs + the R1 crosswalk +
  the chunk-log re-verified at close (8/8 MATCH). No parent file was written.
- R-B3 facts only: e14 `taxpayer` / `owner` columns are counted for presence
  only and never quoted as identities. No causal or burden-fairness language;
  ecological association only.
- APPROX-PRODUCT basis held: `mean_effective_rate` is the appeal-reduction
  fraction `reduction_dollars / certified_value_sum` (e22-close.md l.102),
  not a tax/levy rate; no tax amount or levy rate exists in any frozen input;
  the product is a labeled appeal-reduction proxy, never a bill, rate, or
  burden.
- OPEN named, never narrated: no tax-bill/levy/tax-paid series in any frozen
  input; the named captures (Treasurer tax-bill history per PIN; Assessor
  tax-calculation export) are specified with route, grain, and columns in
  `v1-tax-gap-statement.md` for a later capture charge. 2021→2024
  reassessment-cycle visibility limits, exemptions, appeals, and the E19
  renovation universe are stated, not computed.

_Marker: close-V1-commval-tax.md written last; reply DONE-V1._
