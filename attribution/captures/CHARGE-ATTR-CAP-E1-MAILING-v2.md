# CHARGE-ATTR-CAP-E1-MAILING-v2 — E1 mailing-address supplement (pure capture)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. This file is the seat prompt body; it begins with a non-`---` text
character. It SUPERSEDES v1 (sha 36070068367c540ae70eda133e69c8510c49fd36b05
ed999b0fd7b3ab9b8aaff), folding judge amendments A-PIN10, A-ORDER, A-CWD,
A-PREFIX-WORDING (verdict sha carried in this commit) plus the principal's
mid-run token-metering amendment T1.

## Discovery basis (pinned)
- Scout: CHARGE-ATTR-SCOUT-v1, seat A manifest (`attribution/scout/manifest-candidates-A.md`,
  sha256 34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca).
- Scout verdict: E1 PROBED. Source manifest census: `dossier-2e/slices/source_manifest.csv`
  (SLICE-B row, sha256 34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135).
- Judge verdict on v1: `attribution/reviews/judge-verdict-cap-e1.md` —
  DISPATCH-READY-WITH-AMENDMENTS; this v2 folds all four.

## CITED-SCOUT-FACTS — cite, don't re-probe
- Host verified on its own domain: HTTP 200 on
  `https://datacatalog.cookcountyil.gov/api/views/3723-97qp.json`;
  dataset `Assessor - Parcel Addresses`, county portal, unauthenticated.
- Metadata field list (18 fields): `pin`, `pin10`, `year`, `prop_address_full`,
  `prop_address_city_name`, `prop_address_state`, `prop_address_zipcode_1`,
  `mail_address_name`, `mail_address_full`, `mail_address_city_name`,
  `mail_address_state`, `mail_address_zipcode_1`, `owner_address_name`,
  `owner_address_full`, `owner_address_city_name`, `owner_address_state`,
  `owner_address_zipcode_1`, `row_id`. All text except `year` (number).
- Citywide aggregates (hard counts from the scout's single aggregate probe):
  count(*) = 50,672,323; count(mail_address_full) = 48,015,481;
  count(owner_address_full) = 48,505,372.
- Pin universe: `/home/greenknight/ward44-model/dossier-2e/slices/work/universe.json`
  (sha256 e00805ba6f4ba7ef822d3a1f107732725d1f05d9e29a953c6fac9617d1df58ed) —
  the exact list SLICE-B chunked (all 11 chunk boundaries equal SLICE-B's
  chunk-log pin_first/pin_last, judge-verified): 5,230 rows, 5,137 distinct
  pin10 (49 pins carry multiple rows; 93 duplicate rows are a universe
  property, NOT to be deduplicated), chunk_size 500, 11 chunks in its
  `chunks` field. Verify its sha256 at first action and record it.
- PRECEDENT HARD VALUE: SLICE-B captured this same dataset over the SAME
  chunked pin10 universe (11 chunks) at **457,565 rows** with a NARROWER
  select list (sha of its capture file above). This charge widens ONLY the
  select list; the filter, order, and chunk universe are identical. Your
  acceptance row count is therefore **457,565**. A delta of ANY size is
  STOP-and-report with the measured difference — never re-filter, never
  re-chunk differently, never tune to match. A legitimately changed source
  may explain it; that adjudication belongs to the gate.

## Working directory (A-CWD)
Every action runs from `/home/greenknight/ward44-model`. Paths below are
repo-relative to that root; never resolve them elsewhere.

## Capture spec (execute verbatim)
1. Target file: `attribution/captures/e1-mailing-address-supplement.csv`.
2. Endpoint: `https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv`.
3. Select list (the WIDENED list; exactly these columns):
   `pin,pin10,year,mail_address_full,mail_address_city_name,mail_address_state,mail_address_zipcode_1,owner_address_full,owner_address_city_name,owner_address_state,owner_address_zipcode_1`
4. Full query template per page (A-ORDER: the `$order=:id` clause is
   LOAD-BEARING — offset paging without a stable order can duplicate or drop
   rows on the multi-page chunks; the SLICE-B precedent fetched every chunk
   WITH `$order=:id`):
   `$where=substring(pin,1,10) IN ({chunk_pins})&$select=<the 11 columns above>&$order=:id&$limit=50000&$offset={offset}`
   The same template, verbatim, is what you write into the
   e1-source-manifest.csv query_template field.
5. Chunk universe from universe.json's `chunks` array, read verbatim — 11
   chunks, 500 PINs each (last 137). Do not re-derive the partition.
6. Pagination: increment `$offset` by 50000 per page until a page returns
   short (< 50,000 rows); then next chunk.
7. `row_id` is NOT in your select — do not add columns beyond the select list.
8. Append rows to the target file streaming (never load the file whole);
   write the chunk log incrementally to
   `attribution/captures/e1-chunk-log.csv` with one row per chunk:
   `chunk_index,chunk_size,pin_first,pin_last,retry,http_status,rows_fetched,fetched_at`.
9. Retry policy: one retry on 5xx with 15s backoff, one more with 60s; a
   third failure marks the chunk FAILED in the log and STOP-and-report (a
   missing chunk is NOT-DONE with the named blocker — never silently skipped,
   never re-filtered around).
10. No joining, no clustering, no interpretation, no deduplication of any
    source rows. The deliverable is the frozen raw capture + census.

## First action (A0 baseline)
Record in `attribution/captures/e1-close.md` as your FIRST file action:
current git HEAD (full sha) and full `git status --short` of the repo.

## Mid-run token metering (T1, principal amendment — MECHANICAL)
Every checkpoint append (see below) MUST carry, in its last two lines:
- `usage-turns: <current conversation turn count>`
- `usage-estimate: <your session's cumulative token estimate from the last
  checkpoint, or your best count of prompt+output if the exact figure is
  unavailable>`
Burn-rate rule: at each checkpoint, project (usage so far / chunks done) x
remaining chunks. If the projection exceeds your turn cap of 45, STOP at the
next chunk boundary, append a final checkpoint block carrying
`projected-cap-breach: true` plus the measured figures, and end. A
cap-breach stop is NOT-DONE with the projection as the named blocker —
never a push through the cap, never a silent cap death. The checkpoint
cadence (every 3 chunks) bounds the maximum waste of an over-projection to
3 chunks of turns.

## Checkpoint blocks (write-first; append incrementally, never one final write)
Append to `attribution/captures/e1-close.md` after EVERY 3 chunks and at the
end of the run, each append carrying: chunks done / total, cumulative rows,
HTTP statuses seen, retries used, the current target-file line count, AND the
T1 usage-turns / usage-estimate lines.

## Census (after capture, appended to e1-close.md)
- sha256 of the target file.
- Total rows; expected 457,565; measured delta stated verbatim if any.
- Header of the file, verbatim, exact column names.
- Distinct pin10 count (A-PIN10: expected **5,133** — the count the charge's
  own precedent yields; the universe's 5,137 is printed alongside, and the
  4 pin10 known-absent from the source are recorded by value:
  1420999001, 1421999001, 1428999001, 1429999001. A faithful capture of
  SLICE-B's exact row set carries exactly 5,133; do NOT deduplicate source
  rows to manufacture either figure).
- Null census per column: count of empty `mail_address_full`,
  `owner_address_full` (scout citywide nulls: 2,656,842 / 2,166,951 —
  informative context only; your ward-scoped measured nulls are the record).
- Chunk rows sum == total rows (arithmetic check printed).
- Source manifest row appended to `attribution/captures/e1-source-manifest.csv`
  (same schema as `dossier-2e/slices/source_manifest.csv`): row id E1-CAP,
  DONOR, 3723-97qp, endpoint, final query template (including `$order=:id`),
  fields, chunk count, captured_at, file, sha256, row_count.

## Acceptance (verdict vocabulary — printed here, use exactly these tokens)
- CAPTURE-CLEAN: row count == 457,565 exactly; header matches the select list
  byte-for-byte; chunk sum == total; distinct pin10 == 5,133 (with the
  universe's 5,137 printed alongside and the 4 known-absent pin10 recorded);
  sha recorded; chunk log complete for all 11 chunks.
- ROW-DELTA-STOP: measured count differs from 457,565 by ANY amount → stop,
  write the measured difference verbatim into e1-close.md, deliver nothing
  else, end. (Not a failure to be fixed by re-filtering.)
- CHUNK-FAILED-STOP: any chunk exhausted retries → stop and report with the
  chunk index and error.
- DECLARED-GAP: only for a source-side unreachability not covered above.
- CAP-BREACH-STOP: T1 projection exceeds the turn cap at a checkpoint →
  stop at the next chunk boundary with the projection recorded.

## SHARED RULES (verbatim)
- Write-first cadence: append close-file checkpoints every 3 chunks.
- Batch shell commands per turn; no open-ended exploration beyond this
  charge's named files and endpoints.
- Do not clean, tidy, or modify any file outside `attribution/captures/`
  except the e1-source-manifest.csv append. Other seats may be live in this
  repo; their workspaces are snapshots, never tidied.
- No git commits. No deletions. Stream, don't load whole files.
- Off-manifest findings (extra columns discovered, endpoint oddities) are
  REPORTED in e1-close.md, never acted on.
- If you reach your turn cap mid-run, the chunk log and checkpoint appends
  are your resume surface — keep them current.

## Cost gate
Compute/capture charge, GOAT-billed cmd lane, session persisted (--no-session
prohibited). Turn cap: 45. T1 mid-run metering per checkpoint blocks; ledger
cost read from the persisted session at the gate; breach = gate FAIL.
