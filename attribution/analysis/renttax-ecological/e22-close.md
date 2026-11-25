# E22 — rent/tax ecological block-group close

## A0 baseline (first file action; recorded before any deliverable was written)

- `recorded_at`: 2026-11-25
- `charge_id`: CHARGE-ATTR-ANA-E22-RENTTAX-ECOLOGICAL-v1
- git HEAD: `e58a8adc9c67d12034428f951021f64b9a7c09d3`
- interpreter: `~/miniconda/bin/python` — Python 3.13.13, numpy 2.5.1,
  statsmodels PRESENT (module discovery probe), scipy present via statsmodels.
- `git status --short` at A0 (verbatim):

```
?? $COMMANDCODE_SCRATCHPAD/
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ANA-E22.log
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-D2EXTRACT.log
?? logs/CAP-D2EXTRACTb.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/CAP-PORTGEOb.log
?? logs/CAP-PORTGEOd.log
?? logs/CAP-PORTGEOe.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

Input verification (SHA-256 full, row count, pin source):

| input | rows | sha256 | pin source |
|---|---:|---|---|
| `dossier-2e/dossier-work/d-ownership/appeal_reductions.csv` | 405,582 | `525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691` | LINKAGE-GRAPH INPUTS `525c5ef3…`; E21 close |
| `attribution/analysis/portfolio-geography/pip_audit.csv` | 4,042 | `0cddeea38ef22e5df8d20e40fb8585691c41b4504fc45a8b0673d7f61831d9ae` | charge path; E21 close |
| `attribution/captures/e13-reschar-ward-universe.csv` | 83,588 | `84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662` | charge path; E19 build script |
| `attribution/captures/e14-commval-ward-universe.csv` | 1,553 | `439ddeba08c538660904e979772f4dd0158a1f9a4bb672008c71f33bc3b87211` | charge path; A0 measured |
| `attribution/analysis/cluster-portfolio/pin10_cluster_map.csv` | 5,133 | `e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce` | E21 close (pin→cluster chain) |
| `verified/stage-1/M5-census-blocks-2020.csv` | 38,784 | `fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278` | `manifests/stage-1-manifest.md` item M5 (no sha printed there; A0 measured) |
| `attribution/analysis/portfolio-geography/precinct_rollup.csv` | 1,291 | `6e3e0c235a7479a1ee69d671cf6fbc11e35a8e58a06e13703c8c9449cd1e480c` | `source_manifest.csv` PORTGEO-CAP; E21 close |

ACS gated stage-4 block-group JSON (23 files; `B25064_001E` = median gross
rent). SHA-256 verified at A0 against `verified/stage-4/` disk state; the
stage-4 manifest names the 23 tract files but prints no per-file digests,
so these digests are A0-measured and re-checked by the builder on every run.

| file | sha256 |
|---|---|
| `acs_17031060400.json` | `a9475492401e5a3ffeca76a7037cd5028567b294fc8bb333cdb3f27ef6905214` |
| `acs_17031060500.json` | `67f65e3b9ddff6e4151b90f14dd1274f17a31a94140f4f9d90665841bdba1f98` |
| `acs_17031061000.json` | `5e9ee3d42ae7b6df031b600f8a19fa8987ff47ab5dbc6de89169f7e677777d86` |
| `acs_17031061100.json` | `244fc4a4f0227fa6ba30c1620bc7713122e2cf5f9fd5851c2fd6202e57a03fcf` |
| `acs_17031061200.json` | `cad796e5fbd2f3db5a272252fd978937b9720cc3393cd479b44209b8bb54df61` |
| `acs_17031061500.json` | `e0076ec708be844b45f400d54f450c7711fd68f9d2f0fe05848c7b2782af3584` |
| `acs_17031061901.json` | `49be9d6737156712c12e8d75e5c8226e5f7ada22510c8f4232df0d617ab467c4` |
| `acs_17031061902.json` | `1d0491dbf188976137be82bb6238feb71632cbb37848f285e428c0fa9b3f3172` |
| `acs_17031062000.json` | `e392cdec249fe31a2ed2d602c039c4ae95fdf8a14e5771ec1dbd3354a417ff4e` |
| `acs_17031062100.json` | `b337eedd94cb8f136c11edeff126a4edf0339847d0be76d752767c3e68e97300` |
| `acs_17031062200.json` | `36b9a8eb8761fd3e073e9e971c3180311c9700ee68d6a2041051885b984e09c9` |
| `acs_17031062300.json` | `d78f821ea3c6b1d59673e9e578b8b3ab911c0a87430525c3a97f0448b60a096b` |
| `acs_17031062400.json` | `fc4833666c9aa7957f46520886aa9e84bf4322cd371b2e5f284af22978211ba6` |
| `acs_17031062900.json` | `151bc3320bda784f3950b3a71c6a62f0504efed66ba25538fbd17a9876f2fa32` |
| `acs_17031063000.json` | `b8fa28b4cf6632267138201d34c4f883dfce9c787b51e5da2e723811f2dedda8` |
| `acs_17031063100.json` | `b1196c588122c5dc097e7d4ad1274fcb4ca7d9356c94348c78f82689252a1181` |
| `acs_17031063200.json` | `c71882040fccddab0086093c5dc7bbe723a8d089a79319a9bb05810c86a3594b` |
| `acs_17031063301.json` | `925241be6e789dda28958d30a771d87f921edd75c5664228e79a8145238fab3e` |
| `acs_17031063302.json` | `064a57325a865f5b4a1f0ba6c69e44f63303c47cd749e44d46d050e26d043e01` |
| `acs_17031063303.json` | `b26103a5aae07433389e0d34be94c998a936c22677c56eea248a6e826bf36bac` |
| `acs_17031063400.json` | `b75eedf6294a23c0e1663fd53e59c19d4eed11e209d0580325655695496ee235` |
| `acs_17031831900.json` | `257206b9e55d38e739ca8bb04371eb65580a8cd38a6bc78b222a3cb26182dc9a` |
| `acs_17031832000.json` | `96700327c2fd6d4531547a8d0dd67abd8dd0979be630e964b196737635be5382` |

- No STOP condition fired. A0 → method note → build.

## ECOLOGICAL-ASSOCIATION wall (verbatim)

a block-group correlation is not evidence about any individual landlord

ECOLOGICAL-ASSOCIATION ONLY — no causal language anywhere in outputs; no
landlord-level claims; per-landlord rent behavior is NOT testable from public
data (declared limit, printed in the close); no git commits; no deletions;
off-manifest findings REPORTED.

## Join keys and computing rules (pinned)

- Appeal events: `stage=CERTIFIED` rows of `appeal_reductions.csv` (135,194
  rows). Per event: appeal success = `certified_value_sum < mailed_value_sum`;
  mailed-to-certified ratio = `mailed_value_sum / certified_value_sum`;
  effective-rate proxy = `reduction_dollars / certified_value_sum`; certified
  value = `certified_value_sum`. Per-pin means of those event measures are the
  parcel inputs; per block group the panel prints their mean and the share of
  parcels with appeal success.
- `pin10` -> `cluster_id` via `pin10_cluster_map.csv` (all 5,133 certified
  pins present) -> `pip_audit.csv` BY `cluster_id` (that file has no `pin10`
  column). `approx_boundary=TRUE` is carried per pin from its cluster and
  printed as `n_approx_parcels`; `EXCLUDING_APPROX` removes those pins only.
  Ward status is `precinct_rollup.csv` `in_ward44=TRUE` on the cluster's
  precinct; `CITYWIDE_IN_UNIVERSE` keeps every assigned pin.
- Block-group assignment: cluster `lon`/`lat` from `pip_audit.csv` placed in
  the gated 2020 census-block polygons (`verified/stage-1/M5-census-blocks-2020.csv`,
  WKT parsed, STRtree candidate filter, `block_full[:12]` = block-group
  geoid). Ties, if any, resolve by ascending geoid. Only geoids present in
  the 23 gated stage-4 ACS files enter the panel; all other outcomes are
  counted as structural absences below. The coordinates are cluster/address
  coordinates, not parcel centroids; the assignment is cluster-level and is
  carried to the pins in that cluster. This is an additional ecological
  layer, not a parcel-location measurement.
- ACS rent: `B25064_001E` read directly from the 23 gated `acs_*.json` files;
  53 block groups, 2 suppressed values (`-666666666`) read as BLANK, never
  zero-filled.
- Controls: `e13-reschar-ward-universe.csv` by `pin[:10]`, latest `year`,
  then lowest `card`, then lowest `row_id`; building age = `2024 - char_yrblt`
  with `char_yrblt <= 0` or blank read as BLANK. `e14-commval-ward-universe.csv`
  by the first ten digits of `keypin`, latest year with nonblank
  `finalmarketvalue`. Class shares use exact class codes 211, 295, 212, 206
  plus `class_share_other`; `class_share_other` is omitted from OLS as the
  reference share (the shares sum to one and a constant is included).
- OLS: statsmodels `OLS` with intercept, complete-case rows only, formula
  `rent ~ mean_certified_value + mean_age + class_share_211 +
  class_share_295 + class_share_212 + class_share_206 + OUTCOME`, where
  OUTCOME is `appeal_success_rate` in `OUTCOME_APPEAL_SUCCESS` and
  `mean_effective_rate` in `OUTCOME_EFFECTIVE_RATE`. Coefficients, standard
  errors, t values, p values, n and R-squared are printed verbatim in
  `e22-ols.csv`. Pearson and Spearman statistics include p values and n;
  `CERTIFIED_VALUE` is printed first in every correlation block.

## Measured results

- Certified events 135,194; assigned block-group parcels 2,856, of which
  2,849 are ward-44-assigned and 744 carry `APPROX-BOUNDARY`.
- Panel: 196 rows = 49 block groups x 2 variants x 2 boundary modes; 4 rows
  carry BLANK rent. Correlations 24 rows; OLS 64 rows; sensitivity 44 rows.

Correlations (r, p, n | rho, p, n), CERTIFIED_VALUE printed first:

| variant | mode | metric | Pearson | Spearman |
|---|---|---|---|---|
| WARD44_ONLY | INCLUDING_APPROX | CERTIFIED_VALUE | -0.3508376064, 0.0573168079, 30 | -0.39621802, 0.0301924629, 30 |
| WARD44_ONLY | INCLUDING_APPROX | APPEAL_SUCCESS | 0.2187629721, 0.1269309661, 50 | 0.281351293, 0.0477801476, 50 |
| WARD44_ONLY | INCLUDING_APPROX | EFFECTIVE_RATE | 0.0897136886, 0.5355357483, 50 | 0.239141396, 0.094409761, 50 |
| WARD44_ONLY | EXCLUDING_APPROX | CERTIFIED_VALUE | -0.3740772509, 0.1146160128, 19 | -0.3877192982, 0.100965151, 19 |
| WARD44_ONLY | EXCLUDING_APPROX | APPEAL_SUCCESS | 0.2800203423, 0.0624568408, 45 | 0.2888859615, 0.0542756225, 45 |
| WARD44_ONLY | EXCLUDING_APPROX | EFFECTIVE_RATE | 0.1125611917, 0.4616213511, 45 | 0.0457180501, 0.765541548, 45 |
| CITYWIDE_IN_UNIVERSE | INCLUDING_APPROX | CERTIFIED_VALUE | -0.3508376064, 0.0573168079, 30 | -0.39621802, 0.0301924629, 30 |
| CITYWIDE_IN_UNIVERSE | INCLUDING_APPROX | APPEAL_SUCCESS | 0.2416997568, 0.0875015801, 51 | 0.3038982783, 0.030156643, 51 |
| CITYWIDE_IN_UNIVERSE | INCLUDING_APPROX | EFFECTIVE_RATE | 0.0857513369, 0.549633794, 51 | 0.2273354601, 0.108639918, 51 |
| CITYWIDE_IN_UNIVERSE | EXCLUDING_APPROX | CERTIFIED_VALUE | -0.3740772509, 0.1146160128, 19 | -0.3877192982, 0.100965151, 19 |
| CITYWIDE_IN_UNIVERSE | EXCLUDING_APPROX | APPEAL_SUCCESS | 0.2965190071, 0.0453928332, 46 | 0.3149130387, 0.0330372214, 46 |
| CITYWIDE_IN_UNIVERSE | EXCLUDING_APPROX | EFFECTIVE_RATE | 0.1095739816, 0.468512381, 46 | 0.0511255011, 0.7357942371, 46 |

OLS focal terms (coefficient, SE, p; n and R-squared share the row):

| variant | mode | model | term | coefficient | SE | p | n | R^2 |
|---|---|---|---|---:|---:|---:|---:|---:|
| WARD44_ONLY | INCLUDING_APPROX | OUTCOME_APPEAL_SUCCESS | appeal_success_rate | -42.0976494668 | 2878.4756441374 | 0.9884631912 | 30 | 0.5609602134 |
| WARD44_ONLY | INCLUDING_APPROX | OUTCOME_EFFECTIVE_RATE | mean_effective_rate | 4.1142943501 | 3.3923330709 | 0.2380609884 | 30 | 0.5884710667 |
| WARD44_ONLY | EXCLUDING_APPROX | OUTCOME_APPEAL_SUCCESS | appeal_success_rate | — see `e22-ols.csv` | — | — | 19 | 0.4344808254 |
| WARD44_ONLY | EXCLUDING_APPROX | OUTCOME_EFFECTIVE_RATE | mean_effective_rate | 20.4337057128 | 37.1204974965 | 0.5929999379 | 19 | 0.4344808254 |
| CITYWIDE_IN_UNIVERSE | INCLUDING_APPROX | OUTCOME_APPEAL_SUCCESS | appeal_success_rate | -42.0976494668 | 2878.4756441374 | 0.9884631912 | 30 | 0.5609602134 |
| CITYWIDE_IN_UNIVERSE | INCLUDING_APPROX | OUTCOME_EFFECTIVE_RATE | mean_effective_rate | 4.1142943501 | 3.3923330709 | 0.2380609884 | 30 | 0.5884710667 |
| CITYWIDE_IN_UNIVERSE | EXCLUDING_APPROX | OUTCOME_APPEAL_SUCCESS | appeal_success_rate | — see `e22-ols.csv` | — | — | 19 | 0.4344808254 |
| CITYWIDE_IN_UNIVERSE | EXCLUDING_APPROX | OUTCOME_EFFECTIVE_RATE | mean_effective_rate | 20.4337057128 | 37.1204974965 | 0.5929999379 | 19 | 0.4344808254 |

The full coefficient and standard-error set for every term, including the
constant, value control, age and all class shares, is in `e22-ols.csv`.
All complete OLS cases in both variants lie in ward-44-assigned block
groups, so the citywide and ward-44 OLS rows coincide at n=30 (including)
and n=19 (excluding); this is a measured complete-case overlap, not a
filtering decision.

Sensitivity (APPROX-BOUNDARY excluded vs included): Pearson rent vs appeal
success changes 0.2187629721 -> 0.2800203423 (n 50 -> 45) in ward-44 and
0.2416997568 -> 0.2965190071 (n 51 -> 46) citywide; Pearson rent vs
certified value changes -0.3508376064 -> -0.3740772509 (n 30 -> 19) in both
variants. Every correlation and OLS term is emitted in both modes in
`e22-sensitivity.csv` with its own n.

## BLANK buckets (AMENDMENT-1 A6)

BLANK values are counted per column and excluded from that column's
statistics; never zero-filled, never silently dropped. Structural absences
are declared, not interpolated.

| column / condition | BLANK count | basis |
|---|---:|---|
| certified (`certified_value_sum`) | 0 | 135,194 CERTIFIED event rows |
| mailed (`mailed_value_sum`) | 0 | 135,194 CERTIFIED event rows |
| certified dollars (`reduction_dollars`) | 0 | 135,194 CERTIFIED event rows |
| ACS median gross rent (suppressed) | 2 | 53 block groups; `-666666666` read BLANK |
| parcel rent assignment | 77 | parcels in suppressed-rent block groups |
| parcel mailed-to-certified ratio | 2 | no valid certified/mailed pair |
| parcel effective-rate proxy | 2 | no valid certified/dollar pair |
| event ratio denominator zero | 5,817 | round-level undefined ratio |
| event effective-rate denominator zero | 5,817 | round-level undefined proxy |
| cluster coordinates | 140 | `pip_audit.csv` clusters with no lon/lat |
| cluster no polygon hit | 618 | clusters outside gated block polygons |
| cluster outside ACS block groups | 664 | polygon hit outside the 23 ACS tracts |
| pin without block group | 2,277 | pins excluded from panel, counted here |
| building age | 983 | assigned parcels with blank/nonpositive `char_yrblt` |
| class | 983 | assigned parcels with blank class |
| char_apts | 1,007 | assigned parcels with blank `char_apts` |
| finalmarketvalue (source rows) | 84 | 1,553 e14 rows with blank value |
| market value (assigned parcels) | 2,711 | assigned parcels with no e14 value |

## Confound statement

assessments positively track value — the confound lives in the post-appeal effective rate

## Declared limit

a block-group correlation is not evidence about any individual landlord

per-landlord rent behavior is NOT testable from public data (declared limit,
printed in the close). No causal language is used in any output; no
landlord-level claim is made.

## Determinism note

Build command (no network, no git writes, idempotent manifest upsert):
`~/miniconda/bin/python attribution/analysis/renttax-ecological/build_renttax_ecological.py`.
Executed twice from disk after the final edit; inputs re-hashed by the
builder on every run (all pins MATCH), and both runs produced byte-identical
outputs.

| file | run 1 sha256 | run 2 sha256 | verdict |
|---|---|---|---|
| `e22-blockgroup-panel.csv` | `1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9` | `1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9` | BYTE-IDENTICAL |
| `e22-correlations.csv` | `2b4d2ca33bf880ed4f19a4cf878543adaac618c7ceaf71dc4f0ae3af646e27d1` | `2b4d2ca33bf880ed4f19a4cf878543adaac618c7ceaf71dc4f0ae3af646e27d1` | BYTE-IDENTICAL |
| `e22-ols.csv` | `5d4eed7fd2316ea02a2572d5d9c88c96ed1d4a323d64e2f37a7e843d21bcb292` | `5d4eed7fd2316ea02a2572d5d9c88c96ed1d4a323d64e2f37a7e843d21bcb292` | BYTE-IDENTICAL |
| `e22-sensitivity.csv` | `e0f0700519d5782e8c2a7f383e0648909f315393c958b6f613b762a87808e143` | `e0f0700519d5782e8c2a7f383e0648909f315393c958b6f613b762a87808e143` | BYTE-IDENTICAL |
| `attribution/analysis/wave-manifest.csv` | `2ddd85b03c4437158af41b307543b3206c0df29d3fa77a4be0a7c792f8fb09a7` | `2ddd85b03c4437158af41b307543b3206c0df29d3fa77a4be0a7c792f8fb09a7` | BYTE-IDENTICAL (row `E22-RENTTAX` once) |

The manifest row's `sha256` field is the hash of `e22-blockgroup-panel.csv`;
the row is refreshed in place and no row was deleted.

## Deliverables

| file | rows | sha256 |
|---|---:|---|
| `attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv` | 196 | `1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9` |
| `attribution/analysis/renttax-ecological/e22-correlations.csv` | 24 | `2b4d2ca33bf880ed4f19a4cf878543adaac618c7ceaf71dc4f0ae3af646e27d1` |
| `attribution/analysis/renttax-ecological/e22-ols.csv` | 64 | `5d4eed7fd2316ea02a2572d5d9c88c96ed1d4a323d64e2f37a7e843d21bcb292` |
| `attribution/analysis/renttax-ecological/e22-sensitivity.csv` | 44 | `e0f0700519d5782e8c2a7f383e0648909f315393c958b6f613b762a87808e143` |
| `attribution/analysis/renttax-ecological/build_renttax_ecological.py` | — | `0e349a04f88029f6f9521b36255ff8ccfdcbe8c299eff7418bd231da10fc38d7` |
| `attribution/analysis/renttax-ecological/e22-close.md` | — | this close |
| `attribution/analysis/wave-manifest.csv` | 7 | `2ddd85b03c4437158af41b307543b3206c0df29d3fa77a4be0a7c792f8fb09a7` (row `E22-RENTTAX`) |

## Off-manifest findings (REPORTED, not acted on)

- No parcel-to-block-group crosswalk is present among the named inputs or
  anywhere in the repository. The analysis uses the gated verified stage-1
  census-block polygons plus `pip_audit.csv` cluster coordinates and the
  gated cluster map; no new source was fetched. The quarantined files
  `scratch-quarantine-S1S2/geography/blockgroups_tigerweb_bbox.geojson`
  and `bg_ward44_crosswalk.csv` are REPORTED and were NOT used.
- `manifests/stage-4-manifest.md` names the 23 tract files but prints no
  per-file digests; the 23 ACS digests above are A0-measured and re-verified
  by the builder on each run.
- `manifests/stage-1-manifest.md` lists M5 by item id with no digest; the M5
  digest above is A0-measured and re-verified by the builder on each run.
- The charge describes the geography input as precinct assignment; the only
  coordinates it carries are cluster/address coordinates. That limitation
  is carried into the method above and into the ecological wall.

## Walls held (verbatim)

ECOLOGICAL-ASSOCIATION ONLY — no causal language anywhere in outputs; no
landlord-level claims; per-landlord rent behavior is NOT testable from public
data (declared limit, printed in the close); no git commits; no deletions;
off-manifest findings REPORTED.

## Verdict

ANALYSIS-CLEAN (all CSVs; determinism byte-identical re-run).
