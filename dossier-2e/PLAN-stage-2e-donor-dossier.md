# PLAN — Stage 2e: Donor–Development Dossier (Lawson real-estate money)

Written: 2026-11-24. Orchestrator: Silvey. Principal: Dallas (Discord "DallyBob").
Status: STAGED — pending judge QA review, then principal ratification before dispatch.
Staging note: this dossier stage is a self-contained subtree of the ward44-model
repo at dossier-2e/ — separate from the numbered stage sequence. The seat writes
only inside it and never runs git; the orchestrator commits at close. The main
repo's ledger sequence is untouched; the dossier reads the repo's VERIFIED data
read-only.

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
- Stage 6: 42 institutions with verbatim boundaries (measured 2026-11-24:
  w44_institutions.csv = 42 data rows; the ledger's "41 orgs" was the
  institutions-scout stage count, superseded by the fold-era table).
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
S6. BULK ward-scoped property slices (amended 2026-11-24, principal direction):
    Cook County open data, sliced to the 5,230 in-ward pin10s — Parcel Sales
    wvhk-k5uv (buyer/seller names, price, date, deed type); Parcel Addresses
    3723-97qp (owner + taxpayer names); PTAX-203 it54-y4c6 (transfers incl.
    quit claims); optional historical recorder set 4f2q-h3b7 (2011-2015). All
    free, machine-readable, joined locally. CRS recordings portal serves as
    per-entity verification/fallback only.

## 3. Method (charter discipline: scout -> manifest lock -> retrieve -> gate -> commit)

G0. MANIFEST LOCK (seat, FIRST action, before any other goal): write
    source_manifest.csv — endpoint, query, fields, timestamp, capture sha256 —
    covering every capture; every later capture must appear in it (charge A9).
    One bounded PRE-LOCK-PROBE is permitted before the lock (see below).
G1. SCOUT (seat): pull Lawson's full D-2 history since 2019; enumerate all
    itemized donors; flag real-estate/developer/property-manager/lobbyist
    signatures (employer string patterns + Socrata lobbyist rows). Output:
    donor census with counts, per-donor totals, occupation tags.
G2. ROSTER (seat, gated): donor-entity roster — exact legal names + observed
    variants per entity, each entry carrying the filing line(s) it derives from.
    Peak and JBJ specifically resolved: every plausible legal string checked at
    SOS and ISBE; absence recorded as a declared gap, never assumed.
    PRE-LOCK-PROBE: before the lock, ONE bounded probe (<= 2 calls, field
    names/headers only, no bulk capture) is permitted to confirm any dataset's
    field names/pagination; the probe itself is recorded as a manifest row
    marked PRE-LOCK-PROBE. All substantive captures follow the lock. (The S6
    field names were already probe-verified by the orchestrator 2026-11-24 and
    are stated in the charge, so the seat should normally need no probe.)
G3. CROSS-MATCH (seat, gated, BULK route): capture the ward-scoped S6a-S6c
    slices (chunked pin10 IN queries over the 5,230 in-ward pin10s), then
    exact-match join of the roster against buyer_name / seller_name /
    owner_address_name / taxpayer names across the captured slices, locally.
    CRS recordings portal = per-entity verification/fallback only (G3c). The
    verified repo files join as GEOGRAPHY (precinct keys, PINs), not as
    attribution. NO fuzzy matching: a match requires an exact entity-string or
    roster-backed variant hit; near-misses are recorded as TIER-2 UNVERIFIED,
    visibly separated.
G4. NEWS TIE-IN (seat): for each confirmed donor-entity with in-ward property
    activity, targeted search for the named developments; verify each claimed
    tie with a dated, URL-cited source. Anything not independently confirmed
    stays in the unverified tier.
G5. DOSSIER (seat, gated): the deliverable — per-entity dossier rows keyed to
    precincts (via master table): donations (amount/date/source), in-ward
    property (parcel/PIN/address), permits (number/type/date), news ties (URL/
    date), and the precinct geography of each development.
G7. TARGET-SHEET FEED (deferred; charge G6 is the CLOSE REPORT — this item is a
    later stage, not part of charge 2e): precincts with donor-linked development
    feed the persuadability model as a grievance-relevance signal. Not built in
    2e; this plan records the dependency.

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
