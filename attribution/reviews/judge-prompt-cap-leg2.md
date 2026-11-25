You are an independent pre-dispatch judge for TWO capture charges (capture
leg 2). Review BOTH files under five fixed lenses each:
- attribution/captures/CHARGE-ATTR-CAP-E2-LOBBYIST-v1.md (sha256 861b94a6c26e362ea456ea763a8f56d994e85c23a3094c1d151b6bbe136cff11)
- attribution/captures/CHARGE-ATTR-CAP-E11-FEEDS-v1.md (sha256 02e49c26604a57c69766b22b0066da1ae29555081c11436e3fcedaf46ec14e5b)
DO NOT launch anything. Disk-only verification; NO network probes; max 5
spot-checks total of prior measured facts. Append lenses INCREMENTALLY to
attribution/reviews/judge-verdict-cap-leg2.md (create first with a header),
one lens per charge or a combined lens covering both.

Author-supplied pre-computed facts (trust; spot-verify at most 5):
- Scout manifest A sha 34de97b0b671dbcd421139180db52718852cd4f08091755df337eb13dbdbf9ca, verdict E2 PROBED; citywide count(*) = 9,315 for p9p7-vfqc on data.cityofchicago.org; 10-field metadata list; NO employer column (measured from metadata); no ward/PIN columns.
- Scout manifest C sha 2d4a3571a8a6f570e7bed2529f1727b5d5fe566a15da5b107e0c705b8f16cd1d; E11 composite PROBED: blockclubchicago.org/feed/ HTTP 200 RSS 2.0; chicago.suntimes.com/feed -> rss/index.xml HTTP 200 Atom 1.0; connectcre.com/feed/ -> www.connectcre.com/feed/ HTTP 200 RSS 2.0; Crain's SCOUT-BLOCKED (3x HTTP 404 trail: /rss.xml, /rss, /feed/ on www.chicagobusiness.com).
- Precedent: CHARGE-ATTR-CAP-E1-MAILING-v2 just ran CAPTURE-CLEAN with the same SHARED RULES/T1/checkpoint pattern (see attribution/captures/e1-close.md for the working example).

LENSES:
L1 EXECUTABILITY per charge — turn caps 20/15 plausible; any ambiguity?
L2 ACCEPTANCE INTEGRITY per charge — hard values mechanically checkable; ROW-DELTA-STOP / FEED-FAILED-STOP well-defined; E11's "entry-inventory rows == parsed entry counts" checkable without interpretation?
L3 ATTRIBUTION/DATA SAFETY — provenance pins sufficient; any unpinned claim?
L4 BOUNDARY — no-interpretation wall airtight (E2: no recipient analysis; E11: no article bodies, no keyword filtering)? A0 baselines present?
L5 COORDINATION — two seats, disjoint output files, both GOAT cmd lanes, session persisted, background launches, cd-to-repo bound in charge text, non-`---` first byte.

Final line: overall verdict token, exactly one of
DISPATCH-READY | DISPATCH-READY-WITH-AMENDMENTS | NOT-DISPATCH-READY
(apply to both charges; note per-charge exceptions if any).
