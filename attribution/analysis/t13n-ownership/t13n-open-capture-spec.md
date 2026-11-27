# T13-N — declared spec: deed/grantee capture (PROPOSAL ONLY)

status: PROPOSAL ARTIFACT — no capture executes under CHARGE-ATTR-T13N-OWNERSHIP-v1
authority: none yet; this document names what a future charge would need
relates to: DEFECT LEDGER 2 of the T13N charge (permit applicant ≠ property owner)

## Why this capture is the upgrade path

The T13N census measures **who filed** each wrecking permit. It does not
measure who **owned** the parcel. A permit `contact_1_name` is a free-text
applicant field; on all 653 wrecking rows the declared contact_1 type is
`OWNER`, but that is a filer self-label, not a title record. Every name
match produced by `t13n-name-match-census.csv` is therefore a **lead**, never
an identity, and carry the collision flags required by the charge.

Parcel-level identity requires a deed/grantee record joined on pin10 with a
dated owner-of-record. That capture is declared OPEN here and is NOT
performed.

## Declared target (if a future charge authorizes it)

- Source class: Cook County Recorder of Deeds — grantor/grantee index, or the
  Assessor/Clerk equivalent that carries owner-of-record per pin10 per deed
  date. Exact endpoint to be named and sha-pinned in the authorizing charge.
- Filter: pin10 IN (the 5,137-value stage-8 universe already frozen at
  `tables/w44_parcels_stage8.csv`), chunked, per the T13R capture pattern.
- Columns (declared): pin10, deed_date, grantor_verbatim, grantee_verbatim,
  deed_type, consideration (if present), document_number.
- Multiplicity rule: multiple deeds per pin10 are KEPT and ordered by
  deed_date; no silent dedupe. Owner-of-record at a permit `issue_date` is
  the latest deed with deed_date ≤ issue_date — a **declared as-of join**, not
  an inference.
- Chunk log written PLANNED before each slice; two-source count probe per T13R.

## What the upgrade would and would not prove

- WOULD: for a given wrecking permit, the recorded grantee of the parcel at
  the permit date — turning a name lead into a parcel-level, dated identity
  candidate.
- WOULD NOT: beneficial ownership behind an LLC; related-party structure;
  intent. R-B3 (no beneficial-owner inference) still binds.

## Bounding conditions carried forward

1. Name matching remains exact/declared-normalized only; no fuzzy or
   nickname/initial folding. The T13N rule table (`t13n-normalization-rules.csv`)
   is the baseline set.
2. Every operator↔grantee match states its universe, normalization path, and
   collision flag; common-name and single-token shapes are flagged, never
   asserted.
3. A deed capture adds an owner axis; it does not retroactively convert any
   existing T13N match into an identity claim.
