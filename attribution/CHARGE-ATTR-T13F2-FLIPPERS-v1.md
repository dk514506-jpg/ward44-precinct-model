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
5. The E20 universe files as enumerated in the T13D close gate table
   (donor / owner / lobbyist-client, each by path + sha recorded there)
6. attribution/analysis/t13n-ownership/t13n-operator-census-normalized-basis.csv
   sha256 16f94f10d7072ef1f9d80eb2d8113c6a6a0cb9ad39d497ad69d7ba85aa33a055
   (operator universe for the flipper-vs-operator cross-check)
7. attribution/analysis/t13dc-deed-chain/close-T13DC-deedchain.md
   (declared conventions governing chain grain and flags)

## ANALYSIS (pre-registration)
- analysis/t13f2-flippers/:
  1. t13f2-flip-pairs.csv: the 192 pairs enriched per pair — parcel,
     d1/d2 doc numbers and dates, window days, seller (overlap name),
     buyer (d2 grantee cell, split on ";" into normalized names),
     d1/d2 consideration (numeric where present; blank counted
     CONSIDERATION-MISSING, never imputed), consideration delta where
     both numeric (reported raw, never annualized), and demolition
     position: DEMOLISHED-BETWEEN (wrecking anchor year strictly
     between d1 and d2 years), DEMOLISHED-BEFORE-PAIR, DEMOLISHED-
     AFTER-PAIR — counts only, no intent language.
  2. t13f2-flipper-recurrence.csv: normalized buyer names → qualifying
     flip pairs as buyer, distinct parcels flipped, total consideration
     moved (sum where numeric), first/last flip dates, collision flags
     (T13N law on every row). RECURRING-FLIPPER = buyer in ≥2
     qualifying pairs; one-off buyers counted separately.
  3. t13f2-flipper-concentration.csv: concentration readout on the
     flip-pair denominator (see decision rule), plus seller-side
     concentration as a secondary view (same rule, seller names).
  4. t13f2-flip-name-match.csv: normalized flipper (buyer and seller)
     names matched against the donor/owner/lobbyist universes and the
     operator census — LEADS ONLY, every row collision-flagged.
  5. t13f2-summary.md: the readout — flipper concentration verdict
     (decision rule below), recurrence census, margin picture with
     coverage rate, demolition-position census, lead list, and every
     OPEN named with its fetch.
- PRE-REGISTERED DECISION RULE (before computation): denominator =
  the 192 qualifying flip pairs (each pair counted once); a buyer
  entity = one normalized name from the d2 grantee cell (a pair with
  multiple buyer names contributes one attribution per name, mirroring
  the T13DC attribution rule). CONCENTRATED iff the top-5 buyer names
  hold ≥40% of pair attributions; DIFFUSE iff top-5 hold <25%; else
  MIXED. Fixed before computation; the seat applies it as written.
- NAME LAW: NAME-NORM v1 verbatim; seller/buyer names are RECURRING-
  NAME facts, never identities; collision flags mandatory per row;
  trust-style strings are grantee-of-record, never beneficiaries.
- Shared-doc and dedup discipline inherited from T13DC (per-pin
  credits dedupe; shared doc_numbers cited).

## ACCEPTANCE (falsifier each)
- [ ] Independent pass reproduces every table with 0 mismatches.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Pair reconciliation: every one of the 192 T13DC flip pairs lands
      in exactly one enriched row; no pair invented, none dropped.
      FALSIFIER: any count gap (bidirectional).
- [ ] Zero network fetches (ledger audit for source-host requests;
      chunk-log sha unchanged). FALSIFIER: any fetch event.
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
   years); a pair straddling the demolition year is placed by strict
   inequality, and near-boundary pairs are counted in a boundary
   sensitivity note, never silently assigned.
5. Trust-style buyer strings (land trusts) are the collision-prone
   class here exactly as in T13DC; MULTI-ENTITY-n flags govern.
