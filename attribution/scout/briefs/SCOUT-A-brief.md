DISPATCH — SCOUT-A (Socrata metadata probes; tencent/hy4-flash, cap 25)

SHARED RULES (verbatim):
- You are a READ-ONLY SCOUT: no downloads, no captures, no API writes. Your
  only writable files are attribution/scout/manifest-candidates-A.md and
  attribution/scout/close-scout-A.md (relative to /home/greenknight/
  ward44-model). Never git write; never rm/delete; no dollar spend figures;
  intermediates in /tmp only.
- Every item ends in a three-way verdict — vocabulary fixed by the charge:
  PROBED / SCOUT-BLOCKED / DECLARED-GAP. A silent skip is a gate FAIL.
  PROBED = verified id ON THE DOMAIN THAT SERVES IT via GET
  /api/views/<id>.json, plus: metadata field list (field presence from
  METADATA ONLY — sample rows omit all-null columns), count(*) hard value,
  PIN/address key fields named, ward-scope filter path named, capture-size
  estimate. count(*) and the filter path come from a $select=count(*)-style
  aggregate query with NO row fetch — that single live call is permitted
  under the read-only rule. SCOUT-BLOCKED = named blocker + attempt trail
  (<= 3 bounded attempts per item, then stop). DECLARED-GAP = the source
  cannot serve the item; the reason is measured, not assumed.
- Socrata catalog search is FEDERATED across portals: restrict any catalog
  search to the named host's domain. A catalog hit elsewhere proves nothing.
- MIRROR RULE: no principal-named entity sampling; no entity-name queries
  beyond what an item requires. Facts-only outputs; no characterization.
- On-disk context you must CITE, never re-derive
  (attribution/RETRIEVAL-SCOUT-TODO.md): ward universe 5,137 distinct pin10
  (5,230 rows); the stored owner-year / parcel-address source covers 5,133
  of those (4 absent); sales 35,985 rows (buyer_name/seller_name); BOR
  120,697 + Assessor 42,070 decision rows; TIF 5 boundaries + 18 projects;
  5,086 clusters; the mailing capture carries NAME strings only.
- Close file: close-scout-A.md with per-item verdicts, AMBIGUITIES, HANDOFF
  (paths + shas + item census). Incremental writes: append each item's
  verdict as it completes. Never stall; record and move on.

YOUR ITEMS:
- E1 MAILING-ADDRESS SUPPLEMENT — dataset 3723-97qp (Assessor Parcel
  Addresses), served by datacatalog.cookcountyil.gov (repo provenance:
  dossier-2e/slices/source_manifest.csv rows PRE-LOCK-PROBE-B / SLICE-B;
  the captured SLICE-B select took ONLY the *_name columns). Verify GET
  /api/views/3723-97qp.json on that host; confirm the on-disk field list
  (dossier-2e/reviews/judge-slices-stderr.log): the full mailing street
  columns exist — mail_address_full, mail_address_city_name,
  mail_address_state, mail_address_zipcode_1 (and the owner_address_*
  counterparts). State the select-list a later capture seat will need:
  pin, pin10, year, mail_address_full, mail_address_city_name,
  mail_address_state, mail_address_zipcode_1, owner_address_full,
  owner_address_city_name, owner_address_state, owner_address_zipcode_1.
  Record count(*) and the PIN key form (pin14 vs pin10 — the capture used
  substring(pin,1,10)).
- E2 LOBBYIST GIFTS — p9p7-vfqc (data.cityofchicago.org): verify on-host,
  field list (employer/recipient/amount/date-type fields), count(*), any
  ward or committee filter path.
- E3 BUSINESS LICENSES — candidate id uupf-x98q on
  data.cityofchicago.org: VERIFY the id on that host; field list (legal
  entity, license-holder individual, address columns, license status);
  count(*); ward filter path. If the id is wrong on that host, use the
  catalog search RESTRICTED to data.cityofchicago.org and name the correct
  id.
- E4 ZONING DOCKETS — Zoning Board of Appeals cases + zoning change
  requests (ids TO PROBE): discover via domain-filtered catalog search on
  data.cityofchicago.org; verify each candidate on the domain that serves
  it; field list (petitioner/applicant fields, PIN/address fields,
  status/outcome); count(*).
- E5 BUILDING PERMITS (full) — permits dataset(s) on
  data.cityofchicago.org (ids TO PROBE; we hold the WRECKING/DEMOLITION
  slice only): field list MUST be checked for permittee/applicant/owner
  name columns; count(*) and a size-gate estimate (county-wide row count).
Output files: attribution/scout/manifest-candidates-A.md then attribution/
scout/close-scout-A.md. Incremental writes per item.
