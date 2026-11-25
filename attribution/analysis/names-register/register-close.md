# CHARGE-ATTR-NAMES-REGISTER-v1 — register close

Status: REGISTER-CLEAN. Deliverables written under
`attribution/analysis/names-register/`; wave-manifest row `NAMES-REGISTER`
appended to `attribution/analysis/wave-manifest.csv`. No git commits, no
deletions.

# A0 — baseline (first action, before any write)

git HEAD: `2595f64894331271cca28c202edf16a700ab8ee2`

All ten named inputs present at disk. sha256 computed at A0 before any
deliverable write; no hunt, no fetch, no network.

| input | data rows | sha256 | pin |
|---|---:|---|---|
| `dossier-2e/dossier-work/d-ownership/owner_year.csv` | 407,797 | `ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392` | `ba217009…` MATCH |
| `attribution/behavior/practitioner_by_owner.csv` | 96,901 | `51239c051109b96079b772bea29b9b7b95b59281dd14ad8ea7def72a8ae2a180` | `51239c05…` MATCH |
| `dossier-2e/dossier-work/d-ownership/appeal_reductions.csv` | 405,582 | `525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691` | `525c5ef3…` MATCH |
| `attribution/captures/isbe-d2-38699-contributors.csv` | 187 | `2cf8030f978cffef5a18722bf96716dcb16d3f552257b6d895733378c04a9645` | no prefix pin in charge; row count 187 MATCH |
| `attribution/captures/lob-clients-full.csv` | 22,467 | `af82e50042039afd9f377c12c7c7d61eb6283167e792d3563854a56b9ddadb0e` | no prefix pin in charge; row count 22,467 MATCH |
| `attribution/captures/e2-lobbyist-contributions.csv` | 9,315 | `883f0bc11a1714befd912572c5428b0dc12fcf97ca5f381fd7acde7514f3e826` | no prefix pin in charge; row count 9,315 MATCH |
| `attribution/captures/e15-ordinance-violations-ward44.csv` | 8,713 | `64f52de91802313910a5bc1c3d0a1730ff28c9969ff9b5a7ccbc21cba297da52` | no prefix pin in charge; row count 8,713 MATCH |
| `attribution/captures/crs-topclusters-summary.csv` | 105 | `5d7f2305e4d177d7e56c03a555aeca5ba93eedd8115a36050ff715a82cb3dbeb` | no prefix pin in charge; row count 105 MATCH |
| `attribution/analysis/owner-donor-bridge/e20-matched-detail.csv` | 17,175 | `ff705c25455ab216f601720c62799bcbef1849953f0a446f6031ee7c1cf4d927` | no prefix pin in charge; row count 17,175 |
| `attribution/captures/e5-permits-ward44.csv` | 18,336 | `554c8289ea13ba2d29d8f5af0caa0419b74fec782c7d7e5c8e15f0284897a66e` | no prefix pin in charge; row count 18,336 MATCH |

Interpreter: `~/miniconda/bin/python`. INPUT-MISSING-STOP not triggered.

`e20-matched-detail.csv` was sha-verified at A0 and used as citation-only
bridge context. It contributes no register rows and no register names.

# Prime directive (verbatim)

Every named fact cites its gated source row (file + sha + row id). A name is
reported ONLY as the records name it — in the role(s) the records give it.
Roles are NOT merged across sources unless an EXISTING gated gate did the
merging (E20's exact-string R1-R4, owner_year sequences, cluster map). Where
the same verbatim string appears in multiple roles, all roles are listed
side by side — same-string-different-role is REPORTED, never resolved.

# Scope rules (restated verbatim)

- BUILD GUARD (AMENDMENT-1 A): count-then-build — FIRST deliverable action is
  emitting per-role distinct-name counts (register-counts.csv); then build in
  pinned role order OWNER -> PRACTITIONER -> DONOR -> LOBBYIST-CLIENT ->
  LOBBYIST -> RESPONDENT -> TRUSTEE -> CONTACT-APPLICANT with checkpoint
  appends after each role; resume surface = next unbuilt role. Worst-case
  volume ~950k rows (judge-census); any per-role count > 500k = COUNT-STOP,
  report, build nothing further.
- INCLUDED role classes: OWNER (E1/owner_year), PRACTITIONER (attorney/agent
  as filed), DONOR (D-2), LOBBYIST-CLIENT (lob-clients), LOBBYIST (E2),
  RESPONDENT (E15 — public ordinance-court records), TRUSTEE (bank trust
  strings only), CONTACT-APPLICANT (E5).
- INCLUDED role classes (per principal correction 2026-11-25): E5
  contact-name and permit-applicant fields ARE named — role class
  CONTACT-APPLICANT, sourced from `attribution/captures/e5-permits-ward44.csv`
  (18,336 rows), verbatim with permit-row citation. The W-1 wall governs the
  GRAPH (no person-name nodes as graph structure), not this register; the
  principal has authorized naming here.
- R-B3 CLARIFIED (what is barred and why): the barred act is INFERENCE, not
  naming. Trustee names (e.g., AMALGAMATED T&S BK of Illinois as trustee on
  deed records) are INCLUDED verbatim — the records name them. What is
  barred: claiming or implying WHO is behind a land trust — e.g., "trust X
  beneficially belongs to person Y" or linking a trustee string to a person
  via address/donor/lobbyist coincidences. The gated records do not name
  trust beneficiaries; producing a register row that supplies one would be
  manufacturing a fact the records do not contain. Same-string-different-role
  rows stay side-by-side and unmerged, per the prime directive.
- EXCLUDED (never named): nothing further beyond R-B3's inference bar; any
  cross-source identity merge not performed by an existing gated gate.
- INPUT-TO-ROLE MAP (AMENDMENT-1 B, pinned): owner_year.csv -> OWNER rows;
  practitioner_by_owner.csv -> PRACTITIONER; isbe-d2 donors -> DONOR;
  lob-clients-full.csv -> LOBBYIST-CLIENT; e15 -> RESPONDENT;
  crs-topclusters-summary -> TRUSTEE (bank trust strings only);
  appeal_reductions.csv -> OWNER-role appeal-event rows ONLY via the
  owner_year (pin10,year) join (no new name source); e2-lobbyist-
  contributions.csv -> LOBBYIST role class ADDED to INCLUDED (lobbyist names
  are record principals of their own gifts); RECIPIENT strings: EXCLUDED with
  reason — recipient-side identity is already gated in LAWSON-RECORD D2 and
  re-emitting it here adds no new record; e20-matched-detail.csv ->
  citation-only bridge CONTEXT, not a name source (its donor strings are
  already emitted by the DONOR class).
- Two-Lawson separation (38699 vs 18257) applies verbatim.
- Every register row: name_verbatim, role_class, source_file, source_sha,
  source_row_ref, the record's own fields verbatim (dates, amounts, pins).

# Walls (restated verbatim)

Verbatim-only; no characterization, no commentary, no adjectives — the
register is a compiled index of gated public records; no beneficial-owner
inference (R-B3); name-match-not-identity carried verbatim from E20;
excluded classes stay excluded; no git commits; no deletions; off-manifest
findings REPORTED, never acted on. Publication/redaction decisions belong
to the principal, not the seat.

# BUILD GUARD

`register-counts.csv` was the first deliverable written (before any
register row). Per-role distinct-name counts at count time, against the
500k COUNT-STOP threshold:

| role_class | distinct_name_count | planned_register_rows | COUNT-STOP |
|---|---:|---:|---|
| OWNER | 39,209 | 1,631,096 | no |
| PRACTITIONER | 775 | 125,377 | no |
| DONOR | 150 | 187 | no |
| LOBBYIST-CLIENT | 8,367 | 22,467 | no |
| LOBBYIST | 515 | 9,315 | no |
| RESPONDENT | 3,261 | 17,044 | no |
| TRUSTEE | 70 | 257 | no |
| CONTACT-APPLICANT | 16,718 | 57,678 | no |

Highest per-role distinct-name count is OWNER at 39,209 — well under 500k.
COUNT-STOP not triggered; build proceeded in pinned order with a checkpoint
file written and reported after each role. Resume surface = next unbuilt
role part file (parts are written in pinned order and concatenated only
after the final role completes).

# Census per role class

`register.csv` — 1,863,421 rows, 161 columns, sha256
`c9ef57afa460b2d2e5bbcf6a011a48510c28cd93fb3304a5a515df9fc3a44305`.

| role_class | source_file(s) | source data rows | register rows | distinct names |
|---|---|---:|---:|---:|
| OWNER | owner_year.csv; appeal_reductions.csv | 407,797 + 405,582 | 1,631,096 | 39,209 |
| PRACTITIONER | practitioner_by_owner.csv | 96,901 | 125,377 | 775 |
| DONOR | isbe-d2-38699-contributors.csv | 187 | 187 | 150 |
| LOBBYIST-CLIENT | lob-clients-full.csv | 22,467 | 22,467 | 8,367 |
| LOBBYIST | e2-lobbyist-contributions.csv | 9,315 | 9,315 | 515 |
| RESPONDENT | e15-ordinance-violations-ward44.csv | 8,713 | 17,044 | 3,261 |
| TRUSTEE | crs-topclusters-summary.csv | 105 | 257 | 70 |
| CONTACT-APPLICANT | e5-permits-ward44.csv | 18,336 | 57,678 | 16,718 |
| **all** | | | **1,863,421** | **67,538** |

Build arithmetic, stated so the census is checkable:

- **OWNER 407,774** rows from `owner_year.csv` — one register row per source
  row carrying a non-blank `owner_name`. 23 source rows have
  `owner_name_status = BLANK` and emit no row (there is no name to report;
  emitting one would manufacture a fact the record does not contain).
- **OWNER 1,223,322** rows from `appeal_reductions.csv` — the pinned
  (pin10, year) join to owner_year. 405,582 appeal rows × the co-owners on
  that pin-year = 1,223,391 name-row pairs; 69 of those pairs sit on the 23
  blank-owner pin-years and emit no row, leaving 1,223,322. Each row cites
  the appeal row in `source_file`/`source_sha`/`source_row_ref` and the
  owner_year row that supplied the name in `name_source_file`/
  `name_source_sha`/`name_source_row_ref`. Both citations are carried on
  every row; no name source outside owner_year was used.
- **PRACTITIONER 125,377** — one row per non-blank as-filed name field
  (`attorney_lastname_as_filed`, `attorney_firmname_as_filed`,
  `agent_name_as_filed`), deduplicated within the source row. 23,833 source
  rows carry no as-filed name (Individual/Pro Se, Exempt, or blank agent)
  and emit no row.
- **RESPONDENT 17,044** — `respondents` split on the record's own `|`
  delimiter, pieces trimmed of surrounding whitespace only, deduplicated
  within the source row. 8,713 source rows, 17,046 raw pieces, 2 intra-row
  duplicates.
- **TRUSTEE 257** — `trustee_names_verbatim` split on the record's own `;`
  delimiter. 15 of 105 source rows carry a non-blank trustee string (all
  `row_kind = TRUST`); 257 pieces, deduplicated within the source row.
- **CONTACT-APPLICANT 57,678** — `contact_1_name` … `contact_15_name`,
  deduplicated within the source row. 63,868 populated contact-name cells
  across 18,336 permits, 6,190 intra-row duplicates.
- **DONOR 187**, **LOBBYIST-CLIENT 22,467**, **LOBBYIST 9,315** — one row
  per source row. LOBBYIST `name_verbatim` is the record's own
  `lobbyist_first_name` + one space + `lobbyist_last_name`; both fields are
  carried verbatim on the row.

## RESPONDENT census — no-characterization wall (E17/E18 lineage)

`attribution/analysis/enforcement-outcomes/e17-close.md` (report wall,
verbatim): "respondent names never appear in any output; the 3,261 distinct
strings in E15 `respondents` were checked against all four CSVs and the
build script — 0 hits. Analysis is id-level only; no characterization of any
respondent, department, or official."

`attribution/analysis/fine-gap/e18-close.md` (walls held, verbatim): "Facts
only; counts and dollar sums; no characterization of respondents,
departments, or officials; respondent names absent from every output."

Lineage carried forward here: **a compiled record index is not a finding of
culpability.** The E17/E18 analyses withheld respondent names from every
output; this charge inverts that for the register only, because the
principal authorized naming. The inversion changes what is printed, not what
is asserted. The 17,044 RESPONDENT rows above are an index of strings
appearing in public ordinance-court records, each cited to its docket row.
They carry no disposition weighting, no fine aggregation, no ranking, no
adjective, and no implication about any respondent. `case_disposition`,
`imposed_fine` and `admin_costs` are carried as verbatim record fields
because the charge requires the record's own fields on the row — carrying a
field is not characterizing the party it names. No RESPONDENT row states or
implies that any named party is liable, culpable, or otherwise assessed.

RESPONDENT census: 8,713 source violation rows → 17,044 register rows →
3,261 distinct respondent strings. All E15 rows have a non-blank
`respondents` field.

# Same-string-different-role (REPORTED, never resolved)

`register-index.csv` — 67,538 distinct names, sha256
`d29180cc408a490f4a8fcbd2d23d9fa0c74adf8768ed552a640add5387555fb5`.

1,413 distinct name strings appear in more than one role class. Each is one
row in the index with `role_classes_present` listing every role it occurs
in, per-role record counts in `count_<ROLE_CLASS>` columns, and
`source_files_present` listing every source — no aggregation across roles,
no selection of a "true" role, no merge. Examples (verbatim, side by side):

- `2927 HALSTED LLC` — CONTACT-APPLICANT; OWNER; RESPONDENT (e5-permits;
  appeal_reductions + owner_year; e15)
- `1243 W HENDERSON LLC` — CONTACT-APPLICANT; LOBBYIST-CLIENT
- `JACOBS` — LOBBYIST-CLIENT (10); PRACTITIONER (4,708)

Role classes are disjoint per row: every `register.csv` row carries exactly
one `role_class`, verified over all 1,863,421 rows (0 violations).

# 10 largest registers by record count

Ranked by total record count across role classes (per-role split shown;
counts are not aggregated into a single role assertion):

| # | name_verbatim | record_count | role classes (per-role counts) |
|---:|---|---:|---|
| 1 | `EXEMPT` | 18,580 | OWNER (18,580) |
| 2 | `TAXPAYER OF` | 8,916 | OWNER (8,916) |
| 3 | `KOVITZ SHIFRIN NESBIT` | 4,962 | PRACTITIONER (4,962) |
| 4 | `JACOBS` | 4,718 | PRACTITIONER (4,708); LOBBYIST-CLIENT (10) |
| 5 | `FIELD & GOLDBERG, LLC` | 4,497 | PRACTITIONER (4,497) |
| 6 | `FIELD` | 4,133 | PRACTITIONER (4,133) |
| 7 | `TIMOTHY C JACOBS` | 3,864 | PRACTITIONER (3,864) |
| 8 | `RAILA & ASSOCIATES PC` | 2,580 | PRACTITIONER (2,580) |
| 9 | `WORSEK & VIHON LLP` | 2,265 | PRACTITIONER (2,265) |
| 10 | `ELLIOTT` | 2,235 | PRACTITIONER (2,235) |

Ranking is on record count only. No row above asserts anything about the
party named; `EXEMPT` and `TAXPAYER OF` are verbatim record strings carried
as they appear in owner_year.

# Determinism note

Determinism is byte-identical re-run. The build was executed twice from the
same sha-verified inputs, to two independent output paths, in a single
session:

| artifact | run 1 sha256 | run 2 sha256 | identical |
|---|---|---|---|
| `register.csv` | `c9ef57afa460b2d2e5bbcf6a011a48510c28cd93fb3304a5a515df9fc3a44305` | `c9ef57afa460b2d2e5bbcf6a011a48510c28cd93fb3304a5a515df9fc3a44305` | yes |
| `register-index.csv` | `d29180cc408a490f4a8fcbd2d23d9fa0c74adf8768ed552a640add5387555fb5` | `d29180cc408a490f4a8fcbd2d23d9fa0c74adf8768ed552a640add5387555fb5` | yes |

Determinism is structural, not incidental: row order is the pinned role
order, then source-file record order, then name order within the record;
column order is the 8 citation columns followed by record fields in
first-appearance order across the pinned roles; index rows are sorted by
`name_verbatim` ascending. No randomness, no set iteration order, no
timestamp, no locale-dependent collation, no hash-order dependency.

# Verification performed

- **Citation-backed**: all 1,863,421 rows have non-empty `name_verbatim`,
  `role_class`, `source_file`, `source_sha`, `source_row_ref`,
  `name_source_file`, `name_source_sha`, `name_source_row_ref` — 0 missing.
- **sha match**: every `source_sha` equals the A0 sha of its `source_file`
  for all 10 gated inputs — 0 mismatches. Same for `name_source_sha`.
- **Key uniqueness**: 0 duplicate `(name_verbatim, role_class,
  source_row_ref)` across all 1,863,421 rows.
- **Role disjointness**: 0 rows with a `role_class` outside the 8 pinned
  classes; 0 rows carrying more than one role.
- **Census completeness**: per-role row counts and distinct-name counts in
  `register.csv` match `register-counts.csv` exactly for all 8 roles.
- **Blank names**: 0 rows with blank `name_verbatim`.
- **Spot-verify**: one row per role class read back with all record fields
  populated verbatim (pin, year, stage, docket, amount, dates, permit,
  contact type/name, trustee string).

# Off-manifest findings (REPORTED, never acted on)

1. **Volume above judge estimate.** The judge-census worst case was ~950k
   rows; the build produced 1,863,421. The difference is the OWNER
   appeal-event fan-out: the pinned (pin10, year) join multiplies 405,582
   appeal rows by the co-owners on each pin-year (407,797 owner rows over
   135,194 pin-years, mean 3.02). The judge's estimate counted appeal rows
   1:1 without the co-owner multiplicity. The COUNT-STOP threshold is on
   per-role distinct-name count (max 39,209), which was not approached, so
   the build was not barred. Reported for the principal's information; no
   change made to the charge, the guard, or the output.
2. **23 blank-owner rows and 69 blank-owner appeal pairs emit no row.**
   `owner_name_status = BLANK` in owner_year. No name exists to report;
   supplying one would manufacture a fact. Reported, not filled.
3. **`crs-topclusters-summary.csv` grantee_verbatim not emitted.** 87 of 105
   rows carry a non-blank `grantee_verbatim`. The pinned map assigns only
   `trustee_names_verbatim` to the TRUSTEE class; no role class covers
   grantee strings, and inventing one would be an off-manifest scope change.
   The field is carried as a verbatim record column on TRUSTEE rows but no
   grantee string is registered as a name. Reported, not acted on.
4. **`practitioner_key` not used as a name source.** It is a derived
   composite (`MORAN | SCHMIDT SALZMAN & MORAN, LTD.`), and 12,419 of its
   non-blank values are the placeholder ` | ` from Individual/Pro Se rows —
   not a name as filed. The pinned map says "attorney/agent as filed", so
   the three `*_as_filed` fields are the name source and `practitioner_key`
   is carried as a verbatim record field only. Reported, not acted on.
5. **Parallel tree observed.** `attribution/analysis/linkage-graph/` and
   `logs/NAMES-REGISTER.log` appeared in `git status` during this session
   and were not written by this seat. The register writes only under
   `attribution/analysis/names-register/` and the pinned
   `attribution/analysis/wave-manifest.csv`. Reported, not touched.

# Acceptance

REGISTER-CLEAN — all 1,863,421 rows citation-backed (file + sha + row id,
for both the record row and the name-source row); role classes disjoint per
row; censuses complete and matching `register-counts.csv` for all 8 role
classes; determinism byte-identical on re-run. INPUT-MISSING-STOP not
triggered (all 10 inputs present at A0). REGISTER-BREACH-STOP not triggered
(no commits, no deletions, no beneficial-owner inference, no cross-source
identity merge, no excluded class emitted, no characterization, off-manifest
findings reported rather than acted on).
