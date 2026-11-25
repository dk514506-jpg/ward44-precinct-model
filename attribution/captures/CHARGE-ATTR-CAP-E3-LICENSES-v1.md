# CHARGE-ATTR-CAP-E3-LICENSES-v1 — E3 business licenses, ward 44 (pure capture)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. This file is the seat prompt body; it begins with a non-`---` text
character.

## Discovery basis (pinned)
- Scout: CHARGE-ATTR-SCOUT-v1, seat A manifest
  (`attribution/scout/manifest-candidates-A.md`, sha256
  34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca), E3
  section = PROBED. Tier-2 in `attribution/scout/MANIFEST-CANDIDATES.md`.

## CITED-SCOUT-FACTS — cite, don't re-probe
- Host verified on its own domain: HTTP 200 on
  `https://data.cityofchicago.org/api/views/uupf-x98q.json`; dataset
  `Business Licenses - Current Active`, city portal, unauthenticated.
  uupf-x98q is a filtered view of source `r5kz-chrr` (`expiration_date >
  2026-11-24` AND `upper(license_status) = 'AAI'`) — the ACTIVE universe,
  which is the capture scope.
- Metadata field list (37 fields) includes: `id`, `license_id`,
  `account_number`, `site_number`, `legal_name`, `doing_business_as_name`,
  `address`, `city`, `state`, `zip_code`, `ward`, `precinct`, `ward_precinct`,
  `license_code`, `license_description`, `license_number`, `application_type`,
  `license_start_date`, `expiration_date`, `date_issued`, `license_status`,
  `latitude`, `longitude`.
  NOTE (measured, settled): NO license-holder INDIVIDUAL name column exists;
  `legal_name` / `doing_business_as_name` are the only name fields.
- Citywide hard counts (scout aggregate probe): count(*) = 52,998;
  count(legal_name) = 52,998; count(ward) = 48,888.
- Ward filter path (measured): `$where=ward = 44` (ward is a number field).
- No PIN column; address key is address/city/state/zip_code + lat/lon.

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Capture spec (execute verbatim)
1. Target file: `attribution/captures/e3-business-licenses-ward44.csv`.
2. Endpoint: `https://data.cityofchicago.org/resource/uupf-x98q.csv`.
3. Select list (exactly):
   `id,license_id,account_number,site_number,legal_name,doing_business_as_name,address,city,state,zip_code,ward,precinct,license_code,license_description,license_number,application_type,license_start_date,expiration_date,date_issued,license_status,latitude,longitude`
4. FIRST ACTION after the A0 baseline: run
   `$select=count(*)&$where=ward = 44` (AMENDMENT-1 A-E3-COUNT-KEY: the
   comparator is the CSV row count, so the expected value is count(*) —
   ALSO record count(license_id) for the null census, but count(*) is the
   acceptance comparator) and record the result in e3-close.md as
   EXPECTED-WARD44-COUNT. Then pagination must reproduce it exactly.
   MAGNITUDE GUARD (AMENDMENT-1 A-E3-MAGNITUDE-GUARD): the recorded count
   must satisfy 0 < EXPECTED-WARD44-COUNT <= 48,888 (the scout's pinned
   count(ward)); a count outside that band, including 0, is STOP-and-report
   with both figures verbatim — an empty or implausible filter result is
   NOT-DONE, never a self-consistent CAPTURE-CLEAN on an empty file.
   (The scout did not measure the ward-44 subset; this two-step
   count-then-capture is the integrity check, and the gate re-runs the count
   query independently and asserts the deliverable is non-empty with its row
   count inside the band and equal to the recorded count.)
5. Full template per page:
   `$where=ward = 44&$select=<the 22 columns above>&$order=:id&$limit=50000&$offset={offset}`
   (`$order=:id` is load-bearing). Increment offset by 50000 until a short
   page. At the expected subset size (~1/50th of 52,998), one page is likely.
6. Retry policy: one retry on 5xx with 15s backoff, one more with 60s; a
   third failure = STOP-and-report with the error.
7. No joining, no geocoding, no name normalization, no interpretation, no
   deduplication. The deliverable is the frozen raw capture + census.

## First action (A0 baseline)
Record in `attribution/captures/e3-close.md` as your FIRST file action:
current git HEAD (full sha) and full `git status --short`.

## Checkpoint blocks (write-first; append after every page and at end)
Each append carries: pages done, cumulative rows, HTTP statuses, retries,
target-file line count, plus T1 metering lines:
`usage-turns: <count>` and `usage-estimate: <tokens so far>`.
Burn-rate rule: project (usage/pages done) x remaining pages; if the
projection exceeds your turn cap, STOP at the next page boundary, append
`projected-cap-breach: true`, and end.

## Census (after capture, appended to e3-close.md)
- sha256 of the target file.
- Total rows; expected == EXPECTED-WARD44-COUNT (measured by you, recorded
  before pagination); any mismatch = ROW-DELTA-STOP, stated verbatim.
- Header verbatim, exact column names.
- Distinct `license_id` and distinct `legal_name` counts (printed; no
  analysis of contents).
- Empty-field census per column.
- Page rows sum == total rows (arithmetic check printed).
- Source manifest row appended to
  `attribution/captures/e3-source-manifest.csv` (schema as
  `dossier-2e/slices/source_manifest.csv`): row id E3-CAP, DONOR, uupf-x98q,
  endpoint, final query template (with `$order=:id`), fields, page count,
  captured_at, file, sha256, row_count.

## Acceptance (verdict vocabulary — use exactly these tokens)
- CAPTURE-CLEAN: row count == EXPECTED-WARD44-COUNT exactly; header matches
  the select list byte-for-byte; page sum == total; sha recorded; the
  EXPECTED-WARD44-COUNT with its count-query URL recorded in the census.
- ROW-DELTA-STOP: pagination total differs from your own recorded count by
  ANY amount → stop, write both figures verbatim, deliver nothing else, end.
- CHUNK-FAILED-STOP: a request exhausted retries → stop and report.
- DECLARED-GAP: source-side unreachability not covered above.
- CAP-BREACH-STOP: T1 projection exceeds the turn cap → stop with the
  projection recorded.

## SHARED RULES (verbatim)
- Write-first cadence: append close-file checkpoints after every page.
- Batch shell commands per turn; no open-ended exploration beyond this
  charge's named files and endpoints.
- Do not clean, tidy, or modify any file outside `attribution/captures/`
  except the e3-source-manifest.csv append. Other seats may be live; their
  workspaces are snapshots, never tidied.
- No git commits. No deletions. Stream, don't load whole files.
- Off-manifest findings are REPORTED in e3-close.md, never acted on.
- The chunk log/checkpoints are your resume surface — keep them current.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 20.

## AMENDMENT-1 (judge folds, 2026-11-25)
- A-E3-COUNT-KEY: acceptance comparator is `$select=count(*)&$where=ward = 44`
  (row-count aligned); count(license_id) recorded alongside for the null census.
- A-E3-MAGNITUDE-GUARD: 0 < EXPECTED-WARD44-COUNT <= 48,888 required; the
  gate asserts non-empty deliverable, row count inside the band, and equal
  to the recorded count. An empty result is STOP-and-report, never a pass.
