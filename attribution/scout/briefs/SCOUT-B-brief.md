DISPATCH — SCOUT-B (session-driven browser probes; deepseek-v4.1-flash, cap
36). Load discipline: these are fragile session sources — bounded attempts,
trail recorded for every step; if a page blocks, follow
blocked-page-recovery patterns (alternate paths/UA), never hammering.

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
Output: attribution/scout/manifest-candidates-B.md (per-item verdict +
step-by-step access path — S-A4 requires a path a capture seat can follow
without rediscovery) then attribution/scout/close-scout-B.md (per-item
status, AMBIGUITIES, HANDOFF). Incremental writes per item.
