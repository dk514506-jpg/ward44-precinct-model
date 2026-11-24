DISPATCH — SEAT B MICRO-CONTINUATION (GAP-1 closure) under
DISPATCH-2E-DONOR-DOSSIER-v1 / CHARGE-2E-DONOR-DOSSIER-v2 (amendment A-2)

You are the SAME SEAT B role continuing your own phase. Your prior close file:
/home/greenknight/ward44-model/dossier-2e/dossier-work/b-crossmatch/close-b.md
(read it first; your join code, roster strings, and GAP-1 declaration govern).

Task: close GAP-1 — the dwt7-rycp (PTAX Additional Buyers) recovery — by
bounded NEW retrieval, then run the deferred join.

Hard rules:
- Your ONLY writable workspace is
  /home/greenknight/ward44-model/dossier-2e/dossier-work/b-crossmatch/ .
  Never git write; never rm/delete; no cleanup; no cost figures.
- STEP 1 (retrieval, manifest-locked): write/extend source_manifest_b.csv with
  two new rows BEFORE capturing:
  R1: it54-y4c6 (illinois-edp.data.socrata.com) — $select=declaration_id,
      line_1_primary_pin — $where line_1_county='Cook' AND
      substring(replace(line_1_primary_pin,'-',''),1,10) IN (...), chunked
      <= 500 values over the 5,137-pin10 universe (the same chunk sets as
      your G3 run). Output: b-crossmatch/supplement-ptax-declarations.csv.
  R2: dwt7-rycp (same host) — the buyer rows whose declaration_id is in R1's
      declaration_id set ($where declaration_id IN (...), chunked <= 500).
      Output: b-crossmatch/supplement-additional-buyers.csv.
  Both captures sha256'd into the manifest at capture time.
- STEP 2 (join): join R2 buyer_name to R1 pin via declaration_id (exact), then
  exact-match roster strings (the same canonical variant table from Seat A's
  roster; no new variants) against the recovered buyer names. Append new
  exact-match rows to donor_property_hits.csv (source_slice =
  SLICE-C-ADDL-BUYERS-RECOVERED, provenance label: PTAX ADDITIONAL BUYER,
  with declaration_id + PIN + precinct) and any new near-misses to
  donor_tier2_unverified.csv. NO fuzzy matching; no field corrected.
- STEP 3: re-run your facts-only grep (0 hits required); update close-b.md
  with a "GAP-1 CLOSURE" section: retrieval counts, join code (verbatim),
  new match counts per entity, shas of the two supplements, and the updated
  HANDOFF block (donor_property_hits.csv + donor_tier2_unverified.csv new
  shas + total row counts).
- If either endpoint blocks or the declaration_id set is empty: STOP and
  update close-b.md GAP-1 with the measured blocker — declare, never improvise.
