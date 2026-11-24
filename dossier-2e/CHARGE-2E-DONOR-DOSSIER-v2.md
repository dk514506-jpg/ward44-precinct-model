---
charge_id: CHARGE-2E-DONOR-DOSSIER-v2
supersedes: CHARGE-2E-DONOR-DOSSIER-v1 (kept for provenance; v1 verdict
  NOT-CONFORMANT by judge tencent/hy4-flash 2026-11-24, 12 findings — all
  addressed; fix map in dossier-2e/reviews/v1-fix-map.md)
subject: Donor-development dossier for Ald. Bennett Lawson (44th Ward) — retrieval and cross-match
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directive 2026-11-24 Discord DM — investigate whether
  Lawson donors (Peak, JBJ Properties, others) participated in Lakeview gentrification
addressee_seat: retrieval seat, deepseek/deepseek-v4.1-flash, cmd -p --yolo lane
status: STAGED — v2 post-judge; NOT DISPATCHED until principal ratifies
stage: /home/greenknight/ward44-model/dossier-2e
related_plan: /home/greenknight/ward44-model/dossier-2e/PLAN-stage-2e-donor-dossier.md
read_only_inputs:
  - /home/greenknight/ward44-model/verified/stage-5/ (R3-permits.csv = 1,310 data rows;
    NOTE: 5 columns only, NO applicant/owner fields)
  - /home/greenknight/ward44-model/tables/w44_parcels_stage8.csv (5,230 data rows;
    pin-level attributes; NO owner-name field)
  - /home/greenknight/ward44-model/tables/w44_precinct_master.csv (21 data rows)
  - /home/greenknight/ward44-model/tables/w44_institutions.csv (42 data rows)
measured_constraints:
  - "VERIFIED 2026-11-24 at disk: no verified dataset in ward44-model carries owner
    or applicant name strings (R5/R6 headers = pin/class/township/ward/lat/lon;
    R3 = issue_date/permit_type/ward/lat/lon). The verified files contribute
    geometry/precinct keys only."
  - "AMENDED 2026-11-24 (principal direction: bulk over per-query): attribution
    route is BULK ward-scoped slices of Cook County open data — wvhk-k5uv
    (Parcel Sales: buyer_name/seller_name/sale_price/sale_date), 3723-97qp
    (Parcel Addresses: owner_address_name), it54-y4c6 (+dwt7-rycp, PTAX-203
    transfers incl. quit claims) — all sliced to the 5,230 in-ward pin10s and
    joined locally. CRS recordings portal (probed 200) is the G3c
    verification/fallback tier only: per-entity name queries, no bulk."
---

## AMENDMENT RECORD (2026-11-24, post-freeze review; all four approved by the principal)
- A-1: PRIMARY OBJECTIVE (b) rewritten — "permits with named applicant/owner"
  (v1 residue; no such fields exist in the verified data) replaced by parcel
  transactions + historical recorder activity on matched PINs.
- A-2: JOIN clause gains the declaration_id recovery for dwt7-rycp Additional
  Buyers (both files carry the key; no new retrieval).
- A-3: JOIN clause gains the roster x SLICE-J tax-sale buyer_name join
  (PRINCIPAL RULING 2026-11-24: permitted; hits labeled by true provenance).
- A-4: JOIN ROLE RULE added — HISTORICAL and CONTEXT objects are never
  name-joined; SLICE-HISTORICAL serves as activity context on matched PINs only.

## PRIMARY OBJECTIVE

Produce a donor-development dossier: for every real-estate-signature donor to
"Friends of Bennett Lawson" since 2019, a dossier row linking (a) the donation
record from public campaign-finance filings, to (b) that donor entity's property
activity inside Ward 44 — parcel transactions (sales, assessed-owner addresses,
PTAX-203 transfers incl. quit claims, tax-sale lien purchases) and historical
recorder activity on matched PINs — to (c) independently confirmed news coverage
of the named developments, keyed to the precinct each development sits in. A
deliverable that reports donations without the property join, or property without
the precinct key, fails this charge regardless of prose quality. Peak and
BJB Properties MUST receive explicit resolution — confirmed hits or declared
absence — in the dossier itself, never silence (see A3, A6). PRINCIPAL RULING
2026-11-24: the entity the principal referred to as "JBJ Properties" is BJB
Properties, Inc. (the filings' exact string; "JBJ" is a transposition) — all
references to JBJ in this charge and its deliverables read as BJB; the
ABSENT-DECLARED trail for the literal string "JBJ" remains on record as
measured.

## SECONDARY GOALS (dependency order)

- G0 SOURCE MANIFEST LOCK: before any retrieval, write dossier-2e/source_manifest.csv
  — one row per retrieval: source_id, endpoint/URL, exact query or dataset id,
  fields selected, retrieval timestamp, sha256 of the captured file. No retrieval
  outside the manifest. This is the charter's manifest-lock step made into an
  artifact; the gate (A9) checks it.
- G1 DONOR CENSUS: full itemized donor pull from ISBE D-2 filings, all periods
  since 2019, plus Socrata lobbyist-contribution rows (p9p7-vfqc) naming Lawson.
  Output: tables/donor_census.csv (donor, employer/occupation, address, amount,
  date, source doc id, source kind). Real-estate signature flag per row, by
  MECHANICAL rule only: (i) occupation/employer string contains one of the
  enumerated class tokens [developer, real estate, property management, landlord,
  REIT, holdings, construction, builder, apartments, properties] (case-insensitive),
  or (ii) source_kind = LOBBYIST-GIFT (a p9p7-vfqc row). No client-relationship
  inference: a lobbyist row is flagged as a lobbyist gift, full stop; whose
  clients the lobbyist has is never inferred or reported.
- G2 ENTITY ROSTER: for each flagged donor, the exact legal entity name(s) and
  observed variants, each backed by the filing line or SOS record it derives from.
  Output: tables/donor_entity_roster.csv (donor, entity, variant, evidence_ref).
  This roster IS the canonical variant table — the join authority for G3 and the
  artifact the orchestrator's re-verification runs against. Peak and JBJ get
  explicit rows with resolution status CONFIRMED / ABSENT-DECLARED.
- G3 IN-WARD PROPERTY CROSS-MATCH (BULK route, amended 2026-11-24 twice: bulk
  ward-scoped slices per principal direction; slices PRE-CAPTURED by
  CHARGE-2E-SLICES-DONOR-v1 as frozen reference material):
  REFERENCE MATERIAL (FROZEN 2026-11-24; do NOT re-retrieve): the consolidated
  reference manifest is dossier-2e/slices/REFERENCE-MANIFEST-2e.csv (sha256
  5feb92118ffd49c000ff2d78c7a30af4dcf0065577688d48d2c5cf12c2f64dbe at freeze, re-verified at dispatch) — 11 objects, roles DONOR/HISTORICAL/CONTEXT:
  SLICE-A slice-a-parcel-sales.csv (35,985 rows), SLICE-B
  slice-b-parcel-addresses.csv (457,565), SLICE-C slice-c-ptax203.csv
  (19,765), SLICE-C-ADDL-PINS slice-c-additional-pins.csv (5,213;
  declaration_id joins to SLICE-C), SLICE-HISTORICAL
  historical/slice-historical-4f2q-h3b7.csv (6,980 logical rows; 16,549
  physical lines — multi-line location field, seat-declared ambiguity),
  CONTEXT layers (E demolitions 2,010; G crashes 46,739; I TIF 5+18; J
  tax-sale buyers 209; census leg w44_context_census.csv 460 rows / 23
  tracts). FIRST ACTION: verify every sha256 in REFERENCE-MANIFEST-2e.csv
  reproduces at disk; a mismatch is a STOP-and-report condition, never a
  silent re-retrieval. If absent or unverified, STOP and report NOT-DONE
  with the named blocker — never substitute live retrieval.
  JOIN ROLE RULE: the donor property join runs against DONOR-role captures
  (SLICE-A/B/C/ADDL-PINS) plus the two named exceptions above (dwt7-rycp via
  declaration_id; SLICE-J per principal ruling). HISTORICAL and CONTEXT-role
  objects are never name-joined; the census leg, demolitions, crashes and TIF
  remain ward-context layers outside the dossier's donor join entirely.
  JOIN: exact-match roster entity strings against buyer_name / seller_name /
  owner_address_name / mail_address_name / PTAX buyer-seller names across the
  frozen DONOR-role captures, PLUS: (i) SLICE-C-ADDL-BUYERS recovery — join
  dwt7-rycp buyer names to the main PTAX capture via declaration_id (present in
  both captured files; no new retrieval); (ii) SLICE-J tax-sale buyers —
  exact-match roster entity strings against buyer_name (PRINCIPAL RULING
  2026-11-24: the roster x J join is PERMITTED; hits are labeled by their true
  provenance — tax-sale lien purchases, with year and PIN — and reported in the
  dossier's property section with that label). The historical slice
  (SLICE-HISTORICAL) is NOT a name-join surface — it carries no person/entity
  names; it is used only as ACTIVITY CONTEXT on already-matched PINs
  (document_type, dates, consideration for foreclosures/mortgages/quit claims
  2013-2015), cited in matched entities' sections as labeled history.
  NO fuzzy matching; no field corrected to force a match.
  Near-misses -> tables/donor_tier2_unverified.csv.
  G3c CRS VERIFICATION TIER (cookcountyclerkil.gov recordings system, probed
  200 2026-11-24): per-entity name queries ONLY for (a) roster entities with
  zero frozen-capture hits, and (b) a sample of confirmed hits for
  cross-verification. Manual-query cadence with courtesy delays; NO bulk
  attempt against CRS; free index summaries only (document images are paid -
  never purchased).
- G4 NEWS TIE-IN: for each entity with confirmed in-ward property activity,
  targeted search for named developments; each tie carries URL + publication
  date + verbatim supporting sentence. Unconfirmed claims stay in tier-2.
  Output: tables/donor_news_ties.csv.
- G5 DOSSIER ASSEMBLY: deliverables/donor-development-dossier.md — one section
  per confirmed entity, WITHOUT EXCEPTION: every roster entity with confirmed
  in-ward property activity gets its own section (donations (amount/date/source),
  in-ward property (permit number/address/PIN/precinct), news ties (URL/date),
  precinct geography) — the dossier covers ALL real-estate-signature donors with
  confirmed hits, not only the principal's named entities; Peak and BJB are
  guaranteed by name, they are not the scope.
  Plus a RESOLUTIONS section covering every explicitly-named principal question
  entity (Peak; BJB Properties — principal-ruled 2026-11-24 as the entity
  intended by "JBJ") and every ABSENT-DECLARED roster entity: one paragraph of
  facts + the search trail. Plus an UNVERIFIED TIER-2 appendix: every tier-2 row
  rendered as a one-line entry labeled UNVERIFIED — the dossier must never state
  a tier-2 item as fact. Top-of-file banner: FACTS ONLY — EDITORIAL LAYER BELONGS
  TO THE PRINCIPAL.
- G6 CLOSE REPORT: dossier-2e/close-report-2e.md — schema: (1) per-goal DONE/
  NOT-DONE with artifact paths; (2) per-period itemized-total reconciliation
  table (A1); (3) declared-gaps list with named blockers; (4) ambiguities
  encountered and the non-goal-adjacent reading taken; (5) cost note (the seat
  does NOT write cost — orchestrator reads the session ledger).

## RULING CONTEXT (do not reopen)

- Messaging role of the orchestrator = EDITORIAL ONLY (standing ruling). This
  charge produces factual dossiers; no messaging, framing, or recommendation.
- Gaps are declared, never backfilled (ward44 charter rule). No fuzzy matching
  is a hard rule — one wrong attribution is defamatory.
- Staging: ALL seat writes go inside /home/greenknight/ward44-model/dossier-2e/
  only. The orchestrator owns git; the seat never runs git commands.
- Sources are public record only: ISBE filings, Socrata datasets, SOS entity
  registry, dated news coverage. No FOIA, no paid databases, nothing behind
  logins or paywalls.

## ACCEPTANCE (each with falsifier)

- A1 donor_census.csv exists; per-period sums reconcile against the D-2 filings'
  own reported itemized totals, printed per period in the close report. Under the
  D1 fallback the census rows carry census_basis=PRIMARY|FALLBACK and the
  reconciliation runs against the fallback source's own published totals
  (chicagopolitics.org aggregate), labeled FALLBACK; a fallback with NO
  reconcilable total is a declared gap, not a silent pass. FALSIFIER: any period
  whose sum differs from the applicable source total by > $0.01 without a
  reconciling note, or a donor string appearing in a source but absent from the
  census.
- A2 roster covers 100% of census rows flagged by the G1 mechanical rule, each
  entity entry carrying an evidence_ref resolvable to a filing line or SOS
  record. FALSIFIER: any flagged donor with no roster row; any evidence_ref that
  does not resolve; any entity admitted on name similarity alone.
- A3 Peak and JBJ each carry an explicit roster resolution row AND a RESOLUTIONS
  paragraph in the dossier. An ABSENT-DECLARED trail must name >= 3 distinct
  sources queried, >= 5 exact string variants tried, and the query date. FALSIFIER:
  either name absent from roster or dossier; an absence trail with fewer than
  the named minimums.
- A4 donor_property_hits.csv contains only exact-string matches against the
  roster as published. The seat prints the join code it ran plus match counts;
  the orchestrator re-runs that same code against the captured source files and
  must reproduce the counts. FALSIFIER: re-run counts differ; any sampled row's
  joined fields not reproducible from the manifest-locked captures; any tier-2
  string appearing in the hits file.
- A5 every news tie carries URL + date + verbatim sentence, and at gate time the
  URL resolves 2xx AND the sentence appears in the fetched text. A 403/bot-block
  is not a pass: the tie is marked UNVERIFIED-RESOLUTION with the curl transcript
  attached, and moves to tier-2. FALSIFIER: any tie lacking a field; any URL
  whose fetched text lacks the sentence; any 403-case not marked.
- A6 dossier sections exist only for entities with confirmed hits, PLUS the
  RESOLUTIONS section (A3) and the tier-2 appendix — both mandatory even if
  empty-as-of-no-findings (each states its emptiness explicitly). Every fact in
  the dossier traces to a table row (orchestrator spot-checks 5 facts across
  sections). Facts-only check: grep the deliverable for the stems [gentrif,
  corrupt, pay-to-play, kickback, upscale, displac, speculat, patronage, shady,
  scheme, "tied to", "linked to", "bought the alderman", capture] — zero hits
  required outside the verbatim-quoted news sentences. FALSIFIER: any untraceable
  fact; any grep hit outside quoted material; a missing RESOLUTIONS or tier-2
  section.
- A7 provenance gate: raw/ holds every source capture with per-file sha256 in
  source_manifest.csv (G0). "Cited," for this gate, means: the row carries a
  source ref resolvable to a source_manifest row or a dated URL. Every donor,
  property, and news row in tables/ and the dossier MUST be cited in this sense
  (the census is row-level sourced, so it contains no uncited rows by
  construction). What is forbidden is committed content with NO resolvable
  source: uncited donor rows, uncited property claims, or bulk third-party
  donor data copied beyond the sourced rows. FALSIFIER: any row whose source
  ref does not resolve; any manifest capture missing its sha; any committed
  donor-related row lacking a resolvable source ref.
- A8 every declared gap carries the named blocker in the close report. EMPTY
  slots stay EMPTY with reasons, never filled with plausible values. FALSIFIER:
  any measured-format slot carrying a value the artifacts do not support.
- A9 manifest-lock gate: source_manifest.csv exists BEFORE any raw/ capture
  (file timestamps ordered), covers every capture including the PRE-LOCK-PROBE
  row (marked as such), and no capture lies outside it. FALSIFIER: a raw/ file
  absent from the manifest; a manifest row with no capture; an unmarked probe
  row or a probe that captured bulk data.

## NON-GOALS

- No target-sheet construction, no persuadability scoring (deferred, plan G6).
- No messaging, framing, or recommendation text of any kind.
- No FOIA filings, no purchased data, no scraping behind logins or paywalls.
- No writes outside /home/greenknight/ward44-model/dossier-2e/ (read-only access
  to the ward44-model inputs listed in front matter).
- No git operations by the seat (orchestrator commits at close).
- No attempt to obtain owner names from non-public or login-walled sources.

## DEFECT LEDGER (known residuals this charge carries or names)

- D1: ISBE filing retrieval may hit PDF-viewer endpoints that resist programmatic
  download; fallback per A1 (labeled FALLBACK, reconciled against the fallback's
  own totals). The fallback never becomes unlabeled primary.
- D2: permit applicant fields reflect the applicant of record at application, not
  necessarily the current owner; dossier rows carry the field's meaning verbatim.
- D3: entity variants not present in any public record cannot be discovered; the
  roster is complete only over discoverable variants — declared limitation.
- D4: news coverage behind paywalls is cited by headline + date only, marked
  UNVERIFIED-FULL-TEXT, never paraphrased from memory; same treatment for any
  403-resolved URL per A5.
- D5: deed-level ownership may be unreachable without login/recorder portals
  blocking automation; if so, property attribution rests on permit applicants
  only, and the close report names this as the coverage limit.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- Ward 44 = 21 precincts (w44_precinct_master.csv, 22 lines incl. header).
- R3-permits.csv = 1,311 lines incl. header (1,310 data rows).
- w44_parcels_stage8.csv = 5,231 lines incl. header (5,230 data rows).
- Re-derive each at disk; if any differs, report the measured value and the
  difference. Never tune to match.
