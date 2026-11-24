# PLAN — Seat D: Ownership clusters + assessment-reduction analysis

Written: 2026-11-24. Orchestrator: Silvey. Principal: Dallas.
Status: PLAN — data inventory VERIFIED at disk 2026-11-24 (below); charge
authored only after principal reviews this plan.

## 0. Principal's question

Who actually owns the ward's real estate behind entity-of-record strings
(shell companies, land trusts), and did buildings get their property taxes
lowered through assessments and appeals?

## 1. MEASURED DATA INVENTORY (verified at disk 2026-11-24)

ON DISK, READY:
- R6 assessed values (verified/stage-5/R6-assessed-values.csv, 503,941 rows):
  mailed_tot / certified_tot / board_tot per PIN-year. IN-WARD COVERAGE:
  89,697 rows, 5,097 of 5,137 pin10s, YEARS 2022-2026 ONLY (5 tax years).
  -> Appeal-reduction analysis is a 2022-2026 window; 40 PINs uncovered
     (declared). Pre-2022 history is NOT on disk (deferred extension, see §5).
- class column in R6 for the same window -> classification-shift detection
  local, 2022-2026.
- SLICE-A parcel sales (35,985 rows, sale_price non-null, 1999-2026) ->
  sale-vs-assessment RATIOS computable only for 2022-2026 sales (both sides
  must exist); pre-2022 ratios out of scope unless the historical extension
  is ruled in.
- SLICE-B parcel addresses (457,565 rows): owner_address_name and
  mail_address_name present; the _full street-address columns were NOT in the
  capture field selection.
- SLICE-HISTORICAL: PIN-keyed activity context (no names) — as in the dossier.

NOT ON DISK — BOUNDED SUPPLEMENTS IN SCOPE:
- S1: addresses dataset (3723-97qp) re-query with owner_address_full +
  mail_address_full for the latest year per pin10 (~11 chunked queries) —
  THE input for mailing-address clustering.
- S2: ONE scout probe of the Cook County catalog for an Assessor
  appeals-filings dataset (with practitioner/attorney names); capture only if
  confirmed and ward-scopable; otherwise declared gap.

DEFERRED (principal decision, not in Seat D v1):
- Historical assessed values (pre-2022) to extend the reduction history —
  bigger pull; route to the principal as a named option.

## 2. ANALYSIS ANGLES (all facts-only; reductions reported as numbers)

A1 MAILING-ADDRESS CLUSTERS: group parcels by identical mail_address_full
   (supplement S1); clusters spanning multiple owner-name strings = shell-
   entity portfolios. Every cluster labeled by its mechanism (identical
   mailing address). Output: ownership_clusters.csv (cluster id, member
   owner strings, pin count, assessed total, member PINs).
A2 LAND-TRUST CHAINS: parcels whose owner string indicates a trust (e.g.
   CHICAGO TITLE LAND TRU); CRS trust-number/PIN queries per the working
   Seat B flow; deeds naming agents/beneficiaries recorded as found.
A3 PTAX INDIVIDUAL CROSS-REF: individuals appearing as PTAX buyers matched
   (exact) against cluster member strings and roster entities.
A4 APPEAL-REDUCTION HISTORY: per PIN-year, mailed vs certified vs board
   (dollar and % reduction at each stage), 2022-2026; aggregated per owner
   string and per A1 cluster. Output: appeal_reductions.csv.
A5 ASSESSMENT-TO-SALES RATIO: sale price vs same-year assessed value for
   2022-2026 sales; ratio outliers reported per owner/cluster (no
   characterization; the ratio is the fact).
A6 CLASSIFICATION SHIFTS: parcels whose R6 class changed 2022-2026 in
   tax-reducing direction (per official class semantics from the hashed
   official doc used in Stage 8b), listed per owner/cluster.
A7 APPEALS-FILINGS LAYER (only if S2 scout confirms): appeal filings tied to
   ward PINs; practitioner names recorded as filed, no inference.
A8 DOSSIER APPENDIX: ownership-reduction appendix keyed to the dossier's
   entity sections where clusters overlap dossier entities (exact string or
   cluster-member match only).

## 3. GUARDRAILS

- Reductions and ratios are numbers; no characterization anywhere. Facts-only
  grep list applies to all deliverables.
- Every cluster/connection carries its MECHANISM label (identical mailing
  address / trust number / PTAX name / roster string). No inferred
  relationships without a stated mechanism.
- Exact matching only. CRS: free index summaries, courtesy delays, no bulk,
  no purchases (as validated in Phase B).
- All new captures manifest-locked before capture (G0-style), sha-pinned.
- Context layers (demolitions, crashes, TIF) are NOT inputs here.

## 4. SEQUENCING AND BUDGET

- One seat (Seat D), cmd -p --yolo -m deepseek/deepseek-v4.1-flash,
  session persisted, --max-turns 100. Linear: S1 supplement -> A1 clusters ->
  A4/A5/A6 (local) -> A2 CRS -> A3 -> A7 (if scouted) -> A8 appendix.
- Workspace: dossier-2e/dossier-work/d-ownership/. Deliverables:
  ownership_clusters.csv, appeal_reductions.csv, ratios CSV, class-shift CSV,
  ownership-reduction-appendix.md, close report.
- Expected spend: $0.03-$0.08 (one bounded supplement retrieval + local
  compute + bounded CRS queries).

## 5. NAMED OPTIONS FOR THE PRINCIPAL

- O1: historical assessed values (pre-2022) to extend A4/A5 history — defer
  (default) or rule in as a second bounded retrieval.
- O2: A7 appeals-filings layer — scout-probe first; capture only on confirmed
  ward-scopability (default), or skip entirely.
