You are an independent pre-dispatch judge for TWO staged charges. Review
BOTH under five fixed lenses each:
- attribution/analysis/CHARGE-ATTR-LAWSON-RECORD-v1.md (ANALYSIS charge; sha256 0a5429bb354afe1d8f16a64a063554171268f995ace77072bc77815ba54a28d9)
- attribution/captures/CHARGE-ATTR-CAP-E5-PERMITS-v1.md (CAPTURE charge; sha256 905c5191c51a2c64ba8ee2e851b51490dca6422259825161af17138d88c7fd2d)
DO NOT launch anything. Disk-only verification; NO network probes; max 5
spot-checks total. Append lenses INCREMENTALLY to
attribution/reviews/judge-verdict-lawson-e5.md (create first with a header).

MANDATORY DATA-ACCESS TABLE check (ANALYSIS charge): every input path
verified at disk for existence, row counts, and exact columns each
deliverable needs (e7-matters-sponsored.csv 367 rows and its header names,
e7-matters-filed 130, e7-zoning-docket 1,035, e7-persons.json / e7-bodies.json
structures, e6-redev-agreements.csv 318 + title column, e6-attachment-links.csv
1,006 + its columns, e2-lobbyist-contributions.csv 9,315 + recipient/amount/
date/lobbyist name columns, e3-business-licenses-ward44.csv 1,419 + address/
license_description/date_issued/legal_name columns).

Author-supplied pre-computed facts (trust; spot-verify at most 5):
- All nine E6E7/E2/E3/E1 captures gated PASS today (commits 2796338, 41e1358, aace65f, 9d43338).
- Scout facts: Lawson personId 1628D550-6CF3-ED11-A7C6-001DD804FC2B; sponsorType only 'Sponsor' (co-sponsor 0) so 367 = complete set; E2 has NO employer column; E6 developer name in title free text, 213/318 titles carry street address; E3 no individual holder column, address = address/city/state/zip.
- E5 scout: ydr8-5enu cityportal, 123 metadata fields, NO permittee/applicant/owner columns — names only in contact_N_name/type pairs N=1..15; citywide count(*) = 853,832, count(ward) = 781,420, ward filter $where=ward = 44 measured; size anchor 289 B/row for a 16-col slice; SIZE GATE mandates ward-filter and/or column-slice.
- Precedent: E3's count-then-capture + magnitude guard + two-source gate verification ran CAPTURE-CLEAN today (commit aace65f); cluster-portfolio AMENDMENT-1 established the modal-key/tiebreak and pin10-YEAR exclusion patterns.

LENSES:
L1 EXECUTABILITY — LAWSON-RECORD: cap 35 for 9 deliverables + determinism re-run over ~12k input rows? The ±90/±365 window join (flagged gifts x 367 matters) size sane? E5: cap 25, ~46-col ward subset page math.
L2 ACCEPTANCE INTEGRITY — LAWSON-RECORD: are the nine expected counts mechanically checkable? Is D4's empty-edge three-way zero rule well-defined? Determinism well-defined? E5: count-then-capture + magnitude guard sound (E3 precedent)?
L3 ATTRIBUTION/DATA SAFETY — LAWSON-RECORD: R1 name edges labeled WEAK and never identity; R5 facts-only wall (close-file stem-scan ban matches skill precedent); R6 no identity resolution. Any characterization risk in D3 (gift-window flags)? E5: pins sufficient, no unpinned claims.
L4 BOUNDARY — LAWSON-RECORD: R2 title regex extraction counted not guessed; R4 flag-not-filter. E5: contact names captured raw, no type filtering, no interpretation. A0 baselines present in both.
L5 COORDINATION — both charges' output paths disjoint from each other and from the IN-FLIGHT cluster-portfolio seat (proc running, writes only under attribution/analysis/cluster-portfolio/); GOAT cmd lanes, session persisted, cd bound, non-`---` first bytes.

Final line: overall verdict token, exactly one of
DISPATCH-READY | DISPATCH-READY-WITH-AMENDMENTS | NOT-DISPATCH-READY
(per-charge dispositions noted).
