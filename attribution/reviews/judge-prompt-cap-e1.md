You are an independent pre-dispatch judge for a capture charge. Review the
charge file attribution/captures/CHARGE-ATTR-CAP-E1-MAILING-v1.md (sha256
36070068367c540ae70eda133e69c8510c49fd36b05ed999b0fd7b3ab9b8aaff) under five
fixed lenses. DO NOT launch the charge. DO NOT perform new network probes or
captures — verification is at disk only, with a maximum of 5 spot-checks of
prior measured facts. Append each lens to
attribution/reviews/judge-verdict-cap-e1.md INCREMENTALLY as you complete it
(create the file first with a header).

Author-supplied pre-computed facts (trust, spot-verify at most 5):
- Scout manifest A sha 34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca; verdict E1 PROBED.
- SLICE-B precedent: same dataset 3723-97qp, same chunked universe (11 chunks, 5,137 distinct pin10), narrower select, 457,565 rows, sha 34ede6da9d9d8c7b9dc0fb8872c49affaab517dc01a6f955bb82af6395332135 (row in dossier-2e/slices/source_manifest.csv).
- universe.json sha e00805ba6f4ba7ef822d3a1f107732725d1f05d9e29a953c6fac9617d1df58ed; contents: rows 5230, distinct_pin10 5137, chunk_size 500, chunks 11.
- Citywide scout counts: count(*) 50,672,323; count(mail_address_full) 48,015,481; count(owner_address_full) 48,505,372.

LENSES (append one verdict line per lens, then detail):
L1 EXECUTABILITY — can a literal-minded seat run this to completion in 45 turns with the stated commands? Any ambiguity in chunk construction, pagination, or file paths?
L2 ACCEPTANCE INTEGRITY — is the CAPTURE-CLEAN checklist mechanically checkable from the deliverable's own contents? Is the 457,565 hard-value logic sound (same filter, wider select → same rows)? Is ROW-DELTA-STOP well-defined?
L3 ATTRIBUTION/DATA SAFETY — provenance pins sufficient? Any claim in the charge that is NOT backed by a pinned on-disk artifact?
L4 BOUNDARY — is the no-join/no-interpretation/no-cleanup boundary airtight? A0 baseline present? Shared rules sufficient?
L5 COORDINATION — single seat, GOAT-billed cmd lane, session persisted, background launch with notification, cd-to-repo before launch, text-prefix launcher rule (charge starts alphanumeric). Anything missing?

Final line of the verdict file: overall verdict token, exactly one of:
DISPATCH-READY | DISPATCH-READY-WITH-AMENDMENTS | NOT-DISPATCH-READY.
