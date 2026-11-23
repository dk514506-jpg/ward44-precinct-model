# BRIEF — W44-S1: Precinct election returns + ballot-measure returns, Ward 44 (Chicago)

## Objective
Retrieve, download, and certify the raw precinct-level election data needed for the Ward 44 electoral model. You are a data-retrieval seat. You do NOT analyze, model, or editorialize. You download real files, hash them, document them, and report gaps honestly.

## Workspace
- Working dir: /home/greenknight/ward44-model
- Raw files go to: /home/greenknight/ward44-model/raw/
- Your deliverable: /home/greenknight/ward44-model/deliverables/S1-census.md
- Use scratch downloads under /home/greenknight/ward44-model/raw/ only.

## What to retrieve (each item: download the actual file, or record GAP with the exact search trail)

### A. Precinct shapefile / crosswalk
1. Current (2022 remap) precinct boundaries for Chicago — Chicago Data Portal (data.cityofchicago.org) precinct shapefile dataset. Download shapefile/GeoJSON.
2. A crosswalk old-precinct → new-precinct if one exists (search Chicago Board of Elections / data portal). If none exists, record GAP.

### B. Election returns, Ward 44 precincts
3. 2023 municipal general (Feb 28, 2023): aldermanic 44th ward + mayoral, precinct-level. Source: Chicago Board of Elections (chicagoelections.gov) results files or Cook County Clerk.
4. 2023 mayoral runoff (Apr 2023), precinct-level.
5. 2019 municipal: aldermanic 44 (Tunney races) + mayoral precinct-level — NOTE: 2019 predates the remap; download anyway if available, flag legacy-geography.
6. 2020 and 2024 general election presidential returns at Chicago precinct level (Cook County Clerk results database: cookcountyclerkil.gov election results/data pages).

### C. Ballot measures (precinct-level Yes/No), the core signal set
7. Bring Chicago Home referendum, March 19 2024 (Ballot Question 1, real estate transfer tax amendment). Precinct-level Yes/No.
8. 2024 income tax advisory question (same 2024 ballots), precinct-level.
9. Nov 2026 general: vacant-property charge to fund public schools — precinct Yes/No.
10. Nov 2026 general: measure on pursuing financial compensation from ICE — precinct Yes/No.
11. Nov 2026 general: gunshot detection technology measure — precinct Yes/No.
12. Nov 2026 general: millionaire income tax surcharge to fund public schools — precinct Yes/No.
13. Nov 2026 general: Illinois millionaire income tax surcharge advisory question — precinct Yes/No.

## Method
- Use curl/wget. Chicago Data Portal has Socrata APIs. Cook County Clerk publishes CSV/text results downloads. Illinois State Board of Elections (elections.il.gov) has precinct results too.
- A search endpoint you can curl: https://html.duckduckgo.com/html/?q=<urlencoded query> works without JS.
- For each dataset: save raw file under raw/ with a descriptive name; compute sha256sum; record source URL, retrieval date, file size, and (for tabular data) row count and ward-44 row count.
- Do not fabricate any number. If precinct-level data for an item does not exist publicly, write `GAP: <what was searched, where>` and move on.

## Acceptance (self-check before writing your report)
- [ ] raw/ contains an actual downloaded file (or a dated GAP entry) for every item 1–13
- [ ] S1-census.md lists per item: source URL, retrieval date, sha256, size, row count
- [ ] sha256sums reproducible: `sha256sum raw/*` matches the census table
- [ ] No estimated/inferred values anywhere; gaps declared, never backfilled

## Close
Append `S1-OK` as the last line of S1-census.md only when the census is complete. Report cost honestly if asked; never estimate.
