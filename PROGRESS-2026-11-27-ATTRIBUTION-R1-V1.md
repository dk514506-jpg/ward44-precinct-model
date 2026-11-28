# PROGRESS-2026-11-27-ATTRIBUTION-R1-V1

AS-OF: 2026-11-27T21:30 CST (America/Chicago). Program: Ward 44 dossier 2e →
attribution wave. Repo: ~/ward44-model (master). Forward-and-backward
standing status for the 2026-11-27 (late) session; history lives in
ledger.md, dated HANDOFFs, gate records, and JOURNAL entries — not here.

## Where the program is

The attribution analysis wave's rent and value/tax legs are CLOSED and
gated: R1 (corridor rent readout) and V1 (commercial value + tax basis)
both dispatched, completed, and gate-verified this session. The capture
wave underneath them closed earlier the same day (VP1 per-PIN certified
value panel, all 5,133 axis pins × 1999–2026).

## This session (late 2026-11-27): amendments folded + R1/V1 dispatched and gated

- **RVA amendments folded into R1 and V1 (commit 121c833)** — verdict
  `attribution/reviews/verdict-RVA.md` (seats RVA/RVE, both
  SOUND-WITH-AMENDMENTS) applied in full: R1-A1…A7 and V1-A1…A6. The two
  blocking items:
  - **R1-A1** — the "verbatim" pin→block crosswalk was unexecutable from
    the frozen set: the e22 method is cluster-level point-in-polygon over
    `pip_audit.csv` + `pin10_cluster_map.csv` (neither frozen) and emits
    12-digit block-GROUP geoids, not census blocks. Fix: both inputs added
    as frozen inputs 7–8 with shas; method text rewritten verbatim to
    build_renttax_ecological.py l.188–209; interpreter pinned to
    ~/miniconda/bin/python (shapely+numpy).
  - **V1-A2** — the "property-tax basis" leg rested on a misidentified
    variable: e22 `mean_effective_rate` is an APPEAL-REDUCTION proxy
    (reduction_dollars / certified_value_sum, e22-close l.102), NOT a tax
    rate; no tax amount/rate exists in any frozen input. Fix: leg B
    relabeled assessed-value basis + appeal-reduction proxy everywhere
    (objective, analysis, acceptance, defect ledger 2).
  - Also folded: exact (not self-declared-tolerance) n_parcels gates;
    parcel-weighted MEAN of block-group medians labeling; pin10 =
    digits(keypin)[:10] + multi-row cell rules; WARD44_ONLY/
    INCLUDING_APPROX named slice (51 rows); cross-charge shared-cell
    identity R1↔V1; operational NO-FETCH + re-run-not-rewrite determinism
    forms; cluster-level-assignment defect-ledger items (2,277/5,133 pins
    unassigned).
- **Dispatch lane (new precedent)**: both charges dispatched on the
  **opencode lane via OpenRouter, model `openrouter/tencent/hy4-flash`**
  (principal order), NOT the cmd/GOAT lane. Dispatch prompts
  (`charges/_dispatch/prompt-R1-rent-or.md`, `prompt-V1-commval-tax-or.md`)
  carry fresh sha16 pins post-amendment (R1 `d23a8c148c8fcdda`, V1
  `44f5cd816e611eda`) and rewritten lane/billing lines so the closes
  record billing truthfully.
- **R1 GATE PASS, DONE-R1** — `attribution/analysis/r1-rent/` (commit 7c6aae1):
  - Crosswalk: 5,133 pins = 2,856 ASSIGNED + 2,277 UNASSIGNED (428
    no-coords / 796 no-polygon-hit / 1,053 outside-ACS; cluster counts
    140/618/664 match e22-close). Per-geoid n_parcels delta vs e22 panel
    = 0 — the R1-A3 EXACT gate PASSED, not absorbed.
  - Leg A: 1,553/1,553 e14 rows conserved, 0 unresolvable; paired pin10s
    249 adj_rent_sf / 649 finalmarketvalue.
  - Leg B: 4 labeled slices, primary WARD44_ONLY/INCLUDING_APPROX = 51,
    EXCLUDING = 46, both = 97, citywide baseline 52/47.
  - Independent `verify_r1_rent.py` INDEPENDENT-PASS 19/19 — re-run by the
    orchestrator, not seat-claimed. Zero fetches; two builds byte-identical.
- **V1 GATE PASS, DONE-V1** — `attribution/analysis/v1-commval-tax/`
  (same commit):
  - Leg A: corridor × year fmv/noi/caprate/egi with paired deltas;
    cross-charge cell identity with R1 verified cell-for-cell (10/10
    corridor-year row counts, incl. 761/792 totals) — the R1-A5 binding
    holds in the artifacts, not just on paper.
  - Leg B: `approx_product_appeal_reduction_proxy` + `proxy_label` columns
    on EVERY row — the corrected quantity per V1-A2, never a bill/rate/
    burden.
  - `v1-tax-gap-statement.md`: names both capture routes (Cook County
    Treasurer tax-bill history per PIN; Assessor tax-calculation export)
    with route/grain/columns.
  - Independent verifier INDEPENDENT-PASS 21/21, orchestrator re-run.
    Zero fetches; byte-identical rebuilds.
- **Bookkeeping**: R1/V1 outputs + ledger + manifest + prompts committed
  (7c6aae1). Both seat costs are lane-metered in the opencode DB; figures
  NOT yet pulled into ledger.md (open).

## OPEN ITEMS (dependency order)

1. Push local commits to origin (github.com/dk514506-jpg/
   ward44-precinct-model) — the capture-wave closes and today's
   121c833/7c6aae1 are local-only at this writing.
2. Pull R1/V1 seat cost from the opencode session DB into ledger.md.
3. Principal editorial pass on the dossier + ownership/reduction appendix.
4. Target sheet (persuadability × mobilization × reachability × cost) —
   all inputs on disk.
5. Docent label proposals (L1–L5) + curatorship ratifications (three owed).
6. Author the tax-bill capture charge V1's gap statement specifies
   (Treasurer per-PIN history or assessor tax-calc export).

## Lessons (this session)

- Amendment folding changes charge shas: any dispatch prompt carrying a
  sha16 pin must be re-pinned from the amended file or the seat STOPs at
  first action. Caught pre-dispatch for both seats.
- The OpenRouter lane runs full analysis charges at flash tier, not just
  adjudication seats.

## Standing guardrails (unchanged)

- Messaging = EDITORIAL ONLY (principal's layer); R-B3 facts-only binds all
  seats (owner/taxpayer counted, never quoted).
- 2026 election figures UNOFFICIAL until proclamation; census key
  ~/.census_api_key (600, env-only, redaction grep at gates).
- GitHub push at every stage close.
