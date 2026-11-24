# LINKING ANONYMOUS SHELL COMPANIES TO NAMED PROPERTY OWNERS — TACTICS & STRATEGIES
Ward 44 attribution investigation. Written: 2026-11-24. Orchestrator: Silvey
(working document for the principal; NOT a charge deliverable, NOT subject to
the data deliverable grep list — but every TACTIC here feeds seats that ARE).

## GOVERNING RULES (the campaign's own law, restated because they bind every tactic)
1. EXACT MATCHING ONLY. One wrong attribution is defamatory and fatal to the
   product. Near-misses ship in a visibly separate UNVERIFIED/quarantine tier.
2. Every asserted link carries a MECHANISM LABEL (co-mailing, shared
   practitioner, deed chain, employer string, license, court record, official
   act). An unlabeled connection fails any gate.
3. Facts only. The juxtaposition of facts is the argument; characterization is
   the principal's editorial layer.
4. Roster uniformity: no tactic samples by principal-named entities; every
   linkage ranges over the full universe, and overlap sections are defined by
   mechanism over the FULL roster.
5. Owner-of-record strings are NOT beneficial owners. Every finding states the
   mechanism and stops at what the record shows.

## THE LINK MECHANISMS AVAILABLE IN THIS JURISDICTION, RANKED BY STRENGTH

### Tier 1 — record-grade links (a court, registry, or official document ties person to entity)
- **T1. Full mailing-ADDRESS clustering.** The current capture carries mailing
  NAMES only; the source (3723-97qp) likely also carries mailing street
  address columns. Related holdings routinely share one mailing address while
  carrying different LLC names — this is THE classic shell-link, and it
  survives every name variance. Needs: the mailing-address supplement (scout
  E1), then a re-cluster of the 5,137-pin universe by exact normalized
  mailing address. Strength: HIGH. Cost: one bulk supplement + compute.
- **T2. Court dockets.** Eviction, foreclosure, contract, and personal-injury
  dockets name the LLC AND its managing agent/member under oath (plaintiff
  process requires a natural-person agent). Cook County Circuit Court case
  search is public and free; federal PACER covers bankruptcies (Schedule E/F
  and petitions name members). Match the LLC strings against our owner-string
  universe; harvest the natural persons; match THOSE against the roster and
  the owner-year table. Strength: HIGH (sworn identifiers). Cost: session
  cadence, bounded by roster size (95 entities) + top clusters.
- **T3. Business licenses (BACP).** Chicago business-license data carries legal
  entity, license-holder individual, and premises address. An individual
  holding licenses for multiple entity-names is a registry-grade link.
  Strength: HIGH. Cost: one bulk capture, ward-scoped.
- **T4. CRS deed chains + land-trust numbers.** Per-PIN chains give
  grantor→grantee timing; parcels held in trust carry a trust number, and
  CRS search by trust number links parcels sharing one trust. Where a deed
  or recorded affidavit names a beneficiary/trustee relationship, that is a
  direct link. Where the chain dead-ends at the trust, RECORD THE DEAD-END —
  the opacity is itself a finding. Strength: HIGH where it resolves; honest
  absence where it does not. Cost: manual cadence, free summaries only
  (document images are never purchased — standing ruling).
- **T5. Legistar official acts.** Ordinances, zoning recommendations, TIF
  approvals, and aldermanic-menu items name addresses/PINs and sometimes
  applicant entities. Joining official acts to our parcel-owner table
  associates OWNERS WITH OFFICIAL ACTS (the Lawson-association channel) —
  this is not an ownership link but it is the strongest ALDERMAN association
  evidence that exists. Strength: HIGH, mechanism = "named in the act."
  Cost: session-driven pages; heaviest capture of the set.

### Tier 2 — strong circumstantial links (mechanism-labeled facts, never read as ownership)
- **T6. Employer-string matching (already on disk, zero retrieval).** The
  donor roster carries donor + EMPLOYER fields (e.g., roster rows pair
  "Gassman, David" with "DLG Management"). Exact-match every employer string
  in the full 1,032-row census against the owner-string universe and cluster
  keys: individuals whose declared employer is an in-ward LLC = a fact of
  declared employment, a direct person↔entity link by the filer's own words.
- **T7. PTAX individual buyers ↔ cluster co-occurrence (on disk).** The
  additional-buyer capture (9,607 rows) names individuals on transfer
  declarations. An individual who appears as a PTAX buyer on one parcel and
  whose name string appears in a cluster's co-mailing set on another is a
  fact of co-occurrence across two record types — mechanism-labeled, never
  asserted as ownership.
- **T8. Sale-table participant networks (on disk).** 35,985 sales carry
  buyer_name/seller_name. Build a transaction-participant graph: names
  appearing repeatedly as buyers across the universe, sellers who
  transferred to parcel clusters, individuals who both sell as individuals
  and hold via LLC strings. Exact name matching only; street-artifact screen
  applies ("<N> <STREET> LLC" class).
- **T9. Practitioner co-representation (on disk).** 270 firms + agent names
  in the ward's appeal slice. Same firm/agent across multiple unrelated
  clusters = fact of shared professional representation — often the visible
  thread behind name-fragmented portfolios (e.g., one tax firm serving a
  fragmented 20-char-string family). Labeled, never read as common control.
- **T10. Lobbyist agent intersection.** Registered lobbying agents (E2)
  matched against practitioner firms and owner strings: a firm that both
  represents property owners before the review bodies AND lobbies the
  committee is a fact of dual-record appearance, labeled.

### Tier 3 — weak signals (use only as pointers to Tier 1-2 confirmation)
- **T11. News/press profiles.** Connect CRE, Block Club, Sun-Times pieces
  name principals of known buildings. Verbatim-quote tier with URL+date
  (the dossier's 16-tie discipline). Pointer, never evidence of a link.
- **T12. Entity-registry officers (IL SOS / OpenCorporates).** Registered
  agents and officers where reachable. IL SOS is a declared 403 gap;
  alternatives are scout items (E9). Where reachable, registry officers are
  actually Tier 1 — re-rank on availability.
- **T13. Website "About/Team" pages.** Roster-sized manual sweep; self-
  asserted, so pointer-tier only.

## TEMPORAL JUXTAPOSITION FRAME (the Lawson-association structure)
For any owner/cluster linked by T1-T5, record alongside: donation rows
(amount, date, filer) from the census; official-act rows (ordinance number,
date, PIN/address) from E5/E7; lobbyist-gift rows (E2). Output: parallel
timelines per entity, zero commentary. The dates sit next to each other; the
editorial layer reads them. A gate falsifier: no output row may pair a
donation with an act unless BOTH rows cite their source record id.

## WHAT WE DELIBERATELY DO NOT DO
- No fuzzy/similarity matching of names to entities (one wrong attribution).
- No beneficial-owner assertion beyond what a Tier 1 record states.
- No joining the CONTEXT layers (demolitions, crashes, TIF geography) into
  donor lanes — the separation gate stands.
- No aggregation below parcel/cluster level beyond what the charges state.
- No purchase of document images (CRS summaries are the free tier; standing).
- No new retrieval without a manifest lock; session-driven sources (Legistar,
  CRS, courts) get bounded-attempt-with-trail discipline like every other
  fragile source.

## EXECUTION NOTES FOR CHARGE AUTHORING
- T6, T7, T8, T9 are COMPUTE-ONLY over frozen captures — they need no scout
  and can run as a single scoped analysis charge the moment the principal
  orders it.
- T1 is the highest-yield single retrieval fix (mailing-address supplement);
  it should be the scout's first probe (E1) and, if the fields exist, the
  first capture.
- T2/T4/T5 are session-cadence products: size charges in SESSIONS not turns,
  with per-entity bounded attempts and a declared-gap close for dead ends.
- Every tactic's output inherits the campaign acceptance pattern: mechanism
  label on every link, exact-match spot-checks, facts-only grep, roster-
  uniformity falsifier, PRESERVED-DEFECTIVE discipline for any superseded
  artifact, and incremental close-file writes (the cap-proof construction).
