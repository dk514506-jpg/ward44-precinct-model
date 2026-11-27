# T13-G stability verdict — as-of situs geography vs the 2026 snapshot

This document states **count / lag / match** facts only. It is the input a
principal-gated memo amendment would cite to retire or retain the [SS]
(situs-snapshot) caveat. **No memo edit is made under this charge.**

## Question
the T13R bridge placements — do they survive when each permit is matched against the stage-8 pin's situs address AS OF the permit issue year (tax_year = max{year ≤ issue_year}), instead of the 2026/latest snapshot?

## Inputs (all sha-verified before computation)
- raw-rows.jsonl.gz `5b584eb13969b194b0af3eba19120f16e4a8f34ebff2ff875b8fa8dd32deb844` — 457565 rows, tax_year 1999–2026.
- permits-ward44-v2.csv `def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329` (18,336 rows).
- tables/w44_parcels_stage8.csv `24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3`.
- T13R snapshot outputs byte-unchanged (28 parent files sha-checked vs wave-manifest, 0 mismatches).
- Declared FACT: the frozen cache's tax_year range is 1999–2026, not the charge's "2006–2026"; the cache governs.

## As-of placement census (650 token-less wrecking permit-type rows)
| match_status | n | share |
|---|---|---|
| PLACED-ASOF | 369 | 0.567692 |
| AMBIGUOUS-ADDRESS-MULTI-PIN10 | 9 | 0.013846 |
| AMBIGUOUS-PIN10-PRECINCT-COLLISION | 0 | 0.000000 |
| BRIDGE-PIN10-NOT-IN-STAGE8 | 0 | 0.000000 |
| ADDRESS-NO-BRIDGE-HIT | 272 | 0.418462 |
| NO-ADDRESS-TOKEN | 0 | 0.000000 |
| NORMALIZATION-NOT-COVERED | 0 | 0.000000 |
| PRE-SOURCE-ERA | 0 | 0.000000 |
| TOTAL | 650 | 1.000000 |

- PRE-SOURCE-ERA (issue_year < earliest available tax_year 1999) = 0.
- Declared pre-2006 fallback (earliest available tax_year) usage = 0 (no token-less wrecking permit predates 2006; min issue year = 2006).

## Delta vs T13R 2026-snapshot placement
| bucket | n |
|---|---|
| placed-both | 338 |
| placed-2026-only | 171 |
| placed-asof-only | 31 |
| unplaced-both | 110 |
| **partition total** | **650** |

- Placed (T13R snapshot): **509** → Placed (as-of): **369** → placed-total delta **-140**.
- Among placed-both, pin10 moved between snapshot and as-of: **0**.

## Drift attribution (counts)
- Lost placements (placed-2026-only = 171):
  - address-or-key-absent-at-asof-year = 1
  - no-asof-row-for-pin-at-issue-year = 170
- Gained placements (placed-asof-only = 31):
  - address-or-key-absent-in-snapshot = 23
  - snapshot-ambiguous-multi-pin10 = 8

`no-asof-row-for-pin-at-issue-year` = the mirrored stage-8 pin10 has NO raw address row at any tax_year ≤ the permit's issue year in the frozen cache (defect ledger 2: a source-coverage limitation, not an address change). This class accounts for 170 of the 171 lost placements.

## Match lag (placed-as-of rows: issue_year − matched_tax_year)
| lag (years) | n |
|---|---|
| 0 | 364 |
| 1 | 4 |
| 4 | 1 |

Forward-dated placements (matched tax_year > issue_year): **0** (as-of rule selects max{year ≤ issue_year}; fallback, the only forward-dating path, usage 0).

## Drift by issue year
| year | total | placed_t13r | placed_asof | both | 2026-only | asof-only | unplaced-both |
|---|---|---|---|---|---|---|---|
| 2006 | 68 | 55 | 20 | 19 | 36 | 1 | 12 |
| 2007 | 41 | 36 | 22 | 22 | 14 | 0 | 5 |
| 2008 | 46 | 39 | 22 | 21 | 18 | 1 | 6 |
| 2009 | 14 | 11 | 8 | 8 | 3 | 0 | 3 |
| 2010 | 16 | 13 | 11 | 11 | 2 | 0 | 3 |
| 2011 | 16 | 14 | 7 | 7 | 7 | 0 | 2 |
| 2012 | 39 | 35 | 18 | 18 | 17 | 0 | 4 |
| 2013 | 39 | 34 | 22 | 22 | 12 | 0 | 5 |
| 2014 | 54 | 44 | 28 | 27 | 17 | 1 | 9 |
| 2015 | 46 | 35 | 17 | 17 | 18 | 0 | 11 |
| 2016 | 36 | 26 | 10 | 10 | 16 | 0 | 10 |
| 2017 | 18 | 15 | 12 | 11 | 4 | 1 | 2 |
| 2018 | 33 | 25 | 21 | 21 | 4 | 0 | 8 |
| 2019 | 41 | 24 | 25 | 22 | 2 | 3 | 14 |
| 2020 | 22 | 18 | 21 | 18 | 0 | 3 | 1 |
| 2021 | 24 | 17 | 22 | 17 | 0 | 5 | 2 |
| 2022 | 11 | 7 | 9 | 6 | 1 | 3 | 1 |
| 2023 | 26 | 12 | 21 | 12 | 0 | 9 | 5 |
| 2024 | 14 | 9 | 13 | 9 | 0 | 4 | 1 |
| 2025 | 16 | 16 | 16 | 16 | 0 | 0 | 0 |
| 2026 | 30 | 24 | 24 | 24 | 0 | 0 | 6 |

## Verdict
Pre-registered rule: **STABLE** iff placed-both = 509 AND placed-2026-only = 0 AND placed-asof-only = 0 (placed-total delta 0); otherwise **DRIFTED**.

**Verdict: DRIFTED.** placed-both = 338 of 509; placed-2026-only = 171; placed-asof-only = 31; placed-total delta = -140.

Consequence for the [SS] caveat (facts): the as-of test does NOT reproduce the 2026 placements. 170 of the 171 lost placements are the source-coverage class above, so the difference is not demonstrated to be address change. Under the pre-registered rule the caveat is **RETAINED**; the frozen cache's per-parcel historical address coverage is a declared OPEN. No memo edit under this charge.

## Reproducibility
- Determinism: two full builds byte-identical (2/2 CSV shas equal).
- Independent pass (separate implementation, inverse key→(pin,year) index + bisect): census, placed set, delta buckets all 0 mismatches.
- Outputs: t13g-asof-placement-census.csv, t13g-delta-vs-t13r.csv, this verdict. Build: build_t13g_analysis.py; independent: verify_t13g_independent.py.
