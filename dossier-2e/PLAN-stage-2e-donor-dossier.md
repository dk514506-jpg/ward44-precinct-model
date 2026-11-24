# PLAN — Stage 2e: Donor–Development Dossier (Lawson real-estate money)

Written: 2026-11-24. Orchestrator: Silvey. Principal: Dallas (Discord "DallyBob").
Status: STAGED — pending judge QA review, then principal ratification before dispatch.
Staging note: this dossier stage is staged SEPARATELY from the ward44-model repo
(workspace: ~/ward44-dossier, own git). The main repo's stage sequence and ledger
are untouched; the dossier reads the repo's VERIFIED data read-only.

## 0. Principal's question (verbatim intent)

Lawson has substantial real-estate money behind him. Did Peak, JBJ Properties, or
other Lawson donors participate in the gentrification of Lakeview? The dossier
exists to answer that question from public records only, with every hit provenance-
backed and every miss honestly declared.

## 1. What we already hold (verified, in-repo)

- Stage 5: 1,310 in-ward building permits; 18,003 assessor parcels; affordable-
  housing and 311/crime layers. All sha-gated.
- Stage 8/8b: 5,230 in-ward parcel records by pin (tables/w44_parcels_stage8.csv,
  gated by the stage-8 gate). NOTE verified 2026-11-24: this table carries
  pin/class/value/geometry attributes only — NO owner-name field, and neither do
  R5/R6/R3. Person/entity attribution requires NEW retrieval (see S6).
- Stage 6: 41 institutions with verbatim boundaries.
- Stage 7 fold: w44_precinct_master.csv 21x92 — the precinct key every dossier
  row can be attached to.

## 2. Sources (public record only; scout verifies before manifest lock)

S1. Illinois State Board of Elections D-2 filings — "Friends of Bennett Lawson,"
    all reporting periods since 2019. Itemized receipts name donor, employer/
    occupation, address, amount, date. (Confirmed live 2026-11-24: filings exist
    and are retrievable; chicagopolitics.org aggregates the same data and already
    shows real-estate-heavy top donors — Core Spaces/Lifshin $19,200; Surf
    Development $14,500; JAB Real Estate/Campise $14,000 + $6,500; DLG
    Management/Gassman $13,500; Realtor PAC $12,000.)
S2. City of Chicago lobbyist-contribution dataset (Socrata p9p7-vfqc, CSV).
    Named gifts to Lawson from registered lobbyists, incl. Airbnb-sponsored PAC
    route. Machine-readable.
S3. Illinois SOS entity search — exact legal names, registered agents, name
    variants for the donor-entity roster (Peak, JBJ, etc.).
S4. Targeted news record (Block Club Chicago, Pioneer Press) on named Lakeview
    developments. Already-known Lawson-linked projects: 2800 N. Sheridan
    355-unit tower (Continuum/Antunovich/CDP); Briar Street Theatre
    redevelopment; Cubs parking expansion (Chicago Realty Ventures).
S5. In-repo verified data (precinct master, institutions, parcels) for precinct
    keys and geography. Read-only. These files carry NO owner/applicant strings
    (verified at disk 2026-11-24), so they key geography, not attribution.
S6. City of Chicago building-permits dataset queried WITH applicant/contact
    fields selected (the verified R3 was trimmed to five columns and has none).
    This is the primary property-attribution source for G3.

## 3. Method (charter discipline: scout -> manifest lock -> retrieve -> gate -> commit)

G1. SCOUT (seat): pull Lawson's full D-2 history since 2019; enumerate all
    itemized donors; flag real-estate/developer/property-manager/lobbyist
    signatures (employer string patterns + Socrata lobbyist rows). Output:
    donor census with counts, per-donor totals, occupation tags.
G2. ROSTER (seat, gated): donor-entity roster — exact legal names + observed
    variants per entity, each entry carrying the filing line(s) it derives from.
    Peak and JBJ specifically resolved: every plausible legal string checked at
    SOS and ISBE; absence recorded as a declared gap, never assumed.
G0. MANIFEST LOCK (seat, first action): write source_manifest.csv — endpoint,
    query, fields, timestamp, capture sha256 — BEFORE any retrieval; every later
    capture must appear in it (charge A9).
G3. CROSS-MATCH (seat, gated): exact-match join of the roster against
    (a) building-permits applicant/contact fields freshly retrieved with those
    fields selected (S6), and (b) any publicly reachable deed/recorder index
    (optional; if unreachable, declared gap). The verified repo files join as
    GEOGRAPHY (precinct keys, PINs), not as attribution. NO fuzzy matching: a
    match requires an exact entity-string or roster-backed variant hit;
    near-misses are recorded as TIER-2 UNVERIFIED, visibly separated.
G4. NEWS TIE-IN (seat): for each confirmed donor-entity with in-ward property
    activity, targeted search for the named developments; verify each claimed
    tie with a dated, URL-cited source. Anything not independently confirmed
    stays in the unverified tier.
G5. DOSSIER (seat, gated): the deliverable — per-entity dossier rows keyed to
    precincts (via master table): donations (amount/date/source), in-ward
    property (parcel/PIN/address), permits (number/type/date), news ties (URL/
    date), and the precinct geography of each development.
G6. TARGET-SHEET FEED (deferred): precincts with donor-linked development feed
    the persuadability model as a grievance-relevance signal. Not built in 2e;
    this plan records the dependency.

## 4. Guardrails (binding)

- FACTS ONLY. Every dossier row states amount, date, entity, parcel, permit, URL.
  No characterizations ("gentrifier", "wrongdoing") anywhere in the deliverable;
  the juxtaposition speaks. The editorial layer is the principal's alone
  (orchestrator messaging = EDITORIAL ONLY, standing ruling).
- Attribution safety: exact-match joins only; one wrong attribution is defamatory
  and fatal. Name-variant admissions require an SOS/filing document behind them.
- Gaps declared, never backfilled (charter rule). If Peak/JBJ have no Lakeview
  footprint, the dossier says so plainly.
- Census key handling: n/a to this stage (no Census API use).
- Redaction gate at close: no seat may commit raw D-2 PDFs with unrelated
  private donors' data beyond what the dossier cites; bulk raw filings stay in
  raw/ uncommitted, dossier cites line-level facts.

## 5. Independence and staging

- Staging: dossier-2e/ is a self-contained subtree of the ward44-model repo,
  separate from the numbered stage sequence. The seat writes only inside it and
  never runs git; the orchestrator commits at close. The main ledger gains a
  pointer note only AFTER the dossier gates PASS.
- Judge QA (this review): tencent/hy4-flash via OpenRouter reviews plan + charge
  before any dispatch. Judge independence: judge != retrieval seat model
  (deepseek-v4.1-flash) and != orchestrator.
- Cost lane: retrieval seat = cmd -p --yolo -m deepseek/deepseek-v4.1-flash
  (GOAT billing, session persisted) per standing lane. Judge = OpenRouter
  (opencode lane), live-verified 2026-11-24.

## 6. Open items for the principal

- None blocking. One note: if the principal has donor names beyond Peak/JBJ from
  campaign knowledge, hand them to the scout as LEADS (they accelerate G2 but the
  census stays exhaustive — leads do not replace the full pull).
