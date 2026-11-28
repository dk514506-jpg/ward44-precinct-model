# Close — X1 tax delinquency + scavenger sale capture seat

Status: COMPLETE (skeleton written first; sections appended; marker last).

Charge: `attribution/CHARGE-ATTR-X1-TAX-DELINQUENCY-CAPTURE-v1.md`. Stage:
`attribution/captures/tax-delinquency-v1/`. Lane/billing (verbatim from the
brief): this seat runs on the opencode lane via OpenRouter, model
`openrouter/tencent/hy4-flash`. Not commandcode/GOAT, not Nous, not Xiaomi.

## Gate / pins

- Charge sha256 `7ddfa3bb979f05dd0f291c41aec30bb99e11de0fe1c692bbb4a3d55bd21daf1a`;
  sha16 pin `7ddfa3bb979f05dd` verified FIRST ACTION; MATCH.
- Frozen input 1 `attribution/analysis/n2-corridor/n2-corridor-axis.csv`
  sha256 `bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79`
  verified first; MATCH; 5,133 pin10 axis set (5,135 physical lines =
  1 caveat + 1 header + 5,133 data).
- Frozen input 2 charge path `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv`
  sha256 `1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9`
  verified first; MATCH. Path finding recorded in probe: brief's
  `attribution/analysis/e22-renttax-ecological/` does not exist on disk; the
  charge-pinned path does and sha-matches; prior `attribution/captures/e22-blockgroup-panel.csv`
  absent. e22 USED as declared (per-geoid `mean_effective_rate` /
  `mean_certified_value` via the frozen R1 crosswalk), not a pinned-unused leak.
- Source probe written first, byte-stable at sha256
  `f2f69aab65720baad36fc864481a5939d51923e46ae1a33d2f63cb5dfb4390da`
  (157 lines), re-measured at close: unchanged.
- Parent artifacts byte-unchanged: charge + both frozen inputs re-measured at
  close (3/3 MATCH); no parent file written.

## Deliverables

| file | rows | sha256 |
|---|---|---|
| `x1-source-probe.md` | 157 lines | `f2f69aab65720baad36fc864481a5939d51923e46ae1a33d2f63cb5dfb4390da` |
| `x1-delinquency-panel.csv` | 1,368 data | `db06717a1a5ee6e01c41fe1af1168b2c28ad85b408efe7fa12e5e7098a77d652` |
| `x1-scavenger-record.csv` | 1,368 data | `5cbcb269f2e7d1664e08705e7168efa09048f0740710dffd23aef94c68bfe93b` |
| `x1-census.json` | 10 source rows | build-derived census |
| `chunk-log.csv` | 73 fetch rows | `81719016c1890ea1ebedf05339d6dce4e55daaf44deff116c2a0d19e7c16cbe2` |
| `build_x1.py` | deterministic builder | pin at manifest |
| `verify_x1.py` | independent verifier | pin at manifest |
| 10 `bulk/*.csv` | 1,368 raw | raw source bytes as served |

`fetch_log.py`, probe specs and `probe/` samples are retained as the fetch
trail. `x1-census.json` carries per-source raw/axis/out counts.

## Source and fetch ledger

Sole fetch host: `datacatalog.cookcountyil.gov` (Cook County open-data catalog,
Treasurer delinquency/scavenger surfaces). `crs.cookcountyclerkil.gov` was
permit-listed but zero fetches (no tax-judgment dataset resolved). 10 rungs
resolved at probe with dataset id, format, licensed size, PIN-join field and
earliest year (see probe receipt): `55ju-2fs9`, `ydgz-vkrp`, `59pv-ew92`,
`iydd-mh8u`, `v5vh-4ezv`, `ae8r-hsd6`, `srx8-x3i5`, `z5gk-rh7u`, `wsmt-5pai`,
`qr56-3n7b`. Chunk-log: 73 data rows, all on the allowed host, 67 CAPTURED /
6 FAILED. The 6 FAILED are two 3-attempt `Tax Sale Year` display-name queries
(HTTP 400, bounded retries exhausted, declared); corrected fieldName re-runs
captured the year windows. 0 foreign hosts, 0 citywide full-table downloads
(all pulls bound to the axis's 4-digit prefix band `{1420,1421,1428,1429}`).

`pin10 = digits(pin)[:10]` (dash-stripped first ten; e22 `load_controls` rule);
NOT the 9-char `digits(pin)[-10:-1]` and NOT the last ten. Ward scoping joins
every published pin10 to the 5,133 axis set; non-axis band rows are labelled
OUT-OF-UNIVERSE and retained, never silently dropped. Dedup rule declared
before any count: every row carries a 1-based `row_ordinal` (source fetch order,
then row order); raw count and distinct-key count both reported.

## Conservation census

Per-source raw = axis + out-of-universe (bulk rows equal probe prefix-band
counts exactly, 0 gap):

| dataset | raw | axis | out-of-universe | distinct pin10 (axis) | distinct (pin10,year) (axis) |
|---|---|---|---|---|---|
| `55ju-2fs9` | 610 | 209 | 401 | 139 | 178 |
| `ydgz-vkrp` | 15 | 6 | 9 | 5 | 6 |
| `59pv-ew92` | 5 | 2 | 3 | 1 | 1 |
| `iydd-mh8u` | 10 | 5 | 5 | 5 | 5 |
| `v5vh-4ezv` | 201 | 77 | 124 | 52 | 53 |
| `ae8r-hsd6` | 337 | 97 | 240 | 82 | 82 |
| `srx8-x3i5` | 101 | 48 | 53 | 3 | 48 |
| `z5gk-rh7u` | 81 | 41 | 40 | 3 | 41 |
| `wsmt-5pai` | 2 | 0 | 2 | 0 | 0 |
| `qr56-3n7b` | 6 | 2 | 4 | 1 | 2 |

Totals: raw 1,368 = axis 487 + out-of-universe 881. Derived panel/record each
1,368 rows; distinct `(pin10,year,source)` 1,009; 359 repeated rows retained
under the row-ordinal rule (raw and distinct both carried). 546 distinct pin10,
945 distinct `(pin10,year)` across the whole captured band. 0 silent unit, 0
count gap.

## Findings (facts only)

- Reachable windows measured, never assumed: ANNUAL-TAX-SALE sale years
  2011–2014 (plus 2008–2010 tax_year from the year-specific sold/forfeited
  lists); SCAVENGER-SALE sale years 2007/2009/2011/2013/2015 with published
  delinquency span from_year 1987 → to_year 2013; FORFEITURE tax_year 2009–2010.
  Panel year range 1989–2015 (scavenger), 2008–2014 (annual), 2009–2010
  (forfeiture) — the charge's 1990–2026 premise is bounded by what the open
  surfaces actually publish.
- Mechanisms carried separately, never merged: ANNUAL-TAX-SALE 1,148 rows,
  SCAVENGER-SALE 205, FORFEITURE 15. TAX-JUDGMENT = EMPTY: no open tax-judgment
  dataset resolved on the catalog or the Clerk host; named for a later capture,
  not carried as 1990–2026 on an unmeasured premise. 2016–2026 sale years =
  EMPTY: no open sale-year source. Pre-source-era years = EMPTY: unreachable.
- Outcome raw codes carried verbatim under the pinned list: annual sale
  `sold_at_sale` true 583 / false 27; scavenger `sold_at_sale` true 15; historic
  `SOLD-PIN-LIST` 546 / `NO-BID-PIN-LIST` 182 / `FORFEITED-PIN-LIST` 15. `tax_type`
  raw value `0` carried where published.
- Amount semantics per column: `55ju` tax_amount_offered = TAX ONLY,
  penalty_amount_offered = PENALTY, total_tax_and_penalty = TAX+PENALTY,
  total_amount_paid = PAID, total_amount_forfeited = FORFEITED, grain =
  sale/annual not per-installment; `ydgz` amount_paid = paid at scavenger sale
  plus published from_year/to_year span; historic rungs publish NO amount
  column. Blank amounts stay BLANK (758 blank amount_offered, 770 blank
  amount_paid), never coerced to 0. No interest recomputation.
- e22 cross-reference actually used: 284 axis rows joined to a WARD44_ONLY /
  INCLUDING_APPROX block-group geoid carrying published mean_effective_rate and
  mean_certified_value; 203 axis rows have no assigned block-group geoid
  (declared); 881 out-of-universe rows carry NOT-APPLICABLE.
- R-B3: purchaser/buyer names captured as published in 598 record rows
  (112 distinct raw name strings) as RECURRING-NAME facts; never quoted,
  characterized, or treated as identities; no name work or inference.
- Sale date is year-grain only: `sale_date` = EMPTY:DAY-MONTH-NOT-PUBLISHED
  (or EMPTY:NO-SALE-DATE-COLUMN for historic lists), never a reconstructed day.

## Acceptance — falsifier checks

- [ ] Probe precedes bulk, byte-stable: probe sha `f2f69aab…4390da` unchanged
  gate→close; bulk started only after the receipt was on disk. PASS.
- [ ] Conservation census: 1,368 = 487 + 881, all 10 rungs reconcile bulk to
  probe band counts, repeated rows retained with row_ordinal, no silent unit.
  Independent `verify_x1.py`: INDEPENDENT-PASS CLEAN — 0 failures. PASS.
- [ ] Determinism byte-identical re-runs of derived CSVs: two full builds of
  `x1-delinquency-panel.csv` (`db06717a…77d652`) and `x1-scavenger-record.csv`
  (`5cbcb269…fe93b`) byte-identical (0 sha drift). PASS.
- [ ] Chunk-log sha recorded and unchanged at gate; no foreign host: gate sha
  `0ae01b3988819de029abe9c1df997a7ed30481274510725cd8138cb347724d64` (63 probe
  rows) re-measured as an exact byte-stable prefix of close sha
  `81719016…c16cbe2` (73 rows; 10 appended bulk rows, 0 recorded-row drift);
  73/73 rows on `datacatalog.cookcountyil.gov`, 0 foreign. PASS.

## Non-goals and defect ledger

- NON-GOALS upheld: no narrative; no purchaser identity work (R-B3); no tax-bill
  computation (the Treasurer bill capture is a separate named charge). This is
  the Treasurer/Clerk DELINQUENCY/SCAVENGER record, explicitly not the V1
  tax-bill route, and never presented as one.
- Defect ledger 1: delinquency lists lag actual status — annual sale year is
  the published sale year; the delinquency year is the preceding tax year per
  source description (year-lag declared, not recomputed). Ledger 2: amounts
  as-published, no interest accrual. Ledger 3: scavenger outcomes sparsely
  recorded outside the measured windows, completeness labels carried (EMPTY
  verdicts above).

## Metering and cost

- Lane/billing (verbatim): opencode lane → OpenRouter, model
  `openrouter/tencent/hy4-flash`; flash tier; cap 100. Not commandcode/GOAT,
  not Nous, not Xiaomi.
- Metering: `T1 turns≈42/100 proj≈48` seat-observed approximation (the opencode
  lane exposes no cmd T1 counter); write-first probe + close skeleton, marker
  last; batched shell passes; index-first reads.
- Session persisted: `ses_ddd105e95ffe0Oq8AW7XnGcGzD` (title SEAT-X1-or; DB model
  field `tencent/hy4-flash`, provider `openrouter`). `usage.costUsd`
  $0.0180724785 measured from `session.cost` in the opencode session DB at
  close-authoring time (tokens in 189,275 / out 20,206 / reasoning 19,156 /
  cache read 3,944,995 / cache write 0). Measured, not estimated.

_Marker: close-X1-tax-delinquency.md written last; reply DONE-X1._
