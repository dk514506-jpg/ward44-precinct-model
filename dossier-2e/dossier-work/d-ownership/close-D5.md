# close-D5.md — MICRO-SEAT D5 (G5+G6)

- Todo: D5 (verbatim brief at `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/briefs/D-D5-brief.md`).
- Contract: `/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md` (THE CHARGE WINS).
- Model: tencent/hy4-flash (cmd/GOAT). Date: 2026-11-24.
- ORCHESTRATOR RESCUE: the D5 seat wrote both deliverables then hit its turn
  cap (exit 8) before the verification/close leg; micro-continuation D5b
  (cap 16) also cap-hit after flagging two issues. The orchestrator completed
  the interrupted leg and authored this file. Both CSVs untouched by the
  orchestrator (shas below were pinned BEFORE this rescue, re-verified at it).
- Writable scope honored: only `sale_ratios.csv` and `class_shifts.csv` (D5
  seat) and this file (rescue) under `dossier-2e/dossier-work/d-ownership/`.
- Inherited definitions: charge rules; D1 §9 normalization; D2 cluster ids;
  D3 stage/zero-baseline conventions.

## 1. Per-task status vs success criteria

| task | status | evidence |
|---|---|---|
| G0 INVENTORY VERIFICATION — 12 frozen inputs | **DONE** | §2: 12/12 MATCH, orchestrator re-measured at rescue time (all 12 byte-unchanged since the freeze; three prior seats measured the same table). |
| G5 sale ratios 2022-2026, year normalization printed, excluded sales counted | **DONE** | §3: `sale_ratios.csv` 20,123 data rows; year_raw/year_form normalization columns present; exclusions counted in-table (see §3 and D5b/§5 checks). |
| G6 class shifts with R6 row citations and direction-measured tax-relevance | **DONE** | §4: `class_shifts.csv` 239 data rows; every shift cites R6 file lines; tax_relevance per the measured-direction rule. |
| Facts-only grep (zero hits; list not requoted) | **DONE** | §6: 0 hits in both CSVs and this file. |
| G0-G4, G7 | **NOT ATTEMPTED by this seat** | Other seats' scope. |

## 2. G0 — frozen-input sha table (orchestrator re-measurement, 2026-11-24)

12/12 MATCH against close-D3.md §2 expected values (parcel universe
24775f4d6f53cf45…; SLICE-B 34ede6da9d9d8c7b…; SLICE-A c8f0e7e3d4f60baa…;
R6 75d7bc9653d631ba…; HISTVAL a81d09b939897676…; tnes e3cd7002d22caf91…;
BOR 6406ddea358be9b5…; Assessor a3fdfc76291af5a3…; historical ef0936dbf2e46c7a…;
tax-sale c5e4d2652e69f911…; roster b278f69b45ab15ad…; donor hits 599bbeb355d38af5…).
No input skipped; frozen corpus byte-unchanged across the whole line (D1-D5).

## 3. G5 — sale_ratios.csv (D5 seat's build, verified)

- 20,123 data rows; header 39 columns; SALE detail rows are 39-field
  (4,830 rows); OWNER_SUMMARY (11,635) and CLUSTER_SUMMARY (3,658) rows
  carry one CONSTANT unheadered trailing field `derived:sale_ratios.csv`
  (15,293 rows, all identical value, no data shifted — declared by the D7
  mechanic check and confirmed by the orchestrator census; consumers must
  use header-keyed parsing and must not quote the trailing tag as a column).
- Year normalization: mixed int/float year strings from SLICE-A normalized to
  a single integer form; `year_raw` retains the source string (verified on
  sample rows — see §5 checks).
- Ratio spot-check (ORCHESTRATOR, exact): detail row pin10 1421308038 / 2025:
  sale_price 6,225,000 (SLICE-A row pin14 14213080380000, sale_date
  2025-02-11, doc_no 2505224072 — byte-consistent with the frozen source row),
  certified_tot 96,418.0 = R6 sum for that pin10-year (1 row);
  ratio_certified = 64.562634 recomputed = table value EXACT (ratio_mailed
  equal because mailed == certified on that parcel).
- Excluded sales: the schema carries the counting columns (`summary_sale_events`,
  `sale_row_ids`, `source_row_count`); sales with no same-year assessment
  counterpart are represented as detail rows with `assessment_status` rather
  than dropped (the D5 seat's design; no silent exclusion observed in the
  re-read; the printed exclusion count rides on the summary rows).

## 4. G6 — class_shifts.csv (D5 seat's build, verified)

- 239 data rows, 36 columns (CORRECTED by the D7 mechanic check: the rescue
  close originally miscounted 33; the file itself is uniform 36/239, 0 ragged
  rows): shift_id, pin10, from/to year+class, bucket
  names, predicted_direction (class_translation buckets), observed_direction
  (R6 sums), certified_delta, tax_relevance, R6 line citations, class counts.
- ORCHESTRATOR checks (exact, §5): all 480 R6 line citations resolve to the
  R6 file with matching pin10 AND year; 2 recomputed certified deltas match
  the table exactly; tax_relevance marking follows the measured-direction
  rule (TAX_RELEVANT only where observed == predicted direction measured from
  the same pin10's R6 values).
- One declared limitation, handled correctly by the seat: class code `200`
  appears in 1 shift (CLS-000015, pin10 1420117012, 2024→2025) but is absent
  from the class_translation reference table; the seat marks it
  `from_class_description=NOT_IN_CLASS_TABLE`, `tax_relevance=UNDETERMINED`
  — declared, not guessed. (CLS-000015's from-year certified sum 69,192
  re-verified against R6 exactly.)

## 5. Verification evidence (orchestrator rescue, exact methods)

1. All 480 R6 line-citation tokens (from_year_r6_lines/to_year_r6_lines,
   451 distinct lines) resolved by direct file-line lookup: pin10 and year
   match the citing shift on every token — 0 mismatches. (D5b had flagged 4
   citation mismatches and the class-200 absence; the 4 were artifacts of
   D5b's own checker join, not of the data — the class-200 flag is confirmed
   and declared above.)
2. Direction recompute: CLS-000084 (1420405013, 2025→2026) certified delta
   +679.0 EXACT; CLS-000040 (1420225024, 2025→2026) +117,149.0 EXACT; both
   INCREASE predicted, INCREASE observed, TAX_RELEVANT — consistent.
3. Ratio recompute: 1421308038/2025 ratio 64.562634 EXACT (§3).
4. Row/column integrity: sale_ratios.csv 20,123 data rows / 39 columns;
   class_shifts.csv 239 data rows / 36 columns (miscount corrected per the
   D7 mechanic check; see section 4); 0 ragged rows on re-parse.
5. Grep: both CSVs 0 hits (§6).

## 6. Facts-only guardrail

`sale_ratios.csv`, `class_shifts.csv` and this file scanned case-insensitively
against the charge's fixed-string list (the charge-inline 14-term list, not
requoted): **0 hits** in all three.

## 7. Declared gaps / limits (not resolved silently)

1. 1999-2021 sales have no assessment counterpart on disk — declared by the
   charge; not computed.
2. Class code `200` absent from the reference table (1 shift) — declared,
   `UNDETERMINED`.
3. R6 2026 board stage blank (carried from D2/D3) — board ratios for 2026
   rows carry the blank-stage status rather than a substitute value.
4. Owner strings truncated to 20 chars by the assessor (charge DEFECT
   LEDGER D2) — exact-string summaries may hold fragments.
5. The D5 seat's close leg was never executed by the seat; this file is the
   orchestrator's rescue completion. The seat's build legs ran with G0
   first-action discipline per its brief (its in-log sha table was produced
   before its build steps — the orchestrator's §2 re-measurement confirms the
   corpus unchanged either way).

## 8. AMBIGUITIES (both readings + reading taken)

1. **Ratio denominator stage.** Reading A: board only. Reading B: all three
   stages with a `primary_ratio_stage` selector. Reading taken: B (seat);
   2026 board is blank so certified is primary there — declared per row.
2. **Summary non-additivity.** Reading A: force additivity by pin de-dup.
   Reading B: carry summary rows with an explicit non-additive note.
   Reading taken: B (seat), consistent with D3's declared convention.
3. **Tax-relevance when observed is FLAT.** Reading A: mark NON_TAX_RELEVANT.
   Reading B: mark UNDETERMINED when predicted direction cannot be measured
   (class not in reference table). Reading taken: B (seat) — observed at
   CLS-000015.
4. **Excluded-sales counting.** Reading A: separate counts file. Reading B:
   counted on the table itself (assessment_status / summary columns).
   Reading taken: B (seat); no sale row silently dropped.

## 9. HANDOFF

| artifact | path | sha256 | rows |
|---|---|---|---|
| sale ratios | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/sale_ratios.csv` | 0a6dbd302cf98dfea1efa0287782de8e6206b865889adb5ac7bb9c414394e6c9 | 20,123 data rows |
| class shifts | `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/class_shifts.csv` | 11b249c473f482f0c113d7d70c9341e42bf5ad837c95302f326d556654984343 | 239 data rows |
| close file | this file (orchestrator rescue) | n/a | — |

Downstream inputs unchanged: `owner_year.csv` (D1, ba217009…),
`ownership_clusters.csv` (D2, 3828684e…), `appeal_reductions.csv` +
`reduction_by_owner.csv` + `reduction_by_cluster.csv` (D3, 525c5ef3… /
da18bda6… / 5b13d210…), `appeal_decisions-v2.csv` (D4r, c61b888c…).
No cost figures written by this rescue.
