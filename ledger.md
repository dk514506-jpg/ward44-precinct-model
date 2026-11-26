# Ledger — Ward 44 knowledge repository

## Stage 0 — charter
- CLOSED 2026-11-23. Commit 69451fb, tag stage-0-charter. Cost: orchestrator, no seat.

## Stage 1 — geography skeleton (retrieval)
- Manifest: manifests/stage-1-manifest.md sha256 abca7910b012d4740d7d6e9e1d2b9a4fe8fcfebd37e0e182aa86a925395ce29d (committed a170401)
- Scout: PASS (deliverables/S1-scout.md; orchestrator re-probed counts 21/21/41 + 2025 metadata — all reproduced)
- Retrieval seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo lane, exit 0, 80-turn cap
- Gate: PASS — 6/6 sha256 reproduce at disk (M1–M6), counts in bounds
  (1291/1291/2069 features; W44 21/21/41; M4 =1 feature ward 44; M5 38784 rows + header)
- Provenance: raw/stage-1/ -> verified/stage-1/ (copied 2026-11-23, orchestrator)
- Cost: EMPTY — seats ran --no-session so no session ledger exists; dispatch
  convention changed: future seats persist sessions so usage.costUsd is measurable.
- Quarantine note: scratch-quarantine-S1S2/ supersedes nothing in verified/stage-1.

## Stage 1b — crosswalk derivation (NEXT)
- No public old->new precinct crosswalk (scout GAP, 6-venue trail).
- Plan: area-intersection overlay nvke-umup (legacy) x 6piy-vbxa via census-block
  substrate (M5) on geopandas; NOTE geopandas absent on miniconda python — install
  or use shapely-only route; decision at Stage 1b dispatch.

## Stage 1b — legacy→current precinct crosswalk
- Manifest: manifests/stage-1b-manifest.md sha256 a145ce7081ff4a6b6c9b40d356fb3f0152a4c8b949dbe6e7a73b296215760546 (commit d4ad2fc)
- Seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo, session PERSISTED (cost convention active), exit 0
- Gate: PASS — orchestrator re-verified: 73 rows, 41/41 legacy precincts, weight-sum dev 4.5e-13,
  0 dup pairs, dest wards 32/44/46/47, spot checks 44002→32005 (w=1.0) and 44003 split 50.1/49.9, sha matches
- Key findings: remap moved W44 territory OUT (44002→W32 fully; 44016/44025/44030 partly→W46/47) —
  D1 flagged, not clipped; D4 coverage slivers 20,914 m² under 44003 (94.4% assigned, honest FAIL recorded)
- Output: tables/crosswalk_legacy_to_2023.csv sha eb4a1f0083c82996eebf7a3edd2894a3ede7bef0c7a51baf2fd15c1414740cf9
- Block-level agreement 36/41 (87.8%); all 5 disagreements are split-precinct artifacts, recorded not tuned.
- First dispatch attempt killed by orchestrator (own --no-session convention slip) and re-dispatched; cost of
  aborted attempt = one wasted launch, no data work.

## Stage 2 — election returns retrieval
- Manifest: manifests/stage-2-manifest.md sha256 d9009e85a450cd371d26a915ea3ef5ec7af314e3788fe3d84f05a1027f2037bd
- Scout: PASS (S2-scout.md; orchestrator re-probed 241/57 CSV, ISBE 66 header, 210/56 line count — all reproduced)
- Retrieval seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo, session persisted, exit 0
- Gate: PASS — 13/13 sha256 reproduce (first gate regex mis-parsed census format; re-parsed and all matched);
  E1=22 lines, E6=42 lines, E8=73,931,339 bytes exact
- Provenance: raw/stage-2/ -> verified/stage-2/ (2026-11-23, orchestrator)
- Open items: 2024 income-tax advisory WITHDRAWN pending principal ruling;
  2026 figures UNOFFICIAL (proclamation not posted); BCH machine extraction = Stage 2b;
  E8 fixed-width extraction = Stage 2c.

## RULING 2026-11-23 — 2024 income-tax advisory question
- Principal ruling: DROPPED, no substitution. Measure set = BCH (2024) + five Nov 2026 questions.
- Manifest stage-2 deferred-section amended in place with the ruling recorded.

## RULING 2026-11-23 — Layer C plank set (editorial direction)
- Five planks, EQUAL weight, no emphasis ordering: (1) affordable housing/upzoning,
  (2) safe streets, (3) people-powered government (participatory budgeting,
  aldermanic-prerogative abolition), (4) public safety via non-police investment,
  (5) anti-corporate/public financing.
- Source of record: kalenfor44.com (extracted verbatim 2026-11-23).
- Layer C strawman drafts against exactly this set; orchestrator messaging role stays EDITORIAL ONLY.

## Stage 2c — 2026 ENR extraction
- Manifest: manifests/stage-2c-manifest.md sha256 935a5ea4d769e1661a6809d0b0ed3a42e2ec6197238dda8efd0fefcf47203e06
- Seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo, persisted, exit 0
- Gate: PASS — 4 output hashes reproduce; 21/21 W44 rows; cross-checks vs E8s all zero-diff (54/54 option pairs, 6/6 questions, turnout totals exact)
- Material finding: contest ids in export are form ids MINUS 10; label-matched, offset confirmed constant
- Data condition: ballots>registered in 10 precincts incl. W44 pct8 (736 reg / 1220 ballots) — reported verbatim, not adjusted
- ALL 2026 outputs UNOFFICIAL until proclamation
- First campaign signal: W44 Yes shares — 207 surcharge advisory 77.6%, 203 CC Millionaire Amendment 75.9% (precinct spread real)

## Stage 3 — CLOSED BY ABSORPTION (2026-11-23)
- Ballot-measure retrieval was absorbed into Stage 2 (E8 file carries the measures) and
  Stage 2c (extraction + cross-checks). No separate Stage 3 dispatch warranted.
- SURVIVING OBLIGATION re-homed to Stage 2d: official full ballot-question texts for the
  five 2026 measures + BCH, verbatim, with nickname→official-text confirmation
  (charter rule 4). Amended into manifests/stage-2d-manifest.md (absorption section).
- Charter numbering note: stage sequence now runs 0,1,1b,2,2b,2c,2d,4,5,6,7.

## Stage 2d — BCH precinct POST + question texts
- Manifest: manifests/stage-2d-manifest.md (amended in-flight with absorbed Stage 3 obligation)
- Seat: flash tier, exit 8 (turn budget) AFTER data work completed -> orchestrator verified
  tables/bch_2024_w44_post.csv directly (21/21 rows, bounds hold, turnout cross-agrees with
  2b PDF); micro-continuation completed census + QUESTION TEXT section. Exit 8 = rescue close.
- Headline: W44 BCH Yes = 51.3% (5484/10691) vs 2026 surcharge advisory 77.6% — mechanism split
  (property-transfer vs income) is the model's strongest placement signal so far.
- Question texts: five 2026 + BCH transcribed verbatim; BCH text flagged secondary-source
  (bringchicagohome.org reproduction of official ballot language) — acceptable, labeled.

## Stage 4 scout — ACS (gate PASS, 2026-11-23)
- Orchestrator re-probes: 2024 vintage 200 / 2025 404 / keyless data 302 missing_key / M5 tract derivation verified.
- Key findings: (1) Census API key REQUIRED — principal ruled: register free key.
  (2) M5 ward column is STALE (61/367 blocks tagged 44 lie outside M4) — ward membership
  must come from M4 geometry, never the tag. (3) Ward 44 = 23 geometry-correct tracts,
  51 touching block groups. (4) BG->precinct join: area-overlap weights (Stage 1b method),
  50/51 BGs multi-precinct (max 7); 9 BGs straddle the ward line; 2020 geography vintage
  aligns exactly with ACS 2020-2024 — no crosswalk needed.
- Decision input recorded: principal chose free Census API key registration.

## Stage 4 — API key received and verified (2026-11-23)
- Principal registered + activated Census API key; key delivered via email screenshot,
  transcribed by vision analysis (40 hex chars), verified with one live block-group probe (200 + data).
- Key handling: stored at ~/.census_api_key (chmod 600, outside repo), passed to seats as
  CENSUS_API_KEY env var only. Redaction gate in manifest: grep repo for key string = 0 hits.
- First attempt with a truncated 17-char string (transit truncation) 302'd — caught by probe,
  re-read from the email image before any dispatch. Probe-before-dispatch discipline vindicated.
- Manifest status: DRAFTED-AWAITING-KEY -> DISPATCHED. Seat: flash tier, cmd -p --yolo,
  session persisted, prompt = manifest text (no separate brief file; noted as dispatch slip).

## Stage 4 — ACS block-group retrieval
- Manifest: manifests/stage-4-manifest.md (dispatched with manifest-as-brief; slip noted)
- Seat: flash tier, cmd -p --yolo, persisted, exit 0
- Gate: PASS — 53/53 BG rows, 23/23 tracts 200, structure verified; key redaction gate 0 hits
- ORCHESTRATOR RULING on seat's deferred question: D5 (B08201 vehicles) and D7 bedroom-detail
  (B25031) accepted as DECLARED GAPS at block-group level — publication-coverage limit, not a
  defect. Core layer (population, tenure, income, education, units, median rent) complete.
  Tract-level retrieval remains available if the fold needs it; do not re-dispatch silently.
- Provenance: raw/stage-4/*.json -> verified/stage-4/ (copied by orchestrator)

## Stage 5 — municipal signals retrieval
- Manifest: manifests/stage-5-manifest.md sha256 07b6368789a9fe03f12e03e2abe0e7ae8b2432bd92e83d0d14c42ac9e2cad5c6
- Seat: flash tier, cmd -p --yolo, persisted, exit 0
- Gate: PASS — 7/7 sha256 reproduce; hard gate values hit (R2=7684, R5=18003);
  columns trimmed via $select throughout; one declared filter deviation on R7 (zero-row
  literal replaced by scout-confirmed field, recorded)
- Declared gaps: speed humps/traffic circles/bump-outs have no location layer (CDOT FOIA
  would be required — named, not substituted); no single development-pipeline dataset
  (proxies listed in census); bike-lane class (protected vs painted) absent from layer
- Provenance: raw/stage-5/ -> verified/stage-5/ (orchestrator)
- Note: R4 bike routes are citywide geometry clipped to ward bbox at fold time

## Stage 6 — institutions scout (gate PASS, 2026-11-23)
- 74 status records; LVCC umbrella CONFIRMED; 5 of 12 Master-Plan branches dissolved/absorbed
  (Belmont Harbor dissolved; Hawthorne + Triangle absorbed 2025-05-20; Sheil Park 2006; West DePaul paper-only)
- Chambers: Northalsted + Lakeview Roscoe Village + Lakeview East CONFIRMED; no Central Lake View chamber exists
- Lakeview Urbanists CONFIRMED, tagged DISCLOSED ASSET; tenant-org field mapped with INFERRED labels
- Orchestrator spot-checks: northalsted.com 200; lakeviewcitizens.org 406-to-curl (WAF UA block, site live — caveat recorded)
- No bulk downloads; public directory only; member/donor data out of scope per charter

## Stage 7 — FOLD (gate PASS, 2026-11-23)
- Manifest sha 6a60455d26271d2a7f89a1cc64b21a2a28e5641faa6b07d2b617f6939645a076
- Seat: flash tier, 120-turn cap, exit 0
- Gate: PASS — F1 21x92 zero unmatched; F2 mass conservation 4.37e-16, ESTIMATE labels;
  F3 reconciles (crime 7684, permits 1310; 315/4.1% crime points unassignable DECLARED);
  F4 institutions mapped (street-grid ESTIMATE declared); F5 5/5 PNGs PIL-verified +
  orchestrator vision-check on swing map (legible, correct structure)
- Declared limitations recorded (2019 estimates, median-of-medians, UNOFFICIAL 2026, etc.)
- Reusable instrument: maps/render_map.py (charter map requirement fulfilled)

## Stage 7b — Layer C strawman (gate: ACCEPTED WITH NAMED RESIDUALS, 2026-11-23)
- Seat: flash tier; exit 8 after substantive completion (strawman 501 lines, census S7B-OK);
  micro-continuation applied partial corrections then also hit cap mid-revert (self-caught scope slip).
- Orchestrator gate: structure PASS — 5 planks equal depth, per-cell citations column=value,
  STRAWMAN banners per section, DISCLOSED ASSET tags present, TENSION/OPEN-QUESTION schema honored.
- NAMED RESIDUALS (for principal's editing round):
  1. Safe Streets Evidence cells use crime_rate_per_1000 as a "safety-need signal" — plank-boundary
     import (crime belongs to Public Safety; traffic-crash column is a declared S5 gap).
  2. Prior seat's PASS-2 CORRECTIONS section never written; its two named cell separations are
     believed applied (file grew, TENSION columns now hold counter-signals) but unverified line-by-line.
- Strawman sha256 d0419ba2451f3cf65af50ad56777bcbf173b7896a468bff231dcb307a6f5aef2 (pre-micro; current on disk is +77 bytes)
- Faction map derived from data patterns (6 factions A-F); recommendations barred by charter.

## Stage 7c — OSM transit overlay (gate PASS, 2026-11-23)
- Manifest: stage-7c (backoff ladder honored; endpoint verified by orchestrator pre-dispatch)
- Gate: PASS — 442 points (433 bus / 9 rail bbox-wide), 118 in-ward flag=True; filter retained
  flagged rather than dropped (auditable, disclosed deviation); render vision-verified (4 labeled
  rail stations in-ward: Addison, Belmont, Southport, Wellington; 114 bus stops plotted)
- Notes: Paulina (Brown Line) absent from OSM result — tagging variance, recorded not absorbed;
  Sheridan/Diversey/Fullerton/Lawrence/Wilson correctly flagged out-of-ward
- Outputs: tables/w44_transit_points.csv, maps/f5f_transit_points.png (sha df09e5754bc2…)

## Map bundle 3 — candidate support (gate PASS, 2026-11-23)
- Seat: flash tier, 70 turns, exit 0; census MAP3-OK
- Gate: PASS — Biggs per-precinct sum reproduces 11,764; Zaccor 6,537 across 18 4A precincts;
  4/4 sampled renders PIL-verified; denominators documented per contest; no votes>ballots found
- Renderer extended backward-compatibly: --transit, --notdata-label/--notdata-color, --bivar-missing-color
- 10 maps: Biggs/Dominguez tally+pct (21 precincts); Zaccor/Sherratt tally+pct (18 4A precincts,
  3 grey not-data); Zaccor x renter, Zaccor votes x income bivariate; all transit-overlaid
- Bundle: deliverables/ward44-maps-bundle-3-2026-11-23.zip

## Stage 7d — faction x institutions overlay (gate PASS, 2026-11-23)
- w44_factions.csv exported from strawman §1.2, exact-match verified (A:2 B:6 C:6 D:1 E:5 F:1)
- f7_faction_institutions.png: 6-faction choropleth + 5 live association outlines + 3 chamber
  stars + transit overlay; initial 3/4 rail-station defect caught by vision gate, micro-fixed, re-verified 4/4
- Render script: maps/render_f7.py (faction/institution layer support)

## Stage 8 scout — precinct-detail layers (gate PASS, 2026-11-23)
- Orchestrator re-probes: 5,880 chicagoward=44 parcel polygons (77tz-riq7) and 17 CPS
  schools in bbox (pb6d-zzuh SY2526) — both reproduce exactly.
- T1 CONFIRMED: 2021 parcel polygons (newest available), PIN10 reconstruction rule
  (pin10+pinu.zfill(4)), ONE bounded request 2.26MB trimmed -> spatial clip to M4 = 5,230
  in-ward polygons covering all 21 precincts. JOIN RULE: aggregate R5 to pin10 first
  (98.4% coverage); unit-level join loses 77% of R5 rows. VINTAGE FLAGS: parcels 2021,
  parks 2016 (ArcGIS fallback, Socrata layer dead), chicagoward column is pre-2022-remap
  (never trust it — spatial clip to M4 only).
- T2 GAP: no current City-of-Chicago polling-place layer on either portal; Socrata
  polling datasets are suburban 2014/2016; chicagoelections.gov 403s. -> principal
  decision required (FOIA/campaign-supplied/defer).
- T3 CONFIRMED: CPS schools SY2526, libraries 2026, parks 2016 ArcGIS, OSM POIs
  (50 worship, 9 community centres, 167 signals — amenity= key required).

## Stage 8b — class translation + revised prototypes (gate PASS via rescue close, 2026-11-23)
- Seat: flash tier, exit 8 (turn cap) after Tasks 1-4 landed; census = orchestrator rescue
- Gate: PASS — 54/54 codes mapped to hashed official doc (orchestrator diff-verified);
  single-panel statics vision-verified (8 plain-English legend entries w/ counts);
  interactive rebuilt + structurally verified (visual browser check declared as open gap)

## SESSION PAUSE (2026-11-23, principal directive: no generation until return)
- Style approved for single-panel prototypes with TWO NAMED ISSUES to diagnose next session:
  1. Line/geometric misalignment: streets and parcel edges don't always line up with lots
     or precinct boundaries. HYPOTHESIS to check first: 2021 parcel vintage vs 2022-remap
     precinct geometry (M1) — legacy-parcel-vs-current-boundary edge drift; second
     hypothesis: parcel-vs-street CRS/precision offset. Diagnose before any production run.
  2. Interactive HTML failed to load for principal (Obsidian import suspected; file is
     3.3MB standalone folium). Alternative delivery: GitHub-hosted link / served page.
- Design-reference research OWED before production: principal wants better cartographic
  design inspiration as a reference standard (candidate leads: county parcel-viewer UIs,
  Chicago Clerk ward maps, OSM carto styles, election-map minimalism).
- PRODUCTION RUN (21 precincts + final interactive) = first FORMAL CHARGE per gating
  discussion; must wait for design-reference + alignment diagnosis + principal return.
- All artifacts through 8b committed and pushed (github.com/dk514506-jpg/ward44-precinct-model).

## T13-A capture (2026-11-26) — CAPTURE-GATE PASS
- Seat/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan; session persisted; `usage.costUsd` sum 0.011021641 USD (22 records, ledger c6eea1e1-2d19-448c-b6cb-d573f4f81066).
- Charge sha256 68fb5d1a63db93e11613fa4a0a6e1b58f5832e0e65b1605de02aa630a496c233 (pin 68fb5d1a63db93e1 verified); charge endpoint 404, same-dataset city portal used and DECLARED in close.
- Artifact: attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv — sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329; 18,336 rows, 20 cols, ward=44 only; chunk log pre-written; byte-identical re-run; e5 overlap 18,336 permits with 0 cell mismatches (e5 byte-unchanged).
- Gate: PASS — two-source count 18,336/18,336; delta 0; no non-44 rows; PINS reconciled (T1 turns=22/70 proj=24); analysis NOT run (Seat B).
- Close: attribution/captures/isbe-county-permits-v2/close-t13A-capture.md
- Orchestrator gate verification 2026-11-26: independent census + cell-level
  reconciliation reproduce seat's claims (0 mismatches); session cost
  measured 0.013701413 USD (seat declared 0.011021641 across 22 records —
  both recorded); endpoint deviation (data.cityofchicago.org for 404'd
  cookcountyil catalog host) DECLARED by seat, ACCEPTED (same dataset id as
  frozen e5 provenance); close header corrected IN PROGRESS->COMPLETE by
  orchestrator. GATE PASS — T13-B analysis seat authorized.
