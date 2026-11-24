---
charge_id: CHARGE-2E-DONOR-DOSSIER-v1
subject: Donor-development dossier for Ald. Bennett Lawson (44th Ward) — retrieval and cross-match
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directive 2026-11-24 Discord DM — investigate whether
  Lawson donors (Peak, JBJ Properties, others) participated in Lakeview gentrification
addressee_seat: retrieval seat, deepseek/deepseek-v4.1-flash, cmd -p --yolo lane
status: STAGED FOR REVIEW — judge QA pending (tencent/hy4-flash via OpenRouter);
  NOT DISPATCHED until judge verdict consolidated and principal ratifies
stage: /home/greenknight/ward44-dossier
related_plan: /home/greenknight/ward44-dossier/PLAN-stage-2e-donor-dossier.md
read_only_inputs:
  - /home/greenknight/ward44-model/verified/stage-5/
  - /home/greenknight/ward44-model/verified/stage-8/
  - /home/greenknight/ward44-model/tables/w44_precinct_master.csv
  - /home/greenknight/ward44-model/tables/w44_institutions.csv
---

## PRIMARY OBJECTIVE

Produce a donor-development dossier: for every real-estate-signature donor to
"Friends of Bennett Lawson" since 2019, a dossier row linking (a) the donation
record from public campaign-finance filings, to (b) that donor entity's property
activity inside Ward 44 (parcels owned, permits applied for), to (c) independently
confirmed news coverage of the named developments, keyed to the precinct each
development sits in. A deliverable that reports donations without the property
join, or property without the precinct key, fails this charge regardless of prose
quality. Peak and JBJ Properties MUST receive explicit resolution — confirmed hits
or declared absence — never silence.

## SECONDARY GOALS (dependency order)

- G1 DONOR CENSUS: full itemized donor pull from ISBE D-2 filings, all periods
  since 2019, plus Socrata lobbyist-contribution rows (p9p7-vfqc) naming Lawson.
  Output: tables/donor_census.csv (donor, employer/occupation, address, amount,
  date, source doc id, source kind). Real-estate signature flag per row
  (employer/occupation string classes: developer, property management, real
  estate, landlord, lobbyist whose clients are real-estate firms).
- G2 ENTITY ROSTER: for each flagged donor, the exact legal entity name(s) and
  variants, each backed by the filing line or SOS record it derives from.
  Output: tables/donor_entity_roster.csv (donor, entity, variant, evidence,
  evidence_ref). Peak and JBJ get explicit rows with resolution status
  CONFIRMED / ABSENT-DECLARED (absence = named search trail, not a bare "none").
- G3 IN-WARD CROSS-MATCH: exact-match join of roster entity strings against
  verified stage-5 permits (applicant/owner fields), assessor parcel ownership
  strings, and the institutions layer. Output: tables/donor_property_hits.csv.
  Near-miss strings go to tables/donor_tier2_unverified.csv, visibly separated.
  NO fuzzy matching anywhere; no field is "corrected" to force a match.
- G4 NEWS TIE-IN: for each entity with confirmed in-ward property activity,
  targeted search for named developments; each tie carries URL + publication
  date + verbatim supporting sentence. Unconfirmed claims stay in tier-2.
  Output: tables/donor_news_ties.csv.
- G5 DOSSIER ASSEMBLY: deliverables/donor-development-dossier.md — one section
  per confirmed entity: donations (amount/date/source), in-ward property
  (PIN/address/precinct), permits (number/type/date), news ties (URL/date),
  precinct geography. Facts only; no characterization (see guardrails).
  Top-of-file banner: FACTS ONLY — EDITORIAL LAYER BELONGS TO THE PRINCIPAL.

## RULING CONTEXT (do not reopen)

- Messaging role of the orchestrator = EDITORIAL ONLY (standing ruling). This
  charge produces factual dossiers; it produces no messaging, framing, or
  recommendation.
- Gaps are declared, never backfilled (ward44 charter rule). No fuzzy matching
  is a hard rule, not a preference — one wrong attribution is defamatory.
- Staging is separate from the ward44-model repo; write ONLY inside
  /home/greenknight/ward44-dossier. Read-only access to the repo inputs above.
- Sources are public record only: ISBE filings, Socrata datasets, SOS entity
  registry, dated news coverage. No FOIA, no paid databases, no private data.
- 2026 election figures are UNOFFICIAL until proclamation — irrelevant here
  unless a dossier row cites them, in which case the citation carries the flag.

## ACCEPTANCE (each with falsifier)

- A1 donor_census.csv exists; row count equals the itemized-receipt count you
  yourself derive from the filings, and that derivation (per-period totals) is
  printed in the close report. FALSIFIER: a D-2 period whose reported itemized
  total differs from your per-period sum by > $0.01, or a donor string appearing
  in a filing but absent from the census.
- A2 roster covers 100% of census rows flagged real-estate-signature, each
  entity entry carrying an evidence_ref resolvable to a filing line or SOS
  record. FALSIFIER: any flagged donor with no roster row; any evidence_ref
  that does not resolve; any entity admitted on name similarity alone.
- A3 Peak and JBJ each carry an explicit resolution row (CONFIRMED with evidence,
  or ABSENT-DECLARED with the named search trail: sources queried, strings
  tried, date). FALSIFIER: either name absent from the roster file.
- A4 donor_property_hits.csv contains only exact-string matches; a 10% random
  sample re-verifiable by the orchestrator reproduces (re-run the join yourself
  and print match counts). FALSIFIER: any sampled row whose joined fields do not
  reproduce from the verified inputs; any tier-2 string appearing in the hits
  file.
- A5 every news tie carries URL + date + verbatim sentence, and the URL resolves
  (200) at gate time. FALSIFIER: any tie lacking one of the three fields or
  resolving to content that does not contain the sentence.
- A6 dossier sections exist only for entities with confirmed hits; every fact in
  the dossier traces to a table row (spot-check 5 facts across sections). Also:
  zero characterization language (grep the deliverable for "gentrif", "corrupt",
  "pay-to-play", "kickback" — zero hits required; the principal's question names
  gentrification but the dossier does not editorialize). FALSIFIER: any
  untraceable fact; any grep hit.
- A7 redaction gate: raw/ contains source captures with per-file sha256 in a
  manifest; no file outside raw/ contains bulk donor data beyond cited facts.
  FALSIFIER: raw file missing from manifest, or a non-raw file whose donor rows
  exceed the cited-fact set.
- A8 close report lists every declared gap with the named blocker (e.g. SOS
  entity search unavailable, paywalled archive) — EMPTY slots stay EMPTY with
  reasons, never filled with plausible values. FALSIFIER: any measured-format
  slot carrying a value you did not measure.

## NON-GOALS

- No target-sheet construction, no persuadability scoring (deferred to G6 of the
  plan, separate stage).
- No messaging, framing, or recommendation text of any kind.
- No FOIA filings, no purchase of data, no scraping behind logins or paywalls.
- No writes to /home/greenknight/ward44-model (read-only).
- No git operations in the dossier workspace (orchestrator commits at close).

## DEFECT LEDGER (known residuals this charge must carry or name)

- D1: ISBE filing retrieval may hit PDF-viewer endpoints that resist
  programmatic download; if so, declare the gap with the exact blocker, and use
  the chicagopolitics.org aggregate + Socrata rows as the fallback census,
  labeled as such (A1's derivation then runs against the fallback, labeled).
- D2: assessor ownership strings may lag deeds (assessor data vintage); a
  dossier row citing ownership carries the dataset's as-of date.
- D3: entity name variants not present in any public record cannot be
  discovered; the roster is complete only over discoverable variants — declared
  limitation, not a gap to backfill.
- D4: news coverage behind paywalls is cited by headline + date only, marked
  UNVERIFIED-FULL-TEXT, never paraphrased from memory.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- Ward 44 = 21 precincts (w44_precinct_master.csv, 21 rows). Re-derive.
- Verified stage-5 permit count = 1,310 in-ward. Re-derive from the verified
  files at disk; if it differs, report the measured value and the difference.
- Verified stage-8 in-ward parcel polygons = 5,230. Re-derive likewise.
- If any figure differs at disk, report the measured value and the difference.
  Never tune to match.
