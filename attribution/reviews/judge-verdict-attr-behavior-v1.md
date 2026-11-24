# JUDGE VERDICT — CHARGE-ATTR-APPEAL-BEHAVIOR-v1

- Judge seat: quality assurance only. This seat reviewed the STAGED charge; it did NOT
  execute the charge's goals, did NOT launch anything, and did NOT write into
  `attribution/behavior/`.
- Charge under review: `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-APPEAL-BEHAVIOR-v1.md`
  (read in full, 113 lines, as AMENDED 2026-11-24).
- Review date: 2026-11-24. Compute: `/home/greenknight/miniconda/bin/python` (pandas 2.3.3 available).
- Judge write scope exercised: this file only (`attribution/reviews/`). No git write, no deletion,
  no retrieval, no edits to existing artifacts, no cost figures.
- Facts-only discipline: this file contains NO characterization of any person, firm, or government
  body; owner/practitioner strings are never quoted (counts only). The charge-inline facts-only grep
  list is not requoted.
- Incremental-write protocol: this file was created before lens 2, and each lens is appended as it
  completes (build -> verify -> append).

---

## LENS 1 — EXECUTABILITY

**Question:** is every goal mechanically performable from the named inputs alone?

### 1.1 Data-access table — verification at disk

All five FROZEN INPUT paths exist under `/home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership/`.
Author-supplied sha fact spot-verified: all five reproduce, byte-exact against the charge's table.

| # | input | path exists | sha256 measured == charge | data rows | cols |
|---|---|---|---|---|---|
| 1 | owner-year table | yes | MATCH `ba217009…3392` | 407,797 | 14 |
| 2 | reduction by owner | yes | MATCH `da18bda6…f948` | 39,209 | 19 |
| 3 | appeal decisions v2 | yes | MATCH `c61b888c…663` | 162,767 | 45 |
| 4 | clusters | yes | MATCH `3828684e…6467` | 5,086 | 19 |
| 5 | reduction history | yes | MATCH `525c5ef3…e691` | 405,582 | 23 |

Author fact "the 5 input shas reproduce" — SPOT-VERIFIED IN FULL at disk this review: 5/5 MATCH.

### 1.2 Header carry-check per goal

- `owner_year.csv` carries `pin10`, `year`, `owner_name`, `owner_name_status` (plus `owner_name_raw`,
  `mail_name`, `mail_name_raw`, `mail_name_status`, `pin14_count`, `source_rows`, `mail_name_variants`,
  `first_row_id`, `property_address`, `source_file`). G1's join key (`pin10`+`year`) and the BLANK-status
  test are both mechanically available from this header. **Carries.**
- `reduction_by_owner.csv` carries `owner_name`, `pin10_count`, `pin10_year_count`, `first_year`,
  `last_year`, `source_count`, `mailed_value_sum`, `certified_value_sum`, `board_value_sum`,
  `total_dollars_reduced_all_stages`, `reduction_mailed_to_certified_dollars`,
  `reduction_certified_to_board_dollars`, `reduction_mailed_to_board_dollars`, `reduction_events_total`,
  `largest_single_reduction_dollars`, `increase_dollars_total`, `zero_baseline_pin14_total`,
  `contribution_count`. **Carries** G1's reduction-dollars, events, and mailed-to-board columns.
- `appeal_decisions-v2.csv` carries `pin10`, `year`, `decision_id`, `source_dataset`,
  `outcome_result_as_filed`, `outcome_status_as_filed`, `outcome_change_as_filed`,
  `change_reason_code_as_filed`, `no_change_reason_code_as_filed`, `attorney_code_as_filed`,
  `attorney_firstname_as_filed`, `attorney_lastname_as_filed`, `attorney_firmname_as_filed`,
  `agent_code_as_filed`, `agent_name_as_filed`, `practitioner_layer_label`, `practitioner_fields_present`.
  **Carries** the outcome and practitioner fields G2/G3/G4 need — but see §1.4(A3) on literal column names.
- Key coverage: `reduction_by_owner.owner_name` is exactly the 39,209 distinct non-blank `owner_name`
  values in `owner_year.csv` — 0 unmatched in either direction. G1's owner-level join is total.

### 1.3 Measured census (author facts spot-verified)

- `source_dataset` split on all 162,767 decision rows: `BOR_DECISIONS` 120,697 + `ASSESSOR_APPEALS` 42,070.
- `outcome_result_as_filed` on the BOR leg: `No Change` 66,570 / `Decrease` 53,746 / `Increase` 381 =
  120,697. **100% of BOR-leg rows carry exactly one of the three mappable strings; zero BOR rows unmapped.**
- `outcome_result_as_filed` on the Assessor leg: `Current year appeal` 41,895 + `Current year appeal &
  prior year(s) certificate of error` 175 = 42,070 — hearing-type values, not outcome values.
  **AUTHOR FACT CONFIRMED.**
- `outcome_status_as_filed`: empty on 100% of rows in BOTH legs (162,767/162,767). **CONFIRMED.**
- `outcome_change_as_filed`: empty on all 120,697 BOR rows; on the 42,070 Assessor rows empty on only
  7,510 — the other **34,560 carry non-empty values** (`closed` 34,468, `closed pending c of e` 92).
  **AUTHOR FACT PARTIALLY FALSIFIED — see AMENDMENT M1.** The populated values are disposition strings
  and contain no change-value token; the operative conclusion (no change value on the Assessor leg;
  Assessor rows UNMAPPED) survives unchanged. The charge's own wording does not.
- The source `change` column is absent from the v2 header; v2 exposes no column named `change` (only
  `outcome_change_as_filed`, `change_reason_code_as_filed`, `no_change_reason_code_as_filed`).
  **CONFIRMED.** Note the reason-code columns ARE populated on the Assessor leg, and the amendment's
  "never classified by inference from reason codes" rule correctly forbids using them.
- `owner_name_status` census: `PRESENT` 407,774 / `BLANK` 23. **CONFIRMED** — and 407,797 − 23 =
  407,774 matches the inherited D3 convention exactly.
- Decision-to-owner join on (`pin10`,`year`): 162,767 decisions -> **18,508,615 joined rows, 0 unmatched
  decisions**. Owner rows per pin10-year: min 1, max 643, mean 3.016, over 135,194 pin10-year groups.
  Per-owner `decision_row_count` is therefore **non-additive across owners** (owner-sum 18,508,615 vs
  162,767 raw decisions).
- 1,437 decision rows sit on pin10-years whose only owner rows are BLANK-status. Under the D3 convention
  those decision rows drop out of G1/G2/G3 entirely. The charge counts the 23 excluded owner rows but
  never requires the **excluded decision-row count** to be reported (see M2).

### 1.4 Executability defects found

**M1 — the amendment's `outcome_change_as_filed` emptiness claim is false as written (correction, not
blocking).** The amendment states `outcome_status_as_filed` and `outcome_change_as_filed` "are EMPTY on
every row". Measured: `outcome_change_as_filed` is populated on 34,560 Assessor-leg rows with disposition
strings. A seat that prints the charge's own census sentence verbatim and runs the A2/A3-style
falsifiers against it falsifies itself. The mapping rule is unaffected (disposition != change value), so
this is a wording correction with no effect on G1/G2/G3/G4 output values.

**M2 — the BLANK-exclusion count is stated at the owner-row level only; the decision-row loss is
unreported.** Required amendment: the G1 artifact must carry the count of decision rows excluded
because their pin10-year's only owner rows are BLANK-status (measured: 1,437), alongside the 23
excluded owner rows, or the close report must carry it. Without it the artifact's `decision_row_count`
column cannot be reconciled against the 162,767-row source and the A3 "reproducible from the printed
columns alone" standard is not met.

**M3 — `certified-stage reduction dollars` names no column, and the candidates disagree materially.**
`reduction_by_owner.csv` has no column of that name. Three plausible referents, measured over 39,209
owner rows:

| candidate column | owners with value > 0 | total |
|---|---|---|
| `reduction_mailed_to_certified_dollars` | 21,045 | 11,932,282,018 |
| `reduction_certified_to_board_dollars` | 26,564 | 13,456,867,346 |
| `certified_value_sum` (a VALUE, not a reduction) | 39,174 | 891,163,156,751 |

`reduction_mailed_to_certified_dollars` vs `reduction_certified_to_board_dollars` disagree on **12,205**
owner rows; vs `certified_value_sum` on **18,133**. G2's PASS condition is `certified-stage reduction
dollars > 0`, so the reading **determines the flag**. Required amendment: name the exact column. Note
`certified_value_sum` is a stage VALUE and would make 39,174/39,209 owners "reduce", which would hollow
out the flag; the seat must not silently pick.

**M4 — `certified-stage reduction dollars and events` has no certified-stage event column.** The only
events column is `reduction_events_total` (14,254,089 events over 29,907 owners) — all stages, not
certified-stage. A certified-only event count exists only in `appeal_reductions.csv`
(`stage='CERTIFIED'`, 135,194 rows), which no goal currently names. Required amendment: either state
that G1's "events" means `reduction_events_total` (all stages) or name `appeal_reductions.csv` as the
source for certified-stage events.

**M5 — literal practitioner column names in G3/G4 do not exist.** G3 names `attorney_lastname`,
`attorney_firmname`, `agent_name`; the v2 header carries `attorney_lastname_as_filed`,
`attorney_firmname_as_filed`, `agent_name_as_filed`. Required amendment: use the `_as_filed` names so
A4's byte-equality falsifier is checkable against a named column.

**M6 — G4's `practitioner` entity granularity is undefined, and it moves the >= 3 threshold.**
G3 defines the BOR practitioner as a pair (`attorney_lastname` + `attorney_firmname`); G4 asks for a
single `practitioner (verbatim)` column with a `role-class (attorney/agent as filed)` column, without
saying whether the entity is the person, the firm, or the pair. Distinct-owner counts differ
materially across the three readings (materiality measured under lens 5). Required amendment: define
the entity key and the role-class vocabulary.

**M7 — `role-class (attorney/agent as filed)` has three as-filed values on the BOR leg, not two.**
Measured `attorney_code_as_filed` on the BOR leg: `Attorney` 118,319, `Individual/Pro Se` 2,376,
`Exempt` 2. `agent_code_as_filed` is empty on all 120,697 BOR rows. So "attorney/agent as filed" has no
mechanical source yielding exactly two classes: 2,378 BOR rows carry a non-attorney as-filed code, and
the BOR row set also includes rows with no attorney lastname/firmname at all (lastname non-empty on
116,597 of 120,697; firm on 116,594). Required amendment: state the role-class derivation and what
happens to rows whose as-filed role is not `Attorney` (and to rows with a blank practitioner field).

**M8 — two frozen inputs are consumed by no goal: `appeal_reductions.csv` and `ownership_clusters.csv`.**
Their declared roles ("stage-level reduction detail", "cluster joins") are referenced by no goal, no
acceptance criterion, and no output column; only A1's sha table touches them. `ownership_clusters.csv`
additionally has no owner-keyed join path (its key is `cluster_id`/`cluster_key`/`member_strings`, a
delimited string field) — it cannot feed G1 without a rule the charge does not give. Required
amendment (input cleanup): drop both from FROZEN INPUTS and from A1 (4 inputs), or name the goal that
consumes each and give the join rule. Note M4 may pull `appeal_reductions.csv` back in legitimately —
decide both together.

**LENS 1 VERDICT: goals are mechanically performable from the named inputs, with M3/M4/M5/M6/M7 as
column/definition-level gaps that are mechanical to close and M1/M2/M8 as charge-text corrections that
do not change any output value.**

<!-- LENS 2 APPENDED BELOW -->
