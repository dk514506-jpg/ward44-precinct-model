# CHARGE-ATTR-CAP-E6E7-ELMS-v1 — E6 TIF redevelopment agreements + E7 official record (pure capture)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. This file is the seat prompt body; it begins with a non-`---` text
character.

## Discovery basis (pinned)
- Scout: CHARGE-ATTR-SCOUT-v1, seat B manifest
  (`attribution/scout/manifest-candidates-B.md`, sha256
  03e5f847 — full sha in close-scout-B.md), E6 and E7 sections = PROBED.
  Tier-2 in `attribution/scout/MANIFEST-CANDIDATES.md`.
- E6 and E7 share ONE host and access pattern (City Clerk eLMS Legislation
  API) — hence ONE seat, sequential, rate-disciplined.

## CITED-SCOUT-FACTS — cite, don't re-probe
- Serving source is the City Clerk eLMS Legislation API — NOT Legistar
  (chicago.legistar.com ASPX routes return `Invalid parameters!`; its WebAPI
  client `chicago` is configured dead per the scout's control test — do not
  attempt either).
- API host: `https://api.chicityclerkelms.chicago.gov`; spec at
  `/swagger.json` (200, Swagger 2.0, 20 paths). NO auth, no cookie, no CSRF
  token; a plain browser-like User-Agent suffices; no bot wall.
- E6 hard values: `filter=matterCategory eq 'AGREEMENTS | Redevelopment'`
  count = **318** records, years 2010–2026, all titles non-null; 213/318
  titles carry a street address; `top` max = 500; `skip` works; CSV export
  endpoint also 200. Developer name is IN THE TITLE (free text — no
  dedicated developer/vendor field; that characterization stays OUT of this
  capture). PINs are NOT in record metadata; attachment PDFs are NOT
  fetched (links only).
- E7 hard values (all facet-verified by the scout): sitting alderman
  `Lawson, Bennett R.`, personId
  `1628D550-6CF3-ED11-A7C6-001DD804FC2B`, ward 44, isActive true; filed
  matters (`filingSponsorId eq '<personId>'`) = **130**; sponsored matters
  (`sponsors/any(s: s/sponsorName eq 'Lawson, Bennett R.')`) = **367**;
  zoning docket (`filter=controllingBody eq 'Committee on Zoning, Landmarks
  and Building Standards'`) = **1,035**; `GET /person?top=500` = 123
  persons; `GET /body?top=500` = 140 bodies with members[].
- Rate discipline (scout): unmeasured — paginate `top=100` with `skip`,
  strictly sequential, never parallel.

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Capture spec (execute verbatim; all GETs sequential, 1s between requests)
1. E6 LIST: `GET /matter?top=100&skip={n}&filter=matterCategory%20eq%20'AGREEMENTS%20%7C%20Redevelopment'&sort=introductionDate%20desc`
   — paginate until fewer than 100 returned. Expect **318** records total.
   Save the raw JSON pages concatenated to
   `attribution/captures/e6-redev-agreements-list.json`, and a normalized
   rows CSV `attribution/captures/e6-redev-agreements.csv` with columns
   `recordNumber,title,introductionDate,fileYear,status,controllingBody`.
2. E6 DETAIL: for EVERY recordNumber, `GET /matter/recordNumber/{recordNumber}`
   and save each response to
   `attribution/captures/e6-details/{recordNumber}.json` (create the dir).
   These carry attachments[] (fileName, attachmentType, path URL). LINKS
   ONLY — never fetch any attachment/PDF bytes.
3. E7 LISTS (each paginated top=500 with skip until short; raw JSON saved,
   normalized CSVs built):
   - `attribution/captures/e7-matters-filed.json` +
     `e7-matters-filed.csv` — filter `filingSponsorId eq
     '1628D550-6CF3-ED11-A7C6-001DD804FC2B'`; expect **130**.
   - `attribution/captures/e7-matters-sponsored.json` +
     `e7-matters-sponsored.csv` — filter `sponsors/any(s: s/sponsorName eq
     'Lawson, Bennett R.')`; expect **367**.
   - `attribution/captures/e7-zoning-docket.json` + `e7-zoning-docket.csv`
     — filter `controllingBody eq 'Committee on Zoning, Landmarks and
     Building Standards'`; expect **1,035**.
   - CSV columns per matter: `recordNumber,title,introductionDate,fileYear,status,controllingBody,filingSponsor`.
4. E7 PERSON/BODY: `GET /person?top=500` (expect 123) and `GET /body?top=500`
   (expect 140) — raw JSON to `e7-persons.json` / `e7-bodies.json`. No CSV
   required (bodies carry members[] nested).
5. Retry policy: one retry on 5xx with 15s backoff, one more with 60s; a
   third failure on any endpoint = STOP-and-report with the endpoint and
   error. A missing detail record is NOT-DONE with its recordNumber named —
   never skipped silently.
6. No joining, no title parsing, no developer-name extraction, no
   interpretation, no deduplication. The deliverable is the frozen raw
   captures + row CSVs + census.

## First action (A0 baseline)
Record in `attribution/captures/e6e7-close.md` as your FIRST file action:
current git HEAD (full sha) and full `git status --short`.

## Checkpoint blocks (write-first; append after every 25 detail GETs, after
each list capture, and at end)
Each append carries: phase (list/detail), records done / total, HTTP
statuses, retries, files written, plus T1 metering lines:
`usage-turns: <count>` and `usage-estimate: <tokens so far>`.
Burn-rate rule: project (usage/records done) x remaining records; if the
projection exceeds your turn cap, STOP at the next detail boundary, append
`projected-cap-breach: true` with the resume point (last completed
recordNumber), and end.

## Census (after capture, appended to e6e7-close.md)
- sha256 of every deliverable file (list JSONs, row CSVs, and a single
  sha over the e6-details/ directory recorded as file count + total bytes +
  per-file sha list appended to the census).
- E6: list record count (expected 318, delta verbatim if any); detail
  records fetched / 318; records whose saved detail contains
  `attachments` (count only); total attachment links enumerated (count
  only, into `e6-attachment-links.csv` with columns
  `recordNumber,fileName,attachmentType,path` — no bytes fetched).
- E7: filed count (130), sponsored count (367), zoning count (1035),
  persons (123), bodies (140) — measured vs expected, deltas verbatim.
- Page sums == totals per list (arithmetic checks printed).
- Source manifest rows appended to
  `attribution/captures/e6e7-source-manifest.csv` (schema as
  `dossier-2e/slices/source_manifest.csv`): one row per capture stream —
  E6-LIST, E6-DETAIL (row_count = detail files), E7-FILED, E7-SPONSORED,
  E7-ZONING, E7-PERSONS, E7-BODIES; scope ELMS; dataset_id =
  api.chicityclerkelms.chicago.gov; endpoint = the final template; fields =
  the CSV/JSON columns; chunk_count = pages fetched; captured_at, file,
  sha256, row_count. No blank cells.

## Acceptance (verdict vocabulary — use exactly these tokens)
- CAPTURE-CLEAN: E6 list == 318; details == 318 files; all five E7 counts
  match their expected values exactly; page sums == totals; all shas
  recorded; zero attachment bytes fetched; manifest rows complete.
- ROW-DELTA-STOP: ANY list count differs from its expected value → stop,
  write both figures verbatim, deliver nothing else, end.
- CHUNK-FAILED-STOP: any request exhausted retries → stop and report.
- DECLARED-GAP: source-side unreachability not covered above.
- CAP-BREACH-STOP: T1 projection exceeds the turn cap → stop at the next
  detail boundary with the resume point recorded.

## SHARED RULES (verbatim)
- Write-first cadence: append close-file checkpoints after each list and
  every 25 details.
- Batch shell commands per turn (e.g. 10 detail GETs per turn); strictly
  sequential requests with 1s spacing; no parallel fetching.
- Do not clean, tidy, or modify any file outside `attribution/captures/`
  except the e6e7-source-manifest.csv append. Other seats may be live; their
  workspaces are snapshots, never tidied.
- No git commits. No deletions.
- Off-manifest findings are REPORTED in e6e7-close.md, never acted on.
- The checkpoints (with resume point) are your resume surface — keep them
  current.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 70
(sized: ~4 list pages E6 + 32 detail-turn batches at 10/turn + ~7 E7 pages +
census/close + checkpoint appends).
