---
charge_id: CHARGE-ATTR-T13N-OWNERSHIP-v1
issued: 2026-11-26
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-26 approval of all three named
  T13M follow-up captures ("All three are approved"). This is charge 2 of
  3: the demolition-permit ownership census. STAGED — NOT DISPATCHED;
  dispatch awaits explicit principal order.
addressee seat: one analysis seat (single station; all inputs gated)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/

## PRIMARY OBJECTIVE
Turn MEMO-T13M's OPEN owner-cluster lens into a measured census: who
filed/carried the 653 wrecking permits (and the placed 512 subset), how
concentrated is that operator population, and do any operator names
match the gated donor/owner/lobbyist universes. Uses ONLY gated contact
fields — no new capture this charge; deed/grantee capture is declared
OPEN, not attempted.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv
   sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329
   (18,336 rows; contact_1_type/name, contact_2_type/name columns
   captured in T13A)
2. attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv
   sha256 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a
3. attribution/analysis/t13-demolition/ T13B outputs per wave-manifest
   (operator/contact census baseline; byte-unchanged)
4. attribution/analysis/owner-donor-bridge/ E20 name universes
   (donor / owner / lobbyist-client name lists as captured)

## ANALYSIS (pre-registration)
- analysis/t13n-ownership/:
  1. t13n-operator-census.csv: the 653 wrecking rows crossed with
     contact_1/contact_2 fields — distinct operator names (and
     contact-type labels), permit counts per name, share of 653 and of
     the placed 512; top-N concentration (top 1/3/5/10 operators'
     cumulative share) with denominators; blank-contact counts as their
     own class, never dropped.
  2. t13n-operator-by-precinct.csv: for the placed 512, operator ×
     precinct cross-tab (top operators only; rest aggregated), testing
     whether single operators drive the 44002/44016 concentration.
  3. t13n-name-match-census.csv: exact and declared-normalized name
     matching (case/punctuation normalization ONLY — the T13R rule
     set, declared before matching; no fuzzy matching) of operator
     names against the E20 donor/owner/lobbyist universes; matches
     counted per universe with the collision risk stated (common names
     are flagged, not asserted as identity).
  4. t13n-open-capture-spec.md: the declared spec for the deed/grantee
     capture that would upgrade name matches to parcel-level identity —
     a proposal artifact only; no capture executes under this charge.
- NAME-MATCH LAW: a name match is a LEAD, never an identity; the memo-
  class output states match counts, never "the same person".

## ACCEPTANCE (falsifier each)
- [ ] Independent pass reproduces every table with 0 mismatches.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Operator census sums reconcile to 653 (and 512 on the placed
      basis) with blank-contact classes counted. FALSIFIER: a gap.
- [ ] Every name match carries its universe, its normalization path,
      and its collision flag. FALSIFIER: an unflagged common-name hit.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 70. No new capture; no edit to any parent artifact.

## DEFECT LEDGER
1. contact fields are free-text (T13B defect 2 stands): name variants,
   LLC suffixes, and agent-vs-owner ambiguity are the defect class;
   census rules only, register-style, no identity assertions.
2. permit applicant ≠ property owner: the census measures WHO FILED;
   ownership claims require the deed/grantee capture named OPEN.
3. Common-name collision (Smith/LLC-name shapes) is numerically
   invisible if unflagged — every match row carries a collision flag.
