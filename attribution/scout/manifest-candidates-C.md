# SCOUT-C MANIFEST CANDIDATES — E9, E11

Probe date: 2026-11-25 (UTC). Seat: SCOUT-C. Read-only availability probes only;
no downloads, no captures, no writes outside this file and close-scout-C.md.
No article bodies were fetched; only feed documents and endpoint metadata were
read. No dollar figures are recorded.

## Cited on-disk context (cited, never re-derived)

- `attribution/RETRIEVAL-SCOUT-TODO.md` L20-34: ward universe 5,137 distinct
  pin10 (5,230 rows); stored owner-year source covers 5,133 (4 absent); TIF 5
  boundaries + 18 projects. E9 = "IL SOS (declared 403 gap) + OpenCorporates
  free API + BACP as proxy — availability probe each"; E11 = "Block Club /
  Sun-Times / Connect CRE (blogwatcher/RSS) — feed availability only".
- `attribution/SHELL-LINK-TACTICS.md` L88-94: T11 names Connect CRE, Block Club
  and Sun-Times as the verbatim-quote pointer tier; T12: "IL SOS is a declared
  403 gap; alternatives are scout items (E9)".
- `attribution/scout/` at probe time contained only `briefs/`. Scout-A's
  `manifest-candidates-A.md` appeared during this seat's write pass; its E3
  section (lines 74-105, sha256
  `1eea26927a7e4d1f612df2666ce469811ad61ddfca6bb9192bf167e0d58699a3`) was
  cross-referenced at close. Scout-A's field work was not duplicated: this
  seat issued one availability GET solely to answer E9's officer-field
  question.

## E9 — ENTITY REGISTRY ALTERNATIVES

ITEM VERDICT: PROBED (composite). Sub-verdicts: E9(a) SCOUT-BLOCKED;
E9(b) PROBED; E9(c) PROBED. All three sub-items carry a verdict; none silent.

### E9(a) Illinois SOS business-entity search — SCOUT-BLOCKED

Named blocker: upstream gateway timeouts (HTTP 504) from the web fetch layer
against `ilsos.gov`; no origin HTTP status or response body obtained in this
session. The on-disk 403 declaration (`SHELL-LINK-TACTICS.md` L92) is cited,
not re-derived and not re-confirmed: a 504 is not a measured 403.

Attempt trail (3 bounded attempts; stop):
1. `https://www.ilsos.gov/departments/business_services/corporations/corpsearch.html` — 504 upstream timeout.
2. `https://www.ilsos.gov/corporatellc/` — 504 upstream timeout.
3. `https://www.ilsos.gov/departments/business_services/corporations.html` — 504 upstream timeout.
Discovery step before the trail: three `web_search` calls returned 502 upstream
errors, so canonical-URL discovery by search was unavailable.

- Officers/managers/registered agents for IL LLCs: NOT DETERMINED (no response).
- ACCESS TERMS / rate limits: not observed; no claim made.

### E9(b) OpenCorporates free API — PROBED

Attempt trail (2 GETs, both bounded):
1. `https://api.opencorporates.com/v0.4/` — HTTP 200 (API landing page).
2. `https://api.opencorporates.com/documentation/API-Reference` — HTTP 200
   ("API Reference: version 0.4.8 :: OpenCorporates API").

- Endpoint: `https://api.opencorporates.com`, versioned path `/v0.4/`; JSON by
  default, XML via `format=xml`.
- ACCESS TERMS: API key required, passed as `api_token` query parameter;
  free access for open-data projects under the share-alike attribution open
  licence; other account types remove the share-alike restriction. No spend
  figures recorded. `GET /account_status` exposes `plan`, `status`, `usage`
  (`today`, `this_month`) and `calls_remaining` (`today`, `this_month`).
- RATE LIMITS (documented defaults): 200 requests/month, 50 requests/day;
  limits depend on account type and plan. Daily usage refreshes 00:00 UTC;
  monthly usage refreshes 00:00 UTC on the last day of the month. HTTP 403 is
  the rate-limiting response; unauthenticated example calls are documented to
  return 503.
- Pagination (documented): default 30 objects, `per_page` up to 100, `page`
  limited to 100.
- Officer capability (from reference schema, not from an entity query):
  `GET companies/:jurisdiction_code/:company_number` returns an `officers`
  array with `name`, `position`, `start_date`, `end_date`, `uid`, `id`,
  `opencorporates_url`; the same response defines `controlling_entity` and
  `ultimate_beneficial_owners`. `GET officers/search` supports a `position`
  filter (documented examples: `director`, `ceo`, `agent`) and a
  `jurisdiction_code` filter. US state jurisdiction form is documented as
  `us_<ISO 3166-2>` (example: Michigan = `us_mi`); Illinois `us_il` is
  pattern-derived here, not separately verified.
- MIRROR RULE: no company or officer search query was issued and no principal
  name was sampled. Whether officer positions are populated for Illinois LLCs
  is therefore UNMEASURED at this seat; schema capability is established,
  per-record coverage is not.

### E9(c) BACP licenses as a registry proxy — PROBED

Attempt trail (1 bounded GET):
1. `https://data.cityofchicago.org/api/views/uupf-x98q.json` — HTTP 200; id
   `uupf-x98q` verified on the named host; name "Business Licenses - Current
   Active"; `provenance: official`; `license: See Terms of Use`; rights
   `read`, grants `viewer` public.

- Can it expose officers/managers/registered agents for Illinois LLCs? NO —
  measured from the metadata field list: there are no officer, manager,
  registered-agent, member or beneficial-owner columns. Entity- and
  address-level fields present: `legal_name`, `doing_business_as_name`,
  `account_number`, `site_number`, `address`, `city`, `state`, `zip_code`,
  `ward`, `license_number`, `license_status`, date fields, `latitude`,
  `longitude`, `location`. Full field enumeration and count(*) remain
  Scout-A's E3 work and were not re-derived here.
- Row count observed in metadata `cachedContents`: 52,998 (metadata value,
  not a live `count(*)` aggregate).
- ACCESS TERMS: "See Terms of Use" license, official provenance, public read
  viewer. RATE LIMITS: none published in `/api/views` metadata; no rate-limit
  claim made.
- Ward-scope filter path exists via the `ward` column (E3's field work).
- Cross-reference to Scout-A's E3 findings: not available on disk at probe
  time; recorded in AMBIGUITIES in close-scout-C.md.

## E11 — NEWS TIER EXPANSION (feed availability only)

ITEM VERDICT: PROBED (composite). Sub-verdicts: Block Club Chicago PROBED;
Chicago Sun-Times PROBED; Connect CRE PROBED; Crain's coverage SCOUT-BLOCKED.
Only feed documents were read; no article URL was followed and no article body
is reproduced in this manifest.

### Block Club Chicago — PROBED

- GET `https://blockclubchicago.org/feed/` — HTTP 200.
- Format: RSS 2.0; `<atom:link rel="self">` = `https://blockclubchicago.org/feed/`.
- Declared cadence: `<sy:updatePeriod>hourly`, `<sy:updateFrequency>1`.
- Measured freshness: `<lastBuildDate>` Tue, 24 Nov 2026 23:37:29 +0000.
- Site/channel title: "Block Club Chicago".

### Chicago Sun-Times — PROBED

- GET `https://chicago.suntimes.com/feed` — HTTP 200, resolved to
  `https://chicago.suntimes.com/rss/index.xml`; feed `<id>` =
  `https://chicago.suntimes.com/rss.xml`.
- Format: Atom 1.0 (`<feed xmlns="http://www.w3.org/2005/Atom">`), `xml:lang="en"`.
- Declared cadence: no `sy:updatePeriod`/`sy:updateFrequency` element present.
- Measured freshness: `<updated>2026-11-24T18:03:00-06:00`; entry `published`
  values in the feed head span 2026-11-24T15:20:17-06:00 to
  2026-11-24T18:03:00-06:00.
- Channel title: "Chicago Sun-Times - All".

### Connect CRE — PROBED

- GET `https://connectcre.com/feed/` — HTTP 200, redirected to
  `https://www.connectcre.com/feed/`; `<atom:link rel="self">` =
  `https://www.connectcre.com/feed/`.
- Format: RSS 2.0; generator `https://wordpress.org/?v=7.1.5`.
- Declared cadence: `<sy:updatePeriod>hourly`, `<sy:updateFrequency>1`.
- Measured freshness: `<lastBuildDate>` Tue, 24 Nov 2026 22:20:41 +0000.
- Channel title: "Connect CRE" (nationally scoped feed; no Chicago-only feed
  verified by this probe).

### Crain's coverage (chicagobusiness.com) — SCOUT-BLOCKED

Named blocker: all three canonical feed-path GETs returned HTTP 404 from
`www.chicagobusiness.com` ("Page not found - Crain's Chicago Business");
search-based discovery of an alternate feed path was unavailable because
`web_search` returned 502 upstream errors on this date.

Attempt trail (3 bounded attempts; stop):
1. `https://www.chicagobusiness.com/rss.xml` — HTTP 404.
2. `https://www.chicagobusiness.com/rss` — HTTP 404.
3. `https://www.chicagobusiness.com/feed/` — HTTP 404.

No Crain's feed URL is established by this probe. This is not a finding that
no Crain's feed exists anywhere; it is a blocker with a bounded trail.
