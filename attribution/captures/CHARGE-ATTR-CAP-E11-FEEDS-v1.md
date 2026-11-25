# CHARGE-ATTR-CAP-E11-FEEDS-v1 — E11 news feed snapshot (pure capture)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. This file is the seat prompt body; it begins with a non-`---` text
character.

## Discovery basis (pinned)
- Scout: CHARGE-ATTR-SCOUT-v1, seat C manifest
  (`attribution/scout/manifest-candidates-C.md`, sha256
  2d4a3571a8a6f570e7bed2529f1727b5d5fe566a15da5b107e0c705b8f16cd1d), E11
  section = PROBED (composite). Tier-1 recommendation in
  `attribution/scout/MANIFEST-CANDIDATES.md`.

## CITED-SCOUT-FACTS — cite, don't re-probe; the three feeds below are
verified live as of the scout's probe date
1. Block Club Chicago — `https://blockclubchicago.org/feed/` — HTTP 200,
   RSS 2.0, hourly declared cadence, title "Block Club Chicago".
2. Chicago Sun-Times — `https://chicago.suntimes.com/feed` (resolves to
   `https://chicago.suntimes.com/rss/index.xml`) — HTTP 200, Atom 1.0,
   title "Chicago Sun-Times - All".
3. Connect CRE — `https://connectcre.com/feed/` (redirects to
   `https://www.connectcre.com/feed/`) — HTTP 200, RSS 2.0, hourly cadence,
   title "Connect CRE" (nationally scoped; no Chicago-only feed verified).
- Crain's (chicagobusiness.com): SCOUT-BLOCKED — all three canonical feed
  paths (`/rss.xml`, `/rss`, `/feed/`) returned HTTP 404 with the bounded
  3-attempt trail already recorded in the manifest. DO NOT re-probe Crain's;
  carry it as a declared gap, exactly as recorded.

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Capture spec (execute verbatim)
1. Fetch each feed ONCE with a real tool UA (e.g.
   `ward44-model/1.0 (research)`), saving the RAW XML verbatim:
   - `attribution/captures/e11-blockclub-feed.xml`
   - `attribution/captures/e11-suntimes-feed.xml`
   - `attribution/captures/e11-connectcre-feed.xml`
2. Build an entry inventory per feed as CSV (metadata only — NEVER article
   bodies): `attribution/captures/e11-feed-entries.csv` with columns
   `source,entry_index,title,link,published,updated` — one row per feed
   entry, source in {blockclub, suntimes, connectcre}.
3. One retry on 5xx with 15s backoff for any feed; a second failure marks
   that feed FAILED and STOP-and-report (a missing feed is NOT-DONE with
   the named blocker, never skipped).
4. No interpretation, no keyword filtering, no content classification, no
   following article links. The deliverable is the frozen feed snapshots +
   entry inventory.

## First action (A0 baseline)
Record in `attribution/captures/e11-close.md` as your FIRST file action:
current git HEAD (full sha) and full `git status --short`.

## Checkpoint blocks (write-first; append after each feed and at end)
Each append carries: feeds done / 3, entry counts so far, HTTP statuses,
target files written, plus T1 metering lines:
`usage-turns: <count>` and `usage-estimate: <tokens so far>`.
Burn-rate rule: project usage across remaining feeds; if the projection
exceeds your turn cap, STOP, append `projected-cap-breach: true`, end.

## Census (after capture, appended to e11-close.md)
- sha256 of each of the four deliverable files.
- Per feed: HTTP status, final URL (after redirect), entry count in the XML,
  entry rows written to the CSV, channel title verbatim, feed-level
  lastBuildDate/updated verbatim.
- Cross-check: CSV rows per source == entry count parsed from the XML
  (arithmetic check printed).
- Crain's: carried as DECLARED-GAP with the scout's 3-attempt trail cited
  by reference (no re-probe).
- Source manifest rows appended to
  `attribution/captures/e11-source-manifest.csv` (schema as
  `dossier-2e/slices/source_manifest.csv`): one row per feed, ids
  E11-BLOCKCLUB / E11-SUNTIMES / E11-CONNECTCRE, NEWS scope, endpoint =
  final URL, fields = entry inventory columns, captured_at, file, sha256,
  row_count.

## Acceptance (verdict vocabulary — use exactly these tokens)
- CAPTURE-CLEAN: all three feeds fetched HTTP 200; XML snapshots saved
  verbatim; entry-inventory rows == parsed entry counts per feed; all four
  shas recorded; Crain's carried as DECLARED-GAP.
- FEED-FAILED-STOP: any feed exhausted retries → stop and report with the
  feed name and error.
- DECLARED-GAP: only for a source-side unreachability not covered above.
- CAP-BREACH-STOP: T1 projection exceeds the turn cap → stop with the
  projection recorded.

## SHARED RULES (verbatim)
- Write-first cadence: append close-file checkpoints after each feed.
- Batch shell commands per turn; no open-ended exploration beyond this
  charge's named URLs and files.
- Do not clean, tidy, or modify any file outside `attribution/captures/`
  except the e11-source-manifest.csv append. Other seats may be live; their
  workspaces are snapshots, never tidied.
- No git commits. No deletions.
- Off-manifest findings (new feeds discovered, redirect oddities) are
  REPORTED in e11-close.md, never acted on.
- The close-file checkpoints are your resume surface — keep them current.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 15.

## AMENDMENT-1 (judge fold, A-E11-MANIFEST-MAP, 2026-11-25)
The e11-source-manifest.csv rows map ALL 11 columns of the pinned schema
(dossier-2e/slices/source_manifest.csv): slice_id = E11-BLOCKCLUB /
E11-SUNTIMES / E11-CONNECTCRE; scope = NEWS; dataset_id = the feed host
(blockclubchicago.org / chicago.suntimes.com / www.connectcre.com);
endpoint = the FINAL URL after redirect as measured by the seat;
query_template = the feed URL requested (one per row); fields = the entry
inventory columns (source,entry_index,title,link,published,updated);
chunk_count = 1 (single GET per feed); captured_at, file, sha256,
row_count as specified in §Census. No cell left blank.
