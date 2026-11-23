# S-SWING CENSUS — BCH (Mar 2024) → Millionaire Surcharge advisory (Nov 2026), Ward 44 precincts

STATUS: COMPLETE. 21/21 Ward 44 precincts joined across all four inputs; no gaps, no
backfills, no re-downloads. All figures MEASURED from pinned verified/tables inputs.
Machine-readable source of record: **`tables/swing_bch_to_surcharge.csv`** (21 rows).

Seat: S-swing (micro-analysis). Network: none. Inputs consumed as pinned:

| input | role |
|---|---|
| `tables/bch_2024_w44_post.csv` | BCH Yes/No per precinct (Mar 2024, 2023-24 geometry) |
| `tables/referenda_2026_wide.csv` | `yes_207/no_207` = Millionaires Surcharge advisory; `yes_203/no_203` = CC Millionaire Amendment |
| `tables/turnout_2026_precincts.csv` | 2026 ballots cast |
| `verified/stage-2/E4-2024GE-isbe.csv` | 2024 Nov GE ballots cast (`EISContestID=0` summary rows) |

---

## 1. Method

1. Join on `ward_precinct` ∈ 44001–44021. All four inputs yield exactly 21 W44 rows,
   21 distinct keys, zero duplicates; key set asserted equal to the full range.
2. Percentages are share-of-two-way: `yes/(yes+no)`. No allocation of undervotes.
3. `swing_sur_minus_bch = sur_yes_pct_2026 − bch_yes_pct_2024` (percentage points).
   `swing_amend_minus_bch` is the same against measure 203.
4. **2024 ballots cast** taken from E4 summary rows (`EISContestID=0`, `VoteCount`), not
   from the BCH table's `ballots` column. Verified control: for all **1,291** city
   precincts, the E4 summary `VoteCount` equals that precinct's total votes on the
   presidential contest *including* Under Votes and Over Votes (0 mismatches). The BCH
   table's `ballots`/`registered` columns are the **March 2024 primary** turnout, matching
   E3 (2024 GP) exactly on all 21 precincts — a different election, so not used for the
   2024 general-election turnout slot. Declared, not silently substituted.
5. Rows in the CSV are ordered by `ward_precinct` (stable join key, per charter rule 5);
   the ranking below is the swing ordering requested by the brief.

---

## 2. Ranked table — largest positive swing first

Yes% columns are share of two-way Yes/No. Swing in percentage points.

| rank | pct | BCH Yes% 2024 | Surcharge 207 Yes% 2026 | Amend 203 Yes% 2026 | swing sur−bch | swing amend−bch | ballots 2024 | ballots 2026 | flag |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 44004 | 38.26 | 77.32 | 75.17 | **+39.05** | +36.90 | 1649 | 1264 | APPROX (2025 recut) |
| 2 | 44002 | 34.83 | 69.80 | 67.34 | +34.97 | +32.52 | 1145 | 874 | |
| 3 | 44011 | 40.96 | 74.44 | 71.20 | +33.47 | +30.24 | 1285 | 982 | |
| 4 | 44020 | 51.09 | 81.57 | 78.83 | +30.48 | +27.74 | 1047 | 802 | |
| 5 | 44006 | 50.85 | 80.43 | 79.44 | +29.58 | +28.59 | 1295 | 983 | |
| 6 | 44010 | 46.78 | 74.92 | 73.49 | +28.14 | +26.71 | 1713 | 1299 | |
| 7 | 44014 | 53.62 | 81.49 | 78.81 | +27.88 | +25.19 | 1665 | 1210 | |
| 8 | 44016 | 46.43 | 74.10 | 70.87 | +27.66 | +24.44 | 1598 | 1288 | |
| 9 | 44017 | 53.29 | 80.37 | 80.29 | +27.08 | +27.00 | 1810 | 1435 | |
| 10 | 44018 | 53.35 | 80.07 | 78.48 | +26.72 | +25.12 | 1221 | 923 | |
| 11 | 44009 | 42.65 | 68.53 | 65.55 | +25.88 | +22.90 | 1754 | 1284 | |
| 12 | 44003 | 44.94 | 70.67 | 68.06 | +25.74 | +23.12 | 1238 | 870 | |
| 13 | 44019 | 49.25 | 74.96 | 73.46 | +25.71 | +24.21 | 1678 | 1245 | |
| 14 | 44013 | 57.37 | 82.84 | 82.75 | +25.47 | +25.37 | 1591 | 1228 | |
| 15 | 44012 | 51.32 | 76.73 | 75.75 | +25.41 | +24.44 | 1542 | 1272 | |
| 16 | 44005 | 62.03 | 84.19 | 82.97 | +22.16 | +20.95 | 1303 | 1091 | |
| 17 | 44015 | 56.61 | 78.27 | 75.99 | +21.66 | +19.39 | 1662 | 1269 | |
| 18 | 44021 | 59.13 | 79.81 | 79.23 | +20.68 | +20.10 | 1768 | 1312 | |
| 19 | 44001 | 62.82 | 82.17 | 80.72 | +19.36 | +17.90 | 1485 | 1178 | |
| 20 | 44007 | 64.69 | 83.04 | 83.50 | +18.34 | +18.81 | 1392 | 1067 | |
| 21 | 44008 | 64.32 | 72.29 | 69.73 | **+7.97** | +5.41 | 1412 | 1220 | APPROX (2025 recut) |

---

## 3. W44 aggregate (both elections)

Aggregates are pooled numerators over pooled two-way totals, not the mean of precinct shares.

| quantity | Yes | No | Yes% |
|---|---:|---:|---:|
| BCH, Mar 2024 | 5,484 | 5,207 | **51.30** |
| Surcharge advisory (207), Nov 2026 | 17,782 | 5,146 | **77.56** |
| CC Millionaire Amendment (203), Nov 2026 | 17,540 | 5,579 | **75.87** |

- **W44 aggregate swing, surcharge − BCH = +26.26 pts** (51.30 → 77.56).
- W44 aggregate swing, amendment − BCH = +24.57 pts.
- Cross-checks against the ledger headline: BCH 5,484/10,691 = 51.3%, 207 = 77.6%,
  203 = 75.9% — all reproduce exactly.
- Citywide context (same file, all 50 wards): 207 = 600,455/743,348 = 80.67%;
  203 = 597,426/747,704 = 79.90%. W44 sits **3.11 pts below** the city on 207 and
  4.03 pts below on 203. W44 carries 2.96% of citywide 207 Yes.

---

## 4. Summary statistics (21 precincts)

| statistic | swing sur−bch | swing amend−bch |
|---|---:|---:|
| minimum | +7.97 (44008) | +5.41 (44008) |
| maximum | +39.05 (44004) | +36.90 (44004) |
| mean (unweighted, precinct) | +25.88 | +24.15 |
| median | +25.88 | +24.44 |
| population sd | 6.33 | 6.14 |

Excluding the two recut precincts (n = 19): swing sur−bch ranges **+18.34 (44007) to
+34.97 (44002)**, mean +26.13.

- Correlation of swing with the 2024 BCH base: **r = −0.839** — the largest gains land in
  the precincts that were lowest on BCH in 2024.
- Correlation of 207 with 203 across precincts: **r = 0.987** — the two 2026 measures move
  together almost exactly; the swing difference between them is a level shift, not a
  reordering. 203 runs below 207 in 20 of 21 precincts; the sole exception is 44007
  (203 = 83.50 vs 207 = 83.04).
- Turnout: W44 ballots cast 31,253 (Nov 2024 GE) → 24,096 (2026), **−22.90%**, consistent
  with a midterm-to-presidential drop. The BCH contest itself sat on the March 2024
  primary ballot: 11,562 ballots, 10,691 votes on the question (92.5% roll-off-free).

---

## 5. Caveat — 44004 and 44008 (2025 recut)

Between the 2024 and 2026 elections these two precincts were redrawn. MEASURED in
`deliverables/S1-census.md` §M2: comparing per-record bounding boxes keyed by
`ward_preci` between the 2025 and 2023-24 geometry files, **12 precincts citywide change
geometry, including 44004 and 44008**. Ward 44 pct 4 bbox
(-87.63943, 41.93273, -87.63053, 41.93684) → (-87.64186, 41.93430, -87.63676, 41.93662);
pct 8 bbox (-87.64186, 41.93287, -87.63933, 41.93659) → (-87.64139, 41.93273, -87.63053,
41.93684). The same key therefore denotes different ground in the two years.

Per the brief, their swing values are **not adjusted**; they are marked
`APPROX (2025 recut)` in the `flag` column. Read them as indicative only. Note that they
occupy both ends of the ranking — 44004 is the maximum (+39.05) and 44008 the minimum
(+7.97) — so the recut affects both the top and bottom of the table, and the headline
spread is partly a geography artifact. The aggregate in §3 is unaffected as a pooled
Yes/No total, but it mixes two geographies.

**Additional declared data anomaly (not caused by this analysis, does not touch the swing
math).** In `tables/turnout_2026_precincts.csv`, 44008 reports `registered` = 736 against
`ballots` = 1,220 (ratio 1.658) — ballots exceed registrants, which is not physically
possible. Its 2024 registration was 1,483, yet the 2025 recut moved territory *into* pct 8
(bbox gains the eastern extent to -87.63053), so a fall to 736 is also directionally
wrong; the precinct's 1,220 ballots and its 1,153 votes on measure 203 are internally
consistent with neighbors. The registration slot for 44008 is treated as unreliable.
Registration is not an input to any percentage or swing above. 44004's registration moved
1,827 → 1,613, which *is* consistent with losing its eastern territory to pct 8.

---

## 6. Artifact

`tables/swing_bch_to_surcharge.csv` — 21 rows + header, columns:

```
ward_precinct, bch_yes_pct_2024, sur_yes_pct_2026, amend_yes_pct_2026,
swing_sur_minus_bch, swing_amend_minus_bch, ballots_2024, ballots_2026, flag
```

`sha256 = c2734142ca1e738907950cc4a2355c8a4a3885a2081418f451ddd41ca79b92cf`

Percentages rounded to 2 dp; swings computed from unrounded shares then rounded (max
observed rounding drift ±0.01 pt against the displayed columns).

SWING-OK
