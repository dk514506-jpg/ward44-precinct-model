---
charge_id: CHARGE-ATTR-T13R-PINPLACEMENT-v1
issued: 2026-11-26
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-26 authorization to author the
  placement-gap follow-up after T13B close, including reversal of the T13
  ruling "coordinate/address inference deliberately not used" via a
  deterministic address→PIN crosswalk (no coordinate/geocode inference).
  STAGED — NOT DISPATCHED.
addressee seat: one capture seat + one analysis seat (sequential pipeline)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/

## PRIMARY OBJECTIVE
Close (or bound) the T13B placement gap: 650 of 653 ward-44 wrecking
permit-type rows carry no PIN10 token and are UNPLACED, so precinct-year
wrecking share rests on 3 placed permits. Place the token-less wrecking
rows deterministically against the stage-8 parcel universe via the
Assessor parcel-address bridge; every unplaced row stays UNPLACED.

## FROZEN REFERENCE INPUTS (verify sha FIRST ACTION of each seat)
1. attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv
   sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329
   (18,336 rows; the T13B analysis corpus)
2. tables/w44_parcels_stage8.csv (5,230 rows; pin10 universe and
   ward_precinct placement target) — record sha at close.
3. T13B outputs under analysis/t13-demolition/ per
   analysis/wave-manifest.csv rows T13B-* — authoritative baseline
   (t13-placement-census.csv sha c3edbd6c84fef5db2144553d53bd9064367309f0743707d31d7ff5a2e1820300).

## CAPTURE SPEC (pre-registration in the charge per standing law)
- Endpoint: https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv
  (Assessor - Parcel Addresses; situs + mailing addresses of Cook County
  parcels, pin10 field included).
- FILTER: pin10 IN (stage-8 pin10 universe from w44_parcels_stage8.csv,
  5,230 values, chunked $where IN queries ~200 per chunk). The full
  countywide table is NOT captured (size gate stands).
- COLUMNS: pin, pin10, tax_year, property_address, property_city,
  property_state, property_zip.
- MULTIPLE TAX YEARS: if the endpoint returns multiple rows per pin10
  across tax_year, keep the latest tax_year per pin10 and count the
  superseded rows; never silently dedupe.
- Chunk pattern: chunk log before each capture (E1/E13/T13 precedent);
  two-source row count vs a $select=count(*) probe on the same $where.
- FROZEN OUTPUT: attribution/captures/assessor-parcel-addresses-v1/
  parcel-addresses-stage8.csv with sha recorded in the close.

## ANALYSIS (after capture gates)
- analysis/t13r-pin-placement/:
  1. Address normalization RULES, declared before matching: case-fold,
     strip unit designators (#, APT, UNIT and suffix), strip punctuation,
     expand directionals only per a declared lookup table, street-name
     suffix canonicalization per the same table. No fuzzy matching; no
     geocoding; no coordinate inference. A row matching >1 distinct
     pin10 = AMBIGUOUS, counted, not placed.
  2. Match the 650 token-less wrecking permit-type rows (and the
     description-keyword-only demolition slice, reported separately) to
     the bridge on normalized property_address → pin10 → ward_precinct.
  3. Report: match-rate census (placed / no-address-token /
     address-no-bridge-hit / ambiguous), updated precinct-year wrecking
     share table, and a delta table vs the T13B 3-permit baseline.
  4. Census-only pass over the 1,736 UNPLACED-PIN10-NOT-IN-STAGE8 class:
     how many bridge to a stage-8 pin via property_address (declared
     contradiction count), no reclassification without the same rules.
- T13B outputs remain byte-unchanged and authoritative; T13R outputs are
  an addendum layer and must label themselves as such.

## ACCEPTANCE (falsifier each)
- [ ] Two-source row count equal or delta DECLARED with diagnosis.
      FALSIFIER: silent count mismatch.
- [ ] Independent pandas pass reproduces the match-rate census and the
      placed-row set with 0 mismatches.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] No row placed by fuzzy/geocode/coordinate inference; every placed
      row traces to an exact normalized-address hit. FALSIFIER: any
      placed row whose match fails an exact-string replay.
- [ ] AMBIGUOUS and UNPLACED rows counted, never dropped. FALSIFIER:
      placed + ambiguous + unplaced != census total.

## PINS — token/cost discipline (standing, from TOKEN-COST-PINS.md)
1. METERING: every checkpoint line logs `T1 turns=<n>/<cap> proj=<peak>`
   where proj = turns_used/turns_elapsed extrapolated; projection > cap
   forces write-first completion (append remaining sections, close,
   stop) — no silent breach, no mid-air scope expansion.
2. READ-ORDERING: read index/manifest artifacts FIRST (wave-manifest.csv,
   close-t13B-analysis.md headers, source manifests); NEVER load a raw
   corpus where the index answers the question; register.csv (1,037MB,
   disk-only) is grep/row-ref access only, never a full read. Never
   re-read a file the seat has already read this run.
3. BATCHING: batch shell commands (one call, multiple greps/passes);
   never spend a turn on a single wc/sha that could ride an existing
   batch.
4. WRITE-FIRST: deliverable skeleton written first action, sections
   appended as completed, completion marker last — a cap death then
   leaves salvage.
5. TIERING: assigned seat model is the cheapest tier that can carry the
   leg (flash tiers for capture/analysis); advisory/judge passes route
   to the Nous FREE lane only with principal approval; routers barred
   from attribution-gated seats.
6. COST ACCOUNTING: sessions PERSISTED (no --no-session) on every
   metered seat; `usage.costUsd` from the session ledger recorded in the
   close and ledger.md — estimated cost is an authoring defect.
7. CONTINUATION OVER RE-DISPATCH: a cap death with artifacts at disk
   gets a micro-continuation scoped to the missing sections only —
   never a full re-run, never a re-submission of data already fetched.

## NON-GOALS
No countywide bulk download; no geocoding or coordinate-based placement;
no out-of-ward permit capture; no reclassification of T13B outputs; no
inference language beyond placement facts.

## DEFECT LEDGER
1. RULING CHANGE IS EXPLICIT: T13B ruled address inference out; this
   charge reverses that ruling only for exact-normalized-address joins
   against a captured Assessor bridge — scope-cited above. Any broader
   inference is out of scope without new principal authorization.
2. Address normalization is the defect class: the declared lookup tables
   (directionals, suffixes, unit designators) bound the transform; any
   row whose normalization is not covered by the tables stays UNPLACED.
3. Assessor addresses are situs/mailing snapshots — a demolition may
   post-date or pre-date the address record; year-of-address is NOT
   asserted anywhere, and the delta table must carry this caveat.
4. pin10 collision inside stage-8 (multiple precincts per pin10): the
   3-placed baseline already carries this class; count collisions, do
   not split.
