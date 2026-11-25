# CHARGE-ATTR-CAP-E1-MAILING-v1 — E1 mailing-address supplement (pure capture)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. This file is the seat prompt body; it begins with alphanumeric text.

## Discovery basis (pinned)
- Scout: CHARGE-ATTR-SCOUT-v1, seat A manifest (`attribution/scout/manifest-candidates-A.md`,
  sha256 34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca).
- Scout verdict: E1 PROBED. Source manifest census: `dossier-2e/slices/source_manifest.csv`
  (SLICE-B row, sha256 34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135).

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
- Proven query template (SLICE-B, on-disk precedent):
  `$where=substring(pin,1,10) IN ({chunk_pins})&$select=<select list>&$order=:id&$limit=50000&$offset={offset}`
  with chunks of 500 PINs (SLICE-B ran 11 chunks, last chunk 137).
- PRECEDENT HARD VALUE: SLICE-B captured this same dataset over the SAME
  chunked pin10 universe (11 chunks) at **457,565 rows** with a NARROWER
  select list. This charge widens ONLY the select list; the filter and chunk
  universe are identical. Your acceptance row count is therefore **457,565**.
  A delta of ANY size is STOP-and-report with the measured difference — never
  re-filter, never re-chunk differently, never tune to match. A legitimately
  changed source may explain it; that adjudication belongs to the gate.
- Pin universe: `dossier-2e/slices/work/universe.json` (sha256
  e00805ba6f4ba7ef822d3a1f107732725d1f05d9e29a953c6fac9617d1df58ed) — the
  exact list SLICE-B chunked: 5,230 rows, **5,137 distinct pin10** (49 pins
  carry multiple rows; 93 duplicate rows are a universe property, NOT to be
  deduplicated), chunk_size 500, 11 chunks in its `chunks` field. Verify its
  sha256 at first action and record it.

## Capture spec (execute verbatim)
1. Target file: `attribution/captures/e1-mailing-address-supplement.csv`.
2. Endpoint: `https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv`.
3. Select list (the WIDENED list; exactly these columns):
   `pin,pin10,year,mail_address_full,mail_address_city_name,mail_address_state,mail_address_zipcode_1,owner_address_full,owner_address_city_name,owner_address_state,owner_address_zipcode_1`
4. Filter: `$where=substring(pin,1,10) IN ({chunk_pins})` — chunk universe
   from universe.json, 500 PINs per chunk (reuse SLICE-B's chunking; ≤500
   values per query).
5. Pagination: `$limit=50000&$offset={offset}` per chunk until a page returns
   short; then next chunk. `row_id` will NOT be in your select — do not add
   columns beyond the select list.
6. Append rows to the target file streaming (never load the file whole);
   write the chunk log incrementally to
   `attribution/captures/e1-chunk-log.csv` with one row per chunk:
   `chunk_index,chunk_size,pin_first,pin_last,retry,http_status,rows_fetched,fetched_at`.
7. Retry policy: one retry on 5xx with 15s backoff, one more with 60s; a
   third failure marks the chunk FAILED in the log and STOP-and-report (a
   missing chunk is NOT-DONE with the named blocker — never silently skipped,
   never re-filtered around).
8. No joining, no clustering, no interpretation, no deduplication of any
   source rows. The deliverable is the frozen raw capture + census.

## First action (A0 baseline)
Record in `attribution/captures/e1-close.md` as your FIRST file action:
current git HEAD (full sha) and full `git status --short` of the repo.

## Checkpoint blocks (write-first; append incrementally, never one final write)
Append to `attribution/captures/e1-close.md` after EVERY 3 chunks and at the
end of the run, each append carrying: chunks done / total, cumulative rows,
HTTP statuses seen, retries used, and the current target-file line count.

## Census (after capture, appended to e1-close.md)
- sha256 of the target file.
- Total rows; expected 457,565; measured delta stated verbatim if any.
- Header of the file, verbatim, exact column names.
- Distinct pin10 count (expected = universe size; print universe.json count
  alongside).
- Null census per column: count of empty `mail_address_full`,
  `owner_address_full` (scout citywide nulls: 2,656,842 / 2,166,951 —
  informative context only; your ward-scoped measured nulls are the record).
- Chunk rows sum == total rows (arithmetic check printed).
- Source manifest row appended to `attribution/captures/e1-source-manifest.csv`
  (same schema as `dossier-2e/slices/source_manifest.csv`): row id E1-CAP,
  DONOR, 3723-97qp, endpoint, final query template, fields, chunk count,
  captured_at, file, sha256, row_count.

## Acceptance (verdict vocabulary — printed here, use exactly these tokens)
- CAPTURE-CLEAN: row count == 457,565 exactly; header matches the select list
  byte-for-byte; chunk sum == total; distinct pin10 == 5,137; sha
  recorded; chunk log complete for all 11 chunks.
- ROW-DELTA-STOP: measured count differs from 457,565 by ANY amount → stop,
  write the measured difference verbatim into e1-close.md, deliver nothing
  else, end. (Not a failure to be fixed by re-filtering.)
- CHUNK-FAILED-STOP: any chunk exhausted retries → stop and report with the
  chunk index and error.
- DECLARED-GAP: only for a source-side unreachability not covered above.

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
prohibited). Turn cap: 45 (sized: 11 chunks x ~4 turns + census + close).
