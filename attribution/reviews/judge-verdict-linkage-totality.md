# JUDGE VERDICT — LINKAGE-GRAPH TOTALITY AUDIT (pre-dispatch, disk-only)

Charge: `attribution/analysis/CHARGE-ATTR-LINKAGE-GRAPH-v1.md`
Prompt: `attribution/reviews/judge-prompt-linkage-totality.md`
Method: disk-only, no network. Max 6 spot-verifies. Lenses written incrementally.

## LENS 0 — charge SHA + prior-judge baseline (written first)

- Amended charge SHA at disk (sha256sum): `ac097b47...efd2cc84412a5b5` (full in judge log below).
- HEAD commit `3f24fe6` (GATE PASS E22 renttax-ecological; "ALL SEVEN ANALYSIS CHARGES GATED — LINKAGE-GRAPH is the last charge").
- Prior judge verdict (`judge-verdict-linkage-graph.md`, committed `7342f46`) returned
  DISPATCH-READY-WITH-AMENDMENTS and folded AMENDMENT-1 (A1–A4 + R-1..R-5) into the charge —
  that is the text now at disk (200 lines, ends with R-5).
- NOTE on prompt wording: the prompt cites "the charge's boundary section (R7 no-interpretation)".
  The charge at disk has NO R7; the boundary section is **R6 FACTS-ONLY + NO IDENTITY RESOLUTION**
  (lines 98–101). All wall analysis below is against R6.
- Precondition status (material to feasibility): cluster-portfolio is now GATED PASS (`13974e2`,
  CLUSTERS-CLEAN, map 5,133 / portfolio sum 661,124,417.00). The charge's HARD PRECONDITION is
  satisfiable today; the prior judge's "once cluster-portfolio is GATED PASS" condition is met.

## LENS 1 — INPUT COVERAGE: charge INPUTS vs gated estate (diff)

Charge INPUTS (10, Discovery-basis table + precondition): e1-mailing-address-supplement (457,565),
owner_year (407,797), appeal_reductions (405,582), e2-lobbyist-contributions (9,315),
e3-business-licenses-ward44 (1,419), e6-redev-agreements (318), e7-matters-sponsored (367),
practitioner_by_owner (96,901), pin10_cluster_map (5,133), cluster_portfolio (per gate).
STALENESS CHECK (spot-verify 1/6 — combined recount just now): ALL TEN counts re-measured at disk
and MATCH (e1 457,566−1hdr; owner_year 407,798−1; reductions 405,583−1; e2 9,316−1; e3 1,420−1;
e6 319−1; e7 368−1; practitioner 96,902−1; map 5,134−1; portfolio 4,043−1). sha prefixes
recomputed for owner_year (`ba217009…`) and appeal_reductions (`525c5ef3…`) MATCH the charge table.
**No input sha or count in the charge is stale.** (E15 sha also recomputed, see below.)

Gated estate NOT named by the charge (prompt list, verified at disk):

| artifact | measured at disk | gate | carries entity/edge material the graph misses? | schema-extensible or amendment-needed? |
|---|---|---|---|---|
| e13-reschar-ward-universe.csv | 83,589−1hdr = **83,588** ✓ | 4299e98 | PARTIAL: pin10×year panel + condition/renovation fields, but NO owner-name strings (pin-keyed). Reachable only via owner_year (pin10,year) join — the same join class as A3(d) reductions | AMENDMENT: needs a new event-attachment rule (pin→owner incidence, multiplicity carried). Verdict: OPTIONAL — condition timelines are not linkage material; CITE-AS-GATED |
| e14-commval-ward-universe.csv | 1,554−1hdr = **1,553** ✓ | 4299e98 | NO: keypin-keyed valuations, no entity strings | none needed — CITE only |
| e15-ordinance-violations-ward44.csv | 8,714−1hdr = **8,713** ✓; sha `64f52de9…` recomputed MATCH (spot-verify 2/6) | 8fa455f | ADDRESS-YES (address triple + pin-joinable; E17 already censused 2,339/8,713 JOINED), RESPONDENT-NO (see LENS 3 — person names fenced) | address co-location extensible via existing ADDR-EXACT triple shape; respondent nodes REQUIRE new type AND violate E17/E18 walls → MUST NOT ingest. Verdict: CITE E17 ledger, do not ingest E15 |
| isbe-d2-38699-contributors.csv | 188−1hdr = **187** ✓ (spot-verify 3/6) | 8e85610 | YES: 150 distinct donors, donor→committee(38699) relation; employer field on 64/187 rows (E20 R3 bridge material) | AMENDMENT: needs DONOR node type + donor edge type + E20 wall carryover. But committee-money is already CLOSED-BY-ABSORPTION (LAWSON D3) and donor-identity bridged by E20 — ingesting duplicates two gated deliverables. Verdict: CITE E20 + D3, do not ingest |
| lob-clients-full.csv | 22,468−1hdr = **22,467** ✓ (spot-verify 4/6) | 6769c0c | YES in principle: 8,367 distinct client names; R3 employer→client bridge (E20: 4 hits) | AMENDMENT: needs CLIENT node type. Verdict: OPTIONAL — E20 already extracted the joinable overlap; CITE E20 |
| geocache outputs (geocache-cluster-addresses.csv) | 4,042 rows (4,041 submitted + header; 3,902 matched / 108 No_Match / 31 Tie per gate c0e2ec7) (spot-verify 5/6) | c0e2ec7 | NO new entities: coordinates for existing address_keys. Enriches R4 directly | NO schema change: joins on existing address_key. Verdict: the ONE safe optional ingest (see A8) — or CITE |
| crs-topclusters-summary.csv | 106−1hdr = **105** rows; 90/90 pins per gate 5d89203 (spot-verify 5/6, same operation) | 5d89203 | MARGINAL: trustee strings verbatim (bank trusts named in gate msg) — linkable via NAME-EXACT-WEAK in principle | AMENDMENT (new TRUSTEE node type) for 90 pins of yield. Verdict: CITE, do not ingest |
| portfolio-geography (pip_audit 4,042 / precinct_rollup 1,291 / practitioner_geography 528) | row counts match gate msg 1691f89 (4,043−1 / 1,292−1 / 529−1) (spot-verify 6/6) | 1691f89 | YES: practitioner→precinct (389 multi-precinct; max spread 100 precincts) — a relation the graph lacks entirely | AMENDMENT: needs PRECINCT node type + practitioner-precinct edge. These are DERIVED sibling outputs. Verdict: CITE, do not ingest |
| E16–E22 analysis outputs (reduction-market … renttax-ecological) | present (e16-concentration, e17-outcome-ledger, e18-by-year, e19 ×5, e20-match-census/detail, e21-scorecard, e22-ols/blockgroup-panel/correlations/sensitivity) | 3f1ec14…3f24fe6 | NO (aggregates, not entity source rows) EXCEPT e20-matched-detail (150 donors, entity-level — already covered above) | none — CITE posture; ingesting derived aggregates would duplicate gated deliverables (same anti-duplication logic as the E-absorption) |
| e5-permits-ward44.csv (unnamed by prompt; E19 uses its tokens) | 18,337−1hdr = 18,336; 18,260 rows named contacts; pin_list 3,700 distinct | f60a508 | YES: applicant→parcel (contacts + pin_list), but contacts are PERSON NAMES (fenced, see LENS 3) | AMENDMENT + wall risk. Verdict: MUST NOT ingest contacts; CITE E19 timing finding |

Core finding: the charge names NONE of the post-authoring wave. Of 11 new artifact groups, 0 are required
ingests; 1 (geocache) is safely ingestible with no schema change; 4 carry person-name or ecological walls
that forbid ingestion (E15 respondents, E5 contacts, E17/E18 ledgers, E22 rates); the rest duplicate
already-gated deliverables (E-absorption precedent) or need new node/edge types (redesign-barred).
The totality posture is therefore CITE-AS-GATED + EXCLUDE-WITH-REASON, formalized as AMENDMENT-2.

## LENS 2 — EDGE-SCHEMA ADEQUACY

Charge node types (R1): OWNER, LICENSE-NAME, LOBBYIST, RECIPIENT, E6-TITLE-ENTITY (+ practitioner
strings via PRACTITIONER-DYAD; clusters via CLUSTER-CO-ADDRESS; no E7 type — A3(c) attaches to matching
node strings). Prompt's candidate relations tested:

- donor→committee (D2 150 donors → committee 38699): NO type for DONOR (E2's LOBBYIST is the giver-side
  of lobbying gifts, a different role; RECIPIENT is the recipient side). Ingestion needs DONOR node +
  DONOR-GIFT edge — a schema addition, i.e. redesign-adjacent. Moot: E20 already bridged donor identity
  (exact-string R1-R4, 150 donors measured) and LAWSON D3 already windows the gift timing — CITE both.
- permit-applicant→parcel (E5 18,260 rows with named contacts + 3,700 pin_lists): NO type for APPLICANT,
  and contacts are person names (E17/E18 person-name exclusions; E19 carries only pin-token timing).
  Schema addition + wall breach. MUST NOT ingest.
- violation→parcel (E15 address triple → pin): ADDRESS half is extensible (ADDR-EXACT triple shape
  already covers E3/owner_year; E15 has street_number/direction/name/type columns + lat/lon), but E15's
  entity-bearing column is `respondents` — person names under E17/E18 exclusion walls. Schema addition +
  wall breach. MUST NOT ingest as nodes. (E17 outcome ledger = event counts, not entity rows.)
- practitioner→precinct (portfolio-geography 528 rows, 389 multi-precinct): NO type for PRECINCT;
  this is a derived sibling output. Schema addition. CITE, do not ingest.

Verdict: existing types suffice ONLY for the charge's original 10 inputs (+ geocache coordinates on
address_key). Every genuinely-new relation from the wave needs a new node/edge type. Since redesign is
barred, the compliant posture is AMENDMENT-2's cite-and-exclude list, not schema extension.

## LENS 3 — WALL COMPATIBILITY (R6, not R7)

- E20 owner-donor-bridge: exact-string R1–R4, wall verbatim in close (`name/address match is not evidence
  of identity`, confirmed at disk). A graph NAME-EXACT-WEAK edge over donor strings would RE-EMIT the
  fenced match as graph structure — same bytes, weaker frame (WEAK ≠ E20's rule-scoped R1–R4 + census).
  R6's generic WEAK-labeling does NOT carry E20's rule scoping, multiplicity accounting (R2 17,155-row
  expansion), or two-Lawson separation. Ingesting D2 donors as graph nodes risks re-identifying what E20
  fenced → MUST NOT ingest; CITE E20.
- E22 renttax-ecological: ECOLOGICAL-ASSOCIATION wall confirmed verbatim in e22-close.md (lines 88–92,
  with confound statement ~line 220). Pin/block-group rates are not entity nodes, but any practitioner or
  cluster edge ANNOTATED with appeal-success/rent associations would re-interpret the fenced null result
  (controlled OLS t=−0.015, p=0.988 — the association VANISHES). R6 covers characterization/identity, NOT
  ecological-association misuse → AMENDMENT-2 must extend the wall explicitly.
- E17/E18 person-name exclusions: E17 gated "no respondent-name leakage"; E18 "no respondent leakage";
  E15 `respondents` complete on 8,713/8,713 rows verbatim. E5 contacts likewise person names. R6 bans
  beneficial-owner inference but does NOT name respondent/applicant ingestion at all — a graph seat
  following the letter of R1 ("nodes are exact strings") could node-ify respondents. This is the sharpest
  re-identification risk in the estate → AMENDMENT-2 must state the exclusion explicitly.
- E16/E19/E21: no new wall beyond flag-not-filter and verbatim-join discipline (E16 nonadditive credits,
  E19 structural-absence-never-interpolated, E21 N/A-GATED gift windows) — all compatible with CITE posture
  under existing R6 + AMENDMENT-1 A3(d) multiplicity-carried convention.

Verdict: R6 does NOT cover the new walls. Graph construction without an explicit exclusion/extension would
risk re-identifying (E15 respondents, E5 contacts, E20 donor matches) and re-interpreting (E22 ecological
null) what the gates fenced. AMENDMENT-2 carries the three wall extensions (W-1 respondent/applicant
exclusion, W-2 E20 non-duplication, W-3 ecological-association ban).

## LENS 4 — STALENESS

NONE. All 10 charge input counts re-measured at disk match the charge table (see LENS 1 recount), both
recomputed sha prefixes match, E15 sha/count match the prompt's pins, and the precondition target
(cluster-portfolio) is now GATED PASS with map 5,133 / portfolio 4,042 rows consistent with the charge's
expectations. No amendment needed for staleness.

## LENS 5 — FEASIBILITY AT CAP 40 (enlarged estate)

EXECUTABLE — provided the estate posture is CITE-AND-EXCLUDE (AMENDMENT-2), not INGEST. Prior judge
(LENS 1): A0 + build + 6 deliverables + determinism ≈ 10–15 turns over ~830k core rows. The new estate
adds ZERO build-script rows under AMENDMENT-2 (all cited-as-gated; geocache optionally joins 4,042
coordinate rows on address_key — seconds of compute). The only added cost is close-file census lines
(pin E20/E21/D3 counts as cited figures) — minutes, not turns. If instead the seat ingested E13 (83,588),
lob-clients (22,467), E5 (18,336), E15 (8,713) as node/edge spaces, the node universe roughly doubles and
R3/R5 join rules need per-source pinning — that variant is NOT feasible at cap 40 without redesign, which
is itself the argument for AMENDMENT-2's exclusion list. CAP-BREACH-STOP + write-first checkpoints
(unchanged) remain the guardrail.

## AMENDMENT-2 (required before dispatch; mechanical, foldable — cite-and-exclude posture)

Insertion point: new section after AMENDMENT-1 (charge line 200), before end-of-file. No existing line
edited; R1–R6 + A1–A4 untouched (redesign bar respected).

> ## AMENDMENT-2 (totality posture, judge 2026-11-25 — CITE-AS-GATED + EXCLUDE-WITH-REASON)
> The post-authoring gated estate is REPRESENTED by citation and explicit exclusion, NOT by ingestion.
> The charge's 10-input universe is UNCHANGED. No new node type, no new edge type, no new deliverable.
> (a) CITED-AS-GATED (figures may be cited by evidence_row_id / gated-close reference in the close census
> and node source_datasets; never recomputed, never re-emitted as graph rows): LAWSON D3 gift windows
> (3,586 ±90d / 13,218 ±365d); E20 bridge census (150 donors: 121 NEITHER / 25 OWNER-ONLY /
> 4 LOBBYIST-CLIENT-ONLY / 0 BOTH); E21 practitioner_geography practitioner→precinct spreads;
> E19 permit-timing finding (73.5% within 1yr); E16 concentration/gradient figures; pip_audit assignment
> counts (2,345 ASSIGNED / 939 APPROX-BOUNDARY / 758 NOT-ASSIGNED); E17/E18 disposition ledgers (counts
> only). (b) OPTIONAL SAFE INGEST (no schema change): geocache coordinates joined on existing
> address_key for R4 rows; unmatched/Tie counted, never guessed; bbox-filter before any render per gate
> observation c0e2ec7. (c) EXCLUDED-WITH-REASON (MUST NOT node-ify, extends R6): W-1 — E15 `respondents`
> and E5 contact-name fields are person names under E17/E18 exclusion walls: no RESPONDENT/APPLICANT
> nodes, no edges keyed on them (E15 address triples may inform R4 co-location ONLY via the existing
> ADDR-EXACT shape, unattributed to respondents); W-2 — D2 donor strings are not graph nodes (E20
> exact-string R1–R4 + LAWSON D3 already gate donor identity and gift timing; NAME-EXACT-WEAK MUST NOT
> re-emit fenced matches); W-3 — no edge/node annotation with E22 block-group/pin rates or appeal-success
> associations (ECOLOGICAL-ASSOCIATION ONLY; the controlled null t=−0.015, p=0.988 MUST NOT be
> re-interpreted as entity signal). (d) Census: close file carries a TOTALITY table — per excluded
> artifact: gated row count, gate commit, one-line reason (CITE / WALL / DUPLICATE / DERIVED-SIBLING).

Why this is the totality answer: every prompt-named artifact is dispositioned above (ingest 0 required +
1 optional-safe; cite 7; exclude-with-reason 4 wall-bound). Fold A2 (this block only) and the charge
assesses and represents the totality of the gated disk.

## OVERALL

The charge's 10 inputs are all fresh (recount + sha prefixes match; staleness NONE); its R1/R2 schema
suffices for its original universe plus a safe geocache coordinate join, but NOT for donor/applicant/
respondent/precinct relations (each needs a new type — barred as redesign); R6 alone does NOT cover the
E17/E18 person-name, E20 non-identity, and E22 ecological walls, so unamended graph construction risks
re-identifying and re-interpreting fenced material. AMENDMENT-2 (one appended block, zero edits to live
rules) closes all three gaps mechanically. Precondition now satisfiable (cluster-portfolio GATED PASS
13974e2). Feasible at cap 40 under cite-and-exclude.

Spot-verifies used: 6/6 (1: ten-input recount + 2 sha prefixes; 2: E15 rows+sha; 3: D2 rows;
4: lob-clients rows; 5: geocache + crs rows; 6: portfolio-geography 3-file rows). No network. No other
file written. Prior verdict 7342f46 + gate commits corroborated from `git log`, not re-audited.

DISPATCH-READY-WITH-AMENDMENTS
