# CHARGE-ATTR-CAP-E5-PERMITS-v1 — E5 building permits, ward 44 (pure capture)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. This file is the seat prompt body; it begins with a non-`---` text
character.

## Discovery basis (pinned)
- Scout: CHARGE-ATTR-SCOUT-v1, seat A manifest
  (`attribution/scout/manifest-candidates-A.md`, sha256
  34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca), E5
  section = PROBED. Tier-2 in `attribution/scout/MANIFEST-CANDIDATES.md`
  with the SIZE GATE: capture MUST be ward-filtered and/or column-sliced —
  this charge is BOTH (ward 44, name-bearing select).

## CITED-SCOUT-FACTS — cite, don't re-probe
- Host verified on its own domain: HTTP 200 on
  `https://data.cityofchicago.org/api/views/ydr8-5eu.json`→ correct id
  `ydr8-5enu`, name `Building Permits`, city portal, unauthenticated.
- 123 metadata fields (117 native + 6 computed). There are NO columns named
  permittee/applicant/owner; name-bearing columns are `contact_N_name` +
  `contact_N_type` pairs, N = 1..15 (measured from metadata).
- Citywide hard counts (scout aggregate): count(*) = 853,832;
  count(contact_1_name) = 851,747; count(ward) = 781,420; count(pin_list)
  = 387,265.
- Ward filter path (measured): `$where=ward = 44` (number field).
- Size anchor (stored precedent slice): 2,010-row demolition slice ≈ 289
  B/row for 16 columns → this charge's 46-column ward-scoped select (A-COLCOUNT) is a
  small fraction of the 853,832-row corpus. pin_list is sparse — NOT a
  primary join key; the address triple + lat/lon are the geographics.

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Capture spec (execute verbatim)
1. Target file: `attribution/captures/e5-permits-ward44.csv`.
2. Endpoint: `https://data.cityofchicago.org/resource/ydr8-5enu.csv`.
3. Select list (exactly; core + all 15 contact name/type pairs):
   `id,permit_,permit_status,permit_type,application_start_date,issue_date,street_number,street_direction,street_name,work_type,work_description,reported_cost,pin_list,ward,latitude,longitude,contact_1_type,contact_1_name,contact_2_type,contact_2_name,contact_3_type,contact_3_name,contact_4_type,contact_4_name,contact_5_type,contact_5_name,contact_6_type,contact_6_name,contact_7_type,contact_7_name,contact_8_type,contact_8_name,contact_9_type,contact_9_name,contact_10_type,contact_10_name,contact_11_type,contact_11_name,contact_12_type,contact_12_name,contact_13_type,contact_13_name,contact_14_type,contact_14_name,contact_15_type,contact_15_name`
4. FIRST ACTION after A0 baseline: run
   `$select=count(*)&$where=ward = 44` and record as EXPECTED-WARD44-COUNT
   (the scout did not measure the ward subset). Magnitude guard
   (E3-precedent AMENDMENT class): 0 < EXPECTED-WARD44-COUNT <= 781,420
   (the scout's pinned count(ward)); a count outside the band, including 0,
   is STOP-and-report with both figures verbatim.
5. Full template per page:
   `$where=ward = 44&$select=<the 46 columns above>&$order=:id&$limit=50000&$offset={offset}`
   (`$order=:id` load-bearing). Increment offset by 50000 until a short
   page. At ~289 B/row and the expected ward subset, this is a bounded
   capture; if rows exceed ~500,000 (cap-risk projection), STOP at the page
   boundary and report — the column-slice will be re-sized by the gate, not
   pushed through.
6. Retry policy: one retry on 5xx with 15s backoff, one more with 60s; a
   third failure = STOP-and-report with the error. Never a silent partial.
7. No joining, no contact-type filtering, no interpretation, no
   deduplication. Frozen raw capture + census.

## First action (A0 baseline)
Record in `attribution/captures/e5-close.md` as your FIRST file action:
current git HEAD (full sha) and full `git status --short`.

## Checkpoint blocks (write-first; append after every page and at end)
Each append: pages done, cumulative rows, HTTP statuses, retries,
target-file line count, plus T1 metering lines (`usage-turns:`,
`usage-estimate:`). Burn-rate rule with CAP-BREACH-STOP.

## Census (after capture, appended to e5-close.md)
- sha256 of the target file.
- Total rows; expected == EXPECTED-WARD44-COUNT; delta verbatim if any.
- Header verbatim, exact column names (46).
- Distinct `permit_` count; distinct `pin_list` values count (sparse —
  informational); rows with at least one non-empty contact_N_name.
- Contact-type value census: value_counts of contact_1_type (and the
  union across N — counts only, no interpretation).
- Empty-field census per contact column.
- Page rows sum == total rows (arithmetic check printed).
- Source manifest row appended to
  `attribution/captures/e5-source-manifest.csv` (schema as
  `dossier-2e/slices/source_manifest.csv`): row id E5-CAP, DONOR, ydr8-5enu,
  endpoint, final query template (with `$order=:id`), fields, page count,
  captured_at, file, sha256, row_count.

## Acceptance (verdict vocabulary — use exactly these tokens)
- CAPTURE-CLEAN: row count == EXPECTED-WARD44-COUNT exactly; header matches
  the select list byte-for-byte; page sum == total; magnitude guard passed;
  sha recorded.
- ROW-DELTA-STOP: pagination total differs from the recorded count by ANY
  amount → stop, write both figures verbatim, deliver nothing else, end.
- CHUNK-FAILED-STOP: a request exhausted retries → stop and report.
- SIZE-GATE-STOP: rows project past ~500,000 → stop at a page boundary and
  report for column-slice re-sizing.
- DECLARED-GAP: source-side unreachability not covered above.
- CAP-BREACH-STOP: T1 projection exceeds the turn cap → stop with the
  projection recorded.

## SHARED RULES (verbatim)
- Write-first cadence: append close-file checkpoints after every page.
- Batch shell commands per turn; no open-ended exploration beyond this
  charge's named files and endpoints.
- Do not clean, tidy, or modify any file outside `attribution/captures/`
  except the e5-source-manifest.csv append. Other seats may be live; their
  workspaces are snapshots, never tidied.
- No git commits. No deletions. Stream, don't load whole files.
- Off-manifest findings are REPORTED in e5-close.md, never acted on.
- The checkpoints are your resume surface — keep them current.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 25.

## AMENDMENT-1 (judge fold A-COLCOUNT, cosmetic, 2026-11-25)
The size-anchor paragraph said ~49 columns; the operative select list, page
template, and census all say 46 (16 core + 30 contact). 46 is correct and
now stated everywhere.
