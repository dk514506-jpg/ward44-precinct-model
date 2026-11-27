---
charge_id: CHARGE-ATTR-Z2-PROBE-POLICY-TIMELINE-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: author a probe
  charge for collecting the sufficient data for a policy timeline
  (ward-44 rezoning history 1990-2026, ward-scoped per the standing
  no-citywide directive).
addressee seat: one probe seat (bounded fetches; City of Chicago
  legislative/open-data host(s) ONLY, named in the probe receipt)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/z2-policy-probe/

## PRIMARY OBJECTIVE
Determine WHETHER and HOW a ward-44 rezoning timeline (1990-2026,
ward-scoped, no citywide projection) can be captured at evidence grade:
probe the candidate routes with bounded fetches, measure their
filterability and depth, and return a feasibility receipt with a
recommended route + a cost/volume estimate for the full capture. This
is a PROBE: no bulk download, no dataset capture, no timeline built —
the deliverable is the receipt that lets the principal decide.

## PROBE QUESTIONS (each answered with measured evidence)
Q1. WARD-SCOPED QUERY: does the City of Chicago legislation record
    (Legistar-style API or portal) support filtering by ward/sponsor
    (e.g., the ward-44 alderman as filing sponsor) AND date range AND
    committee (Zoning)? Probe the actual filter parameters; record the
    endpoint, the exact query that worked, and the row count returned.
Q2. DEPTH: how far back does the machine-readable record reach? Probe
    the earliest dateable row obtainable via the working filter. If the
    API floor is above 1990, probe whether pre-floor years exist in any
    machine-readable form (Council journal PDFs, archived legislation
    lists) and at what access cost (page-level browsing vs bulk).
Q3. ORDINANCE TEXT: for a sample of 3-5 ward-44-relevant zoning
    ordinance records found via the working filter, is the ordinance
    text (the from/to zone pair — the upzone/downzone direction Z1
    could not carry) attached and retrievable? Record the attachment
    route (the e6-attachment-links.csv on disk may already carry the
    link pattern — REUSE FIRST check).
Q4. VOLUME: estimate the ward-44 zoning-event count 1990-2026 the full
    capture would pull (from probe-sample rates; no citywide projection
    into the receipt's conclusions — a sponsor-attributed count is a
    factual attribute count, never an address-projected ward claim).
Q5. R-B3/FRAMING: do the records carry anything requiring the name law
    (applicants, attorneys)? Note for the later capture charge.

## FETCH LAW (probe discipline)
- Hosts: ONLY the City of Chicago legislative/open-data host(s) named
  in the probe receipt as they are discovered — each newly discovered
  host is appended to the receipt BEFORE its first fetch (the receipt
  is the running host ledger).
- BOUNDED: total fetch budget ≤ 40 requests; any single response > 5MB
  is aborted and recorded (streaming bulk is a gate FAIL — this is a
  probe, not a capture).
- chunk-log.csv one row per fetch (url, purpose, bytes, sha of response
  header or saved sample); every probe conclusion cites its fetch rows.
- e7 REUSE (metadata only): counting rows by filingSponsor is
  permitted as a factual attribute count; ADDRESS-PROJECTING citywide
  rows to the ward is BARRED (principal directive 2026-11-27) — any
  ward-membership claim from e7 titles is a gate FAIL.

## DELIVERABLE
captures/z2-policy-probe/z2-probe-receipt.md (skeleton first, marker
last), containing: Q1-Q5 answers with evidence, the recommended route
for the full policy-timeline capture (endpoint + filter + text route +
year coverage + estimated volume + estimated turns/cost for the full
capture), the host ledger, the chunk-log sha, and `usage.costUsd`.
Plus the raw probe artifacts (sample JSON/PDF pages saved under the
stage dir, each sha-recorded). Append a ledger.md row; wave-manifest
rows.

## ACCEPTANCE (falsifier each)
- [ ] Every Q1-Q5 answer carries fetch-row citations (or a declared
      EMPTY: reason). FALSIFIER: a conclusion without a cited fetch.
- [ ] Fetch budget ≤40; no response >5MB persisted. FALSIFIER: budget
      breach or a bulk artifact.
- [ ] The recommended route is executable as written (endpoint, filter,
      fields named); FALSIFIER: a recommendation with an unprobed step.
- [ ] No ward-membership claim derived from citywide title text.
      FALSIFIER: any address-projected ward claim.
- [ ] chunk-log sha recorded and unchanged at gate. FALSIFIER: drift.
- [ ] Determinism: the receipt's measured figures reproduce on re-run.
      FALSIFIER: sha drift on saved samples.

## NON-GOALS
No dataset capture (the full timeline capture is a later charge built
on this receipt); no narrative; no ward-membership claims from
citywide text; R-B3 binds.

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

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 40.