# KNOWLEDGE MAP — Ward 44 campaign + Furox-Art corpus on disk
Written: 2026-11-28, Silvey (orchestrator). Purpose: audit what we KNOW vs
what we DON'T across the ward44 estate, and fold the Furox-Art repos on
disk into that assessment. This is an assessment memo, not a charge;
nothing here dispatches anything.

## LAYER A — WHAT WE KNOW (ward44 evidence base, all gate-verified)

### A1. Geography & elections (stages 0–2d)
- Three precinct geometry generations (M1 2023-24, M2 2025-, M3 legacy
  2013-22); W44 pct 4/8 recut in M2, keys unchanged. Legacy→2023
  crosswalk (73 rows, area-overlap).
- 13 election-return files incl. E8 2026 ENR (74MB fixed-width); 2026
  measures extracted — UNOFFICIAL until proclamation (re-check
  Proc-2026-11-03.pdf).
- Swing mechanism split: BCH 51.3% vs surcharge 77.6%; renter share
  correlates r=+0.82 with BCH Yes.

### A2. Parcel & property stock (N4, B1, Z1, D1, VP1, V2 — all gated)
- Ward 44 = 5,133 tax PIN10s = 5,104 physical parcels (29 collapse via
  e13 tieback; enumerated pin-by-pin). Per-precinct counts on M2 base.
- 6,910 building footprints; per-PIN census 5,133/5,133; corridor
  ground-coverage density (COMMERCIAL 0.511 / RESIDENTIAL 0.530 /
  WARD 0.473 m²/m²).
- Zoning: 331 intersecting polygons, dual-grain census (area + pin each
  sum 100.000000); RM-5 1,055 / RT-3.5 1,053 / RT-4 827 pins largest.
- Districts: T-180 TIF covers 4,290 of 5,133 pins; SSA membership +
  multi-district census; PDF/polygon cross-check delta DECLARED.
- Value panel: 457,565 rows — ALL 5,133 pins × 1999–2026 certified
  bldg/land/total (dataset uzyt-m557). Sales panel 841 raw / 540
  distinct, dedup declared. Market panel 1,553 (E14 2021/2024).
- Vacant/parking: class-anchored vacant leg EMPTY (no-vacant-class-
  source, per PA5-S5-A2); footprint-absence cohort = PROXY only;
  demolition-band cross-tab over frozen t13 artifacts; 5,133 rows each.

### A3. People, money, institutions (R1, V1, C1, G1, X1, P1 + earlier)
- R1 rent: crosswalk 2,856 ASSIGNED + 2,277 UNASSIGNED = 5,133;
  1,553/1,553 conserved; slices 51/46/52/47. Verifier 19/19.
- V1 value basis: corridor × year FMV/NOI/caprate/EGI, cell-identity
  with R1 verified 10/10; "tax basis" relabeled appeal-reduction proxy
  (V1-A2) — no tax rate exists in frozen inputs. Verifier 21/21.
- C1 crime: 150,436 incidents (4 chunks, ward-bbox ceiling declared);
  35 tracts / 397 blocks; 12 zero-incident tracts carried as zero;
  111,495 conserved three ways.
- G1 demographics: 3,000-cell panel; TRACT 1990/2000 decennial, BG
  2010/2020 + ACS 5-yr (MOE carried on 1,224 rows); 657 EMPTY rows
  reason-coded, no blank→zero; income dual basis.
- X1 delinquency: 1,368 axis rows — ANNUAL-TAX-SALE 1,148 /
  SCAVENGER-SALE 205 / FORFEITURE 15; 10 source rungs; R-B3 holds on
  purchaser names.
- P1 construction: 9/9 permit classes one-class-each (OTHER-CHANNEL
  9,851 incl. en-dash EXPRESS); 18,336/18,336 conserved; blanks 752 /
  zeros 453.
- Earlier: T13 deed-chain/flippers (DIFFUSE), N1 narrative skeleton
  (4-phase spine + 8 OPENs), N2 corridor axis (5,133-pin), N3 corridor
  baseline (128 parcels, 324 deeds, 1983–2026).

### A4. Method state
- Every dispatched charge gate-verified by ORCHESTRATOR re-run
  (verifier + determinism + conservation + host discipline). Costs
  lane-metered from session DBs, in ledger.md. Repo synced to origin
  through 2d736b8.

## LAYER B — WHAT WE DON'T KNOW (declared gaps & open charges)

### B1. Named data gaps (each with a named unblock route)
1. **Tax bills** (the real burden, not the appeal proxy): V1's gap
   statement names two routes — Cook County Treasurer per-PIN bill
   history; Assessor tax-calculation export. NOT yet authored.
2. **Vacant land class**: EMPTY: no-vacant-class-source. Only the
   footprint-absence PROXY cohort exists.
3. **Polling places**: GAP declared (BoE 403s). Unblock: campaign-
   supplied list (best) or FOIA.
4. **Ward-44 rezoning history**: Z1 rezoning leg removed per no-
   citywide directive; named OPEN for a ward-scoped later charge.
5. **2026 election figures**: provisional until proclamation PDF re-check.
6. **2,277 R1-unassigned pins** (cluster-level assignment): enumerated,
   never resolved at pin grain.

### B2. Staged charges awaiting principal order (sha-pinned)
- Z2P probe → Z3 ELMS timeline (Tunney/Lawnson sponsor-scoped, cap
  ≤60 budget) → Z4 policy timeline assembly. Z3 gated on Z2P receipt.
- Panel5 capture set: **COMPLETE** (C1/G1/X1/P1 all DONE 2026-11-28).

### B3. Unauthored / undesigned
1. Baseline-contrast charge (wave-1 vs N3 control deeds, same-decade).
2. Appreciation analysis charge (VP1 now gated — unblocked).
3. Narrative assembly charge (grand memo) — principal-gated by design.
4. N1 memo independent reviewer seat (author-seat only so far).

### B4. Maps/electoral campaign opens (separate lane)
1. Cartographic design-reference research → house style → ratification.
2. Corner-residual alignment diagnosis (parcel vintage vs CRS drift)
   BEFORE production run.
3. Interactive map delivery check (3.3MB html; Obsidian import
   suspected; verify standalone browser).
4. Production run (first formal charge) — blocked on 1–2.
5. Target sheet (persuadability × mobilization × reachability × cost) —
   all inputs on disk, no model yet.
6. Docent labels L1–L5 + three curatorship ratifications owed.
7. Principal editorial pass on dossier + ownership/reduction appendix.

### B5. Substrate unknowns (this audit's addition)
- Furox-Art tools on disk: certification status UNDER THE
  substrate-certification SKILL IS NOT ON FILE (no cert record found in
  roof or Engraphis; prior use exists — CBRT axiomize model 2026-09-03 —
  but no standing cert). Any deployment into the ward44 evidence chain
  (a gate-bearing role) needs certification first.
- All 8 clones stale: 9–178 commits behind upstream (Furox pushes
  daily). axiomize MCP venv serves an OLD snapshot.

## LAYER C — Furox-Art corpus on disk (the repos Dallas named)

| repo (disk) | upstream | last pull | behind | state |
|---|---|---|---|---|
| axiomize | Furox-Art/axiomize | 2026-09-05 | 108 | DEPLOYED as MCP (tools/axiomize-venv, old snapshot); 34 tools live in gateway |
| scientific-computing-system | …/scientific-computing-system | 2026-09-21 | 178 | cloned, unused in ward44 |
| scientific-computing-system-2.0 | …/scientific-computing-system-2.0 | 2026-09-06 | 132 | cloned, unused in ward44 |
| furox-literature-evidence-mcp | …/literature-evidence-mcp | 2026-10-31 | 9 | cloned; lit-evidence skill exists in stack |
| literature-evidence-mcp (dup) | …/literature-evidence-mcp | — | — | duplicate clone |
| furox-nomosguard | …/nomosguard | 2026-11-02 | 15 | cloned |
| furox-plan-auditor | …/plan-auditor | 2026-11-02 | 11 | cloned |
| furox-polyglot-code-guard | …/polyglot-code-guard | 2026-11-03 | 15 | cloned; venv exists |
| furox-quantum-reasoning-skill | …/quantum-reasoning-skill | 2026-11-02 | 10 | cloned; venv exists |
| furox-logs | (wave2 review/install logs) | — | — | prior review-wave evidence |

GitHub census (2026-11-28): the above PLUS on GitHub only — Sci-Agent,
eq-layer, evidence-ledger-policy-gate, scientific-reasoning-auditor,
deterministic-recipe-scaffolder, deterministic-media-enhancer,
vram-stream, polyglot-python, anythingmcp (AGPL fork), scientific-toolkit
(PyPI scientific-toolkit-mcp), axiomize-quantum-skills-2.0. All MIT or
Apache-2.0 except anythingmcp (AGPLv3).

## LAYER D — THE MAP: which Furox tool bears on which ward44 unknown

1. **axiomize → B4.5 target sheet + B3.2 appreciation analysis.** The
   target sheet is a weighted multi-criteria model with sensitivity
   questions Dallas will eventually ask ("re-weight and re-rank");
   axiomize's Model IR + sensitivity_analysis + uncertainty_analysis is
   built for exactly that shape. This is the strongest single mapping.
2. **plan-auditor → A4 method state.** Its thesis ("done means here is
   the command output that proves it", hash-chained evidence, LLM-free
   verification) is the same discipline our gates implement by hand.
   Candidate fragment: formalize gate receipts as hash-chained evidence.
3. **evidence-ledger-policy-gate → roof evidence ledger.** Hash-chained
   ledger + fail-closed gate maps to the R-B3/gate posture.
4. **literature-evidence-mcp → B3.3 narrative assembly.** When the grand
   memo cites published claims (e.g. gentrification literature), provenance-
   verified citations are the tool. Also the provenance skill in-stack.
5. **quantum-reasoning-skill → B5/method.** Hypothesis hygiene for the
   alignment-diagnosis (A vs B hypotheses in the maps lane) — keep both
   alive until the corner-residual overlay discriminates.
6. **scientific-computing(-2.0) → numeric substrate.** Pure-python /
   numpy stacks that could back charge verifiers if we ever need
   dependency-free verification environments. certification-gated.
7. **nomosguard / polyglot-code-guard → agent-stack QA, not ward44
   evidence.** Adjacent to seat-output-gates; not on the campaign's
   critical path.

## LAYER E — Open decisions for the principal
1. Refresh the 8 clones (cheap, mechanical) — and re-pin the axiomize
   MCP venv to current upstream? (deployment decision = yours)
2. Commission substrate certification for whichever Furox tools we
   intend to place INSIDE the evidence chain (axiomize first, given D-1).
3. Order of next authoring: tax-bill capture charge vs Z2P→Z3 vs
   target-sheet model work.
4. Whether the knowledge map above should live updated in ward44-model
   (this file) or as a one-off memo.

## Audit block
- Sources: ledger.md, OPEN-CHARGES.md, PROGRESS/HANDOFF files, git log,
  close records read this session; GitHub census fetched 2026-11-28;
  clone freshness measured via git rev-list against upstream this session.
- No charge was authored, amended, or dispatched in producing this memo.
- Unknowns are declared, not absorbed.
