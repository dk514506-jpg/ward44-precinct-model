---
charge_id: CHARGE-ATTR-T13F2-FLIPPERS-v1
issued: 2026-11-26
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-26 direction to dig into the flip
  market ("Let's dig into the flip market some more... author a charge
  digging into the flippers"). STAGED — NOT DISPATCHED; dispatch awaits
  explicit principal order.
addressee seat: one analysis seat (single station; NO network fetches)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/

## PRIMARY OBJECTIVE
Characterize the flip market on the Wave-1 demolished parcels: who the
flippers are (one-off vs recurring), whether a small set of buyers
dominates the flip activity, what margins the pairs show where
consideration is recorded, where demolition sits inside each flip
(bought, demolished, then sold?), and whether flipper names match the
gated donor/owner/lobbyist/operator universes (LEADS ONLY).

## NO-FETCH LAW
Zero network requests. Everything derives from the already-captured
T13D deed corpus and the gated universes. A PROBE-FETCH is a gate FAIL
(the session ledger is audited for source-host requests at the gate);
unanswerable questions are declared OPEN with the named fetch.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/analysis/t13dc-deed-chain/t13dc-flip-census.csv
   sha256 4771ca49b55b776d6f2f206c0c20d6fc8dce7e069c333aaac1b0785c53a47c4b
   (192 qualifying flip pairs over 87 parcels, seller→buyer pairs)
2. attribution/analysis/t13dc-deed-chain/t13dc-pin-chains.csv
   sha256 76bc1a9b1d2ead2778d7ba697cbf88f9ceae3d52cf8ebadc61b35120aed43cc3
   (650 chain links with dates/classes/completeness labels)
3. attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
   sha256 b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697
   (consideration amounts where recorded)
4. attribution/analysis/t13n-ownership/t13n-normalization-rules.csv
   sha256 1489c1a2fd5797bf77d7966a3cc2b4d95b04c3a3d75f4d9fdcc21b9c32e25b83
   (NAME-NORM v1, applied verbatim)
5. The E20 universe files as enumerated in the INPUT GATES table of
   attribution/captures/crs-deeds-wrecking-v1/close-T13D-deeds.md
   (donor / owner / lobbyist-client, each by path + sha recorded
   there; the seat records the three paths + shas in its gate check
   before any computation and stops on mismatch)
6. attribution/analysis/t13n-ownership/t13n-operator-census-normalized-basis.csv
   sha256 16f94f10d7072ef1f9d80eb2d8113c6a6a0cb9ad39d497ad69d7ba85aa33a055
   (operator universe for the flipper-vs-operator cross-check)
7. attribution/analysis/t13dc-deed-chain/close-T13DC-deedchain.md
   (declared conventions governing chain grain and flags)

## ANALYSIS (pre-registration)
- analysis/t13f2-flippers/:
  1. t13f2-flip-pairs.csv: the 192 pairs enriched per pair — parcel,
     d1/d2 doc numbers and recorded dates carried verbatim from the
     flip census, window days = carried days_between cross-checked
     against recomputed calendar-day d2_recorded_date −
     d1_recorded_date (FALSIFIER on any mismatch), seller =
     seller_overlap_names carried verbatim (split on ";" only inside
     the seller-side attribution view per the decision rule),
     buyer (d2 grantee cell, split on ";" into normalized names),
     d1/d2 consideration joined from t13dc-pin-chains.consideration
     via (pin10, d1_doc_number) / (pin10, d2_doc_number) (chain
     grain, deduped — never the 841-row wave1 grain): strip "$" and
     commas to numeric; blank or non-numeric counted
     CONSIDERATION-MISSING, never imputed. Consideration delta =
     d2 − d1 where both numeric (reported raw, never annualized), and demolition
     position, with wrecking anchor year = anchor_issue_year carried
     from t13dc-pin-chains.csv via the (pin10) join (constant per
     pin) and d1/d2 years = calendar year of the carried d1/d2
     recorded dates: DEMOLISHED-BETWEEN (anchor year strictly between
     d1 and d2 years), DEMOLISHED-BEFORE-PAIR (anchor year earlier
     than both deed years), DEMOLISHED-AFTER-PAIR (anchor year later
     than both deed years); a pair whose anchor year equals either
     deed year is placed in neither and falls in the boundary
     sensitivity note — counts only, no intent language.
  2. t13f2-flipper-recurrence.csv: normalized buyer names → qualifying
     flip pairs as buyer, distinct parcels flipped, total consideration
     moved (sum where numeric), first/last flip dates, collision flags
     (T13N law on every row). RECURRING-FLIPPER = buyer in ≥2
     qualifying pairs; one-off buyers counted separately.
  3. t13f2-flipper-concentration.csv: concentration readout on the
     flip-pair denominator (see decision rule), plus seller-side
     concentration as a secondary view (same rule, seller names).
  4. t13f2-flip-name-match.csv: normalized flipper (buyer and seller)
     names matched exact-normalized-string-only (NAME-NORM v1, no
     fuzzy/initial/suffix folding) against donor_name_verbatim in the
     donor file, owner_name (non-blank) in owner_year.csv, name in
     lob-clients-full.csv, and name_normalized in the operator census
     — LEADS ONLY (never identities), every row carrying its universe,
     both verbatims, and its T13N collision flag.
  5. t13f2-summary.md: the readout — flipper concentration verdict
     (decision rule below), recurrence census, margin picture with
     coverage rate, demolition-position census, lead list, and every
     OPEN named with its fetch.
- PRE-REGISTERED DECISION RULE (before computation): denominator =
  total buyer-name attributions N over the 192 pairs: explode each
  pair's d2 grantee cell on ";", normalize each token NAME-NORM v1,
  dedupe within the pair, count one attribution per surviving name
  (mirroring the T13DC attribution rule, whose denominator was
  likewise total attributions). Buyer share = top-k attributions / N.
  CONCENTRATED iff the top-5 buyer names hold ≥40% of N; DIFFUSE iff
  top-5 hold <25% of N; else MIXED. The seller-side secondary view
  uses denominator = total seller-name attributions M (explode
  seller_overlap_names on ";", normalize, dedupe within pair) with
  the same 40%/25% cutoffs. Fixed before computation; the seat
  applies it as written.
- NAME LAW: NAME-NORM v1 verbatim; seller/buyer names are RECURRING-
  NAME facts, never identities; collision flags mandatory per row;
  trust-style strings are grantee-of-record, never beneficiaries.
- Shared-doc and dedup discipline inherited from T13DC (per-pin
  credits dedupe; shared doc_numbers cited).

## ACCEPTANCE (falsifier each)
- [ ] Independent pass reproduces every table with 0 mismatches.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Pair reconciliation on key (pin10, d1_doc_number, d2_doc_number):
      every one of the 192 T13DC flip pairs lands in exactly one
      enriched row; no pair invented, none dropped. FALSIFIER: any
      key-set gap in either direction.
- [ ] Zero network fetches: no web_fetch, web_search, curl, or
      any HTTP tool call; the only network-host strings in the session
      are inert text already present in frozen inputs
      (crs.cookcountyclerkil.gov). The seat re-measures
      attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv sha256
      at gate and at close and asserts equality. FALSIFIER: any
      fetch/search tool event or any chunk-log sha change.
- [ ] Every name-match row collision-flagged; every consideration
      delta row traces to two numeric source cells. FALSIFIER: an
      unflagged lead or an imputed consideration.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 70. Session persisted; costUsd measured. Tiering: flash tier.

## NON-GOALS
No network fetch; no identity/beneficial-owner/intent claims (R-B3);
no Wave-2 parcels; no parent-artifact edits; no memo edits (readout
feeds a principal-gated memo amendment).

## DEFECT LEDGER
1. Flip detection inherits T13DC's linkage rule (grantor(d2) ∩
   grantee(d1) overlap): a "seller" is the overlapping name, which may
   be one of several grantors on d2 — seller-side shares are reported
   as name-level, never entity-level.
2. Consideration amounts are as-recorded on the deed (may be $0 or
   nominal for quit-claims and trust transfers); a small delta is not
   evidence of a non-arm's-length transfer — reported raw, never
   characterized.
3. Multi-name buyer cells (the T13DC composite-cell class): one pair
   contributes one attribution per buyer name; per-entity parcel
   credits dedupe within pair.
4. DEMOLISHED-BETWEEN uses year grain (wrecking anchor year vs deed
   years); placement uses strict inequality, and the boundary
   sensitivity note population is exactly the pairs with anchor_year
   equal to d1_year or d2_year (the strict-inequality-unplaceable
   set), counted separately with their window days and deltas, never
   silently assigned.
5. Trust-style buyer strings (land trusts) are the collision-prone
   class here exactly as in T13DC; MULTI-ENTITY-n flags govern.
6. Shared-document pairs: the 3 T13DC shared doc_numbers are credited
   once per pin; a flip pair touching a shared doc carries per-pin
   consideration/margin, never pooled across pins.
7. Capped-depth pairs: on the 6 TRUNCATION-SUSPECT pins a pair's d1
   may not be the true prior deed, so its window days and delta are
   lower-bound facts carried with the pin's completeness label, never
   market-rate claims.
