# Close VP1 — per-parcel value panel capture (ward 44 axis)

Charge: `attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md` — sha256
bbc3e95138dc27fa72c364fcc5ff7df536ebc924d94c0771676317c6fb96c194;
sha16 pin `bbc3e95138dc27fa` verified FIRST ACTION (before any read or fetch).
Seat: one capture seat. Stage: `attribution/captures/value-panel-v1/`.
Written 2026-11-28T02:35:49Z.

## 1. Gate / hash verification

All hashes verified first action, re-measured at close with 0 drift
(`verify_vp1.py`): charge bbc3e951…96c194 MATCH; axis bd462753…588a79 MATCH;
deeds wave1 b6cfe347…45af697 MATCH; e6e7 manifest a94264ee…2faa4e2d6 MATCH;
e13 84c6c79b…cd16d662 MATCH; e14 439ddeba…b87211 MATCH; T13R PINS charge
ce477628…3d040a74 MATCH. `e6-details/` container invariant: 318 files MATCH.
Parent artifacts byte-unchanged (7/7 + container).

## 2. Lane, billing, metering

Lane/billing (verbatim, per brief): this seat runs on the cmd (Command Code
CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not
Xiaomi. Session persisted: `ses_de00cf216ffeoadGi0vFt8OClk`
(`/home/greenknight/.local/share/opencode/opencode.db`), measured at
close-authoring time: `usage.costUsd = 0.016710358` (`session.cost`),
tokens in 112,379 / out 26,124 / reasoning 27,147 / cache_read 3,528,345 /
cache_write 0. DB `model` field `tencent/hy4-flash`, provider `openrouter`
(recorded as measured; the brief's lane line is kept verbatim above). Tier:
flash. Cap 150 (download-heavy). No --no-session. No estimated cost figure.
Write-first probe + close skeleton; completion marker last.

## 3. Deliverables and shas

| artifact | sha256 | rows / note |
|---|---|---|
| `vp1-source-probe.md` | 9945550c94b00bb50c7feb804fb809a7c662ec64a0b9864f59e5c5a9d3ca779d | FIRST deliverable, written before bulk, byte-stable (snapshot-shas equal) |
| `vp1-assessed-panel.csv` | 2f22e869a6cca20beca63c90897b4b0e54cd2d7ad199315fd56ae6d6cc89c687 | 457,565 data rows |
| `vp1-market-panel.csv` | 18f69b61254caab97e9217abec95fae8286318d60bc75cc6f04eb9a03fe38b69 | 1,553 data rows |
| `vp1-sales-panel.csv` | 5c48008ce42daf547b4bb07dc593b6c525c957aa9efcb03f99c2494575446bac | 841 data rows |
| `vp1-crosscheck.csv` | d33e4ab9d0649e72eeb01c1e994c3e3508a52f871658e3862d83fb3a5a685842 | 32 data rows |
| `vp1-gap-census.csv` | a35c306f0f865eff0f2f97a6cda75153beb7a7ae967a375cea6ee1df52286c6e | 31 data rows |
| `chunk-log.csv` | 875267a6255cf8aa5a5401be20c2e3d59e13804b3e9221289ba22f4960def5d3 | 175 fetch rows |
| `build_vp1.py` | ef11c9271adb449740b79fdad9ef279dab3a2655fd1a30360b48ca839ea84f47 | deterministic builder |
| `verify_vp1.py` | a2159823febacf42d5d881ccb5bedd9047b46fcda698f8a8188eb4c3c9de914b | independent verifier |
| probe/bulk/diag harnesses | fetch_vp1.py 833134d6…, fetch_vp1_probe2.py 6f945f0c…, fetch_vp1_bulk.py 190825f5…, fetch_vp1_market.py 1d9cc4d0…, fetch_vp1_market_all.py af87dabd…, fetch_vp1_diag.py c17045e0…, fetch_vp1_diag2.py a6459265… | all logged in chunk-log |
| `bulk/` | 15 certified chunk files (incl. 4 offset pages), 11 market-axis chunk files, probe samples/bodies | raw downloaded bodies, shas in chunk-log |

## 4. Source route and reachable windows

Hosts touched: ONLY `datacatalog.cookcountyil.gov` (Socrata CSV + catalog
API) and `crs.cookcountyclerkil.gov` (recorded deeds). 0 foreign hosts.
Catalog discovery (`/api/catalog/v1?q=certified%20assessed%20value`) returned
a certified-named dataset `yeqp-u7bx` "Asmt - Certified" on `data.wcad.org`
(Williamson County, TX) — foreign host, wrong jurisdiction: NOT fetched,
declared gate-FAIL candidate. Licensed/attributed: Cook County Assessor's
Office (uzyt-m557, x54s-btds, 3723-97qp, csik-bsws); SEE_TERMS_OF_USE / Cook
County Clerk (CRS).

Windows declared at probe, never widened by assumption:
- CERTIFIED uzyt-m557: 1999–2026 (28 plain years).
- MARKET csik-bsws: source-level 2021–2025; **axis-pin-level 2021/2024** —
  measured: 2022/2023/2025 exist countywide (41,296 rows) but return 0 rows
  for every axis chunk; the 11-chunk axis refresh returned exactly 1,553 rows
  (744 pins; 761 in 2021, 792 in 2024), identical at the
  (pin10,year,finalmarketvalue) grain to the frozen on-disk E14 (src−disk 0,
  disk−src 0). Reachable window for the axis is therefore 2021/2024; no
  market cell was widened.
- E13 x54s-btds: 1999–2026, MIXED FORMAT confirmed at source (float-strings
  `2024.0`/`2025.0`/`2026.0`). Year-normalization rule pinned here before
  parsing: a `YYYY.0` token is normalized to integer `YYYY`; all other tokens
  are taken as their integer value. Applied where E13 years are read; no
  derived panel key uses an unnormalized year.
- SALES CRS: 1985-07-30 … 2026-11-16 (841 dated wave-1 rows); pre-digital
  depth era-limited — carried.

## 5. Certified / assessed leg — RESOLVED, captured

HARD STOP resolved AFFIRMATIVELY: `uzyt-m557` (Cook County Assessor, 1999–
present, parcel-level) carries per-PIN `certified_bldg`, `certified_land`,
`certified_tot`, `certified_hie` on `pin` (14-char), `year`, `township_code`,
`township_name`, `class`, `row_id`. It is the "Assessor certified-value
archive or equivalent" named by the charge — NOT e22 block-group, NOT market,
NOT sale price. Captured in 11 axis-pin chunks (`substring(pin,1,10) IN`),
offset-paged where a chunk exceeded 50,000 rows; 457,565 rows, 5,133 distinct
pin10 (= all axis pins), 18,332 distinct pin14, 1999–2026, 135,194 distinct
(pin10,year). 0 duplicate row_id, 0 duplicate (pin14,year), 0 blank
`certified_tot`. Grain: (pin10, year, pin14, row_id) — each published row
carried verbatim with its own certified value and township/year basis; no
aggregation, so no pin-year is counted twice at the same grain. Multi-row
pin10-year cells are published multi-unit/multi-card rows (max 18,366 on one
condo pin10), each row distinct at its published grain.

## 6. Market leg

`vp1-market-panel.csv`: 1,553 published E14 rows, 744 axis pins, years
2021 (761 rows) / 2024 (792 rows), 1,437 distinct (pin10,year), 84 blank
`finalmarketvalue` cells kept blank. Grain = published row (pin10, year,
keypin, class_es, row_ordinal); 61 duplicate (keypin,year) rows are distinct
published split-class rows, carried with an explicit row_ordinal. Values are
`finalmarketvalue` as published — labeled MARKET only, never assessed.
`row_ordinal` assigned by sorted (pin10, year, keypin, class_es, fmv). Disk
E14 is authoritative; the source refresh confirms no additional axis rows.
E14's two snapshots are NOT a series (defect 2) — no paired delta computed.

## 7. Sales leg

`vp1-sales-panel.csv`: all 841 wave-1 CRS recorded-deed rows (all 841 pin10
∈ axis), row-ordinal identity preserved. `sale_price` = `consideration`
verbatim (e.g. `$2,500,000.00`); 136 raw blank consideration cells stay BLANK,
never 0. Deed type = `doc_type_normalized` as published (WARRANTY 366,
QUIT CLAIM 148, TRUSTEES 139, DEED IN TRUST 93, SPECIAL WARRANTY 43,
TRUST DEED 27, DEED 20, CORRECTED DEED 3, CORRECTED WARRANTY 1,
CORRECTED QUIT CLAIM 1). No published arms-length flag exists — doc-type is
the only published signal, carried verbatim; no characterization (R-B3).
No grantor/grantee names are emitted in any deliverable.

## 8. Cross-check censuses (`vp1-crosscheck.csv`)

Both grains enumerated with the dedup declaration; deltas declared, never
absorbed:

| grain | key | denominator | measured |
|---|---|---|---|
| raw | row ordinal | 841 | captured 841 / wave1 841; matched 841; unmatched 0 / 0; delta 0 |
| raw | full row | 841 | 683 distinct full rows; 158 exact duplicate full rows |
| raw | consideration-bearing | 841 | 705 bearing; 136 blank (blank stays blank) |
| distinct | full row among consideration-bearing | 705 | 570 distinct full rows; 135 duplicate full rows |
| distinct | (pin10, doc_number, consideration) | 705 | 540 distinct keys; matched 540; unmatched 0 / 0; delta 0 |
| cross-grain | consideration | 705 | 705−570=135 (duplicate-inflated vs distinct full); 705−540=165 (vs distinct key) |
| cross-grain | full row | 841 | 841−683=158 duplicate rows |

DECLARATION of discrepancy: the charge text names "570 distinct
(pin10, doc_number, consideration)"; independent measurement finds 570 is
the count of distinct FULL rows among the 705 consideration-bearing rows,
while the literal distinct-key count is 540. Both denominators are reported
side by side (570 and 540); neither is silently substituted for the other,
and neither delta (135 / 165) is absorbed into a single inflated denominator.

## 9. Conservation, determinism, fetch discipline

Universe: 5,133 axis pin10 (99xx aggregate pins excluded, reported in
`vp1-gap-census.csv`). Conservation: E13 2,925 pins + E14 744 pins → union
3,589; **1,544 no-value-row-on-E13E14-at-disk** pins reason-coded
`NO-VALUE-ROW-ON-E13E14-AT-DISK` (first-class figure). Corridor composition
of that gap: RESIDENTIAL-STREET 646, OTHER 632, CORRIDOR-COMMERCIAL 247,
UNCLASSIFIABLE-ADDRESS 19 = 1,544. Precinct composition (stage-8 ward_precinct
artifact): 44001 20, 44002 69, 44003 28, 44004 27, 44005 73, 44006 62,
44007 21, 44008 33, 44009 100, 44010 148, 44011 82, 44012 29, 44013 109,
44014 131, 44015 37, 44016 74, 44017 44, 44018 121, 44019 119, 44020 102,
44021 115 = 1,544. Certified capture covers all 5,133 pins, including the
1,544 — reported as separate fact, never as market substitution. No silent
PIN-year; no non-axis PIN in any panel (`verify_vp1.py` scans all three).
Reason codes: value-present / no-value-row-on-any-E13E14-surface /
out-of-reachable-window (market years outside 2021/2024 = 0 rows for axis,
declared).

Determinism: two full builds produced byte-identical shas for all 5 derived
CSVs (0 drift); probe byte-stable; verifier INDEPENDENT-PASS (parents 7/7,
e6-details 318, probe, derived 5, chunk-log, invariants — 0 failures).
Fetch discipline: 175 chunk-log rows = 75 CAPTURED + 100 FAILED rows; all
attempts within bounded 3-retry cap (FAILED-AFTER-3 declared where exhausted:
2 bad-syntax year probes, 1 wrong API path, 22 market column/0-row attempts);
43,342,013 bytes total; only the 2 pinned hosts; 50,000-row / 5 MB size gate
per chunk declared and enforced (0 SIZE_GATE failures); no countywide bulk.

## 10. Defect ledger and R-B3

1. Assessed ≠ market ≠ sale price: assessed from uzyt-m557 `certified_tot`,
   market from E14 `finalmarketvalue`, sale price from CRS consideration —
   three distinct quantities, never conflated or cross-labeled.
2. E14 2021/2024 are snapshots, not a series; no paired delta.
3. Sales carry non-arms-length transfers; published doc-type only, verbatim.
4. Pre-digital sales depth era-limited; window declared, not narrated.
5. PIN-format drift handled: E13/x54s + uzyt pin plain 14-char →
   `substring(pin,1,10)`; E14 keypin dashed 18-char →
   `substring(replace(keypin,'-',''),1,10)`; deed pin14 → pin10 prefix;
   E13 `YYYY.0` year normalization rule pinned in §4.
6. Value surfaces reach 3,589/5,133 axis pins; the 1,544 gap is a
   first-class figure with corridor + precinct composition in §9.
R-B3: facts only. No beneficial-owner inference, no identity merge, no
role-crossing, no naming of persons or trustees; no names in any deliverable.
No git commit; no deletions; parent artifacts unmodified.

## 11. Acceptance falsifiers

- Probe precedes bulk: PASS — probe written/byte-stable before any bulk;
  certified verdict RESOLVED before bulk; every rung resolved. No market
  value labeled assessed.
- Universe/conservation: PASS — all rows axis-only; 1,544 class declared;
  no silent PIN-year; no pin-year counted twice at the same grain; no
  non-axis PIN captured.
- Cross-check raw + distinct: PASS — both grains and dedup declaration
  present; 570 vs 540 discrepancy declared; no absorbed delta.
- Consideration blanks: PASS — 136 blanks stay blank, 0 coerced to 0.
- Determinism: PASS — 5 derived CSV shas byte-identical on re-build.
- Fetch discipline: PASS — 2 pinned hosts only; chunk-log one row per
  HTTP attempt with bounded retries; size gate declared/enforced; no
  chunk-log drift after write.

DONE-VP1
