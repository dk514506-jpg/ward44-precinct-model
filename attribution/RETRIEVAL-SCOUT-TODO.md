# RETRIEVAL SCOUT TODO — attribution wave (Seat E precursor)
Written: 2026-11-24. Orchestrator: Silvey. Status: TODO LIST ONLY — nothing
staged as a charge yet; authoring a charge NEVER launches (standing law
2026-11-24). Scout is READ-ONLY discovery: probe, verify, manifest candidate —
no downloads, no captures. Per the MIRROR RULE and roster-uniformity law, no
item below may sample by principal-named entity strings; every probe ranges
over the full universe.

## Context: what is ALREADY on disk (scout cites, never re-probes)
- Owner-year table (owner_name + mail_name NAMES only, 1999-2026, 5,133 PINs).
- Clusters by exact mail NAME / exact owner name (5,086).
- Sales with buyer_name/seller_name (35,985). PTAX-203 + additional buyers
  (9,607). Tax-sale buyers (209). Demolitions ONLY as the permit slice (2,010).
- BOR decisions + practitioner fields (270 firms), Assessor agent layer.
- TIF: 5 boundaries + 18 projects. Census leg. 16 news ties (dossier Phase C).
- KNOWN GAP: the mailing capture carries NAME strings, not full mailing
  STREET ADDRESS columns — address-level clustering is currently
  unperformable (the skill's own warning, confirmed by the captured header).

## TODO items for the scout charge (each = probe + manifest candidate)

| # | item | source | probe target | why |
|---|---|---|---|---|
| E1 | MAILING-ADDRESS SUPPLEMENT | Socrata 3723-97qp (Assessor Parcel Addresses) | /api/views field list: does it carry full mailing STREET address fields (not just *_name)? row count, pin-key form | Upgrades the strongest shell-link mechanism from name-level to ADDRESS-level clustering; the single highest-value fix |
| E2 | LOBBYIST GIFTS | Socrata p9p7-vfqc (data.cityofchicago.org) | /api/views on the named host; field list; count(*) | The organized-money lane: registered lobbyist gifts to aldermanic committees; distinct evidence class from individual donations |
| E3 | BUSINESS LICENSES | Chicago BACP licenses (candidate id uupf-x98q — VERIFY, never memory-guess) | /api/views field list: legal entity, license-holder individual, address columns; ward scope | Licenses link INDIVIDUALS to ENTITIES operating at addresses — a registry-grade shell link |
| E4 | ZONING DOCKETS | Zoning Board of Appeals cases + zoning change requests (candidate ids TO PROBE) | /api/views metadata: petitioner/applicant fields, PIN/address fields, status/outcome | Zoning changes run through the alderman; petitioners are named — the official-act association channel |
| E5 | BUILDING PERMITS (full) | Chicago permits dataset (candidate id TO PROBE; we hold the WRECKING/DEMOLITION slice only) | /api/views: permittee/applicant/owner fields; size gate | Which owners pull permits, and when — construction activity by portfolio |
| E6 | TIF REDEVELOPMENT AGREEMENTS | City Clerk document search / Legistar / data portal | access path + name fields for developers | TIF agreements name developers; joinable against clusters and roster |
| E7 | LEGISTAR OFFICIAL RECORD | chicago.legistar.com | session-driven access probe: ordinance list for the sitting alderman, zoning docket, committee memberships; assess bulk feasibility (Legistar exposes a JSON API on some installs — probe) | The strongest association evidence class: recorded official acts naming PINs/addresses |
| E8 | CRS DEED/TRUST CHAINS | crs.cookcountyclerkil.gov (probe-verified free tier) | re-verify session flow; trust-number search path; per-PIN summary cadence | Transfer chains + land-trust numbers — the only route through trust opacity |
| E9 | ENTITY REGISTRY ALTERNATIVES | IL SOS (declared 403 gap) + OpenCorporates free API + BACP as proxy | availability probe each; record status | Officers/managers/registered agents name principals behind LLCs |
| E10 | COURT DOCKETS | Cook County Circuit Court case search (public, free) | access probe: name-search feasibility, case-type filters | Court filings name LLC principals under oath (evictions, foreclosures, contract disputes) — the strongest voluntary disclosure |
| E11 | NEWS TIER EXPANSION | Block Club / Sun-Times / Connect CRE (blogwatcher/RSS) | feed availability only | Optional, verbatim-quote tier; never characterization |

## Scout-charge sizing sketch (for the authoring step, NOT yet a charge)
- Socrata probes (E1-E5): one seat, ~20-25 turns — /api/views metadata only,
  per the field-presence-from-metadata rule (never $limit=1 samples).
- Session probes (E6, E7, E8, E10): browser-tool work, ~25-36 turns — these need
  the blocked-page-recovery skill loaded.
- E9, E11: ~10-15 turns.
- OUT: manifest candidates with verified ids-on-own-domain, expected schema,
  count(*) hard values, and a per-item PROBED / SCOUT-BLOCKED / DECLARED-GAP
  verdict. Missing an item is fine if declared; silent skips are not.
- Skip rules: any probe whose source cannot be verified on its own domain is
  recorded federated-catalog-suspect and excluded from manifest candidacy.
