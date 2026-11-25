# JUDGE VERDICT — CHARGE-ATTR-TARGETED-CLARK-v1 (as amended, AMENDMENT-1/2)

- Brief: attribution/reviews/brief-judge-targeted-clark-v1.md (executed verbatim)
- Charge under review: attribution/CHARGE-ATTR-TARGETED-CLARK-v1.md (184 lines, read in full)
- Judge seat: independent session model, different family from the kimi-k2.7-code execution seat (brief L3-5)
- Date: 2026-11-25
- Spot-verify budget used: 3 of 3 (brief L11; rules L42: max 3 disk spot-verifies beyond reading the charge)
- Protocol: append-only; one lens appended on completion; final line "JUDGE VERDICT COMPLETE"

## SPOT-VERIFIES (3/3 — then trusted per brief L11)

- SV1 PTAX row: dossier-2e/slices/slice-c-ptax203.csv:153 = `14-20-104-007-0000,CONSUELO O. BALAIS,CLARK APARTMENTS LLC,675000.0,Warranty Deed,2016-06-10T00:00:00.000,1616219145D,Cook`. Matches charge L47-50 (doc 1616219145D, recorded 2016-06-10, seller CONSUELO O. BALAIS, buyer CLARK APARTMENTS LLC, consideration 675000.0). The charge claims "both PIN rows" only for slice-a-parcel-sales.csv (charge L45); no contradiction — but note the PTAX buyer string on pin 007 is CLARK APARTMENTS LLC while the roll string on the same pin is CLARK APTS LLC (see L1-F4).
- SV2 Owner roll: dossier-2e/dossier-work/d-ownership/owner_year.csv:142-197 — pin 1420104006: JUANA BALAIS 1999-2004 (L142-147), ANTONIO FS BALAIS 2005-2014 (L148-157), CLARK APTS LLC 2015-2026 (L158-169); pin 1420104007: JUANA S BENITO BALAIS 1999-2004 (L170-175), ANTONIO FS BALAIS 2005-2014 (L176-185), CLARK APTS LLC 2015-2026 (L186-197). Matches charge L51-52 and brief L14-16. Two discrepancies against the charge's frozen context surfaced here — recorded as L1-F4 and L1-F5, not as spot-verify failures (the brief's fact 2 itself verifies).
- SV3 E8 recipe: attribution/scout/manifest-candidates-B.md:216-259 — E8 section present (L216); measured session flow GET / → 302 /Search, 92-char __RequestVerificationToken, POST submitButton=FullSearch (L226-232); submitButton no-op trap measured (L234-236); per-form token / no paired anti-forgery cookie (L238-243). Matches charge Lane 1 L58-61. Manifest carries freshness marker "Documents Indexed Through: 11-13-2026" (L223) — CRS live at authoring.

## L1 — ACCEPTANCE INTEGRITY

- A1 (charge L145-147): falsifier is mechanical — a claim with no raw file, or a raw file whose text lacks the cited names/numbers. Workable; the text-contains check also catches propagation of frozen-context errors into CRS lane claims (relevant to L1-F5).
- A2 (charge L148-151): answers the brief's L1 question directly — correctly disjunctive ("Document/Detail (or its absence + declared blocker)"), so it does NOT force an unperformable outcome; the blocker-trail branch mirrors the Lane 1 stop conditions (charge L79-80). Sound.
- A3 (charge L153-155): falsifier (officers/UBO claim without retained JSON; usage count exceeding 3 from the account_status delta) is workable — but A3 says "one of the four defined outcomes" while deliverable 1 (charge L131-133) names only THREE OpenCorporates outcomes (OPENCORP-RESOLVED / OPENCORP-NO-KEY / OPENCORP-COVERAGE-EMPTY). The fourth is undefined. FINDING L1-F1.
- A4 (charge L156-157): both-variants-with-declared-trails — workable.
- A5 (charge L158-161): 14-term grep list is inherited BY REFERENCE from CHARGE-ATTR-APPEAL-BEHAVIOR-v2, not inline here. Judge disk budget exhausted (3/3) — that file was not read, so the dependency is accepted on the charge's word. FINDING L1-F2 (cheap hardening: inline the term list or carry it in the close packet so the gate resolves no cross-charge reference).
- A6 (charge L162-163): first-8-chars token grep — workable.
- A7 (charge L164-166): close marker + LABELED RESCUE for cap-kill — workable.
- A8 (charge L167-172): capture-or-trail disjunction per ZBA case set; 3833 recorded-not-analyzed — workable.
- L1-F4 (factual, frozen context): charge L53-55 states "CLARK APTS LLC and CLARK APARTMENTS LLC both appear on the same two pins in owner_year.csv". The disk shows the two strings on DISJOINT pin pairs: CLARK APTS LLC on 1420104006/1420104007 (owner_year.csv:158-169, 186-197); CLARK APARTMENTS LLC on 1420104008 = 3837 N CLARK ST from 2018 (owner_year.csv:217-225) and 1420104009 = 3833 N CLARK ST from 2020 (owner_year.csv:247-253). The VARIANTS instruction itself survives — the variance is real but CROSS-SOURCE (PTAX buyer on pin 007 reads CLARK APARTMENTS LLC, slice-c-ptax203.csv:153, vs roll CLARK APTS LLC on the same pin, owner_year.csv:186-197) — but the citation sentence as written is inaccurate. AMENDMENT: reword to cross-source variance and note the roll's 008/009 APARTMENTS association.
- L1-F5 (factual, frozen context): charge L42-43 maps 1420104006 → 3839 / 1420104007 → 3841. owner_year.csv shows 1420104007 = 3839 N CLARK ST in every year (L170-197) and 1420104006 = 3841 N CLARK ST through 2020, flipping to 3839 N CLARK ST from 2021 (L142-147 vs L164-169). The static mapping appears swapped vs the roll. AMENDMENT: instruct the seat to record the address printed on each CRS capture as authoritative (A1's text-contains falsifier already fires on any propagated mismatch) and flag the 2021 roll-address flip on 006 as a re-observation item, not a resolved fact.
- L1 disposition: PASS WITH AMENDMENTS — falsifier machinery sound across A1-A8; A2 explicitly avoids the unperformable-outcome trap; L1-F1/F2/F4/F5 are drafting-hygiene corrections requiring no lane, budget, or scope change.

## L2 — LANE SAFETY

- CRS session flow: charge L58-61 transcribes the scout-measured manifest faithfully — GET / → 302 /Search minting the cookie jar, fresh 92-char __RequestVerificationToken, POST with inputField + EXACT submitButton=FullSearch (manifest-candidates-B.md:226-232); the mis-named-button 200-silent-no-op trap is named in the charge (L61) and measured in the manifest (L234-236). Adequately specified.
- Token freshness / cookie jar: manifest L241-243 documents that the token validates without a paired anti-forgery cookie on this deployment and that result GETs need no token — the charge's "Session flow verbatim" incorporation (L58) plus per-pin GET routes (L62-64) keeps the seat inside measured behavior. Residual: no explicit re-mint instruction if the token goes stale mid-lane; LOW risk under the one-query-per-document pacing (charge L76-77). Note for seat briefing, no amendment required.
- Trust-lane mechanics (collapse7 form, 4th token in document order, trust-number POST — charge L70-75) rest on manifest-B content below the judge's read window (read stopped at L259); per brief L19-20 the manifest is provenance of record — accepted without further disk verification (budget 3/3 exhausted).
- Cadence guards: "manual-paced, one query per document; no bulk, no images, no cart" (charge L76-77); Cloudflare/403 stop condition with 3 bounded attempts → CRS-BLOCKED (L79-80). Adequate hammering protection.
- Lane 2: token from environment ONLY, never printed/committed/logged (charge L84-86); account_status as FIRST action (L85-87); hard cap 3 data requests of the shared 200/mo budget (L82, L91; ruling context L182-183); NO-KEY is a defined blocked-close (L86-88). Adequate.
- Lane 3: two read-only Socrata queries with $where filters (charge L113-120); ZBA PDFs from the chicago.gov path family with URL+sha recording (L102-109); eLMS bounded at 3 attempts (L110-112, consistent with the manifest-B E6/E7 Legistar-blocked trail, manifest-candidates-B.md:200-212). No third-party scraping beyond named public documents (L127-128). Adequate.
- L2 disposition: PASS.

## L3 — BOUNDARY / ATTRIBUTION

- Lead-label rules present and mutually reinforcing: ZBA-AGENT — attorney/agent names in ZBA files are PRINCIPAL LEADS, "never auto-elevated to beneficial owner" (charge L108-109); TRUSTEE — trustee names are NOMINAL mechanism, labeled TRUSTEE (L73-75); PERMIT-INDIVIDUAL-CONTACT — individual owner/applicant-typed contacts shipped flagged with permit number, "never as conclusions" (L123-126).
- Name-similarity inference is barred by NON-GOALS: BALAIS-name individuals recorded as prior-chain facts, "never as LLC principals without a document saying so" (charge L176-178).
- Structural (not merely rhetorical) enforcement: primary objective requires every name to ship with its verbatim source line, facts only (charge L37-39); deliverable 1 requires a MECHANISM-STATEMENT per link restricted to four types (deed-conveyance / trust-nominee / registry-officer / ptax-declaration, L136-137) — a beneficial-ownership assertion without a document has no available mechanism type and no citation; A3 ties any officers/UBO claim to retained JSON (L153-155); A5's characterization grep runs over ALL deliverables INCLUDING raw captures (L158-161).
- Question posed by the brief (are the label rules sufficient to stop assertion of beneficial ownership without a document?): YES — the labels block elevation of agents/trustees/permit-contacts, the non-goals block inference, and the mechanism-statement + A3 + A5 interlock leaves no deliverable slot for an undocumented ownership claim.
- Residual observation (no amendment): the OpenCorporates officers array, if reached, IS a document (retained JSON per A3), so registry-officer mechanism claims are properly document-backed by construction.
- L3 disposition: PASS — label set + mechanism-statement requirement + A3/A5 interlock is sufficient.

## L4 — SCOPE

- 3833 N Clark recorded-not-analyzed: AMENDMENT-1 (charge L28-30) and A8 (L170-172) confine the third parcel to a recorded fact with source line — "RECORDED ... never analyzed beyond capture in this charge". Enforced.
- No bulk CRS: cadence rule (charge L76-77) + non-goals (L175-176). Enforced.
- OpenCorporates budget: max 3 data requests + 1 account_status (charge L82, L91, L182-183); NO-KEY pre-set by principal (L31-32, L86-88). A judge finding demanding registry resolution is out of scope by principal ruling (brief L20-22) — respected; no such finding made.
- Non-goals coherent: no opens by other owner strings, no bulk CRS, no document images, no IL SOS (declared gap 504/403, charge L181), no name-similarity inference (L174-178). Coherent with lanes and acceptance.
- Scope observation from SV2 (no amendment required): owner_year.csv at disk already associates CLARK APARTMENTS LLC with 1420104008 = 3837 N CLARK ST from 2018 (L217-225) and 1420104009 = 3833 N CLARK ST from 2020 (L247-253) — the dossier roll predates the AMENDMENT-1 ZBA discovery framing of 3833. No charge instruction conflicts with this; A8's recorded-not-analyzed rule and the non-goals hold as written. The L1-F4 amendment will surface the roll association to the seat cleanly.
- L4 disposition: PASS.

## L5 — EXECUTABILITY (40 turns)

- Lane 2 under the pre-set NO-KEY (charge L31-32, L86-88): ≈1 turn (env check + OPENCORP-NO-KEY close).
- Lane 1: session init 1-2 turns (GET / + GET /Search, charge L58-59); 2 pins × (POST search + GET ResultByPin) = 4 (L60-64); minimum Document/Detail fetches — 2016 warranty deed plus any DEED/TRUST/MTG touching the 2016 transfer (L65-69) ≈ 3-6 including capture writes; optional trust lane ≈ 2-3 (L70-75). Subtotal ≈ 10-15.
- Lane 3: 3a two ZBA PDFs + extraction ≈ 2-4; 3b one bounded eLMS check ≈ 1-2; 3c two Socrata queries + contact-slot capture ≈ 2-4. Subtotal ≈ 5-10.
- Deliverables: stub first + append per document (charge L142) ≈ 3-5; close marker 1 (A7, L164-166).
- Total estimate ≈ 20-30 of 40 turns — margin exists for one retry cycle per lane and for writing the declared blocker trails (CRS-BLOCKED / ZBA-BLOCKED / PERMITS-BLOCKED). Cap-kill is covered by A7's LABELED RESCUE (charge L164-166). Realistic.
- L5 disposition: PASS.

## FINAL VERDICT

- Findings requiring amendment (all cheap; none structural; no lane, budget, or scope change):
  1. L1-F1 — A3 "four defined outcomes" (charge L153) vs three named in deliverable 1 (L131-133): define the fourth outcome or correct to three.
  2. L1-F4 — frozen-context L53-55 "both appear on the same two pins in owner_year.csv" contradicted at disk (owner_year.csv:158-169,186-197 vs 217-225,247-253): reword as cross-source variance (roll CLARK APTS LLC on pins 006/007 vs PTAX buyer CLARK APARTMENTS LLC on pin 007, slice-c-ptax203.csv:153) and note the roll's APARTMENTS association with 008/009.
  3. L1-F5 — frozen-context pin→address mapping (charge L42-43) inverted/ambiguous vs the roll (owner_year.csv:142-197: 007 = 3839 all years; 006 = 3841 through 2020, 3839 from 2021): instruct capture-authoritative addresses and flag the 2021 roll-address flip on 006 as a re-observation item.
  4. L1-F2 (hardening) — inline the A5 14-term grep list in this charge or the close packet rather than inheriting by reference from CHARGE-ATTR-APPEAL-BEHAVIOR-v2 (charge L158-161).
- Mitigating control: A1's text-contains falsifier (charge L145-147) would catch propagation of findings 2-3 into any CRS lane claim at the gate; the amendments remove the ambiguity at the source.
- VERDICT: DISPATCH-READY-WITH-AMENDMENTS

JUDGE VERDICT COMPLETE
