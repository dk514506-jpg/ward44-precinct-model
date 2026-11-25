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
cap: 20 turns
scope: ATTR-TARGETED-CLARK
discovery_basis: scout manifests B (E8 CRS recipe, sha
  03e5f847..., full sha in close-scout-B.md) and C (E9(b) OpenCorporates,
  sha 2d4a3571a8a6f570e7bed2529f1727b5d5fe566a15da5b107e0c705b8f16cd1d) —
  CITE, do not re-probe the recipes.

## PRIMARY OBJECTIVE
Resolve, from free public records only, who stands behind CLARK APTS LLC /
CLARK APARTMENTS LLC (owner of 3839-3841 N Clark St since the 2016-06-01
$675,000 warranty deed, doc 1616219145). Facts only: names, dates, document
numbers, trust numbers, addresses. One wrong attribution is fatal — every
name ships with its verbatim source line.

## FROZEN CONTEXT (author-measured at disk 2026-11-25; cite, don't re-derive)
- Parcels: 1420104006 / 1420104007 (pin10), full forms 14201040060000 /
  14201040070000, addresses 3839 / 3841 N CLARK ST.
- Sale: 2016-06-01, $675,000, doc_no 1616219145, deed_type Warranty,
  seller CONSUELO O. BALAIS (slice-a-parcel-sales.csv, both PIN rows,
  buyer_name BLANK in that capture).
- PTAX-203: doc 1616219145D, recorded 2016-06-10, seller CONSUELO O. BALAIS,
  buyer CLARK APARTMENTS LLC, consideration 675000.0
  (slice-c-ptax203.csv). Declaration id 20160501606633; the
  supplement-additional-buyers.csv row for it carries NO additional buyers.
- Prior chain: JUANA BALAIS / JUANA S BENITO BALAIS (1999-2004) ->
  ANTONIO FS BALAIS (2005-2014) -> CLARK APTS LLC (2015+ roll years).
- Entity strings: CLARK APTS LLC and CLARK APARTMENTS LLC both appear on the
  same two pins in owner_year.csv (treat as VARIANTS to resolve, not two
  entities, unless records say otherwise).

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

## DELIVERABLES (stage directory)
1. entity-resolution-clark.md — FACTS ONLY: per-lane verdicts (CRS-CAPTURED
   / CRS-BLOCKED; OPENCORP-RESOLVED / OPENCORP-NO-KEY / OPENCORP-COVERAGE-
   EMPTY), verbatim source lines with doc numbers and retrieval dates, a
   RESOLUTIONS section covering BOTH entity strings (each variant gets an
   explicit search trail even if unproductive), and a MECHANISM-STATEMENT
   per link (deed-conveyance / trust-nominee / registry-officer / ptax-
   declaration). Zero characterization language.
2. Raw evidence files: crs-resultbypin-<pin>.html/.txt captures and
   opencorp-<company>.json, retained unmodified for the gate.
3. Checkpoint cadence: stub the resolution file first; append per document.

## ACCEPTANCE (each with falsifier)
- A1: every CRS lane claim cites a retained raw capture file present at
  disk; falsifier — a claim with no raw file, or a raw file whose text does
  not contain the cited names/numbers.
- A2: the 2016 deed's Document/Detail (or its absence + declared blocker)
  appears with grantee vesting verbatim; falsifier — the resolution file
  asserts grantee identity without the doc-1616219145 detail capture or an
  explicit per-attempt blocker trail.
- A3: OpenCorporates lane verdict is one of the four defined outcomes, and
  if RESOLVED, every field cites the retained JSON; falsifier — an
  officers/UBO claim with no retained JSON, or a usage count exceeding 3
  data requests (from the account_status delta).
- A4: RESOLUTIONS section covers both entity strings with declared trails;
  falsifier — either variant missing.
- A5: zero characterization language: the 14-term charge-inline grep list
  (inherited from CHARGE-ATTR-APPEAL-BEHAVIOR-v2) runs over ALL
  deliverables INCLUDING raw captures; falsifier — any hit (raw-capture
  hits on page chrome are adjudicated at the gate, not auto-FAIL).
- A6: no API token value appears in any deliverable or log; falsifier —
  grep for the token's first 8 chars in the stage directory.
- A7: close marker "TARGETED-CLARK COMPLETE" last line of the resolution
  file; falsifier — absent (cap-killed seat: orchestrator completes the
  verification leg as LABELED RESCUE).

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
