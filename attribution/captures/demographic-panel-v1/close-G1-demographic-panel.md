# Close G1 — demographic time panel, ward 44

Charge: `attribution/CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1.md` — sha256
d6219dbf1a052b3abf6f79fccfef017581ce6db6591d4a3d9286018e345d5f91;
sha16 pin d6219dbf1a052b3a verified FIRST ACTION. Seat: one capture seat.
Stage: `attribution/captures/demographic-panel-v1/`.

## 1. Gate / hash verification

All hashes verified FIRST ACTION (before any read/fetch) and re-measured at
close with 0 drift (`verify_g1.py`, 16/16 checks PASS): charge
d6219dbf…345d5f91 MATCH; frozen M4 boundary cccea265…6029ff56 MATCH; frozen
e22 panel 1c9dc8fc…389f52d9 MATCH. Probe receipt written before any bulk and
byte-stable: f575c43b…252accfc at gate and at close (0 drift). Parent
artifacts byte-unchanged; no charge/frozen-input edit.

Metering checkpoints: `T1 turns=41/100 proj≈55 (probe gate)`;
`T1 turns=62/100 proj≈70 (bulk/build gate)`; `T1 turns=78/100 proj≈82 (close)`.
Cap 100, flash tier, no breach; write-first probe + close skeleton, completion
marker last.

## 2. Lane, billing, metering

Lane/billing (verbatim, per brief): this seat runs on the opencode lane via
OpenRouter, model openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous,
not Xiaomi. Session persisted: `ses_ddd1063e6ffeadRylP2RAJZNgi` (title
`SEAT-G1-or`; `/home/greenknight/.local/share/opencode/opencode.db`). Measured
at close-authoring time: `usage.costUsd = 0.02059622` (`session.cost`), tokens
in 126,103 / out 26,419 / reasoning 33,899 / cache_read 5,138,624 /
cache_write 0. DB `model` field `tencent/hy4-flash` / provider `openrouter`;
the brief lane line is kept verbatim above and not overwritten by the DB
field. No estimated cost figure; no --no-session.

## 3. Deliverables and shas

| artifact | sha256 | rows / note |
|---|---|---|
| `g1-source-probe.md` | f575c43b3fd28592222a206e6fb3a9f11d78f4119f90252aaeec35c7492accfc | FIRST deliverable, byte-stable before bulk |
| `g1-demographic-panel.csv` | 507ca9d54042504975a02e2ec05586a5518cdac3e818c7d790a5847722fc0965 | 3,000 data rows (2,343 OK / 657 EMPTY) |
| `g1-boundary-crosswalk.md` | 159ae2495c87e7fce6b21d2e89c66e970bc4e8122180d5e89b0038175f3030be | ERA-SPLIT declaration |
| `chunk-log.csv` | 930b8fd345fe344fa96a6ac156f9e8439cbf3927509536f7513776dfe092a160 | 649 rows, one per HTTP attempt |
| `g1_fetch.py` | cbacbebf1be8cf20d903b7cdbe5c597caaf6ab35f3452a6176b33139ac660908 | fetch gate + host lock + key isolation |
| `g1_spec.py` | 969423e3edaabbc52e59ccc5f3223f51c32c3b45b4b08330f86ace89b8dd4b10 | universe / variable / deflator constants |
| probe rounds 1–6 | ccb39300…, ee95147a…, 42caac9f…, ac7eb01d…, 11ed5b13…, 5db79536… | all attempts in chunk-log |
| `bulk_g1.py` | 357b27f90c69dcff412ac70eedf85111518d029470caeb19cdef5cea6e51ba04 | ward-44 scoped bulk fetch |
| `build_g1.py` | c0d7de9052a2c819f9aa66db6cbbc39a141d7c0f8f6897e96249e59813c32ac1 | deterministic builder |
| `verify_g1.py` | 25895253876960df8718754fcc2e6c409f1b167d1f7102295052bf80aa1df39d | independent verifier, 16/16 PASS |
| `bulk/` | 159 JSON bodies | probe samples + 138 ward-44 source bodies |

## 4. Source route and reachable windows

Host touched: ONLY `api.census.gov` (649/649 chunk-log rows). `www2.census.gov`
probed at gate (HTTP 200) as the alternate release rung, RESOLVED-BUT-UNUSED.
No NHGIS/IPUMS host resolved → that rung EMPTY. No foreign host event.
Census key read at call time from `~/.census_api_key`, passed only as a query
parameter, never logged or written to repo; keyless HTTP-200 "Missing Key"
bodies were detected and superseded by keyed fetches.

Resolved rungs (all pinned in the probe before bulk): 2000 dec SF1/SF3 at
TRACT grain via 4-digit tract code; 2010 dec SF1, 2020 dec PL 94-171, ACS
2019/2024 5-year at BLOCK-GROUP grain via `for=block group:*` within one
pinned 6-digit tract. 1990 dec SF1/SF3 404 (3 attempts each) → every 1990
cell `EMPTY:unreachable-1990`. Size ceiling 50,000 rows / 5 MB per request;
largest captured body far below ceiling. No countywide/statewide table pulled.

## 5. Panel structure and conservation census

Universe enumerated FIRST in `build_g1.py`: 23 ward-44 tracts × 12 metrics ×
2 tract-era years (1990, 2000) + 51 ward-44 BGs × 12 metrics × 4 BG-era years
(2010, 2020, ACS 2019, ACS 2024) = **3,000 expected cells**. Written rows
3,000; 0 missing, 0 duplicate, 0 extra. Per-year: 1990 276, 2000 276, 2010
612, 2020 612, ACS 2019 612, ACS 2024 612. Grain matches era on every row
(1990/2000 TRACT, 2010/2020/ACS BLOCK-GROUP).

Status: 2,343 OK / 657 EMPTY, every EMPTY reason-coded, zero-valued cells
carried as zero (0 present in this universe, no blank coerced to 0). EMPTY
breakdown: 276 `unreachable-1990`; 24 `unreachable-2000-tract-code-204`
(tracts 8319/8320 × 12 metrics × 2 SF rungs); 51 `no-income-table-in-2010-sf1`;
51 `no-education-table-in-2010-sf1`; 51 `no-income-table-in-2020-pl`; 153
`no-tenure-table-in-2020-pl`; 51 `no-education-table-in-2020-pl`. Two out-of-
ward BG rows per BG source were excluded by the pinned-set intersection
(0 written). Metrics: population, median HH income (nominal + real), five
race/ethnicity shares, owner/renter units, owner share, vacancy rate, BA+ share.
Denominators pinned per the probe: race shares over total population; owner
share over occupied units; vacancy over total housing units; BA+ over
population 25+. Each row carries source-table citation, estimate/denominator
variables and, for ACS, both MOE columns.

## 6. Income basis and MOE

Every income row carries `value_nominal_usd` (as published) and
`value_real_2023_usd`. Deflator: BLS CPI-U annual average, base 2023
(index 304.702); `real = nominal × 304.702 / CPI(year)`, with pinned indices
2000 172.2, 2019 255.657, 2024 313.689. Every income row names the deflator
and its index. Example: tract 17031060400 2000 SF3 median HH income 71,136
(1999 USD) → 125,872.71 (2023 USD). A nominal-only cross-decade series is
absent. ACS MOE columns ride every post-2009 estimate (1,224 ACS OK rows all
carry `estimate_moe`); decennial MOE stays blank, never zero/fabricated.

## 7. Boundary handling

ERA-SPLIT declared in `g1-boundary-crosswalk.md` (PA5-S2-A3 satisfied). No
crosswalk resolved → crosswalk rung EMPTY; no silent splicing, no tract-level
aggregation above published grain, no boundary equivalence asserted. See the
crosswalk record for the code-derivation rule (naming only) and the 204 class.

## 8. Determinism, fetch discipline, parent integrity

Two full rebuilds produced byte-identical panel shas
(507ca9d5…7999c, 0 drift); probe byte-stable, chunk-log unchanged gate→close.
Verifier `verify_g1.py` INDEPENDENT-PASS 16/16 (frozen shas, probe, 3,000-cell
universe, no duplicate/missing cell, grain, pinned geography, dual income
basis, ACS MOE, EMPTY reasons, chunk-log host lock, bounded retries).
Chunk-log: 649 rows = 215 CAPTURED + 290 EMPTY-204 + 108 FAILED-AFTER-3 +
36 FAILED; all attempts on `api.census.gov` only; retries bounded at 3;
20,066,843 bytes total; 0 foreign events; no countywide bulk. All 138 planned
ward-44 source bodies present.

## 9. Defect ledger and R-B3

1. Boundary vintages differ by decade — ERA-SPLIT panels, crosswalk EMPTY;
   no silent splicing (§7).
2. ACS MOE columns carried on every estimate post-2009; never dropped (§6).
3. 1990 tract income partially reconstructed in modern archives — not
   reconstructed here: 1990 API 404 measured, all 1990 cells reason-coded
   EMPTY:unreachable-1990.
4. Corrected fetch defect: the first bulk pass mis-sliced the tract code
   (`0310`/`0318` instead of `0604`/`0605`); the wrong-geography bodies were
   detected by a geography-field assertion BEFORE any derived row was built,
   discarded, and re-fetched with the corrected slice. Those 46 non-ward
   bodies are in the chunk-log as an honest record but 0 of their rows enter
   the panel; the builder excludes any geoid outside the pinned set.
5. 2000 tract codes are 4-digit; 8319/8320 return 204 (reason-coded, never
   remapped). 2010 SF1 lacks income/education; 2020 PL lacks tenure/income/
   education — declared EMPTY, never borrowed from ACS.
6. Income is nominal as published (1999/2019/2024 dollars) and explicitly
   deflated to 2023; no cross-decade nominal-only comparison asserted.
R-B3: facts only. No person names, identities, intent or beneficial-owner
language appear in any deliverable; all figures are counts, ratios, basis
labels, or reason codes. No causal or trend narrative (a later analysis
charge owns that). No git commit; no deletions of parent artifacts.

## 10. Acceptance falsifiers

- Probe precedes bulk, byte-stable: PASS — probe written/byte-stable before
  any bulk; all dispatchable rungs resolved first; 1990 declared unreachable.
- Conservation census: PASS — 3,000/3,000 expected cells, 0 silent/absent;
  every EMPTY reason-coded; 0 wrong-grain rows; 0 zero-dropped cells.
- Determinism: PASS — byte-identical re-runs, 0 sha drift.
- Chunk-log / host lock: PASS — sha recorded and unchanged at gate; 0 foreign
  events; one row per attempt; retries bounded at 3.
- Income real/nominal: PASS — dual basis on every income row, named deflator.
- MOE and denominators: PASS — ACS MOE carried; denominators cited per row.

T1 turns=78/100 proj≈82 (close), under cap 100; flash tier; write-first,
marker last. DONE-G1
