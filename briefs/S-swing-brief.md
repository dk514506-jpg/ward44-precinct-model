# BRIEF — MICRO-ANALYSIS: BCH->Millionaire-surcharge swing by precinct (W44)

## Inputs (pinned, verified — do NOT re-derive or re-download)
- tables/bch_2024_w44_post.csv (BCH Mar 2024 Yes/No per precinct, 2023-24 geometry)
- tables/referenda_2026_wide.csv (2026 measures; use yes_207/no_207 = Millionaires
  Surcharge advisory AND yes_203/no_203 = Cook County Millionaire Amendment, for contrast)
- tables/turnout_2026_precincts.csv (2026 turnout)
- ISBE 2024 GE file at verified/stage-2/E4-2024GE-isbe.csv for 2024 turnout context
  (precinct ballots cast, parse "Ward NN Precinct NN" -> ward_precinct 44001..44021;
  compute ballots-per-registered if registration present, else ballots)

## Method (exact)
1. Load all; join on ward_precinct (44001-44021).
2. Per precinct compute:
   - bch_yes_pct_2024 = yes/(yes+no)
   - sur_yes_pct_2026 = yes_207/(yes_207+no_207)
   - amend_yes_pct_2026 = yes_203/(yes_203+no_203)
   - swing = sur_yes_pct_2026 - bch_yes_pct_2024
   - turnout_2024_ballots (from E4), turnout_2026_ballots (from turnout file)
3. FLAG precincts 44004 and 44008: geometry recut between elections — mark swing
   values for them `APPROX (2025 recut)` in a flag column; do not adjust.
4. Output tables/swing_bch_to_surcharge.csv:
   ward_precinct, bch_yes_pct_2024, sur_yes_pct_2026, amend_yes_pct_2026,
   swing_sur_minus_bch, swing_amend_minus_bch, ballots_2024, ballots_2026, flag
5. Citywide/W44-level checks: report W44 aggregate Yes% for both elections.

## Deliverable
deliverables/S-swing-census.md: the ranked table (largest positive swing first),
summary stats (W44 aggregate swing, min/max precincts), the 44004/44008 caveat,
and sha256 of the CSV. Close marker last line: `SWING-OK`.
Max ~30 turns. Do not editorialize about campaigns; report numbers only.
