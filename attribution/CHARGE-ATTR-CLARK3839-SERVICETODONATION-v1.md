---
charge_id: CHARGE-ATTR-CLARK3839-SERVICETODONATION-v1
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-25: investigate the Clark St Apts LLC
  sequence at 3839 N Clark St (purchase → permitting → demolition → donations
  to Bennett Lawson) as a test of the SERVICE-THEN-GIVE fundraising-strategy
  hypothesis. FRAMING IS FIXED BY THE PRINCIPAL: the hypothesis is
  GRATITUDE/RECIPROCITY-AS-STRATEGY (the owner donated in appreciation for
  time and attention — exemplary of a servicing-the-business-community
  fundraising model, and of a priorities difference vs Kalen Luciano). The
  charge investigates the TIMELINE and the DONATION RECORD as facts; it
  explicitly does NOT frame any illegality. STAGED — NOT DISPATCHED.
addressee seat: one capture+dossier seat (browser lane capable)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/clark3839/

## PRIMARY OBJECTIVE
Establish the measured timeline for 3839 N Clark St (purchase deed, permits
incl. any wrecking/demolition, occupancy outcome) and the measured donation
record of its owner(s) (entity + principal names) to Bennett Lawson's
committee (and neighbor-committee baseline), then test the stated hypothesis:
donation follows completed service. Output: analysis/clark3839/ dossier +
timeline table.

## MEASURED BASELINE (orchestrator 2026-11-25, at disk)
- 'Clark St Apts LLC' has ZERO hits in: linkage graph nodes/edges, names
  register index, e5 permits (ward-44-filtered), D2-38699 contributor table,
  all captured D2 receipt texts. The owner's donations are NOT in the
  captured corpus — this thread requires NEW CAPTURE (declared, not guessed).
- 3839 N Clark St is OUTSIDE Ward 44 (Uptown; 2023-remap Ward 46) — out-of-
  ward servicing is itself part of the hypothesis, not a defect. The ward-44
  e5 capture correctly contains no rows for it; do not treat absence as
  evidence.
- e5-permits-ward44.csv contains 805 WRECKING/DEMOLITION rows in-ward, for
  in-ward contrast later (not required by this charge).

## OWNER IDENTITY: RESOLVED (gated 2026-11-25, entity-resolution-clark.md)
- 3839/3841 N Clark owner = CLARK APARTMENTS LLC = CLARK APTS LLC, same
  holding; principals ROBERT & JOHN MANGAN via the 2018 city lobbyist
  registration "CLARK APARTMENTS LLC C/O ROBERT & JOHN MANGAN" (1607 W
  Waveland) — OFFICIAL-FILING-CARE-OF tier; build family of 10 registrations
  (Wellington/Wrigley/Paulina Flats/4646 Damen/3720 Ashland/Mangan
  Builders); Northside Properties LLC = management/leasing arm (same
  address; ARO phone match).
- Captured donation record (provisional, from D2 text corpus — seat certifies
  full-period): John Mangan $1,000 (2022-09-13); John $500 + Robert $500
  (2022-09-28); John W $250 (2022-10-28); Robert Mangan $1,000
  (2026-06-23, employer Mangan Builders Inc, occupation Property Manager).
  Sequence: purchase 2016 → demolition/ZBA 2019 → new construction 2020 →
  donations begin 2022 → recurring through 2026. The hypothesis test below
  is therefore CONFIRMED-SHAPE pending full-period certification; the seat
  must still sweep ALL filing periods for every Mangan variant
  (MANGAN, ROBERT/JOHN/JOHN W; entity principals; Northside Properties) so
  the record is complete rather than windowed.
- Cross-thread note: Mangan Builders / the Mangan family are REGISTERED
  CITY LOBBYIST CLIENTS (10 registrations) — the service-then-give pattern
  here runs through a lobbying relationship as well as permits. The Blue
  Raven dossier (CHARGE-ATTR-BLUERAVEN-v1) and this dossier are distinct
  threads; no entity overlap observed so far (Blue Raven = 0 hits in
  Mangan contexts — re-verify during the sweep).

## CAPTURE SPEC (declared in charge; seat executes exactly this)
1. CITY PERMITS (county-wide, ydr8-5enu): filter street_number=3839 AND
   street_name='CLARK ST' AND street_direction='N' — full history, all
   permit types, contact names. Small, address-scoped; NOT the bulk slice.
   (The in-ward e5 capture correctly has none of this — out-of-ward parcel.)
2. CRS DEED/TRUST CHAIN (E8 recipe documented in scout manifest): FullSearch/
   AddressSearch for 3839 N Clark + ResultByPin; grantor/grantee + deed dates
   for the purchase; pin free, images NOT required. Cadence-limited per the
   E8 rules (cookie-jar + __RequestVerificationToken recipe).
3. ISBE D2 (campaign side): committee 38699 receipt schedules for the periods
   AFTER the demolition date (from capture 1) — the D2-EXTRACT
   contributor table (2cf8030f978cffef, Q2+Q3 2026, 187 rows) covers only
   those two quarters; pull the filing-index pdf/txt for the surrounding
   periods and search for the owner entity AND principal names as
   contributors. Out-of-window filings enumerated in the filing index first
   (count-then-build).
4. OWNER IDENTITY: from the deed chain (capture 2) — LLC name and principal;
   cross-check against OpenCorporates IL lookup for the entity's filing
   agent/officers (T11 lane rules; ≤5 requests; NO-COVERAGE allowed).

## HYPOTHESIS TEST (facts, then structure)
- Timeline table: purchase date → permit dates → demolition/completion dates
  → each donation (date, amount, recipient, donor-as-filed).
- Test outcome vocabulary: DONATION-PRECEDES-SERVICE / DONATION-FOLLOWS-
  SERVICE / NO-DONATION-FOUND / INDETERMINATE. No causal or ethical language
  beyond the principal's fixed framing; the interpretation (fundraising
  strategy; priorities contrast) belongs to the principal/orchestrator, and
  the dossier's analysis section cites the framing as PRINCIPAL-SET.
- Baseline for contrast: whether OTHER out-of-ward service recipients
  (as evidenced in captured D2 contributor rows with non-44 addresses)
  show the same give-after-service pattern — if the corpus supports a
  second example, report it; if not, declare the single-case status.

## ACCEPTANCE (falsifier each)
- [ ] Timeline table with every date traceable to a fetched row (url/row ref
      in the dossier). FALSIFIER: any date without provenance.
- [ ] Donation record states exactly what was found and what was searched
      (committee, periods, name variants); NO-DONATION-FOUND is an honest
      outcome, never backfilled. FALSIFIER: a donation asserted without a
      filing row.
- [ ] Capture counts two-sourced where the surface allows (CRS doc count,
      permit count). FALSIFIER: single-source counts presented as verified.
- [ ] Framing section quotes the principal's fixed framing verbatim; no
      illegality language anywhere. FALSIFIER: any such language.
- [ ] Determinism byte-identical for parsed outputs (network captures carry
      fetch-date + source sha in the manifest).

## PINS — token/cost discipline (standing, from TOKEN-COST-PINS.md)
1. METERING: every checkpoint line logs `T1 turns=<n>/<cap> proj=<peak>` where
   proj = turns_used/turns_elapsed extrapolated; projection > cap forces
   write-first completion (append remaining sections, close, stop) — no
   silent breach, no mid-air scope expansion.
2. READ-ORDERING: read index/manifest artifacts FIRST
   (wave-manifest.csv, register-index.csv, source manifests, close-report
   headers); NEVER load a raw corpus where the index answers the question —
   register.csv (1,037MB, disk-only) is grep/row-ref access only, never a
   full read. Never re-read a file the seat has already read this run.
3. BATCHING: batch shell commands (one call, multiple greps/passes); never
   spend a turn on a single wc/sha that could ride an existing batch.
4. WRITE-FIRST: deliverable skeleton written first action, sections appended
   as completed, completion marker last — a cap death then leaves salvage.
5. TIERING: assigned seat model is the cheapest tier that can carry the leg
   (flash tiers for capture/analysis); advisory/judge passes route to the
   Nous FREE lane only with principal approval; routers barred from
   attribution-gated seats.
6. COST ACCOUNTING: sessions PERSISTED (no --no-session) on every metered
   seat; `usage.costUsd` from the session ledger recorded in the close and
   ledger.md — estimated cost is an authoring defect.
7. CONTINUATION OVER RE-DISPATCH: a cap death with artifacts at disk gets a
   micro-continuation scoped to the missing sections only — never a full
   re-run, never a re-submission of data already fetched.
## NON-GOALS
No bulk captures; no other addresses beyond the 3839 N Clark parcel and its
immediate deed-chain parcels; no ward-44-resident analysis; no editorial
strategy memo (orchestrator/principal lane).

## DEFECT LEDGER
1. Owner-name variants risk — carry every variant separately until the deed
   chain resolves the exact entity string (RECIPIENT-LAWSON precedent).
2. ISBE D2 receipt availability outside captured windows is UNMEASURED —
   the filing index census bounds it; anything un-retrievable is
   DECLARED-GAP with path, never silent.
3. CRS cadence limits — the seat must stop on cadence refusal and declare
   partial, not retry-storm.
4. Demolition may have been permitted under a prior owner — the timeline
   must separate DEED-date ownership from PERMIT-dated action.
