# CHARGE-ATTR-CAP-GEOCACHE-v1 — census geocoder cache over cluster addresses (keyless; pure capture)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Discovery basis (pinned)
- Geocoder: U.S. Census Bureau geocoding service, KEYLESS for geocoding
  (api.census.gov keys are NOT required for geocoding; only data queries
  need keys — skill record). Batch endpoint:
  `POST https://geocoding.geo.census.gov/geocoder/geographies/addressbatch`
  (multipart form: addressFile, benchmark=Public_AR_Current,
  vintage=Census2020_Current, returntype=geographies). Batch limit: 10,000
  lines per POST. Fallback single-line endpoint:
  `GET .../geocoder/locations/onelineaddress?address=<a>&benchmark=...&format=json`.
- Input (precondition — gated): `attribution/analysis/cluster-portfolio/cluster_portfolio.csv`
  (GATED PASS 13974e2). FIRST ACTION: verify its sha256 against the gated
  close file `attribution/analysis/cluster-portfolio/close-cluster-portfolio.md`;
  mismatch = PRECONDITION-FAIL-STOP. Address source: the `address_key`
  column (format 'MAILSTREET|CITY|ZIP') — transform mechanically: split on
  '|', form '<street>, <city>, IL <zip>' (one input line per cluster),
  carrying cluster_id. Expected input rows: 4,042 (4,041 clusters + the
  NO-ADDRESS group — NO-ADDRESS rows are SKIPPED and counted, never
  geocoded; expected geocode submissions = 4,041 minus any rows whose
  address_key is empty — counted, not guessed).

## Working directory
Every action runs from `/home/greenknight/ward44-model`.

## Capture spec (execute verbatim)
1. Cache file: `attribution/captures/geocache-cluster-addresses.csv` —
   append-only; one row per submitted address:
   `cluster_id,input_address,match_status,matched_address,lon,lat,tiered_match_level,endpoint_used,queried_at`
   (batch endpoint returns CSV fields; map them verbatim; single-line
   fallback rows marked endpoint_used=onelineaddress).
2. Batch discipline: chunk the input to <=10,000 lines per POST (expected:
   1 POST); 1s between requests; one retry on 5xx/timeout with 15s backoff,
   one more with 60s; third failure = STOP-and-report with the chunk range.
3. Fallback lane: any address the batch returns as No_Match gets ONE
   single-line retry with minor whitespace normalization only (collapse
   multiple spaces; no abbreviation expansion, no direction folding) —
   result recorded with the same verbatim discipline. A second No_Match is
   FINAL and ships to the unmatched file.
4. Unmatched register: `attribution/captures/geocache-unmatched.csv` —
   unmatched addresses are their own file, never dropped, never guessed.
5. No join, no precinct assignment, no interpretation. (Precinct
   assignment/render is a later map-pipeline step consuming this cache.)

## First action (A0 baseline)
Close file (`attribution/captures/geocache-close.md`) records git HEAD +
full `git status --short` + the precondition sha verification FIRST.

## Checkpoint blocks (after each POST and at end)
Submitted/matched/unmatched counts so far, HTTP statuses, T1 lines
(`usage-turns:`, `usage-estimate:`), burn-rate CAP-BREACH-STOP rule.

## Census
- RAW FIRST BATCH RESPONSE HEADER printed verbatim in the close file
  (RECOMMENDED-1, judge L3 note) before any parsing is trusted.
- sha256 of cache + unmatched files.
- Submitted (expected == computed input count, printed with its derivation);
  matched (any Match tier); No_Match final counts.
- Match-tier value_counts (counts only).
- Duplicate cluster_id check (0 expected).
- Source manifest row appended to
  `attribution/captures/geocache-source-manifest.csv` (schema as
  `dossier-2e/slices/source_manifest.csv`): row id GEOCACHE-CAP, scope GEO,
  dataset_id geocoding.geo.census.gov, endpoint, query_template (POST form
  description), fields, chunk_count, captured_at, files, sha256, row_count.

## Acceptance (verdict vocabulary)
GEOCACHE-CLEAN (submitted == derived input count; every submitted address
has a cache row match or unmatched-file row; duplicate check 0; shas
recorded) | INPUT-COUNT-DELTA-STOP | CHUNK-FAILED-STOP | PRECONDITION-FAIL-STOP
| CAP-BREACH-STOP — STOP semantics as in the E5 charge (both figures verbatim).

## SHARED RULES (verbatim)
Write-first cadence after each POST; batch shell per turn; no exploration
beyond named files/endpoints; do not tidy anything outside
attribution/captures/ (except the source-manifest append); no git commits;
no deletions; off-manifest findings REPORTED, never acted on; checkpoints
are the resume surface.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 15.
