# JUDGE VERDICT — ANA SUITE (E16–E22) — COMPLETE

Judge session opened: 2026-11-25. Seven staged analysis charges under
attribution/analysis/. Compute-only, all inputs gated. Disk-only, no network,
max 5 spot-verifies total. Lenses written incrementally below.

## CHARGE FILE MANIFEST

| # | charge | turn cap | output tree (all new, disjoint) |
|---|---|---|---|
| 1 | E16-REDUCTION-MARKET-v1 | 25 | attribution/analysis/reduction-market/ |
| 2 | E17-ENFORCEMENT-OUTCOMES-v1 | 25 | attribution/analysis/enforcement-outcomes/ |
| 3 | E18-FINE-GAP-v1 | 15 | attribution/analysis/fine-gap/ |
| 4 | E19-CONDITION-TRANSITIONS-v1 | 30 | attribution/analysis/condition-transitions/ |
| 5 | E20-OWNER-DONOR-BRIDGE-v1 | 25 | attribution/analysis/owner-donor-bridge/ |
| 6 | E21-MACHINE-SCORECARD-v1 | 25 | attribution/analysis/machine-scorecard/ |
| 7 | E22-RENTTAX-ECOLOGICAL-v1 | 30 | attribution/analysis/renttax-ecological/ |

All seven: STATUS STAGED awaiting the principal's dispatch order; first line
of each file is `# CHARGE-…` (non-`---` first bytes, verified by read).

## SPOT-VERIFY LEDGER (exactly 5 — cap respected)

- **SV1 — e15**: sha256 `64f52de91802313910a5bc1c3d0a1730ff28c9969ff9b5a7ccbc21cba297da52`
  == pinned prefix; 8,714 lines = 8,713 rows + header. **MATCH**
- **SV2 — e13/e14**: 83,589 / 1,554 lines = 83,588 / 1,553 rows + headers. **MATCH**
- **SV3 — practitioner/lob/isbe/pip gate**: practitioner_geography.csv 529 lines
  = 528 rows; lob-clients-full.csv 22,468 = 22,467; isbe-d2-38699-contributors.csv
  188 = 187. pip_audit.csv sha `0cddeea3…d9ae`, precinct_rollup.csv sha
  `6e3e0c23…480c` computed at disk. Gate ref `1691f89` resolved: it is the GATE
  PASS commit for CHARGE-ATTR-PORTFOLIO-GEOGRAPHY-v1 (pip_audit 4,042 rows =
  2,345 ASSIGNED + 939 APPROX-BOUNDARY + 758 NOT-ASSIGNED; precinct_rollup 1,291
  precincts, 36 W44 DATA precincts; practitioner_geography 528). **MATCH**
- **SV4 — lawson gift windows**: close-lawson-record.md:40 records
  `within_90 = 3,586; within_365 = 13,218`; gift_window_flags.csv 13,219 lines
  = 13,218 rows + header (consistent with the ±365 figure). **MATCH**
- **SV5 — LINKAGE-GRAPH INPUTS pointer resolution (charges 1/4/5/6/7)**:
  owner_year.csv sha `ba217009a0c9…3392` == pin; appeal_reductions.csv sha
  `525c5ef3e9e2…e691` == pin; e1-mailing-address-supplement.csv sha
  `e1269fca90cf…348af` == pin; practitioner_by_owner.csv sha
  `51239c051109…a180` == gated close artifact_sha256
  (close-report-attr-behavior.md:72,142,171); e5-permits-ward44.csv gated
  (e5-close.md sha `554c8289…766e`, 18,336 rows, 46 cols); verified/stage-5/
  R1-311.csv exists (29,471 lines); verified/stage-4/ holds 22 acs_*.json
  block-group files. **ALL POINTERS RESOLVE**

Non-verify diligence (header/shape peeks and probes only, for L1 judgment —
not counted as spot-verifies): e15 header includes `respondents` (person
names — E17/E18 exclusion rules are load-bearing); e13 carries class, cdu,
char_yrblt, char_apts, char_repair_cnd, char_renovation; e14 carries
finalmarketvalue; appeal_reductions.csv columns + stage census (MAILED /
CERTIFIED / BOARD × 135,194 = 405,582 rows — aggregate shape, no outcome
label, no practitioner column); practitioner_geography.csv is a practitioner-
level rollup (no dollars, no per-client rows); practitioner_by_owner.csv is
pair-level (owner_name × practitioner_key) with nonadditive win/flat/loss
count columns; pip_audit.csv is cluster-granular (cluster_id, …, precinct_id,
… — NO pin10 column); precinct_rollup.csv carries reduction_certified_dollars
by precinct with in_ward44 flag. Python stack probe: `~/miniconda/bin/python`
3.13.13, numpy 2.5.1, **statsmodels 0.14.6 present** (author listed it
unverified; E22's A0 probe will resolve positively — numpy-only fallback
retained as specified).

## L1 EXECUTABILITY — PASS (with amendments A1, A3, A4)

- Turn caps 25/25/15/30/25/25/30 — all within the 15–30 band. E18's cap 15 is
  the tightest: single input, arithmetic-only spec, feasible with batched
  turns; no slack for exploration, consistent with its STOP-never-hunt rule.
  Noted, not blocking.
- Single-purpose compute seats: each charge is one bounded analysis with an
  enumerated input list, A0 sha-verify each, and "absent input = STOP-and-
  report, never hunt". No open-ended exploration language anywhere.
- Every charge names `~/miniconda/bin/python` explicitly (E16 additionally
  notes default python3 is NOT to be used).
- Determinism requirement present in all seven; E16's variant (clean-dir re-run
  byte-identical) is the most expensive and remains feasible within cap 25
  given batching.
- Defects found (mechanical, foldable):
  - **A1 (E19)**: the permit-events input points to "the gated E5 permit table
    named in that charge's [LINKAGE-GRAPH] INPUTS" — that table contains NO E5
    row (its amendment R-3 explicitly says "E5 not an input here"). The
    artifact itself exists and is gated
    (`attribution/captures/e5-permits-ward44.csv`, 18,336 rows, 46 cols, sha
    `554c8289ea13ba2d29d8f5af0caa0419b74fec782c7d7e5c8e15f0284897a66e` per
    e5-close.md). As written the pointer dangles → wasted A0 turns / risk of a
    false INPUT-MISSING-STOP.
  - **A3 (E16/E20/E21)**: the practitioner/owner bridge tables are
    under-named. practitioner_geography.csv is a 528-row rollup — it cannot
    produce per-practitioner certified dollars (E16 spec 1), repeat
    practitioner-client pairs (E16 spec 3), or E21's practitioner dimension.
    Those require practitioner_by_owner.csv (96,901 rows, sha `51239c05…`,
    gated in LINKAGE-GRAPH INPUTS + close-report-attr-behavior.md) and
    owner_year.csv (407,797 rows, sha `ba217009…`) — both reachable only
    through the loose pointer phrase today. E20's matched-pin10 counts and
    certified-reduction-dollar overlay likewise require the owner_year
    (owner_name → pin10) join to appeal_reductions.
  - **A4 (E21)**: pip_audit.csv is cluster-granular with no pin10 column;
    "precincts (from pip_audit assignments)" needs the chain pinned:
    practitioner_by_owner (owner) → owner_year (pin10) → pin10_cluster_map.csv
    (cluster_id) → pip_audit.csv (precinct_id). precinct_rollup.csv serves
    spec 3 (per-precinct dollars) directly.

## L2 ACCEPTANCE INTEGRITY — PASS (with amendments A2, A6)

- Determinism re-runs: required by all seven. ✓
- Blanks counted, never zero-filled: E16 ("Empty cells print as 0/EMPTY") ✓;
  E17 ("blank disposition counted as BLANK"; unjoined rows counted) ✓;
  E18 ("All blanks counted as BLANK, never zero-filled") ✓; E19 (structural
  absence "never interpolated") ✓; E20 ("unmatched stays unmatched") ✓;
  E21 ("N/A-GATED") ✓. **E22 has no explicit blank/missing rule** → A6(b).
- Every figure carries its n: explicit in E16 (spec 4), E18 (spec 5), E20
  ("with n per cell"), E21 ("Every cell a counted fact"), E22 ("n stated" for
  correlations; n and R² for OLS). E17 carries it implicitly plus explicit
  windows in spec 4. **E19 lacks an explicit n rule for the timing output** →
  A6(a).
- Verbatim-value discipline: E17 dispositions verbatim; E20 carries both
  source verbatims on every match row; E16 classification by verbatim
  owner-string pattern only.
- Acceptance vocabulary tokens defined per charge (ANALYSIS-CLEAN /
  INPUT-MISSING-STOP / ANAL-BREACH-STOP). ✓
- Defects found (mechanical, foldable):
  - **A2 (E16, E21)**: win/flat/loss derivation unpinned. appeal_reductions.csv
    ships no outcome label — three balanced stage rows per appeal unit
    (MAILED/CERTIFIED/BOARD × 135,194) with mailed_value_sum and
    certified_value_sum columns. Pin the rule: per appeal unit
    (pin10, year, source) — WIN if certified_value_sum < mailed_value_sum,
    FLAT if equal, LOSS if greater; every figure carries n. This matches the
    success definition E22 already pins ("share with certified < mailed").
    Do not sum practitioner_by_owner.csv's win_count/flat_count/loss_count
    columns (flagged nonadditive in its own header note).
  - **A6 (E19, E22)**: (a) E19 timing output must carry n per cell
    (PINS-WITH-EVENTS vs PINS-WITHOUT-EVENTS already separated — add counts);
    (b) E22 must state the blank rule: block groups with missing ACS rent or
    missing control joins are counted and excluded from the affected
    correlation/OLS with n restated; never zero-filled.

## L3 ATTRIBUTION / DATA SAFETY — PASS

- e15's `respondents` column carries person names (header verified). The E17
  wall "respondent names never appear in analysis outputs (id-level only)" and
  the E18 wall "respondent names never appear in outputs" are therefore
  load-bearing — and correctly specified: every E17/E18 output is an
  aggregate or id-level table by spec; no output column carries names.
- E20: donor and matched strings captured verbatim; every match row carries
  the firing rule plus both source verbatims; flag-not-filter with the close
  required to state "name/address match is not evidence of identity"
  verbatim; no beneficial-owner inference (R-B3); two-Lawson separation
  (38699 vs 18257) bound to any Lawson string via the D2 gate rules —
  isbe-d2-18257-contributors.csv exists on disk and is untouched by this
  charge. Verbatim treatment of E20 is the principal-approved pattern for
  public disclosure data; consistent with the judge mandate's own L3 carve-out.
- E16: classification by verbatim owner-string pattern ONLY with rules stated
  in the close; boundary wall present ("nothing here touches any elected
  official's personal record — the appeal data is parcel-and-firm level only").
- E19/E22 outputs are pin/parcel/block-group level by spec; owner strings
  verbatim where consumed; no person-name output columns.

## L4 BOUNDARY — PASS

- Facts-only walls in all seven; off-manifest findings REPORTED, never acted
  on (all seven); no commits; no deletions (all seven).
- E22: ECOLOGICAL-ASSOCIATION wall must appear VERBATIM in the close ("a
  block-group correlation is not evidence about any individual landlord");
  declared limit printed ("per-landlord rent behavior is NOT testable from
  public data"); confound statement required; no causal language anywhere in
  outputs. APPROX-BOUNDARY parcels flagged and counted separately with both
  sensitivity variants printed — never silently merged.
- Gift-window linkage gated-only: E20 cites the already-gated recipient-level
  counts (verified present: within_90 = 3,586 / within_365 = 13,218) and is
  forbidden from recomputing; E21 prints N/A-GATED unless a gated
  practitioner-match table already exists — none exists in lawson-record/
  today, so the column deterministically prints N/A-GATED; no new pairing
  decisions in either charge.

## L5 COORDINATION — PASS (with amendment A5)

- Output trees pairwise disjoint and none pre-exist (verified against the
  attribution/analysis/ listing: only clark-characteristics, cluster-portfolio,
  lawson-record, portfolio-geography, targeted-clark,
  targeted-clark-quarantine, top20-reductions, top20-reductions-v2 exist).
- GOAT-billed cmd lane + session persisted (`--no-session` prohibited) in all
  seven. Non-`---` first bytes stated in all seven and true on disk. No git
  commits; no deletions (all seven).
- **A5 (all seven)**: the "wave manifest" append target is unpinned. E16's
  phrasing is self-referential ("one
  `attribution/analysis/reduction-market/e16-source-manifest.csv` row appended
  to the wave manifest (schema as dossier-2e/slices/source_manifest.csv)");
  E17–E22 say only "manifest row EXX-NAME appended" with no path; and no wave
  manifest exists under attribution/analysis/ today. Seven seats improvising
  seven manifest behaviors is a coordination hazard. Fix: pin one path
  (recommended `attribution/analysis/ana-suite-source-manifest.csv`),
  create-if-absent, append-only, one row per charge, fields = the applicable
  subset of the dossier-2e/slices/source_manifest.csv schema (dataset_id,
  file, sha256, row_count; endpoint/query_template/chunk_count N/A for
  analysis outputs).

## AMENDMENTS (fold before dispatch; none alter analysis intent)

- **A1 (E19)** — replace the dangling E5 pointer with the direct pin:
  `attribution/captures/e5-permits-ward44.csv`, gated CAPTURE-CLEAN, 18,336
  rows, 46 cols, sha256
  `554c8289ea13ba2d29d8f5af0caa0419b74fec782c7d7e5c8e15f0284897a66e` (per
  e5-close.md). Basis: LINKAGE-GRAPH INPUTS contains no E5 row (R-3 excludes
  it) — the pointer as written resolves to nothing.
- **A2 (E16, E21)** — pin the win/flat/loss derivation: per appeal unit
  (pin10, year, source) in the gated appeal_reductions table, WIN if
  certified_value_sum < mailed_value_sum, FLAT if equal, LOSS if greater; n
  per class; comparison within-unit (the table ships three stage rows per
  unit: MAILED/CERTIFIED/BOARD × 135,194). Never aggregate
  practitioner_by_owner.csv's nonadditive win/flat/loss columns. Aligns with
  E22's already-pinned success definition ("certified < mailed").
- **A3 (E16, E20, E21)** — name the bridge tables explicitly as inputs:
  `attribution/behavior/practitioner_by_owner.csv` (96,901 rows, sha256
  `51239c051109b96079b772bea29b9b7b95b59281dd14ad8ea7def72a8ae2a180`, gated
  close close-report-attr-behavior.md) and
  `dossier-2e/dossier-work/d-ownership/owner_year.csv` (407,797 rows, sha
  `ba217009a0c9…3392`). practitioner_geography.csv alone cannot serve E16
  specs 1/3 or E21's practitioner dimension; E20's pin10 counts and dollar
  overlay need the owner_year → appeal_reductions join.
- **A4 (E21)** — pin the geography join chain: practitioner_by_owner (owner)
  → owner_year (pin10) → pin10_cluster_map.csv (cluster_id) → pip_audit.csv
  (precinct_id; cluster-granular, no pin10 column; 4,042 rows per gate
  1691f89). precinct_rollup.csv serves spec 3 directly.
- **A5 (all seven)** — pin the wave manifest path + append-only discipline
  (see L5).
- **A6 (E19, E22)** — (a) n per cell in E19's transition-event timing output;
  (b) explicit blank/missing rule in E22 (counted, excluded-with-n-restated,
  never zero-filled). Non-blocking observation: statsmodels 0.14.6 IS present
  on the miniconda stack, so E22's A0 probe resolves positively; the
  numpy-only fallback stays as belt-and-suspenders.

## NON-BLOCKING NOTES

- E17's parenthetical priors (652 complaints / 102 enforcement events) are
  figures to print with their windows, not gates; R1-311.csv is a 29,471-line
  citywide universe, so 652 is a filtered subset the seat computes. The walls
  (compute verbatim; off-manifest findings REPORTED) contain any mismatch.
- E18's cap 15 is tight but consistent with its one-input arithmetic scope.
- The LINKAGE-GRAPH charge's own precondition (cluster-portfolio gated) does
  not gate this suite: the ANA charges consume INPUTS-table artifacts by
  pointer, all of which resolve (SV5); cluster-portfolio outputs exist on disk
  (pin10_cluster_map.csv, cluster_portfolio.csv, gated close present).

## VERDICT

Seven staged analysis charges are internally coherent, safety-walled, and
every gated input verified on disk (5/5 spot-verifies MATCH; all LINKAGE-GRAPH
pointers resolve). Amendments A1–A6 are mechanical pointer/rule pins that do
not alter any analysis intent or wall.

DISPATCH-READY-WITH-AMENDMENTS

