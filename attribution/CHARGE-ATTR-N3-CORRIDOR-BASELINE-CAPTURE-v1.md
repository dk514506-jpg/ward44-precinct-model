---
charge_id: CHARGE-ATTR-N3-CORRIDOR-BASELINE-CAPTURE-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction to reassess data
  against the Lakeview narrative; principal approved staging the
  corridor-baseline capture as the decisive lift (deeds on a
  NON-demolition-selected residential-street sample, testing whether
  the buy-demolish-redevelop cycle sits on a broader background of
  ordinary turnover since the 90s).
addressee seat: one capture seat (CRS deed capture; network to the
  recorder source ONLY)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/crs-deeds-corridor-baseline-v1/

## PRIMARY OBJECTIVE
Capture the full deed record for a pre-registered, deterministic sample
of 128 parcels on the 16 residential streets (8 per street), selected
WITHOUT reference to demolition or renovation — the control baseline
the narrative lacks. Output: a deeds-parcels-style corpus at
captures/crs-deeds-corridor-baseline-v1/ under the T13D capture
conventions, plus a capture close.

## SAMPLE SELECTION (pre-registered; applied as written, never re-tuned)
- Universe: parcels in
  attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
  (sha256 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b)
  whose property_address street ∈ the 16 RESIDENTIAL-STREET names in
  CHARGE-ATTR-N2-CORRIDOR-JOIN-v1 (verbatim list).
- EXCLUDE any pin10 already present in the wave-1 corpus
  (deeds-parcels-wave1.csv, sha256
  b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697);
  38 such pins exist and are excluded to keep the control clean.
- Per street: sort remaining parcels by (street name, address number,
  pin10); take a SYSTEMATIC every-⌈N/8⌉-th parcel starting at index 0;
  N < 8 → take all (Hawthorne 30, Orchard 39, Surf 53 yield ≥8 after
  exclusions on current census; if a street yields <8 after exclusion,
  take all and record the shortfall — never borrow from another street).
- The exact 128-parcel list is the FIRST deliverable
  (n3-sample-parcels.csv: street, address, pin10, pin14, selection_index)
  — written and sha-stamped BEFORE any fetch begins; the capture pulls
  exactly that list.

## CAPTURE METHOD (method of record = T13D wave-1 conventions)
- Source: crs.cookcountyclerkil.gov deed search per pin14 (the
  Search/ResultByPin route used by the T13D capture); recorder source
  ONLY — no other hosts.
- Per parcel: full document list with doc numbers, types, dates,
  consideration, grantors/grantees, text-layer availability — same
  columns as deeds-parcels-wave1.csv (verbatim schema; new capture id
  column values distinct).
- Politeness: serialized requests with delay; chunk-log.csv per the
  T13D convention (one row per fetch: url, params-sha, response sha,
  bytes, timestamp); retries bounded (3) then FAIL-OPEN declared.
- Close: captures/crs-deeds-corridor-baseline-v1/close-N3-baseline.md —
  per-parcel fetch census, doc-count distribution, decade coverage
  (target: every sampled parcel carries its deeds back to the earliest
  available record, which on these streets is expected to reach the
  1980s-90s), failure census, chunk-log sha.

## ACCEPTANCE (falsifier each)
- [ ] Sample list precedes fetch and is byte-stable thereafter;
      FALSIFIER: any sampled pin changed after first fetch.
- [ ] Every sampled parcel has a fetch outcome row (DEEDS-CAPTURED /
      ZERO-DOCS / FAIL-OPEN, never silent). FALSIFIER: a parcel with
      no outcome.
- [ ] Reconciliation: captured deed rows keyed (pin14, doc_number) —
      no duplicates, each traceable to one fetch row. FALSIFIER: any
      orphan row.
- [ ] chunk-log.csv sha recorded in the close AND unchanged at gate
      re-check. FALSIFIER: sha drift.
- [ ] No host other than crs.cookcountyclerkil.gov appears in the
      ledger. FALSIFIER: any foreign host fetch event.

## NON-GOALS
No analysis over the captured deeds (that is a later charge); no
corridor-axis construction (N2 owns it; the sample list uses only the
pre-registered selection rule); no wave-1 artifact edits.

## DEFECT LEDGER
1. The sample is selection-on-address, and addresses are the 2026
   snapshot [SS] — the control inherits the same caveat as every
   bridge-placed artifact; pinned in the close.
2. Systematic sampling on sorted address numbers can correlate with
   block position (low addresses cluster at one end); the every-⌈N/8⌉
   stride spreads across the street; residual clustering is declared,
   not silent.
3. Recorder coverage for the early 90s varies by document type
   (some instrument classes digitized later); decade-coverage census is
   a close deliverable so thin coverage is visible, not assumed absent.
4. Trust-style grantee strings will dominate again; NAME-NORM v1
   applies downstream (later charge), not here.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 150 (fetch-heavy seat; download babysitting burns turns — sized
per cmd-seat-dispatch download law). Session persisted; costUsd
measured. Tiering: flash tier.
