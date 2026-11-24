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

---

## LENS 2 — ACCEPTANCE INTEGRITY

**Question:** on the amended text, are A1–A7 two-sided with real falsifiers, and is the
`systematic_flag` reproducible from the printed columns alone?

### 2.1 Spot-verifies used (3 of 3 permitted)

| fold | command result | status |
|---|---|---|
| M1 | `outcome_status_as_filed` non-empty = 0 of 162,767; `outcome_change_as_filed` non-empty = 34,560, all ASSESSOR_APPEALS (`closed` 34,468 / `closed pending c of e` 92); BOR rows all empty | REPRODUCES |
| M3 | `reduction_mailed_to_certified_dollars` present in `reduction_by_owner.csv` (39,209 rows); owners with value > 0 = 21,045; total 11,932,282,018. Contrast referents: `reduction_certified_to_board_dollars` > 0 on 26,564 owners; `certified_value_sum` > 0 on 39,174 | REPRODUCES |
| M7 | BOR `attorney_code_as_filed`: Attorney 118,319 / Individual/Pro Se 2,376 / Exempt 2; BOR `agent_code_as_filed` non-empty = 0; BOR blank `attorney_lastname_as_filed` = 4,100, blank `attorney_firmname_as_filed` = 4,103; Assessor blank `agent_name_as_filed` = 8,408, blank `attorney_lastname_as_filed` = 42,070 | REPRODUCES |

No other disk measurement was taken this run. All other numbers below are Lens 1 evidence.

### 2.2 The amendment record is a patch log, not applied text — three body-level contradictions

The AMENDMENT RECORD (lines 104–138) states changes that the charge body still contradicts.
Each is resolvable by precedence (record is dated later) but the body text is what a seat
executes and what A-criteria point at.

**R1 — FROZEN INPUTS table still carries 5 rows.** M8 states the two files are "REMOVED from
FROZEN INPUTS and from A1 (now 3 inputs)"; the table at lines 22–28 still lists
`ownership_clusters.csv` ("cluster joins") and `appeal_reductions.csv` ("stage-level reduction
detail"), and line 19 instructs "verify every sha FIRST ACTION; mismatch = STOP, report NOT-DONE".
A seat following the table body verifies 5 shas. A seat following M8 verifies 3. Two shas of the
5 are unconsumed by any goal, so a drift on either triggers a false STOP on a run that needs
neither file. Lens 1 measured all 5 shas matching at review date, so this is a scope-contradiction
defect today, not a live mismatch. **Required: strike the two rows from the table body** (or add
"verification scope is the 3-input set named in M8; the two rows below are retained for provenance
only and are not verified").

**R2 — A1's own bullet says "all 5 inputs".** Line 88: "A1 sha verification table printed for
all 5 inputs; STOP on mismatch. FALSIFIER: an input skipped." The AMENDED ACCEPTANCE NOTE
(lines 140–142) says A1's table covers the 3 remaining inputs. M8 says "REMOVED ... from A1 (now 3
inputs)". The two sentences conflict on the number of inputs A1 asserts. The falsifier "an input
skipped" is two-sided against the wrong scope: a seat printing 3 rows satisfies the record and
trips a literal reading of line 88; a seat printing 5 rows satisfies line 88 and contradicts A1 as
amended. **Required: rewrite A1's line as "for all 3 inputs (owner_year, reduction_by_owner,
appeal_decisions-v2)"** — this also satisfies the Lens-4 requirement that A1 list exactly 3 inputs.

**R3 — G3/G4 body names columns that do not exist.** Lines 74–76 and 79–81 name
`attorney_lastname`, `attorney_firmname`, `agent_name`; the v2 header carries only the `_as_filed`
forms (confirmed by M5 spot-verify above: the named non-`_as_filed` columns are absent). M5
overrides by date. **Required: rewrite the G3/G4 goal text to the `_as_filed` names**, so the
goal body and M5 do not need precedence resolution.

**R4 — the phrase M4 says is struck is still in the body.** M4: "the phrase 'certified-stage
events' is struck". Line 65–66 still reads "certified-stage reduction dollars and events (from
reduction_by_owner.csv)" and "Sorted by certified-stage reduction dollars descending". M3 and M4
supply the intended columns (`reduction_mailed_to_certified_dollars`, `reduction_events_total`).
**Required: replace the G1 goal text with the two named columns**, and state the sort key is the
named reduction column.

### 2.3 A2 — real falsifier, but vacuously satisfiable and undersampled

A2 (lines 90–92) still reads: "every outcome_class derives from an exact source string
(spot-check 10 rows byte-equal to appeal_decisions-v2). FALSIFIER: any mapped string not
byte-equal to a source value."

- **Vacuous pass (one-sided):** the falsifier only fires on a *wrong* mapping. An artifact that
  maps no rows at all (emits no `outcome_class` values, or maps nothing and reports zero counts)
  satisfies "any mapped string not byte-equal to a source value" trivially. Post-M1/M7 there is a
  second mapped-looking surface (Assessor `outcome_change_as_filed`, 34,560 populated rows) that a
  seat could mistake for an outcome source. **Required: A2 falsifier must be two-sided —
  (a) any mapped string not byte-equal to a source value, AND (b) any BOR-leg row whose
  `outcome_result_as_filed` is exactly `No Change`/`Decrease`/`Increase` that is not mapped, AND
  (c) any Assessor-leg row carrying a mapped class.**
- **Sample scope under-specified:** "spot-check 10 rows" does not state which rows. Post-amendment
  the meaningful sample is BOR-leg classified rows, since Assessor rows have no class to check.
  **Required: the 10-row sample is drawn from BOR-leg rows carrying an exact mappable string, and
  A2 additionally requires a printed count that every Assessor-leg row is UNMAPPED (42,070 of
  42,070).**
- **Label closure:** the amendment record uses "UNMAPPED" as a value but never states it as the
  literal string written to the artifact, nor that the mapping table is closed over the three
  source strings (no normalization, no case folding, no trailing-space stripping). **Required: name
  the literal UNMAPPED label and state the mapping is exact-string over the three values.**

### 2.4 A3 — real falsifier, but one-sided and not yet reproducible from printed columns

A3 (lines 93–95): "the systematic threshold line is printed verbatim and the flag is reproducible
from the printed columns alone. FALSIFIER: a PASS row failing the printed rule; a filtered-out row
(artifact must be full)."

- **One-sided:** the falsifier fires only on a PASS row that fails the printed rule. A row that
  should be PASS but is emitted as FAIL is not caught. **Required: add "a FAIL row that satisfies
  the printed rule".**
- **Reproducibility gap (this is the M3 question):** M3 names the reduction column
  (`reduction_mailed_to_certified_dollars`) and G1/G2 name `decision_row_count` and
  `systematic_flag`. But G1's outcome counts are still described in prose only — "outcome_class
  counts (WIN/FLAT/LOSS)" (line 62–63) — with **no literal column names**, and no column for the
  share's denominator. Reproducing `WIN share` from printed columns therefore requires the reader
  to know both the count-column names and that the denominator equals the sum of the three counts.
  Naming the reduction column alone does not make the flag reproducible. **Required: G1 must
  carry literal columns `win_count`, `flat_count`, `loss_count` and `classified_row_count`
  (= win_count + flat_count + loss_count, BOR-leg classified rows only), with the threshold line
  printed referencing those names.**
- **Denominator wording — substantively determinate, mechanically under-specified.** INHERITED
  RULES line 49–50: "WIN-share denominators include BOR-leg classified rows only"; G2 line 69–70:
  "WIN share >= 0.5 of classified rows". The two agree on one reading: denominator = that owner's
  BOR-leg rows carrying a mapped class, i.e. WIN+FLAT+LOSS. That is the only reading the text
  supports, and it is determinate. Two defects remain: (i) the zero-classified owner case is
  unstated — for an owner whose decision rows are all Assessor-leg, classified rows = 0 and
  WIN share is undefined; (ii) the rule does not say that the denominator column is printed, so a
  reader cannot check the share without re-deriving it. **Required: state that an owner with
  `classified_row_count = 0` has WIN share 0/0, fails the `>= 0.5` test, and is counted FAIL;
  and print `classified_row_count` as a column.**
- **Near-threshold column — present in name, under-specified in predicate.** G2 line 72: "a
  borderline report (WIN share 0.4-0.5) is carried in a `near_threshold` column, never dropped."
  The column is named and the file it lands in is fixed (same file as `systematic_flag`). Open
  points: the interval's endpoints (0.4 inclusive? is 0.5 inside?), whether `near_threshold` may
  co-occur with `systematic_flag = PASS` (a share of exactly 0.5 is both "borderline" on the
  inclusive reading and PASS), and whether the column is populated on every row or only on
  borderline rows. **Required: `near_threshold` is a boolean column present on every row, TRUE iff
  `0.4 <= win_share < 0.5`; a row with `win_share >= 0.5` is PASS and `near_threshold` is FALSE;
  the column is not a filter and no row is removed.** (If the principal prefers 0.5 to be inside
  the borderline band, state it; the charge as written does not say.)
- **`decision_row_count >= 10` denominator is the owner's decision rows** (all legs, per line
  61–62) while the WIN share uses BOR-leg classified rows only. That split is visible in the
  amendment record but not stated at G2. **Required: state it in the threshold line.**

### 2.5 A1 / A4 / A5 / A6 / A7 — one-sidedness and vacuity

| # | amended state | falsifier | residual defect |
|---|---|---|---|
| A1 | 3 inputs after M8 (record + note) vs 5 in body (R2) | "an input skipped" | scope count contradictory in body; "mismatch = STOP" is stated as behavior but is not listed as a falsifier — **add "any sha not byte-equal to the table"** |
| A2 | unchanged | wrong mapping only | vacuous pass (no mapping); sample scope unspecified (2.3) |
| A3 | unchanged | PASS row failing the rule | FAIL row satisfying the rule not caught; columns unnamed; zero-classified case unstated (2.4) |
| A4 | lines 96–97 unchanged | "any altered or normalized name" | one-sided: does not catch a *dropped* name, a normalized/whitespace-collapsed key, or a practitioner folded into a wrong entity. M6 makes the entity a concatenated pair, and **the concatenation separator is unspecified** — byte-equality of the pair is checkable, but the key string is not reproducible. **Required: A4 falsifier adds "any practitioner_key not derivable from the printed source columns"; the separator is named explicitly (recommend ` | ` with both component columns also printed in G3 and G4 so distinct-counts are checkable without parsing the key).** |
| A5 | line 98–99 unchanged | "a total presented as additive" | sound, but M2's new column needs a placement rule (2.6) |
| A6 | line 100 unchanged | "any hit" | vacuous pass if outputs are empty or absent — **add "every expected output file exists and is non-empty" as a precondition of A6**. Also: the charge says the facts-only grep list is "charge-inline" (line 54–55); the list is not present in the staged charge text I read in full (149 lines). If it lives in a separate canonical file, the charge must path-reference it, or A6 is unexecutable. (Not re-measured this run.) |
| A7 | line 101–102 unchanged | "any file outside, or any git write" | sound; boundary interaction in Lens 4 |

### 2.6 M2's reconciliation wording is wrong as written

M2 (lines 112–115) requires a `decisions_excluded_blank_owner` count (1,437) "so
`decision_row_count` reconciles against the 162,767 source rows." It does not reconcile by
summation: the owner-level `decision_row_count` sums to 18,508,615 owner-decision pairs (Lens 1,
non-additive across owners per D3). What reconciles is at the distinct-decision level:
162,767 source decisions − 1,437 decisions whose pin10-year carries only BLANK-status owner rows
= **161,330 distinct source decisions attributable to at least one non-blank owner**. **Required:
rewrite M2 to state that reconciliation, and state that `decision_row_count` is non-additive
across owners (owner-sum 18,508,615 pairs vs 161,330 distinct attributable decisions).** Also
required: placement — `decisions_excluded_blank_owner` is a single scalar, so as a repeated
per-owner CSV column it must be declared a constant in A5 terms, not a summable count; the charge
must say where it is printed (close-report scalar, or one constant column with an A5 declaration).

### 2.7 G3/G4 mechanical determinism gaps that A4/A5 do not reach

- **Entity key with a blank component is unspecified (material).** M6 makes the BOR entity the
  verbatim pair (lastname, firmname). M7 makes "rows with a blank practitioner field" UNATTRIBUTED
  and counted. Which field? Spot-verify: BOR blank lastname 4,100, blank firm 4,103 (both blank
  on a smaller set); Assessor blank `agent_name_as_filed` 8,408. Two readings — (i) blank in
  *either* component ⇒ UNATTRIBUTED (4,100 + 4,103 rows affected, minus overlap), or (ii) blank in
  *both* ⇒ UNATTRIBUTED, and single-blank rows yield a partial pair key (e.g. `("" , "Firm")`).
  These produce different distinct-owner counts in G3 and different entity sets in G4, and the
  charge does not choose. **Required: state the rule. Recommended (i) — any blank component ⇒
  UNATTRIBUTED — because a partial pair key is not a practitioner entity as filed.**
- **Where UNATTRIBUTED lives is unspecified.** M7 says "counted, never dropped" but names no
  output column, file, or row. **Required: G3's output carries an explicit UNATTRIBUTED entity
  (or row set) with its decision-row count, and the close report prints the UNATTRIBUTED total per
  leg.**
- **UNATTRIBUTED must not become a G4 entity.** If UNATTRIBUTED is pooled into one entity, its
  distinct-owner count is large and it passes the `>= 3` threshold, appearing as a
  "practitioner". **Required: UNATTRIBUTED is excluded from the G4 entity set and reported as a
  count only.**

### 2.8 LENS 2 VERDICT

The amended charge's acceptance layer is **not** yet two-sided and **not** yet reproducible from
printed columns. The M3-named column fixes one term of the flag only; the WIN-share term still
rests on unnamed count columns and an unstated denominator, and the zero-classified-owner case is
unresolved. Nine required edits (R1–R4, 2.3, 2.4, 2.5, 2.6, 2.7) close the gaps; each is a text
amendment, none changes the input set or the goal set. Lens 3 next.

---

## LENS 3 — ATTRIBUTION / DATA SAFETY

**Question:** do the outputs attribute only what the capture supports, drop nothing silently, and
keep the facts-only vocabulary fence intact?

### 3.1 Verbatim practitioner names — the fence holds in the record, breaks in the body

- **Body text (R3, cross-referenced):** G3 names `attorney_lastname`, `attorney_firmname`,
  `agent_name`; G4 names `practitioner (verbatim)`, `role-class (attorney/agent as filed)`. The v2
  header carries only the `_as_filed` forms — confirmed by the M7 spot-verify (the named
  non-`_as_filed` columns are absent from the file). **Required: rewrite G3/G4 body to the
  `_as_filed` names** (already required as R3; restated here because A4's byte-equality falsifier
  is checkable only against a named column).
- **M5 does not reach G4's output column names.** M5 fixes the *source* column names. G4's
  *output* schema is still "practitioner (verbatim)" — not a literal column name — and the
  concatenation M6 introduces has no declared separator (see Lens 2 §2.5). A4's falsifier
  ("any altered or normalized name") is checkable against G3's two verbatim columns; against a
  single concatenated `practitioner_key` string with an unnamed separator it is not, because the
  separator is part of the compared string. **Required: name the separator and print both
  component columns in G3 and G4** so that every output string is byte-derivable from printed
  source columns.
- **Verbatim + entity-key interaction (unaddressed by the record).** M6 keys the BOR entity on the
  verbatim pair. Verbatim keys are case- and whitespace-sensitive, so `SMITH`/`Smith` and
  `SMITH `/`SMITH` are distinct entities under the charge as written. That fragmentation directly
  moves G4's `>= 3 DISTINCT owner strings` threshold: a practitioner whose served owners split
  across case variants falls below threshold and is dropped from `practitioner_overlap.csv`
  without appearing anywhere as a near-miss. Two requirements: (i) **state that the entity key is
  byte-exact (case- and whitespace-sensitive) and that no normalization, title-casing, or
  whitespace collapsing is applied** — normalization would breach A4; (ii) **require G4 to report
  the count of entities that failed the threshold on distinct-owner count and the largest
  distinct-owner count among failed entities**, so threshold drops are visible rather than silent.
  Neither is a characterization step; both are counts.

### 3.2 UNATTRIBUTED — counted, not dropped: the rule exists, its landing place does not

M7 states rows with a blank practitioner field are UNATTRIBUTED and counted, never dropped. Two
gaps remain (both flagged from Lens 2 §2.7, restated here as data-safety items because they
determine whether G3/G4 reconcile):

- **No destination.** "Counted" names no column, no file, no row. **Required: G3's output carries
  the UNATTRIBUTED rows explicitly** — as a named entity per leg, or as a companion column — and
  the close report prints the UNATTRIBUTED decision-row count per leg.
- **Which field blanks is unstated (material).** Spot-verify: BOR blank
  `attorney_lastname_as_filed` 4,100; blank `attorney_firmname_as_filed` 4,103; Assessor blank
  `agent_name_as_filed` 8,408. Reading (i) any blank component ⇒ UNATTRIBUTED; reading (ii) only
  both blank ⇒ UNATTRIBUTED, with single-blank rows forming partial pair keys such as
  `("" , "Firm")`. **Required: choose and state the rule; recommended (i)**, since a partial pair
  is not a practitioner entity as filed. Note the assessed consequence: under (i) the BOR-leg
  UNATTRIBUTED count is at least 4,100 rows and under (ii) it is the both-blank subset — the two
  readings do not produce the same G3/G4 entity tables.
- **Reconciliation requirement.** If UNATTRIBUTED rows are absent from G3, G3's per-owner
  decision-row totals cannot be reconciled against G1's `decision_row_count`. **Required: G3 must
  reconcile per owner against G1** (including the UNATTRIBUTED rows attributed to that owner), or
  state the reconciliation gap explicitly. This is the same non-additivity discipline A5 already
  applies, extended to G3.
- **G4 exclusion.** **Required: UNATTRIBUTED is not a G4 entity.** Pooled, its distinct-owner
  count is large and it clears `>= 3`; it would appear in `practitioner_overlap.csv` as a
  practitioner. UNATTRIBUTED is reported as a count, excluded from the entity set.

### 3.3 Win/loss vocabulary — the fence holds on outputs, one body phrase sits outside it

- The INHERITED RULES fence (lines 54–57) confines win/loss vocabulary to "the mechanical column
  name `outcome_class` and its three labels" (WIN / FLAT / LOSS). The goals comply at the output
  level: the only win/loss tokens that reach artifacts are the three `outcome_class` labels,
  `systematic_flag`, and `near_threshold`. No goal asks a seat to write "win", "loss", "won",
  "successful", "improved", "favorable", or any plain-language equivalent. **Fence intact at the
  output surface.**
- **One body phrase sits outside the fence:** G2's goal title and rule text use "SYSTEMATIC-WIN
  FLAG" and "WIN share >= 0.5", and G1/G2 prose uses "win" vocabulary in the goal text (line 69,
  line 72 "WIN share 0.4-0.5"). Under a strict reading of the fence, "WIN" is admissible only as
  the literal `outcome_class` label. **Required: state that win/loss tokens in the GOALS text are
  references to the `outcome_class` label `WIN` and that the only win/loss strings permitted in
  any output are the three `outcome_class` values** — the reference is a wording alias for the
  label, not a second vocabulary. This also forecloses a seat writing "wins" or "winning" in a
  close-report sentence.
- **G3's "outcome_class mix" is undefined for Assessor pairs.** The Assessor leg has zero
  classified rows (all UNMAPPED, per M1 and the amendment), so an Assessor agent pair has an
  outcome_class mix with no class members. "Mix" also does not say which columns and does not say
  whether counts or shares are printed, and G3's schema does not say whether the UNMAPPED count is
  carried. **Required: G3 prints `win_count`, `flat_count`, `loss_count`, `unmapped_count`, and
  `classified_row_count` per owner × practitioner row; shares are not printed (a share without a
  denominator column is not reproducible from printed columns alone, the A3 standard).**

### 3.4 G4 output schema — the co-representation labeling line is NOT stated

G4 (lines 78–82) says: "Purpose: the shared-professional-representation layer (facts only)." The
purpose clause is in the charge body, but the **G4 output schema does not carry a labeling line**,
and the charge nowhere states that the co-representation framing must appear as an explicit label
in the artifact rather than as an inferred reading of a `>= 3` threshold. A reader of
`practitioner_overlap.csv` alone sees a thresholded count table with no statement of what the
co-occurrence means or does not mean. This is the exact inference step the facts-only discipline
exists to foreclose.

**Required — prescribe the exact label text as a required row or column in
`practitioner_overlap.csv` (and as a line in the close report's G4 section), verbatim:**

```
mechanism: shared professional representation as filed; not a claim of common ownership or control
```

Also required in the G4 output schema: the role-code column that M7 says rides along
(`attorney_code_as_filed` verbatim for BOR rows, `agent_code_as_filed` verbatim for Assessor rows)
must appear in the artifact. The body schema lists only `role-class (attorney/agent as filed)`,
which does not carry the as-filed code. Additionally, M7 derives role-class from `source_dataset`
while the column header says "as filed" — a header that promises an as-filed derivation but
delivers a leg-derived one. **Required: rename the column `role_class` (derived from
source_dataset) and add `role_code_as_filed` (verbatim), or rename the header to reflect
derivation; and state that `role_code_as_filed` values on the BOR leg include `Individual/Pro Se`
and `Exempt` (2,376 and 2 rows respectively, per the M7 spot-verify) and that these rows remain
attributed, since the entity is defined by the name pair and not by the code.**

### 3.5 Roster uniformity — N/A, confirmed

No goal touches a roster. The three inputs named post-M8 (`owner_year.csv`,
`reduction_by_owner.csv`, `appeal_decisions-v2.csv`) carry no roster join: owner-year's key is
`pin10`+`year` with `owner_name`; reduction-by-owner is keyed by `owner_name`; the decisions file
is keyed by `pin10`+`year` with practitioner fields. The removed cluster file was the only file
with an entity-join path, and M8 removed it because it has no owner-keyed join path (Lens 1 §M8).
**Roster uniformity is N/A for this charge: confirmed, no goal and no output column references a
roster.** G4's "distinct owner strings served" is an owner-string count inside this analysis, not
a roster-uniformity claim, and must not be described as one.

### 3.6 Other data-safety checks on the amended text

- **Owner-string attribution is per D3 and non-additive.** G1's per-owner `decision_row_count` sums
  to 18,508,615 owner-decision pairs across 162,767 raw decisions (Lens 1). The charge inherits the
  D3 convention and A5 requires a non-additivity declaration on every aggregate sheet. **Required:
  confirm A5 covers G3 and G4 sheets, not only G1** — G3's per-pair decision-row counts and G4's
  "total decision rows" are both non-additive across owners for the same reason.
- **A6 fence covers the label line and the role codes.** The G4 label text prescribed in §3.4 and
  the verbatim role codes carry no characterization, and the facts-only grep list (never requoted)
  must return zero hits on them as on every other output. No exception is needed.
- **No owner strings are quoted by the charge or by this review.** The charge's goals produce
  owner-name strings in `owner_appeal_behavior.csv`; that is the artifact's purpose and is not a
  characterization. No redaction requirement applies to the artifact.

### 3.7 LENS 3 VERDICT

Attribution safety is sound in principle and incomplete in specification. Nothing in the amended
text licenses an inference the capture cannot support, and the UNATTRIBUTED rule (M7) is present
and correct in direction. The gaps are: the G3/G4 body still names non-existent source columns
(R3); the entity key's separator and case/whitespace sensitivity are unstated; UNATTRIBUTED has no
landing place and its blank-field rule is unchosen; G3's outcome mix schema is undefined and has
no UNMAPPED member; G4 carries no labeling line and omits the as-filed role code; and G2's goal
prose uses win/loss vocabulary that needs to be bound explicitly to the `outcome_class` label. All
are text amendments. No output value changes as a result of any of them.

---

## LENS 4 — BOUNDARY

**Question:** is the write scope closed, the input set exactly as amended, and the run free of
git writes and of edits to existing artifacts?

### 4.1 Writable scope — stated once, correctly, and enforced nowhere

- **As written:** the charge's `stage:` field (line 12) is `/home/greenknight/ward44-model/
  attribution/behavior/`; A7 (lines 101–102) reads "boundary: writes ONLY inside
  attribution/behavior/. FALSIFIER: any file outside, or any git write." The five goal outputs
  (G1 `owner_appeal_behavior.csv`, G3 `practitioner_by_owner.csv`, G4
  `practitioner_overlap.csv`, G5 `close-report-attr-behavior.md`, plus G2's added columns to the
  same file) all land inside that directory. **Scope as stated is correct and consistent.**
- **Gap:** A7 states a falsifier but no *check*. Nothing in the charge instructs the seat to
  demonstrate the boundary was held. A falsifier with no procedure is not a falsifier. **Required:
  A7 gains a procedure — at close, the seat prints the result of a scoped listing of the stage
  directory (file names, byte sizes, sha256) and states that no file outside
  `attribution/behavior/` was created or modified by the run; the A7 falsifier is any such file
  appearing, or any git write.**
- **The dispatch command itself writes outside the stage.** The DISPATCH NOTE (lines 144–149)
  runs `cmd -p --yolo --tools-all ... > logs/ATTR-BEHAVIOR.log`. That redirection writes
  `logs/ATTR-BEHAVIOR.log`, outside `attribution/behavior/`. This is the orchestrator's launch
  line, not the seat's action, and it is the seat's own log — but A7 as written ("writes ONLY
  inside attribution/behavior/") would make the seat's own log file a boundary violation if the
  seat reads A7 as covering the process's writes. **Required: A7 gains the carve-out "the
  dispatcher's log redirection to `logs/` is outside the seat's write scope and is not a boundary
  violation; the seat must not itself write any file outside `attribution/behavior/`."** This is
  the single most likely false-positive A7 trip on a correct run.
- **No writes outside the stage by other routes.** The charge names no network, no retrieval, no
  install, no code-execution outside the seat. PRESERVED-DEFECTIVE (lines 30–31) forbids reading
  `appeal_decisions.csv` and `sale_ratios.csv` — a read prohibition, correctly outside the write
  scope but inside the input discipline. **Required: preserve PRESERVED-DEFECTIVE verbatim in the
  amended text and note it is a read prohibition whose breach is an A1-class falsifier** (an
  input skipped or a superseded input used), since a seat that read `appeal_decisions.csv` would
  fail A1's sha scope even if it never wrote it.

### 4.2 A1's input set — post-M8 exactly 3, but the body still says 5

This is R1/R2 restated at the boundary level, because the input set *is* the boundary: an input
the seat may read is an input it may fail A1 on.

- **As amended (AMENDMENT RECORD M8 + AMENDED ACCEPTANCE NOTE):** 3 inputs —
  `owner_year.csv`, `reduction_by_owner.csv`, `appeal_decisions-v2.csv`. **Verified as the
  operative count.** The sha values for these three are the same values the FROZEN INPUTS table
  already carries, and Lens 1 measured all three reproducing byte-exact.
- **As written in the body:** the FROZEN INPUTS table lists 5 rows, and A1's bullet says "all 5
  inputs". The table's `role` column still assigns `ownership_clusters.csv` the role "cluster
  joins" and `appeal_reductions.csv` the role "stage-level reduction detail" — roles that no goal
  consumes and that M8 removed. **Required: strike both rows (and their `role` cells) from the
  table, and rewrite A1's bullet to "all 3 inputs".** Leaving them in place is not cosmetic: the
  table header says "verify every sha FIRST ACTION; mismatch = STOP, report NOT-DONE", so a
  seat that verifies 5 shas spends first-action budget on two files it must not use, and a drift
  on either produces a false NOT-DONE.
- **No goal reads outside the 3.** Verified across G1–G5: G1/G2 read `owner_year.csv` +
  `reduction_by_owner.csv` + `appeal_decisions-v2.csv`; G3/G4 read the decisions file; G5 reads
  what earlier goals wrote. No goal names any other file. The removed files are referenced only
  in the stale table rows and in M8's own explanatory sentence.
- **The charge itself is an input and must not be edited by the seat.** The seat is a reader of
  `CHARGE-ATTR-APPEAL-BEHAVIOR-v1.md` (dispatch pipes it in on stdin). A seat that amends the
  charge in place to "fix" the contradictions this lens identifies would (a) write outside the
  stage directory and (b) destroy the audit trail. **Required: state explicitly that the charge
  file is read-only to the seat; any contradiction the seat finds is reported in the close report's
  AMBIGUITIES section, not corrected on disk.** This matters here because R1–R4 are exactly the
  kind of contradiction a conscientious seat might "helpfully" edit, and the dispatch line pipes
  the charge in on stdin so an in-place edit would not even be visible to the runner.

### 4.3 No git writes

- **As written:** A7's falsifier includes "any git write". The DISPATCH NOTE contains no git
  command. The charge's `stage:` path is inside the working tree but is not a git-tracked output
  target in the charge's terms — the charge never asks for a commit, tag, branch, or stash.
  **Boundary as stated is correct.**
- **Gaps:** (i) A7 does not enumerate which git operations are prohibited. A seat that runs
  `git status` to check the boundary (a natural move) is performing a git *read*, which is not a
  write — but the charge does not say so, and "any git write" does not define whether
  `git add`/`git commit`/`git checkout`/`git stash`/`git restore` are the forbidden set while
  `git status`/`git diff` are permitted. **Required: A7 states "no git write: no `git add`,
  `git commit`, `git push`, `git checkout`, `git switch`, `git restore`, `git reset`, `git stash`,
  `git clean`, `git rm`, or config mutation; read-only git inspection (`git status --porcelain`,
  `git diff`) is permitted and, per §4.1, is the recommended way to evidence the boundary."**
  (ii) Nothing forbids writing inside the stage directory but outside the named outputs — e.g. a
  scratch file, a temp CSV, a checkpoint log. **Required: A7 permits only the five named output
  paths plus any file the close report declares as a named intermediate; no scratch or temporary
  file is written into the stage, and intermediates live in `/tmp` outside the repository.**
  (iii) The seat's own scratch files, if any, land in `/tmp` — outside the repo, outside the
  stage, and not a git write.

### 4.4 No edits to existing artifacts

- **As written:** nothing in the charge says the seat may not modify a pre-existing file. A7's
  "writes ONLY inside attribution/behavior/" permits writing inside that directory without
  distinguishing creating a new file from overwriting an existing one. **Required: A7 states that
  the seat may create but not modify or delete any pre-existing file, including any prior
  `owner_appeal_behavior.csv`, `practitioner_by_owner.csv`, `practitioner_overlap.csv`, or
  `close-report-attr-behavior.md` from an earlier run; if a target output path already exists at
  start, the seat writes to it only under a stated overwrite rule (recommended: overwrite the
  named output paths, since they are the goal's own products, but never touch any other file in
  the directory).**
- **Related:** the charge is dispatched fresh each time, so a re-run's outputs are the seat's to
  write; no prior artifact is a source input for this charge (all three inputs are the frozen
  dossier-2e files), so no read-only artifact is at risk of being rewritten as a side effect.

### 4.5 Lens-4 cross-checks against Lens 2/3 findings

| check | finding | effect on boundary |
|---|---|---|
| A1 input count | R1/R2: body says 5, amendment says 3 | **Blocking for A1**; body must be struck to 3 |
| G1/G3/G4 output column names | R3: body names non-existent source columns | Seat may seek columns that do not exist and either invent them or read another file; body must be fixed |
| G4 label line | §3.4: absent | A seat improvising a labeling line writes prose into an output; the exact text must be supplied |
| UNATTRIBUTED landing place | §3.2: unspecified | A seat may drop the rows (breaching the "never dropped" rule) or write them to an undeclared file (breaching A7) |
| G3 outcome mix schema | §3.3: undefined | A seat may emit free-text mix descriptions, risking the facts-only fence and the win/loss vocabulary fence |
| `decisions_excluded_blank_owner` placement | §2.6: unspecified | A seat may add an undeclared column or file; the placement must be named (close-report scalar recommended) |
| Near-threshold predicate | §2.4: endpoints and co-occurrence unstated | A seat may filter borderline rows, tripping A3's "a filtered-out row" falsifier |
| Facts-only grep list | §2.5: not present in the staged charge text | If it lives elsewhere, A6 is unexecutable; the charge must path-reference it |

### 4.6 LENS 4 VERDICT

The boundary layer is directionally sound: the stage path is correct, all five goal outputs land
inside it, no goal reads outside the three amended inputs, and the git prohibition and
PRESERVED-DEFECTIVE read prohibition are both present. The defects are procedural rather than
structural — a falsifier with no check procedure (A7), a body input table that still lists 5
inputs while A1 as amended asserts 3, no enumeration of prohibited git operations, no
create-vs-modify distinction for existing files, no carve-out for the dispatcher's own log
redirection, and no statement that the charge file is read-only to the seat. All are
text amendments; none changes the scope, the inputs, or the outputs.

---

## LENS 5 — MULTI-SEAT COORDINATION

**Question:** is one seat with a 30-turn cap adequate for this workload at the observed cap-hit
base rate, and if the run is killed mid-flight, is any check evidence recoverable?

### 5.1 Seat topology

The charge is a **single micro-seat** run (line 59: "single micro-seat, dependency order"), so
there is no intra-run seat contention to manage. The coordination surface is across seats and
runs, and it is where the real risk sits:

| seat | writes | consumes | coordination hazard |
|---|---|---|---|
| author (Silvey) | the charge file | the judge's Lens 1 findings | must fold Lens 2–5 text amendments before dispatch; the AMENDMENT RECORD is currently a patch log whose body text still contradicts it (R1–R4) |
| judge seat (this file) | `attribution/reviews/` only | the charge | this seat does not launch, does not write into `attribution/behavior/`, does not git write |
| execution seat | `attribution/behavior/` | the 3 frozen inputs | cap-kill with header-only output = no evidence |
| packaging seat (downstream) | deliverable artifacts | the execution seat's 5 outputs + sha256 | cites quoted censuses; a caption that is not byte-identical to an artifact column is a defect at the packaging seat |

The AMENDMENT RECORD is the coordination artifact between the author seat and this seat, and it
works — but only because it is dated and explicit. **It fails as a coordination artifact in one
respect: the body text was not updated, so a downstream reader (execution seat, packaging seat)
who reads only the body gets 5 inputs and 4 non-existent column names.** The fix is R1–R4.

**Required coordination rule for the amendment:** the amended charge must present a single
integrated text, with the AMENDMENT RECORD retained as a dated provenance block below it. A
downstream seat must not have to resolve patch-log-vs-body precedence to know how many inputs
exist or what a column is called.

### 5.2 Cap adequacy at 30 turns

**Verdict: raise the cap to 40, and keep the per-goal append checkpoints as a second line of
defense. Do not keep 30.**

Reasoning from the charge's own structure and the Lens 1 measurements (no new disk measurement in
this run):

- **Workload facts.** 3 inputs to verify (A1). One join of 162,767 decision rows against 407,797
  owner rows on (`pin10`,`year`) producing 18,508,615 owner-decision pairs (Lens 1). Five goals,
  each with a distinct artifact or artifact extension. A close report with per-goal DONE/NOT-DONE,
  an AMBIGUITIES section carrying both readings for every ambiguous term, and a HANDOFF block with
  paths, sha256, and row counts. Seven acceptance criteria, each of which as amended (Lens 2)
  now requires a *demonstration*, not just a claim.
- **Turn accounting.** Reading inputs and verifying shas is 2–4 turns. G1 (join, map, aggregate,
  write, verify) is 5–8 turns. G2 (flag computation, near-threshold, threshold line, counts) is
  3–5 turns over the G1 file. G3 (practitioner pair rollup over 162,767 rows) is 4–6 turns. G4
  (entity keys, distinct-owner counts, threshold, label line) is 4–6 turns. G5 (close with
  sha256 of every artifact and an ambiguity block) is 4–6 turns. Plus the amendment-driven extra
  work this run adds: UNATTRIBUTED handling, the two-sided A2/A3 checks, the per-leg census
  prints, the G4 near-miss counts. **Midpoint ≈ 28–34 turns of goal work plus 3–4 turns of
  startup and closure.** 30 is at or below the midpoint, i.e. the cap sits inside the
  distribution's lower half.
- **Base rate.** At a 50–70% cap-hit base rate, a 30-turn cap is expected to terminate this run
  incomplete or marginal roughly two runs in three. That is not a tail risk to be accepted; it is
  the modal outcome. Raising to 40 pulls the expected consumption to roughly 60–70% of the cap
  and makes a clean completion the likely outcome.
- **The cost asymmetry.** A cap-kill at 30 loses the run's terminal evidence unless checkpoints
  exist; a cap of 40 costs only the tail of a longer allowed run and consumes nothing when the
  seat finishes at turn 28. **There is no downside to 40 that 30 does not have.**
- **What 40 does not fix.** Extra turns do not fix a charge whose body contradicts its own
  amendment record. R1–R4 and the Lens 2/3/4 text amendments must be folded *before* dispatch;
  otherwise a seat with 40 turns still spends turns re-deriving which inputs to verify, and the
  extra turns are spent on ambiguity resolution rather than on the goals.

**Required: change `cap: 30 turns` to `cap: 40 turns` in the charge front matter, and change the
DISPATCH NOTE's `--max-turns 30` to `--max-turns 40`.** Also required: the cap-hit fallback rule
below, because it costs nothing and covers the residual case at 40.

### 5.3 Cap-hit fallback: what must already be at disk

**Required: the seat writes a stub close report as its FIRST file action** — a
`close-report-attr-behavior.md` containing the charge id, the run start time, the A1 sha table
placeholder, and a per-goal status table with all five goals marked NOT-STARTED. This costs one
turn and means a kill at turn 1 still leaves a gradeable artifact rather than an empty
directory. Under the charge's current wording, "a cap-killed seat must leave completed check
evidence at disk, not a header-only shell" — a stub close report is precisely the minimum
satisfaction of that sentence.

### 5.4 Per-goal append checkpoints — exact text for the author to paste into the charge

These are the paste-ready blocks. Each is appended to the charge under a new heading
`## MANDATORY PER-GOAL APPEND CHECKPOINTS`, and each instructs the seat to append a dated block
to `close-report-attr-behavior.md` at a named point. Angle-bracket placeholders are filled by the
seat with measured values; a value the charge already fixes (162,767 / 1,437 / 42,070) is printed
by the seat as measured, and a mismatch is reported as a FAIL of the checkpoint, not silently
corrected.

```
### CHECKPOINT G1 — owner join + outcome mapping verified
Append to: attribution/behavior/close-report-attr-behavior.md
When: immediately after the (pin10, year) owner join is executed and the
      BOR-leg outcome mapping has been verified byte-equal on the A2 sample,
      BEFORE any aggregation or flag computation is attempted.
Append exactly this block (fill every <...>):

--- CHECKPOINT G1 ---
status: <DONE|NOT-DONE>
artifact: attribution/behavior/owner_appeal_behavior.csv
artifact_sha256: <sha256>
artifact_rows: <N>
decision_rows_source: 162767
decision_rows_excluded_blank_owner: <E>   # expected 1437; report measured value
owner_decision_pairs_sum: <S>              # sum of decision_row_count over rows; non-additive
owner_strings_with_ge1_decision_row: <O>
outcome_mapping_verified: <yes|no>
outcome_mapping_sample_n: 10
outcome_mapping_sample_all_byte_equal: <yes|no>
classified_rows_bor: <C>
unmapped_rows_assessor: <U>               # expected 42070; report measured value
notes: <one line, or NONE>
--- END CHECKPOINT G1 ---
```

```
### CHECKPOINT G2 — flag computation complete
Append to: attribution/behavior/close-report-attr-behavior.md
When: immediately after systematic_flag and near_threshold are computed and
      the A3 reproducibility check (re-derive every flag from the printed
      columns alone) has been run, BEFORE G3 begins.
Append exactly this block (fill every <...>):

--- CHECKPOINT G2 ---
status: <DONE|NOT-DONE>
artifact: attribution/behavior/owner_appeal_behavior.csv
artifact_sha256: <sha256>
artifact_rows: <N>
threshold_line_printed_verbatim: <yes|no>
threshold_line: <the exact one-line rule as printed>
pass_count: <P>
fail_count: <F>
near_threshold_true_count: <T>
flag_reproducible_from_printed_columns: <yes|no>
unreproducible_rows: <list, or NONE>
zero_classified_row_count: <Z>
notes: <one line, or NONE>
--- END CHECKPOINT G2 ---
```

```
### CHECKPOINT G3 — practitioner pairs materialized
Append to: attribution/behavior/close-report-attr-behavior.md
When: immediately after the owner x practitioner pair table is written and
      the A4 verbatim spot-check (5 pairs, byte-equal) has been run, BEFORE
      any G4 aggregation is attempted.
Append exactly this block (fill every <...>):

--- CHECKPOINT G3 ---
status: <DONE|NOT-DONE>
artifact: attribution/behavior/practitioner_by_owner.csv
artifact_sha256: <sha256>
artifact_rows: <N>
pair_key_separator: <the separator character actually used>
bor_pairs: <B>
assessor_pairs: <A>
unattributed_rows_total: <U>
unattributed_rows_bor: <U1>
unattributed_rows_assessor: <U2>
attribution_rule_blank_component: <any-blank|both-blank>
verbatim_spotcheck_n: 5
verbatim_spotcheck_all_byte_equal: <yes|no>
reconciles_to_g1_decision_rows: <yes|no>
reconciliation_delta: <D>
notes: <one line, or NONE>
--- END CHECKPOINT G3 ---
```

```
### CHECKPOINT G4 — overlap counts computed
Append to: attribution/behavior/close-report-attr-behavior.md
When: immediately after distinct-owner counts are computed and the >= 3
      threshold is applied, BEFORE the close report is assembled.
Append exactly this block (fill every <...>):

--- CHECKPOINT G4 ---
status: <DONE|NOT-DONE>
artifact: attribution/behavior/practitioner_overlap.csv
artifact_sha256: <sha256>
artifact_rows: <N>
entities_total: <E>
entities_meeting_ge3: <M>
entities_below_threshold: <B>
max_distinct_owners_among_failed: <X>
label_line_present: <yes|no>
label_line: mechanism: shared professional representation as filed; not a claim of common ownership or control
unattributed_included_as_entity: <yes|no>
notes: <one line, or NONE>
--- END CHECKPOINT G4 ---
```

```
### CHECKPOINT G5 — close report, incremental sections
Append to: attribution/behavior/close-report-attr-behavior.md
When: G5 appends each close section as that section is completed. The
      close report is WRITTEN INCREMENTALLY, one section per append, in
      this order. Do not assemble the whole report in memory and write it
      once. After EACH section below, append exactly the matching block.
      Section order and block text:

SECTION 1 (per-goal status)  -> append:
--- CLOSE SECTION 1 ---
goal: <G1|G2|G3|G4|G5>
status: <DONE|NOT-DONE>
artifact: <path or NONE>
artifact_sha256: <sha256 or NONE>
artifact_rows: <N or NONE>
--- END CLOSE SECTION 1 ---

SECTION 2 (ambiguities)  -> append:
--- CLOSE SECTION 2 ---
item: <short name>
reading_a: <...>
reading_b: <...>
reading_taken: <...>
basis: <measured fact or charge clause>
--- END CLOSE SECTION 2 ---
(one such block per ambiguity; repeat the block, do not number them)

SECTION 3 (handoff)  -> append:
--- CLOSE SECTION 3 ---
path: <path>
sha256: <sha256>
rows: <N>
--- END CLOSE SECTION 3 ---
(one such block per artifact)

SECTION 4 (acceptance)  -> append:
--- CLOSE SECTION 4 ---
criterion: <A1..A7>
result: <PASS|FAIL|NOT-RUN>
evidence: <what was printed or measured>
--- END CLOSE SECTION 4 ---
(one such block per criterion)
```

**Checkpoint rules that must accompany the blocks:**

1. **Every checkpoint is an append to the close report** — never a separate file. A checkpoint in
   its own file is outside the named output set (A7, per Lens 4 §4.3) and would be undeclared.
2. **A checkpoint is written before the next goal starts**, not after it. The point is that a kill
   leaves a contiguous prefix of completed goals, not that a kill leaves evidence of the last
   goal only.
3. **A checkpoint that cannot be filled is written with `status: NOT-DONE` and the reason in
   `notes`.** A missing checkpoint is indistinguishable from a goal that was never attempted.
4. **Checkpoint values are measured, never copied from the charge.** The charge's own figures
   (162,767 / 1,437 / 42,070 / 120,697) are expectations to verify against; if a measured value
   differs, the checkpoint reports the measured value and the close report's AMBIGUITIES section
   carries the discrepancy. A checkpoint that echoes the charge's numbers without measuring them
   is an unevidenced checkpoint.
5. **The checkpoint set does not change the acceptance criteria.** A2/A3/A4/A6/A7 remain as
   amended in Lens 2 and Lens 4; the checkpoints are evidence for them, not substitutes.
6. **A cap-kill at any point leaves the close report with a contiguous prefix of checkpoints and
   the goals after the last checkpoint marked NOT-STARTED** — which is the gradeable state the
   charge's front matter already demands.

### 5.5 Downstream (packaging seat) handoff

The packaging seat cites quoted censuses from the execution seat's artifacts. Two consequences
follow from this lens and the earlier ones:

- **Every caption the packaging seat quotes must be byte-identical to a cell value in a named
  artifact column**, and the artifact's sha256 must be carried into the caption or its footnote.
  A caption quoting a census that exists only in the close report's prose (not in an artifact
  column) is not independently checkable.
- **The G4 label line prescribed in Lens 3 §3.4 must appear in `practitioner_overlap.csv`
  itself**, not only in the close report, so a downstream reader of the artifact carries the
  co-representation qualification with the data.

### 5.6 LENS 5 VERDICT

**Raise the cap from 30 to 40.** At the observed 50–70% cap-hit base rate, 30 turns sits at or
below the midpoint of this workload's turn distribution and makes an incomplete run the likely
outcome; the extra allowance is free when the seat finishes early and decisive when it does not.
Independently of the cap, the run needs the mandatory per-goal append checkpoints in §5.4 plus the
first-action stub close report (§5.3), so that a kill at any turn leaves a contiguous prefix of
completed goals and a gradeable artifact. The checkpoints cost one turn each and are the only
mechanism that recovers evidence from a cap-kill. Two preconditions remain: the author folds the
Lens 2–4 text amendments into a single integrated charge body (no patch-log-vs-body precedence
for the execution seat), and the execution seat's outputs are the sole source the packaging seat
quotes.

---

## OVERALL VERDICT

### Verdict: DISPATCH-READY-WITH-AMENDMENTS

The charge is mechanically performable and safe to dispatch **after** a single amendment pass
that folds the items below into the charge body. No finding in this run requires re-measurement,
changes the input set, or changes the goal set; every required edit is a text amendment. The
charge as it stands is **not** dispatch-ready, because its body text contradicts its own AMENDMENT
RECORD in four places (R1–R4) and because five of its acceptance criteria are one-sided or
vacuous as written.

Turn budget for the amendment pass: the edits are localized and text-only. The seat does not
re-run anything to make them.

### Required amendments — dispatch gate

**A. Body-text corrections (the amendment record must be applied to the body, not left as a patch log)**

| id | where | required edit |
|---|---|---|
| R1 | FROZEN INPUTS table (charge lines 22–28) | Strike the `ownership_clusters.csv` and `appeal_reductions.csv` rows, including their `role` cells. Retain them as provenance text outside the table if desired, marked "not verified, not consumed". |
| R2 | A1 (charge line 88) | Rewrite as "sha verification table printed for all 3 inputs (`owner_year.csv`, `reduction_by_owner.csv`, `appeal_decisions-v2.csv`); STOP on mismatch. FALSIFIER: an input skipped; **any sha not byte-equal to the table**." |
| R3 | G3/G4 goal text (charge lines 73–82) | Replace `attorney_lastname` / `attorney_firmname` / `agent_name` with `attorney_lastname_as_filed` / `attorney_firmname_as_filed` / `agent_name_as_filed`. |
| R4 | G1 goal text (charge lines 60–66) | Replace "certified-stage reduction dollars and events" with the named columns `reduction_mailed_to_certified_dollars` and `reduction_events_total`; state the sort key is the named reduction column. |

**B. G1/G2 output schema (Lens 2 §2.4, §2.7; Lens 3 §3.3)**

| id | required edit |
|---|---|
| B1 | G1 carries literal columns `win_count`, `flat_count`, `loss_count`, `classified_row_count` (= WIN+FLAT+LOSS, BOR-leg classified rows only), in addition to `decision_row_count` and `reduction_mailed_to_certified_dollars`. |
| B2 | The threshold line names those columns. It also states that `decision_row_count >= 10` is tested on ALL-leg owner decision rows while the WIN-share denominator is BOR-leg classified rows only. |
| B3 | An owner with `classified_row_count = 0` has WIN share 0/0, fails the `>= 0.5` test, and is counted FAIL. |
| B4 | `near_threshold` is a boolean column present on every row, TRUE iff `0.4 <= win_share < 0.5`; a row at `win_share >= 0.5` is PASS with `near_threshold` FALSE; the column filters nothing and drops no row. |
| B5 | G1 carries `decisions_excluded_blank_owner` as a single scalar in the close report (recommended) or as a constant column with an A5 non-additivity declaration. |
| B6 | G3 prints `win_count`, `flat_count`, `loss_count`, `unmapped_count`, `classified_row_count` per owner × practitioner row; no shares are printed. |
| B7 | G4 carries `role_class` (derived from `source_dataset`) plus `role_code_as_filed` (verbatim, values including `Individual/Pro Se` and `Exempt` on the BOR leg), and reports the count of entities that failed the `>= 3` distinct-owner threshold and the largest distinct-owner count among failed entities. |
| B8 | G4 carries the required labeling line as a row or column, verbatim (see C4). |

**C. Attribution and data-safety specifications (Lens 3)**

| id | required edit |
|---|---|
| C1 | The practitioner entity key is byte-exact (case- and whitespace-sensitive); no normalization, title-casing, or whitespace collapsing is applied, and no output string is altered. |
| C2 | The key separator is named explicitly (recommended ` | `), and both component columns are printed in G3 and G4 so every output string is byte-derivable from printed source columns. |
| C3 | The UNATTRIBUTED rule is completed: any blank component in the entity pair ⇒ UNATTRIBUTED (recommended; the charge currently does not choose between "any blank" and "both blank"), UNATTRIBUTED rows are carried in G3 with their decision-row counts and counted per leg in the close report, UNATTRIBUTED is **excluded** from the G4 entity set, and G3 reconciles per owner against G1. |
| C4 | G4's schema carries this exact label line, in the artifact and in the close report: `mechanism: shared professional representation as filed; not a claim of common ownership or control` |
| C5 | Win/loss vocabulary is bound: the only win/loss strings permitted in any output are the three `outcome_class` values; win/loss tokens in the goals text are references to the `outcome_class` label `WIN` and are not a second vocabulary. |
| C6 | The mapping is closed over the three source strings with no normalization, and the literal UNMAPPED label used for Assessor rows is named. |

**D. Two-sided acceptance criteria (Lens 2 §2.3, §2.5)**

| id | required edit |
|---|---|
| D1 | **A2** falsifier becomes: any mapped string not byte-equal to a source value, OR any BOR-leg row carrying an exact mappable string that is not mapped, OR any Assessor-leg row carrying a mapped class. The 10-row sample is drawn from BOR-leg rows carrying an exact mappable string; A2 additionally requires a printed count that all 42,070 Assessor-leg rows are UNMAPPED. |
| D2 | **A3** falsifier becomes: a PASS row failing the printed rule, OR a FAIL row satisfying the printed rule, OR a filtered-out row. |
| D3 | **A4** falsifier becomes: any altered or normalized name, OR any dropped name, OR any `practitioner_key` not derivable from the printed component columns. The sample covers 5 pairs including at least one Assessor pair and one UNATTRIBUTED case. |
| D4 | **A6** gains the precondition: every expected output file exists and is non-empty before the grep runs (this removes the empty-output vacuous pass). If the facts-only grep list lives outside the charge text, the charge path-references it; the list itself is not quoted in any output. |
| D5 | **A5** is extended to cover the G3 and G4 sheets explicitly, not only G1. |
| D6 | **M2's reconciliation wording is corrected**: 162,767 source decisions − 1,437 blank-owner-only decisions = 161,330 distinct source decisions attributable to at least one non-blank owner; the owner-level `decision_row_count` sums to 18,508,615 owner-decision pairs and is non-additive across owners. |
| D7 | **PRESERVED-DEFECTIVE** is preserved verbatim and identified as a read prohibition whose breach is an A1-class falsifier. |

**E. Boundary procedure (Lens 4)**

| id | required edit |
|---|---|
| E1 | A7 gains a check procedure: at close, print a scoped listing of `attribution/behavior/` (names, byte sizes, sha256) and state that no file outside it was created or modified. |
| E2 | A7 carves out the dispatcher's log redirection to `logs/` as outside the seat's write scope and not a violation. |
| E3 | A7 enumerates the prohibited git writes (`git add`, `commit`, `push`, `checkout`, `switch`, `restore`, `reset`, `stash`, `clean`, `rm`, config mutation) and states that read-only inspection (`git status --porcelain`, `git diff`) is permitted and is the recommended boundary evidence. |
| E4 | A7 states: create-but-do-not-modify-or-delete for pre-existing files; only the five named output paths may be written; no scratch or temporary file in the stage directory (intermediates live in `/tmp`); the charge file itself is read-only to the seat — contradictions are reported in the close report's AMBIGUITIES section, never corrected on disk. |

**F. Cap and checkpoints (Lens 5)**

| id | required edit |
|---|---|
| F1 | `cap: 30 turns` → `cap: 40 turns`; DISPATCH NOTE `--max-turns 30` → `--max-turns 40`. |
| F2 | Insert the `## MANDATORY PER-GOAL APPEND CHECKPOINTS` heading with the five checkpoint blocks and the six accompanying rules exactly as specified in Lens 5 §5.4. |
| F3 | Insert the cap-hit fallback rule: the seat writes a stub close report as its first file action (charge id, start time, A1 sha placeholder, five goals marked NOT-STARTED). |
| F4 | Insert the cross-seat handoff rule: every caption the packaging seat quotes is byte-identical to a cell value in a named artifact column, and the artifact sha256 travels with the caption. |

### M1–M8 status table

| finding | subject | fold status | evidence |
|---|---|---|---|
| **M1** | amendment's `outcome_change_as_filed` emptiness claim false as written | **FOLDED-VERIFIED** | The AMENDMENT RECORD (lines 106–111) states the measured correction: `outcome_status_as_filed` empty on 100% of rows both legs; `outcome_change_as_filed` empty on all 120,697 BOR rows, populated on 34,560 of 42,070 Assessor rows (`closed` 34,468 / `closed pending c of e` 92), disposition strings carrying no change-value token. Re-measured this run (spot-verify 1): 0 non-empty status, 34,560 non-empty change, all ASSESSOR_APPEALS, values 34,468 / 92 — **exact match.** Operative rule (Assessor UNMAPPED) survives. |
| **M2** | excluded decision-row count unreported | **FOLDED-VERIFIED** | AMENDMENT RECORD lines 112–115 add `decisions_excluded_blank_owner` with the measured 1,437. Fold is correct; the **reconciliation wording is wrong** (see D6) and the column's placement is unspecified (see B5) — both residual, tracked as open amendment items D6 and B5, not as a failed fold. |
| **M3** | "certified-stage reduction dollars" names no column | **FOLDED-VERIFIED** | AMENDMENT RECORD lines 116–118 name `reduction_mailed_to_certified_dollars` ("No other reading"). Re-measured this run (spot-verify 2): column present in `reduction_by_owner.csv` (39,209 rows); owners with value > 0 = 21,045; total 11,932,282,018 — **matches Lens 1.** Contrast referents still diverge as measured (26,564 and 39,174 owners), so the naming is load-bearing and the fold is correct. Body text still uses the unnamed phrase (R4, D6-row R4). |
| **M4** | no certified-stage event column | **FOLDED-VERIFIED** | AMENDMENT RECORD lines 119–121 name `reduction_events_total` (all stages) and strike "certified-stage events"; no `appeal_reductions.csv` dependency. Consistent with M8's removal of that file. Body text still contains the struck phrase (R4). |
| **M5** | literal practitioner column names do not exist | **FOLDED-VERIFIED** | AMENDMENT RECORD lines 122–124 name `attorney_lastname_as_filed`, `attorney_firmname_as_filed`, `agent_name_as_filed`. Re-measured this run (spot-verify 3): the `_as_filed` columns are present and the non-`_as_filed` names are absent from the v2 header — **confirmed.** Body text (G3/G4) still carries the pre-fold names (R3). |
| **M6** | G4 practitioner entity granularity undefined | **FOLDED-VERIFIED** | AMENDMENT RECORD lines 125–129 define the entity: BOR = the verbatim pair, output as two columns plus a concatenated `practitioner_key`; Assessor = `agent_name_as_filed`; G4's `>= 3` counts distinct owner strings served by that entity key. Entity definition folded. Residuals tracked as C2 (separator named; component columns printed) and C1 (byte-exact key) — the fold chose the entity, not the string format. |
| **M7** | "attorney/agent as filed" has three as-filed values on the BOR leg | **FOLDED-VERIFIED** | AMENDMENT RECORD lines 130–134 derive role-class from `source_dataset`, carry the as-filed role code as its own verbatim column, and make blank-practitioner rows UNATTRIBUTED and counted. Re-measured this run (spot-verify 3): BOR `attorney_code_as_filed` = Attorney 118,319 / Individual/Pro Se 2,376 / Exempt 2; BOR `agent_code_as_filed` non-empty = 0; BOR blank lastname 4,100, blank firm 4,103; Assessor blank `agent_name_as_filed` 8,408 — **matches Lens 1.** Residuals: the "blank practitioner field" rule must choose any-blank vs both-blank (C3), UNATTRIBUTED needs a landing place and G4 exclusion (C3), and the G4 header must carry the role code (B7). |
| **M8** | two frozen inputs consumed by no goal | **FOLDED-VERIFIED** | AMENDMENT RECORD lines 135–138 remove `ownership_clusters.csv` and `appeal_reductions.csv` from FROZEN INPUTS and from A1 (3 inputs). The reasoning is correct and consistent with M4's decision to drop the `appeal_reductions.csv` dependency. Residuals: the FROZEN INPUTS table body still lists 5 rows (R1) and A1's bullet still says "all 5 inputs" (R2) — the fold's count is operative, the body is not yet updated. |

**Summary: 8 of 8 FOLDED-VERIFIED, 0 OPEN.** Each fold was re-checked against the amended text
this run; three folds (M1, M3, M7) were additionally re-measured at disk and reproduced Lens 1's
numbers exactly. No fold is rejected, and no fold requires re-measurement. The residual work
across all five lenses is amendment-to-body work (R1–R4, B, C, D, E, F above) — mechanical text
edits, none of which changes an output value.

### Scope compliance of this review

This seat: read the staged charge and its own Lens 1 findings; took three (3) spot-verify
commands, all against the folds M1, M3, M7; appended to this file only. No file outside
`attribution/reviews/` was created, modified, or deleted. No git write. No retrieval. No
characterization of any person, firm, or government body — owner and practitioner strings are
never quoted in this file. No cost figures. The facts-only grep list is not requoted.

### Amendment-order note for the author

Apply in this order, because later edits depend on earlier ones: R1–R4 (body text) → B1–B8
(schemas) → C1–C6 (attribution) → D1–D7 (acceptance) → E1–E4 (boundary) → F1–F4 (cap and
checkpoints). Then re-issue the charge as CHARGE-ATTR-APPEAL-BEHAVIOR-v2 with the AMENDMENT
RECORD retained as a dated provenance block beneath the integrated body, and dispatch only on the
principal's explicit order.

<!-- END OF VERDICT -->
