# Close — T13-G as-of-situs analysis leg

status: IN PROGRESS
seat: T13-G (analysis leg; single station; all inputs gated)
charge: attribution/CHARGE-ATTR-T13G-ASOFSITUS-v1.md
charge_sha256: c97759918f675b242f6b09d7dcdec99afb9213c2815f8387349c22be3030e41d
charge_sha16_pin: c97759918f675b24 (MATCH — verified first action)
lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

This is a TEST layer over T13-R/T13-B: it does not amend or reclassify any
parent artifact. T13R/T13B/T13F/MEMO-T13M stay byte-unchanged and authoritative.

## Gate verification
- charge sha256 `c97759918f675b242f6b09d7dcdec99afb9213c2815f8387349c22be3030e41d`; sha16 `c97759918f675b24` MATCH (first action). NOTE: the brief's charge path doubled a directory (`attribution/attribution/…`); the file resides at `attribution/CHARGE-ATTR-T13G-ASOFSITUS-v1.md`.
- Frozen input 1 `attribution/captures/assessor-parcel-addresses-v1/raw-rows.jsonl.gz` sha256 `5b584eb13969b194b0af3eba19120f16e4a8f34ebff2ff875b8fa8dd32deb844`, 457,565 rows (matches recorded count). NOT-DONE guard not triggered.
- Frozen input 2 `parcel-addresses-stage8.csv` sha256 `95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b` MATCH.
- Frozen input 3 `permits-ward44-v2.csv` sha256 `def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329` MATCH (18,336 rows).
- Frozen input 5 `tables/w44_parcels_stage8.csv` sha256 `24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3` MATCH.
- Frozen input 4 `analysis/t13r-pin-placement/` outputs: verified byte-unchanged against wave-manifest rows T13R-* (governing; see Determinism/PINS). All parent artifacts left byte-unchanged.
- DECLARED FACT (cache governs): the raw cache's `year` range is **1999–2026**, not the charge's "2006–2026". This is why the pre-source-era and pre-2006 fallback classes are empty (below).

## Declared conventions (BEFORE computation)
- NORMALIZATION GOVERNANCE: the T13R declared tables are reused VERBATIM — `canonical_from_full`, `canonical_from_parts`, `norm_tokens`, `DIRECTIONAL`, `SUFFIX`, `UNIT_DESIGNATORS`, punctuation/unit rules, exact-normalized-string join. No normalization change is permitted (defect ledger 3); a changed rule would break delta comparability.
- PERMIT UNIVERSE: the 650 token-less wrecking permit-type rows = `permit_type == "PERMIT - WRECKING/DEMOLITION"` AND zero 10-digit PIN10 tokens in `pin_list` — the identical filter T13R used. No row added or removed.
- AS-OF SELECTION RULE: for a permit with integer issue_year Y, for each stage-8 pin10 p, chosen_tax_year(p,Y) = max{tax_year : tax_year ≤ Y and p has ≥1 raw row at tax_year}. If p has no tax_year ≤ Y, p contributes no as-of row for Y. The as-of bridge for Y = {canonical_key(prop_address_full) → pin10} over every row at chosen_tax_year(p,Y) across all p; every distinct address at the chosen year is kept (corner parcels not dropped).
- JOIN LAW: exact-normalized-string equality only. No fuzzy matching, no geocoding, no coordinate inference. Identical to T13R.
- STATUS TAXONOMY (as-of): PLACED-ASOF (exactly one pin10 hit whose stage-8 rows carry exactly one precinct); AMBIGUOUS-ADDRESS-MULTI-PIN10 (key hits >1 pin10); AMBIGUOUS-PIN10-PRECINCT-COLLISION (hit pin10 carries >1 precinct); BRIDGE-PIN10-NOT-IN-STAGE8 (hit pin10 not in the stage-8 table); ADDRESS-NO-BRIDGE-HIT; NO-ADDRESS-TOKEN; NORMALIZATION-NOT-COVERED. Sum must equal 650.
- PRE-SOURCE-ERA / FALLBACK: global earliest available tax_year in the frozen cache = **1999**. Permits with issue_year < 1999 → PRE-SOURCE-ERA (counted, never force-placed). Declared fallback = earliest available tax_year for pre-2006 issues; its usage is counted separately. Because every token-less wrecking permit is issued 2006–2026, BOTH classes are **0** — declared here before computing.
- FORWARD-DATING: none. chosen_tax_year = max{year ≤ Y} guarantees matched_tax_year ≤ issue_year for every placed row. A fallback (which alone could forward-date) applies only to issue_year < 1999 and is counted (0). FALSIFIER: any placed row with matched_tax_year > issue_year outside the counted fallback.
- DELTA BUCKETS (2×2 over the 650): placed-both = PLACED in T13R-snapshot AND PLACED-ASOF; placed-2026-only = T13R-placed but not as-of-placed; placed-asof-only = as-of-placed but not T13R-placed; unplaced-both = neither. "Placed" means PLACED-ADDRESS-BRIDGE (T13R) / PLACED-ASOF (T13G). The four buckets must partition 650 with no gap or double-count.
- STABILITY RULE (pre-registered): **STABLE** iff placed-both = 509 (every T13R placement reproduces as-of) AND placed-2026-only = 0 AND placed-asof-only = 0, i.e., the placed-total delta is exactly 0. **DRIFTED** otherwise, reported with the split and the net placed-total delta.
- DETERMINISM: build run twice; every output csv sha must match (falsifier: sha drift).
- FACTS ONLY: counts, lags, matches; no inference language.

## Analysis outputs
Three pre-registered outputs under `attribution/analysis/t13g-asofsitus/`:

1. `t13g-asof-placement-census.csv` (10 data rows incl. TOTAL; sha `1be40c28e2f0891823cd634e9b12f5799006387ea9796dae67603954a646091a`) — as-of match census over the 650 token-less wrecking permit-type rows: **PLACED-ASOF 369**, AMBIGUOUS-ADDRESS-MULTI-PIN10 9, ADDRESS-NO-BRIDGE-HIT 272, all other classes 0, TOTAL 650.
2. `t13g-delta-vs-t13r.csv` (658 rows = 650 PERMIT + 4 BUCKET + 4 TOTAL; sha `9a288fde72d7c4ededf16c154106916bc0139f362ba0e29de86a83774efad33f`) — per-permit rows carry t13r_status / asof_status / both pins / delta_bucket; bucket rows: **placed-both 338, placed-2026-only 171, placed-asof-only 31, unplaced-both 110** (sum 650); total rows: placed T13R 509 → placed as-of 369, placed-total delta **−140**.
3. `t13g-stability-verdict.md` (99 lines; sha `b1d5640750ab07a011cfe610219bc7cc3f7023579ec7983048a4056f2446e1f4`) — STABLE/DRIFTED verdict with the numbers.

Method facts:
- As-of selection: for a permit issue year Y, each stage-8 pin10 contributes its rows at `max{tax_year ≤ Y}`; exact-normalized-string join; T13R normalization tables reused verbatim.
- Provenance check: the as-of bridge at the latest year (2026) is asserted identical to the T13R snapshot bridge inside the build (passed).
- Census sums to 650; delta buckets partition 650 (338+171+31+110).

Result: **DRIFTED**, net placed-total −140. Drift attribution — lost (placed-2026-only 171): **170** `no-asof-row-for-pin-at-issue-year` (the mirrored stage-8 pin10 has no raw address row at any tax_year ≤ the permit's issue year — a source-coverage limitation, defect ledger 2), 1 address/key-absent-at-as-of-year. Gained (placed-asof-only 31): 23 address/key-absent-in-snapshot, 8 snapshot-ambiguous-multi-pin10 resolved as-of. Match lag on placed rows: 364 lag 0, 4 lag 1, 1 lag 4. pin10 moved among placed-both: 0. Forward-dated: 0. PRE-SOURCE-ERA: 0; declared fallback usage: 0.

## Acceptance (falsifier each)
- [x] Independent pass reproduces the as-of census with 0 mismatches. `verify_t13g_independent.py` uses a separate implementation (inverse `key → {(pin10, year)}` index + `bisect` over per-pin years, independently re-implemented normalization): census equal, placed set symmetric-difference 0 (369 = 369), delta buckets 0 mismatches. VERDICT PASS.
- [x] Determinism byte-identical re-runs. FALSIFIER (sha drift): two full builds produced identical shas for both CSVs (`1be40c28…091a`, `9a288fde…d33f`); drift 0.
- [x] Census sums reconcile to 650 under the as-of rules; delta rows partition the 650 (338+171+31+110 = 650) with no gap or double-count. FALSIFIER (a gap): not triggered.
- [x] No row placed on a forward-dated situs. Every placed row has matched_tax_year ≤ issue_year (selection `max{year ≤ Y}`); the only forward-dating path (fallback) usage is 0. FALSIFIER: not triggered.

## Determinism
| output | sha256 | data rows |
|---|---|---|
| `t13g-asof-placement-census.csv` | 1be40c28e2f0891823cd634e9b12f5799006387ea9796dae67603954a646091a | 10 |
| `t13g-delta-vs-t13r.csv` | 9a288fde72d7c4ededf16c154106916bc0139f362ba0e29de86a83774efad33f | 658 |
| `t13g-stability-verdict.md` | b1d5640750ab07a011cfe610219bc7cc3f7023579ec7983048a4056f2446e1f4 | 99 |
| `build_t13g_analysis.py` | 1a0835d660254d96f060b4b86ccbadb45bdd4316b4a393bbe709c7a9d873256a | 468 |
| `verify_t13g_independent.py` | 81f9c31d28e8663d69dbe86e5357fe6726b9af2f204b7a11fd607065b36bdd8a | 195 |

- Two-run determinism: `sha256sum t13g-*.csv` before/after a full re-run → `diff` empty (byte-identical).
- Independent pandas-equivalent pass: separate stdlib implementation, 0 mismatches (above).
- Parent integrity: 28 T13A/T13B/T13F/T13R files sha-checked against `wave-manifest.csv` rows → 0 mismatches; no tracked parent artifact edited (`git status` shows only `wave-manifest.csv` + `ledger.md` appended rows, which are this seat's own manifest/ledger writes plus pre-existing T13L/T13N seat rows; MEMO-T13M untouched).

## PINS reconciliation
- Metering (cap 70): `T1 turns=4/70 proj=6` (post-gate verification, pre-conventions); `T1 turns=11/70 proj=16` (post-conventions, pre-build); `T1 turns=18/70 proj=26` (post-build + determinism + independent pass); `T1 turns=23/70 proj=34` (close). Peak projection 34 < 70; no forced write-first cutoff, no silent breach.
- Read-ordering: charge + wave-manifest + T13R close + T13R build/normalization-rules + T13R charge read before the raw permit/assessor corpora; raw cache read only after metadata/year probes. `register.csv` never read. The raw cache was read by the build harness, by the independent verifier (required for an independent pass), and by two small sample-inspection probes — each a distinct program/purpose; no within-harness redundant re-read and no file re-read for the same purpose.
- Batching: input-sha batch (3 shas + dir listing), analysis-input batch (build script + rules + T13R charge), determinism+verify batch, parent-integrity+git batch, session-cost+script-sha batch.
- Write-first: close skeleton written before deep corpus reads; sections appended as completed; completion marker last.
- Tiering/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
- Cost accounting: session persisted (no `--no-session`); session ledger `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/9729dc1b-7d0d-4233-b3ce-abe08bf396cb.jsonl`: 25 `usage.costUsd` records, sum `0.041740902` USD, last record `0.001778268` USD (measured at close-authoring time). No estimated cost.
- Continuation: not needed; no cap death.

## Completion
ANALYSIS-CLEAN — DONE-T13G
