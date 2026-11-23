# BRIEF — W44 STAGE 6 SCOUT (READ-ONLY, DOWNLOADS NOTHING)

You are a discovery scout for the INSTITUTIONS layer of Ward 44 (Lakeview):
organized civil-society entities that operate in or for the ward. Download no
bulk data. Write only to /home/greenknight/ward44-model/deliverables/S6-scout.md.

## Scope (public directory only — names, URLs, boundaries, one-line descriptions)
1. Residential neighborhood associations: verify the Lakeview Citizens' Council
   branch network (Master Plan named: Belmont Harbor, Central Lake View, East Lake
   View, Hawthorne, Hamlin Park, South East Lake View, South Lakeview, Southport,
   Sheil Park, Triangle, West Lakeview, West DePaul). For EACH: is it alive?
   URL live (probe 200)? stated boundary description (quote verbatim)?
2. Business/commercial: Northalsted Business Alliance, Southport Corridor/
   Southport Neighbors, Central Lake View Chamber (if exists), Wrigleyville groups.
3. Issue organizations with ward presence: tenant unions, urbanist groups
   (Lakeview Urbanists — note the candidate co-founded it, DISCLOSED ASSET),
   Active Transportation Alliance (citywide, ward-active), DSA chapters.
4. Institutional anchors: ward-serving CPS schools (LSCs exist but no member
   data), public library branches, park advisory councils (Guenther, Lake View
   Park etc.), churches with community programs.
5. Ward office / 44th Ward constituent structures (public-facing only).

## Method
- Web probes via curl (HEAD or small GET). For sites that 403 curl, note them
  and use search-engine result snippets as evidence, marked INFERRED-FROM-SERPS.
- For each org: name, URL, HTTP status, boundary/coverage description (verbatim
  where possible), one-line function, and CONFIRMED / GAP / INFERRED status.
- Boundaries quoted verbatim are the deliverable's core value — they get mapped
  against precincts later.
- Off-list finds: one line each. No member lists, no donor data, no private info.

## Deliverable
deliverables/S6-scout.md — grouped by the five categories, per-org records,
then a summary table. Close: last line `S6-SCOUT-OK`. Max ~60 turns. No cleanup.
