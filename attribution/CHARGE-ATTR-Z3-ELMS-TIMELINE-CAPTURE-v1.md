---
charge_id: CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: "capture as much of
  Tunney's data as well as Bennett Lawson's given their history... author
  the policy timeline capture ELMS leg", with forced token efficiencies
  and cost savings that do not harm performance or output quality.
addressee seat: one capture seat (api.chicityclerkelms.chicago.gov ONLY;
  no other host without a dated in-close amendment)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/

## PRIMARY OBJECTIVE
Capture the ELMS leg of the ward-44 zoning policy timeline: EVERY
ELMS-hosted zoning-related matter filed/sponsored by the resolved
officeholder roster — Tunney, Thomas M. (personId/sponsorId
F4014176-F888-EC11-8D20-001DD804FD38, tenure 2003-2023) and Lawson,
Bennett R. (personId/sponsorId 1628D550-6CF3-ED11-A7C6-001DD804FC2B,
tenure 2023-) — via the sponsor+date primary filter per the Z2P
CRITICAL ROUTE FACT (committee/body is a post-filter attribute, never a
recall filter: ELMS moves controllingBody to 'City Council' on final
action, so committee-only scoping loses enacted items). Output: a
deduplicated matters index + net-new detail JSONs, reconciled
bidirectionally against the disk surfaces.

## EFFICIENCY LAW (binding; the seat's token/fetch economy is a gate axis)
1. DIFF-AGAINST-DISK: e6-details already holds 318 record JSONs. The
   capture fetches details ONLY for recordNumbers absent from disk
   (measured diff is a deliverable, computed BEFORE any detail fetch).
   A re-fetch of an on-disk record is a gate FAIL.
2. LIST-CARRY FIELDS: the ELMS list endpoint already carries
   recordNumber/status/filingSponsor(intro)Date/shortTitle — the index
   is built from LIST responses; a detail fetch is justified ONLY where
   a needed field is absent from the list row (finalActionDate/actions
   are detail-side; batch those fetches and only for records entering
   the index without them).
3. PAGE ECONOMY: largest workable $limit pages; $select only the
   columns the index needs; every page is one chunk-log row. Target
   budget: the whole capture ≤ 60 fetch requests (list pages + net-new
   details), measured against the Z2P-measured per-sponsor counts
   (Lawson filed 130; Tunney ELMS-window count measured by the seat's
   own first list page meta.count — the budget is computed from that
   number at probe-of-record time and stated in the close).
4. NO ATTACHMENT BYTES this leg (text-layer/OCR is the separately
   gated journal/PDF leg); NO full-text mining; NO citywide queries
   without a sponsor filter (the principal bar binds the route).
5. Seat-side token discipline: batched shells, one read per file,
   write-first skeleton, sections appended, no re-reads of unchanged
   files, no prose in the close beyond the required sections.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/captures/e6e7-source-manifest.csv
   sha256 a94264ee20f7fc7603bdd846e042ae08447f67fa19ae2bc398708272faa4e2d6
   (the endpoint + filter templates of record)
2. attribution/captures/e7-persons.json
   sha256 f351b75f04780f5b4114f8d859d2f4c00ce9d57973c9c8da602af1a2c5316ba4
   (the roster seed: ward field, personIds; VERIFY the two pinned
   personIds against it before any fetch)
3. attribution/captures/e7-matters-filed.csv
   sha256 b65c7cefd6f0b06e8d03c9c926528ac0635265ba58e833084d6cecab34eecfba
   (Lawson-era filed records; the disk overlap surface)
4. attribution/captures/e6-details/ (318 record JSONs; the detail
   diff base; dir sha recorded as file count + aggregate sha in the
   close)
5. attribution/captures/z2-policy-probe/z2-probe-receipt.md
   (sha256 re-measured at gate; the route of record incl. the
   CRITICAL ROUTE FACT and the resolved roster)

## ANALYSIS (pre-registration)
Under captures/z3-elms-timeline-v1/:
1. z3-diff-census.md (FIRST deliverable, computed before detail
   fetches): sponsor-filtered list page meta.counts per alderman; the
   recordNumber set vs e6-details' 318 — net-new count; the fetch
   budget derived from it; any record in BOTH sponsors' sets
   (co-sponsored) counted once with both sponsors carried.
2. z3-matters-index.csv: one row per captured matter — recordNumber,
   personId/sponsorId, sponsor name, title (as published),
   introductionDate, finalActionDate (detail-side where the list lacks
   it), status, subStatus, fileYear, source ∈ {DISK-REUSE, ELMS-LIST,
   ELMS-DETAIL}, and the TIMELINE ANCHOR per the fold ruling: events
   anchor on finalActionDate/actions where present; introductionDate
   carried alongside, never substituted. ZONING-RELEVANCE filter: the
   sponsor-filtered set is captured AS PUBLISHED (all the sponsor's
   matters); a ZONING-RELATED boolean is derived only from title text
   patterns declared in the close (contains 'Zoning Reclassification'
   / 'Planned Development' / map-number form) and the unclassified
   count is reported — the sponsor's full record is captured, zoning
   classification is downstream analysis, never a fetch filter.
3. z3-details/: net-new detail JSONs only (disk-reused records
   referenced by recordNumber, never re-fetched).
4. z3-reconciliation.csv: bidirectional census — index rows vs list
   meta.counts per alderman; disk-overlap count; net-new count;
   co-sponsored count. FALSIFIER: any count gap.
5. close-Z3-elms-timeline.md (skeleton first, marker last): route,
   censuses, budget table (planned vs actual fetches), chunk-log sha,
   `usage.costUsd`.

## FETCH LAW
- Host: api.chicityclerkelms.chicago.gov ONLY (entered in the host
  ledger at skeleton time). Any other host = gate FAIL (no attachment
  bytes, no journal, no wikipedia — the roster is already resolved and
  frozen above).
- chunk-log.csv one row per fetch (url,purpose,status,bytes,sha of
  saved sample or page-count note); every index row traces to its
  source chunk-log row or DISK-REUSE citation.
- Bounded retries (2) then declared FAIL-OPEN per page; retries count
  as chunk-log rows against the ≤60 budget.

## ACCEPTANCE (falsifier each)
- [ ] Diff census precedes detail fetches and is byte-stable;
      FALSIFIER: a detail fetch for a recordNumber already on disk.
- [ ] Bidirectional reconciliation: per-alderman index counts == list
      meta.counts; every index row sourced (DISK-REUSE cited by
      recordNumber, live rows by chunk-log row). FALSIFIER: any count
      gap or an unsourced row.
- [ ] Roster completeness: every index row's sponsorId ∈ the two
      pinned personIds (co-sponsorships carry both). FALSIFIER: any
      row attributed to another sponsor id (that is a filter leak and
      a gate FAIL).
- [ ] Timeline anchor: finalActionDate/actions populated where the
      source carries them; introductionDate carried alongside, never
      substituted. FALSIFIER: an anchor column silently defaulting to
      introductionDate.
- [ ] Determinism: derived CSVs re-built to byte-identical sha.
      FALSIFIER: sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; single-host
      discipline. FALSIFIER: drift or foreign host.
- [ ] Budget ≤60 fetch rows with the planned-vs-actual table in the
      close. FALSIFIER: budget breach.

## NON-GOALS
No attachment/PDF bytes (journal leg is a separate charge); no
upzone/downzone direction mining; no narrative; no ward-membership
claims from citywide text; R-B3 binds (sponsor/person names are
RECURRING-NAME facts); no citywide aggregation.

## DEFECT LEDGER
1. Sponsor-filter recall: matters co-sponsored or transferred between
   offices may attribute differently in ELMS; the co-sponsored census
   is the measured recall check, carried not corrected.
2. Tunney's ELMS window may start later than his 2003 tenure start
   (Z2P measured 2011-2022 introductionDates in ELMS): the reachable
   window per sponsor is declared in the diff census — pre-ELMS Tunney
   years join Hansen in the journal leg's named OPEN, never silently
   narrowed.
3. ELMS pagination/ordering may not be date-stable; every page records
   its query verbatim in chunk-log so re-pagination is reproducible.
4. Title-based ZONING-RELATED classification is a declared-pattern
   proxy (the same class caveat Z1 carries); the unclassified count is
   reported.
5. ELMS list vs detail field drift (list row lacking
   finalActionDate): the detail-fetch justification rule (EFFICIENCY 2)
   governs; the count of list-rows needing detail fetches is a close
   figure.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Session persisted; costUsd measured. Tiering: flash tier.
Cap 150.