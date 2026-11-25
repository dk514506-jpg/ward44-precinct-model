# entity-resolution-clark.md — FINAL, LABELED RESCUE (orchestrator-authored)

RESCUE LABEL: the original seat (targeted-clark-v1, kimi-k2.7-code) completed
Lane 1 (CRS: 24 document-detail captures + both PIN tables + result pages)
then died on the orchestrator's terminal timeout; the Lane-3 continuation
seat (targeted-clark-lane3) cap-killed at turn 15 leaving only two 522-byte
error-stub PDFs (deleted at gate). Per the two-death rescue rule, the
orchestrator completed Lane 3 and authored this close. Every value below is
measured from the retained raw files in this directory; gate record follows.

charge_id: CHARGE-ATTR-TARGETED-CLARK-v1 (as amended AMENDMENT-1/2/3;
contract sha 39c5c4b19a7e641f908ee8d906c75eb675eda77158e1b650e1bbd7d7555900ad)
probe_date: 2026-11-25
subject: beneficial-ownership probe — CLARK APTS LLC / CLARK APARTMENTS LLC

## LANE VERDICTS

### LANE 1 — CRS DEED/TRUST: CRS-CAPTURED
Both PIN chains fully captured (crs-resultbypin-*.html/txt + 24 doc
details). Raw files retained unmodified.

### LANE 2 — OPENCORPORATES: OPENCORP-NO-KEY (defined outcome)
No token exists in the environment (principal-confirmed pre-dispatch). Zero
requests made. Named unblocks: free OpenCorporates account (200 req/mo,
share-alike licence) or manual IL SOS lookup when the 504 record clears.

### LANE 3A — ZBA MINUTES: ZBA-CAPTURED (via Wayback Machine)
Live chicago.gov /dam/ URLs return Akamai 403 to non-browser clients
(attempt trail: urllib 403 x2, curl 403 x2 — recorded). Recovered from the
Internet Archive:
- zba-sep2019-minutes.pdf (229,408 B, PDF 1.5, 18 pp) — snapshot
  web.archive.org/web/20250310045950, retrieved 2026-11-25.
- zba-jun2021-minutes.pdf (204,855 B, PDF 1.7, 16 pp) — snapshot
  web.archive.org/web/20260714024449, retrieved 2026-11-25.
  CITE AS ARCHIVED COPIES (provenance rule); live-copy fetch via real
  browser not attempted (cost discipline).

### LANE 3B — LEGISTAR/eLMS: TRAILED, ZERO RESULTS
Bounded 3 attempts (400 on contains(title,...); 200 with $search
'"Clark Apartments"' returning 0 matters — elms-attempt2.json retained).
No City Clerk legislation names the entity.

### LANE 3C — PERMIT CONTACTS: PERMITS-CAPTURED
permits-contacts.csv (7 rows, city-wide contact-name search over slots
1-15) and permits-parcels.csv (7 rows, ward=44 + 3833/3839/3841 N Clark).
Query URLs recorded verbatim in query_census.txt.

## RESOLUTIONS

### Entity string: CLARK APTS LLC
- Owner of pins 14-20-104-006/007 (roll 2015-2026, owner_year.csv).
- Grantee of record on the 2016-06-01 warranty deed, doc 1616219145,
  $675,000, grantor BALAIS CONSUELO O (crs-doc-401583705.html/.txt):
  "Grantors: BALAIS CONSUELO O / Grantees: CLARK APTS LLC". Direct
  conveyance — NO trust number on the grantee line.
- Same-string mortgagor across the recorded chain (2016 mortgage doc
  1616219146, 2019 modification doc 1917155212).

### Entity string: CLARK APARTMENTS LLC
- PTAX-203 buyer of record on the same 2016 deed (slice-c-ptax203.csv).
- Mortgagor on the 2021 $3,245,000 Hinsdale Bank & Trust mortgage against
  the same collateral (crs-doc-430945825.txt) and grantee of its 2021
  release (crs-doc-432137115.txt); mortgagor on the 2025 Heartland Bank &
  Trust mortgages ($2,519,803 + $3,202,314, crs-doc-452698975 /
  452725475). Applicant of record on ZBA cases 463-19-Z (3839 N Clark) and
  239-21-S / 240-21-Z (3833 N Clark — third parcel, recorded not analyzed,
  per A8).
- OWNER-typed contact on 6 of 7 ward-44/Clark-Street permits 2019-2024
  (permits-*.csv).
- NOT present in owner_year.csv (judge F4, author-verified).
- SAME-HOLDING CONCLUSION: supported by (a) same-collateral successive
  mortgages under both strings, (b) PTAX buyer string on the founding deed,
  (c) identical permit-team across all filings. Mechanism label:
  registry-string-variant + same-collateral-financing. NOT independently
  confirmed by a state registry (no lane available).

### BENEFICIAL OWNERS (the principal's question)
NOT RESOLVED FROM PUBLIC RECORDS, and the reason is structural, not a gap
in effort: the LLC holds title DIRECTLY (no land trust — no trust number
exists anywhere in either PIN's recorded chain to follow), and Illinois
requires no public filing of LLC members/managers. No individual name
appears as grantor/grantee, trustor, ZBA agent/attorney ("Same as
applicant" — no representative named in either minutes file), or
OWNER/APPLICANT permit contact anywhere in the captured record. The
financing chain (Countryside Bank 2016 → Hinsdale 2021 → Heartland 2025)
names institutions only.
- PERMIT-INDIVIDUAL-CONTACT leads (non-conclusive, flagged per charge):
  COX, MICHAEL S — registered design professional / structural engineer on
  every LLC permit 2019-2024 (4 permits, incl. the 2020 nine-unit new
  construction and the 2019 demolition); MANGAN BUILDERS, INC. (GC);
  PAPA CTO CONSULTING (expediter). These are the LLC's recurring build
  team — recorded as leads, never as principals.
- Named unblocks for a future pass: free OpenCorporates account (registry
  tier); IL SOS manual lookup (declared 504/403 gap); FinCEN BOI registry
  is federal and closed to the public — no lane, do not re-attempt.

## MECHANISM-STATEMENTS
- deed-conveyance: CLARK APTS LLC took direct fee-simple title 2016-06-01
  (doc 1616219145) from CONSUELO O. BALAIS; roll ownership 2015+ aligns.
- trust-nominee: NONE FOUND — no trust number on any recorded document in
  either chain; mechanism absent, not blocked.
- registry-officer: OPENCORP-NO-KEY; IL SOS declared gap; beneficial-owner
  registry tier unreached.
- ptax-declaration: buyer of record CLARK APARTMENTS LLC, doc 1616219145D,
  recorded 2016-06-10, consideration $675,000, declaration id
  20160501606633, no additional buyers (supplement row empty).

## GATE RECORD (orchestrator)
- A1 PASS: every CRS claim cites a retained crs-*.html/.txt in this
  directory (file list + shas in the gate commit).
- A2 PASS: doc-1616219145 detail captured (crs-doc-401583705.*); grantee
  vesting verbatim above.
- A3 PASS: OPENCORP-NO-KEY; zero data requests; no token artifacts on disk
  (grep clean).
- A4 PASS: both entity strings carry RESOLUTIONS with trails.
- A5 PASS: 14-term grep = 0 hits across all deliverables and raw captures.
- A6 PASS: no api_token string anywhere in the stage directory.
- A7 PASS: close marker present (last line).
- A8 PASS: both ZBA case sets captured (archived copies, snapshot dates
  cited); 3833 N Clark recorded as a third-parcel fact only.
- Seat disposition: original seat artifacts complete for Lane 1 (checkpoint
  cadence held — zero data loss); continuation seat contributed nothing
  retrievable (two error-stub PDFs, deleted; stubs documented here).
- Quarantine: seat scratch scripts (run_crs.py, fetch_crs_details.sh, jar
  cookie file) moved to ../targeted-clark-quarantine/.

## ADDENDUM (2026-11-25, post-close principal lead — lobbyist-client filings)
Evidence file: lobbyist-clients-mangan-clark.csv (Socrata g8p5-y4m5
"Lobbyist Data - Clients", query URL in query_census.txt, sha16 4ab44bf5dc676de8).
Ten client registrations, all at 1607 W WAVELAND AVE (Mangan Builders at
1606 W Waveland), naming care-of individuals on a family of development
entities:
- CLARK APARTMENTS LLC C/O ROBERT & JOHN MANGAN (2018) — the probe subject.
- WELLINGTON DEVELOPMENT LLC C/O BOB MANGAN (2017).
- WRIGLEY FLATS LLC C/O JOHN & BOB MANGAN (2023).
- PAULINA FLATS LLC C/O JOHN & ROBERT MANGAN (2020).
- BOB & JOHN MANGAN C/O 4646 DAMEN LLC (2019); C/O 3720 ASHLAND LLC (2017).
- MANGAN BUILDERS (2022/2024/2025; -BRIAN DOHMEN 2024) — the GC named on
  every Clark Apartments permit (permits-contacts.csv).
Cross-references: Northside Properties, LLC (leasing agent on the 3839 N
Clark units, MLS listings by John Mangan; ARO dataset wyrz-5mk7 lists
Northside Properties Inc. at 773-883-1200) — same address, same principal.
MECHANISM LABELS: OFFICIAL-FILING-CARE-OF (lobbyist registrations are city
filings naming the individuals the entity operates through — the strongest
public attribution tier below the state registry); MANAGEMENT-OPERATION
(Northside = leasing/management arm). NOT a registry member/manager
record: beneficial ownership remains formally unconfirmed — but the
"family shell" hypothesis is now FALSIFIED IN THE OTHER DIRECTION: if any
party is behind the LLC, the documentary weight says the Mangans, not the
Balais family (who last appear at the 2016 sale, as sellers).

TARGETED-CLARK COMPLETE
