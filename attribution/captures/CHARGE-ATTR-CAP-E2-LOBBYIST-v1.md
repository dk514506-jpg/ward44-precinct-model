# CHARGE-ATTR-CAP-E2-LOBBYIST-v1 — E2 lobbyist gifts (pure capture)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. This file is the seat prompt body; it begins with a non-`---` text
character.

## Discovery basis (pinned)
- Scout: CHARGE-ATTR-SCOUT-v1, seat A manifest
  (`attribution/scout/manifest-candidates-A.md`, sha256
  34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca), E2
  section = PROBED. Tier-1 recommendation in
  `attribution/scout/MANIFEST-CANDIDATES.md`.

## CITED-SCOUT-FACTS — cite, don't re-probe
- Host verified on its own domain: HTTP 200 on
  `https://data.cityofchicago.org/api/views/p9p7-vfqc.json`;
  dataset `Lobbyist Data - Contributions`, city portal, unauthenticated.
- Metadata field list (10 fields): `contribution_id` (number),
  `period_start` (calendar_date), `period_end` (calendar_date),
  `contribution_date` (calendar_date), `recipient` (text), `amount`
  (number), `lobbyist_id` (number), `lobbyist_first_name` (text),
  `lobbyist_last_name` (text), `created_date` (calendar_date).
  NOTE (measured, settled): NO employer column exists in this view;
  lobbyist identity is `lobbyist_id` + first/last name only.
- Citywide hard counts (scout aggregate probe): count(*) = 9,315;
  count(recipient) = 9,315; count(amount) = 9,315; count(lobbyist_id) =
  9,315; count(contribution_date) = 9,315.
- No PIN/address/ward columns: this is a contributor-recipient table keyed
  to committee names via the text field `recipient`. Full-university capture
  is the spec (9,315 rows fits ONE page at $limit=50000; no chunking).

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Capture spec (execute verbatim)
1. Target file: `attribution/captures/e2-lobbyist-contributions.csv`.
2. Endpoint: `https://data.cityofchicago.org/resource/p9p7-vfqc.csv` with
   full template:
   `$select=contribution_id,period_start,period_end,contribution_date,recipient,amount,lobbyist_id,lobbyist_first_name,lobbyist_last_name,created_date&$order=:id&$limit=50000&$offset={offset}`
   (`$order=:id` is load-bearing for any pagination; at 9,315 rows one page
   is expected).
3. Pagination: increment offset by 50000 until a short page; append rows
   streaming.
4. Retry policy: one retry on 5xx with 15s backoff, one more with 60s; a
   third failure = STOP-and-report with the error (never a silent partial).
5. No joining, no filtering by recipient or date, no interpretation, no
   deduplication. The deliverable is the frozen raw capture + census.

## First action (A0 baseline)
Record in `attribution/captures/e2-close.md` as your FIRST file action:
current git HEAD (full sha) and full `git status --short`.

## Checkpoint blocks (write-first; append after every page and at end)
Each append carries: pages done, cumulative rows, HTTP statuses, retries,
target-file line count, plus T1 metering lines:
`usage-turns: <count>` and `usage-estimate: <tokens so far>`.
Burn-rate rule: project (usage/pages done) x remaining pages; if the
projection exceeds your turn cap, STOP at the next page boundary, append a
final block with `projected-cap-breach: true`, and end.

## Census (after capture, appended to e2-close.md)
- sha256 of the target file.
- Total rows; expected **9,315**; measured delta verbatim if any.
- Header verbatim, exact column names.
- Distinct `recipient` count and distinct `lobbyist_id` count (printed;
  no analysis of their contents).
- Date range of `contribution_date` (min/max only).
- Empty-field census per column (count of blank values).
- Chunk/page rows sum == total rows (arithmetic check printed).
- Source manifest row appended to
  `attribution/captures/e2-source-manifest.csv` (schema as
  `dossier-2e/slices/source_manifest.csv`): row id E2-CAP, DONOR, p9p7-vfqc,
  endpoint, final query template (with `$order=:id`), fields, page count,
  captured_at, file, sha256, row_count.

## Acceptance (verdict vocabulary — use exactly these tokens)
- CAPTURE-CLEAN: row count == 9,315 exactly; header matches the select list
  byte-for-byte; page sum == total; page log complete; sha recorded.
- ROW-DELTA-STOP: any difference from 9,315 → stop, write the measured
  difference verbatim, deliver nothing else, end.
- CHUNK-FAILED-STOP: a request exhausted retries → stop and report.
- DECLARED-GAP: source-side unreachability not covered above.
- CAP-BREACH-STOP: T1 projection exceeds the turn cap → stop with the
  projection recorded.

## SHARED RULES (verbatim)
- Write-first cadence: append close-file checkpoints after every page.
- Batch shell commands per turn; no open-ended exploration beyond this
  charge's named files and endpoints.
- Do not clean, tidy, or modify any file outside `attribution/captures/`
  except the e2-source-manifest.csv append. Other seats may be live; their
  workspaces are snapshots, never tidied.
- No git commits. No deletions. Stream, don't load whole files.
- Off-manifest findings are REPORTED in e2-close.md, never acted on.
- The chunk log and checkpoint appends are your resume surface — keep them
  current.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 20.
