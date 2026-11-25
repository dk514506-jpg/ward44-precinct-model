DISPATCH — SCOUT-B (session-driven browser probes; deepseek-v4.1-flash, cap
36). Load discipline: these are fragile session sources — if a page blocks,
follow blocked-page-recovery patterns (alternate paths/UA), never hammering.

SHARED RULES (verbatim):
- You are a READ-ONLY SCOUT: no downloads, no captures, no API writes. Your
  only writable files are attribution/scout/manifest-candidates-B.md and
  attribution/scout/close-scout-B.md (relative to /home/greenknight/
  ward44-model). Never git write; never rm/delete; no dollar spend figures;
  intermediates in /tmp only.
- Every item ends in a three-way verdict — vocabulary fixed by the charge:
  PROBED / SCOUT-BLOCKED / DECLARED-GAP. A silent skip is a gate FAIL.
  SCOUT-BLOCKED = named blocker + attempt trail (<= 3 bounded attempts per
  item, then stop). DECLARED-GAP = the source cannot serve the item; the
  reason is measured, not assumed.
- Access-path discipline (acceptance S-A4): every PROBED session item
  records the working access path step-by-step (exact URL forms, form
  fields, session/token handling) sufficient for a later capture seat to
  follow WITHOUT rediscovery. "It works" without the path is a gate FAIL.
- MIRROR RULE: no principal-named entity sampling; no entity-name queries
  beyond what an item requires. Facts-only outputs; no characterization.
- On-disk context you must CITE, never re-derive
  (attribution/RETRIEVAL-SCOUT-TODO.md): ward universe 5,137 distinct pin10
  (5,230 rows); the stored owner-year / parcel-address source covers 5,133
  of those (4 absent); sales 35,985 rows (buyer_name/seller_name); BOR
  120,697 + Assessor 42,070 decision rows; TIF 5 boundaries + 18 projects;
  5,086 clusters.
- Close file: close-scout-B.md with per-item verdicts, AMBIGUITIES, HANDOFF
  (paths + shas + item census). Incremental writes: append each item's
  verdict as it completes. Never stall; record and move on.

YOUR ITEMS:
- E6 TIF REDEVELOPMENT AGREEMENTS — City Clerk document search and/or the
  Legistar matter search: probe the access path for redevelopment/
  agreement documents; locate developer/vendor name fields and any
  PIN/address references; assess whether a captured list of agreements
  (title + document link + date) is feasible without downloads in the
  capture phase. Same access-path discipline as E7 (S-A4).
- E7 LEGISTAR OFFICIAL RECORD — chicago.legistar.com: establish the working
  access path step-by-step (search UI vs the JSON endpoints some Legistar
  installs expose — probe /api/ paths and Legislation.aspx forms); locate
  the sitting alderman's introduced-legislation list, zoning docket, and
  committee memberships; assess whether ordinances text carries
  PIN/address references and whether bulk pagination is feasible. Record
  the exact URL forms + any session/token handling.
- E8 CRS DEED/TRUST CHAINS — crs.cookcountyclerkil.gov (probe-verified free
  tier: single inputField + anti-forgery token, no bot wall): re-verify the
  session flow works; probe the trust-number search path; probe a per-PIN
  summary query; document the cadence limits and what a capture seat would
  need (form fields, token refresh behavior).
- E10 COURT DOCKETS — Cook County Circuit Court public case search: probe
  the access path (portal URL, search form, name-search availability,
  case-type filters, any bot protection). Assess name-search feasibility
  for entity strings and whether results expose party names without
  payment.
Output files: attribution/scout/manifest-candidates-B.md (per-item verdict +
step-by-step access path — S-A4 requires a path a capture seat can follow
without rediscovery) then attribution/scout/close-scout-B.md (per-item
status, AMBIGUITIES, HANDOFF). Incremental writes per item.
