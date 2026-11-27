---
charge_id: CHARGE-ATTR-T13D-DEEDS-v1
issued: 2026-11-26
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-26 approval to author the deed
  capture ("Yes please author the capture charge") following the T13M
  readout identifying ownership as the decisive missing layer. STAGED —
  NOT DISPATCHED; dispatch awaits explicit principal order.
addressee seat: one capture seat (+ analysis tail, single station)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/captures/

## PRIMARY OBJECTIVE
Capture recorded deed documents for the placed-wrecking parcel universe
from the Cook County recording system (CRS), extract grantor/grantee/
dates per parcel, and join the resulting owner-name universe against the
gated name universes (LEADS ONLY). This upgrades the T13N owner lens
from operator-who-filed to parcel-level ownership.

## PRECEDENT PATTERN (reuse, do not invent)
Fetch pattern: CHARGE-ATTR-CAP-E8-CRS-TOPCLUSTERS-v1 and the existing
attribution/analysis/targeted-clark/ + captures/crs-topclusters/
artifacts (crs-search, crs-resultbyaddress-<pin14>, crs-doc-<id> pages).
The seat reads that capture's close and one sample result page BEFORE
writing its own fetcher, and reuses the proven request shape (headers,
URL forms, doc-id extraction) verbatim. Any new request shape is a
declared deviation in the close.

## CAPTURE UNIVERSE (pre-registered, two waves)
- UNIVERSE: the 469 distinct placed-wrecking pin10s (3 token-placed +
  509 bridge-placed permits over 469 distinct pins; T13L reconciliation
  is the authority). Resolve each pin's precinct from
  tables/w44_parcels_stage8.csv (sha 24775f4d…907b3).
- WAVE 1 (this charge): every universe pin10 whose stage-8
  ward_precinct ∈ {44002, 44016}. Exact pin count declared in the close
  (delta-table expectation: these two precincts carry 148 of 512 placed
  permits; distinct pins counted at run).
- WAVE 2 (remainder): OUT OF SCOPE here — principal-gated continuation.
- PER-PARCEL SCOPE: all DEED-CLASS documents in the parcel's CRS result
  (declared vocabulary below); mortgages/foreclosures/other instrument
  types are counted and excluded, not captured. LATEST-DEED per parcel
  = max recorded_date among deed-class rows; every deed-class document
  is still captured.

## DECLARED DOC-TYPE VOCABULARY (before capture)
DEED-CLASS: DEED, WARRANTY DEED, QUIT CLAIM DEED, TRUSTEE DEED,
SPECIAL WARRANTY DEED, CORRECTION DEED, EXECUTOR/ADMINISTRATOR DEED,
DEED IN TRUST (exact strings as found — the seat counts the vocabulary
actually returned and declares it; near-variants are listed, never
silently merged). EXCLUDED-CLASS: MORTGAGE, FORECLOSURE/LIS PENDENS,
ASSIGNMENT, RELEASE, LIEN, and anything not deed-class — counted per
pin in the exclusion census.

## CAPTURE SPEC
- Per pin: fetch the CRS result-by-address/PIN page; log PLANNED before
  every fetch in chunk-log.csv (PLANNED row → CAPTURED row with doc
  count), the E1/E13/T13 pattern.
- Per deed-class document: fetch the document page (html + text
  extraction as the precedent artifacts did); save raw html AND
  extracted text under captures/crs-deeds-wrecking-v1/ with doc-id
  filenames.
- Politeness: declared inter-request delay (≥1s) in the fetcher;
  failures retried twice then logged FAILED with reason — no silent
  drops, no infinite retry.
- TWO-SOURCE COUNT: per-pin document count on the result page vs
  documents actually captured; delta declared and diagnosed.
- TEXT-LAYER LAW: image-only documents are counted NO-TEXT-LAYER with
  their doc ids, never guessed at. OCR is out of scope (named OPEN).
- EXTRACTED FIELDS per doc: document_number, document_type,
  recorded_date, execution_date (if present), grantor name(s), grantee
  name(s), consideration amount (if present), legal description
  reference (if text). Missing field = empty cell, never inferred.

## ANALYSIS TAIL (same seat, after capture gates)
- captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv: one row per
  deed-class document; parcel-level rollup marking LATEST-DEED per pin.
- deeds-owner-name-match.csv: grantee names normalized under the T13N
  NAME-NORM v1 rules verbatim, matched against the E20 donor/owner/
  lobbyist universes and the T13N operator universe — LEADS ONLY, every
  row collision-flagged (T13N law: a name match is never an identity).
- deeds-summary.md: capture census (pins fetched, docs found by class,
  no-text-layer count, failures), the grantee concentration picture on
  Wave 1 (top grantee shares with denominators), and the lead list.
- SELL-THROUGH NOTE: where the latest deed postdates the wrecking
  permit, that ordering is reported per parcel (demolition-before-sale
  vs sale-before-demolition) — counts only, no inference.

## FROZEN REFERENCE INPUTS (verify sha FIRST ACTION)
1. attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv
   sha256 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a
2. tables/w44_parcels_stage8.csv sha256
   24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3
3. attribution/analysis/t13n-ownership/ outputs (name universes + rules;
   wave-manifest rows T13N-*)
4. attribution/captures/crs-topclusters/ + analysis/targeted-clark/
   (precedent pattern artifacts; read-only)

## ACCEPTANCE (falsifier each)
- [ ] Chunk log: every fetch PLANNED-before-CAPTURED, 0 unlogged
      fetches. FALSIFIER: any captured doc absent from the log.
- [ ] Two-source count per pin equal or delta DECLARED + diagnosed.
- [ ] Extraction determinism: re-parsing the saved html reproduces
      deeds-parcels-wave1.csv byte-identically. FALSIFIER: sha drift.
- [ ] No pin outside the Wave-1 universe captured. FALSIFIER: any pin
      not in the declared set.
- [ ] Every deed row's grantor/grantee cells trace to text present in
      the saved document text. FALSIFIER: a name absent from its source
      text (spot-check + verifier sweep over all rows).
- [ ] Name-match rows all collision-flagged. FALSIFIER: an unflagged
      match.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 150 (capture-heavy: per-document fetches burn tool turns invisibly).
Session persisted; costUsd measured. Tiering: flash tier.

## NON-GOALS
No bulk county download; no OCR; no identity assertions from name
matches; no Wave-2 parcels; no edit to any parent artifact; no
beneficial-ownership or intent language (R-B3 binds).

## DEFECT LEDGER
1. CRS is a search interface, not an API: result pages may paginate or
   cap results — the seat must detect truncation (declared per-page doc
   count check) and report it, never capture page 1 as if complete.
2. Grantee of record ≠ beneficial owner (trusts, land trusts, LLC
   masks): the extraction reports grantee-of-record only; structure
   questions are named OPEN.
3. Name-match collision risk compounds here (property entities share
   names across parcels); MULTI-ENTITY-n flags from T13N govern.
4. Image-only documents are the known blind spot; count and list them
   so the OCR gap is quantified, not hidden.
