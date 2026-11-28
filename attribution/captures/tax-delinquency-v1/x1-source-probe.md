# X1 source probe — tax delinquency + scavenger sale records (ward 44 axis)

Written first, BEFORE any bulk fetch. Byte-stable thereafter (no post-write edit).
Every HTTP attempt is one row in `chunk-log.csv` (47 probe rows at gate,
header excluded). Probe time 2026-11-28T16:15Z–16:19Z. Stage path
`attribution/captures/tax-delinquency-v1/`.

## Gate verification (FIRST ACTION, before any read/fetch)

- Charge `attribution/CHARGE-ATTR-X1-TAX-DELINQUENCY-CAPTURE-v1.md` sha256
  `7ddfa3bb979f05dd0f291c41aec30bb99e11de0fe1c692bbb4a3d55bd21daf1a`;
  sha16 pin `7ddfa3bb979f05dd` = pinned sha16; MATCH.
- Frozen input 1 `attribution/analysis/n2-corridor/n2-corridor-axis.csv` sha256
  `bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79`; MATCH.
  Measured 5,133 pin10 rows (5,135 physical lines = 1 caveat + 1 header +
  5,133 data), 5,133 distinct pin10 = the charge's 5,133 set.
- Frozen input 2 charge path `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv`
  sha256 `1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9`;
  MATCH. PATH FINDING: the brief describes the corrected location as
  `attribution/analysis/e22-renttax-ecological/`; no such directory exists on
  disk. The charge-pinned path is present and sha-matches, so no STOP arises;
  the charge path is the cross-reference used. The prior path
  `attribution/captures/e22-blockgroup-panel.csv` is ABSENT (not pinned). The
  e22 panel is USED as declared: per-geoid lookup of `mean_effective_rate` and
  `mean_certified_value` joined to delinquency rows by the PIN's block-group
  geoid via the R1 crosswalk (frozen), never a pinned-but-unused scope leak.
- 0 pinned shas mismatched. Parent artifacts read-only.

## Allowed hosts (FETCH LAW — named here before any bulk)

Sole fetch host: **`datacatalog.cookcountyil.gov`** (Cook County open-data
catalog — the Treasurer delinquency/scavenger surfaces). All 47 probe rows and
all bulk rows carry this host and no other. `crs.cookcountyclerkil.gov` is the
Clerk recorded-document host: permit-listed, ZERO fetches in this seat (no
tax-judgment dataset resolved on it), named for the later judgment capture.
Catalog-search result `wvhk-k5uv` "Assessor - Parcel Sales" and other
non-Treasurer/Clerk resources were resolved in catalog JSON but NOT fetched.
No foreign host, no citywide table.

## Resolution rows (host / dataset id / format / licensed size / PIN-join / earliest reachable year)

All rungs are Socrata CSV on `datacatalog.cookcountyil.gov`; licence
`SEE_TERMS_OF_USE` / Cook County Treasurer's Office as published. PIN-join is
`substring(replace(pin,'-',''),1,10)` = `digits(pin)[:10]` (dash-stripped first
ten); measured on pinned samples (`X1P-SAMPLE-55JU`, `X1P-JOINTEST-55JU`):
`14-20-104-017-0000` → `1420104017`, a 14-char dashed PIN. Dataset column ids
are the Socrata `fieldName` values (view metadata fetched per rung).

| rung (mechanism) | dataset id | name | licensed size (rows) | axis-prefix band rows | PIN-join field verified | earliest→latest published year |
|---|---|---|---|---|---|---|
| ANNUAL-TAX-SALE (delinquency→annual sale) | `55ju-2fs9` | Treasurer - Annual Tax Sale | 200,915 | 610 | `substring(replace(pin,'-',''),1,10)`; `tax_sale_year`, `sold_at_sale`, tax/penalty/total/forfeited amounts | sale years 2011–2014 |
| SCAVENGER-SALE (biennial scavenger sale) | `ydgz-vkrp` | Treasurer - Scavenger Tax Sale | 5,609 | 15 | same pin10 rule; `tax_sale_year`, `from_year`, `to_year`, `sold_at_sale`, `vol`, `buyer`, `buyer_name` | sale years 2007,2009,2011,2013,2015; delinquency from_year 1987 → to_year 2013 |
| FORFEITURE (2009 forfeited PINs) | `59pv-ew92` | Treasurer - 2009 Annual Tax Sale Forfeited PINS | 17,013 | 5 | same pin10 rule; `tax_type`, `tax_year`, `zip_code` | tax_year 2000–2010 |
| FORFEITURE (2010 forfeited PINs) | `iydd-mh8u` | Treasurer - 2010 Annual Tax Sale Forfeited PINS | 33,043 | 10 | column-name deviation `taxtype`/`taxyear`/`zipcode` mapped | taxyear 2002–2010 |
| ANNUAL-SALE-SOLD (2010 sold PINs) | `v5vh-4ezv` | Treasurer - 2010 Annual Tax Sale Sold PINS | 16,419 | 201 | `taxtype`/`taxyear` mapped | taxyear 2002–2010 |
| ANNUAL-SALE-SOLD (2009 sold PINs) | `ae8r-hsd6` | Treasurer - 2009 Annual Tax Sale Sold PINS | 20,774 | 337 | `tax_type`/`tax_year` | tax_year 2003–2010 |
| SCAVENGER-NO-BID (2009) | `srx8-x3i5` | Treasurer - 2009 Scavenger Sale No-bid PINS | 112,290 | 101 | `tax_type`/`tax_year` | tax_year 1989–2007 |
| SCAVENGER-NO-BID (2011) | `z5gk-rh7u` | Treasurer - 2011 Scavenger Sale No-bid PINs | 158,244 | 81 | `tax_type`/`tax_year` | tax_year 1991–2009 |
| SCAVENGER-SOLD (2009) | `wsmt-5pai` | Treasurer - 2009 Scavenger Sale Sold PINS | 2,749 | 2 | `tax_type`/`tax_year` | tax_year 1989–2007 |
| SCAVENGER-SOLD (2011) | `qr56-3n7b` | Treasurer - 2011 Scavenger Sale Sold PINs | 5,582 | 6 | `tax_type`/`tax_year` | tax_year 1991–2009 |

Size ceiling per chunk: 50,000 rows / 5 MB (VP1 precedent). Every rung's
axis-prefix band is ≤610 rows, so each pull is one bounded chunk; no chunk
exceeds the ceiling; a chunk over ceiling STOPS. Source full counts are for
licence/size anchoring only; no full-county table is downloaded.

## Ward scoping + PIN identity (declared before any count)

- Axis prefix band: all 5,133 axis pin10 share the 4-digit prefixes
  `{1420,1421,1428,1429}` (measured: 2,813 / 450 / 871 / 999). Bulk pulls use
  `substring(replace(pin,'-',''),1,4) in('1420','1421','1428','1429')` — the
  exact prefix set of the ward-44 axis universe; no other prefix/township is
  fetched, so the countywide table is never captured. At parse, keep rows whose
  `digits(pin)[:10]` ∈ axis set and declare all remaining band rows
  OUT-OF-UNIVERSE, counted (raw vs distinct) and never silently dropped.
- Exact pin10 `in(...)` joins were also verified feasible
  (`X1P-JOINTEST-55JU`: axis pin `1420104017` captured; control non-axis pin
  `0718411025` captured) — the stricter axis-bound route reproduces the band.
- `pin10 = digits(pin)[:10]` (e22 `load_controls` rule); NOT `digits(pin)[-10:-1]`
  (9-char) and NOT last-ten.
- Dedup rule: `(pin10, year)` may repeat within/across sources; every row kept
  with a 1-based `row_ordinal` (source fetch order, then row order). Raw count
  and distinct-key count both carried; no row silently collapsed.
- Grain check: every source is PIN-level (one dashed `pin` per row); earliest
  reachable year is MEASURED per rung above, never assumed. The 1990–2026
  premise is bounded by what the open surfaces actually offer.

## Amount semantics (declared per source column)

- `55ju-2fs9`: `tax_amount_offered` = tax component offered (TAX ONLY);
  `penalty_amount_offered` = penalty component; `total_tax_and_penalty_amount_offered`
  = tax+penalty; `cost` = sale cost; `total_amount_paid` = amount paid at
  annual sale; `total_amount_forfeited` = amount forfeited. Grain is
  sale-level/annual, NOT per-installment. Blank stays BLANK, never 0.
- `ydgz-vkrp`: `total_amount_paid` = amount paid at scavenger sale;
  `from_year`/`to_year` = published delinquency span.
- Historic rungs (`59pv`,`iydd`,`v5vh`,`ae8r`,`srx8`,`z5gk`,`wsmt`,`qr56`):
  NO amount column published → `amount_offered`/`amount_paid` stay BLANK.
- No interest-accrual recomputation (defect ledger 2). No tax-bill computation
  (NON-GOAL; separate charge).

## Pinned outcome code list (raw code carried verbatim + declaration)

- `55ju`: `sold_at_sale` raw ∈ {`true`,`false`} — SOLD / NOT-SOLD at annual
  sale.
- `ydgz`: `sold_at_sale` raw ∈ {`true`,`false`} plus `vol` (sale volume as
  published), `buyer` (raw buyer number), `buyer_name` (raw, RECURRING-NAME
  fact).
- Historic `*-Sold-PINS` datasets: outcome raw code `SOLD-PIN-LIST` (dataset
  membership), `tax_type` raw carried verbatim (measured `0`).
- Historic `*-No-bid` datasets: outcome raw code `NO-BID-PIN-LIST`, `tax_type`
  raw (`0`).
- Historic `*-Forfeited` datasets: outcome raw code `FORFEITED-PIN-LIST`,
  `tax_type` raw (`0`).
- Mechanisms kept separate, never merged: `FORFEITURE`, `SCAVENGER-SALE`,
  `ANNUAL-TAX-SALE` (and `TAX-JUDGMENT` = EMPTY).
- R-B3: purchaser/buyer names are captured as published, RECURRING-NAME facts;
  never quoted, characterized, or treated as identities.

## EMPTY declarations (never reconstructed)

- TAX-JUDGMENT mechanism: catalog query `tax judgment` returned 0 datasets;
  `judgment` returned only unrelated resources (`4w4k-aek3`, `tg8v-tm6u`), and
  no tax-judgment list was resolved on `crs.cookcountyclerkil.gov`.
  `EMPTY: no-open-tax-judgment-dataset-resolved` — named for a later capture,
  never carried as 1990–2026 on an unmeasured premise.
- Pre-1990 open-source depth: earliest published delinquency year on any rung
  is 1987 (`ydgz` from_year) / 1989 (`srx8`,`wsmt` tax_year); 1990 is covered by
  `srx8`/`wsmt` tax_year 1990. Years before the earliest rung year are
  `EMPTY: unreachable-digitally-pre-source-era`.
- 2016–2026 annual/scavenger sale years: no open surface offers them (window
  ends 2014 annual / 2015 scavenger); `EMPTY: no-open-sale-year-source`, named
  for refresh capture. No year is widened by assumption.

## e22 cross-reference use (declared, not scope leak)

`mean_effective_rate` and `mean_certified_value` are published block-group
panel means; joined by the PIN's block-group geoid via the frozen R1 crosswalk
(only where the crosswalk assigns the pin), carried as panel context columns,
never recomputed into a tax amount and never labeled a tax rate
(`mean_effective_rate` = appeal-reduction fraction per e22-close).

## Chunk-log gate sha (at receipt write)

`chunk-log.csv` sha256
`0ae01b3988819de029abe9c1df997a7ed30481274510725cd8138cb347724d64`
= 63 data rows (P1–P16-style probe ids), all on the sole allowed host,
41+16 CAPTURED, 6 FAILED (two 3-attempt `Tax Sale Year` display-name queries,
HTTP 400, declared; corrected fieldName re-runs captured). Appended only after
this receipt is byte-stable; recorded rows never altered.

## STOP-until-resolved status

All 10 rungs resolved before any bulk: host, dataset id, format, licensed size,
prefix-band count, PIN-join field on samples, earliest/latest reachable year,
outcome code list, amount semantics, dedup rule, universe and EMPTY verdicts.
Bulk begins only after this file is on disk and byte-stable.
