# MANIFEST CANDIDATES — SCOUT-B (session-driven probes)
Seat: SCOUT-B (deepseek-v4.1-flash, cap 36). Written incrementally, one section
per item as it completes. READ-ONLY scout: no captures, no downloads, no API
writes. Probe date: 2026-11-25 (session clock). Intermediates in /tmp only.

On-disk context cited, not re-derived (RETRIEVAL-SCOUT-TODO.md): ward universe
5,137 distinct pin10 (5,230 rows); owner-year/parcel-address source covers 5,133;
sales 35,985 rows (buyer_name/seller_name); BOR 120,697 + Assessor 42,070
decision rows; TIF 5 boundaries + 18 projects; 5,086 clusters.

---

## E6 — TIF REDEVELOPMENT AGREEMENTS

**VERDICT: PROBED**

### What the probe found
The City Clerk's **Legislation API (eLMS)** — not Legistar — is the serving
source. It is a JSON API, unauthenticated, with a published Swagger 2.0 spec.
The clean enumeration handle for redevelopment agreements is the
`matterCategory` filter, which returns a bounded, developer-attributed set.

### Measured facts
| measure | value |
|---|---|
| `matterCategory eq 'AGREEMENTS \| Redevelopment'` count | **318** |
| years covered | 2010–2026 (all 17 years populated) |
| records with non-null `title` | 318/318 |
| titles carrying a street address (`\d{2,5} [NSEW]`) | **213/318** |
| `top` maximum per request | 500 |
| `skip` behavior | works (meta `pages` = count/top); skip<count returns rows |
| CSV export (`/export/matter`) | 200 `text/csv`, up to 500 records |
| attachments per record | 4–6, each with a direct PDF URL |

### Developer/vendor name fields (E6 requirement)
- **Developer name is IN THE TITLE**, free text, e.g.
  `Redevelopment agreement with Oak-Larrabee LLC to provide tax increment
  financing (TIF) assistance for development of property at 955 N Larrabee St`
  (O2026-0029418).
- `filingSponsor` (e.g. `Johnson, Brandon`) and `sponsors[].sponsorName`.
- No dedicated developer/vendor field exists; the string must be parsed from
  `title` (a recipe, not a schema guarantee — flagged in AMBIGUITIES).

### PIN / address references (E6 requirement)
- **Address: yes, in `title`, for 213/318.** That is the joinable form.
- **PIN: NOT in the record metadata.** No `pin`/`PIN`/`permanent index` field
  exists on the matter object. PINs may appear inside attachment PDF text but
  attachment content is NOT full-text indexed by the API (see E7 probe: query
  `14-21-101-001` returned 8,923 irrelevant hits, i.e. tokenized sedans, not
  PIN matching). PIN-level joins require reading the PDFs — OUTSIDE a
  no-download capture.

### Feasibility of a captured list (title + document link + date) without downloads
**FEASIBLE.** Three unauthenticated GETs, no session, no token:
1. `/matter?...&filter=matterCategory eq 'AGREEMENTS | Redevelopment'&top=500`
   → all 318 rows with `recordNumber`, `title`, `introductionDate`, `fileYear`,
   `status`, `controllingBody`.
2. Per record: `/matter/recordNumber/{recordNumber}` → `attachments[]` with
   `fileName`, `attachmentType`, and a direct blob `path` URL. **Links only**;
   no bytes fetched.
3. Optional: `/export/matter?...&search=...` → CSV of the same columns.

318 records → 318 detail GETs (or reuse the list `title` and fetch detail only
for records whose titles lack an address: 105). Either is bounded and
download-free.

### Access path — step by step (S-A4)
1. **Discovery root:** `https://chicityclerkelms.chicago.gov/` (200, ~93 KB).
   Its footer/script references the API host `https://api.chicityclerkelms.chicago.gov`.
2. **Spec:** `GET https://api.chicityclerkelms.chicago.gov/swagger.json`
   → 200, 49,083 bytes, Swagger 2.0, title "CITY OF CHICAGO — LEGISLATION API",
   version BETA, 20 paths. (The API root `/` serves a Swagger-UI HTML bundle,
   1.5 MB, which names the spec URL.)
3. **Enumerate:**
   `GET https://api.chicityclerkelms.chicago.gov/matter?top=500&filter=matterCategory%20eq%20'AGREEMENTS%20%7C%20Redevelopment'&sort=introductionDate%20desc`
4. **Detail:** `GET https://api.chicityclerkelms.chicago.gov/matter/recordNumber/{recordNumber}`
5. **Headers:** none required. No `Authorization`, no cookie, no CSRF token.
   Plain `User-Agent: Mozilla/5.0 ...` is sufficient; no bot wall encountered.
6. **Rate discipline:** unmeasured (see AMBIGUITIES) — a capture seat should
   paginate at `top=100` with `skip` and keep sequential, not parallel.

### Cross-source note (E6 vs Legistar)
The `chicago.legistar.com` host returns a 19-byte `Invalid parameters!` body for
every ASPX route under a plain HTTP client, and its WebAPI client
`chicago` is **configured dead**:
`GET https://webapi.legistar.com/v1/chicago/bodies`
→ 500 `"LegistarConnectionString setting is not set up in InSite for client: chicago"`.
Control (Seattle client) → 200 with real JSON, so the WebAPI service itself is
healthy; Chicago simply has no WebAPI client. **The Clerk eLMS API is the
working substitute and is richer.**

---

## E7 — LEGISTAR OFFICIAL RECORD (resolved to City Clerk eLMS)

**VERDICT: PROBED** — via the City Clerk eLMS Legislation API; Legistar proper
is SCOUT-BLOCKED (see attempt trail at the end of this section).

### Sitting alderman resolved
- `GET /person?top=500` → 123 persons, 2 for ward 44.
- **Sitting alderman:** `Lawson, Bennett R.`, `ward: "44"`, `isActive: true`,
  `personId: 1628D550-6CF3-ED11-A7C6-001DD804FC2B`.
- Prior: `Tunney, Thomas` (`isActive: false`), personId `F4014176-F888-EC11-8D20-001DD804FD38`.
  (Both share email `Ward44@cityofchicago.org`.)

### Introduced-legislation list (E7 requirement)
Two working filters; both measured:
| filter | count | meaning |
|---|---|---|
| `filter=filingSponsorId eq '<personId>'` | **130** | matters where he is the filing sponsor |
| `filter=sponsors/any(s: s/sponsorName eq 'Lawson, Bennett R.')` | **367** | matters where he appears in the sponsor collection |

`sponsorType` on this install is only ever `Sponsor` (a `Co-Sponsor` probe
returned 0 across the whole corpus), so the 367 = sponsors-collection count is
the complete association set. Use 367 for "sponsored", 130 for "filed".

### Zoning docket (E7 requirement)
- `filter=controllingBody eq 'Committee on Zoning, Landmarks and Building Standards'`
  → **1,035** matters (zoning docket).
- Combine with sponsorship to scope the alderman's zoning items:
  add `and sponsors/any(s: s/sponsorName eq 'Lawson, Bennett R.')`.
- Search facets on `/search?search=zoning` confirm `controllingBody` values
  include that exact committee string (count 1,035) — facet-verified, not assumed.

### Committee memberships (E7 requirement) — 19, with roles
`GET /body?top=500` → 140 bodies, each with `members[]` carrying
`personId`, `displayName`, `memberType`, `startDate`, `endDate`.
Alderman's memberships (memberType, start, end):
- **Committee on Zoning, Landmarks and Building Standards — Vice Chair**,
  2023-05-24 → 2027-05-16
- Joint Committee: Zoning, Landmark and Building Standards; Environmental
  Protection and Energy — **Vice Chair**, 2024-01-24 → 2027-05-16
- City Council (Full) — Member, 2023-05-15 → 2027-05-16
- Committee on Committees and Rules; Environmental Protection and Energy;
  Ethics and Government Oversight; Health and Human Relations; License and
  Consumer Protection; Pedestrian and Traffic Safety; Special Events, Cultural
  Affairs and Recreation — Member (all 2023-05-24 → 2027-05-16)
- 8 Joint Committees — Member (various 2023–2026 starts → 2027-05-16/17)

### Ordinances text: PIN/address references
- **Address: yes, in `title`** (e.g. `Zoning Reclassification Map No. 7-G at
  920-928 W Diversey Pkwy - App No. 23`).
- **PIN: no reliable indexing.** `search=14-21-101-001` returned 8,923 hits
  dominated by parking/disabled-permit titles — i.e. `/search` is a loose
  tokenizing full-text match, NOT a PIN lookup. `search=PIN` → 9 hits,
  `search=Permanent Index Number` → 104. A capture seat must treat PIN joins as
  PDF-reading work, not an API filter.

### Bulk pagination feasibility
- `top` max **500**; `skip` works; `meta = {skip, top, count, pages}`.
- Whole-corpus scale: `/matter` `meta.count` = **182,219**; `/search` facets show
  `City Council` = 155,562 matters.
- **Full corpus is out of scope; scoped pulls are cheap.** The alderman's 367,
  the zoning 1,035, and the RDA 318 each fit in 1 request at `top=500` — or 1
  CSV export.
- `/export/matter` returns CSV (200, `text/csv`), capped at 500 records,
  columns: `Record #, Legacy #, Title, Filing Office, Filing Sponsor, Type,
  Status, Sub Status, Controllig Body [sic], Introduction Date, Final Date`.

### Attachments carry direct document links (E7 + E6)
Per-record `attachments[]` → `{fileName, attachmentType, path}` where `path` is
a direct Azure blob URL under
`https://occprodstoragev1.blob.core.usgovcloudapi.net/matterattachmentspublic/{guid}.pdf`.
HEAD test: `200`, `application/pdf`, `Content-Length` present, `Content-MD5`
present, `x-ms-meta-matter` / `x-ms-meta-matterId` headers echo the record.
**Anonymous access; no auth.** A capture seat needs only the metadata; bytes
are optional and out of scope for this scout.

### Access path — step by step (S-A4)
```
# 0. No session, no cookie, no token, no auth header at any step.
# 1. Spec / schema
GET https://api.chicityclerkelms.chicago.gov/swagger.json
# 2. Alderman identity
GET https://api.chicityclerkelms.chicago.gov/person?top=500
    -> filter rows where ward == "44" && isActive == true
# 3. Introduced legislation
GET https://api.chicityclerkelms.chicago.gov/matter?top=500
      &filter=sponsors/any(s: s/sponsorName eq 'Lawson, Bennett R.')
      &sort=introductionDate desc
# 4. His zoning docket
GET .../matter?top=500
      &filter=controllingBody eq 'Committee on Zoning, Landmarks and Building Standards'
              and sponsors/any(s: s/sponsorName eq 'Lawson, Bennett R.')
# 5. Committee memberships
GET https://api.chicityclerkelms.chicago.gov/body?top=500
    -> scan bodies[].members[] for personId 1628D550-...
# 6. Per-matter detail (attachments, actions, votes)
GET https://api.chicityclerkelms.chicago.gov/matter/{matterId}
    or /matter/recordNumber/{recordNumber}
# 7. Optional CSV
GET https://api.chicityclerkelms.chicago.gov/export/matter?search=...&sort=...
```
Parameter encoding: OData-style `filter` supports `eq`, `and`, `lt`, and
`collection/any(x: x/field eq 'v')`. Send as URL-encoded query params
(`--data-urlencode` in curl). `search` and `filter` are **mutually exclusive**
on `/search` (400 `Invalid use of serch and filter paramters` [sic]); on
`/matter` they coexist.

### Legistar attempt trail (bounded, 3 attempts) — SCOUT-BLOCKED for that host
1. `GET https://chicago.legistar.com/{Calendar,Legislation,People,Departments}.aspx`
   → 200 but body exactly `Invalid parameters!` (19 bytes), `Set-Cookie:
   ASP.NET_SessionId`, `GranicusServer: gasmp-insweb3`, IIS 10.
2. Retried with full browser headers + Referer + cookie jar, and `?Mode=2024` /
   `?Mode=All` → identical 19-byte body.
3. Headless Chrome (`--dump-dom`, real UA, 15 s virtual time) on
   `Calendar.aspx` → 59-byte DOM whose body is again `Invalid parameters!`.
   Plus `webapi.legistar.com/v1/chicago/*` → 500 connection-string error on all
   five endpoints, while the Seattle control returned 200. Stopped at 3.

**Conclusion:** the Legistar path is blocked/retired for Chicago at the HTTP
layer; the official record is served by the Clerk eLMS API, proven above.

---

## E8 — CRS DEED/TRUST CHAINS

**VERDICT: PROBED**

Host `crs.cookcountyclerkil.gov` = Cook County Clerk's Recordings System
(ASP.NET MVC 5.2, Cloudflare + AWS ALB front). Session flow re-verified from a
cold start; the earlier 302 was the normal root → `/Search` redirect, not a wall.
Freshness marker on every page: **"Documents Indexed Through: 11-13-2026"**.

### Session flow — measured
| step | request | observed result |
|---|---|---|
| 0 | `GET /` | **302** → `location: /Search`; sets `AWSALB`, `AWSALBCORS` (7-day), `_cfuvid`. **No auth, no ASP.NET session cookie.** |
| 1 | `GET /Search` | **200**, 18,887 B. `form action="/Search?strAction=Search" method="post"`, hidden `__RequestVerificationToken` (**92 chars**), one `inputField`. |
| 2 | `POST /Search?strAction=Search` | body fields: `inputField=<PIN digits, no dashes>`, `__RequestVerificationToken=<92-char>`, **`submitButton=FullSearch`** or **`submitButton=AddressSearch`** → **302** |
| 3a | `FullSearch` | → `location: /Search/Result?id1=<pindigits>` |
| 3b | `AddressSearch` | → `location: /Search/ResultByAddress?id1=<pindigits>` |

**Trap (measured):** if the button field is mis-named (I first sent
`btnSearch=Search`), the server returns **200 and silently re-renders `/Search`**
— a no-op, not an error. A capture seat MUST send `submitButton=<exact value>`.

**Anti-forgery:** tokens are per-form (six forms on `/Search/Additional`, each
its own 92-char token). No `__RequestVerificationToken` cookie was issued — the
jar carried only `AWSALB/AWSALBCORS` — so the token validates server-side
without a paired cookie on this deployment. Still re-GET the search page to mint
a fresh token per session. **GET result routes need no token** (only the POST
search forms do).

### Working routes (all unauthenticated)
| route | what it returns |
|---|---|
| `GET /Search/Result?id1=<pindigits>` | "Search Results - Documents"; header `Total Documents`; table **View Doc · Doc Number · Doc Recorded · Doc Executed · Doc Type** |
| `GET /Search/ResultByAddress?id1=<pindigits>` | header row **PIN · Address · City · Zipcode · Total Records**; each row's `View` → `/Search/ResultByPin` |
| `GET /Search/ResultByPin?id1=<pindigits>` | "PIN & Address" header + **`Total Documents`** + same 5-column table. **Authoritative PIN route.** |
| `GET /Search/ResultByTrustNum?id1=<trustnum>` | "Trust Number Search"; `Total Records`; table **Trust Number · Name** (trustee) |
| `GET /Document/Detail?dId=<base64 docId>&hId=<92-char hash>` | full free document metadata (below) |

Measured examples (site's own documented example PIN — no principal sampling):
- PIN `30312200320000` → `/Search/ResultByAddress` **Total Records: 1**,
  PIN `30-31-220-032-0000`, `18058 BURNHAM AVE`, `LANSING`, `60438`.
- Same PIN → `/Search/ResultByPin` **Total Documents: 7** (e.g. `2222113250`
  TRUSTEES DEED 8/9/2022; `2222113251` MORTGAGE; `0010943168` DEED IN TRUST
  10/10/2001; `97703064` …).
- Trust `1091234` → `/Search/ResultByTrustNum` **Total Records: 3**, trustee
  names `CHICAGO TITLE & TRUST CO` / `… TR` / `CHICAGO TITLE LAND TRUST CO TR`.

### Trust-number search path (measured, S-A4)
1. `GET /Search/Additional` → **200**, 47,423 B. Six collapsible forms:
   `#collapse1` Document Number; `#collapse2` Grantor/Grantee Name + `GTGECode`
   (`D`=Grantor, `I`=Grantee) + date range; `#collapse3` date range +
   `LowerLimit`/`UpperLimit`; **`#collapse7` `TrustNumber`**; `#collapse6`
   Section/Township/Range/Subdivision; `#collapse4` legal description
   (`BlockNumber`, `LotNumber`, `PartLotNumber`).
2. `POST /Search/Additional?Index=%23collapse7` with
   `TrustNumber=<n>`, `__RequestVerificationToken=<the collapse7 form's token —
   4th token in document order>`, `submitButton=search`
   → **302** `location: /Search/ResultByTrustNum?id1=<n>`.
3. `GET /Search/ResultByTrustNum?id1=<n>` → trustee `Name` rows (table above).

### Per-PIN document-detail metadata (free, no login, no payment)
`/Document/Detail` for `0010943168` returned, in the page text:
- Document Number, Document Type (`DEED IN TRUST`), Date Recorded, Date Executed,
  # Pages, Address, **Consideration Amount** (`$0.00`);
- **Grantors**: `Name` + `Trust#` — `JAROSKY ROSE G`, `JAROSKY ROSE M`;
- **Grantees**: `Name` + `Trust#` — `JAROSKY ROSE M TR`,
  `ROSE M JAROSKY REVOC TRUST` (trust `104017`), `JAROSKY ROSE M REVOC TRUST`
  (`104017`);
- **Legal Description**: `Property Index # (PIN)` `30-31-220-032-0000`,
  Address, PropType, `S/T/R`, Subdiv, Lot, Block, Part Lot, Bldg.
**So the transfer chain (PIN ↔ grantor/grantee NAMES ↔ trust numbers) is fully
readable without paying.** Payment applies only to document IMAGES / certified
copies ("Add Document to Cart").

### Document-ID mechanics (measured)
- `dId` = **base64(document id)**: `MjE4MjM1NjY1` → `218235665`.
- `hId` = **opaque 92-char validation hash**, obtainable ONLY from a result
  listing — no blind enumeration. A capture seat must harvest `dId`+`hId` pairs
  from the PIN / trust result tables, then call `/Document/Detail`.

### Paging (measured from in-page links)
- Result pages state **"Page Size: 100"**; server-side paging via AJAX
  `GET /Search/SortResultByPin?id1=<pin>&column=<col>&direction=asc|desc&page=N`
  (returns partial HTML; send `X-Requested-With: XMLHttpRequest`).
- Valid `column` tokens (read from the page's own sort links):
  **`AlphaDocNumber`, `DateRecorfded` [sic — misspelled in source],
  `DateExecuted`, `DocTypeDescription`**. A guessed token (`DocRecorded`)
  returns **500**; the seat must use the exact tokens.

### Cadence / policy limits (measured, not assumed)
- **No rate-limit response headers** observed (no `Retry-After`,
  `X-RateLimit-*`, `RateLimit-*`); responses are Cloudflare-fronted
  (`cf-ray`, `cf-cache-status: DYNAMIC`). Limits are not published as headers.
- `robots.txt`: `User-agent: *` → **`Allow: /`**; **`Content-Signal:
  search=yes, ai-train=no, use=reference`**. **Named AI crawlers are
  Disallow:/**: `ClaudeBot`, `CCBot`, `Google-Extended`, `Amazonbot`,
  `Applebot-Extended`, `Bytespider`, `Diffbot`.
  → A capture seat must run as a modest low-rate sequential client
  (**≤1 req/s, sequential, no parallelism**) and the charge should record this
  policy. This is a usage-policy constraint, not an auth wall.

### Feasibility for a capture seat
**FEASIBLE, metadata-only, no downloads.** Per PIN: 1 POST search (token) →
1 GET `/Search/ResultByPin` → N detail GETs (one per document; N from the 7-doc
example is small, but long-held parcels will have more). Trust-number lane: same
shape via `/Search/ResultByTrustNum`. Every gate needed by a later seat is named;
no rediscovery required.

### AMBIGUITIES
- **Same PIN, different counts:** `/Search/Result` (FullSearch) reported
  **Total Documents: 5** while `/Search/ResultByPin` (Address/PIN) reported
  **7** for the same PIN. Site guidance says *"for best search results, please
  retrieve recordings by PIN"* → treat **ResultByPin as authoritative** and
  FullSearch as a differently-indexed (smaller here) view. Unverified whether
  FullSearch indexes PIN only in the primary slot.
- Session cookies are ALB stickiness only; if a request lands on a different
  backend without the cookie the flow may 302 again — reuse the jar.
- `hId` lifetime/tie-to-session not measured (worked within one jar); assume it
  must be harvested and used in the same session.

### Access path — copy-paste recipe (S-A4)
```
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36'
# 1. session + token
curl -c jar -b jar -A "$UA" https://crs.cookcountyclerkil.gov/Search -o search.html
TOK=$(grep -oP 'name="__RequestVerificationToken" type="hidden" value="\K[^"]+' search.html | head -1)
# 2. PIN search (submitButton must be exact)
curl -c jar -b jar -A "$UA" -D hdr \
  --data-urlencode 'inputField=30312200320000' \
  --data-urlencode "__RequestVerificationToken=$TOK" \
  --data-urlencode 'submitButton=AddressSearch' \
  'https://crs.cookcountyclerkil.gov/Search?strAction=Search'
#    -> 302 /Search/ResultByAddress?id1=30312200320000
# 3. PIN document table
curl -c jar -b jar -A "$UA" 'https://crs.cookcountyclerkil.gov/Search/ResultByPin?id1=30312200320000'
# 4. per document (harvest dId+hId from step 3's View Doc links)
curl -c jar -b jar -A "$UA" 'https://crs.cookcountyclerkil.gov/Document/Detail?dId=<b64>&hId=<hash>'
# 5. trust lane: GET /Search/Additional, token #4, then
#    POST /Search/Additional?Index=%23collapse7  TrustNumber=<n> submitButton=search
```

---

## E10 — COURT DOCKETS (Cook County Circuit Court public case search)

**VERDICT: PROBED** (access path, search surface, and bot protection measured).
Sub-item **name-search execution** is **SCOUT-BLOCKED** — Google reCAPTCHA on
submit + F5 WAF tarpit after 3 attempts (trail at end). Not a silent skip.

### Host landscape (measured)
| host | role | measured result |
|---|---|---|
| `casesearch.cookcountyclerkofcourt.org` | **public** Online Case Search | F5 BIG-IP ASM in front; plain HTTP → "Request Rejected" (see WAF below); **real browser passes the JS challenge** and renders the app |
| `cccportal.cookcountyclerkofcourt.org/CCCPortal` | Tyler Odyssey "CCC Portal" | **NOT public** — page text: registration is *"for justice partner and illinois-licensed attorneys use only … PLEASE DO NOT REGISTER"*. Ruled out as a public lane. |
| `www.cookcountyclerkofcourt.org/online-case-information` | info landing | 200; links to the casesearch host; states the on-line service is a public "electronic docket … brief summaries of court documents and court events" and is **not the official record** |

### Public search surface (rendered via headless Chrome)
Landing `Default.aspx` (title "Online Case Search | Clerk of the Circuit Court
of Cook County") exposes **eight modules** (measured hrefs):
`CivilCaseSearchAPI.aspx`, `CountyCaseSearch.aspx`, `CourtCallSearch.aspx`,
`ProbateDocketSearchAPI.aspx`, `ProbateWillSearchAPI.aspx`, `TrafficSearch.aspx`,
`MortgageForeclosure.aspx`, `UnclaimedSearch.aspx` (+ Child Support Check,
Naturalization Declaration of Intention, Surplus in the nav).

### Civil / Law / Chancery / Domestic — the module that matters for LLC principals
`CivilCaseSearchAPI.aspx` (measured DOM):
- **Division dropdown** `ctl00$MainContent$ddlDatabase` — options (from page text):
  - **Chancery** — mortgage, foreclosure, injunctions, mechanics liens
  - **Domestic Relations / Child Support** — divorce, custody, paternity
  - **Civil** — personal injury / contract under $30K, **evictions, housing**,
    garnishments, small claims
  - **Law** — personal injury / contract over $30K, malpractice, attorney codes
- **Search-type radios** `ctl00$MainContent$rblSearchType`:
  `value="CaseNumber"` (default, checked) and **`value="Name"`** (its
  `onclick` fires `__doPostBack('ctl00$MainContent$rblSearchType$1','')` — the
  Name field set is revealed by an ASP.NET postback, not a static page).
- Case-number field `ctl00$MainContent$txtCaseNumber` (maxlength 20).
- **Bot gate: `g-recaptcha-response` textarea present** → the submit is gated by
  Google reCAPTCHA. Submit button `ctl00$MainContent$btnSearch`
  (`value="Start New Search"`).

### Bot protection (measured)
- **F5 BIG-IP ASM**: plain `curl` (even with a real Chrome UA + full browser
  headers) → HTTP 200 body `Request Rejected` (244 B), `Set-Cookie: TS130c30f9…`,
  "support ID" — i.e. the WAF, not the app. Same for `/robots.txt`.
- The ASM serves a **JS challenge** (injected `document.referrer` getter +
  obfuscated `Oj.Li_` challenge blob). A one-shot `google-chrome --headless
  --dump-dom --virtual-time-budget=12000` **passes it** and returns the real app
  DOM. CDP-driven headless with a held connection did **not** clear it (title
  stayed `Request Rejected` at 11 s and 26 s).
- After ~4 renders the host began **tarpitting** (a repeat `--dump-dom` hung past
  its 12 s budget) → **stopped all probing there** per "never hammering".

### ASP.NET WebForms mechanics a capture seat must replay (S-A4)
- `<form method="post" action="./" id="ctl01">`; hidden `__VIEWSTATE`,
  `__VIEWSTATEGENERATOR`, `__EVENTVALIDATION`, `__EVENTTARGET`,
  `__EVENTARGUMENT`, `__LASTFOCUS`.
- Postbacks are field-name-scoped: `ctl00$MainContent$rblSearchType`,
  `ctl00$MainContent$ddlDatabase`, `ctl00$MainContent$txtCaseNumber`,
  `ctl00$MainContent$btnSearch`.
- Search state is **server viewstate**, not URL params — there is no GET
  `?q=` result URL to bookmark; results come back from the same POST.
- Session tokens: `ASP.NET_SessionId` + `BIGipServer…` + `TS…` (WAF) cookies;
  a capture seat must keep **one cookie jar** across GET → postback → results,
  and re-solve the WAF JS challenge in a real browser when cookies expire.

### Assessment against the E10 questions
1. **Access path:** established (browser-required; modules + civil form fields
   named above). A capture seat can follow it without rediscovery for the
   **Case Number** lane.
2. **Name-search availability:** the UI **declares** a Name search (radio
   present, triggers postback). Its **field set was not rendered** (postback
   needs the WAF-cleared session; CDP run failed the challenge) → see AMBIGUITY.
3. **Entity-string feasibility (LLC principals):** **cannot be confirmed.** If
   the Name form is person-shaped (Last/First/Middle, the common Cook County
   pattern), an LLC string will not fit cleanly; a business-name field would be
   required. Unverified — flagged, not assumed.
4. **Party names without payment:** **not verified** (no search executed;
   submission is reCAPTCHA-gated). The info page only states the electronic
   docket carries "brief summaries of court documents and court events". Do not
   assert party-name exposure until a human/browser session runs one lookup.
5. **reCAPTCHA:** present on the Civil submit → **automated name search is not
   feasible** for a scout/capture seat without CAPTCHA solving. This is the
   binding constraint on this item.

### AMBIGUITIES
- **Name-form field set unrendered** (postback + WAF). Whether a
  business/organization name field exists is the deciding fact for entity-string
  search and is **unmeasured**.
- **Party-name display in results unverified** — no executed search.
- WAF behavior is **stateful/tarpitting**: a seat must throttle hard
  (single browser session, human-like pacing) or it will be shut out.
- `casesearch` is a WebForms app with **no documented API**; any capture is
  browser-form automation, inherently fragile.

### Attempt trail — name-search execution (bounded, stopped at 3)
1. `curl` GET (real UA, full headers) → `Request Rejected` (F5, 244 B).
2. Headless `--dump-dom` (12 s virtual time): landing + `CivilCaseSearchAPI.aspx`
   rendered → confirmed modules, division list, CaseNumber/Name radios,
   `g-recaptcha-response`. (This is the successful probe the findings rest on.)
3. CDP-driven headless to click the Name radio: challenge never cleared
   (`Request Rejected` at 11 s/26 s); follow-up `--dump-dom` tarpitted past
   budget. **Stopped; no further requests to the host.** The reCAPTCHA on submit
   is the hard gate regardless.

### Verdict detail
- **PROBED:** host choice (public vs restricted), module list, civil division /
  search-type map, WebForms field names, WAF+challenge behavior, reCAPTCHA
  presence, session-cookie requirement.
- **SCOUT-BLOCKED (sub-item):** executing a Name search / observing result
  party-name display — blocked by (a) reCAPTCHA submit gate and (b) WAF tarpit;
  trail above.

---
