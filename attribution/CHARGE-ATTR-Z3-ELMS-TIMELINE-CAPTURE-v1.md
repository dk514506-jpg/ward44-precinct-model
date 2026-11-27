---
charge_id: CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1 (amended per FOLD-Z3-panel)
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction; amendments per team
  panel fold (TA3/TE3/TJ3).
addressee seat: one capture seat (api.chicityclerkelms.chicago.gov ONLY;
  no other host without a dated in-close amendment)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/

## PRIMARY OBJECTIVE
Capture the ELMS leg of the ward-44 zoning policy timeline: EVERY
ELMS-hosted zoning-related matter filed/sponsored by the resolved
officeholder roster — Tunney, Thomas M. (personId
F4014176-F888-EC11-8D20-001DD804FD38, tenure through 2023-05-15) and
Lawson, Bennett R. (personId 1628D550-6CF3-ED11-A7C6-001DD804FC2B,
tenure from 2023-05-23 full-surface minimum; 2023-05-24 is the
zoning-scoped minimum) — via the sponsor+date primary filter per the
Z2P CRITICAL ROUTE FACT (committee/body is a post-filter attribute,
never a recall filter: ELMS moves controllingBody to 'City Council' on
final action, so committee-only scoping loses enacted items).
FILTER OF RECORD (exact, pinned): primary =
sponsors/any(s: s/sponsorName eq '{SPONSOR-NAME}') and
introductionDate ge {TENURE-START}T00:00:00Z and introductionDate le
{TENURE-END}T23:59:59Z; {SPONSOR-NAME} = 'Tunney, Thomas' and
'Lawson, Bennett R.' EXACTLY as the ELMS list surface spells them (NOT
the e7-persons displayName 'Tunney, Thomas ' which carries a trailing
space and returns 0 rows; startswith/contains are measured-rejected
HTTP 400 — eq is exact). The capture ALSO runs the filing-sponsor
variant (filingSponsorId eq '{ID}') as the measured recall delta;
both counts are reported in the diff census and the index carries a
column FILTER ∈ {SPONSOR-MEMBERSHIP, FILING-SPONSOR} naming which
route returned the row. No controllingBody filter (body mutation
fact). Output: a deduplicated matters index + net-new detail JSONs,
reconciled bidirectionally against the disk surfaces.

## EFFICIENCY LAW (binding; the seat's token/fetch economy is a gate axis)
1. DIFF-AGAINST-DISK: the capture fetches a detail ONLY for a
   recordNumber absent from the e6-details/ disk base (318 JSONs, all
   matterCategory 'AGREEMENTS | Redevelopment'). MEASURED PREMISE
   (declared, so the seat does not mis-read the result): the 318-record
   base has ZERO overlap with either sponsor's universe (0 against
   E7-FILED, E7-SPONSORED, E7-ZONING; 0 rows filing-sponsored by, or in
   sponsors[] of, either pinned personId) — this base is a
   redevelopment-agreement corpus, not a ward-44 aldermanic zoning
   corpus. The expected diff is therefore NET-NEW = 100% of the
   sponsor universe, and the savings from diff-against-disk on THIS leg
   are 0 fetches; that is a correct, expected result, NOT a defect.
   The diff census reports: per-sponsor meta.count, the disk-overlap
   count (expected 0), and net-new = count − overlap. The rule still
   binds absolutely: a re-fetch of any recordNumber already in
   e6-details/ is a gate FAIL.
2. LIST-CARRY FIELDS: the ELMS list row carries (measured, 49-row
   sample, 35-key schema) recordNumber, status, subStatus,
   filingSponsor, filingSponsorId, introductionDate, finalActionDate,
   title, shortTitle, matterCategory, controllingBody, fileYear, type,
   legacyRecordNumber, filingOffice — these are ALL index fields and
   require NO detail fetch. The list row does NOT carry sponsors[]
   (null 49/49), actions[] (null 49/49), attachments[], relations[],
   timeline[]. Therefore: a detail fetch is justified ONLY for (a) the
   actions[] chain when the index requires per-action history, or (b)
   co-sponsor membership when the index requires sponsors[] — and only
   for records where that field is needed. The primary anchor
   finalActionDate requires NO detail fetch (it is list-side; measured
   populated 270/367 on the Lawson sponsor-membership surface; NULL on
   98/367 rows INCLUDING 11 rows with status '90-Final' — the
   detail-trigger is keyed on FA-NULL, never status; the lawful form
   for an FA-null index row is EMPTY:FA-NULL-LIST-SIDE, never a guess).
   $select PIN (list pages): recordNumber,fileYear,status,subStatus,
   filingSponsor,filingSponsorId,introductionDate,finalActionDate,
   shortTitle,title,matterCategory,controllingBody,type,
   legacyRecordNumber,filingOffice.
3. PAGE ECONOMY: largest workable pages at the ELMS-measured paging
   parameters top=/skip= (the manifest-of-record templates and all
   probed queries use top=, never $limit — do not substitute an
   unprobed parameter name); top=500 is the disk-proven page size
   (E7-ZONING precedent 500/500/35). Target budget: the whole capture
   ≤ 60 fetch requests (list pages + net-new details). The 60 is
   FIXED, not derived: the seat states planned-vs-actual against 60 in
   the close and any total > 60 is a gate FAIL (no post-hoc
   re-derivation of the cap is permitted). Pre-registered
   decomposition, computed from frozen inputs BEFORE any fetch: list
   pages = ceil(meta.count_Lawson/500) + ceil(meta.count_Tunney/500)
   where meta.count is read from each sponsor's first list page
   (Lawson disk anchor: E7-SPONSORED 367 sponsor-membership /
   E7-FILED 130 filing-sponsor; Tunney: no disk sponsors/any artifact —
   its count is read from the first list page and stated); details =
   the FA-NULL count per sponsor (Lawson measured 98/367, including 11
   status-enacted rows; Tunney measured from its own list pages). If
   the planned decomposition exceeds 60, STOP and declare the leg
   SPLIT (report the budget arithmetic and the narrowed scope) rather
   than silently deriving a larger cap. Budget counts fetch REQUESTS
   (retries count), never turns.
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
   personIds against it before any fetch). NAME-STRING PIN (use for
   every sponsors/any query, NOT the persons displayName):
   sponsorName eq 'Tunney, Thomas' and sponsorName eq 'Lawson, Bennett
   R.' — the e7-persons displayName for Tunney is 'Tunney, Thomas '
   (trailing space, measured) and would return 0 rows; the ELMS list
   surface spells it 'Tunney, Thomas'. The diff census reports the
   first-page meta.count per sponsor as the trailing-space check (a
   0-count Tunney leg = name-string defect, not an empty corpus).
3. attribution/captures/e7-matters-filed.csv
   sha256 b65c7cefd6f0b06e8d03c9c926528ac0635265ba58e833084d6cecab34eecfba
   (Lawson-era filed records; the disk overlap surface)
4. attribution/captures/e6-details/ (318 record JSONs; the detail diff
   base). CONTAINER INVARIANT (verifiable, use these): file count =
   318; the per-file sha map at
   attribution/captures/.e6e7-census.json → per_file (318 entries; all
   318 re-hash MATCH at panel review) — the seat re-verifies file count
   and the per_file map, and records BOTH in the close. The aggregate
   "dir sha" 2d1005d811bdeaec5401418369dcdad3850dc06ddaf82b129b848d307e3464b8
   is a transcribed ledger value whose recipe is not reproducible from
   the close text; it may be cited for continuity but is NOT the
   seat's verification target.
5. attribution/captures/z2-policy-probe/z2-probe-receipt.md
   (sha256 re-measured at gate; the route of record incl. the
   CRITICAL ROUTE FACT and the resolved roster)

## ANALYSIS (pre-registration)
Under captures/z3-elms-timeline-v1/:
1. z3-diff-census.md (FIRST deliverable, computed before detail
   fetches): sponsor-filtered list page meta.counts per alderman (both
   filter routes); the recordNumber set vs e6-details' 318 — net-new
   count (expected 100%, per EFFICIENCY 1's declared premise); the
   FA-NULL count per sponsor (the detail-trigger population; Lawson
   measured 98/367); the fetch budget derived from it; co-sponsored
   matters = recordNumbers present in BOTH sponsors' SPONSOR-
   MEMBERSHIP result sets (mechanical definition; both roster ids
   carried from filter provenance — no sponsors[] fetch, measured
   empty 367/367; co-sponsorship BETWEEN the two pinned officeholders
   is structurally ~0 given disjoint tenures — reported as structural
   0 with that reason, never as a silent measurement).
2. z3-matters-index.csv: one row per captured matter — recordNumber,
   legacyRecordNumber, MATTER-KEY (the dedup key: legacyRecordNumber
   when non-empty else recordNumber — collapses ELMS re-filings),
   personId/sponsorId (carried verbatim — the zero-GUID
   00000000-0000-0000-0000-000000000000 rows are flagged
   NULL-FILING-ID, never substituted with a name-derived id), sponsor
   name, title (as published), introductionDate, finalActionDate
   (list-side where present; detail-side only when a detail was
   fetched), status, subStatus, fileYear, source ∈ {DISK-REUSE,
   ELMS-LIST, ELMS-DETAIL}, FILTER ∈ {SPONSOR-MEMBERSHIP,
   FILING-SPONSOR}, filingOffice (verbatim attribute — NOT parsed as
   an integer), and the TIMELINE ANCHOR: events anchor on
   finalActionDate/actions where present; introductionDate carried
   alongside, never substituted; FA-null rows carry
   EMPTY:FA-NULL-LIST-SIDE. When two rows share a MATTER-KEY the later
   recordNumber is the SURVIVOR and the superseded row is carried as
   REFIL-OF <survivor> (both rows kept, one marked) — the matter count
   uses MATTER-KEY, the row count reports both.
3. z3-details/: detail JSONs ONLY for the field-justified set
   (EFFICIENCY 2 — the FA-NULL population), enumerated in the diff
   census; disk-absent members whose list row carries every needed
   field are ELMS-LIST-sourced index rows with no z3-details/ file.
   An EMPTY z3-details/ (trigger count 0) is a LAWFUL outcome when so
   declared with its count — never read as an unexecuted step.
4. z3-reconciliation.csv: bidirectional census — index rows vs list
   meta.counts per alderman per filter route; the filingSponsorId
   distribution census (pinned-personId count vs foreign count vs
   zero-GUID count — the 7-row zero-GUID class exactly reconciles the
   137-vs-130 name/id divergence; a name-vs-id reconciliation delta is
   carried as measured, never reported as a count gap); disk-overlap
   count (expected 0); net-new count. FALSIFIER: any count gap.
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
  source chunk-log row or DISK-REUSE citation (DISK-REUSE sources from
  the e6-details JSON by recordNumber — the e7 CSVs lack the index
  schema and cannot source DISK-REUSE).
- Bounded retries (2) then declared FAIL-OPEN per page: the failed
  page's chunk-log row is marked FAIL-OPEN with EMPTY:
  fetch-failed-page (never backfilled); its expected row contribution
  is derived from meta.count minus successfully fetched rows and
  carried as a DECLARED gap in the reconciliation census. Retries
  count as chunk-log rows against the ≤60 budget.

## ACCEPTANCE (falsifier each)
- [ ] Diff census precedes detail fetches and is byte-stable UNDER
      FIXED INPUTS: re-running the census on unchanged inputs yields
      byte-identical output. Live count drift is handled separately:
      the census records the exact meta.count and the fetch timestamp;
      the close re-reads meta.count per sponsor and reports any delta
      as a DRIFT NOTE (reported, not a gate FAIL — the index
      reconciles to the census-time counts it fetched against, both
      stated). FALSIFIER: a detail fetch for a recordNumber already on
      disk, or a census re-run on unchanged inputs that differs.
- [ ] Bidirectional reconciliation: per-alderman index counts == list
      meta.counts per filter route; every index row sourced (DISK-REUSE
      cited by recordNumber, live rows by chunk-log row); declared
      FAIL-OPEN gaps carried, cited to their chunk-log rows. FALSIFIER:
      any UNDECLARED count gap or an unsourced row.
- [ ] Roster completeness: every index row cites the sponsor-filter
      chunk-log row that returned it (server-side membership
      evidence); the filingSponsorId distribution (pinned-personId
      count vs foreign count vs zero-GUID count) is a reported census
      figure, and cross-roster co-sponsored rows carry both pinned
      sponsors; filingSponsorId is carried verbatim (zero-GUID
      flagged, never coerced). FALSIFIER: any index row whose cited
      source chunk-log row's filter names NEITHER pinned sponsor (a
      true filter leak = gate FAIL), any co-sponsored row carrying
      fewer sponsors than measured, or any coerced zero-GUID.
- [ ] Timeline anchor: finalActionDate/actions populated where the
      source carries them; FA-null rows carry EMPTY:FA-NULL-LIST-SIDE;
      introductionDate carried alongside, never substituted.
      FALSIFIER: an anchor column silently defaulting to
      introductionDate, or a silent guess where the lawful EMPTY form
      applies.
- [ ] Determinism: derived CSVs re-built to byte-identical sha.
      FALSIFIER: sha drift.
- [ ] chunk-log sha recorded and unchanged at gate; single-host
      discipline. FALSIFIER: drift or foreign host.
- [ ] Budget: ≤60 fetch rows is the target; the BINDING figure is the
      probe-of-record computed need (planned-vs-actual table in the
      close, decomposed as list-pages + FA-NULL detail-trigger
      population per sponsor). FALSIFIER: any UNDECLARED budget
      breach, or any required field dropped to stay under budget; a
      computed need exceeding 60 is declared in the census and the
      close (Z2P sub-budget-breach convention: breach declared and
      carried, never hidden, never silently narrowed).

## NON-GOALS
No attachment/PDF bytes (journal leg is a separate charge); no
upzone/downzone direction mining; no narrative; no ward-membership
claims from citywide text; R-B3 binds (sponsor/person names are
RECURRING-NAME facts); no citywide aggregation. filingOffice is a
post-filter ATTRIBUTE only — a free-text filing-office string (ward
codes for aldermen, but 'Mayor' ×68, 'Traffic' ×20, 'Clerk' ×1 and
other wards' codes on third-party-filed matters), NEVER a recall
filter; no ward filter is applied to any query.

## DEFECT LEDGER
1. Sponsor-filter recall: the MEASURED recall check is the FILTER
   DELTA: sponsor-membership (sponsors/any) vs filing-sponsor
   (filingSponsorId eq) — measured 367 vs 130 for Lawson (delta 237).
   Both counts reported in the diff census, carried not corrected; the
   index's FILTER column names the route. Co-sponsorship BETWEEN the
   two pinned officeholders is structurally zero (disjoint tenures:
   Tunney through 2023-05-15, Lawson from 2023-05-23) and structurally
   unobservable from list rows (sponsors[] null 49/49); the
   co-sponsored count is reported as a structural 0 with that reason.
2. Tunney's ELMS window may start later than his 2003 tenure start
   (Z2P measured 2011-2022 introductionDates in ELMS): the reachable
   window per sponsor is declared in the diff census — pre-ELMS Tunney
   years join Hansen in the journal leg's named OPEN, never silently
   narrowed.
3. ELMS pagination/ordering may not be date-stable; every page records
   its query verbatim in chunk-log so re-pagination is reproducible.
4. Title-based ZONING-RELATED classification uses the declared
   precedence (matterCategory structured first — '| Title 17' on
   exactly 2/367 — then the Title-17/Chapter-17-/Section-17 title
   limb; else FALSE and counted UNCLASSIFIED); the structured-flag
   count and the title-only count are reported separately so their
   delta is visible. The unclassified count is reported.
5. ELMS list vs detail field drift: the FA-NULL detail-trigger rule
   (EFFICIENCY 2) governs; the FA-NULL count per sponsor is a close
   figure.
6. Null/malformed identity (measured): filingSponsorId =
   00000000-0000-0000-0000-000000000000 occurs on 7 real Lawson
   sponsor-membership filings (O2023-2071…O2023-2076, R2023-773;
   O2023-2075/2076 also in E7-ZONING; all 7 ABSENT from E7-FILED) —
   exactly reconciling the 137-vs-130 name/id divergence. A
   filing-sponsor-only route silently drops the null-GUID rows and a
   recordNumber-keyed dedup mishandles malformed ones. Rule:
   sponsor-membership is the primary filter, null-GUID rows are
   carried with FILTER=SPONSOR-MEMBERSHIP and a NULL-FILING-ID flag,
   and any malformed recordNumber encountered is carried verbatim with
   a MALFORMED flag, never dropped or coerced.
7. Re-filed matters and the fileYear trap: ELMS re-files a matter
   under a new recordNumber with legacyRecordNumber pointing back
   (measured 2/8 in the Tunney probe = 25%: O2023-0004776←O2022-2138,
   O2023-0002569←O2021-1003). Dedup is on MATTER-KEY, never
   recordNumber alone; both rows are kept, the superseded one marked
   REFIL-OF. fileYear is the ELMS INGESTION year, NOT the event date
   (measured O2023-0004776: fileYear 2023, introductionDate
   2022-07-20) — windowing is ALWAYS on introductionDate, never
   fileYear, and no fileYear filter is applied to any sponsor query.
8. filingOffice ward-code trap: the list row's filingOffice ('44' for
   both aldermen) is a free-text filing-office string, NOT a ward-code
   column (measured values include 'Mayor' ×68, 'Traffic' ×20, 'Clerk'
   ×1, and ward codes 01-50 on third-party-filed matters incl.
   43/27/49/47); using it as any kind of filter truncates recall.
   Carried as an attribute column verbatim, never parsed as an
   integer, never a filter.
9. Enacted-status-with-null-anchor and status/FA drift in both
   directions are real (measured on the Lawson surface: 11 '90-Final'
   rows with null finalActionDate; 1 R2023-773 at '5-Council
   Consideration' WITH a populated finalActionDate) — any seat
   sanity-checking "FA populated ⟺ status 90-Final" would flag a
   false defect; the counts are carried so the gate knows they are
   real.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1
(attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md, sha256
ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74 — the
seat verifies this sha at gate; on mismatch STOP and report, do not
substitute). Session persisted; costUsd measured. Tiering: flash tier.
Cap 150.