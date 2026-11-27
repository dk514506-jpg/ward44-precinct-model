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
   69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49
4. attribution/captures/crs-deeds-wrecking-v1/deeds-summary.md sha256
   03c1219d3238ba31c8d77d72231cb3cdf63d9edcdb1cf100f325da0d1d25d746
5. attribution/analysis/t13n-ownership/t13n-normalization-rules.csv
   sha256 1489c1a2fd5797bf77d7966a3cc2b4d95b04c3a3d75f4d9fdcc21b9c32e25b83
   (NAME-NORM v1, applied verbatim; measured to match T13N close)
6. attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv
   sha256 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a
   (wrecking issue-year source: issue_year column; token pin 1420311011
   absent here — its year comes from the csv wrecking_permits cell per
   the anchor rule)
7. attribution/captures/crs-deeds-wrecking-v1/wave1-universe.csv
   sha256 ea62d57900341f79ea368b71676fcf404c42c59c61f9f9198fc7c065e7fc5e1d
   (138-pin universe; universe-minus-csv-pins enumerates ZERO-DOCS chains)
8. The saved text dumps under captures/crs-deeds-wrecking-v1/ (grantor/
   grantee extraction may be re-checked against them; no re-parse of
   html needed beyond what the frozen CSVs carry)

## ANALYSIS (pre-registration)
- analysis/t13dc-deed-chain/:
  1. t13dc-pin-chains.csv: per pin10, the ordered deed sequence built
     from distinct (pin10, doc_number) links only (exact-duplicate rows
     collapsed, count reported per the reconciliation rule;
     recorded_date parsed M/D/YYYY asc, NULLS LAST — 0 blanks expected,
     rule retained; tiebreak numeric Doc Number asc, then doc_class
     DEED-CLASS before DEED-CLASS-NEAR) — doc_number, doc_type,
     recorded_date, grantors, grantees, consideration, years_before_
     wrecking (issue_year − recorded year, integer years; anchor = the
     pin's earliest wrecking permit: bridge issue_year where the pin
     is present, else the earliest date in the csv wrecking_permits
     cell — the token-pin rule, covering 1420311011/N2975507; the 9
     multi-permit pins take the earliest by this rule, no exceptions).
     Each chain carries exactly one completeness label, assigned
     mechanically: TRUNCATION-SUSPECT iff the pin has any chunk-log row
     with reason_code TRUNCATION-SUSPECT or PAGE-SIZE-CAP (code-driven,
     not a hardcoded count); ZERO-DOCS-CHAIN iff the universe pin has
     no csv rows (16 expected; excluded from timing/flip denominators,
     counted); NEAR-ONLY-NO-LATEST iff its rows carry no LATEST-DEED
     flag (3 expected); CHAIN-GAP-DECLARED at any ordered adjacent pair
     (both dated, non-first deed) where the normalized grantor set is
     disjoint from the prior link's normalized grantee set, with the
     earliest captured deed year stated; else COMPLETE. Gap labels
     mark completeness, never ownership inference.
  2. t13dc-grantee-recurrence.csv: normalized grantee → distinct
     demolished parcels purchased (any deed in the chain), permits
     covered, first/last purchase dates; concentration readout (top
     grantee shares with denominators, cumulative top-1/3/5/10) on the
     138-parcel universe. This is the accumulation test.
  3. t13dc-acquisition-timing.csv: for each pin, the lag from each
     deed in its chain to the wrecking permit (anchor per the rule
     above: lag_days = issue_date − recorded_date in days; ZERO-DOCS
     chains excluded, undated deeds → UNBANDED counted class); banded shares
     (≤1y / 1–3y / 3–7y / >7y before demolition) — tests whether
     purchases cluster tightly before demolition (the buy-demolish
     signature) vs long-held parcels.
  4. t13dc-flip-census.csv: parcels whose chain shows purchase →
     resale within ≤3 years (≤1095 days, recorded_date of deed d1 to
     recorded_date of the next deed d2 in the same pin's ordered chain,
     both dated; linkage requires the normalized grantor-name set of d2
     to intersect the normalized grantee-name set of d1; both
     DEED-CLASS and DEED-CLASS-NEAR eligible, class carried;
     single-deed chains ineligible by construction), with the
     seller→buyer name pair (seller = overlapping normalized name,
     buyer = grantee of d2) — the speculation census, counts only.
  5. t13dc-summary.md: the readout — accumulation verdict (diffuse vs
     concentrated, with the pre-registered decision rule below), the
     timing verdict, the flip census, and every OPEN named with its
     fetch. Facts-only framing; no identity or intent language; R-B3
     binds.
- NAME LAW: NAME-NORM v1 verbatim; a recurring grantee name is a
  RECURRING-NAME fact, never an identity; collision flags per T13N law
  (MULTI-ENTITY-n / HIGH-FREQ-n carried on every recurrence row).
- PRE-REGISTERED DECISION RULE (before computation): collapse the 841
  csv rows to distinct (pin10, doc_number) chain links (650 expected;
  191 exact-duplicate rows excluded by count per the reconciliation
  rule); explode each link's grantee cell on ";" into one attribution
  per NAME-NORM-v1 normalized name (both DEED-CLASS and DEED-CLASS-NEAR
  links included, class carried per attribution). Denominator = total
  normalized grantee attributions across the 138-parcel universe
  (ZERO-row pins contribute zero). The readout is CONCENTRATED iff the
  top-5 normalized grantee names hold ≥40% of attributions; DIFFUSE iff
  top-5 hold <25%; else MIXED, reported with the number. Secondary
  readout (non-binding): distinct parcels per grantee / 138. The rule
  is fixed here so the verdict cannot be tuned after seeing the data.
- KNOWN DATA GAPS carried in, not papered: the 4 TRUNCATION-SUSPECT
  pins from T13D (pagination cap, partial repair) are labeled per chain;
  deeds outside the CRS index depth (pre-digital era) surface as
  CHAIN-GAP-DECLARED with the earliest captured deed year stated.

## ACCEPTANCE (falsifier each)
- [ ] Independent pass reproduces every table with 0 mismatches.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Chain reconciliation (bidirectional): every one of the 841 csv
      rows lands in exactly one bucket — chain link (650 distinct
      (pin10, doc_number) keys expected), exact-duplicate-of a chain
      link (191 expected, counted), or ZERO-DOCS-chain pin (16 pins,
      placeholder rows counted separately); and every chain row traces
      to ≥1 csv row. FALSIFIER: any csv row unbucketed, any chain row
      untraceable, or any bucket count drifting from expected without
      a declared reason.
- [ ] Zero network fetches. FALSIFIER: the seat's persisted session
      transcript matches crs.cookcountyclerkil.gov|ResultByPin|
      Document/Detail|Additional, or the capture chunk-log gains any
      row beyond the frozen sha. Re-checking saved text dumps and HTML
      on disk is allowed and is not a fetch.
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
4. The truncated pins' chains under-count their earliest deeds —
   concentration shares on those pins are LOWER BOUNDS; declared as
   such wherever they enter an aggregate. Capped pins are enumerated
   mechanically from the chunk log's TRUNCATION-SUSPECT/PAGE-SIZE-CAP
   reason codes (6 measured), never a hardcoded count.
5. Shared documents across pins (3 measured: 2204501002 on
   1420323007/1420323008; 2109119033 and 0905849063 on
   1420326013/1420326014): the same deed legitimately appears in two
   pins' chains. Per-grantee parcel credits dedupe within pin (one
   parcel credit per normalized grantee per pin); deed-counted shares
   count each pin's link once with the shared doc_number cited.
