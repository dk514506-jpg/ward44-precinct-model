# CLOSE — CHARGE-ATTR-CLUSTER-PORTFOLIO-v1

Compute-only cluster-collapsed portfolio table over frozen captures. No network,
no retrieval, no git commits, no deletions, no cleanup of inputs.

## A0 BASELINE (first file action)

git HEAD (full sha): `85c72bca804ee28d3151a7bb747bbf34f5e2e2e6`

git status --short (verbatim at dispatch):

```
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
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
?? logs/CLUSTER-PORTFOLIO.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

## INPUT SHA VERIFICATION (at disk, before build)

All four pinned values verified byte-exact at disk. No mismatch → no SHA-MISMATCH-STOP.

| input | measured sha256 | pinned | rows (data) | expected |
|---|---|---|---|---|
| attribution/captures/e1-mailing-address-supplement.csv | e1269fca90cfa4f42d09b5c0c59dedc0f70503ee74e48cb6cf95473c731348af | MATCH | 457,565 | 457,565 |
| dossier-2e/dossier-work/d-ownership/owner_year.csv | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 | MATCH | 407,797 | 407,797 |
| dossier-2e/dossier-work/d-ownership/appeal_reductions.csv | 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691 | MATCH | 405,582 | 405,582 |
| attribution/analysis/top20-reductions-v2/artifact-register.csv | f355e8b9edaefd688951c969ec63eca52e2854f908a4828e5b1247ebf74df805 | MATCH | 7 | 7 |

## DATA-ACCESS MEASUREMENTS (at disk)

- E1 distinct pin10 = 5,133 (years 1999–2026); multiple E1 rows per pin10-year confirmed (A1 applies).
- owner_year distinct pin10 = 5,133; owner_name_status value_counts = PRESENT 407,774 / BLANK 23.
- appeal_reductions distinct pin10 = 5,133; stage value_counts = MAILED 135,194 / CERTIFIED 135,194 / BOARD 135,194.
- CERTIFIED rows = 135,194; pin10-years with >1 CERTIFIED row = 0 (R5 one-per-year holds, no STOP).
- All three inputs cover the identical 5,133-pin universe (set equality, zero symmetric difference).
- E1 rows with empty mail_address_full = 6,429 (only 2 of which carry non-empty city/zip).
- Pins with ALL E1 rows empty mail_address_full = 165 (NO-ADDRESS; their city/zip are also empty).
- Pins whose latest year is entirely empty-keyed but not all = 56 (A2(b) fallback set, matches judge).
- No pin has a majority-empty modal key while carrying non-empty rows at the latest year (0 ambiguous cases).

## CHECKPOINT 1 — A0 baseline + input verification

- deliverable: close file initialized; A0 baseline recorded as first file action.
- deliverable done: A0 baseline, sha verification (4/4 MATCH), data-access measurements.
- usage-turns: 9
- usage-estimate: ~34k tokens

## CHECKPOINT 2 — deliverables built (run 1)

- `build_cluster_portfolio.py` — written (deterministic, stdlib only, no network).
- `pin10_cluster_map.csv` — 5,133 data rows (one per E1 pin10).
- `cluster_portfolio.csv` — 4,042 data rows (4,041 address clusters + 1 NO-ADDRESS group; all sizes, unfiltered).
- `multi_address_register.csv` — 41,135 data rows (one per pin, alternate key beyond primary).
- `no_address_register.csv` — 165 data rows (one per NO-ADDRESS pin10).
- Rule-set printed: R1 exact key + A1 modal/latest/lexicographic tiebreak; R2 NO-ADDRESS>CLUSTERED>SOLO precedence; R3 MULTI flag+register; R4 exact owner strings deduped within cluster; R5 CERTIFIED dollars with A3 per-pin10-YEAR artifact exclusion; R6 address-derived screen; R7 no interpretation.
- usage-turns: 13
- usage-estimate: ~56k tokens

## CHECKPOINT 3 — determinism (clean working copy of the inputs)

Clean working copy = fresh scratch tree mirroring repo layout, all four pinned inputs copied (sha re-verified identical at copy), script copied, executed there.

Input shas at clean copy (all MATCH pinned):
- e1: e1269fca90cfa4f42d09b5c0c59dedc0f70503ee74e48cb6cf95473c731348af
- owner_year: ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392
- appeal_reductions: 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691
- artifact-register: f355e8b9edaefd688951c969ec63eca52e2854f908a4828e5b1247ebf74df805

Both sha sets (real run 1 vs clean-copy run 2) are byte-identical; `cmp` reports IDENTICAL for all four output files.

- usage-turns: 14
- usage-estimate: ~62k tokens

## CENSUS

### sha256 of deliverables (run 1 == clean-copy run 2, byte-identical)

| deliverable | sha256 |
|---|---|
| pin10_cluster_map.csv | e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce |
| cluster_portfolio.csv | b76b51ee9494a260916b1a62fabd35df0731e3035bccc226e70ab2a570be21d4 |
| multi_address_register.csv | f69d57e4fe01355d2b48b3244e96da23a8381bad67a6df2a192a3a70bf0bebc8 |
| no_address_register.csv | 6583a133053cf1159832c2c48c2d2afea354ec148556c6772999964806b0dff6 |
| build_cluster_portfolio.py | 1f608129fc48337a574f88a5837a11ad4a88d55bdd31aef2245f0cf5d0323c9a |

### Class census (R2, precedence A2(a))

| class | count |
|---|---|
| CLUSTERED | 1,321 |
| SOLO-ADDRESS | 3,647 |
| NO-ADDRESS | 165 |
| **total** | **5,133** |
| unclassified | 0 |

Sum equals the E1 distinct-pin10 count (5,133). Zero unclassified.

### Cluster count and pin10_count distribution

- Distinct clusters (rows in cluster_portfolio.csv): 4,042 = 4,041 address clusters + 1 NO-ADDRESS group.
- NO-ADDRESS group: 165 pins; reduction_certified_dollars 311,005.00; carried in reconciliation (never dropped).
- pin10_count value_counts: size-1 (SOLO-ADDRESS) = 3,647; size>=2 = 394 clusters covering 1,321 pins.
- Top 10 clusters by pin10_count (numbers only, no characterization):

| cluster_id | pin10_count | owner_name_count |
|---|---|---|
| NO-ADDRESS | 165 | 34 |
| 2025 WINDSOR DR\|OAK BROOK\|60523 | 29 | 19 |
| 1333 N KINGSBURY 301\|CHICAGO\|60642 | 21 | 7 |
| 3080 N LINCOLN\|CHICAGO\|60657 | 21 | 33 |
| 720 E PALISADE AVE 201\|ENGLEWD CLFS\|07632 | 19 | 7 |
| 1060 W ADDISON ST\|CHICAGO\|60613 | 18 | 14 |
| 3464 N CLARK ST\|CHICAGO\|60657 | 18 | 21 |
| 150 N WACKER DR STE 1900\|CHICAGO\|60606 | 15 | 34 |
| PO BOX 800729\|DALLAS\|75380 | 15 | 4 |
| 135 CROSSWAYS PRK #401\|WOODBURY\|11797 | 14 | 6 |

### R6 address-derived owner screen (false-positive control)

- value_counts across clusters: STREET = 414, NONE = 3,628 (sum 4,042).
- Distinct owner strings in cluster universe: 39,209; flagged (`^\d+ [NSEW ]`) = 478; unflagged = 38,731.
- Flagged strings are ranked alongside, neither excluded nor merged (R6).

### Reduction-figures reconciliation (R5 + A3 per-pin10-YEAR exclusion)

- Independently recomputed citywide-ward-universe CERTIFIED sum (all stage==CERTIFIED rows): **914,693,536.00**
- Artifact-register pin10-year rows excluded (7 rows, per-YEAR not per-pin): **253,569,119.00**
- Target universe-minus-artifact: **661,124,417.00**
- Sum of cluster `reduction_certified_dollars` across all 4,042 rows: **661,124,417.00**
- Delta: **0.00** (expected 0)
- Sum of `excluded_pin_years` across clusters: **7** (exactly the 7 artifact pin-years).

## SOURCE MANIFEST (as consumed; no new retrieval occurred)

All four inputs consumed as frozen disk captures, sha256 verified before build and re-verified at the clean working copy:

- attribution/captures/e1-mailing-address-supplement.csv — e1269fca90cfa4f42d09b5c0c59dedc0f70503ee74e48cb6cf95473c731348af (457,565 rows)
- dossier-2e/dossier-work/d-ownership/owner_year.csv — ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 (407,797 rows)
- dossier-2e/dossier-work/d-ownership/appeal_reductions.csv — 525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691 (405,582 rows)
- attribution/analysis/top20-reductions-v2/artifact-register.csv — f355e8b9edaefd688951c969ec63eca52e2854f908a4828e5b1247ebf74df805 (7 rows)

No network access. No git commits. No deletions. No input files cleaned or modified. No off-manifest findings acted upon.

## Definitions recorded (for reproducibility, no interpretation)

- address_key / cluster_id: byte-exact `mail_address_full|city|zip` (R1); NO-ADDRESS group uses cluster_id `NO-ADDRESS` and empty address_key.
- primary key selection: A1 latest-year modal, ties lexicographic ascending; A2(b) fallback to latest non-empty year's modal when the latest year is entirely empty-keyed (56 pins).
- multi_address_flag: `MULTI` when address_key_count>1 else `SINGLE`; address_key_count = distinct keys across ALL the pin's E1 rows (A2(c), empty key counted as a key).
- first_year/last_year: min/max year across member pin10s in appeal_reductions.csv (all stages).
- owner_names: owner_year.csv `owner_name` where status!='BLANK', exact strings, deduplicated within cluster, sorted ascending; `; ` join.
- multi_address_register: one row per (pin, distinct key other than primary), including the empty key for the 56 fallback pins (reported, never dropped).

## VERDICT

CLUSTERS-CLEAN

## CHECKPOINT 4 — close complete

- deliverable done: all six charge deliverables present under attribution/analysis/cluster-portfolio/; census + source manifest + verdict written.
- inputs unmodified after build (sha re-verified below).
- usage-turns: 16
- usage-estimate: ~68k tokens
- projected-cap-breach: false (turn cap 35)
