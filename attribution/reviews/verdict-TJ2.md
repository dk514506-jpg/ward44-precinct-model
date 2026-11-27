# VERDICT — Seat TJ2 (independent judge, Z2 probe policy-timeline)

S1 subject: `/home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z2-PROBE-POLICY-TIMELINE-v1.md`
S1 charge sha256 (verified FIRST ACTION): `90ba6ddabaaea33fb7d9bd30e88501ff2a69a08868bb2ac64bc30a2891cee45d` — MATCH, review proceeds.

## HEADER VERDICT

**SOUND-WITH-AMENDMENTS** — the probe contract is well-formed at its core (bounded fetches, reuse-first Q3, sponsor-only volume rule, a no-citywide falsifier, PINS 1-7 standing discipline) but it is NOT dispatchable as written. Ten text repairs below (TJ2-A1..A2, B1..B2, C1..C3, D1, F1..F2); no re-architecture, no new legs, no gate-script changes. Dispatch barred until all ten are applied and the charge re-pinned.

## LANE / BILLING (verbatim per brief)

cmd lane → api.commandcode.ai → GOAT plan. Not OpenRouter, not Nous, not Xiaomi.

## METERING

T1 turns≈14/40 at body completion (read-only census + sha verification + verdict authoring, batched). Session persisted. Measured `usage.costUsd` from this seat's persisted cmd session ledger (`~/.commandcode/projects/home-greenknight-ward44-model/3fa2d725-fa09-4832-9357-fd95aac7e025.jsonl`, `costUsd` records summed, no estimates): 23 records, $0.0345679 at last read before verdict close (verdict-file write adds ≤1 further record; figure re-stated exact in close).

## METHOD

Judged the CHARGE TEXT ONLY — no fetches made (local reads, sha256, census only). Verified FIRST ACTION: full 64-char sha256 `90ba6ddabaaea33fb7d9bd30e88501ff2a69a08868bb2ac64bc30a2891cee45d` MATCH, review proceeds. Measured at disk: charge is 105 lines with ZERO URL/host strings (cold-start discovery unseeded — TJ2-A2); `attribution/captures/e6-attachment-links.csv` present (1007 lines = header + 1006 links, sha256 `23244f67d19038eb30aeefaff745f77509ad781c8cf4a5db5ee74d88705dba26`); `attribution/captures/e6e7-source-manifest.csv` carries a tested ELMS host (`api.chicityclerkelms.chicago.gov`) with filter templates for filingSponsorId, sponsors/any, and controllingBody (the reuse-first seed Q1 never cites — TJ2-A2); `e7-persons.json` rows carry a `ward` field (officeholder enumeration is feasible — TJ2-A1); Z1 TIMELINE BOUND + 2026-11-27 principal bar read verbatim; T13R PINS 1-7 read in full; stage dir `captures/z2-policy-probe/` absent (seat-created, sound); repo-root `ledger.md` and `attribution/analysis/wave-manifest.csv` paths confirmed (TJ2-F2). Permitted precedent read-only: verdict-NQ + FOLD-T-panel. Blindness honored: no TA2/TE2/TJ-body file read, no subject edits. Declared absences: probe-seat model id (charge names "flash tier" only); charge names no interpreter (estate default `~/miniconda/bin/python` governs — probe is fetch-dominant, python needed only for shas).

---

# AXES

## TJ2-A. EXECUTABILITY — CONDITIONAL PASS (needs TJ2-A1, TJ2-A2)

- What resolves: Q1 names the three filter axes (ward/sponsor x date x committee) and demands the endpoint + exact working query + row count — executable against any discovered legislation API. Q3 bounds the sample (3–5 records) and names the reuse-first check. Q5 is a schema observation over the Q3 samples — no new fetches needed. The running host ledger (append-before-first-fetch) is executable bookkeeping. Chunk-log row shape (url, purpose, bytes, sha) is fully specified.
- **FAIL-1 (blocking): Q1's "ward-44 alderman as filing sponsor" admits no execution across a 36-year window (TJ2-A1).** 1990–2026 spans multiple officeholders and four remaps; a single present-day name/sponsor-id filter silently truncates recall to one tenure, and nothing tells the seat to enumerate officeholders first. The route exists at disk (`e7-persons.json` carries a `ward` field per person row — measured), but the charge never names the enumeration sub-step, so the seat improvises the identity list.
- **FAIL-2 (blocking): cold-start discovery with zero seeds (TJ2-A2).** The charge contains no URL, no host, no dataset id — yet the fold's F2 ruling (binding context) requires the probe-receipt rule to name the host AND the resolvable dataset identifier. Worse, the answer is already at disk: the e6e7 manifest carries the tested ELMS host plus working sponsor/committee filter templates, and the e6 file (1006 links) carries the attachment CDN host pattern — neither is cited, so the seat burns its 40-fetch budget rediscovering what the program already proved.

## TJ2-B. SPEC COMPLETENESS — FAIL AS WRITTEN (needs TJ2-B1, TJ2-B2)

- What is specified: the receipt's required contents (Q1–Q5 answers, recommended route, host ledger, chunk-log sha, usage.costUsd, raw artifacts sha-recorded), the chunk-log row shape, the 5MB abort rule. The deliverable skeleton-first/marker-last discipline is inherited via PINS 1-7.
- **FAIL-1 (blocking): "feasibility" has no decision values or GO/NO-GO threshold (TJ2-B1).** The charge promises "the receipt that lets the principal decide" but never defines the verdict vocabulary (GO / CONDITIONAL-GO / NO-GO) or what measured facts separate them (e.g., sponsor filter works + text route exists + year coverage reaches a stated floor). Without pinned verdict values, the seat narrates feasibility in free text and every GO/NO-GO reading is gate discretion. As the primary angle of this seat: the receipt schema is insufficient for a principal GO/NO-GO decision as written.
- **FAIL-2: Q2's "machine-readable" and Q4's "probe-sample rates" admit free-text execution (TJ2-B2).** Q2 never defines what counts as machine-readable (structured JSON/CSV/API vs OCR'd PDF text vs scanned images) or the machine test that proves it (parsed rows vs a text-layer check); Q4 never states the estimator (count-per-year rate × year span? sponsor-count extrapolation?) or the minimum sample the rate must rest on. Two seats can answer "machine-readable back to 1998" and "volume ~300 events" from the same fetches by different unstated methods.

## TJ2-C. ACCEPTANCE FALSIFIABILITY — FAIL AS WRITTEN (needs TJ2-C1, TJ2-C2, TJ2-C3)

- What is mechanical: budget ≤40 counted off chunk-log rows, 5MB persistence cap, chunk-log sha drift, saved-sample sha drift — all checkable at disk. The no-citywide claim falsifier ("any address-projected ward claim") is two-sided in intent.
- **FAIL-1: the running-host-ledger rule has no falsifier (TJ2-C1).** FETCH LAW's strongest control (append-before-first-fetch) appears nowhere in ACCEPTANCE — a seat that fetches from unlisted hosts passes every line.
- **FAIL-2: the citation falsifier is one-sided (TJ2-C2).** "A conclusion without a cited fetch" catches missing citations but not vacuous ones — any unrelated chunk-log row satisfies the letter.
- **FAIL-3: "unprobed step" is judgmental, not mechanical (TJ2-C3).** The route's verbs (query, paginate, fetch attachment, parse, estimate) have no mapping rule to fetch rows, so pagination/parse steps slip through on the gate's discretion.

## TJ2-D. RISK & DEFECT COVERAGE — PASS WITH TJ2-D1 (one material gap set)

- What is covered: portal-API staleness with per-route probe dates (measurable at the later gate — the right control); sponsor-recall risk with measured-on-sample quantification; paper-only pre-digital era with never-silently-narrowed reachable window + physical archive path; Legistar pagination/timeout inheritance. Genuinely the right four for a legislation probe.
- **GAP: three probe-specific failure classes unnamed — rate limits, session/auth dependence, retry-vs-budget accounting (TJ2-D1).** Forty rapid fetches against a municipal API is exactly the profile that draws 429s, yet backoff/limit headers are never named as probe facts; whether each route works with a bare GET (vs cookies/tokens/headers) is never recorded — the capture charge would rediscover credentials posture; and retries after timeouts (defect 4 admits timeouts exist) are uncounted against the falsified 40-budget, so the budget is gameable by retry.

## TJ2-E. COST/TOKEN DISCIPLINE — PASS, NO AMENDMENT

- Cap 40 turns against a ≤40-fetch budget is tight at the worst case (40 fetches at ≥1 turn each leaves zero write turns) but sound at the expected profile: Q1 ~4–8 fetches (seeded discovery + filter trials + pagination check), Q2 ~4–8, Q3 ~3–7 (3–5 samples + reuse check), Q4/Q5 computed off samples (0 new fetches) — realistic total ~12–20 fetches, receipt + ledger + manifest rows ~7–10 turns. Headroom exists, and the worst case is survivable by design: PIN 4 write-first skeleton + PIN 7 continuation-over-redispatch (never a full re-run). Flash tier + persisted session + measured costUsd per PINS 5–6; the full-capture turns/cost estimate is seat-derivable from probe-measured unit costs (no method amendment needed).

## TJ2-F. SCOPE DISCIPLINE — CONDITIONAL PASS (needs TJ2-F1, TJ2-F2)

- What holds: the probe-vs-capture boundary is stated three ways (no bulk download / no dataset capture / no timeline built; >5MB abort; streaming bulk = gate FAIL); e7 reuse is fenced to metadata-only sponsor counts with the barred method named; Z1's TIMELINE BOUND is honored (this charge is the ward-scoped later charge Z1 deferred to).
- **FAIL-1 (blocking): the no-citywide bar binds receipt claims but not the recommended route (TJ2-F1).** The full-capture route — the deliverable's highest-leverage content — can prescribe citywide-download-plus-title-projection as its method and pass every falsifier, since falsifier 4 tests claims, not route steps.
- **FAIL-2: the probe boundary leaks through unbounded "samples" + unnamed ledger paths (TJ2-F2).** 40 fetches × up-to-5MB of saved "sample JSON/PDF pages" with no count/byte declaration can persist a shadow capture that dwarfs any probe; and "a ledger.md row; wave-manifest rows" admits stage-local vs repo-root readings (precedent: repo-root `ledger.md`, `attribution/analysis/wave-manifest.csv`).

## TJ2 AMENDMENTS (apply as patch; dispatch barred until all ten land and the charge is re-pinned)

**TJ2-A1 (BLOCKING — Q1 officeholder enumeration; §PROBE QUESTIONS Q1).** Exact text to change: `Q1. WARD-SCOPED QUERY: does the City of Chicago legislation record
    (Legistar-style API or portal) support filtering by ward/sponsor
    (e.g., the ward-44 alderman as filing sponsor) AND date range AND
    committee (Zoning)? Probe the actual filter parameters; record the
    endpoint, the exact query that worked, and the row count returned.` Why: "the ward-44 alderman" is singular across 1990–2026 (multiple officeholders, four remaps) — a single present-day name/sponsor-id filter silently truncates recall to one tenure with no step telling the seat otherwise. Replacement: `Q1. WARD-SCOPED QUERY: does the City of Chicago legislation record (Legistar-style API or portal) support filtering by ward/sponsor AND date range AND committee (Zoning)? FIRST enumerate the ward-44 officeholders 1990–2026 (names + sponsor ids; seed from the on-disk e7-persons.json ward field and the /person endpoint, roster recorded in the receipt), THEN run the working filter per officeholder tenure; record the endpoint, the exact query per tenure, and the per-tenure row counts. A single present-day-name filter standing in for the full window is a gate FAIL (silent truncation).`

**TJ2-A2 (BLOCKING — reuse-first discovery seeds; §FETCH LAW hosts bullet + §Q3).** Exact text to change: `- Hosts: ONLY the City of Chicago legislative/open-data host(s) named
  in the probe receipt as they are discovered — each newly discovered
  host is appended to the receipt BEFORE its first fetch (the receipt
  is the running host ledger).` Why: zero URLs/hosts in the charge forces cold-start rediscovery against a 40-fetch budget, violating the fold's binding F2 ruling (receipt rule must name host + resolvable dataset id) while the tested answers sit at disk uncited. Replacement: same bullet, then append: `REUSE-FIRST SEEDS (validate, do not rediscover): start from api.chicityclerkelms.chicago.gov — ELMS /matter + /person + /body endpoints with sponsor/committee filter templates per attribution/captures/e6e7-source-manifest.csv — and the attachment CDN host/path pattern in attribution/captures/e6-attachment-links.csv (1006 links, sha256 23244f67d19038eb30aeefaff745f77509ad781c8cf4a5db5ee74d88705dba26); record MATCH/DEVIATION per seed in the receipt. Hosts beyond these seeds are appended to the receipt BEFORE their first fetch.` AND in Q3, exact text `route (the e6-attachment-links.csv on disk may already carry the
    link pattern — REUSE FIRST check).` → `route (REUSE FIRST: compare each sample's attachment host/path against attribution/captures/e6-attachment-links.csv and record MATCH/DEVIATION per sample).`

**TJ2-B1 (BLOCKING — feasibility verdict values; §DELIVERABLE).** Exact text to change: `captures/z2-policy-probe/z2-probe-receipt.md (skeleton first, marker
last), containing: Q1-Q5 answers with evidence, the recommended route
for the full policy-timeline capture (endpoint + filter + text route +
year coverage + estimated volume + estimated turns/cost for the full
capture), the host ledger, the chunk-log sha, and `usage.costUsd`.` Why: "the receipt that lets the principal decide" with no verdict vocabulary or GO/NO-GO threshold — the receipt schema is insufficient for a principal decision as written (this seat's primary angle). Replacement: same list, then append: `, plus a FEASIBILITY VERDICT line carrying exactly one of GO / CONDITIONAL-GO / NO-GO, where GO = working sponsor+committee filter with endpoint+query recorded AND ordinance text retrievable for a majority of the Q3 samples AND the machine-readable reachable window declared per the TJ2-B2 test; CONDITIONAL-GO = the filter works but the text route or the full-window coverage is partial (each gap CONDITION-stated with its cost); NO-GO = no working ward/sponsor filter or no text route (each EMPTY-declared with cited fetch rows). Any feasibility language outside these three values is a gate FAIL.`

**TJ2-B2 (Q2 machine test + Q4 estimator; §PROBE QUESTIONS Q2, Q4).** Exact text to change: `Q2. DEPTH: how far back does the machine-readable record reach? Probe
    the earliest dateable row obtainable via the working filter. If the
    API floor is above 1990, probe whether pre-floor years exist in any
    machine-readable form (Council journal PDFs, archived legislation
    lists) and at what access cost (page-level browsing vs bulk).` Why: "machine-readable" admits JSON and scanned images in the same sentence — no machine test, no comparable floor. Replacement: `Q2. DEPTH: how far back does the machine-readable record reach? MACHINE TEST: structured rows (JSON/CSV/API) count as machine-readable; a PDF counts ONLY if its text layer parses to dated rows by script (record the parse row count); scanned-image-only pages are NOT machine-readable and are recorded as PRE-DIGITAL-GAP with the physical archive path (never silently narrowed). Probe the earliest dateable row obtainable via the working filter under this test.` AND exact text `Q4. VOLUME: estimate the ward-44 zoning-event count 1990-2026 the full
    capture would pull (from probe-sample rates; no citywide projection
    into the receipt's conclusions — a sponsor-attributed count is a
    factual attribute count, never an address-projected ward claim).` → `Q4. VOLUME: estimate the ward-44 zoning-event count 1990-2026 the full capture would pull by estimator RATE × SPAN, where RATE = dated sponsor-attributed rows per year over the probe's sampled year span (numerator, denominator span, and sample size all stated); fewer than 10 dated rows supporting the rate → volume declared EMPTY with reason, never extrapolated. No citywide projection into the receipt's conclusions — a sponsor-attributed count is a factual attribute count, never an address-projected ward claim.`

**TJ2-C1 (§ACCEPTANCE append — host-ledger falsifier).** Exact text to change: `- [ ] chunk-log sha recorded and unchanged at gate. FALSIFIER: drift.` Why: FETCH LAW's append-before-first-fetch control has no acceptance leg — unlisted-host fetches pass every line. Replacement: same line, then append: `- [ ] Every fetch URL's host appears in the receipt host ledger with an append position predating the fetch's chunk-log row. FALSIFIER: any fetch from an unlisted host, or any ledger entry whose first-fetch row precedes its listing.`

**TJ2-C2 (two-sided citation falsifier; §ACCEPTANCE).** Exact text to change: `- [ ] Every Q1-Q5 answer carries fetch-row citations (or a declared
      EMPTY: reason). FALSIFIER: a conclusion without a cited fetch.` Why: one-sided — any unrelated chunk-log row satisfies the letter. Replacement: `- [ ] Every Q1-Q5 answer carries ≥1 fetch-row citation whose chunk-log purpose field names the question answered (or a declared EMPTY: reason). FALSIFIER: a conclusion with no citation, or with a citation whose purpose field does not name the question it supports.`

**TJ2-C3 (mechanical route falsifier; §ACCEPTANCE).** Exact text to change: `- [ ] The recommended route is executable as written (endpoint, filter,
      fields named); FALSIFIER: a recommendation with an unprobed step.` Why: "unprobed step" is gate discretion — route verbs have no mapping rule to fetch rows. Replacement: `- [ ] The recommended route is executable as written (endpoint, filter, fields named); every route step (query, paginate, fetch attachment, parse text, estimate volume) cites the chunk-log row range that probed it. FALSIFIER: a route step with no cited probe rows, or a step type absent from the chunk log (e.g., pagination assumed but no multi-page fetch probed).`

**TJ2-D1 (§DEFECT LEDGER appends 5–7).** Exact text to change: `4. Legistar pagination/timeout quirks are recorded as probe facts so
   the capture charge inherits them, not rediscover them.` Why: 40 rapid municipal-API fetches is the exact 429 profile, yet rate limits, session/auth posture, and retry-vs-budget accounting are unnamed — the budget is gameable by retry and the capture charge rediscovers credentials posture. Replacement: same item 4, then append: `5. Rate limits are probe facts: any 429/timeout BACKOFF is recorded with the limit/retry-after headers observed and the wait honored; sustained throttling that would break the full capture's rate is a CONDITIONAL-GO condition, not a silent retry loop. 6. Session posture is recorded per route: whether it works with a bare GET or required cookies/tokens/headers — the capture charge inherits credentials posture, never rediscovery. 7. RETRIES COUNT: every retry/re-request is its own chunk-log row against the ≤40 budget; a timeout that succeeds on retry costs two rows. FALSIFIER: budget arithmetic that excludes retries.`

**TJ2-F1 (BLOCKING — bar binds the route, not just claims; §ACCEPTANCE).** Exact text to change: `- [ ] No ward-membership claim derived from citywide title text.
      FALSIFIER: any address-projected ward claim.` Why: the receipt's highest-leverage content — the recommended full-capture route — can prescribe citywide-download-plus-title-projection and pass every falsifier, since this line tests claims only. Replacement: `- [ ] No ward-membership claim derived from citywide title text, AND the recommended route prescribes no citywide download, no citywide corpus stage, and no title-address ward projection (sponsor-attributed queries only). FALSIFIER: any address-projected ward claim in the receipt, or any route step that stages citywide rows for ward projection.`

**TJ2-F2 (sample-mass cap + ledger paths; §DELIVERABLE).** Exact text to change: `Plus the raw probe artifacts (sample JSON/PDF pages saved under the
stage dir, each sha-recorded). Append a ledger.md row; wave-manifest
rows.` Why: 40 fetches × up-to-5MB of unbounded "samples" can persist a shadow capture dwarfing any probe; "a ledger.md row; wave-manifest rows" admits stage-local vs repo-root readings. Replacement: `Plus the raw probe artifacts (≤15 saved sample files, combined ≤15MB, each sha-recorded under the stage dir). Append a row to repo-root ledger.md and row(s) to attribution/analysis/wave-manifest.csv (stage-local ledger copies, if any, are scratch — the repo-root rows are the record).`

## WHAT IS SOUND

- Q1's three-axis framing (sponsor x date x committee) plus endpoint+exact-query+row-count recording demand — executable once seeded.
- Q3's reuse-first direction toward the 1006-link e6 file, with the from/to zone-pair purpose stated (the gap Z1 could not carry).
- Q5's name-law observation scoped to the Q3 samples (R-B3 facts-only binding carried; no identity/intent language invited).
- The no-citywide claim falsifier, the sponsor-attributed-count rule, and the three-way probe-vs-capture boundary (no bulk / abort >5MB / streaming bulk = FAIL).
- PINS 1-7 standing discipline (persisted session, measured costUsd, write-first, continuation-over-redispatch) — correctly inherited, not restated.
- Metering parity: "Cap 40" matches the ≤40-fetch budget by construction.

## COST / METERING

Session ledger `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/3fa2d725-fa09-4832-9357-fd95aac7e025.jsonl`: measured usage.costUsd records summed at verdict-writing time (read-only local passes, batched shells, no fetches). Model meta/muse-spark on the cmd lane throughout. Measured judge cost: 23 costUsd records, $0.0345679 at last pre-close read (measured, never estimated; verdict-file write adds ≤1 record).

JUDGE-COMPLETE
