# THREADS MEMO — un-pulled lines in the Ward 44 estate
AS-OF: 2026-11-25. Author: Silvey (orchestrator). Provenance: full disk census
of ~/ward44-model (tables/, attribution/captures/ 38 csv, attribution/analysis/
12 suites + linkage graph + names register, maps/, dossier-2e/, briefs/,
attribution/scout/ 11/11 verdicted). Reference disposition of the site charge:
CHARGE-W44-SITE-v2 stays STAGED — NOT DISPATCHED; no build thread below
conflicts with it.

## Theory of the case as the estate currently supports it
The incumbent's ward runs an APPEAL MACHINE: a small set of systematic owners
(6,775 PASS of 27,818 strings) and repeat practitioners extract large
certified reductions ($461.9M assigned portfolio; top-20 owners), concentrated
geographically (44-019 $19.8M …), while enforcement is soft (E17 dispositions,
E18 fine gap) and building condition transitions (E19) record the physical
result. Campaign-finance leg (D2/Lawson record, E20 bridge, gift windows) is
captured but the bridge to owners is name/address-rule based, and the graph
shows NO donor leg (2,304/2,318 RECIPIENT nodes edgeless). The site (staged v2)
is the delivery instrument; the threads below are what would FLESH OUT the
model it displays.

## TIER 1 — compute-only over frozen artifacts (no capture, no spend)
- T1 CONDITION-REDUCTION COUPLING. Join E19 condition transitions /
  renovation-onsets to cluster-portfolio + owner_appeal_behavior: do
  reduction-concentrated portfolios show different repair/renovation onset
  rates? This is the DIRECT disinvestment test the case currently asserts
  only narratively. Inputs: e19-* csv, cluster_portfolio.csv, pip_audit.csv,
  crosswalk. Outcome: precinct- and owner-level "machine footprint" table.
- T2 NET-FISCAL LEDGER PER OWNER. E18 fine distribution + E17 outcome ledger
  joined to certified reductions by owner: fines avoided vs reductions
  received per top-20 owner. Converts "soft enforcement" into a dollar
  argument that survives a hostile read. Inputs: e18-fine-distribution,
  e17-outcome-ledger, top20 tables, crosswalk (SLICE-B address→pin).
- T3 TIMING COINCIDENCE (T3 lane). Lawson gift windows (3,586 ±90d /
  13,218 ±365d, already computed in lawson-record/) against appeal-event
  dates of linked owners (E20 matched-detail): does money cluster near
  assessment-cycle events? Ruled framework exists (NOTE-STANDARDS-OF-
  EVIDENCE: T1/T2/T3); this is its first executable use.
- T4 DONOR GEOGRAPHY. isbe-d2-38699 (187 rows) + E20 matches → precinct
  placement via geocache/pip_audit; compare donor-dense precincts against
  BCH/surcharge swing (tables/swing_bch_to_surcharge.csv) and portfolio
  rollup. Answers "does the incumbent's money come from the machine's
  addresses" with a map, not a claim.
- T5 OFFICIAL-RECORD LEDGER. e7 matters-filed/sponsored + e6 redev
  agreements are captured with ZERO analysis suites: build the alderman's
  official-record profile — sponsored matters by year/type, TIF agreements
  by developer + geography, zoning docket outcomes; overlay against
  reduction-concentration precincts. This is the "what the office did"
  leg; nothing in the estate covers it today.
- T6 LOBBY CENSUS. lob-clients-full (22,467 rows) industry/agency census of
  ward-linked lobbying vs the same precinct layers; E2 gifts by employer —
  organized-money picture parallel to the donor picture.
- T7 TURNOUT/SWING HISTORY. turnout_2026_precincts (1,292) + 2023/2024
  returns (verified/stage-2) via crosswalk_legacy_to_2023: incumbent
  coalition stability across cycles, per precinct, against machine footprint
  (T1). Legacy-flagged join, cheap.

## TIER 2 — light capture or register work (small spend)
- T8 OFFICER-CONTACT LANE (E5). E5-PERMITS gated with contact names carried;
  register already holds CONTACT-APPLICANT rows (57,678 E5 register rows
  cited in the graph close). No suite has analyzed WHO applies/contacts.
  Analysis-only over existing capture + register index.
- T9 REGISTER ROLE-CLASS ENRICHMENT of the graph (NQ-2 thread, ledger item
  2): node→register-name join so the explorer can show role classes
  (OWNER/PRACTITIONER/DONOR/LOBCLIENT/LOBBYIST/TRUSTEE). This both improves
  the staged site v2 and unlocks T3-style joins at scale.
- T10 CRS TRUST CHAINS (E8) for top clusters — captured per-PIN docs; the
  analysis behind them is deliberately deferred behind NOTE-STANDARDS
  (beneficial-ownership inference). Pull-on decision is a PRINCIPAL ruling,
  not a build task.
- T11 OPENCORPORATES (E9b) targeted UBO on the named top-20 owner strings
  (200 req/mo cap → tens of entities). Would convert "same name" weak
  matches into filed officer evidence for a handful of load-bearing nodes.
- T12 NEWS-FEED CODING (e11: 75 entries, 0 analyses). Code the 3 captured
  feeds for ward-44 property/owner/entity mentions; tie to geocache. Cheap;
  supplies the narrative layer for the site's dossier panel.

## TIER 3 — bigger lifts (principled, need a charge each)
- T13 FULL PERMITS SLICE + WRECKING ANALYSIS: county-wide 853,832-row
  size-gated capture remains uncaptured; demolition/wrecking share per
  precinct over time would anchor the disinvestment leg in physical
  destruction, complementing T1.
- T14 COURT DOCKETS (E10): browser-lane capture; eviction/code-docket
  overlap with multi-address owner clusters. Special handling.
- T15 2019 LEGACY-CYCLE FOLD: full legacy-geography analysis (2019
  aldermanic) via crosswalk; incumbent's first-term base map.

## Recommended order
T5 → T1 → T2 → T4 (new case legs, zero capture); then T8/T9 (register
enrichment, improves site v2 AND analysis); T3 only with the T3 ruling
acknowledged on the receipt; T10 remains principal-gated. T12 any time as
backfill. T13/T14/T15 only if the principal wants the physical/history legs
expanded before the 2027 cycle sharpening.

## Standing constraints observed
- Evidence ledger / wave-manifest append-only; every new suite writes a
  close + manifest row; compute-only threads freeze input shas at A0.
- Orchestrator authors charges; seats build; STAGED law holds — nothing
  above fires without the principal's dispatch order.
- Research intake policy: PACKAGED DERIVATIVES only for anything pulled in
  from outside; internal compute stays in-repo.
