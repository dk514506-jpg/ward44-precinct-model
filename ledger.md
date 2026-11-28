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

## Attribution — CLARK3839 service-then-donation seat (C3839, 2026-11-26)
- C3839 capture+dossier: cmd/GOAT lane; charge sha16 55d3347b16936943 verified first action; DOSSIER-COMPLETE / TIMELINE-COMPLETE under attribution/analysis/clark3839/
- Capture 1: 6 address-scoped 3839 N Clark permits (ydr8-5enu), two-sourced count(1)=6; capture 2 gated CRS chain cited, not re-fetched; capture 3: 17 committee-38699 D-2 periods (15 out-of-window fetched, 15/15 PDFs verified)
- Certified donation record: 8 Mangan rows, $4,500 total; 2 provisional entries corrected (LTF Properties 9/13/2022, Lustig 10/28/2022); outcome DONATION-FOLLOWS-SERVICE; baseline SINGLE-CASE
- Metering T1 turns=34/80 proj=34 (seat-observed); session usage.costUsd sum $0.02948692 (34 records) — measured, not estimated
- Close: attribution/analysis/clark3839/close-clark3839.md (marker C3839-COMPLETE last line)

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

## SG-A capture (2026-11-26) — CHARGE-ATTR-SERVICETOGIVE-SWEEP-v1 SEAT A
- Seat/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan; session persisted; `usage.costUsd` 0.022154876 USD (29 records, ledger c2906759-555a-4946-8e68-61218a6dfacd). Charge sha256 0a00a3e108d6be8a578d574ad24f6bea9bc1c4d6768399eb74ae2ec712f06b33 (pin 0a00a3e108d6be8a verified FIRST ACTION).
- Artifacts: attribution/captures/isbe-d2-receipts-v2/ — 15 new 38699 D-2 filings (2022-Q3→2026-Q1) with list HTML + PDF + itemized HTML + text; manifest.csv 77 sha-pinned rows, 0 foreign committee ids; filing-census.csv 364 rows; chunk-log.csv 15 pre-logs before 15 captures; capture-results.csv two-source count delta 0 / amount delta 0 on 15/15; 669 new Part 1 receipts ($559,466.67), all-in 17-period corpus 856 rows ($708,066.67).
- Gate: PASS — census classes captured 17 / on-paper 97 / failed-with-trail 0 / outside-window 250 = 364 data rows = 365 physical lines incl. header (charge's "365 filings" header-count discrepancy DECLARED, not tuned); 15/15 new PDFs byte-identical to pre-existing dossier-2e corpus (stale window premise REPORTED); no cadence refusal, 0 retries; PINS reconciled (T1 turns=29/150 proj=31); Seat B analysis NOT run.
- Close: attribution/captures/isbe-d2-receipts-v2/close-sgA-capture.md
## SG-A capture (2026-11-26) — CAPTURE-GATE PASS
- 15 filings fetched (pre-logged chunks, delta 0 two-source counts) under
  attribution/captures/isbe-d2-receipts-v2/; v2 corpus = 17 periods,
  856 receipt rows, $708,066.67 all-in (669 new rows $559,466.67 + frozen
  187 rows $148,600.00).
- PREMISE CORRECTION (charge, declared): "365 filings" = 365 physical index
  LINES = 1 header + 364 data rows; census 17 captured / 0 failed /
  97 on-paper / 250 outside-window = 364 exactly.
- STALE-PREMISE CATCH (declared by seat, verified by orchestrator
  name-independent): all 15 new PDFs content-identical to dossier-2e
  corpus — the 2022-2026 series was already on disk; v2 corpus + parsed
  rows now exist under the charge path with live-source trail.
- Cost measured $0.025196 (33 records; seat declared 0.022155 at close).
- Orchestrator machine checks: census counter, manifest 0-unlisted/0-sha
  mismatch, chunk log 15/15, index lines 365. GATE PASS — SG-B authorized.

## T13-B analysis (2026-11-26) — CHARGE-ATTR-T13-DEMOLITION-v1 SEAT B
- Charge sha256 68fb5d1a63db93e11613fa4a0a6e1b58f5832e0e65b1605de02aa630a496c233 (pin 68fb5d1a63db93e1 MATCH); gated capture sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329 (MATCH, 18,336 ward-44 rows).
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan; session persisted; `usage.costUsd` 0.017564876 USD (22 records, session c4db9a9d-321c-4700-861a-7aba298b9319) measured at close.
- Outputs under attribution/analysis/t13-demolition/: 9 CSVs plus build_t13_analysis.py; 10 `T13B-*` rows appended to attribution/analysis/wave-manifest.csv. Two full builds byte-identical on every CSV (sha drift 0); independent pandas pass reproduced the 3 placed wrecking permits with 0 mismatches.
- Facts: 653 wrecking/permit-type rows (650 with no PIN10 token, 3 placed by stage-8 parcel pin10); 849 work-description demolition/wreck keyword rows (648 overlap, 5 type-only, 201 keyword-only); placement 7,696 single-precinct / 2 multi / 1,736 PIN absent from stage-8 / 8,902 no PIN token; blank status 7,466; blank reported cost 752; pre-2000 issue-year rows 0; non-44 rows 0. E19 contrast: 600 first-yes pins, 97 transitions, 1 first-yes pin with a wrecking permit, 17 with a description-demolition permit.
- PINS: T1 turns=19/70 proj=30; index/close files read before raw corpora; register.csv never read; register-index.csv consumed once by census; batch shell calls; write-first skeleton then appended sections; no re-read of corpora.
- Close: attribution/analysis/t13-demolition/close-t13B-analysis.md. Completion: DONE-T13B.
## C3839 capture+dossier (2026-11-26) — GATE PASS
- Timeline 21 provenanced rows: purchase 2016-06-01 (gated deed) ->
  demolition app 2019-06-05/issued 2019-08-09 -> ZBA 2019-09 ->
  new construction issued 2020-01-27 ($625K, GC Mangan Builders) ->
  follow-on permits through 2024-10 (six-unit addition, $1.2M) ->
  donations begin 2022-09-28 (first 38699 D-2 ever filed 2022-08-30),
  8 certified Mangan rows, $4,500 total, recurring through 2026-06-23.
- Outcome: DONATION-FOLLOWS-SERVICE. Baseline: SINGLE-CASE (no second
  example in captured corpus — declared, not papered).
- PREMISE CORRECTIONS (seat, verified by orchestrator): (1) all six
  3839 N Clark permits ARE in e5 ward-44 capture (permit-era warding;
  all six ids + 6 address rows confirmed at disk); (2) certified donation
  set (8 rows/$4,500) supersedes orchestrator provisional figures.
- Machine checks: donations 8 rows sum $4,500; permits 6 rows + live
  Socrata count(1)=6 two-source PASS; e5 six ids present; line-ref 366
  verified verbatim; manifest shas 0 mismatch; cost measured $0.0331421
  (39 records; seat declared 0.02948692 at close).
- Note: donor corpus overlaps SG-A v2 corpus (same periods) — SG-B must
  count once per period.
## T13-B analysis (2026-11-26) — GATE PASS
- 9 outputs + build harness (sha e53175d93579cc5f) under
  attribution/analysis/t13-demolition/: precinct-year demolition (525),
  cost distribution (36), contact census (13,188), vocabulary census (102),
  E19 contrast, data-quality wall. Wave-manifest 10 rows; ledger row.
- Orchestrator machine checks: THIRD build byte-identical (sha equal),
  wrecking 653 / keyword 849 / pin-token 3 reproduced, table schema ok,
  cost measured $0.0206625 (27 records).
- ANALYTICAL CAVEAT (carry to all consumers): 650 of 653 wrecking permits
  carry NO pin_list token — precinct-year wrecking share rests on 3 placed
  permits; the honest shares are the UNPLACED-class counts, and the
  placement gap itself is a finding (wrecking permits are filed
  token-less). Coordinate/address inference deliberately not used.

## SG-B analysis (2026-11-26) — CHARGE-ATTR-SERVICETOGIVE-SWEEP-v1 SEAT B
- Seat/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan; session persisted; `usage.costUsd` 0.037431660 USD (74 records, ledger 34d220a0-fee4-4c9e-b369-c509242d4d7c) measured at close-authoring time. Charge sha256 0a00a3e108d6be8a578d574ad24f6bea9bc1c4d6768399eb74ae2ec712f06b33 (pin 0a00a3e108d6be8a verified FIRST ACTION).
- Outputs: attribution/analysis/servicetogive/ — servicetogive-crosswalk.csv (481 rows; sha256 258d68282ffd770b2416ef55d182dd37c0106bf3f123ba7bde9f8048134f0282), donor-universe.csv (856 rows; sha256 63acba3aad803e5cba1e10ed49bf860d81a84e907b5bb8105747ae78c0c8c565), build.py (373 lines; sha256 7fad588dc4df1c59395ccb5eea4be1c55dcb47416f5a672b36749598f0a79454), close-report.md (marker DONE-SGB). Wave-manifest rows SGB-DONORS / SGB-CROSSWALK / SGB-SCRIPT appended.
- Control PASS: 8 Mangan rows, $4,500, 2022→2026 sequence reproduced before any new-lead output; all nine baseline exact keys reproduced.
- Census: 17 distinct 38699 periods, 856 receipt rows, $708,066.67 all-in; 265 individual / 205 corporate name keys (DEFINITION difference vs probe 241/23, not tuned); 39,048 service rows; 49 exact keys / 195 two-leg rows, 272 surname-unresolved rows, 14 one-lead-only rows.
- Baseline contrast: committee 18257 has no Part 1 block in either text or PDF (0 parsed donor rows); all 481 rows classed INSUFFICIENT-COVERAGE.
- PINS reconciled: T1 turns=74/80 proj=74; read-ordering (indices/manifests before texts; register.csv never loaded); batched command passes; write-first skeleton then appends; determinism byte-identical across two full builds; facts-only scan zero hits across both CSVs and the close.
- Close: attribution/analysis/servicetogive/close-report.md — DONE-SGB.
## SG-B analysis (2026-11-26) — GATE PASS
- Cap death at 80 turns AFTER outputs+close complete (final verification
  pass only); deliverables at disk with DONE-SGB marker.
- Orchestrator adjudication: 'CONTROL FAIL' was the FIRST build's stale
  marker; producing build CONTROL_OK=True 8/8 (re-run verified, crosswalk
  byte-identical). Stale control-stop.txt REMOVED; close amended.
- Results: donor universe 856 rows (265 individual / 205 corporate keys);
  49 exact donor<->service keys; 195 TWO-LEG crosswalk rows (baseline 9
  reproduced + e3/e6/e7 extensions); 14 ONE-LEAD-ONLY; 272
  SURNAME-LEVEL-UNRESOLVED carried never merged; baseline contrast =
  INSUFFICIENT-COVERAGE for all (committee 18257 corpus has zero itemized
  Part 1 rows) — LAWSON-SPECIFIC claims NOT asserted.
- Determinism: two consecutive builds byte-identical (orchestrator
  reproduced). Cost measured $0.035463074 (70 records at close snapshot).
- Mangan positive control: PASS (8/8 donations reproduced from parse).
## GT1 analysis (2026-11-26) — CHARGE-ATTR-GIVING-TIMELINE-v1 SEAT GT1
- Charge sha256 a5f026fe4af5143adf02f84ec8a5057e945285b222056bd58ad8a5d4e5a03e06 (sha16 pin a5f026fe4af5143a verified FIRST ACTION); frozen crosswalk 258d68282ffd770b and donor universe 63acba3aad803e5c verified before computation.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 5bf782e2-e28d-4296-9b41-e28cdd415422 persisted; `usage.costUsd` 31 records, sum $0.024155222 measured at close-authoring time.
- PINS: T1 turns=31/80 proj=31; indices/manifests before frozen CSVs; register.csv never loaded; batched shell passes; write-first skeleton then section appends, marker last; two full builds byte-identical (14 output shas, 0 drift); independent sqlite re-derivation 23/23 metrics match.
- Outputs: 14 CSVs + `build_giving_timeline.py` (sha16 6006bb540f18de848) under attribution/analysis/giving-timeline/; 16 GT1 rows appended to wave-manifest.csv; 272 SURNAME-LEVEL-UNRESOLVED crosswalk rows excluded from every aggregate and counted, never merged; 14 ONE-LEAD-ONLY rows carry no donation leg.
- Measured: 49 exact donors / 195 two-leg rows / 318 provenanced timeline events with 0 missing source refs; 25 donors with first donation following first service (median 3565 days; buckets 1/1/2/21 over 1-30/31-90/91-365/>365); 42 repeat donations after latest service across 14 donors (median 3531 days); 24 donors with pre-earliest-service giving, 4 with giving starting within 12 months, 4 continuing after service.
- Cohort contrast: exact-key donors 49 keys / 124 donation rows / median $1,000 / recurrence 27/49; no-exact-service-match donors 421 keys (250 individual + 171 corporate) / 732 rows / median $500 / recurrence 158/421. Charge premise of 174 individual + 205 corporate no-match keys differs from disk (250 + 171); reported as premise difference, not tuned. Donation-rate field is 49/49 and 421/421 by construction of the donor universe.
- Same-quarter: 15 donation/service pairs across 6 donors (permit-issued/license-issued/matter-filed only); all pairs listed with donation and service row refs.
- Mangan anchor: 8/8 certified rows reproduced ($4,500; 2022-09-28 to 2026-06-23); gated permit issue dates 2019-08-09 to 2024-10-18 with two 2016 property-chain entries; first gift is 1146 days (3y1m19d) after demolition permit issue, a premise difference versus the charge's 2-years-plus-about-3-months wording. 17 D-2 periods and 8/8 certified dates inside them verified.
- Close: attribution/analysis/giving-timeline/close-giving-timeline.md — DONE-GT1.
## GT1 giving-timeline (2026-11-26) — GATE PASS
- 17 outputs + build harness (sha 6006bb540f18de84) under
  attribution/analysis/giving-timeline/. Orchestrator re-run
  byte-identical; Mangan control 8/8 (charge wording premise-diff
  reported: first gift 1146 days after demolition permit); independent
  sqlite pass 23/23.
- HEADLINE (facts-only): donor-level 25 FOLLOWS / 20 PRECEDES / 4 mixed;
  row-level 110 follows / 74 precedes. Cohort contrast: service-matched
  donors median total $1,500 + recurrence 55.1% vs no-match $700 + 37.5%.
  Same-quarter pairs 15 across 6 donors. Cost $0.029899.
## T13R placement-gap (2026-11-26) — CHARGE-ATTR-T13R-PINPLACEMENT-v1 SEAT T13-R — DONE-T13R
- Charge sha256 ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74 (sha16 pin ce477628f02a3011 verified FIRST ACTION); frozen permits sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329, stage-8 w44_parcels sha256 24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3, T13B placement census sha256 c3edbd6c84fef5db2144553d53bd9064367309f0743707d31d7ff5a2e1820300 verified before computation.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 49d95f97-cf89-4c5d-a0a8-ec0f9a2a0571 persisted; `usage.costUsd` 40 records, sum $0.045082842 measured at close-authoring time.
- CAPTURE: Assessor 3723-97qp, `$where=pin10 in(...)` over 5,137-value stage-8 universe, 200/chunk = 26 chunks, chunk-log PLANNED-before-CAPTURED 26/26. Two-source count 457,565 = 457,565 (delta 0). Latest tax_year per pin10, all distinct latest-year situs addresses retained: 18,187 rows, sha 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b; 439,378 older-year rows superseded (counted); 4 universe pin10 absent. DECLARED endpoint column-name deviation (year/prop_address_full/... vs charge's tax_year/property_address/...) mapped and documented in close.
- ANALYSIS (addendum over T13B, T13B byte-unchanged + authoritative): declared normalization tables frozen before matching; exact-normalized-address join only (no fuzzy/geocode/coordinate). Of 650 token-less wrecking rows: 509 PLACED-ADDRESS-BRIDGE (78.3%), 28 AMBIGUOUS-ADDRESS-MULTI-PIN10 (counted, not placed), 113 ADDRESS-NO-BRIDGE-HIT (UNPLACED), 0 other. Keyword-only demolition slice (21 rows) 17 placed / 4 no-hit. Placed wrecking total 512 (3 T13B token + 509 bridge); per-precinct delta 44002 +74, 44016 +74, 44010 +57, 44019 +56.
- Census-only 1,736 UNPLACED-PIN10-NOT-IN-STAGE8: 580 bridge to a stage-8 pin by address (declared contradiction count, no reclassification), 124 ambiguous, 1,032 no-hit. Full 18,336 partition reconciles: 7,696 token + 5,191 bridge + 1,014 addr-ambiguous + 2,697 addr-no-hit + 1,736 not-in-stage8 + 2 multi-precinct.
- Acceptance: two-source delta 0; independent pandas pass reproduces census + placed set 0 mismatches + 0 replay failures (exact-string replay of all 509); determinism two analysis builds + capture derive byte-identical (10 CSV shas, 0 drift). PINS T1 turns=28/70 proj=42.
- Outputs: capture dir attribution/captures/assessor-parcel-addresses-v1/ (parcel-addresses-stage8.csv, chunk-log.csv, capture harness, raw-rows.jsonl.gz); analysis dir attribution/analysis/t13r-pin-placement/ (9 CSVs + build + independent verifier); 13 `T13R-*` rows appended to wave-manifest.csv. Close: attribution/analysis/t13r-pin-placement/close-t13R-pin-placement.md — DONE-T13R.
## T13F fold leg (2026-11-26) — CHARGE-ATTR-T13F-FOLD-v1 SEAT T13-F — DONE-T13F
- Charge sha256 191225b93415d529c29d67563d4eb586aca5b212068931d2b290efc1d41b6a6e (sha16 pin 191225b93415d529 verified FIRST ACTION); frozen permits sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329 (18,336 rows) and T13R placed-bridge sha256 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a (509 rows) verified before computation.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 409b9026-b1f3-4717-ba20-a09ee0852ff2 persisted; `usage.costUsd` 37 records, sum $0.106982664 measured at close-authoring time.
- FOLD: T13R address-bridge placements folded into the T13B precinct-year demolition union — 512 placed wrecking (3 token + 509 bridge) vs T13B's 3-permit token-only basis. SUPERSET schema: T13B's 12 columns copied verbatim/unchanged; folded counts appended as `*_placed_n`/`*_bridge_n`/`*_token_n` (charge names `description_demolition_n`→`description_demolition_placed_n`, `demolition_union_n`→`demolition_union_placed_n` to preserve T13B column meaning).
- BASIS LAW upheld: 28 ambiguous + 113 unplaced token-less wrecking rows stay unplaced; 580 census-only contradiction rows NOT reclassified (that class keeps T13B label, placed 0); 17 keyword-only bridge rows added under bridge (507 wreck+keyword bridge overlap; 524 keyword bridge total; 4 keyword-only no-hit stay UNPLACED-KEYWORD). Situs-snapshot caveat carried verbatim as a comment row in every output.
- E19 contrast re-run on folded basis, 308 rows, every count single-basis-labeled; delta-vs-T13B 862 rows (794 precinct-year + 68 E19), deltas only, basis-consistent comparators.
- Acceptance: independent pandas pass (no build import) reproduces union 525/525 and E19 308/308 with 0 cell mismatches; determinism two builds byte-identical (3/3 CSV shas, 0 drift); 512/18,336 partition closed; T13B+T13R byte-unchanged (`git status` clean). PINS T1 turns=32/70 proj=44.
- Outputs: attribution/analysis/t13f-fold/ (3 CSVs + build + independent verifier + close); 4 `T13F-*` rows appended to wave-manifest.csv. Close: attribution/analysis/t13f-fold/close-t13F-fold.md — DONE-T13F.
## T13M demolition readout (2026-11-26) — CHARGE-ATTR-T13M-MEMO-v1 SEAT T13-M (memo author) — DONE-T13M
- Charge sha256 7adc8b8dc41a7abca5e36e7f5e120c0e30e14265413c40522a05e9b669969c15 (sha16 pin 7adc8b8dc41a7abc verified FIRST ACTION); frozen union sha256 33ec284efc56edada5d7589c2070c9a99d23554827429811781991616d0ca385 and E19 contrast sha256 2bc2f329fe931bc3d422fb2843a74b6f21fee13da5a04d077d81aa7cd5393520 both verified before authoring; parent artifacts byte-unchanged.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 8d106853-ff3e-4134-88f3-f38b97e4b052 persisted; `usage.costUsd` 29 records, sum $0.037220172 measured at close-authoring time.
- DELIVERABLE (inference-grade, first memo-class artifact in T13): attribution/memos/MEMO-T13M-demolition-readout.md (97 lines, ≤2pp, decision-oriented), sha256 b9d298fd9530d18e85077e52bcfb5bd9698e4476c35f8472f732ce883ba03582, with claim-trace appendix C1–C19 mapping every numeric claim to artifact + row key.
- VERDICTS: E1 CONCENTRATION PASS (44016 75/512=14.7%, 44002 74/512=14.5% [SS]; top-5 309/512=60.4%; top-2 3.1× uniform; 2006-08 130/512=25.4%, median year 2014) with owner-cluster lens OPEN (no demolition-ownership table gated). E2 TIMING PASS on quantification, directional precedence OPEN: transition pins on placed wrecking 59/97 (60.8%) vs first-yes 54/600 (9.0%) = 6.8× (union basis 64/97 vs 70/600), but crossings are pin-membership not signed time order. E3 PRECEDENCE-WITH-DISTANCE OPEN — no signed wrecking→transition lag in gated tables; named capture = pin-level signed-lag join (inputs already gated). E4 HONEST-NULL PASS — each claim states its refutation; precinct skew inseparable from parcel-mix; E19 contrast equally consistent with corridor co-location; both nulls fail to restore uniformity (refutes "scattered decline").
- Guardrails: [SS] situs-snapshot caveat inline on every bridge-derived figure (509/512 placed are bridge); denominators on every share (512/653=78.4%, 600, 97, 18,336, 150); no causal language beyond "consistent with"; C3839 cited as single-case pattern instance with limitation stated; no mixed basis; crosstab arithmetic only, no new join/corpus computation (OPEN not improvised).
- Outputs: attribution/memos/ (memo + this close). No new tabular CSV and no memo/appendix wave-manifest rows (appendix is an in-document Markdown table). Close: attribution/memos/close-t13M-memo.md — DONE-T13M. Reviewer seat R dispatched separately; not self-reviewed.
## T13L signed-lag (2026-11-26) — CHARGE-ATTR-T13L-LAG-v1 SEAT T13-L — DONE-T13L
- Charge sha256 bdd94b8bed3b8a14db3a8cc2532b99e1d3a30697cdb184d7550b877df24b774c (sha16 pin bdd94b8bed3b8a14 verified FIRST ACTION; brief path had a doubled `attribution/` segment — real path carries the pinned content). All four frozen inputs sha-verified before computation: bridge 32fe4d41…ed8a (509), onsets 2aa62964…a126 (600 FIRST-YES-PIN), timing 6a6bbc79…d040 (97 TRANSITION), permits def43f7c…8329 (18,336). Parent artifacts (T13B/T13R/T13F/MEMO-T13M) byte-unchanged.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 0fa14ca5-91ec-4b98-8c79-e15ea2b8d60b persisted; `usage.costUsd` 23 records, sum $0.029285256 measured at close-authoring time.
- DELIVERABLE: attribution/analysis/t13l-lag/ — t13l-pin-join.csv (97 intersecting pins, sha ce05f7ad…84ae), t13l-lag-distribution.csv (5 rows, sha 94e51c1c…176c), t13l-precedence-census.csv (7 rows, sha 86b58adc…d76c), t13l-delta-note.md (proposal only; memo NOT edited, sha 9c068505…372b) + build + independent verifier + close (sha 6c19e288…403e). 7 `T13L-*` rows appended to wave-manifest.csv.
- SETS: placed-wrecking = 3 token + 509 bridge = 512 permits over 469 distinct pins (40 multi-permit pins, max 4); intersecting 97 (FIRST-YES 54, TRANSITION 58, both 15), non-intersecting 372 counted. TRANSITION 97 rows over 95 pins = 59 pin-year events (58 distinct placed pins; one placed pin 1429204037 carries 2002;2006).
- SIGNED LAGS (primary, year-only, lag = event_year − earliest wrecking year; lag>0 = wrecking first): FIRST-YES n 54, median −14.5, min −27, max 17, ≤0 51, 1–3 0, 4–7 0, >7 3. TRANSITION n 58, median 1, min −24, max 19, ≤0 2, 1–3 46, 4–7 7, >7 3. Precedence: FIRST-YES 3/54 lag>0 vs 51/54 ≤0; TRANSITION 56/58 lag>0 vs 2/58 ≤0; lag=0 zero in both. Sensitivities (latest-wrecking / latest-transition) reported as SENS-* rows, never swapped.
- ACCEPTANCE: independent pass 97 rows 0 mismatches; determinism 3/3 CSV shas byte-identical over two runs; reconciliation 97+372=469 distinct pins / 512 permits / 40 multi; all 112 populated lag cells trace to their own (wrecking_year, event_year) pair (0 trace fails).
- Guards: [SS] situs-snapshot tag on bridge rows (509/512); year-only grain (lag 0 ≠ same-day); denominators stated per row; E19 event types never averaged; no inference language beyond count/lag/match facts. MEMO-T13M §E2/E3 amendment remains principal-gated.
- Outputs: attribution/analysis/t13l-lag/ (3 CSVs + delta note + build + verifier + close). Close: attribution/analysis/t13l-lag/close-T13L.md — DONE-T13L.

## Attribution wave — T13N ownership census (2026-11-26)
- Seat T13N — CHARGE-ATTR-T13N-OWNERSHIP-v1 (charge 2 of 3 demolition-permit follow-ups). Charge sha256 532a2a8104eab514b4d3870761ed2f44555cd313683454de78a0cfc07fee845c (sha16 pin 532a2a8104eab514 verified FIRST ACTION). Frozen inputs verified before computation: permits-ward44-v2.csv def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329; t13r-placed-wrecking-address-bridge.csv 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a; T13B + E20 universes present and byte-unchanged.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 3b18e487-63fa-4d5e-86db-a7b749239395 persisted; `usage.costUsd` 35 records, sum $0.043406346 measured at close-authoring time.
- DELIVERABLE attribution/analysis/t13n-ownership/ (10 manifest rows T13N-*): operator census on two declared bases — VERBATIM (t13n-operator-census.csv, contact_2 117 distinct names, top-1/3/5/10 = 10.87/30.17/40.58/50.54% of 653) and NAME-NORM v1 (t13n-operator-census-normalized-basis.csv, 105 distinct, top-10 52.22%); operator×precinct (t13n-operator-by-precinct.csv); name-match census (t13n-name-match-census.csv, 112 rows, every row carries universe + normalization path + collision flag); declared normalization rules; open-capture spec; independent verifier.
- FINDINGS (facts only): 653 wrecking permits reconcile as 512 placed (3 pin10-token + 509 address-bridge) + 141 unplaced; 0 blank contacts in either slot (counted as BLANK-NAME 0 / BLANK-TYPE 0). 44002/44016 volume concentration is NOT single-operator — 27 and 31 distinct operators, top-3 shares 41.9%/43.2%, lead operator 16.2%/18.9%. Name matches: OWNER 75 distinct operator names (54 verbatim/21 normalized, 23 collision-flagged), LOBBYIST-CLIENT 32 (18/14, 4 flagged), DONOR 5 (0/5, 2 flagged; e.g. GOLD BRAD↔"Gold, Brad", MILLER PATRICK↔"Miller, Patrick"). NAME-MATCH LAW restated verbatim: a name match is a LEAD, never an identity.
- ACCEPTANCE: independent pass 0 mismatches (INDEPENDENT-PASS CLEAN); determinism byte-identical double build (sha drift = 0); census sums reconcile 653/512 with blank classes counted; every match carries universe+path+collision flag. Deed/grantee capture declared OPEN (proposal only; no capture executed). Parents T13B/T13R/T13F/MEMO-T13M byte-unchanged. Close: attribution/analysis/t13n-ownership/close-T13N.md — DONE-T13N.

- Seat T13G (as-of-situs analysis leg) — CHARGE-ATTR-T13G-ASOFSITUS-v1; charge sha256 c97759918f675b242f6b09d7dcdec99afb9213c2815f8387349c22be3030e41d (sha16 pin c97759918f675b24 verified FIRST ACTION; brief path had a doubled `attribution/` segment). Frozen inputs sha-verified before computation: raw-rows.jsonl.gz 5b584eb1…b844 (457,565 rows; tax_year range 1999–2026 — cache governs over the charge's "2006–2026"), parcel-addresses-stage8.csv 95be4f54…397b, permits-ward44-v2.csv def43f7c…8329 (18,336), tables/w44_parcels_stage8.csv 24775f4d…07b3. Parent artifacts T13B/T13R/T13F/MEMO-T13M byte-unchanged (28 T13A/T13B/T13F/T13R files sha-checked vs wave-manifest, 0 mismatches).
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 9729dc1b-7d0d-4233-b3ce-abe08bf396cb persisted; `usage.costUsd` 25 records, sum $0.041740902 measured at close-authoring time.
- DELIVERABLE: attribution/analysis/t13g-asofsitus/ — t13g-asof-placement-census.csv (10 rows; sha 1be40c28…091a), t13g-delta-vs-t13r.csv (658 rows = 650 PERMIT + 4 BUCKET + 4 TOTAL; sha 9a288fde…d33f), t13g-stability-verdict.md (99 lines; sha b1d56407…e1f4) + build_t13g_analysis.py + verify_t13g_independent.py + close-T13G.md (sha d417ab41d86d3f87ecb2c74b08356ad7ea775d26e16a3cb5e74a27e180c9d299). 6 `T13G-*` rows appended to wave-manifest.csv.
- RESULT: as-of placement 369 vs 2026-snapshot 509 → placed-total delta −140 → **DRIFTED** (pre-registered rule: STABLE iff placed-both=509 and zero churn). Buckets: placed-both 338, placed-2026-only 171, placed-asof-only 31, unplaced-both 110 (partition 650). Drift attribution: 170/171 lost = `no-asof-row-for-pin-at-issue-year` (source-coverage limitation, defect ledger 2), 1 address/key-absent; gained = 23 address/key-absent-in-snapshot + 8 snapshot-ambiguous resolved as-of. Lag (placed): 364/4/1 at 0/1/4 years. pin10 moved among placed-both 0; forward-dated 0; PRE-SOURCE-ERA 0; fallback usage 0.
- ACCEPTANCE: independent stdlib pass (inverse key→(pin,year) index + bisect, re-implemented normalization) 0 mismatches (census, placed set symdiff 0, buckets 0); determinism 2/2 CSV shas byte-identical; census=650; delta partition=650; no forward-dated situs. [SS] situs-snapshot caveat RETAINED (verdict DRIFTED); the frozen cache's per-parcel historical address coverage is a declared OPEN. No memo edit under this charge. Close: attribution/analysis/t13g-asofsitus/close-T13G.md — DONE-T13G.

## Attribution wave — T13D deed capture, Wave 1 (2026-11-27)
- Seat T13-D — CHARGE-ATTR-T13D-DEEDS-v1; charge sha256 6f9bdb4c9a017fd74cb0d4baf253f5416b2a33486fe7b6db5748453420089c77 (sha16 pin 6f9bdb4c9a017fd7 verified FIRST ACTION). All frozen inputs sha-verified before first fetch: bridge 32fe4d41…ed8a, stage-8 parcels 24775f4d…907b3, E20 donor/owner/lobbyist universes 2cf8030f…645 / ba217009…3392 / af82e500…adb0, all T13N census/rule/close files; 261 precedent files enumerated in gate-input-shas.txt 27d4630a…ef49. Final `sha256sum -c`: 0 mismatches; parents byte-unchanged.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session dfb1915f-7c9f-48d0-815f-5e62887c0ee5 persisted; `usage.costUsd` 112 records, sum $0.068375103 measured at close-authoring time.
- DELIVERABLE: `attribution/captures/crs-deeds-wrecking-v1/` — chunk-log.csv (2,040 data rows; sha 69857ced…24fe), wave1-universe.csv (138; sha ea62d579…7fc5), documents-catalog.csv (647; sha 8239152b…dac), deeds-parcels-wave1.csv (841 parcel×doc rows; sha b6cfe347…af69), deeds-owner-name-match.csv (46 LEADS; sha 1a581e0b…0d1e), deeds-summary.md (sha 03c1219d…5d74), close-T13D-deeds.md, frozen fetch/build/verify/repair scripts. 827 HTML + 648 text dumps saved; no image/PDF/cart bytes.
- FINDINGS (facts only): 138/138 pins fetched, 14 ZERO-DOCS, 0 outside Wave-1; 4,669 result-page rows, 670 DEED-CLASS + 171 NEAR in-scope rows, 647 distinct detail docs, 3,826 excluded docs counted; 119 pins carry LATEST-DEED. DEED-CLASS cells: WARRANTY 366, QUIT CLAIM 148, DEED IN TRUST 93, SPECIAL WARRANTY 43, DEED 20. NO-TEXT-LAYER 0. Grantee top share CHICAGO TITLE LAND TRUST CO TR 26/1,140 = 0.0228. Sell-through: 283 demolition-before-sale pairs (101 parcels), 641 sale-before-demolition pairs (115 parcels), 0 same-day/null; bridge rows carry T13L [SS] caveat. Name matches: 44 OWNER, 2 LOBBYIST-CLIENT, 0 DONOR; 6 collision-flagged of 46; every row lead-only. Charge's "148 permits" arithmetic differs from 148 bridge rows + 1 token wrecking permit = 149 measured; declared in close, pin set unchanged.
- DEVIATIONS: four result pages capped at 100 rows; `page` parameter ignored by CRS, so the amendment's page-walk was replaced by the site's own SortResultByPin sort links (same host, no purchase flow); 6 newly found deeds backfilled; 12 initial page-shape failures + 36 sort-lane HTTP 500 retries + 1 interrupted row closed with FAILED reason codes. E8 ResultByPin/Detail request shape, 3s sequential cadence, 15s/60s retry ladder, and the byte-identical precedent text-dump method were reused verbatim.
- ACCEPTANCE: `verify_t13d.py` VERDICT PASS — 0 unresolved/orphan chunk rows, 0 off-list delta codes, 0 out-of-wave pins, 0 name-trace failures across all 841 rows, 0 unflagged leads, 1 LATEST-DEED per pin. Two builder passes re-parsing saved HTML produced byte-identical CSV/MD (0 sha drift). Close: attribution/captures/crs-deeds-wrecking-v1/close-T13D-deeds.md — DONE-T13D.

## Attribution wave — T13-DC deed-chain analysis leg (2026-11-27)
- Seat T13-DC — CHARGE-ATTR-T13DC-DEEDCHAIN-v1; charge sha256 08ecd66301ef1c7884d87fdfd17485c41c3bdd573cc001219c65d3a5f8a7302c (sha16 pin 08ecd66301ef1c78 verified FIRST ACTION). All 7 hashed frozen inputs verified before computation and re-checked after: 0 drift; parent artifacts byte-unchanged. ZERO network fetches; CRS URL strings in session are inert reads of frozen data, 0 fetch/search tool events.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 1be0e500-0d79-4a50-bd49-36af818d3ea9 persisted; `usage.costUsd` 36 records, sum $0.02806418 measured at close-authoring time. Metering cap 70: peak `T1 turns=35/70 proj=49`; write-first skeleton, batched checks, index-first reads.
- DELIVERABLE: `attribution/analysis/t13dc-deed-chain/` — t13dc-pin-chains.csv (650 links; sha 76bc1a9b…43cc3), t13dc-grantee-recurrence.csv (930 rows, 925 NAME; sha 49c2fa8e…bc688), t13dc-acquisition-timing.csv (658 rows; sha 0d22a1ab…31e9), t13dc-flip-census.csv (192 rows; sha 4771ca49…7c4b), t13dc-summary.md (sha a62d7f4d…82b2) + builder/verifier + close. Eight T13DC-* rows appended to wave-manifest.csv.
- FINDINGS (facts only): chain census 6 TRUNCATION-SUSPECT / 16 ZERO-DOCS / 3 NEAR-ONLY / 79 CHAIN-GAP-DECLARED / 34 COMPLETE; 160 gap pairs over 84 pins (5 carry higher-precedence labels); 6 capped pins enumerated mechanically; 3 shared docs; 9 multi-permit pins; token pin uses N2975507:2026-10-28. Accumulation: 1,084 normalized grantee attributions over 138 parcels; top-1/3/5/10 = 0.018450/0.032288/0.041513/0.059963; pre-registered rule yields **DIFFUSE** (top-5 <25%), unretuned. Timing: AFTER-DEMOLITION 213/650, ≤1Y 98/650, 1–3Y 25/650, 3–7Y 29/650, >7Y 285/650, UNBANDED 0/650; within-3Y share 0.189231. Flips: 192 pairs over 87 parcels, counts only. Recurring names are RECURRING-NAME facts, never identities; R-B3 respected; capped-pin shares are LOWER BOUNDS.
- ACCEPTANCE: independent verifier 0 mismatches cell-by-cell on all 4 tables and readouts verified; 2 builder passes byte-identical (0 sha drift); bidirectional reconciliation 650+191=841 with 16 ZERO-DOCS placeholders counted separately; every chain labeled, every NAME row collision-flagged. Close: attribution/analysis/t13dc-deed-chain/close-T13DC-deedchain.md — DONE-T13DC.

## Attribution wave — T13-F2 flip-market analysis leg (2026-11-27)
- Seat T13-F2 — CHARGE-ATTR-T13F2-FLIPPERS-v1; charge sha256 89b0a2690be563349428d578f402d8760b96694d9b50a0ff5471db20dd72c0bf (sha16 pin 89b0a2690be56334 verified FIRST ACTION). All 7 frozen-input groups sha-verified before computation and re-checked after (0 drift), including E20 donor `2cf8030f…04645` / owner `ba217009…c3392` / lobbyist-client `af82e500…dadb0` and operator census `16f94f10…33a055`; chunk-log `69857ced…99a49` equal at gate and close; 0 network fetches; parent artifacts byte-unchanged.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session f777a435-7876-41d4-8127-8ebe499f625c persisted; `usage.costUsd` 40 records, sum $0.024156323 measured at close-authoring time. Metering cap 70: peak `T1 turns=41/70 proj=57`; write-first skeleton, index-first reads, batched checks.
- DELIVERABLE: `attribution/analysis/t13f2-flippers/` — t13f2-flip-pairs.csv (192; sha 78aec6d4…d947deb), t13f2-flipper-recurrence.csv (305 = 301 NAME + 4 READOUT; sha 1c891dfa…5a3d9e8), t13f2-flipper-concentration.csv (30; sha b204ee51…6d958a), t13f2-flip-name-match.csv (45; sha 86548de2…46cb88), t13f2-summary.md (170 lines; sha 3ad5d4c7…b9e3b442), builder/verifier scripts, close. Eight T13F2-* rows appended to wave-manifest.csv.
- FINDINGS (facts only): 192 flip pairs over 87 parcels reconcile bidirectionally on (pin10,d1,d2) with 192/192 window-day MATCH. Concentration denominator = total name attributions N=333 buyer / M=276 seller (not 192); buyer top-5 23/333 = 0.069069 → **DIFFUSE** under the pre-registered 40%/25% rule, seller top-5 14/276 = 0.050725 → DIFFUSE; 301 distinct buyer names, 19 recurring (≥2 pairs), 282 one-off. Both-sides consideration coverage 131/192 = 0.682292; deltas raw, median 71,000.00, min −1,500,000.00, max 18,845,000.00. Demolition position: 3 BETWEEN, 35 BEFORE-PAIR, 94 AFTER-PAIR, 60 BOUNDARY-UNPLACEABLE enumerated with days/deltas. Leads: 45 exact-normalized-string rows (OWNER 33, OPERATOR 12, DONOR 0, LOBBYIST 0), 4 collision-flagged; leads are never identities (R-B3). OPEN items named with fetches; none executed.
- ACCEPTANCE: independent verifier `INDEPENDENT-PASS CLEAN — 0 mismatches` cell-by-cell on all four CSV tables plus readouts; two builder passes byte-identical (0 sha drift); every delta traces to two numeric cells; every lead collision-flagged. Close: attribution/analysis/t13f2-flippers/close-T13F2-flippers.md — DONE-T13F2.

## Attribution wave — N2 corridor axis + re-cut leg (2026-11-27)
- Seat N2 — CHARGE-ATTR-N2-CORRIDOR-JOIN-v1; charge sha256 6a1faa206288b278606eaf0d793fc04304cf4af519945c23aaafb2641369df8a (sha16 pin 6a1faa206288b278 verified FIRST ACTION). All 7 frozen inputs sha-verified before computation and re-measured after: 0 drift; chunk-log 69857ced…99a49 equal at gate and close; parent artifacts byte-unchanged. ZERO network fetches — cmd-lane session audit: 0 web_fetch/web_search/curl/HTTP tool events, tool set shell_command/read_file/read_directory/grep/write_file/edit_file only.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 3cb4504c-1d70-4a1c-ad2b-450682a67b7d persisted; `usage.costUsd` 42 records, sum $0.025947308 measured at close-authoring time. Metering cap 70: `T1 turns=42/70 proj=46`; write-first skeleton, batched checks, index-first reads.
- DELIVERABLE: `attribution/analysis/n2-corridor/` — n2-corridor-axis.csv (5,133 pin-grain rows; sha bd462753…88a79), n2-deeds-by-corridor.csv (841; sha 662b2d16…5026), n2-wrecking-by-corridor.csv (509; sha 56ec6ad4…ca09), n2-onsets-by-corridor.csv (600; sha f900fb9d…54e982), n2-lag-by-corridor.csv (97; sha 9ef9e92e…e94), n2-flips-by-corridor.csv (192; sha 1852bbf7…e068ea), n2-summary.md (150 lines; sha 7e16fdc6…7cc3f), build/verify scripts and close. Ten N2-* rows appended to wave-manifest.csv.
- FINDINGS (facts only): strip rule reproduces charge measured counts — 13,344/18,187 post-suffix rows, 1,051 multi-row pins, 5,133 pins. Pin census CORRIDOR-COMMERCIAL 745 / RESIDENTIAL-STREET 2,170 / OTHER 2,196 / UNCLASSIFIABLE-ADDRESS 22; row-grain cross-check 2,022+7,358+8,741+66=18,187. Commercial-precedence wins on multi-row pins 106 (4 over a residential segment, 5 over OTHER), winning-street census BELMONT 161 / HALSTED 146 / CLARK 248 / SOUTHPORT 190. Deeds 841/841 conserved as (pin10,doc_number) multiset, 0 blank dates; wrecking 509/509 bridge identities on 509-BRIDGE-BASIS with T13M bands 130 (2006–08) and 148 (2012–15) re-read, 3-token 512-vs-509 delta minuted; onsets 403 first-snapshot + 197 observed = 600 (30 roll-up rows checksum only, never re-cut); lag 97/97 with LE0 51 / GT7 3 / NO-INTERSECTION 43; flips 192/192 against both frozen tables. Every corridor-empty cell declared EMPTY; [SS] caveat pinned in every output header; R-B3 facts only.
- ACCEPTANCE: independent verifier `INDEPENDENT-PASS CLEAN — 0 mismatches` on cell-by-cell axis rebuild and bidirectional re-cut key conservation; two builder passes byte-identical (0 sha drift); zero fetch/search events; chunk-log sha invariant. Close: attribution/analysis/n2-corridor/close-N2-corridor.md — DONE-N2.

## Attribution wave — N1 Lakeview narrative skeleton leg (2026-11-27)
- Seat N1 — CHARGE-ATTR-N1-NARRATIVE-SKELETON-v1; charge sha256 803a528eccdccfc9f2473f90414a221e85eb13ad12011f2c30ca5f4ab7b4db0f (sha16 pin 803a528eccdccfc9 verified FIRST ACTION). All pinned frozen inputs re-measured at close: 0 drift; chunk-log 69857ced…99a49 equal at gate and close; parent artifacts byte-unchanged. ZERO network fetches — no web_fetch/web_search/curl/HTTP tool event.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 050fec18-7e80-45be-80fd-47e39510b1d7 persisted; `usage.costUsd` 16 records, sum $0.010942360 measured at close-authoring time. Metering cap 40: `T1 turns=16/40 proj=22`; write-first skeleton, batched checks, index-first reads.
- DELIVERABLE: `attribution/memos/MEMO-N1-lakeview-narrative-skeleton.md` (87 lines; sha 03938966abee68c5dd6aa68936310ee69f2bfddebe15894bf1e4bf74400ceaca); one N1-SKELETON row appended to wave-manifest.csv.
- FINDINGS (facts only): four-phase testable spine — 1990s entry (12/56 commercial/residential 1990–99 deed cells, evidence-thin under G4a/b), 2000s turnover (21/40 deed cells; 192 pairs / 87 parcels, DIFFUSE both sides, 36 COMPLETE / 137 CHAIN-GAP-DECLARED / 19 TRUNCATION-SUSPECT, 2 shared-doc pairs; appreciation OPEN), 2006–08 and 2012–15 bands (130/509 and 148/509, corridor cells 10/66/53/1 and 12/64/72/0), redevelopment/renewal (97 lags, 51 LE0 / 43 NO-INTERSECTION / 3 GT7; 56/58 TRANSITION wrecking-first; 197 observed-band onsets). Eight OPENs, each with a named capture; G4a–d quoted verbatim; all corridor figures are N2 cells [SS], anything else PENDING-N2 or OPEN.
- ACCEPTANCE: every numeric claim maps to artifact+row key and was reproduced at disk; determinism byte-identical re-write (sha 302e7d30f8ef70fe4641722771f13e65a4d16ec9ae206058411fe65017f9fe69 before/after, 0 drift); R-B3 no identity/intent/beneficial-owner language. Memo: attribution/memos/MEMO-N1-lakeview-narrative-skeleton.md — DONE-N1.

## Attribution wave — N3 corridor-baseline deed capture (2026-11-27)
- Seat N3 — CHARGE-ATTR-N3-CORRIDOR-BASELINE-CAPTURE-v1; charge sha256 1450dfb58a4e55d2190364293ef840101e4bb9d395508ab3f82ac419bdc6531c (sha16 pin 1450dfb58a4e55d2 verified FIRST ACTION). All frozen inputs and parents sha-verified before first fetch and re-measured at close: 0 drift; parent T13D chunk-log 69857ced…99a49 unchanged; N2 axis bd462753…88a79 unchanged. Sample n3-sample-parcels.csv written first, sha 227ffc18…46db78, byte-identical after all fetches.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 7869650f-cc71-4719-b043-ad47ad694639 persisted; `usage.costUsd` 40 records, sum $0.022935069 measured at close-authoring time. Metering cap 150: `T1 turns=40/150`.
- DELIVERABLE: `attribution/captures/crs-deeds-corridor-baseline-v1/` — n3-sample-parcels.csv (128; sha 227ffc18…46db78), chunk-log.csv (1,060 data rows; sha 60ef4b96…dcedcf2), fetch-outcomes.csv (128; sha d7606384…2e4be3), deeds-parcels-corridor-baseline.csv (324 rows, verbatim wave1 schema, basis CORRIDOR-BASELINE; sha 95af1e53…021bb), documents-catalog.csv (323; sha 9acc45d6…f99468), build/verification scripts and close. Nine N3-* rows appended to wave-manifest.csv.
- FINDINGS (facts only): 128 sampled pins (16 streets × 8; 38 wave1 pins excluded by pre-registered rule); outcomes DEEDS-CAPTURED 86 / ZERO-DOCS 37 / FAIL-OPEN 5; 3,522 result-page document totals, 3,270 parsed rows, 2,827 EXCLUDED-CLASS rows counted, 119 duplicate result rows deduplicated; 245 DEED-CLASS + 79 NEAR rows, 323 distinct detail docs, 0 NO-TEXT-LAYER, 76 LATEST-DEED flags. Recorded-date buckets PRE-1985 1 / 1985–89 39 / 1990–99 87 / 2000–09 75 / 2010–19 68 / 2020–26 54 over 324 rows. [SS] situs-snapshot caveat carried on every deed row.
- FAILURES: 5 FAIL-OPEN parcels (1429216030, 1428106013, 1420410008, 1421306025, 1428104013), all capped result pages whose SortResultByPin page-2 fetch returned HTTP 200 with page-shape drift on all 3 attempts; 15 FAILED chunk rows, all kind=page. Header prepended to chunk-log after first fetch (no fetch row altered) and fetch-side `near` evidence counter bug declared; NEAR recomputed from frozen HTML. Single host crs.cookcountyclerkil.gov across all fetch URLs; 0 foreign hosts.
- ACCEPTANCE: 128/128 outcome rows, 324/324 unique (pin10,doc_number) rows traced to CAPTURED detail fetches with 0 orphans, 0 name-trace failures, 0 duplicate keys; chunk-log sha 60ef4b96…dcedcf2 measured at close. No analysis over captured deeds in this leg; R-B3 facts only. Close: attribution/captures/crs-deeds-corridor-baseline-v1/close-N3-baseline.md — DONE-N3.

## Attribution wave — Z2 policy-timeline probe (2026-11-27)
- Seat Z2-PROBE — CHARGE-ATTR-Z2-PROBE-POLICY-TIMELINE-v1; charge sha256 3c905359a93e53690aaad0c6f1c122295efbc4ec222f34b832661059e4b555f9 (sha16 pin 3c905359a93e5369 verified FIRST ACTION). Pins surface (E7-FILED/E7-SPONSORED/E7-ZONING/e7-persons/e6-attachment-links/e6e7-manifest/.e6e7-census) sha-verified before first fetch and re-measured at close: 0 drift; 318 e6-details intact.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 60e6d908-093f-456f-8eda-9ac3727918a7 persisted (print-mode single invocation — 1 traceId; transcript+usage flush at completion). `usage.costUsd` 0 records flushed at close-authoring time (buffering fact recorded; measurement command pinned in receipt; no estimate fabricated).
- DELIVERABLE: `attribution/captures/z2-policy-probe/` — z2-probe-receipt.md (sha 045d3753…267a), chunk-log.csv (34 fetch rows, sha 99eba4e0…540d3), samples-manifest.csv (33 saved samples sha-recorded, sha b3605658…1bc24), samples/ (33 files, all ≤5MB). Four Z2P-* rows appended to wave-manifest.csv.
- VERDICT: FEASIBLE-WINDOWED (CONDITIONAL-GO) — sponsor-scoped ELMS route (sponsors/any + introductionDate window, committee as post-filter NOT recall filter) covers 2010-12-08→2026 with 19 SPONSOR-ATTRIBUTED zoning-committee-scoped events (Lawson 11 incl. 7 co-sponsored / Tunney 8 / Hansen EMPTY unresolvable); 1990-2009 leg = named Council-journal archive route (chicityclerk.com paginated index 1981-present → S3 PDFs; year-filter broken as-probed; early-90s PDFs >5MB — 15,463,960 bytes measured; text-layer untested at probe cap, OCR risk declared).
- KEY PROBE FACTS: ordinance text era-split — 2010 born-digital text / 2017 OCR-grade / 2025-2026 image-only (0 fonts, all three modern samples incl. both ward-44 zoning ordinances) → OCR is a material capture cost; controllingBody mutates to City Council on 90-Final (committee-only filters drop enacted items); ELMS rejects startswith/contains in sponsors lambda (HTTP 400); pagination skip/top probed live (tail 3 of 8); TIMELINE ANCHOR = finalActionDate (None while pending → actions[] fallback), introductionDate never the silent anchor; detail schema has NO applicant/attorney fields (name law applies to title prose only, RECURRING-NAME + R-B3).
- BUDGET: 34/40 fetch rows (1 ABORTED >5MB pre-persist, 0 retries); Q2b sub-budget breach DECLARED (13 vs ≤12); 6 hosts, all ledger-listed before first fetch; 0 rate-limit events; bare-GET posture on all hosts.
- ACCEPTANCE: every Q1-Q5 answer cites chunk-log rows or disk artifact+sha; verdict assigned with measured condition; route executable with per-step row citations; coverage reconciled (2010-2026 ELMS + 1990-2009 journal alternative, no silent omission). Close: attribution/captures/z2-policy-probe/z2-probe-receipt.md — DONE-Z2P.
## Attribution wave — Z3 ELMS timeline capture leg (2026-11-27)
- Seat Z3 — CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1; charge sha256 602217668318be0eb37132f27c2e230bad61c620bfc53a429348a4efcd46acb8 (sha16 pin 602217668318be0e verified FIRST ACTION). All frozen inputs sha-verified before first fetch and re-measured at close: 0 drift; e6-details 318 files with per_file map 318/318 re-hash MATCH; T13R pin ce477628… verified. Single host api.chicityclerkelms.chicago.gov; 0 foreign hosts; 0 attachment bytes.
- Lane/billing (observed from session metadata; no dispatch note supplied): OpenRouter lane via opencode CLI; model tencent/hy4-flash; flash tier; cap 150. NOT cmd/Command Code, NOT Nous, NOT Xiaomi — boilerplate not transcribed. Metering surface checked (Hermes usage ledger 4,101 records all nous/GLM; opencode state has no cost field): no usage.costUsd record for this lane/session → UNMEASURED-NO-METER declared, no estimate fabricated (TOKEN-COST-PINS pin 6). T1 turns ≈ 40/150 proj ≈ 46.
- DELIVERABLE: attribution/captures/z3-elms-timeline-v1/ — z3-diff-census.md (49 lines; sha 82e88ec2…fb321), z3-matters-index.csv (10,898 rows; sha 463fec48…b94be), z3-reconciliation.csv (23 rows; sha 1a890604…e21d), chunk-log.csv (27 rows; sha 3fc4e8e4…bf1e), 23 saved list-page samples, z3-details/ EMPTY (trigger 0, declared), build/fetch scripts, close sha bad4bd4f155c840835e6f0c4c60f562fcc9ce1e2bab9a391b9907af4d1c917d8. Seven Z3-* rows appended to wave-manifest.csv.
- FINDINGS (facts only): meta.count Lawson sponsor 367 / Tunney sponsor 5467 / Lawson filing 130 / Tunney filing 4934 (name-string pin 'Tunney, Thomas' confirmed; trailing-space displayName not used). Disk overlap 0/318 on all four → 100% net-new. FA-null 97/367, 92/5467, 28/130, 26/4934; 11 Lawson FA-null rows at 90-Final; file-sponsor sets are full subsets of sponsor-membership. Co-sponsorship 0 (structural, disjoint tenures). filingSponsorId: 130/227/10 (Lawson sponsor), 4934/532/1 (Tunney sponsor); 137-vs-130 name/id divergence = 7 Lawson-named zero-GUID + 3 Johnson-named zero-GUID carried verbatim. ZONING classification structured 19 / title-only 35 / unclassified 10844. MATTER-KEY 5,827 distinct; 7 re-filing groups (survivor later recordNumber, superseded marked REFIL-OF); 0 malformed recordNumbers.
- BUDGET: computed need 266 (23 pages + 243 FA-null detail triggers) > 60 FIXED — SPLIT/breach DECLARED and carried, never hidden, never silently narrowed. Detail leg narrowed to 0 lawful fetches (index needs no actions[]/sponsors[]; FA-null rows carry EMPTY:FA-NULL-LIST-SIDE); list leg carried in full. Actual 27/60 (23 list pages + 4 close-time drift checks), 0 retries, 0 FAIL-OPEN. Close-time meta.count drift 0 on all four routes.
- ACCEPTANCE: determinism byte-identical (census/index/recon re-run 0 sha drift); bidirectional per-route index counts == meta.counts; every index row sourced to CL-xxx; every chunk-log filter names a pinned sponsor; zero-GUID verbatim; timeline anchor verbatim (650 rows where finalActionDate==introductionDate as published, not a default). Close: attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md — DONE-Z3.

## Attribution wave — Z4 policy timeline assembly + classification (2026-11-27)
- Seat Z4 — CHARGE-ATTR-Z4-POLICY-TIMELINE-ASSEMBLY-v1; charge sha256 896e30c63889b4700e6c41ab995cada988a3291b87335ea7cbf39fe95a33f935 (sha16 pin 896e30c63889b470 verified FIRST ACTION). Four frozen inputs re-measured with sha256sum at gate and again at close: 0 drift; Z3 index sha16 463fec4830ac21e0 reproduced; PINS charge ce477628… verified. Parent artifacts byte-unchanged. ZERO network fetches (no probe, no corridor join).
- Lane/billing (observed from own session metadata; boilerplate not transcribed): opencode CLI → OpenRouter provider, model tencent/hy4-flash (exact session model ID openrouter/tencent/hy4-flash), flash tier; session ses_de0a84f88ffexk8Hz4BztU0m9m; cap 60. `usage.costUsd` $0.012048859 measured from the opencode session DB at close-authoring time (self-visible); not EMPTY, no estimate fabricated. T1 turns=44/60 proj=50. Write-first skeleton, batched shells, index-first reads.
- DELIVERABLE: attribution/analysis/z4-policy-timeline/ — z4-matter-key-assignment.csv (5,827 rows; sha dc39481b…3b1bda), z4-classification-census.csv (6 cells; sha caa198d9…e08bad2), z4-zoning-series.csv (56 rows; sha d901db09…d16777b7), z4-policy-readout.md (sha 5a392c0d…5206b1423b3b), build_z4.py (sha 93773b33…c89c7f6993), close-Z4-policy-timeline.md. Six Z4-* rows appended to wave-manifest.csv.
- FINDINGS (facts only): 6-cell census (TRUE 23/8/2, FALSE 5621/80/93) = 5,827 MATTER-KEY each once; filter delta sponsor 5,827 / filing 5,062; 9 REFIL-OF rows in 7 groups reported separately. Classifier reproduction: structured 19 route/12 MK any-row/11 survivor; title-only 35 route/22 MK; 54 route/34 any-row/33 survivor; delta 19-vs-35 visible. Zoning ENACTED 23 MK (Tunney 9 / Lawson 14), 6 cross filing-year→FA-year, anchored on FA year; CL2011-2359 FA-before-intro anomaly carried verbatim. 11+1 drift: 94 MK FA-null+90-Final (122 route occ: Lawson sponsor 11, Tunney sponsor 83, Lawson filing 11, Tunney filing 17; 3 zoning TRUE) + 1 MK R2023-773 FA-present+5-Council (the '+1'); 88 PENDING MK excluded from enacted series. T13M bands 2006-08 130/512 and 2012-15 148/512 cited as context counts only. Pre-2010 HANSEN 1990-2002 EMPTY:PRE-ELMS-GAP and TUNNEY 2003-2010 EMPTY:PRE-2011-ELMS-TUNNEY, journal leg named, never interpolated.
- ACCEPTANCE: conservation (5,827 = 5,827 = 5,827, 6 cells populated, 0 silent/double matter); classifier reproduction exact with structured/title-only separate; anchor discipline (0 ENACTED FA-null, 0 PENDING FA-present, 0 introductionDate substitution); determinism byte-identical re-build (3 CSVs, 0 sha drift); zero network fetches. NON-GOALS upheld: no direction mining, no corridor join, no narrative memo, no causal zoning→demolition claim; R-B3 facts only. Close: attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md — DONE-Z4.

## Attribution wave — N4 parcel-geometry capture leg (2026-11-27) — DONE-N4
- Seat N4 — CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1; charge sha256 fb7c84d7010a2629a4e6a39dd5ace1788ee60f73440312dff856209ea593d39f (sha16 pin fb7c84d7010a2629 verified FIRST ACTION). All 6 frozen inputs + P1 parent + M2 dependency sha-verified at gate and re-measured at close (9/9 sha256sum -c OK). P1 reuse route resolved; ZERO network fetches (no fetch/search tool event; only host string is the inert datacatalog.cookcountyil.gov / 77tz-riq7 provenance citation).
- Lane/billing (verbatim from brief): opencode lane → OpenRouter (tencent/hy4-flash; the GOAT plan is out of credits — principal-directed lane switch 2026-11-27). Not cmd, not Nous, not Xiaomi. Session ses_de0a40b94ffexI1C4cSpLhex7D persisted; `usage.costUsd` $0.012201266 measured from opencode session DB `session.cost` at close-authoring time (tokens in 83,255 / out 14,158 / reasoning 16,590 / cache read 3,311,498). Cap 150; `T1 turns≈34/150 proj≈38` seat-observed (opencode lane has no cmd T1 counter — declared approximation). Write-first probe + close skeleton, marker last, batched checks.
- DELIVERABLE: `attribution/captures/parcel-geometry-v1/` — n4-source-probe.md (sha 3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26, written first, byte-stable), n4-parcels-ward44.geojson (5,230 features / 5,137 PIN10; sha 2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2), n4-taxpin-vs-physical.csv (5,137 rows; sha f4dc9147f288327bb0f08fc4ea42f8c327ae89a6fb6a6f03fd949b9d5f1c40ec), n4-tieback-collapse.csv (57 member rows; sha a110355a789ae027c9d3a65e1c36bc5d3d0f1ffdf5f7e4591df1c5a4815d0d5a), n4-physical-parcels-by-precinct.csv (21 rows; sha 188f80a19d2caf5511190d75f5c989d1b4d3791f0f2b3e1a5d87846881619393), chunk-log.csv (1 NON-FETCH row, 0 fetches; sha 40e9d3bc9efa84df6920b79cc5c96531ba25272a1e1f857a0f7125e48d3dc294), build/verify scripts, close. Nine N4-* rows appended to wave-manifest.csv.
- FINDINGS (facts only): rep-point-within-M4 topology rule yields 5,230 features / 5,137 PIN10 (centroid alt 5,229 and intersect alt 5,234/5,139 declared-forbidden, not substituted); area_m2 in EPSG:6454 only. Join census: axis 5,133 / geometry 5,137 / address 5,133; axis−geometry ∅; geometry−address = 4 aggregate 99xx pins (1420999001 with 24 polygons, 1421999001, 1428999001, 1429999001) named with reason; 17 malformed PIN14 flagged; 4,082 single-unit / 1,051 multi-unit PIN10 (max 654 units on 1428207004); 49 multi-part PIN10 / 142 polygons. SHARED-ROOM dedup = e13 tieback_key_pin shared by ≥2 axis PIN10, latest-year snapshot, 0 key conflicts: 28 multi-pin keys / 57 member PIN10 / reduction 29 → physical total 5,104; enumerated pin-by-pin; geometry-identity dedup forbidden (33 false-merge groups / 74 pins, misses 49 multi-part). Per-precinct on M2 base: physical sums 5,104, M2 tax sums 5,133, residual −29 = collapse; 26 straddler features / 17 PIN10 assigned by rep point; M1→M2 reassignment 98 features / 83 PIN10 on its own line (44008→44004 61/61, 44004→44008 37/22); t13 5,144 = M1 partition sum, cited not anchored.
- ACCEPTANCE: two full builds byte-identical (4 derived shas, 0 drift); independent verifier INDEPENDENT-PASS CLEAN (0 failures) over census/area/join/collapse/conservation; probe byte-stable; parents byte-unchanged; 0 fetches/0 foreign hosts; R-B3 facts only; no corridor re-cut, no footprint capture, no historical fabric. Close: attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md — DONE-N4.


## Attribution wave — B1 building-footprints capture + attribution (2026-11-27) — DONE-B1
- Seat B1 — CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1; charge sha256 8dd5149d1f0f0fb8a7fbc1b958cc470358e54ac0764f41d69969c1e1b1bfeb8a (sha16 pin 8dd5149d1f0f0fb8 verified FIRST ACTION). All 3 frozen inputs (M4 cccea265…, axis bd462753…, e13 84c6c79b…) sha-verified at gate and re-measured at close: 0 drift; N4 dependency GATED (parcel-geometry close + geojson + chunk-log + area_m2) verified byte-unchanged, 7/7 sha256sum -c OK. 
- Lane/billing (verbatim from brief): cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de093084bffeIG6IdG4yCHOuYw persisted; usage.costUsd 0.0130989085 measured (session.cost, opencode DB, close-authoring snapshot; co-measured tokens in 99,040 / out 16,673 / reasoning 19,392 / cache_read 3,043,584; DB model field tencent/hy4-flash recorded, brief lane line kept verbatim). Cap 120; T1 turns≈40/120 proj≈46 seat-observed approximation (opencode lane exposes no cmd T1 counter). Write-first probe + close skeleton, marker last, batched shells, index-first reads.
- DELIVERABLE: attribution/captures/building-footprints-v1/ — b1-source-probe.md (sha f4a1bf05…3f6628, written first, byte-stable), bulk/footprints-ward44-source.json (9,675 rows, sha c61a08e8…4028b878), b1-footprints-ward44.geojson (6,917 intersecting features, sha 26d77ebf…d90), b1-footprint-by-pin.csv (5,135 rows, sha 8ab05abe…e84), b1-density-by-corridor.csv (5 rows, sha 4760ea89…f575), chunk-log.csv (10 rows, sha b4ed1290…dc7b95), build/verify/fetch harnesses, close (sha 62168782…99befb1). 12 B1-* rows appended to wave-manifest.csv.
- SOURCE: single allowed host data.cityofchicago.org; dataset syp8-uezg "Building Footprints" (City of Chicago), license SEE_TERMS_OF_USE / attribution City of Chicago; ward-clipped within_box M4 bbox count(1)=9,675 pinned at probe; 5 probe fetches + 5 ordered bulk chunks, 0 retries, 0 foreign hosts, 0 full-county download. Vintage caveat: 2015 footprint layer vs 2021 N4 vs 2026 PIN universe (defect 1). No height column (absence declared); year_built/stories/no_stories as-published.
- FINDINGS (facts only): 9,675 bbox rows = 0 dup + 2,758 outside M4 + 6,917 intersecting; centroid→N4 join 6,911 joined / 3 unjoined / 56 ambiguous (declared smallest-area tie rule), 4 footprints on 2 non-axis aggregate pins (1421999001, 1428999001). Universe 2,925 RESIDENTIAL-E13 + 2,208 OUT-OF-UNIVERSE-NON-E13 + 2 NON-AXIS = 5,135; e13 2,795 FOOTPRINT-PRESENT + 130 FOOTPRINT-ABSENT = 2,925 (none neither). Assessor per-PIN latest-year card SUM: 206 multi-card / 200 differing (per-PIN rule); example PIN14 14201080110000 = 3,619+960=4,579 ft²; global-2026 alt 198/194 not used (premise note on example carried in close). ±20% tolerance: OUT-OF-TOL-LOW 2,561 / HIGH 39, WITHIN-LOW 143 / HIGH 36, NO-FOOTPRINT 130, ZERO-ASSESSOR 16, OUT-OF-UNIVERSE 2,210; deltas both ways enumerated, never absorbed. ft²=m²×10.7639 explicit. Ground coverage m²/m² per corridor: COMMERCIAL 0.510648, RESIDENTIAL 0.529990, OTHER 0.432123, UNCLASSIFIABLE 0.062366, WARD 0.472599; GFA/parcel not mixed.
- ACCEPTANCE: independent verifier (no build import) INDEPENDENT-PASS CLEAN — 0 failures over 28 checks; two full builds byte-identical (3 derived shas, 0 drift); probe byte-stable; chunk-log gate sha 253f52d8…6691cb11 (5 rows) is verbatim prefix of close sha b4ed1290…dc7b95 (10 rows, append-only, 0 recorded-row drift); parents 7/7 OK; R-B3 facts only. Close: attribution/captures/building-footprints-v1/close-B1-building-footprints.md — DONE-B1.
## Z1 — 2026-11-27 (current zoning polygons, ward 44)
- Seat Z1 — CHARGE-ATTR-Z1-ZONING-v1.md; charge sha256 9370b61ab5e91fa74f7bde517d425c88afe6d582769ddfe27af75407402a4ba0 (sha16 pin 9370b61ab5e91fa7 verified FIRST ACTION). All 3 frozen inputs sha-verified at gate and re-measured at close: 0 drift; parent check 4/4 OK + N4 geojson 2cbdd23d…6394c3a2 byte-unchanged.
- Lane/billing (verbatim): cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de074ed6bffebHzqRM7IqRYTNC persisted; usage.costUsd 0.016899076 measured (session.cost, opencode DB, close-authoring snapshot; co-measured tokens in 97,571 / out 27,121 / reasoning 28,718 / cache_read 3,759,141; DB model field tencent/hy4-flash recorded, brief lane line kept verbatim). Cap 120; T1 turns≈42/120 proj≈48 seat-observed approximation (opencode lane exposes no cmd T1 counter). Write-first probe + close skeleton, marker last; batched shells, index-first reads.
- DELIVERABLE: attribution/captures/zoning-v1/ — z1-source-probe.md (sha b9762c498d5d5f7b9661e38c812a2125068e8b7cdb2846f02414ec60332b1edc, written first, byte-stable), bulk/zoning-ward-bbox-source.geojson (408 rows, sha 92b9da2f1915b45e0061425a4d66fee763e9abcf7338ca800b78367492e21688), bulk/zoning-expanded-002.geojson (1,816 rows, sha 0cbdaeef2b0cd34f1dde767e6d4e7f4febe3b1cb34b3c3d8eeb6370db38e7d22), z1-zoning-ward44.geojson (331 intersecting features, sha 8c8c1c6d17e566f8a57c40093e249815dc03eeb85127692ddadef0a657f798f2), z1-district-census.csv (64 rows, sha d5d89f35998e29508df44234cf9d858a6404acde1815acae49b43268222eebe2), z1-pd-parcels.csv (174 rows, sha eb671112caf3502e28c4557fcac14258a958ad3c5b2aac8805dca00d5a4a6b79), z1-diagnostics.json (sha 4e0ac488b49ea67251c2adac303bdbbd8c98e3226f3c4ba1eaecf8857a518956), chunk-log.csv (36 rows, sha b5a5dc8d5234038a689457a1fcd1db7ec960108f3d8f0a1108ddbcca58ce7d89), build_z1.py (sha 061d67f4374d7af95f2c80537c0a0a78eb5c1909be12602c8e3dcdf054d67700), close (sha 7e018d046c956f0a7afe3a0c30c912c05a296f49d7ae24e44113bb6ef1854c41). 10 Z1-* rows appended to wave-manifest.csv.
- SOURCE: single allowed host data.cityofchicago.org; dataset dj47-wfun "Boundaries - Zoning Districts (current)"; license SEE_TERMS_OF_USE / attribution City of Chicago / provenance OFFICIAL; pinned ward-bbox count(1)=408 captured exactly at bulk. DATED AMENDMENT 2026-11-27: within_box on multipolygon layer has containment semantics (tiny in-ward boxes empty; 1,108/5,230 N4 parcels uncovered); re-queried ward-buffer box (+0.02°, count 1,817, 1,816 exported, 0 boundary touches), locally clipped by M4 intersects, EPSG:6454 metres; 331 in-ward polygons. 0 foreign hosts, 0 citywide rows captured, 9 probe rows (2 declared FAILED-AFTER-3), 25 diagnostic rows, 2 bulk rows.
- FINDINGS (facts only): 5,133 axis pins all have N4 parcel geometry; 5,128 assigned by >50% majority-area, 2 AMBIGUOUS-SLIVER, 3 UNZONED-NO-POLYGON (lakefront 1428210003, 1428209002, 1428208001), 7 overlap-affected; area-share and pin-share censuses each sum to 100.000000 with UNZONED-NO-POLYGON and 447.398988 m² overlap resolved by ascending objectid. 174 PD pins / 24 PD labels, 77 PARTIAL; corridor tags are N2 axis strings verbatim. Timeline (TIMELINE-BOUNDED-2010): current-snapshot edit_date 2021:107, 2022:3, 2023:110, 2024:20, 2025:40, 2026:51, 0 pre-2010; create_dat 2010–2026 (4 nulls); 1990–2009 named OPEN, never narrated as "no rezoning before 2010"; e7 citywide docket barred by principal order, not a source.
- ACCEPTANCE: all 4 charge falsifiers PASS; three full builds byte-identical (4 derived shas, 0 drift); probe byte-stable b9762c49…b1edc; chunk-log gate sha 9d728c41…39593d6 (9 rows) is a verbatim prefix of close sha b5a5dc8d…58ce7d89 (36 rows, 0 recorded-row drift); no duplicate polygon, no unassigned non-sliver pin; parent artifacts byte-unchanged; R-B3 facts only. Close: attribution/captures/zoning-v1/close-Z1-zoning.md — DONE-Z1.

## Attribution wave — T1 transit-geometry capture leg (2026-11-27) — DONE-T1
- Seat T1 — CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1; charge sha256 025c33ba81835b70da24903e907af0084e72f822f9264db846338eeaa7f0919f (sha16 pin 025c33ba81835b70 verified FIRST ACTION). All 3 frozen inputs (M4 cccea265…6029ff56, axis bd462753…8a79, P1 ad5624e6…f5e69c74) + 2 reuse artifacts (w44_transit_points 9232082a…437de0af3, T2-rail-stations f7786ee7…b106babe) sha-verified at gate and re-measured at close: 0 drift.
- Lane/billing (verbatim from brief): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de064c3a1ffes70p2gZwHzTYl5 persisted; `usage.costUsd` 0.013444021500000002 measured from opencode session DB `session.cost` at close-authoring time (tokens in 148,631 / out 14,595 / reasoning 16,532 / cache read 2,579,062; DB model field tencent/hy4-flash / provider openrouter recorded, brief lane line kept verbatim). Cap 80; flash tier. Write-first probe + close skeleton, marker last.
- DELIVERABLE: `attribution/captures/transit-v1/` — t1-source-probe.md (ef00f31d…6134d9, written first, byte-stable), t1-rail-lines.geojson (8 ward-intersecting features, 6 Brown-labeled, sha 5820bbf8…64bc1), t1-stations.geojson (22 stations within R, 14 Brown, sha d6a95196…f65cd), t1-pin-station-distance.csv (5,133 rows, sha 3b9caf6a…d30e71a), chunk-log.csv (9 fetch rows, sha f0a890cf…8eec0), bulk/stations-source.json (145, sha cdbeb743…c8e7) + bulk/lines-source.json (153, sha c1502a65…b89), build/verify/fetch harnesses, close (ad774d44…76b). Eleven T1-* rows appended to wave-manifest.csv.
- SOURCE: single allowed host data.cityofchicago.org; datasets 3tzw-cg4m (CTA 'L' Rail Stations, 145 points, August 2024 vintage) and xbyr-jnvx (CTA 'L' Rail Lines, 153 multiline features, July 2024 vintage); license "See Terms of Use" / attribution City of Chicago / Data Owner Chicago Transit Authority / provenance OFFICIAL. Join fields station_id+longname and source `lines`/`legend` verified on 5-row samples. 1 discovery + 6 probe + 2 bulk fetches, 0 retries, 0 foreign hosts, 0 geocoder. Shapefile consumed as Socrata GeoJSON resource of the same pinned dataset ids (declared interpretation).
- FINDINGS (facts only): EPSG:6454 metres; PIN point = largest-part P1 representative interior point; pipeline reproduces T2 reference distances exactly (Diversey 7 m, Sheridan 132 m, Fullerton 828 m, Wilson 1,148 m, Lawrence 1,656 m, in-ward four 0 m) while CTA-source points differ by ≤30 m and are reported separately. Radius R=3,000 m from any P1 parcel (not bbox) yields 22 stations; in-ward four confirmed (Addison-North Main=Red, Belmont-North Main=Red/Brown/Purple, Southport=Brown, Wellington=Brown/Purple-Express), Diversey surfaced. Coverage: Paulina (1310, Brown) and Brown-Line Addison ('Addison-Ravenswood' 1440, Brown) PRESENT in CTA source, absent from OSM/S7c — both in the 14-station Brown roster, never silently omitted; probe outside-roster expectations Sheridan/Wilson refined by source to Red and Red/Purple. Band census LE400 2,570 / 400-800 2,035 / 800-1600 526 / GT1600 2 = 5,133, one band per pin, GT1600 pins 1428209002 and 1428210003 named. 10 ADDR-UNKNOWN pins flagged with geometry, 0 dropped; distance range 4.115–1,791.715 m. 8 rail segments intersect M4, 6 Brown-labeled. No bus/ridership/narrative.
- ACCEPTANCE: all 4 charge falsifiers PASS; two full builds byte-identical (3 derived shas, 0 drift); independent verifier INDEPENDENT-PASS CLEAN (0 failures over 24 checks); probe byte-stable; chunk-log gate sha is the unchanged close sha (0 row/byte drift); parents byte-unchanged; R-B3 facts only. Close: attribution/captures/transit-v1/close-T1-transit.md — DONE-T1.
- Seat D1 — CHARGE-ATTR-D1-DISTRICT-BOUNDARIES-v1.md; charge sha256 c42ae332c06b32706b266b04756c1713bbc42093c12a9f8e386d1556f4c345ec (sha16 pin c42ae332c06b3270 verified FIRST ACTION, before any read). Frozen inputs: M4 cccea265…6029ff56 MATCH, axis bd462753…54049c588a79 MATCH, TIF pins path discrepancy recorded (charge names tif-pdfs/tif-pdfs-pins.csv; on-disk attribution/captures/tif-pdfs-pins.csv header-only 50B sha 0b0374e2…0018 pinned at first read; no pre-pinned sha so no STOP). Parent check 5/5 OK + N4 geojson 2cbdd23d…6394c3a2 byte-unchanged.
- Lane/billing (verbatim): cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de064c30affeCl7ndVYyfJH860 persisted; usage.costUsd 0.0102029915 measured (session.cost, opencode DB, close-authoring snapshot; tokens in 110,076 / out 16,397 / reasoning 13,698 / cache_read 1,414,656 / cache_write 0; DB model field tencent/hy4-flash, brief lane line verbatim). Cap 80; T1 turns≈34/80 proj≈42 seat-observed approximation (opencode lane exposes no cmd T1 counter). Write-first probe + close skeleton, marker last; batched shells, index-first reads.
- DELIVERABLE: attribution/captures/district-boundaries-v1/ — d1-source-probe.md (sha 511aaafc0a44a5e55c2b2591b892fd08feddf3d64e2f0d77ce356ea4c0059e8e, written first, byte-stable), bulk/ssa-ward-bbox-source.geojson (5 rows, sha 252492b254e36b94d19c1cbb1c9c6ca47125534d61d528de98ede158de712dff), bulk/tif-ward-bbox-source.geojson (1 row, sha d9cec5d39d513e62b0df6c2297a2d8fa04e4c732f1b0c9c8c4d7df5bcf4789b3), d1-ssa-ward44.geojson (5 features, sha e74304fb21d590336a4248f2e75d19dae96a302c5acb30781a53fc6d1ee4c0c8), d1-tif-ward44.geojson (1 feature, sha 12e0f1712248fcf7980c74ce24f8b2133bcebfbc2257ca041cc02f81c90ce5cb), d1-district-parcels.csv (5,133 rows, sha 6fe4f1c2aa3c67af2ed22c1a6f8b52ea5dd4028e154de67c1e975bffdda9ef11), d1-district-census.csv (7 rows, sha 5aaf8bdd232bd258908c4199824766a487478196a9f1b6ec722fbd911b488310), d1-tif-crosscheck.csv (4,290 rows, sha a75515dade202c611e2170f1bf4791f013721bfeab92faa294b24371b4ccb156), d1-diagnostics.json (sha 66764cb9298eb37f26475a995ba5d5ca1f0124872151cfb45e63c563f59312d7), chunk-log.csv (18 rows, sha c28d0c756409e3e67ecddae81f2f5c711c12ba3fee20b45612db626949294f55), build_d1.py (sha cc5c7f630d764761b187ef79bb2eeaa7fef0258e434a66b43c332c8bd994ef86), verify_d1.py (sha 78f2461c8ab027df614a9984d42cdafe67dc996686faa1350877e1815f6eadfa), close (sha 467ef1fa437afafb21a834db8229e19578e8d0fc677135b1ec6452b6d440b388). 13 D1-* rows appended to wave-manifest.csv.
- SOURCE: single allowed host data.cityofchicago.org; datasets cmr6-dn8c "Boundaries - Special Service Areas" (dataUpdatedAt 2025-12-08T19:38:21+0000) and eejr-xtfb "Boundaries - Tax Increment Financing Districts" (dataUpdatedAt 2026-09-29T17:35:43+0000); license SEE_TERMS_OF_USE / See Terms of Use / attribution City of Chicago / provenance official. Predicate intersects(the_geom, M4-bbox WKT) pinned after within_box containment diagnosis (SSA 1 vs 5, TIF 0 vs 1); local clip intersects M4; EPSG:6454 metres. 16 probe + 2 bulk fetches, all HTTP 200 on pinned host, 0 foreign hosts, 0 citywide rows, bounded retry 3. Chunk-log gate sha 54dcace6ccfca6b8e041b7c67a7e352485fd932edb759a76f22886ff92e0c35f (16 rows) = exact sha of first 17 lines of final 19-line file, 0 recorded-row drift.
- FINDINGS (facts only): 5 SSA districts intersect ward 44 (SSA# 8, SSA#23, SSA#18, SSA#17-2025, SSA#27), 1 TIF (T-180 "Red and Purple Modernization Phase One Project"; ref T-180, approval_d 2016-11-30, expiration 2052-12-31); ward area 4,413,640.988527 m², SSA inward area sum 1,053,720.593021 m², TIF 2,832,378.790385 m². 5,133/5,133 axis pins have N4 geometry. Majority-area rule (>50% of parcel area in EPSG:6454): SSA 1,200 majority / 352 AMBIGUOUS-SLIVER / 3,581 no-district, 44 multi-district pins; TIF 4,255 majority / 35 sliver / 843 no-district. SSA#23 has 23 member pins but 0 majority — reported. SSA levy rate/year NOT-PUBLISHED-IN-LAYER, no levy computed. TIF bidirectional cross-check: PDF pin set EMPTY (0 rows; tif-pdfs-close.md: 0 PDF targets, 0 downloads, 0 PIN rows), polygon-derived 4,290 pins; MATCHED 0, PDF_ONLY 0, POLYGON_ONLY 4,290 enumerated — delta reported, never absorbed; PDF-pin capture a named OPEN. Corridor tags are N2 axis strings verbatim.
- ACCEPTANCE: all 5 charge falsifiers PASS; two full builds byte-identical (6 derived artifact shas, 0 drift); independent verify_d1.py 25/25 PASS, 0 count gaps; probe byte-stable 511aaafc…0059e8e; no duplicate district, no unassigned non-sliver pin; parent artifacts byte-unchanged; R-B3 facts only. Close: attribution/captures/district-boundaries-v1/close-D1-districts.md — DONE-D1.

## VP1 — 2026-11-28 (per-parcel value panel capture, ward 44 axis)
- Seat VP1 — CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md; charge sha256 bbc3e95138dc27fa72c364fcc5ff7df536ebc924d94c0771676317c6fb96c194 (sha16 pin bbc3e95138dc27fa verified FIRST ACTION). 5 frozen inputs + T13R PINS charge ce477628…3d040a74 sha-verified at gate and re-measured at close: 0 drift; e6-details 318; parents 7/7 + container byte-unchanged.
- Lane/billing (verbatim): cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de00cf216ffeoadGi0vFt8OClk persisted; usage.costUsd 0.016710358 measured (session.cost, opencode DB, close-authoring snapshot; tokens in 112,379 / out 26,124 / reasoning 27,147 / cache_read 3,528,345 / cache_write 0; DB model field tencent/hy4-flash / provider openrouter, brief lane line verbatim). Cap 150; flash tier. Write-first probe + close skeleton, marker last.
- DELIVERABLE: attribution/captures/value-panel-v1/ — vp1-source-probe.md (9945550c…3ca779d, written first, byte-stable), vp1-assessed-panel.csv (457,565 rows, sha 2f22e869…cc89c687), vp1-market-panel.csv (1,553 rows, sha 18f69b61…fe38b69), vp1-sales-panel.csv (841 rows, sha 5c48008c…4575446bac), vp1-crosscheck.csv (32 rows, sha d33e4ab9…5a685842), vp1-gap-census.csv (31 rows, sha a35c306f…52286c6e), chunk-log.csv (175 fetch rows, sha 875267a6…4960def5d3), build/verify/fetch harnesses, close (sha 0e2df700…62c504644). 10 VP1-* rows appended to wave-manifest.csv.
- SOURCE: only datacatalog.cookcountyil.gov + crs.cookcountyclerkil.gov. Certified leg RESOLVED: uzyt-m557 "Assessor - Assessed Values" (per-PIN certified_bldg/land/tot/hie, 1999–2026, pin14→pin10) — NOT e22 block-group, NOT market. Foreign-host certified candidate yeqp-u7bx on data.wcad.org (TX) NOT fetched, declared gate-FAIL. Market source csik-bsws: source-level 2021–2025 but axis-pin-level 2021/2024 only (2022/2023/2025 = 41,296 countywide rows, 0 in all 11 axis chunks); 11-chunk axis refresh = 1,553 rows identical to on-disk E14 (src−disk 0, disk−src 0) — reachable window 2021/2024, never widened. CRS route sample verified (pin14 6 hits); sales from frozen wave-1 (reuse-first). 75 CAPTURED + 100 FAILED rows (bounded 3 retries), 0 foreign hosts, 50,000-row/5 MB size gate enforced, 0 countywide bulk, 43,342,013 bytes.
- FINDINGS (facts only): certified 457,565 rows / 5,133 axis pins / 18,332 pin14 / 135,194 pin10-year / 0 dup row_id / 0 blank certified_tot; grain (pin10,year,pin14,row_id), published rows carried verbatim with township-year basis, no aggregation. Market 744 pins / 1,437 pin10-year / 84 blank fmv kept blank; 61 duplicate (keypin,year) split-class rows carried with row_ordinal; E14 snapshots not a series. Sales 841 rows (all axis), 705 consideration-bearing / 136 blank kept blank, doc types WARRANTY 366 / QUIT CLAIM 148 / TRUSTEES 139 / DEED IN TRUST 93 / SPECIAL WARRANTY 43 / TRUST DEED 27 (+ 25 other published types), no arms-length flag. Cross-check raw 841/841 match, 683 distinct full rows / 158 dups, 570 distinct full rows among 705 bearing vs 540 distinct (pin10,doc,consideration) keys — BOTH reported, 135/165 deltas declared, never absorbed; charge's "570 distinct keys" discrepancy declared. Value-surface union 3,589 / 1,544 E13E14-no-value-row pins (corridor 646/632/247/19; 21-precinct census) — certified covers all 5,133, reported separately, never market-substituted.
- ACCEPTANCE: all 6 charge falsifiers PASS; two full builds byte-identical (5 derived CSV shas, 0 drift); independent verify_vp1.py INDEPENDENT-PASS, 0 failures; probe byte-stable; reason-coded conservation; no blank coerced to 0; chunk-log append-only after write; parents unchanged; R-B3 facts only (no names emitted, no inference). Close: attribution/captures/value-panel-v1/close-VP1-value-panel.md — DONE-VP1.

## Attribution wave — R1 rent readout (2026-11-27) — CHARGE-ATTR-R1-RENT-READOUT-v1 SEAT R1 — DONE-R1
- Charge sha256 d23a8c148c8fcddad515748d3ba98d3e5ff05fde3b6769ce269cf41bd3dd9348 (sha16 pin d23a8c148c8fcdda verified FIRST ACTION). 8 frozen inputs sha256-verified at gate AND re-measured at close (9/9 incl chunk-log, 0 drift); 23 gated ACS files + precinct_rollup verified against the e22 build script pins. Parent artifacts byte-unchanged.
- Lane/billing (verbatim): this seat runs on the opencode lane via OpenRouter, model openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi. Session persisted; costUsd lane-metered (opencode DB); no cost figure asserted by seat. Cap 70; flash tier. Write-first build then close/marker last.
- DELIVERABLE: attribution/analysis/r1-rent/ — r1-pin-block-crosswalk.csv (5,133 rows; sha 4da090b2cbfa047f7b768d09024710cf1b4a3c3f662c0630267c85b7e0188671), r1-commercial-rent-by-corridor.csv (10 rows; sha d42accba95a28046acbb385b1a15f7d4ea66d8ab03ec55aed2e2482f4feea553), r1-residential-rent-by-corridor.csv (196 rows; sha ada0ff7544826c26fb39c014e47452b3c658341d671e74a24e620729a1a55454), r1-summary.md (97 lines; sha aa725cac3520de6e0d3abb45cc02f814cfde0c06bd986a38ee7a4f34b57af1aa), build_r1_rent.py (sha 49b06b90159007aa574ccc4027ff2dace1b3db62e5d1e1823ee0b0cf998e1a72), verify_r1_rent.py (sha 19902616e3575eb919faa785508d56dc9aa370480605c0edb845b106bc656a2a), close (sha dedef7438b3b1cb0a02ed4584d244d3acd098eb226bb5365b82c9237ddfcbc1f). Seven R1-* rows appended to wave-manifest.csv.
- METHOD: crosswalk = e22 `assign_block_groups` (build_renttax_ecological.py l.188-209) reproduced VERBATIM under ~/miniconda/bin/python (shapely 2.2.0 / numpy 2.5.1): cluster lon/lat from pip_audit.csv → STRtree + contains over 38,784 M5 polygons, ties ascending geoid, block_full[:12], outside-23-ACS dropped, carried to all pins in cluster via pin10_cluster_map.csv; CLUSTER-level, not parcel-centroid. pin10 = digits(keypin)[:10]. Corridor = axis class; leg-A cell stats ROW-grain; per-(pin10,year) representative = first nonblank by (keypin, file order), declared before pairing.
- FINDINGS (facts only): crosswalk 2,856 ASSIGNED + 2,277 UNASSIGNED = 5,133 (no-coords 428, no-polygon 796, outside-ACS 1,053 pins; cluster counts 140/618/664 match e22-close). Per-geoid ward-44 n_parcels delta = 0 vs e22 panel; assigned 2,856 vs ward slice 2,849 (7 citywide, declared). Leg A 1,553/1,553 rows conserved, 0 unresolvable; paired adj_rent_sf 249 / fmv 649 pin10s; adj_rent_sf is assessor valuation rent (NOT observed), two snapshots NOT a series. Leg B 196 rows across 4 labeled slices (primary WARD44_ONLY/INCLUDING_APPROX 51; sensitivity EXCLUDING_APPROX 46 / WARD44 97; citywide baseline 52/47), bidirectional panel reconciliation 0 mismatches; corridor readout = parcel-weighted mean of ACS BG medians (NOT a corridor median), dominant class declared per row, 1 blank-rent BG excluded/counted.
- ACCEPTANCE: all charge falsifiers PASS — two full builds byte-identical (4 output shas, 0 drift); independent verify_r1_rent.py INDEPENDENT-PASS 19/19; zero network fetches; chunk-log sha unchanged gate→close; R-B3 facts only (owner/taxpayer never quoted); OPEN named (tenant rents, lease series, pre-2021 rents absent; no tax amount in any input; ecological association only). Close: attribution/analysis/r1-rent/close-R1-rent.md — DONE-R1.

## Attribution wave — V1 commercial value + tax basis (2026-11-27) — CHARGE-ATTR-V1-COMMVAL-TAX-BASIS-v1 SEAT V1 — DONE-V1
- Charge sha256 44f5cd816e611edad8e575a6d263f5735265cdf6a9885d77c27f68ade2405acf (sha16 pin 44f5cd816e611eda verified FIRST ACTION). 6 frozen inputs sha256-verified at gate AND re-measured at close (6/6 MATCH, 0 drift); frozen input 7 (R1 crosswalk) present, sha 4da090b2cbfa047f7b768d09024710cf1b4a3c3f662c0630267c85b7e0188671 equal to R1 gate pin, 12-digit block-GROUP grain, R1 gated (DONE-R1) — DEPENDENCY GUARD satisfied; chunk-log sha 69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49 equal gate and close (0 change). Parents byte-unchanged.
- Lane/billing (verbatim): this seat runs on the opencode lane via OpenRouter, model openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi. Session persisted; costUsd lane-metered (opencode DB); no cost figure asserted by seat. Cap 60; flash tier. Write-first skeleton first; completion marker last, in close only.
- DELIVERABLE: attribution/analysis/v1-commval-tax/ — v1-write-first.md (23 lines; sha 80180c9d13e587c7483afd179ab27662a6deff9dfe3646688d1f6c2c48426272), v1-commval-by-corridor.csv (10 rows; sha d10f45cb90ed497eac136b794c8f99e60a6c03e24497104e0066a872f6d7799a), v1-tax-basis-by-corridor.csv (196 rows; sha 52b6d61d5e603a8c7e26c551440daa4ecb90c69ba083e0787ee03a39c9c55d78), v1-tax-gap-statement.md (40 lines; sha 5b0468749059a8c6a6cd06538a2561bcbdb2b9c6929eeda0d6835c895828eb80), build_v1_commval_tax.py (477 lines; sha 78c6e85e0e9a44f76e9912503b92399448e8f08cc9ffbc8f433ba78b10b2dc4c), verify_v1_commval_tax.py (253 lines; sha 4226f17412bea0417ad024b9931f58a315418c25cb5f97c2e8ff149f1eba62e0), close (sha 7b461fd0e1a78a21ed9f8683d8f3f21695bc99d1263c55cbd79dbca5d4e54d07). Seven V1-* rows appended to wave-manifest.csv.
- METHOD: leg A = e14 × corridor (keypin→pin10=digits(keypin)[:10]→n2 axis class) × year; row-grain cell stats; per-(pin10,year) representative = first nonblank by (keypin, file order) declared BEFORE pairing; paired iff both 2021 and 2024 numeric, xor with unpaired; taxpayer counted never quoted. Leg B = e22 12-digit block-GROUP panel × R1 crosswalk corridor composition; APPROX-PRODUCT = mean_certified_value × mean_effective_rate, product of two published panel means, labeled appeal-reduction proxy in every row.
- FINDINGS (facts only): leg A 1,553/1,553 rows conserved, 0 unresolvable; 693 both-year pin10, 649 paired fmv (xor: 649 paired + 93 single-year fmv = 742 fmv pins, 0 overlap); paired fmv mean delta $1,092,145.23 / median $351,540.63 / mean pct 22.2672160952% (zero-2021 excluded), as-recorded, two snapshots NOT a trend. Leg B 196 rows across four labeled slices (primary WARD44_ONLY/INCLUDING_APPROX 51; sensitivity EXCLUDING_APPROX 46 / WARD44 97; citywide baseline 52/47), bidirectional panel reconciliation 0 mismatches, 0 blank APPROX-PRODUCT (4 rows carry nonzero n_effective_rate_blank declared). Crosswalk 2,856+2,277=5,133, all assigned geoids 12-digit. e22 mean_effective_rate = reduction_dollars/certified_value_sum (e22-close.md l.102) — appeal-reduction fraction, NOT a tax rate; NO tax amount/levy rate in any frozen input; no tax-bill or tax-paid series; reassessment-cycle visibility limits stated.
- ACCEPTANCE: all charge falsifiers PASS — two full builds byte-identical (3 data-output shas, 0 drift); independent verify_v1_commval_tax.py INDEPENDENT-PASS 21/21, 0 failures; zero network fetches, no host string in any V1 output; chunk-log sha unchanged gate→close; APPROX-PRODUCT label on every leg B row, never restated as bill/rate/burden; R-B3 facts only (taxpayer counted never quoted); parents byte-unchanged. Close: attribution/analysis/v1-commval-tax/close-V1-commval-tax.md — DONE-V1.

## Attribution wave — V2 vacant-land inventory (2026-11-28) — CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1 SEAT V2 — DONE-V2
- Charge sha256 ab8037a87086f966ce32e5993b29eae5142e141d287eca60752d5c14cb3180cb (sha16 pin ab8037a87086f966 verified FIRST ACTION). 8 frozen inputs sha256-verified at gate AND re-measured at close (8/8 MATCH, 0 drift); N4 + B1 dependency guards gated before seat; chunk-log 69857ced…99a49 equal gate and close (0 change). Parents byte-unchanged.
- Lane/billing (verbatim): this seat runs on the opencode lane via OpenRouter, model openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi local CLI. Session ses_ddf386ee2ffe5H0QahlGS50lRs persisted; usage.costUsd 0.010048574000000003 measured (session.cost, opencode DB, close-authoring snapshot; tokens in 82,329 / out 15,576 / reasoning 16,583 / cache_read 1,765,813 / cache_write 0; DB model field tencent/hy4-flash / provider openrouter, brief lane line verbatim). Metering T1 turns=17/60 gate, 35/60 close, proj ~41, under cap 60; flash tier. Write-first rule declaration first, marker last.
- DELIVERABLE: attribution/analysis/v2-vacant-land/ — v2-rule-declaration.md (134 lines; sha 4d4b0bdb…ef97d; written first, byte-stable), v2-class-census.csv (21 rows; sha 2cbe63f1…43ce), v2-vacant-parcels.csv (5,133 rows; sha d475946d…afa3), v2-parking-parcels.csv (5,133 rows; sha 26d50ec8…5e1c), v2-summary.md (114 lines; sha 6edb7602…4d94), build_v2_vacant_land.py (302 lines; sha 83586036…6f534), verify_v2_vacant_land.py (149 lines; sha c737ad9d…0a683), close (sha 0b754a16…69bf3). Eight V2-* rows appended to wave-manifest.csv.
- METHOD: universe = 5,133 axis PIN10 (0 unmatched); footprint_ratio = B1 footprint_area_m2_sum / N4 sum area_m2 per pin10 (49 multi-part summed), EPSG:6454 ground coverage, threshold pre-registered 0.05 in write-first rule declaration. VACANT anchor EMPTY (no PA5-S5-A2 source; e13 21 classes all 202–297 residential, no 1xx). PARKING anchor EMPTY (no parking-indicative class; e14 rung RETIRED, not frozen, measured parking 0/1,553 + parkingsf 5/1,553). e13 class-year latest rule; precinct = max-area N4 feature, 2 straddlers declared. Cross-tab over frozen inputs 5–6 only.
- FINDINGS (facts only): statuses BUILT 4,468 / VACANT 0 / PARKING-SUSPECT 0 / UNRESOLVED 665 = 5,133; UNRESOLVED reason NO-FOOTPRINT;NO-VACANT-CLASS-SOURCE;FOOTPRINT-ABSENCE-PROXY = 665 (proxy cohort, never VACANT). Footprint present 4,468 / absent 665; 676 pins ratio < 0.05 (counted, ratio-only, never labeled). Class census 21 classes, 83,588 e13 rows, no vacant-compatible/parking-indicative membership. Wrecking-placement pin10 122 (all axis); teardown-lot cohort (wreck ∩ VACANT) = 0; band years 1999–2026 (28 rows). No causal/use/market language.
- ACCEPTANCE: all 4 charge falsifiers PASS — every axis PIN once (no silent PIN), vacancy class-anchored (0 VACANT, 0 footprint-absent non-vacant-class labeled VACANT), determinism byte-identical across 3 full builds (4 output shas, 0 drift), zero network fetches + chunk-log unchanged gate→close; independent verify_v2_vacant_land.py INDEPENDENT-PASS 41/41, 0 failures; write-first byte-stable no-marker; e14 retired; R-B3 facts only; OPEN named (no vacant/parking class source, no land-use layer, e19 per-PIN onsets absent). Close: attribution/analysis/v2-vacant-land/close-V2-vacant-land.md — DONE-V2.
