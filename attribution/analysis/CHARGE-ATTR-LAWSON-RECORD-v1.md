# CHARGE-ATTR-LAWSON-RECORD-v1 — cross-dataset record analysis (compute-only; items 1,2,3,4,7 of principal-approved list)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. This file is the seat prompt body; it begins with a non-`---` text
character.

## Working directory (A-CWD-REC)
Every action runs from `/home/greenknight/ward44-model`.

## Scope note (principal-approved items)
This charge executes approved suggestions **1 (dealings map), 2 (committee
profile), 3 (recipient-side money), 4 (donor-to-dealings join), 7 (license
census)**. Items 5, 6, 8 (precinct geography of reduction owners, practitioner
geography, target-sheet refresh) require the cluster-portfolio table (in
flight) and precinct geometry joins — they are DEFERRED to a follow-on
charge, explicitly, not omitted.

## Discovery basis (all inputs frozen and gated; cite, don't re-probe)
FIRST ACTION: verify every input sha256 at disk and record in the close
file. A mismatch is SHA-MISMATCH-STOP.

| input | sha256 | rows | used by |
|---|---|---|---|
| attribution/captures/e7-matters-sponsored.csv | (verify at disk; gated PASS 9d43338) | 367 | D1, D2, D4 |
| attribution/captures/e7-matters-filed.csv | (verify) | 130 | D2 |
| attribution/captures/e7-zoning-docket.csv | (verify) | 1,035 | D2 |
| attribution/captures/e7-persons.json | (verify) | 123 | D2 |
| attribution/captures/e7-bodies.json | (verify) | 140 | D2 |
| attribution/captures/e6-redev-agreements.csv | (verify) | 318 | D1, D4 |
| attribution/captures/e6-attachment-links.csv | (verify) | 1,006 | D1 |
| attribution/captures/e2-lobbyist-contributions.csv | (verify) | 9,315 | D3, D4 |
| attribution/captures/e3-business-licenses-ward44.csv | (verify) | 1,419 | D4, D7 |

Gated scout facts to carry (no re-probe): Lawson personId
1628D550-6CF3-ED11-A7C6-001DD804FC2B, ward 44, isActive true; sponsorType is
only ever 'Sponsor' (co-sponsor probe = 0), so the 367 = complete
association set. E2 has NO employer column (lobbyist identity = id + name
only). E6 developer name is in `title` free text; titles carry a street
address for 213/318. E3 has no individual holder name column.

## MECHANICAL RULES (printed; outputs ship UNFILTERED with flags)
R1 NAME-EDGE: an exact string match (case-insensitive, whitespace-trimmed
byte sequence; no stemming, no nickname folding, no partial matching)
between an E2 lobbyist_first_name+' '+lobbyist_last_name, an E3
legal_name/doing_business_as_name, an E2 `recipient`, or an owner-class
string and an E6 title-extracted entity string creates an edge labeled
NAME-EXACT-WEAK. Weak is part of the label in every output row — a name
match is never reported as identity.
R2 ADDRESS-EDGE (AMENDMENT-1 A-REGEX — re-specified after the judge
measured the prior regex at 0/318 matches): E6 titles are parsed for street
addresses CASE-INSENSITIVELY with separate groups — optional period after
the direction letter; street-name and suffix as SEPARATE groups; suffix
vocabulary covering abbreviated AND spelled-out forms (St/Street,
Ave/Avenue, Rd/Road, Blvd/Boulevard, Dr/Drive, Pkwy/Parkway, Ct/Court,
Pl/Place, Ter/Terrace, Cir/Circle). A printed SUFFIX-NORMALIZATION MAP
(Road→RD, Avenue→AVE, Street→ST, …) is applied to BOTH the E6 triple and
the E3 address triple before the ADDR-EXACT comparison (both sides
normalized identically). The exact regex and the map are printed in the
close file. Extraction failures and no-pattern titles are counted and
reported, never guessed. (Judge feasibility probe: 210/318 titles match
the relaxed form.)
R3 DATE WINDOW: D3's co-occurrence windows are printed mechanical rules:
gift within ±90 days of a sponsored matter's `introductionDate` (and, as a
second unfiltered column, ±365 days). Every row ships both flags; no
windowed-only filtering.
R4 RECIPIENT FLAG: rows where `upper(recipient)` contains the substring
'LAWSON' are flagged RECIPIENT-LAWSON. The FULL universe table ships
unfiltered alongside the flagged subset — the flag is a column, never a
filter.
R5 FACTS-ONLY: zero characterization language in any deliverable or close
file. Amounts, dates, addresses, record numbers, mechanism labels. The
juxtaposition speaks; the editorial layer is the principal's. Do not grep
or enumerate banned stems in the close file — state that the facts-only
scan ran and the hit count.
R6 (AMENDMENT-1 A-NORM) NO identity resolution: normalized (for D4's three-way zero rule) = case-folded + whitespace-trimmed, per R1. NO identity resolution: near-miss names, variants, and cross-source
same-strings are carried as separate nodes with their edge labels. No
merging, no 'same person' claims, no beneficial-owner inference.

## Deliverables (all under attribution/analysis/lawson-record/)
D1 `dealings_map.csv` — one row per E7 sponsored matter (AMENDMENT-1 A-SPONSORCOL: `filingSponsor` carried verbatim as a column; its value-count distribution printed in the census):
`recordNumber,title,introductionDate,fileYear,status,controllingBody,
is_tif_agreement (recordNumber ∈ E6 list),extracted_address,
address_parse_ok,attachment_link_count (from e6-attachment-links.csv)`,
plus per-year summary rows (year, count, tif_count) in
`dealings_by_year.csv`.
D2 `committee_profile.csv` — one row per body membership extracted from
e7-bodies.json members[] for personId 1628D550-6CF3-ED11-A7C6-001DD804FC2B:
`body_name,memberType,startDate,endDate` (expected 19 memberships; count
printed), plus `matters_by_body.csv` (controllingBody × year counts over
the 367 sponsored) and `filed_by_year.csv` (over the 130).
D3 `recipient_gifts.csv` — full E2 universe (9,315 rows, unfiltered) with
columns `contribution_id,contribution_date,recipient,amount,
lobbyist_first_name,lobbyist_last_name,recipient_lawson_flag`, plus
`lawson_gift_summary.csv` (flagged subset: per year, per recipient, count
and sum) and `gift_window_flags.csv` (each flagged gift × each sponsored
matter within R3's windows: `contribution_id,matter_recordNumber,days_delta,within_90,within_365`).
D4 `entity_edges.csv` — every R1/R2 edge:
`source_dataset,source_value,edge_type,target_dataset,target_value,
evidence_row_id` (evidence_row_id cites the exact source row: contribution_id,
license id, E6 recordNumber). An empty edge set is a FAIL unless the census
prints the three-way zero justification (exact, substring, normalized — all
zero, printed).
D7 `license_census.csv` — from E3: per `license_description` (verbatim
strings): count, distinct legal_name count, distinct address count; plus
`licenses_by_year.csv` (date_issued year × count).
Plus `build_lawson_record.py` (deterministic) and the close file
`close-lawson-record.md`.

## Determinism check (AMENDMENT-1 A-SORT)
Every output CSV is written in a stated canonical sort order (sorted by its
first key column, then remaining columns ascending). "Clean copy" means a
clean OUTPUT directory with the inputs unchanged. Re-execute
build_lawson_record.py; all outputs byte-identical (both sha sets recorded).

## First action (A0 baseline)
Close file records git HEAD (full sha) + full `git status --short` first.

## Checkpoint blocks (write-first; append after each deliverable)
Each append: deliverable done, row counts, T1 lines
(`usage-turns:`, `usage-estimate:`). Burn-rate rule with CAP-BREACH-STOP at
the next deliverable boundary.

## Census (close file)
- sha256 of every deliverable; determinism double-sha table.
- D1: sponsored rows == 367; TIF-overlap count; address parse success/fail
  counts (fail never guessed).
- D2: memberships count (expected 19, delta verbatim).
- D3: universe rows == 9,315; flagged RECIPIENT-LAWSON count (0 is a valid
  measured result and is reported as such — an empty flagged set does NOT
  fail the charge; only D4's empty-edge three-way rule applies there);
  window-flag counts at 90/365 days.
- D4: edge count by edge_type; NAME-EXACT-WEAK vs ADDR-EXACT split.
- D7: license_description distinct count; total == 1,419.
- Facts-only scan: state ran + hit count (never the stems).
- Determinism: second-run shas == first-run shas for every file.

## Acceptance (verdict vocabulary — use exactly these tokens)
- RECORD-ANALYSIS-CLEAN: all input shas verified; every expected row count
  matches (367/130/1,035/123/140/318/1,006/9,315/1,419) or delta verbatim;
  determinism byte-identical; census complete; no characterization hits.
- COUNT-DELTA-STOP: any input row count differs from its gated value →
  stop, write both figures verbatim, end.
- SHA-MISMATCH-STOP: any input sha mismatch → stop and report.
- CAP-BREACH-STOP: T1 projection exceeds the turn cap → stop at the next
  deliverable boundary with the resume point recorded.

## SHARED RULES (verbatim)
- Write-first cadence: append close-file checkpoints after each deliverable.
- Batch shell commands per turn; no open-ended exploration beyond this
  charge's named files.
- Do not clean, tidy, or modify any input file. Other seats may be live;
  their workspaces are snapshots, never tidied.
- No git commits. No deletions. No network access.
- Off-manifest findings are REPORTED in the close file, never acted on.
- The checkpoints are your resume surface — keep them current.

## Cost gate
Compute-only, GOAT-billed cmd lane, session persisted (--no-session
prohibited). Turn cap: 35.

## AMENDMENT-1 (judge folds, 2026-11-25)
- A-REGEX (MAJOR, folded above into R2): the original suffix-alternation
  regex matched 0/318 titles (judge-measured); re-specified as above.
- A-SPONSORCOL (folded above into D1): filingSponsor column + census
  distribution (42 distinct values, Lawson 137/367 per the judge's measure).
- A-CWD-REC: Working directory — every action runs from
  /home/greenknight/ward44-model.
- A-SORT (folded above into Determinism check).
- A-NORM (folded above into R6).
