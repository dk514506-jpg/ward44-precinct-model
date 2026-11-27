---
charge_id: CHARGE-ATTR-Z2-PROBE-POLICY-TIMELINE-v1 (amended per FOLD-Z2P-panel)
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction; amendments per team
  panel fold (TA2/TE2/TJ2, zero dissents).
addressee seat: one probe seat (bounded fetches; hosts named in the
  receipt's host ledger, seeded from the on-disk reuse surface)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/z2-policy-probe/

## PRIMARY OBJECTIVE
Determine WHETHER and HOW a ward-44 rezoning timeline (1990-2026,
ward-scoped, no citywide projection) can be captured at evidence grade.
The receipt MUST assign exactly one FEASIBILITY VERDICT from a
pre-registered vocabulary, with the measured condition that assigns it:
(i) FEASIBLE (= GO) — a ward-scoped route (sponsor/committee filter, NO
ward field assumed) covers the full 1990-2026 window, ordinance text is
text-extractable (text layer confirmed on sample PDFs), and volume is
known as exact sponsor-filtered counts; (ii) FEASIBLE-WINDOWED (=
CONDITIONAL-GO) — the machine-readable route covers only a sub-window
(e.g. 2010-2026) and the pre-window leg (1990-2009) requires a NAMED
alternative source (Council-journal/archive) with a declared access
cost, OR is declared EMPTY: unreachable-digitally; (iii) INFEASIBLE (=
NO-GO) — no ward-scoped route exists and the only remaining path is
citywide projection, which is barred. The receipt states which verdict
and cites the measured evidence per clause; a receipt that assigns no
verdict FAILS. This is a PROBE: no bulk download, no dataset capture,
no timeline built.

## PROBE QUESTIONS (each answered with cited evidence)
Q1. WARD-SCOPED QUERY (ward field is ABSENT — measured: no ward key in
    list or 318 detail records; ward-scope = SPONSOR-scope +
    COMMITTEE): (a) STOP re-probing the ward filter — the on-disk
    e6e7 manifest is the answer-of-record for the endpoint/filter
    (E7-FILED filingSponsorId '1628D550-6CF3-ED11-A7C6-001DD804FC2B'
    = 130; E7-SPONSORED sponsorName 'Lawson, Bennett R.' = 367;
    E7-ZONING controllingBody 'Committee on Zoning, Landmarks and
    Building Standards' = 1035 citywide). (b) ENUMERATE the ward-44
    alderman ROSTER across 1990-2026 (multiple officeholders, four
    remaps — a single present-day filter silently truncates recall to
    one tenure, which is a gate FAIL): seed from the on-disk
    e7-persons.json ward field and the /person endpoint, roster
    recorded in the receipt; resolve each alderman's filingSponsorId
    (unresolvable = EMPTY with reason). (c) For EACH resolved
    alderman, probe the sponsor filter combined with a DATE RANGE
    (introductionDate ge/le) and record the exact query + row count;
    report whether sponsor+date+committee compose in one query or
    require post-filtering.
Q2. DEPTH (the measured floor is 2010 — e7-zoning-docket min year
    2010, pre-2010 count 0; do not re-fetch to rediscover it):
    (a) confirm the earliest dateable ELMS row via the working filter
    and record it; (b) treat the 1990-2009 leg as a FIRST-CLASS
    question with its own source ladder — probe at least ONE
    machine-readable pre-2010 route (e.g. Council-journal archive
    index, Legistar legacyRecordNumber bridge) and record its access
    shape (bulk vs page-level), volume, and whether ordinance text is
    reachable — SUB-BUDGET: ≤12 of the 40 fetch requests; (c) if no
    digital pre-2010 route exists, declare the unreachable sub-window
    EMPTY: reason and name the physical archive path. MACHINE TEST:
    structured rows (JSON/CSV/API) count as machine-readable; a PDF
    counts ONLY if its text layer parses to dated rows by script
    (record the parse row count); scanned-image-only pages are NOT
    machine-readable and are recorded as PRE-DIGITAL-GAP with the
    physical archive path, never silently narrowed. THE RECEIPT MUST
    RECONCILE its measured year coverage to the 1990-2026 objective:
    either full-span or FEASIBLE-WINDOWED with the exact covered
    window and the excluded years stated.
Q3. ORDINANCE TEXT: for a sample of 3-5 ward-44-relevant zoning
    ordinance records, is the ordinance text (the from/to zone pair —
    the upzone/downzone direction Z1 cannot carry) attached and
    retrievable? REUSE FIRST: compare each sample's attachment
    host/path against attribution/captures/e6-attachment-links.csv
    (1006 links, sha256 23244f67d19038eb30aeefaff745f77509ad781c8cf4a5db5ee74d88705dba26)
    and record MATCH/DEVIATION per sample. SAMPLE RULE (mechanical):
    the sample is selected DISK-FIRST from the on-disk reuse surface
    (e6-details/*.json + e6-attachment-links.csv — 318 records / 1006
    links already enumerated), drawn ONLY from working-filter /
    sponsor-scoped results, never from the citywide docket; it spans
    eras (earliest available + latest available + up to 3 middle),
    each selection recorded in the receipt by recordNumber with its
    attachment link; only then are the PDFs byte-fetched under the
    >5MB rule. Q3 MUST byte-fetch the samples and record whether a
    text layer exists — a scanned-image PDF requires OCR/human
    reading, a material cost the route estimate must carry (EMPTY:
    not-a-text-layer if scanned).
Q4. VOLUME: the ward-44 zoning-event count 1990-2026 = the SUM of
    exact sponsor-filtered counts per resolved roster alderman (each a
    factual attribute count of that sponsor's filings — PERMITTED; NO
    rate-projection, NO citywide aggregate, NO address-projected ward
    claim). Report the per-alderman count table; any alderman with an
    unresolved sponsorId contributes EMPTY, never a guess. The summed
    count is labeled SPONSOR-ATTRIBUTED (recall-bounded per Q1/defect
    2), never "all ward zoning events." For any non-roster estimation
    need: estimator RATE × SPAN with numerator, denominator span, and
    sample size stated; fewer than 10 dated rows supporting a rate →
    volume declared EMPTY with reason, never extrapolated.
Q5. R-B3/FRAMING: do the records carry anything requiring the name law
    (applicants, attorneys)? Note for the later capture charge.

## FETCH LAW (probe discipline)
- Hosts: ONLY the host(s) in the receipt's host ledger, each appended
  BEFORE its first fetch. REUSE-FIRST SEEDS (validate, do not
  rediscover): start from api.chicityclerkelms.chicago.gov — ELMS
  /matter + /person + /body endpoints with sponsor/committee filter
  templates per attribution/captures/e6e7-source-manifest.csv — and
  the attachment CDN host/path pattern in
  attribution/captures/e6-attachment-links.csv; record MATCH/DEVIATION
  per seed in the receipt. Hosts beyond these seeds are appended
  before their first fetch.
- BOUNDED: total fetch budget ≤ 40 requests, counted as chunk-log rows
  — one unit per HTTP request attempt (an ABORTED response and each
  RETRY each count one unit). Any single response > 5MB is aborted
  BEFORE persisting and recorded: fetches are issued only via a
  mechanism that enforces the byte cap pre-persist (e.g. curl
  --max-filesize 5242880, or a HEAD Content-Length pre-check before
  the GET); streaming bulk is a gate FAIL — this is a probe, not a
  capture. HOST LEDGER SEED: the two hosts already known at disk
  (api.chicityclerkelms.chicago.gov;
  occprodstoragev1.blob.core.usgovcloudapi.net) are entered in the
  receipt's host ledger at skeleton time, before any fetch.
- e7 REUSE (metadata only) — PINNED SURFACE: reuse is limited to the
  already-SPONSOR-SCOPED artifacts E7-FILED (130 rows, sha
  b65c7cefd6f0b06e8d03c9c926528ac0635265ba58e833084d6cecab34eecfba)
  and E7-SPONSORED (367 rows, sha
  f9eb2e513bfcf27a24919468b7fcb7f5256a6849bc3661bf7fe418214cc39018),
  and to NAMED sponsorId/sponsorName filters. Counting a NAMED
  sponsor's rows is a factual attribute count (PERMITTED); any
  group-by/aggregate over the CITYWIDE E7-ZONING docket (1035 rows) or
  the full matter index is a citywide aggregate = gate FAIL.
  ADDRESS-PROJECTING citywide rows to the ward is BARRED (principal
  directive 2026-11-27); any ward-membership claim from e7 titles is a
  gate FAIL. Server-side-filtered queries against the citywide index
  are PERMITTED — the e6e7 CLEAN capture is the method precedent; the
  bar is on citywide AGGREGATION and address-projection, not on
  filtered queries.
- chunk-log.csv at attribution/captures/z2-policy-probe/chunk-log.csv,
  one row per fetch with columns
  url,purpose,status(FETCHED|ABORTED),bytes,sha256_of_saved_sample —
  the sha is always over the SAVED response sample file on disk (the
  "response header" alternative is struck: response headers are not
  exposed on this lane); every probe conclusion cites its fetch rows.

## DELIVERABLE
captures/z2-policy-probe/z2-probe-receipt.md (skeleton first, marker
last), containing: Q1-Q5 answers with evidence, the recommended route
for the full policy-timeline capture (endpoint + filter + text route +
year coverage + estimated volume + estimated turns/cost for the full
capture + the TIMELINE ANCHOR FIELD — the charge anchors events on the
enactment action (finalActionDate/actions), NEVER silently on
introductionDate (filing); all three date fields exist in the detail
schema and the receipt declares which anchors an event and why), the
host ledger, the chunk-log sha, a BUDGET TABLE — per-question fetch
spend (Q1-Q5) with the running total against the ≤40-request fetch
budget, the pre-2010 source-ladder leg carrying its named ≤12
sub-budget, and each row labeled FETCH-REQUESTS (never turns; the
40-turn T1 meter is separate) — and `usage.costUsd`. Plus the raw
probe artifacts (saved samples under the stage dir, each sha-recorded;
saved-sample storage bounded: each sample ≤5MB by the fetch rule and
the sample set enumerated in the receipt). Append a ledger.md row
(repo root); wave-manifest rows
(attribution/analysis/wave-manifest.csv).

## ACCEPTANCE (falsifier each)
- [ ] Every Q1-Q5 answer carries a citation to its evidence of record —
      EITHER a chunk-log fetch row OR an on-disk artifact (path +
      sha256), and reuse-first answers cite the disk artifact (e6e7-
      source-manifest.csv sha
      a94264ee20f7fc7603bdd846e042ae08447f67fa19ae2bc398708272faa4e2d6
      etc.), never a manufactured fetch; each citation's chunk-log
      purpose field names the question it supports. FALSIFIER: a
      conclusion with no citation, a vacuous citation whose purpose
      does not name the question, or a redundant fetch whose subject
      the disk already answers.
- [ ] Fetch budget ≤40 chunk-log rows including ABORTED and RETRY
      units; no response >5MB persisted. FALSIFIER: budget arithmetic
      that excludes retries, a budget breach, or a bulk artifact.
- [ ] The recommended route is executable as written (endpoint, filter,
      fields named); every route step (query, paginate, fetch
      attachment, parse text, estimate volume) cites the chunk-log row
      range that probed it, AND the route prescribes no citywide
      download, no citywide corpus stage, and no title-address ward
      projection (sponsor-attributed queries only). FALSIFIER: a route
      step with no cited probe rows, a step type absent from the chunk
      log (e.g., pagination assumed but no multi-page fetch probed), or
      any route step staging citywide rows for ward projection.
- [ ] No ward-membership claim derived from citywide title text.
      FALSIFIER: any address-projected ward claim in the receipt.
- [ ] Every fetch URL's host appears in the receipt host ledger with an
      append position predating the fetch's chunk-log row. FALSIFIER:
      any fetch from an unlisted host, or any ledger entry whose
      first-fetch row precedes its listing.
- [ ] Coverage reconciliation: the recommended route's measured year
      coverage is stated against the 1990-2026 objective; any excluded
      sub-window is declared EMPTY with the alternative source named.
      FALSIFIER: a route whose stated coverage silently omits 1990-2009
      (or any sub-window) without an EMPTY declaration.
- [ ] chunk-log sha recorded and unchanged at gate. FALSIFIER: drift.
- [ ] Determinism: the receipt's measured figures reproduce on re-run;
      saved-sample shas stable. FALSIFIER: sha drift on saved samples.

## NON-GOALS
No dataset capture (the full timeline capture is a later charge built
on this receipt); no narrative; no ward-membership claims from
citywide text; R-B3 binds. INSTRUMENT BOUNDARY: this timeline is
ZONING-MAP AMENDMENTS + PLANNED-DEVELOPMENT ordinances ONLY; TIF
designations, landmark districts (L1), and capital/infrastructure
instruments are SEPARATE instrument families (TIF assets already on
disk: attribution/captures/tif-pdfs/, tif-pdfs-pins.csv) — a GO on
this probe is never read as "complete policy history."

## DEFECT LEDGER
1. Portal APIs change; the receipt records the probe DATE per route so
   staleness is measurable at the later capture's gate.
2. Sponsor-based filtering counts the SPONSOR's filings — zoning
   ordinances can be sponsored by other bodies/actors; the route
   explicitly states its recall risk (measured on the probe sample).
3. Pre-digital-era records (early 90s) may exist only on paper or
   microfilm; if unreachable digitally, the receipt declares the
   reachable window and names the physical archive path — never
   silently narrowed.
4. Legistar pagination/timeout quirks are recorded as probe facts so
   the capture charge inherits them, not rediscover them.
5. Rate limits are probe facts: any 429/timeout BACKOFF is recorded
   with the limit/retry-after headers observed and the wait honored;
   sustained throttling that would break the full capture's rate is a
   CONDITIONAL-GO condition, not a silent retry loop.
6. Session posture is recorded per route: whether it works with a bare
   GET or required cookies/tokens/headers — the capture charge inherits
   credentials posture, never rediscovery.
7. RETRIES COUNT: every retry/re-request is its own chunk-log row
   against the ≤40 budget; a timeout that succeeds on retry costs two
   rows. FALSIFIER: budget arithmetic that excludes retries.
8. ATTACHMENT TEXT-LAYER UNKNOWN (largest capture-cost risk): the e6e7
   capture fetched 0 attachment bytes; no one has confirmed the
   ordinance PDFs are text-extractable — Q3's byte-fetch settles it.
9. ATTACHMENT HOST: the attachment path is a SEPARATE Azure blob host
   (occprodstoragev1.blob.core.usgovcloudapi.net), distinct from the
   API host; its auth/rate/persistence behavior is unprobed — it is in
   the host ledger before the first byte-fetch, and the HTTP status is
   recorded.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 40.