# A0 — baseline (first action, before any write)

git HEAD: `3f1ec1473b7038bd45b738d06d272f33d8cb85de`

Full `git status --short` at first action:

```
?? $COMMANDCODE_SCRATCHPAD/
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ANA-E17.log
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

Input verification at A0 (all named inputs present; no hunt, no fetch):

| input | data rows | sha256 | pin |
|---|---:|---|---|
| `attribution/captures/e15-ordinance-violations-ward44.csv` | 8,713 | `64f52de91802313910a5bc1c3d0a1730ff28c9969ff9b5a7ccbc21cba297da52` | `64f52de9…` MATCH |
| `attribution/captures/e13-reschar-ward-universe.csv` | 83,588 | `84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662` | no prefix pin in charge; row count MATCH |
| `verified/stage-5/R1-311.csv` | 29,470 (652 `sr_type=Building Violation`) | `9911473fe183ef3453e340db02a3cfb1bbec7ae179971e50b1a77bdfb53c81c4` | no prefix pin in charge; 652 MATCH |
| `dossier-2e/slices/slice-b-parcel-addresses.csv` (supplementary exact address↔pin crosswalk; see join notes) | 457,565 | `34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135` | SLICE-B row in `dossier-2e/slices/source_manifest.csv` MATCH |

Interpreter: `~/miniconda/bin/python`. No commits, no deletions, no writes outside the named deliverable directory and the pinned `attribution/analysis/wave-manifest.csv` path.

# Join-rule notes

- **Address → pin**: exact verbatim string equality `e15.address == slice-b.prop_address_full` → `slice-b.pin10`. No trimming, case folding, normalization, or fuzzy match. An address mapping to more than one distinct `pin10` is `AMBIGUOUS-ADDRESS` and counts as UNJOINED; no pin is selected from the set.
- **Pin → E13 attributes**: exact `E13.pin[:10] == pin10` AND exact `E13.year[:4] == E15.violation_date[:4]` (year-snapshot join, no as-of backfill). Where a `(pin10, year)` key has multiple E13 card rows, the event joins only if all rows agree verbatim on `(char_yrblt, cdu, char_repair_cnd)`; disagreement is `AMBIGUOUS-E13` and counts as UNJOINED.
- **Unjoined rows** are retained in `e17-joined-attributes.csv` under `JOIN-CENSUS` with their full disposition mix and fine sums. The census buckets sum to 8,713; the joined subset is never blended with unjoined rows in the age/condition cuts.
- **Building-age decile**: age at violation = `int(violation_date[:4]) - int(char_yrblt)`; joined events sorted by `(age, E15 id)`; decile = `min(10, rank*10//n + 1)` with n = 2,339. `D1` = youngest, `D10` = oldest. Ties are separated deterministically by event id.
- **Condition class**: verbatim `cdu` and verbatim `char_repair_cnd`, each on its own axis; empty values print as `BLANK`. No class was re-coded.
- **Disposition**: verbatim `case_disposition`; empty prints `BLANK`. Fine figures are `imposed_fine`; cost figures are `admin_costs`; all E15 monetary cells are nonblank. Median uses the middle value (mean of the two central values on even n). Decimal arithmetic throughout; dollars printed to 2 decimals.
- **Annual matrix**: 2000–2026 inclusive plus one `BLANK` year row for the single E15 row with blank `violation_date`. Top-20 codes ranked by count desc, then code asc.
- **Report wall**: respondent names never appear in any output; the 3,261 distinct strings in E15 `respondents` were checked against all four CSVs and the build script — 0 hits. Analysis is id-level only; no characterization of any respondent, department, or official.

# Figures (each with n)

- Outcome ledger (`e17-outcome-ledger.csv`): 8,713 events across 7 verbatim dispositions plus `BLANK` (228) and a computed `TOTAL` row. Liable 3,661 (fine sum $2,523,810.00, median $400.00; cost sum $265,505.00); Non-Suit 2,832 ($21,000.00 / $0.00; $525.00 / $0.00); Not Liable 1,045 ($2,000.00 / $0.00; $3,960.00 / $0.00); Default 662 ($3,166,200.00 / $3,000.00; $30,720.00 / $40.00); Continuance 254 ($10,000.00 / $0.00; $0.00 / $0.00); `Adjudication Performance / Other` 31 ($7,000.00 / $0.00; $120.00 / $0.00); BLANK 228 ($0.00 / $0.00; $0.00 / $0.00). TOTAL: fine sum $5,730,010.00, median $0.00, n 8,713; cost sum $300,830.00, median $0.00, n 8,713.
- By year (`e17-by-year.csv`): 27 annual rows plus `BLANK` (n=1). Annual events sum to 8,713.
- By code (`e17-by-code.csv`): 20 codes; top code `190019` n=575, then `070024` n=458, `061014` n=362.
- Join-rate census: 2,339 / 8,713 = 26.844944% joined. UNJOINED: `NO-ADDRESS-MATCH` 4,024; `AMBIGUOUS-ADDRESS` 217; `NO-E13-PIN-YEAR` 1,999; `AMBIGUOUS-E13` 134. `e17-joined-attributes.csv` has 10 age deciles (9×234 + 233), cdu values `AV` 2,305 / `GD` 34, and repair classes `Average` 2,125 / `Above Average` 124 / `Below Average` 72 / `BLANK` 18. No joined row had blank `cdu`, so no `CDU,BLANK` row is printed.
- Complaints vs enforcement (24-month window `2024-11-23` through `2026-11-22`, the full R1-311 file window): 652 Building Violation complaints (`sr_type` verbatim, observed complaint dates `2024-12-02`–`2026-11-22`); 102 enforcement events (E15 `violation_date` in the same window). These are different source event types and are printed as counts only — no ratio, imputation, or linkage between individual complaints and individual violation records was computed.

# Determinism

`build_enforcement_outcomes.py` (sha `c966788aa38d9bf69df53034da69437f0e83371f8d46fd54c951b4a4d89370d5`) is the sole generator. It reads only the four sha-verified files above, uses sorted ordering and Decimal arithmetic, writes LF line endings, and appends the manifest row only if `slice_id=E17-ENFORCE` is absent (idempotent). Two consecutive in-place runs and a clean-directory re-run in an isolated scratchpad tree (symlinked named inputs, empty output directory) were byte-identical.

| output | sha256 | data rows |
|---|---|---:|
| `e17-outcome-ledger.csv` | `6fa4018f8786f7fe5ea9bca1e4adcc5549cd1a282f7bf4e00d67d8c4353c714f` | 8 |
| `e17-by-year.csv` | `76ce8dda92601c3a34caf9ad0443ac0c8fa60d3af7fc0c13d2ee4ad00cfe2656` | 28 |
| `e17-by-code.csv` | `ed4fadebb9a336236e23219307d277fede03247d07e072738847b7f607888691` | 20 |
| `e17-joined-attributes.csv` | `223c33b742027d071461549d095ce530e37d22dbfeadc52c375305e92959f21e` | 22 |
| `attribution/analysis/wave-manifest.csv` | `7af3083de6c1d512bf051a2d5377ac4f084d24be00f3b7cd4bb4daf1c52ad71d` | 2 |

`attribution/analysis/wave-manifest.csv` uses the exact 11-column schema of `dossier-2e/slices/source_manifest.csv`; its `sha256`/`row_count` cells describe the outcome ledger (primary table). The other three output shas are recorded above.

# Off-manifest findings (reported, not acted on beyond the stated join)

- The E17 input block names E15 (address, no pin) and E13 (pin, no address) but no address↔pin key. The exact join therefore could not be formed from the named inputs alone. The only on-disk exact key is the already-gated, sha-pinned `SLICE-B` `prop_address_full`→`pin10` crosswalk; it was verified at A0, used verbatim, and is reported here. No new source was fetched and no fuzzy match was attempted.
- 24 distinct E15 addresses resolve to more than one SLICE-B `pin10`; 217 events fall in `AMBIGUOUS-ADDRESS`. These are counted, never assigned to a pin.
- 1,999 joined-by-address events have no E13 row for their exact violation year; 134 events have conflicting E13 card attributes. Both are UNJOINED buckets, never imputed.
- E15 has one row with blank `violation_date` (year `BLANK`) and 228 with blank `case_disposition` (`BLANK`); fine and cost columns have no blanks.
- E15 `violation_date` max is `2026-09-15`, earlier than the 24-month window end `2026-11-22`; the windowed count 102 is measured on available rows only.
- Gross fine sum $5,730,010.00 and median $0.00 on 8,713 rows agree with the figures quoted in the staged E18 charge; no cross-chart adjustment was made.

# Acceptance

ANALYSIS-CLEAN — all four deliverables written and reproducible from sha-verified inputs; the manifest row `E17-ENFORCE` appended; determinism re-runs byte-identical. INPUT-MISSING-STOP not triggered (all named inputs present). ANAL-BREACH-STOP not triggered (no commits, no deletions, no respondent names in outputs, no characterization, no off-manifest retrieval). Governance note: the charge's join specification was underdetermined by its named inputs; the supplementary crosswalk is disclosed in full above for the gate.
