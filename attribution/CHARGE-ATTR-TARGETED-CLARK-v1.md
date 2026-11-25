---
charge_id: CHARGE-ATTR-TARGETED-CLARK-v1
subject: Targeted beneficial-ownership probe — CLARK APTS LLC / CLARK
  APARTMENTS LLC (3839/3841 N Clark St, PINs 14-20-104-006/007)
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal), chat 2026-11-25 "who owns clark apts llc" +
  "proceed with staging"
addressee: one targeted probe seat, session-capable (cmd -p --yolo
  --tools-all, GOAT lane)
status: STAGED — dispatch awaits the principal's explicit order naming this
  launch.
stage: /home/greenknight/ward44-model/attribution/analysis/targeted-clark/
model: moonshotai/kimi-k2.7-code (session/cookie-jar work; NOT the
  deepseek flash tier — fragile-browser-session lanes separate from
  API-pattern seats per the access-mode split)
cap: 40 turns (principal-ordered 2026-11-25; was 25 post-AMENDMENT-1)
scope: ATTR-TARGETED-CLARK
discovery_basis: scout manifests B (E8 CRS recipe, sha
  03e5f847..., full sha in close-scout-B.md) and C (E9(b) OpenCorporates,
  sha 2d4a3571a8a6f570e7bed2529f1727b5d5fe566a15da5b107e0c705b8f16cd1d) —
  CITE, do not re-probe the recipes.
AMENDMENT RECORD (superseding version; prior shas retained as provenance):
- v1 original sha 5eb8d68677f042de8a8c9840b5e2fc90dfeb34d945097253b469af1f26e5ff2e.
- AMENDMENT-1 (2026-11-25, principal-approved): Lane 3 added (official-record
  + permit-contact channel) after orchestrator discovery — ZBA minutes name
  Clark Apartments, LLC as applicant on 463-19-Z (3839 N Clark, 5-story
  9-unit) AND 239-21-S / 240-21-Z (3833 N Clark — a THIRD parcel not in the
  two-pin picture); Chicago permit 100959101 shows OWNER-typed contacts on
  the LLC's parcels; Chicago YIMBY covered the 2024 renovation. Lane 2
  (OpenCorporates) status pre-set: principal has NO api token — the lane is
  EXPECTED to close OPENCORP-NO-KEY; do not spend turns searching for one.

## PRIMARY OBJECTIVE
Resolve, from free public records only, who stands behind CLARK APTS LLC /
CLARK APARTMENTS LLC (owner of 3839-3841 N Clark St since the 2016-06-01
$675,000 warranty deed, doc 1616219145). Facts only: names, dates, document
numbers, trust numbers, addresses. One wrong attribution is fatal — every
name ships with its verbatim source line.

## FROZEN CONTEXT (author-measured at disk 2026-11-25; cite, don't re-derive)
- Parcels: 1420104006 / 1420104007 (pin10), full forms 14201040060000 /
  14201040070000. ADDRESS MAPPING (author-corrected per judge F5; slice-b
  measured): pin 1420104007 = 3839 N CLARK ST; pin 1420104006 = 3841 N
  CLARK ST. (A 2021 prop-address flip on 006 is visible in the roll;
  record whatever the documents say, never assume.)
- Sale: 2016-06-01, $675,000, doc_no 1616219145, deed_type Warranty,
  seller CONSUELO O. BALAIS (slice-a-parcel-sales.csv, both PIN rows,
  buyer_name BLANK in that capture).
- PTAX-203: doc 1616219145D, recorded 2016-06-10, seller CONSUELO O. BALAIS,
  buyer CLARK APARTMENTS LLC, consideration 675000.0
  (slice-c-ptax203.csv). Declaration id 20160501606633; the
  supplement-additional-buyers.csv row for it carries NO additional buyers.
- Prior chain: JUANA BALAIS / JUANA S BENITO BALAIS (1999-2004) ->
  ANTONIO FS BALAIS (2005-2014) -> CLARK APTS LLC (2015+ roll years).
- Entity strings: CLARK APTS LLC is the roll owner of pins 006/007
  (2015-2026). CLARK APARTMENTS LLC does NOT appear in owner_year.csv
  (judge F4 as corrected by author verification — the judge's "pins
  008/009" claim was falsified at disk); it appears as the PTAX-203 buyer
  on the 2016 deed and as a separate owner string in
  reduction_by_owner.csv (pin10_count=2, 2018-2026). Treat CLARK
  APARTMENTS LLC as the SAME HOLDING as CLARK APTS LLC as a WORKING
  HYPOTHESIS ONLY — the deed/PTAX documents decide, not the name.

## LANE 1 — CRS DEED/TRUST (unauthenticated; recipe from manifest-B, E8)
- Session flow verbatim: GET / -> 302 /Search (mint cookie jar + fresh
  92-char __RequestVerificationToken); POST /Search?strAction=Search with
  `inputField=<PIN digits no dashes>` + token + `submitButton=FullSearch`
  (EXACT field name — a misnamed button 200s and silently no-ops).
- For EACH pin (14201040060000, 14201040070000): GET /Search/ResultByPin,
  record Total Documents and the full doc table (Doc Number, Recorded,
  Executed, Type).
- Harvest dId (base64 in page) + hId (92-char) pairs from the result
  tables; GET /Document/Detail for AT MINIMUM: the 2016 warranty deed
  (doc 1616219145) and any DEED/TRUST/MTG documents touching the 2016
  transfer. Record grantors, grantees, trust numbers, consideration,
  legal-description PINs verbatim.
- IF a trust number appears on the grantee side: follow the trust lane
  (GET /Search/Additional, collapse7 form's own token — 4th token in
  document order; POST TrustNumber + submitButton=search) ->
  /Search/ResultByTrustNum; record trustee name rows. Trustee names are
  NOMINAL, not beneficial owners — record them as mechanism, labeled
  TRUSTEE.
- Cadence: manual-paced, one query per document; no bulk, no images, no
  cart. The 5-vs-7 doc-count discrepancy noted in manifest-B is an
  ambiguity to re-observe, not resolve.
- Stop conditions: Cloudflare block / repeated 403 -> close the lane
  CRS-BLOCKED with the attempt trail (3 bounded attempts).

## LANE 2 — OPENCORPORATES (targeted, 1-3 requests MAX of the 200/mo budget)
- API key: read from the environment (OPENCORPORATES_API_TOKEN) ONLY; never
  print, commit, or log it. FIRST ACTION of this lane: GET
  https://api.opencorporates.com/v0.4/account_status?api_token=<token> and
  record plan + calls_remaining. If no token is present in the environment,
  this lane closes OPENCORP-NO-KEY immediately — that is a DEFINED
  blocked-close outcome, not a failure, and Lane 1 proceeds regardless.
- Query form: GET /v0.4/companies/search?q=CLARK+APARTMENTS+LLC
  &jurisdiction_code=us_il (and repeat for CLARK APTS LLC only if the first
  returns no exact-match candidate). Max 3 search/company requests total.
- For the matched company: record company_number, registered agent,
  incorporation date, status, address, and the officers array + any
  controlling_entity / ultimate_beneficial_owners fields VERBATIM. Officer
  coverage for IL LLCs is UNMEASURED — an empty officers array is a FINDING
  (record it as such), never a re-query prompt.
- Attribution licence: OpenCorporates free tier is share-alike/attribution —
  every fact from it carries the source URL and retrieval date in the
  deliverable.

## LANE 3 — OFFICIAL RECORD + PERMIT CONTACTS (added by AMENDMENT-1)
- 3a ZBA MINUTES: retrieve the Chicago ZBA minutes PDFs containing cases
  463-19-Z (3839 N Clark, Sept 2019 agenda) and 239-21-S / 240-21-Z
  (3833 N Clark, June 2021 agenda) from
  chicago.gov/content/depts/zlup/Administrative_Reviews_and_Approvals
  (verified path family from the orchestrator's discovery search; record
  each URL + sha). Extract every line naming the applicant/owner/agent —
  attorney or agent names in ZBA files are PRINCIPAL LEADS (labeled
  ZBA-AGENT, never auto-elevated to beneficial owner).
- 3b LEGISTAR/eLMS: one bounded check via the City Clerk eLMS Legislation
  API (manifest-B E6/E7 recipe) for legislation naming Clark Apartments —
  record case ids + sponsors/agents verbatim. 3 bounded attempts max.
- 3c PERMIT CONTACTS: Socrata ydr8-5enu @ data.cityofchicago.org (manifest-A
  E5 recipe; contact_N_name/contact_N_type N=1..15 verified). Two
  mechanical queries, recorded verbatim:
  (i) contact-name search: `$where=contains(upper(contact_1_name),'CLARK
  APARTMENTS') OR ... OR contains(upper(contact_15_name),'CLARK
  APARTMENTS')` — every permit anywhere in the city naming the entity;
  (ii) parcel-address search: `$where=ward=44 AND street_name='CLARK ST'
  AND street_number IN (3833,3839,3841)`.
  Capture: permit_, permit_type, issue_date, work_description, and for
  EVERY contact slot N: contact_N_type + contact_N_name + city/zip. Rows
  where any contact type is OWNER/APPLICANT and the name is an INDIVIDUAL
  (not the LLC itself) are the highest-value principal leads — ship them
  flagged PERMIT-INDIVIDUAL-CONTACT with the permit number, never as
  conclusions.
- Lane 3 stop conditions: 404/blocked on the PDFs -> declared trail; no
  third-party scraping beyond these public documents.

## DELIVERABLES (stage directory)
1. entity-resolution-clark.md — FACTS ONLY: per-lane verdicts (CRS-CAPTURED
   / CRS-BLOCKED; OPENCORP-RESOLVED / OPENCORP-NO-KEY / OPENCORP-COVERAGE-
   EMPTY; ZBA-CAPTURED / ZBA-BLOCKED; PERMITS-CAPTURED / PERMITS-BLOCKED),
   verbatim source lines with doc numbers and retrieval dates, a
   RESOLUTIONS section covering BOTH entity strings (each variant gets an
   explicit search trail even if unproductive), and a MECHANISM-STATEMENT
   per link (deed-conveyance / trust-nominee / registry-officer / ptax-
   declaration). Zero characterization language.
2. Raw evidence files: crs-resultbypin-<pin>.html/.txt captures,
   zba-<case>.pdf + extracted text, permits-<queryname>.csv, and
   opencorp-<company>.json if reached, retained unmodified for the gate.
3. Checkpoint cadence: stub the resolution file first; append per document.

## ACCEPTANCE (each with falsifier)
- A1: every CRS lane claim cites a retained raw capture file present at
  disk; falsifier — a claim with no raw file, or a raw file whose text does
  not contain the cited names/numbers.
- A2: the 2016 deed's Document/Detail (or its absence + declared blocker)
  appears with grantee vesting verbatim; falsifier — the resolution file
  asserts grantee identity without the doc-1616219145 detail capture or an
  explicit per-attempt blocker trail.
- A3: OpenCorporates lane verdict is one of the THREE defined outcomes
  (OPENCORP-RESOLVED / OPENCORP-NO-KEY / OPENCORP-COVERAGE-EMPTY — judge
  F1 corrected count; expected: NO-KEY), and
  if RESOLVED, every field cites the retained JSON; falsifier — an
  officers/UBO claim with no retained JSON, or a usage count exceeding 3
  data requests (from the account_status delta).
- A4: RESOLUTIONS section covers both entity strings with declared trails;
  falsifier — either variant missing.
- A5: zero characterization language: the CHARGE-INLINE grep list (judge
  F2: inlined, not inherited): gentrif, corrupt, pay-to-play, kickback,
  upscale, displac, speculat, patronage, shady, scheme, "tied to",
  "linked to", "bought the". The list runs
  over ALL deliverables INCLUDING raw captures; falsifier — any hit
  (raw-capture hits on page chrome are adjudicated at the gate, not
  auto-FAIL).
- A6: no API token value appears in any deliverable or log; falsifier —
  grep for the token's first 8 chars in the stage directory.
- A7: close marker "TARGETED-CLARK COMPLETE" last line of the resolution
  file; falsifier — absent (cap-killed seat: orchestrator completes the
  verification leg as LABELED RESCUE).
- A8 (AMENDMENT-1): both ZBA case sets (463-19-Z; 239-21-S/240-21-Z) appear
  either as captured PDFs with extracted applicant/agent lines or as an
  explicit per-attempt blocker trail; falsifier — a case named in this
  charge with neither capture nor trail. The 3833 N Clark expansion is
  RECORDED (as a third-parcel fact with its source line), never analyzed
  beyond capture in this charge.

## NON-GOALS
- No opens by the campaign's other owner strings, no bulk CRS, no document
  images, no IL SOS attempts (declared gap, 504/403 record), no inference
  from name similarity alone (BALAIS-name individuals are recorded as prior
  chain facts, never as LLC principals without a document saying so).

## RULING CONTEXT (do not reopen)
- IL SOS remains a declared gap (504 this pass, 403 prior record).
- OpenCorporates budget is 200 req/mo shared: this charge may spend at most
  3 requests + 1 account_status call.
- Staging law: authored, not launched.
