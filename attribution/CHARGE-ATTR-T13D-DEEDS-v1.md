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
from the Cook County Clerk's Recordings System at
`https://crs.cookcountyclerkil.gov` (the E8-probed host; no other host
without a declared deviation), extract grantor/grantee/dates per parcel, and join the resulting owner-name universe against the
gated name universes (LEADS ONLY). This upgrades the T13N owner lens
from operator-who-filed to parcel-level ownership.

## PRECEDENT PATTERN (reuse, do not invent)
Fetch pattern: CHARGE-ATTR-CAP-E8-CRS-TOPCLUSTERS-v1 and the existing
attribution/analysis/targeted-clark/ + captures/crs-topclusters/
artifacts (crs-search, crs-resultbyaddress-<pin14>, crs-doc-<id> pages).
The seat reads that capture's close and one sample result page BEFORE
writing its own fetcher, and reuses the proven request shape (headers,
URL forms, doc-id extraction) verbatim. Any new request shape is a
declared deviation in the close. Proven shape (per the E8 close):
GET /Search/ResultByPin?id1=<14-digit PIN> from a fresh cookie jar (no
token needed); trust follow-ups only via POST
/Search/Additional?Index=%23collapse7 -> GET /Search/ResultByTrustNum;
grantee/trust fields come only from GET /Document/Detail. Retry ladder:
one retry @15s, one more @60s on 5xx/timeout; third failure = FAILED
with blocker. Any other shape or ladder is a declared deviation.

## CAPTURE UNIVERSE (pre-registered, two waves)
- UNIVERSE: the 469 distinct placed-wrecking pin10s (3 token-placed +
  509 bridge-placed permits over 469 distinct pins; T13L reconciliation
  is the authority). Resolve each pin's precinct from
  tables/w44_parcels_stage8.csv (sha 24775f4d…907b3).
- WAVE 1 (this charge): every universe pin10 whose stage-8
  ward_precinct ∈ {44002, 44016}. Exact set: 138 distinct pin10s carrying those 148 permits (137
  bridge-distinct + token 1420311011 in 44016; verified
  pre-registration — recompute at run and STOP on mismatch).
- WAVE 2 (remainder): OUT OF SCOPE here — principal-gated continuation.
- PER-PARCEL SCOPE: all DEED-CLASS documents in the parcel's CRS result
  (declared vocabulary below); mortgages/foreclosures/other instrument
  types are counted and excluded, not captured. LATEST-DEED per parcel
  = max recorded_date among deed-class rows; ties break by max numeric
  Doc Number; rows with blank recorded_date never win LATEST-DEED
  (logged NULL-DATE); pins with zero documents are logged ZERO-DOCS (a
  measured outcome, not FAILED); every deed-class document is still
  captured.

## DECLARED DOC-TYPE VOCABULARY (before capture)
DEED-CLASS: DEED, WARRANTY DEED, QUIT CLAIM DEED, TRUSTEE DEED,
SPECIAL WARRANTY DEED, CORRECTION DEED, EXECUTOR/ADMINISTRATOR DEED,
DEED IN TRUST (exact strings as found — the seat counts the vocabulary
actually returned and declares it; near-variants are listed, never
silently merged). Matching is exact-cell (case-folded,
whitespace-collapsed), longest-match wins so SPECIAL WARRANTY DEED
never double-counts as WARRANTY DEED. Unattested/near-variant
deed-like types (e.g. TRUSTEES DEED) go in a DEED-CLASS-NEAR bucket —
captured, counted separately, never merged into DEED-CLASS and never
promoted to LATEST-DEED. EXCLUDED-CLASS: MORTGAGE, FORECLOSURE/LIS PENDENS,
ASSIGNMENT, RELEASE, LIEN, and anything not deed-class — counted per
pin in the exclusion census.

## CAPTURE SPEC
- Per pin: expand pin10 -> pin14 via the stage-8 pin14 column (Wave-1 is 138/138 single-pin14; assert 1:1 at run start; any pin10 resolving to !=1 distinct pin14 is logged MULTI-PIN14 and held out of fetching, never guessed). Fetch the CRS ResultByPin page for that pin14; the address-search lane is informational only (per its own disclaimer) and is never a substitute for ResultByPin. log PLANNED before
  every fetch in chunk-log.csv (PLANNED row → CAPTURED row with doc
  count), the E1/E13/T13 pattern.
- Per deed-class document: fetch the document page (html + text
  extraction as the precedent artifacts did); save raw html AND
  a text dump of the rendered document-detail fields (same
  HTML-text-dump method as the precedent targeted-clark .txt artifacts;
  dump tool named in the close) under captures/crs-deeds-wrecking-v1/
  with numeric-Doc-Number filenames. No cart, purchase, image, or PDF
  bytes are ever fetched (summaries/metadata only, per E8).
- Politeness: declared inter-request delay (≥3s, strictly sequential — the E8 cadence that survived; anything faster is a declared deviation with cause) in the fetcher;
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
  deed-class document (row grain = pin10 x Doc Number; a document
  shared across pins — E8 measured a 19-pin deed — is stored once and
  referenced from each pin row); parcel-level rollup marking
  LATEST-DEED per pin.
- deeds-owner-name-match.csv: grantee names normalized under the T13N
  NAME-NORM v1 rules verbatim, matched against the E20 donor/owner/
  lobbyist universes and the T13N operator universe — LEADS ONLY, every
  row collision-flagged (T13N law: a name match is never an identity).
- deeds-summary.md: capture census (pins fetched, docs found by class,
  no-text-layer count, failures), the grantee concentration picture on
  Wave 1 (top grantee shares with denominators), and the lead list.
- SELL-THROUGH NOTE: where the latest deed postdates the wrecking
  permit, that ordering is reported per parcel (demolition-before-sale
  vs sale-before-demolition) — counts only, no inference. Every such
  row carries the T13L [SS] situs-snapshot caveat on bridge-derived
  pins.

## FROZEN REFERENCE INPUTS (verify sha FIRST ACTION)
1. attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv
   sha256 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a
2. tables/w44_parcels_stage8.csv sha256
   24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3
3. attribution/analysis/t13n-ownership/ outputs (name universes + rules;
   wave-manifest rows T13N-*) — enumerate every universe file consumed
   (E20 donor/owner/lobbyist universe files by path + sha, T13N operator
   census + normalization rules by sha) in the close's gate table; an
   unnamed universe file is a PRECONDITION-FAIL-STOP. Read-only.
4. attribution/captures/crs-topclusters/ + analysis/targeted-clark/
   (precedent pattern artifacts; read-only)

## ACCEPTANCE (falsifier each)
- [ ] Chunk log: every fetch PLANNED-before-CAPTURED with 0 unlogged
      fetches AND every PLANNED row resolving to exactly one of
      CAPTURED / FAILED / ZERO-DOCS. FALSIFIER either direction: a
      captured doc absent from the log, or a PLANNED row with no
      terminal state.
- [ ] Two-source count per pin equal or delta carried in a reason-code
      column with a closed set (TRUNCATION-SUSPECT / SHARED-DOC /
      ZERO-DOCS / PAGE-SIZE-CAP / OTHER + evidence string). FALSIFIER:
      a delta row with a blank or off-list code.
- [ ] Extraction determinism: re-parsing the saved html reproduces
      deeds-parcels-wave1.csv byte-identically. FALSIFIER: sha drift.
- [ ] No pin outside the Wave-1 universe captured. FALSIFIER: any pin
      not in the declared set.
- [ ] Every deed row's grantor/grantee cells trace to text present in
      the saved document text. FALSIFIER: a name absent from its source
      text (automated verifier sweep over ALL rows; the sweep script is
      frozen by sha in the close — spot-checks alone do not satisfy
      this item).
- [ ] Name-match rows all collision-flagged. FALSIFIER: an unflagged
      match.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 150 for the fetch seat (E8-rate math: ~138 pins x (1 result page +
pagination + D detail fetches); expect cap pressure — checkpoints and
the resume contract are the plan, not a failure) with a pre-authorized
micro-continuation for the analysis tail. Session persisted; costUsd
measured. Tiering: flash tier.
CAPTURE-SPECIFIC PINS: the seat additionally checkpoints every 10 pins
(pins done/total, FAILED + ZERO-DOCS counts, doc tally, spend line).
Resume contract: a pin with a CAPTURED chunk-log row and sha-verified
files is DONE and never re-fetched; continuation seats start from the
chunk log, not from scratch. The analysis tail (CSVs, summary, lead
list) ships as a micro-continuation after capture gates, never inside
the fetch seat's remaining cap.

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
5. CRS pages carry a cart/purchase flow and a freshness marker
   ("Documents Indexed Through") that drifted 11-13 -> 11-16-2026 during
   E8. First action: re-probe one known pin; if auth, robots, bot-wall,
   or markup drift blocks the E8 shape, STOP with PRECONDITION-DRIFT
   (blocker named) rather than improvising a new shape. No purchase
   flow is ever entered.
