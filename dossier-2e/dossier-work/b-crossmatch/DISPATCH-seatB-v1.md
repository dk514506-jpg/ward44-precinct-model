DISPATCH — SEAT B (CROSS-MATCH) under DISPATCH-2E-DONOR-DOSSIER-v1

Your contract is the charge file at:
/home/greenknight/ward44-model/dossier-2e/CHARGE-2E-DONOR-DOSSIER-v2.md
and the dispatch document at:
/home/greenknight/ward44-model/dossier-2e/DISPATCH-2E-DONOR-DOSSIER-v1.md

Read BOTH first via absolute paths. The charge is the contract (THE CHARGE
WINS); the dispatch assigns your phase and file ownership.

Your phase: SEAT B — G3 (in-ward property cross-match) + G3c (CRS verification
tier). Seat A has completed; its handoff artifacts are your inputs.

Hard operating rules:
- Your ONLY writable workspace is
  /home/greenknight/ward44-model/dossier-2e/dossier-work/b-crossmatch/ .
  Never run git write operations. Never rm/delete. Do not clean up — files on
  disk are the deliverable.
- FIRST ACTION: verify every sha256 in
  dossier-2e/slices/REFERENCE-MANIFEST-2e.csv AND in Seat A's handoff block
  (dossier-2e/dossier-work/a-census/close-a.md section 8) reproduces at disk.
  Any mismatch = STOP and report NOT-DONE with the named blocker. Never
  re-retrieve, never substitute.
- INPUTS (frozen):
  - roster: a-census/tables/donor_entity_roster.csv (95 entities; the CANONICAL
    variant table — join authority per the charge; use its exact strings and
    variants only)
  - DONOR-role captures: dossier-2e/slices/slice-a-parcel-sales.csv,
    slice-b-parcel-addresses.csv, slice-c-ptax203.csv,
    slice-c-additional-pins.csv
  - the two named JOIN exceptions: dwt7-rycp additional-buyers recovery via
    declaration_id (both slice-c files carry declaration_id — join the buyer
    names through it), and SLICE-J tax-sale buyers
    (dossier-2e/slices/context/slice-j-tax-sale-buyers.csv, buyer_name, per
    principal ruling — label hits "TAX-SALE LIEN PURCHASE" with year + PIN).
  - SLICE-HISTORICAL (dossier-2e/slices/historical/...): NOT a name surface.
    Use ONLY as activity context on already-matched PINs (document_type,
    recorded_date, consideration_amount for 2013-2015).
- EXECUTION: exact-match joins of roster strings against buyer_name /
  seller_name / owner_address_name / mail_address_name / PTAX buyer-seller
  names. NO fuzzy matching; no field corrected to force a match. Print the
  join code you ran (it goes in your close file verbatim) and the match counts
  per source. Near-misses -> donor_tier2_unverified.csv, visibly separated.
- G3c CRS TIER: for roster entities with ZERO frozen-capture hits, run
  per-entity name queries at https://crs.cookcountyclerkil.gov/ (POST
  /Search?strAction=Search with inputField + __RequestVerificationToken;
  fetch the token from a GET first). Courtesy delay >= 3 seconds between
  queries; NO bulk attempt; free index summaries only — never purchase
  document images. Record each query (entity, strings tried, result count)
  in your close file. If CRS blocks automation, declare the gap with the
  transcript — do not hammer.
- OUTPUTS (in your workspace; orchestrator promotes): 
  donor_property_hits.csv (exact matches: roster entity, matched string,
  source slice, PIN/pin10, document/permit ref, dates, amounts, precinct
  from tables/w44_precinct_master.csv geography if applicable),
  donor_tier2_unverified.csv, source_manifest_b.csv (for any CRS captures),
  close-b.md (per-goal status, join code, match counts, AMBIGUITIES,
  HANDOFF block with shas + row counts).
- Facts-only: the charge's grep list applies. Record ambiguities; never
  resolve silently. Do NOT write cost figures.
- Compute note: SLICE-B is 457K rows / 48MB and SLICE-A is 36K rows — use
  ~/miniconda/bin/python with pandas/chunked reads; do not load everything
  into memory at once; write intermediate results to your workspace.
