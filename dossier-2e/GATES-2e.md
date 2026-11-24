# Stage 2e gate record — slice charges (orchestrator-gated 2026-11-24)

## CHARGE-2E-SLICES-CENSUS-v1 — GATED PASS
- Seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo, session persisted, exit 0.
- Session ledger: 3db925de-bcf9-4db2-8dcf-32eec709da64.jsonl — measured cost $0.0189.
- Deliverables: w44_context_census.csv (460 rows, 23 distinct GEOIDs, 4 labeled
  vintages), 5 manifest rows all sha-reproduced by the orchestrator, 1 declared-gap
  row (B25064 2020-2024 annotation -666666666 for one tract — EMPTY + reason, not
  substituted), key fixed-string grep 0 hits (seat scan + orchestrator re-run agree),
  boundary clean (no writes outside slices/census/).
- Sanity: tract 17031060400 pop 3,370 (2010); renter-occ 883->874 (2010->2020);
  median rent 1,360->1,991 (2014->2024).

## CHARGE-2E-SLICES-DONOR-v1 — GATED PASS
- Seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo, session persisted, exit 0.
- Session ledger: 8c646ace-7528-4827-a7ef-d3e027813033.jsonl — measured cost $0.0353.
  (Correction: an earlier interim note mislabeled this ledger as the census seat's;
  the mtime close times settle attribution — donor 09:10, census 08:55.)
- Deliverables (all sha256 reproduced by the orchestrator from source_manifest.csv):
  SLICE-A parcel sales: 35,985 rows, 3,816 distinct pin10 (universe 5,137),
    0 rows outside universe, 11 chunks, chunk-union exact, year span 1999-2026.
  SLICE-B parcel addresses: 457,565 rows, 5,133 distinct pin10 (4 PINs have no
    address rows), 0 outside universe, 11 chunks.
  SLICE-C PTAX-203: 19,765 rows, 3,102 distinct pin10, 0 outside universe.
  SLICE-C-ADDL-PINS (ay2h-5hx3): 5,213 rows, 441 distinct pin10; duplicate
    declaration_id values declared (multiple PINs per declaration — expected shape).
  SLICE-C-ADDL-BUYERS (dwt7-rycp): EMPTY per manifest — resource schema is
    declaration_id + buyer_name only (orchestrator re-verified the schema live),
    no PIN field; named blocker recorded.
- PIN universe: 5,137 distinct (5,230 rows / 93 dup rows / 49 dup PINs) — matches
  the corrected baseline; chunk partition covers the universe exactly once.
- A6 boundary: no context-layer captures; slices/context/ untouched.

## ORCHESTRATOR NOTE (for the dossier charge's G3)
- dwt7-rycp is joinable to the main PTAX capture via declaration_id (both sides
  carry it) — the additional buyer names are recoverable at join time without new
  retrieval. NOT a gap-backfill: the key exists in both captured files. Routed to
  the main charge's G3 as a permitted join key, exact-match on declaration_id.
- The 4 PINs absent from SLICE-B (5,137 - 5,133) are addresses the source lacks;
  carried into the dossier as absence facts if they matter.

## CHARGE-2E-SLICES-CONTEXT-v1 — GATED PASS
- Seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo, session persisted, exit 0.
- Session ledger: measured cost $0.0520.
- Deliverables, all sha reproduced by the orchestrator:
  SLICE-E demolitions: 2,010 rows (PERMIT - WRECKING/DEMOLITION only), lat/lon
    strictly in bbox, streets spot-checked (Greenview/Southport/Kenmore/Clark),
    years 2006-2026; pin_list blank on 2,001/2,010 rows = source property,
    captured verbatim per charge.
  SLICE-G crashes: 46,739 rows in bbox; blank-geometry rows in capture = 0
    (bbox filter excludes nulls); dataset-wide null count recorded (8,769 of
    1,116,142) per D5.
  SLICE-I TIF: boundaries 5 rows (map view jkpc-3pjb resolved to backing
    dataset eejr-xtfb — recorded as PRE-LOCK-PROBE deviation) + projects 18
    rows (v3a3-hhqn -> mex4-ppfc backing).
  SLICE-J tax-sale buyers: 209 rows, 194 pins, 139 pin10, 0 outside universe;
    buyer_name present; Lake View township confirmed.
  SLICE-F evictions: EMPTY (pre-measured declared gap, honored).
  SLICE-H aldermanic menu: EMPTY after <=3 bounded attempts, trail in
    slice-h-aldermanic-menu-attempts.txt.
- Separation gate A3: all manifest rows scope=CONTEXT; no donor datasets named.
- Spot-check verdict: SLICE-E and SLICE-J verified genuine and ward-scoped.

## CHARGE-2E-SLICES-HISTORICAL-v1 — GATED PASS (CAPTURED)
- Seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo, session persisted, exit 0.
- Size gate measured first: county-wide 511,173 rows; pin field 18-char dashed;
  composed replace/substring form accepted (387 rows on first-500 probe).
- Capture: 6,980 rows (2013-Mar 2015 recorder set), 2,009 distinct pin10
  (5,351 distinct full 18-char pins), 0 rows outside the 5,137 universe;
  11 chunks covering the universe exactly once; sha reproduced by orchestrator.
- Declared ambiguities: multi-line location field vs wc -l counts; one 400 on
  an aggregate-count ordering; 827 structural duplicate document_number rows
  (same document recorded against multiple PINs — expected shape, census-counted).
- Scope: writes confined to slices/historical/.
5feb92118ffd49c000ff2d78c7a30af4dcf0065577688d48d2c5cf12c2f64dbe  dossier-2e/slices/REFERENCE-MANIFEST-2e.csv

## REFERENCE MATERIAL FROZEN (2026-11-24, orchestrator)
- dossier-2e/slices/REFERENCE-MANIFEST-2e.csv: 11 objects (sha256 per file,
  reproduced by the orchestrator at freeze time), roles DONOR (4),
  HISTORICAL (1), CONTEXT (6 incl. census leg).
- Donor dossier charge v2 G3 repointed to the frozen manifest; historical
  file row-count duality documented (6,980 logical / 16,549 physical lines,
  multi-line location field — seat-declared ambiguity).
- SLICE-C-ADDL-BUYERS note: recoverable at join time via declaration_id
  (present in both SLICE-C and the ay2h-5hx3 capture); no new retrieval.

## CHARGE-2E-WORKSPACE-CURATORSHIP-v3 — DOCENT SEAT GATED PASS (G5)
- Seat: docent profile (~/.hermes/profiles/docent/), model ~z-ai/glm-flash-latest
  on Nous (principal ruling), hermes -p one-shot, exit 0.
- Deliverable: deliverables/docent-legibility-review.md (26.6KB) — first-contact
  tests across 9 artifact classes; wayfinding map with 23-object walk log;
  14-question ledger each pinned to a named object; 4 label proposals with exact
  facts-only text; prioritized fix list; AMBIGUITIES section present.
- Facts-only grep: 0 hits. INTERPRETATION paragraphs: 0 (none needed).
- Boundary: writes confined to the deliverable (+ seat log); A0 baseline recorded.
- Cost: EMPTY — no usage metering located in the docent profile's logs; blocker
  recorded (profile-seat cost metering), never estimated.
- Notable findings routed to the principal's ratification: Q10 — verified/ holds
  stages 1,2,4,5 only; stages 7/8b gate-passed copies are NOT in verified/
  (wayfinding break, label L4); Q6 — interactive HTML render-verification still
  an open gap carried on the object itself.

## CHARGE-2E-WORKSPACE-CURATORSHIP-v3 — CLOSED (all goals DONE)
- Curator seat: G1-G4 + G6 DONE; A0 baseline discipline held through a mid-run
  HEAD drift (reported, not reconciled); facts-only grep 0 hits both files.
- Docent seat: G5 DONE (gated PASS, see prior entry).
- G6 consolidation: PENDING-DOCENT replaced with docent per-goal status;
  measured difference recorded (docent produced 5 label proposals L1-L5 + a
  6th wayfinding item; the consolidation brief said 4 — recorded, not tuned);
  consolidated ambiguities filled; facts-only grep re-run: 0 hits.
- Principal ratifications owed (proposals, not applied): verified/ promotion
  gap for stages 7/8b (L4); interactive HTML render verification (L3); the
  docent's prioritized legibility fix list; the curator's exhibition proposals
  and conservation treatments.

## DISPATCH-2E-DONOR-DOSSIER — PHASE A (CENSUS & ROSTER) GATED PASS
- Seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo, persisted, exit 0. Cost $0.1676.
- Census: 1,032 itemized donor rows (incl. 14 labeled ISBE-A1-Q4-2026; strict
  D-2-only reading filters to 933 rows / $802,166.67 — both reconcile to
  per-period filing totals, $0.00 difference). Committee created 2022-08-26;
  "since 2019" begins at first reporting period (declared).
- Roster: 95 entities, 0 uncovered flagged donors; Peak = CONFIRMED
  ("Peak Properties", $500); JBJ Properties = ABSENT-DECLARED (no exact string
  in 5 sources; 8 variants tried; BJB Properties Inc. and JAB Real Estate
  recorded as distinct exact strings — transposition ambiguity declared).
- Declared gap: Illinois SOS registry unreachable (403/stream resets; trail in
  work/sos-attempts.md) — roster evidence is ISBE filing lines (permitted basis).
- Handoff shas reproduced by orchestrator, 0 mismatches. Facts-only grep 0 hits.
- Seat B launched on this gate.

## PRINCIPAL RULING 2026-11-24 — "JBJ Properties" = BJB Properties, Inc.
- The entity the principal intended by "JBJ" is the filings' exact string
  "BJB Properties, Inc." (transposition). Charge v2 amended (Peak/BJB named;
  literal-string JBJ ABSENT-DECLARED trail preserved as measured). BJB is
  already a roster entity with an exact donor string — Seat B's running join
  covers it; no re-dispatch needed.

## DISPATCH-2E-DONOR-DOSSIER — PHASE B (CROSS-MATCH) GATED PASS (with GAP-1)
- Seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo, persisted, exit 0.
- 137 exact-match hits, 5 entities: DLG Management 79, Peak Properties 41,
  GB Property Management 12, Jennifer Koehler 3, John Borovicka 2.
  BJB Properties: 0 in-ward hits in frozen captures. Join code printed verbatim
  in close-b.md; both joins re-ran byte-identically (seat self-check, spot-check
  pending at C gate). Tier-2: 45 near-miss rows quarantined.
- G3c CRS tier: 93/93 entity queries HTTP 200, no blocks; raw HTML preserved +
  sha-pinned; index counts used as verification only, never as hits.
- GAP-1 (dwt7-rycp recovery): seat correctly declared NOT PERFORMABLE on frozen
  material — the orchestrator's A-2 amendment asserted "present in both captured
  files" falsely (dwt7-rycp was never captured; slice-c-ptax203 omitted
  declaration_id in its field selection). Authoring error recorded. Closure
  micro-continuation dispatched (bounded retrieval + deferred join).

## PHASE B MICRO-CONTINUATION (GAP-1 CLOSURE) — GATED PASS
- Bounded retrieval: 5,137-pin10 PTAX declaration supplement + 9,607
  additional-buyer rows (dwt7-rycp); both sha-reproduced by the orchestrator.
- Join result: 0 new exact hits — roster entities are NOT among the additional
  buyers (exact/substring/normalized all zero, justified in close-b.md §14);
  additional buyers are co-buyers on transactions already attributed. Tier-2
  gained 1 row (46 total); hits remain 137.
- Data-shape quirks declared, not corrected: 1,955 duplicate
  (declaration_id,buyer_name) rows; 7 empty buyer names.
- Seat self-caught grep contamination (its own stem enumeration) and rewrote
  the report clean: facts-only grep 0 hits confirmed by the orchestrator.
- GAP-1 CLOSED. Phase B complete — Seat C launched on this gate.

## DISPATCH-2E-DONOR-DOSSIER — PHASE C + ASSEMBLY LINE CLOSE
- Seat C: exit 8 (turn cap) AFTER deliverables landed — orchestrator rescue
  close: the interrupted leg (5-fact traceability spot-check) completed by the
  orchestrator; all 5 facts trace to source rows (Peak donation $500.00
  12/15/2022 census row; DLG 79 hits e.g. pct 44021 pin10 1420426032; Peak hit
  precincts 44002/44009/44010/44016/44019; BJB news tie Connect CRE 2025-02-21;
  BJB roster evidence_ref M-A-D2-09:P1:row9).
- Deliverables: donor-development-dossier.md (banner, 5 entity sections,
  RESOLUTIONS incl. BJB ruling, TIER-2 appendix, 16 news ties all with
  URL+date+verbatim sentence, 0 missing fields); facts-only grep: 1 hit =
  exempt verbatim news quote (BJB/Astor House, verified quoted text).
- ASSEMBLY LINE: A -> B (+GAP-1 closure) -> C all gated PASS. Total measured
  dossier cost: $0.1676 (A) + B + C (session ledgers; B/C amounts per their
  gate entries above).

## CHARGE-2E-APPEALS-SCOUT-v1 — GATED PASS (CAPTURED)
- Seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo, persisted, exit 0.
- Scout verdict: 11 candidates probed, all on-domain (federated check clean);
  7pny-nedm (BOR decision history) CONFIRMED as the rich practitioner source;
  y282-6ig3 (Assessor Appeals) CONFIRMED as the agent layer; 9 others excluded
  with evidence (no PIN key / no practitioner fields).
- Captures (both sha-reproduced by the orchestrator):
  BOR 7pny-nedm: 120,697 rows, 16 contiguous years 2010-2025, 4,565 distinct
    in-ward pin10s, 0 rows outside universe, 41-column full schema, all
    practitioner fields in header (attorney_lastname fill 116,597; firm fill
    116,594; 270 distinct firms in the ward slice).
  Assessor y282-6ig3: 42,070 rows (agent layer), agent_name fill 33,662.
- Facts-only discipline held: names captured verbatim, fill rates censused,
  zero analysis/characterization.

## CHARGE-2E-HISTVAL-v1 — GATED PASS (CAPTURED, all 23 years 1999-2021)
- Seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo, persisted, exit 0. Cost $0.0533.
- Captures (both sha-reproduced by the orchestrator):
  H1 uzyt-m557: 367,868 rows, 5,133 distinct pin10, YEARS 1999-2021 ALL CAPTURED
    (mailed/certified/board stage columns — the long appeal-reduction window).
  H2 tnes-dgyi (cross-check series): 195,723 rows, 5,121 distinct pin10, 2010-2020
    (584 upstream duplicate pin14+year rows captured as-is, declared).
- Universe subset: 0 rows outside 5,137 in both. Manifest-locked, per-chunk
  server-side count(*) reconciliation (68 chunk evidence files preserved).
- Seat-declared deviations: prefix-range chunking instead of IN-lists (85s->0.5s,
  honoring the shared-host courtesy rule vs the concurrent appeals seat); /tmp
  throwaway probe file (no project files touched).

## DISPATCH-2E-SEATD-v2 — MICRO-SEAT D1 (G0+G1) GATED PASS
- Seat: tencent/hy4-flash, cmd -p --yolo --tools-all, cap 15 — exit 8 (turn cap)
  AFTER both deliverables landed; response truncated mid self-check.
- Deliverables: owner_year.csv (75.8MB, 407,797 data rows / 407,798 lines,
  28 years 1999-2026, 5,133/5,137 universe pin10, 4 placeholder pins absent =
  legitimate source absence) + close-D1.md. Handoff sha ba217009a0c985b2...
  REPRODUCED by orchestrator; distinct-key count = row count = 407,797.
- G0: 12/12 frozen-input shas MATCH (seat table + orchestrator hash of the
  deliverable); no input skipped.
- De-dup: (pin10, year, owner_name) per GRAIN RULE; 49,768 duplicate rows
  collapsed; charge example 1420118044/2018 retains 24 owner rows
  (ORCHESTRATOR-REPRODUCED = 24). HISTVAL owner-name absence stated with
  measured headers (both files: no owner/party field) — excluded from
  clustering, names from SLICE-B only.
- Facts-only grep: owner_year.csv 0 hits; close-D1.md had 2 SELF-REFERENTIAL
  hits (§8 quoted the grep list verbatim — Seat-B stem-enumeration class; the
  seat flagged it in its final log line before cap). ORCHESTRATOR RESCUE:
  list quotation removed, rescan 0/0. CSV untouched.
- Boundary: writes confined to d-ownership/ (workspace holds only
  owner_year.csv, close-D1.md, briefs/).
- Falsifier spot-checks (all PASS): 1420118044/2018 = 24 rows; 4 placeholder
  pins = 0 rows each; keys = rows = 407,797.
- GATE VERDICT: PASS. D2 launched on this gate.

## DISPATCH-2E-SEATD-v2 — MICRO-SEAT D2 (G2) GATED PASS
- Seat: tencent/hy4-flash, cmd -p --yolo --tools-all, cap 20 — exit 8 (turn
  cap) AFTER both deliverables landed; truncated mid self-fix of one grep hit.
- Deliverables: ownership_clusters.csv (1.27MB, 5,086 data rows / 18 columns)
  + close-D2.md. Handoff sha 3828684ea4a04d4c... REPRODUCED by orchestrator.
- G0: 12/12 frozen-input shas MATCH (second independent pass).
- Clusters: 3,297 CLUSTER-BY-MAIL + 1,789 CLUSTER-BY-NAME = 5,086; 0
  unlabeled (orchestrator re-read); member-list counts 0 mismatches (all
  5,086 rows re-parsed). Inclusion thresholds declared (42,928 singleton mail
  groups + 36,831 single-PIN name groups counted, not merged).
- Street-artifact exclusion: 589 owner strings / 5,457 rows / 798 mail keys
  excluded via declared lexicon rule; artifact-pattern falsifier 0 in output.
- Assessed totals: 2026 certified-stage (R6 2026 board_tot blank on all
  100,607 rows — declared, not averaged); 53 clusters uncovered, 133 partial,
  recorded per row.
- Facts-only grep: ownership_clusters.csv 0 hits; close-D2.md 1
  SELF-REFERENTIAL hit (the word "captures" in §5 method prose — seat
  self-caught, cap hit before the fix). ORCHESTRATOR RESCUE: reworded to
  "matches", rescan 0/0. CSV untouched (sha verified).
- Falsifier spot-check (orchestrator re-derivation): cluster M-000010 (ICM
  PROPERTIES INC, CLUSTER-BY-MAIL) = 29 pins, member set byte-equal to the
  D1-derived mail-key set.
- GATE VERDICT: PASS. D3 launched on this gate.

## DISPATCH-2E-SEATD-v2 — MICRO-SEAT D3 (G3) GATED PASS
- Seat: tencent/hy4-flash, cmd -p --yolo --tools-all, cap 30 — exit 0 (clean).
- Deliverables (all shas REPRODUCED by orchestrator):
  appeal_reductions.csv 405,582 rows (135,194 pin10-year-source groups x 3
  stages; 400,549 OK + 5,033 BOARD_ABSENT — value_status counts verified);
  reduction_by_owner.csv 39,209 rows; reduction_by_cluster.csv 5,086 rows;
  close-D3.md.
- G0: 12/12 frozen-input shas MATCH (third independent pass).
- Coverage: 1999-2026 no gaps; HISTVAL/R6 year sets measured DISJOINT (0
  overlap years — conflict rule vacuously satisfied, peer column blank);
  R6 filtered to universe (414,244 county-wide rows excluded, counted).
- Falsifier recomputations (orchestrator, from frozen source rows): 
  1429216002/2015 HISTVAL -> 65,246/65,246/55,862 EXACT;
  1420104007/2023 R6 -> mailed 141,370,479, certified 286,693, stage
  reduction 141,083,786 EXACT (matches close §5 largest single reduction).
- Zero-baseline rule held (5,940/5,732 pin14s counted, no percent vs zero
  denominator); increases in separate columns, never called reductions.
- Facts-only grep: 0 hits on all three CSVs + close file (orchestrator scan).
- Non-additivity of owner/cluster headline totals declared (co-owner and
  dual-cluster membership); tnes declared not a value source.
- GATE VERDICT: PASS. D4 launched on this gate.

## DISPATCH-2E-SEATD-v2 — MICRO-SEAT D4 (G4) FAILED — REVISED ITEM D4r ADDED
- Seat: tencent/hy4-flash, cmd -p --yolo --tools-all, cap 20 — wrote
  appeal_decisions.csv (162,767 rows; BOR 120,697 + Assessor 42,070) but hit
  its turn limit before authoring close-D4.md; micro-continuation D4b (cap 12)
  also cap-hit. Orchestrator completed the interrupted verification leg.
- Orchestrator verification verdict: BOR leg CLEAN (appellant/attorney fields
  byte-equal to capture; value_before_field=ASSESSOR_TOTALVALUE,
  value_after_field=BOR_TOTALVALUE with values in the _as_filed columns —
  correct semantics). Assessor leg DEFECTIVE, two systematic column errors:
  (1) value block shifted one column left — value_before_field empty,
  value_before_as_filed holds the FIELD NAME (MAILED_TOT), value_after_field
  holds the MAILED VALUE, value_after_as_filed holds CERTIFIED_TOT (field
  name), and the certified (after) VALUE is ABSENT from the row;
  (2) agent_name_as_filed holds the agent CODE on all 33,662 filled rows
  (0 alpha, 8,408 blank = source blank count) while the agent NAME sits in
  practitioner_layer_label — a name/code misattribution risk downstream.
- A4 falsifier tripped: a spot-check name (agent) does not sit in its
  declared column. Per dispatch law the line STOPS; D4 cancelled; revised
  item D4r dispatched: deterministic remap of the Assessor block from the
  frozen source capture (no re-retrieval), BOR rows carried verbatim, output
  to appeal_decisions-v2.csv (original preserved for audit).
- appeal_decisions.csv sha 332d00228b7888fe... (unchanged, preserved).

## DISPATCH-2E-SEATD-v2 — MICRO-SEAT D4r (G4 REVISED) GATED PASS
- Seat: tencent/hy4-flash, cmd -p --yolo --tools-all, cap 20 — exit 0 (clean).
- Deliverables: appeal_decisions-v2.csv (162,767 rows; sha c61b888ccd4c879d...
  REPRODUCED by orchestrator) + close-D4.md. Prior defective CSV preserved
  byte-unchanged for audit.
- Orchestrator full-table verification (not spot-sampling): BOR block 120,697
  rows; Assessor block 42,070 rows; label census EXACT
  {BOR_APPELLANT_AND_ATTORNEY_FIELDS: 120,697, ASSESSOR_AGENT_FIELDS: 42,070}
  — zero person names in the label column; 0 numeric entries in
  agent_name_as_filed; 0 rows outside the 5,137 universe; EVERY Assessor row
  content-checked against the frozen source capture by
  (pin14, year, case_no): agent_name, agent_code, mailed_tot, certified_tot
  — 0 mismatches.
- A4 falsifier re-run: practitioner names sit in their declared columns,
  byte-equal to the capture. GATE VERDICT: PASS. D5 launched on this gate.

## DISPATCH-2E-SEATD-v2 — MICRO-SEAT D5 (G5+G6) GATED PASS (orchestrator
## rescue on the close leg)
- Seat: tencent/hy4-flash, cap 20 — exit 8 AFTER both deliverables landed;
  close leg completed by the orchestrator (micro-continuation D5b cap-hit
  after flagging issues; rescue close authored as close-D5.md, CSVs
  untouched, shas pinned before and re-verified after the rescue).
- Deliverables: sale_ratios.csv 20,123 data rows (sha 0a6dbd302cf98dfe...
  REPRODUCED); class_shifts.csv 239 data rows (sha 11b249c473f482f0...
  REPRODUCED); close-D5.md.
- G0: 12/12 frozen-input shas MATCH (fourth independent pass; corpus
  byte-unchanged across the whole line).
- G5 falsifier recompute EXACT: 1421308038/2025 ratio 64.562634 (sale
  $6,225,000 vs certified 96,418; SLICE-A row byte-consistent; R6 sum exact).
- G6 falsifiers EXACT: all 480 R6 line citations resolve with matching
  pin10+year (0 mismatches; D5b's 4 flagged "mismatches" were artifacts of
  its own checker join — recorded); 2 direction recomputes exact; class-200
  gap (1 shift) correctly declared NOT_IN_CLASS_TABLE / UNDETERMINED.
- Facts-only grep: 0 hits on both CSVs + close file.
- GATE VERDICT: PASS. All five builder goals + D4r now gated PASS.

## DISPATCH-2E-SEATD-v2 — D6 CONSOLIDATED ORCHESTRATOR GATE: PASS
- D1 (G0+G1) PASS; D2 (G2) PASS; D3 (G3) PASS; D4 FAILED→D4r PASS (v2
  authoritative, defective v1 preserved); D5 (G5+G6) PASS (rescued close).
- Every handoff sha reproduced at disk by the orchestrator; per-goal
  falsifier spot-checks recorded in each gate entry above; facts-only grep
  0 hits across all 9 builder outputs + close files; boundary discipline
  held (all writes inside d-ownership/).
- Line proceeds to the mechanics: D7 (boundary/sha/grep) + D8 (independent
  numeric reproduction) launched concurrently, minimax/minimax-m3.1-flash.
- Adjudicator remains cold (no DISCREPANT yet).

## DISPATCH-2E-SEATD-v2 — MICRO-SEAT D8 (MECHANIC: INDEPENDENT REPRODUCTION) —
## 6 REPRODUCED + 1 DISCREPANT → ADJUDICATOR FIRED → DISPUTE RESOLVED
- Seat: minimax/minimax-m3.1-flash — D8 cap 30 (no output), D8b cap 45
  (incremental persistence worked: G0 + check (a) fully evidenced), D8c cap
  45 (completed checks (b)-(f) + final verdict). Deliverable:
  verification-reproduction.md (62KB, own-code reproduction from frozen
  inputs, sample sizes stated).
- VERDICTS: G0 12/12; (a) reduction history — headline figures + 168-cell
  per-year table + 202-group x 3-stage sample + full 28-year re-derivation of
  1420104007 ALL MATCH; (b) owner-year 407,797 distinct keys REPRODUCED;
  (c) clusters 5,086 = 3,297+1,789 + M-000010 re-derived REPRODUCED;
  (d) appeal decisions v2 counts + 5 name spot-checks REPRODUCED; (e) sale
  ratios incl. FULL-TABLE recompute of 4,830 detail rows + exclusion recount
  (0 = 0; the flagged "945 gap" is a row-grain definition difference, declared)
  REPRODUCED; (f) class shifts both deltas + direction logic REPRODUCED.
- DISCREPANT (e′): sale_ratios.csv summary rows — payload offset ONE column
  RIGHT of the header on 15,293/15,293 rows (slot 27 summary_sale_events
  empty; values at 28..39). The D7 'no data shifted' declaration and the
  orchestrator's RESOLVED-DECLARED adjudication are ERRONEOUS on this point —
  the adjudicator STRUCK them. Computed statistics correct; serialization
  defect only. SALE detail rows (4,830) correctly aligned.
- ADJUDICATOR (meta/muse-spark-1.3-contributor via opencode/OpenRouter):
  FINDING D8 UPHELD (its own byte-level verification at disk); no
  intended-design reading exists; REMEDY (A) specified exactly — re-emit
  15,293 summary rows with payload one column LEFT (new_row =
  old[0:27] + old[28:39] + [''] + [old[39]]), SALE rows untouched, provenance
  tag stays as declared trailing field; header rename rejected (would break
  aligned SALE rows). Verdict file: adjudicator-verdict-eprime.md.
  Defect-ledger text supplied (blast radius: 15,293 summary rows + all
  header-name consumers of summary fields; no other artifact).
- ORCHESTRATOR ERROR recorded: the D7-era adjudication (mine) was falsified
  by D8's mechanical census. Defect class: adjudication-from-incomplete-
  census — the D7 check verified field-count constancy, not payload-to-header
  alignment. Check added to my gate practice: alignment census, not just
  shape census.
## DISPATCH-2E-SEATD-v2 — MICRO-SEAT D5r (REMEDY EXECUTOR) GATED PASS — D8 CLOSED
- Seat: tencent/hy4-flash, cap 15 — exit 0 (clean). Deliverables:
  sale_ratios-v2.csv (sha 6622a07c94e196ec... REPRODUCED by orchestrator)
  + close-D5r.md. Prior sale_ratios.csv byte-unchanged (sha verified).
- Orchestrator independent verification: 20,123 rows / 39-field header;
  SALE block 0 differing rows; summary census EXACT (idx27 populated
  15,293/15,293; integer count slots at 27/28/31/34; note at 37;
  source_file empty at 38; trailing tag constant at 39); both adjudicator-
  named owners read correctly under header-keyed parsing (1000 W DIVERSEY
  LLC and MRS BEANS LLC byte-equal to the verdict's dump); grep 0/0.
- The seat's recorded "coordinate-check failure" is a defect in the
  ORCHESTRATOR's task text (census indices quoted at pre-shift coordinates;
  post-shift count slots are 27/28/31/34) — the seat correctly took the
  adjudicator's formula as authoritative and declared the discrepancy.
  Recorded: orchestrator spec-coordinate error.
- DEFECT D6 (sale_ratios summary serialization offset) CLOSED per adjudicator
  remedy (A). sale_ratios-v2.csv is the AUTHORITATIVE sale-ratios artifact
  for D9/D10. Mechanic verification chain: D7 (C1-C4) + D8 (a)-(f) all
  REPRODUCED on the current artifacts. Adjudicator discharged.
- D8 GATE VERDICT: PASS (6 REPRODUCED + e′ DISCREPANT remedied and
  re-verified). D9 launched on this gate.

## DISPATCH-2E-SEATD-v2 — MICRO-SEAT D9 (AUTHOR) GATED PASS
- Seat: deepseek/deepseek-v4.1-flash, cmd -p --yolo --tools-all, cap 40 —
  exit 8 (turn cap) DURING its final self-verification pass; both
  deliverables landed complete (appendix sections 0-8 + close report with
  full HANDOFF); the interrupted leg (guardrail re-scan + §7 re-confirmation)
  completed by the orchestrator.
- Deliverables: ownership-reduction-appendix.md (34.3KB, 9 sections, every
  number quoted from mechanic-certified artifacts with source file named
  inline; v1 artifacts excluded by name) + close-report-d.md (consolidated
  D1-D8 statuses, declared gaps, 33 consolidated ambiguities, HANDOFF).
- Facts-only grep: 2 SELF-REFERENTIAL hits found at D10 gate (the word
  "captur-" as a verb participle in provenance prose — appendix §6 line 313,
  close-report §3 line 104). ORCHESTRATOR RESCUE: reworded, rescan 0/0. No
  figures touched; appendix sha re-measured e1796be58e0c533c... (close-report
  HANDOFF updated with a predating-note).
- GATE VERDICT: PASS. D10 final gate proceeds.

## DISPATCH-2E-SEATD-v2 — D10 FINAL GATE: PASS — SEAT D CLOSED
- A0 (G0 verification table every input): PASS (12/12, five independent
  passes across the line).
- A1 owner-year table + duplicate policy + HISTVAL owner-name statement: PASS
  (close-D1 §3-§5; D8 (b) re-verified 407,797 keys).
- A2 clusters mechanism-labeled, 0 street artifacts: PASS (D2 gate; D8 (c)).
- A3 reduction table full union window, conflicts recorded: PASS (D3 gate;
  D8 (a) cell-by-cell; HISTVAL/R6 measured disjoint).
- A4 practitioner names verbatim on decision rows: PASS (D4r full-table
  verification; D8 (d) spot-checks).
- A5 ratios only with same-year assessment, exclusions counted: PASS (D5r
  aligned artifact; D8 (e) full-table recompute + exclusion recount 0=0).
- A6 class shifts cite R6 rows: PASS (480/480 citations verified; D8 (f)).
- A7 appendix numbers trace + overlaps mechanism-labeled + grep 0: PASS
  (orchestrator spot-checks: DLG cluster totals 1,382,902/1,310,827/53/99,934
  EXACT; M-000145 summary payload EXACT under header-keyed parse; PAULA
  RAILA 11 EXACT; roster uniform treatment per the 2026-11-24 AMENDMENT —
  95 rows tested, 5 matched, 90 unmatched not named, 0 dual-roster clusters;
  grep 0 hits on both files).
- A8 close report complete (no EMPTY slot carrying a value): PASS.
- PROMOTED: deliverables/ownership-reduction-appendix.md (sha
  e1796be58e0c533c7a569f8cd772532e11f3848b8e13734aa9cdccb3de663ed9) +
  deliverables/close-report-seat-d.md (sha
  9421911bcb3587668782a77cd7ad5c13ccd2a423c7f1e3b820cb0be3602974c4).
- DEFECTS ON RECORD (general form): Assessor serialization offset (D4,
  remedied D4r); summary payload offset (D6, adjudicated, remedied D5r);
  orchestrator adjudication-from-incomplete-census error (struck, amended);
  orchestrator spec-coordinate error (D5r task text); grep self-reference
  class (7 instances, all in close/rescue prose, never in data artifacts).
- SEAT D LINE COMPLETE. Principal editorial pass is the next stage.
- Seat: minimax/minimax-m3.1-flash, cmd -p --yolo --tools-all — first run cap
  15 (cap-hit after flagging 2 schema anomalies, adjudicated RESOLVED-
  DECLARED: class_shifts.csv uniform 36/239 — the 33 was a close-D5.md
  rescue-file miscount; sale_ratios.csv constant unheadered 40th provenance
  field on all 15,293 summary rows, declared in close-D5.md §3); relaunch D7b
  cap 30 — exit 0, deliverable verification-mechanic.md (25.2KB).
- Mechanic verdicts: C1 baseline 12/12 frozen-input shas MATCH; C2 handoff
  shas 9/9 reproduce (two independent implementations: hashlib + sha256sum);
  C3 boundary CLEAN (every artifact inside d-ownership/, 0 non-CSV/MD files,
  no git write, no scratch); C4 grep — 1 hit found in close-D5.md (the word
  used as a provenance noun in the ORCHESTRATOR RESCUE file, no
  characterization) + a stale 33-column count at line 90.
- Orchestrator applied the mechanic's prescribed remedies (one-word reword +
  stale count fix in the rescue file — the mechanic's verdict conditioned
  D7-PASS on exactly these): re-scan 0 hits on close-D5.md and
  verification-mechanic.md.
- PRESERVED-DEFECTIVE-DO-NOT-USE recorded for appeal_decisions.csv (v1); v2
  (c61b888c..., 162,767 rows, 0 ragged) verified in its place.
- D7-PASS. (The grep defect class across this line has been exclusively
  self-referential word usage in close/rescue prose, never in data
  deliverables — every data artifact is 0-hit on every independent scan.)
