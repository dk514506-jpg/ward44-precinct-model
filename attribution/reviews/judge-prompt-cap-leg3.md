You are an independent pre-dispatch judge for TWO capture charges (capture
leg 3). Review BOTH under five fixed lenses each:
- attribution/captures/CHARGE-ATTR-CAP-E3-LICENSES-v1.md (sha256 a6ba16755e38799d295c92ed19b34a0886bbe22008d0066d4e0aed214ffd0396)
- attribution/captures/CHARGE-ATTR-CAP-E6E7-ELMS-v1.md (sha256 194664d089df83dcd3cf73aa9f72e4778745cbb07e3cfe2787e4edbbe8a02792)
DO NOT launch anything. Disk-only verification; NO network probes; max 5
spot-checks total. Append lenses INCREMENTALLY to
attribution/reviews/judge-verdict-cap-leg3.md (create first with a header).

Author-supplied pre-computed facts (trust; spot-verify at most 5):
- Scout manifest A sha 34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca; E3 PROBED: uupf-x98q cityportal, active filtered view of r5kz-chrr, 37-field metadata list, count(*) = 52,998 citywide, count(ward) = 48,888, ward filter `$where=ward = 44` measured, NO individual holder name column. NOTE: the scout did NOT measure a ward-44 subset count — the charge compensates with a count-then-capture integrity check.
- Scout manifest B sha (full sha in close-scout-B.md); E6 PROBED: eLMS API api.chicityclerkelms.chicago.gov, no auth, matterCategory 'AGREEMENTS | Redevelopment' = 318 records 2010-2026, top max 500, skip works, developer name only in title free text, no PIN in metadata, attachments = links with direct PDF URLs (bytes NOT to be fetched); E7 PROBED: Lawson personId 1628D550-6CF3-ED11-A7C6-001DD804FC2B, filed 130 / sponsored 367 / zoning committee 1,035 / persons 123 / bodies 140; Legistar host and its WebAPI client both dead (do-not-attempt).
- Precedent: E1 (CAPTURE-CLEAN) and E11 (CAPTURE-CLEAN) ran this SHARED RULES/T1/checkpoint pattern; e1-close.md and e11-close.md are the working examples.

LENSES:
L1 EXECUTABILITY — E6E7 turn cap 70 sizing vs ~330 sequential GETs batched 10/turn; checkpoint/resume surface adequate for mid-detail death; E3 count-then-capture logic sound?
L2 ACCEPTANCE INTEGRITY — hard values mechanically checkable; is the E3 EXPECTED-WARD44-COUNT self-consistency check an acceptable substitute for a scout-pinned value, and does the gate have an independent reproduction path? E6 detail-count and attachment-links checks well-defined?
L3 ATTRIBUTION/DATA SAFETY — pins sufficient; any unpinned claim (e.g. '1s between requests', 'batch 10/turn' — are these specified consistently)?
L4 BOUNDARY — no-interpretation walls (E3: no name normalization/geocoding; E6E7: no title parsing/developer extraction/PDF bytes) airtight? A0 baselines present?
L5 COORDINATION — disjoint output files between E3 and E6E7 seats; both GOAT cmd lanes, session persisted, background launches, cd bound, non-`---` first byte; can both run concurrently with the (now complete) leg-2 outputs without collision?

Final line: overall verdict token, exactly one of
DISPATCH-READY | DISPATCH-READY-WITH-AMENDMENTS | NOT-DISPATCH-READY
(per-charge dispositions noted).
