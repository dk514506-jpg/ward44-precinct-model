---
charge_id: CHARGE-ATTR-E1-CAPTURE-v1
subject: CAPTURE LEG 1 — E1 mailing-address supplement (Assessor Parcel
  Addresses, 3723-97qp) ward-scoped bulk capture
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal), pending — PROGRESS-2026-11-25-ATTRIBUTION-WAVE.md
  "Awaiting the principal's signature"; capture order per
  attribution/scout/MANIFEST-CANDIDATES.md TIER 1 #1
addressee: one retrieval seat (cmd -p --yolo --tools-all, GOAT lane)
status: STAGED — dispatch awaits the principal's explicit order naming this
  launch. A general approval of the plan is not a dispatch order.
stage: /home/greenknight/ward44-model/attribution/capture/e1-parcel-addresses/
model: deepseek/deepseek-v4.1-flash (measured workhorse for chunked Socrata
  slices; judge review precedes any launch)
cap: 30 turns (11 chunks + census + close + self-verify; checkpoint cadence
  converts any cap-hit into an append-only continuation)
scope: ATTR-E1
discovery_basis: attribution/scout/manifest-candidates-A.md (E1 section, sha
  34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca) — the
  scout PROBED this dataset; this charge CITES those facts, it does not
  re-probe them.

## PRIMARY OBJECTIVE
Execute a pure BULK CAPTURE of the Assessor Parcel Addresses dataset
(`3723-97qp` @ `datacatalog.cookcountyil.gov`) restricted to the ward pin10
universe, producing one frozen, sha-pinned CSV that carries the full
mailing/owner STREET address columns the existing name-only capture lacks.
Zero joining, zero analysis, zero interpretation. An empty or partial
capture is a FAIL, not a pass.

## FROZEN INPUTS (verify sha FIRST ACTION; mismatch = STOP, report NOT-DONE)
| input | path | sha256 |
|---|---|---|
| pin10 universe | dossier-2e/dossier-work/d-ownership/owner_year.csv | ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392 |
The universe is the 5,133 DISTINCT values of the `pin10` column of this file
(orchestrator-measured 2026-11-25: 407,797 rows, 5,133 distinct pin10). The
seat derives the pin10 set from this file itself — never from memory.

## CITED SCOUT FACTS (cite, don't probe; re-probing a known answer wastes budget)
- Host verification already DONE: HTTP 200 on
  `https://datacatalog.cookcountyil.gov/api/views/3723-97qp.json`; name
  `Assessor - Parcel Addresses`; 18 fields, all `text` except `year`.
- Field list (verbatim, from /api/views metadata): `pin`, `pin10`, `year`,
  `prop_address_full`, `prop_address_city_name`, `prop_address_state`,
  `prop_address_zipcode_1`, `mail_address_name`, `mail_address_full`,
  `mail_address_city_name`, `mail_address_state`, `mail_address_zipcode_1`,
  `owner_address_name`, `owner_address_full`, `owner_address_city_name`,
  `owner_address_state`, `owner_address_zipcode_1`, `row_id`.
- County-wide `count(*) = 50,672,323`; `count(mail_address_full) =
  48,015,481`; `count(owner_address_full) = 48,505,372` (hard scout values).
- Ward-slice precedent: SLICE-B (7 columns, same 5,133-pin filter) captured
  457,565 rows / 47,926,968 B.

## SELECT AND QUERY SPEC (verbatim, no variation)
- Select list (11 columns, exactly):
  `pin,pin10,year,mail_address_full,mail_address_city_name,mail_address_state,mail_address_zipcode_1,owner_address_full,owner_address_city_name,owner_address_state,owner_address_zipcode_1`
- Filter template: `$where=pin10 IN ({chunk_pins})` — native `pin10` column,
  10-digit form, directly present (scout-confirmed aggregable).
- Chunking: <=500 pin10 values per query (11 chunks for 5,133 pins).
- Endpoint: `https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv`.
  Unauthenticated; a real tool UA. Off-manifest findings are REPORTED in the
  close, never downloaded.

## GOALS
- G1 CAPTURE: all 11 chunks retrieved and concatenated in chunk order into
  `e1_parcel_addresses.csv` in the stage directory. Stream or chunk-append;
  never hold the full county corpus in memory (irrelevant here — the ward
  slice is ~75 MB).
- G2 CENSUS: append-only close report `close-e1-capture.md` with: per-chunk
  query string, per-chunk row counts, concatenated row count, distinct pin10
  count in the OUTPUT, non-null counts for `mail_address_full` and
  `owner_address_full`, sha256 of the output CSV, and a YEAR-COVERAGE TABLE
  (every `year` value CAPTURED with row counts; any year present in the
  source but absent here counted ABSENT-FROM-SOURCE vs FAILED explicitly).
- G3 SELF-VERIFY: re-verify the output sha reproduces and re-count rows from
  the file at disk (not from memory of the download).

## ACCEPTANCE (each with falsifier)
- A1: output file exists at the stage path with sha256 recorded in the
  close; falsifier — recomputed sha differs from the recorded sha.
- A2: row count equals 457,565 (SLICE-B hard precedent over the identical
  5,133-pin filter, widened select). falsifier — measured count differs from
  457,565 by ANY amount => STOP-and-report the measured difference with the
  per-chunk breakdown; NEVER re-filter differently than specified to make
  the number match. (A legitimately changed source may explain the delta;
  that ruling belongs to the gate, not the seat.)
- A3: distinct pin10 in the OUTPUT >= the 5,133-input universe coverage of
  the prior slice (5,133); falsifier — output distinct pin10 count < 5,133,
  or any input pin10 with zero output rows unreported.
- A4: header is byte-exact to the 11-column select list above; falsifier —
  any missing, extra, or reordered column.
- A5: NON-EMPTY on the point of the capture: non-null `mail_address_full`
  count > 0 AND non-null `owner_address_full` count > 0 in the OUTPUT,
  measured at disk; falsifier — either count is 0.
- A6: close report exists with every G2 census field present; falsifier —
  any census field absent or asserted from memory rather than measured.
- A7: year-coverage table complete, none silent; falsifier — a year value
  in the output absent from the table, or an unexplained CAUGHT/FAILED cell.

## NON-GOALS
- No clustering, no join to owner_year.csv or any other artifact, no
  normalization of address strings, no deduplication, no enrichment.
- No captures beyond the named select list; no county-wide pull (8.4 GB).
- No analysis prose in the close beyond census facts.

## DEFECT-LEDGER OBLIGATIONS
- Checkpoint cadence is MANDATORY: the close report is the seat's FIRST file
  action (stub) and every chunk appends a block carrying that chunk's query
  hash, row count, and expected-vs-measured values ('expected' printed from
  the query's own $limit/$offset math, never tuned). A close report with
  checkpoint blocks but missing sections = continuation expected, not a
  failed run.
- Session persistence ON (ledger must carry usage.costUsd for the gate).
- Shared rules block (verbatim from DISPATCH-ATTR precedent): write-first
  cadence; batched shell per turn; cleanup ban; facts-only vocabulary.
  The SHARED RULES block is embedded verbatim in the seat brief, which IS
  the seat prompt (alphanumeric-first — no leading YAML `---`).

## RULING CONTEXT (do not reopen)
- Assessor-leg outcome unmapping (no inference from reason codes) — settled
  2026-11-25, does not apply to this capture but is preserved context.
- Beneficial-owner caveat: mailing addresses are MECHANISM-1 link material,
  not beneficial ownership; the capture carries no ownership claim.
- Staging law: this charge is authored, not launched. Judge review
  (different model family, 5 lenses, DATA-ACCESS TABLE included) runs after
  the principal's dispatch order, before the retrieval seat launches.
