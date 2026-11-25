You are an independent pre-dispatch judge for FIVE staged capture charges.
Review ALL under the five fixed lenses:
- attribution/captures/CHARGE-ATTR-CAP-LOB-CLIENTS-v1.md (sha256 0bdca2d0a5e5b5fea77fd5bbbf03e7420d28a6854360e17cabaff3cb8862c65c)
- attribution/captures/CHARGE-ATTR-CAP-GEOCACHE-v1.md (sha256 524ebd4bdd5fcba94c7734c117a3f73a7cfcb5641a2a01c73ac1fa726056a304)
- attribution/captures/CHARGE-ATTR-CAP-E8-CRS-TOPCLUSTERS-v1.md (sha256 2f0d27f3cc4b8848488432092876d46d470cfd6000c04e47be892cac85d9f684)
- attribution/captures/CHARGE-ATTR-CAP-TIF-PDFS-v1.md (sha256 8ed609077cb9dabab04bd01ad04ff7841141ba2b03a90e71d9839c25265088ae)
- attribution/captures/CHARGE-ATTR-CAP-ISBE-FINANCE-v1.md (sha256 31b67e7cf6098c5f12137d810f9105b64fe6481611fde59ae99211401c384767)
DO NOT launch anything. Disk-only verification; NO network probes; max 5
spot-checks total. Append lenses INCREMENTALLY to
attribution/reviews/judge-verdict-augment-suite.md (create first with a
header); per-charge dispositions at the end.

Author-supplied pre-computed facts (trust; spot-verify at most 5):
- Gated cluster-portfolio (13974e2): cluster_portfolio.csv 4,042 rows (4,041 clusters + NO-ADDRESS group), address_key format 'MAILSTREET|CITY|ZIP', close file pins output shas.
- E5/E3 count-then-capture precedent ran CAPTURE-CLEAN today (commits aace65f, f60a508) with magnitude guard + gate live re-query.
- g8p5-y4m5: cityportal dataset previously probed in the dossier targeted-clark resolution (commit 96ca3d4, 10-row targeted slice retained) — NO full-universe count exists; charge uses count-then-capture.
- Census geocoder is KEYLESS for geocoding; batch endpoint geographies/addressbatch accepts multipart POST, 10k lines max (skill record).
- E8 CRS scout recipe in manifest-candidates-B.md (E8 PROBED; ASP.NET form, anti-forgery token, free summaries, images cost money).
- E6 gated: 1,006 attachment links with blob paths; eLMS attachment content NOT text-indexed; 213/318 titles carry addresses; LAWSON-RECORD (staged, sha 93bc33ec…) D1 will carry extracted_address + parse_ok.
- ISBE: elections.il.gov Campaign Disclosure, browser-driven CommitteeDetail.aspx + CDPDFViewer session links (skill record).
- TIF-PDFS and ISBE both expect pdftotext/pypdf availability on this host — check tool availability at disk as a spot-check if budget allows.

LENSES:
L1 EXECUTABILITY per charge — caps (20/15/40/35/40) plausible; phase structure (ISBE discovery→capture; TIF-PDFS selection→download→extract) bounded?
L2 ACCEPTANCE INTEGRITY — count-then-capture guards well-defined where no prior pinned count exists (LOB-CLIENTS)? Per-lane FAILED semantics (E8, TIF-PDFS) well-defined? YEAR-COVERAGE table (ISBE) specified?
L3 ATTRIBUTION/DATA SAFETY — pins sufficient; any unpinned claim (e.g. geocoder batch field names, CRS recipe, ISBE URL shapes — are they cited to pinned artifacts or flagged as at-retrieval-time verification)?
L4 BOUNDARY — facts-only walls (E8 grantee verbatim, TIF-PIN candidates never assignments, ISBE no donor analysis) airtight? Precondition fail-closed mechanisms (GEOCACHE, TIF-PDFS)?
L5 COORDINATION — five disjoint output trees; which can run concurrently vs precondition-ordered (TIF-PDFS blocked on LAWSON-RECORD dispatch+gate; GEOCACHE needs cluster-portfolio (gated) only); GOAT lanes, session persisted, cd bound, non-`---` first bytes.

Final line: overall verdict token, exactly one of
DISPATCH-READY | DISPATCH-READY-WITH-AMENDMENTS | NOT-DISPATCH-READY
(per-charge dispositions noted).
