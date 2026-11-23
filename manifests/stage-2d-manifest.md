# STAGE 2d MANIFEST — BCH per-precinct Yes/No via BoE results form (locked 2026-11-23)

## Context
BCH (Mar 2024) precinct-level Yes/No is absent from every bulk machine source (scout +
2b confirmed). The BoE Drupal results template accepts POST with contest/ward/precinct.
2024 nonpartisan results page: https://chicagoelections.gov/elections/results/208
(scout confirmed the template's form fields on the 2026 twin; /208 itself was not POSTed).

## Method
1. First probe: GET /elections/results/208 via the Wayback-accessible route or the
   app host (app.chicagoelections.gov mirrors chicagoelections.gov documents; try both
   hosts). If HTML pages 403 to curl, use the exact headers a browser sends (User-Agent,
   Accept); record what works. DO NOT use headless browser tooling.
2. Discover the form's real field values for the BCH contest on that page (option values
   of the contest select). Record them verbatim in the census.
3. Submit POST for ward=44, each precinct 1..21 (form's precinct values may be zero-padded
   strings — use exactly the option values the page provides).
4. Parse the returned table per precinct: Yes votes, No votes, registered, ballots.
5. CROSS-CHECK (mandatory): sum over 21 precincts and compare with ward-44 BCH totals
   IF the page exposes a ward-level view; also sanity-bound Yes+No <= ballots, and
   ballots <= registered per precinct (W44 has no known reg<ballots anomaly in 2024 —
   if found, report verbatim, do not adjust).
6. Output tables/bch_2024_w44_post.csv:
   ward,precinct,ward_precinct,registered,ballots,yes,no
   Merge/update the existing tables/bch_2024_precincts.csv turnout columns? NO —
   write the new file; reconciling the two turnout sources is a Stage 7 fold decision.

## Acceptance
- 21/21 precinct rows with yes/no populated (or per-precinct NOT-AVAILABLE declared with
  the exact response evidence — never inferred)
- cross-check result reported verbatim
- deliverables/S2d-census.md: working request recipe (method + headers + one full example
  POST round-trip), per-precinct table, sha256 of CSV, deviations
- close marker: last line `S2D-OK`

## Fallback (if POST path fails after honest attempts)
Record the failure trail; the Treasurer Tableau route (public.tableau.com views from
S2-scout §8) is the named fallback — attempt ONLY its documented download endpoints;
no screen-scraping. If both fail, declare GAP: BCH precinct-level unavailable from
public machine sources; model proceeds with citywide + ward-turnout signal only.

## ABSORBED OBLIGATION (Stage 3 closed-by-absorption, ledger 2026-11-23)
Charter Stage 3 (ballot measures) was absorbed into Stage 2/2c (same source file).
Its surviving obligation is re-homed HERE: retrieve and file the official full
ballot-question text for all five 2026 measures + BCH, from the proclamations/
referendum pages, and confirm each nickname mapping (vacant-property charge = 208
Land Owners; ICE-cost = 206 Midway Blitz; gunshot = 204; school-funding surcharge
= 207; IL surcharge advisory = 203; BCH = Mar 2024 transfer tax). Record verbatim
question texts in deliverables/S2d-census.md under a "QUESTION TEXT" section.
