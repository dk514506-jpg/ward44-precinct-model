---
charge_id: CHARGE-ATTR-T13DC-DEEDCHAIN-v1
issued: 2026-11-26
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-26 selection of "Deeper on Wave 1"
  from the T13D post-gate options. STAGED — NOT DISPATCHED; dispatch
  awaits explicit principal order.
addressee seat: one analysis seat (single station; NO network fetches)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/

## PRIMARY OBJECTIVE
Build the full per-parcel deed chain for each Wave-1 parcel from the
ALREADY-CAPTURED T13D deed documents and test owner accumulation: does
a small set of grantees recur across the demolished parcels' chains,
and does acquisition cluster tightly before demolition? This answers
the question the latest-deed snapshot could not.

## NO-FETCH LAW
Every deed-class document Wave 1 needed is already on disk (647 distinct
docs, documents-catalog.csv). This seat performs ZERO network fetches.
A PROBE-FETCH is grounds for gate FAIL. If a chain question cannot be
answered from disk, it is declared OPEN with the named fetch, not
fetched.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
   sha256 b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697
   (841 pin × Doc-Number rows with grantors/grantees/dates/consideration)
2. attribution/captures/crs-deeds-wrecking-v1/documents-catalog.csv
   sha256 8239152b58b774576636348a6c0c2d0ac1f5f3493fd8e08865c357cdc5682acc
   (647 distinct docs with text-dump shas)
3. attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv sha256
   69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efb12ac63b6bc1de5242fea067ae
4. attribution/captures/crs-deeds-wrecking-v1/deeds-summary.md sha256
   03c1219d3238ba31c8d77d72231cb3cdf63d9edcdb1cf100f325da0d1d25d746
5. attribution/analysis/t13n-ownership/t13n-normalization-rules.csv
   (NAME-NORM v1, applied verbatim)
6. The saved text dumps under captures/crs-deeds-wrecking-v1/ (grantor/
   grantee extraction may be re-checked against them; no re-parse of
   html needed beyond what the frozen CSVs carry)

## ANALYSIS (pre-registration)
- analysis/t13dc-deed-chain/:
  1. t13dc-pin-chains.csv: per pin10, the ordered deed sequence
     (recorded_date asc, Doc Number tiebreak) — doc_number, doc_type,
     recorded_date, grantors, grantees, consideration, years_before_
     wrecking (wrecking issue year − recorded year, earliest wrecking
     permit on the pin). Chains carry their own completeness label:
     COMPLETE / TRUNCATION-SUSPECT (the 4 capped pins from T13D's
     declared deviation) / CHAIN-GAP-DECLARED (a visible grantor-grantee
     name discontinuity the captured docs cannot bridge — counted, not
     guessed).
  2. t13dc-grantee-recurrence.csv: normalized grantee → distinct
     demolished parcels purchased (any deed in the chain), permits
     covered, first/last purchase dates; concentration readout (top
     grantee shares with denominators, cumulative top-1/3/5/10) on the
     138-parcel universe. This is the accumulation test.
  3. t13dc-acquisition-timing.csv: for each pin, the lag from each
     deed in its chain to the wrecking permit year; banded shares
     (≤1y / 1–3y / 3–7y / >7y before demolition) — tests whether
     purchases cluster tightly before demolition (the buy-demolish
     signature) vs long-held parcels.
  4. t13dc-flip-census.csv: parcels whose chain shows purchase →
     resale within ≤3 years (declared window), with the buyer→seller
     name pair — the speculation census, counts only.
  5. t13dc-summary.md: the readout — accumulation verdict (diffuse vs
     concentrated, with the pre-registered decision rule below), the
     timing verdict, the flip census, and every OPEN named with its
     fetch. Facts-only framing; no identity or intent language; R-B3
     binds.
- NAME LAW: NAME-NORM v1 verbatim; a recurring grantee name is a
  RECURRING-NAME fact, never an identity; collision flags per T13N law
  (MULTI-ENTITY-n / HIGH-FREQ-n carried on every recurrence row).
- PRE-REGISTERED DECISION RULE (before computation): the accumulation
  readout is CONCENTRATED iff the top-5 grantees hold ≥40% of
  chain-deeds across the 138 parcels; DIFFUSE iff top-5 hold <25%;
  else MIXED, reported with the number. The rule is fixed here so the
  verdict cannot be tuned after seeing the data.
- KNOWN DATA GAPS carried in, not papered: the 4 TRUNCATION-SUSPECT
  pins from T13D (pagination cap, partial repair) are labeled per chain;
  deeds outside the CRS index depth (pre-digital era) surface as
  CHAIN-GAP-DECLARED with the earliest captured deed year stated.

## ACCEPTANCE (falsifier each)
- [ ] Independent pass reproduces every table with 0 mismatches.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Chain reconciliation: sum of chain rows = 841 pin-doc rows from
      deeds-parcels-wave1.csv exactly (no row invented, none dropped;
      exclusions counted per class). FALSIFIER: any count gap.
- [ ] Zero network fetches. FALSIFIER: any new crs.* request in this
      seat's session ledger.
- [ ] Every recurrence row collision-flagged; every chain labeled for
      completeness. FALSIFIER: an unflagged recurrence or an unlabeled
      chain.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 70. Session persisted; costUsd measured. Tiering: flash tier.

## NON-GOALS
No network fetch of any kind; no OCR; no identity/beneficial-owner/
intent claims; no Wave-2 parcels; no parent-artifact edits; no memo
edits (readout feeds a principal-gated memo amendment).

## DEFECT LEDGER
1. Chain reconstruction from deed-class docs only: mortgages and
   assignments are excluded by the T13D vocabulary, so ownership
   TRANSFER events are visible but financing events are not — a chain
   gap between two deeds is not evidence of missing ownership, only of
   missing captured docs; CHAIN-GAP-DECLARED is a completeness label,
   never an ownership inference.
2. Trust instruments (DEED IN TRUST, 93 rows in Wave 1) name trustees,
   not beneficiaries; grantee-of-record discipline stands.
3. Same-name recurrence across parcels is the collision-prone class
   (property entities share names); flags are mandatory per row.
4. The 4 truncated pins' chains under-count their earliest deeds —
   concentration shares on those pins are LOWER BOUNDS; declared as
   such wherever they enter an aggregate.
