# Close — T13-F fold leg (folded precinct-year demolition union + E19 contrast)

status: COMPLETE
seat: T13-F (analysis; fold leg)
charge: attribution/CHARGE-ATTR-T13F-FOLD-v1.md
charge_sha256: 191225b93415d529c29d67563d4eb586aca5b212068931d2b290efc1d41b6a6e
charge_sha16_pin: 191225b93415d529 (MATCH — verified first action)
lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

This is a FOLD layer over T13-B and T13-R. T13-B and T13-R outputs are
byte-unchanged and authoritative; T13-F outputs re-label both parents on the
folded 512-permit placed basis and add nothing else.

## Gate verification (verified FIRST ACTION, before any computation)
- charge sha256 `191225b93415d529c29d67563d4eb586aca5b212068931d2b290efc1d41b6a6e`; sha16 `191225b93415d529` MATCH.
- Frozen input 1 `attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv` sha256 `def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329` MATCH (18,336 rows).
- Frozen input 2 `attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv` sha256 `32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a` MATCH (509 bridge-placed wrecking rows).
- Reference input 4 `attribution/analysis/condition-transitions/e19-transition-event-timing.csv` sha256 `6a6bbc79ca6c0d089ac70000d501771e2a69d8bc9cb4c5820cf7dab6c209d040` (97 TRANSITION + 38 CELL rows); `e19-renovation-onsets.csv` sha256 `2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126` (600 FIRST-YES-PIN + 30 ONSET-YEAR rows).
- Reference input 5 `tables/w44_parcels_stage8.csv` sha256 `24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3` MATCH.
- T13B baseline (authoritative, byte-unchanged): `t13-precinct-year-demolition.csv` sha256 `22a1be46c5a81072f2940023ed6bad74c11c1e3576398955a4a86890897d8c92`, `t13-year-contrast.csv` sha256 `0b2901080b296ddca1013999bf6c6ebed740329d9f9a570f6d105aee4008aa16`, `t13-placement-census.csv` sha256 `c3edbd6c84fef5db2144553d53bd9064367309f0743707d31d7ff5a2e1820300`.
- Address bridge source (T13R capture) `attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv` sha256 `95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b` (18,187 rows).

## PLACEMENT BASIS LAW (carried from the charge)
- The 28 `AMBIGUOUS-ADDRESS-MULTI-PIN10` and 113 `ADDRESS-NO-BRIDGE-HIT` token-less wrecking rows stay UNPLACED exactly as T13R counted them. The 509 `PLACED-ADDRESS-BRIDGE` wrecking rows are the only wrecking rows folded in; 512 placed wrecking = 3 T13B token + 509 bridge.
- The 580 census-only contradiction rows in the 1,736 `UNPLACED-PIN10-NOT-IN-STAGE8` class are NOT reclassified. That class keeps T13B's placement label and its placed counts stay 0 in every folded column.
- Bridge placement is applied ONLY to token-less rows (token-bearing rows are never bridged — T13R law). The 17 bridge-placed keyword-only demolition rows (permit_type ≠ wrecking, `demoli|wreck` in description, no PIN10 token) are added under bridge to the keyword marginal; the other 4 keyword-only token-less rows have no bridge hit and stay UNPLACED-KEYWORD, counted.

SITUS-SNAPSHOT CAVEAT (carried verbatim from T13R defect ledger 3; prepended as a comment row to every T13F CSV): "CAVEAT (T13R defect ledger 3): assessor addresses are situs snapshots from the latest tax_year (2026); year-of-address is NOT asserted, so a bridge placement says the address currently resolves to that parcel, not that it did at permit issue. Even a 2006-issue wrecking permit resolves against the 2026 situs snapshot."

## Deliverable 1 — t13f-precinct-year-demolition-union.csv
Folded precinct × issue-year union, 525 data rows (same 25 precinct/aggregate labels × 21 years as T13B).
- SUPERSET SCHEMA: the first 12 columns are copied verbatim from `t13-precinct-year-demolition.csv` in the same order (`precinct, year, permits_n, wrecking_permits_n, wrecking_share, description_demolition_permits_n, description_demolition_share, demolition_union_n, demolition_union_share, reported_cost_blank_n, permit_status_blank_n, pre_2000_n`); no T13B column value or meaning changed. Folded columns are appended after them.
- CHARGE-NAME → DELIVERED-COLUMN MAPPING (naming reconciliation; documented because two charge names collide with existing T13B columns whose meaning must not change): charge `wrecking_placed_n` → `wrecking_placed_n`; `wrecking_token_n` → `wrecking_token_n`; `wrecking_bridge_n` → `wrecking_bridge_n`; charge `description_demolition_n` (folded keyword count) → `description_demolition_placed_n` (the T13B name `description_demolition_permits_n` keeps its token-only meaning); charge `demolition_union_n` (folded union) → `demolition_union_placed_n` (the T13B name `demolition_union_n` keeps its token-only meaning); charge `union_share` → `union_share`.
- Folded columns: `permits_folded_n`, `wrecking_placed_n`, `wrecking_token_n`, `wrecking_bridge_n`, `wrecking_unplaced_n`, `description_demolition_placed_n`, `description_demolition_token_n`, `description_demolition_bridge_n`, `description_demolition_bridge_wreck_overlap_n`, `description_demolition_bridge_keyword_only_n`, `description_demolition_unplaced_keyword_n`, `demolition_union_placed_n`, `union_share`.
- Sum checks (real-precinct rows only, i.e. the 21 precinct labels, excluding the aggregate/unplaced labels): `wrecking_placed_n` = 512 (token 3 + bridge 509); `description_demolition_placed_n` = 673 (token 149 + bridge 524, of which 507 are wreck+keyword overlap and 17 are keyword-only); `demolition_union_placed_n` = 675; keyword bridge split confirmed 507 overlap + 17 keyword-only. `permits_folded_n` over the ALl-WARD44 rows sums to 18,336; the same figure over the full label set (each permit placed in exactly one label) is also 18,336 — the corpus partition is closed with no double-count.
- `wrecking_unplaced_n` (real precincts) = 0 because every unplaced wrecking row lives under an `UNPLACED-*` label, never a precinct. Under `UNPLACED-NO-PIN10-TOKEN`: 141 unplaced wrecking (650 token-less − 509 bridge). Under `UNPLACED-NO-PIN10-TOKEN`/`UNPLACED-PIN10-NOT-IN-STAGE8`: unplaced keyword rows counted in `description_demolition_unplaced_keyword_n`, placed count 0.

## Deliverable 2 — t13f-e19-contrast.csv
E19 contrast re-run on the folded basis, long/tidy form, 308 data rows (28 contrast years × 11 metrics). Every row carries a single `basis_label`; no cross-basis mixing inside a number.
- Metrics per year: `WRECKING-PLACED-N` (basis `PLACEMENT-BASIS=TOKEN+BRIDGE(512)`), `DESCRIPTION-DEMOLITION-PLACED-N`, `UNION-PLACED-N` (each `PLACEMENT-BASIS=TOKEN+BRIDGE(...)`), `RENOVATION-FIRST-YES-PINS-N` (`E19-BASIS=FIRST-YES-PIN`), `E19-TRANSITIONS-N` (`E19-BASIS=TRANSITION`), and the six crossings `FIRST-YES-PINS-WITH-{WRECKING,DESCRIPTION-DEMOLITION,UNION}-PLACED-N` and `TRANSITION-PINS-WITH-{...}-PLACED-N` (each `PIN-SET=... ∩ ...`).
- 600 FIRST-YES-PIN rows and 97 TRANSITION rows drive the E19 side; the placed side uses the folded token+bridge placement. Folded placed pin sets: wrecking 469 distinct pins, keyword 601, union 603.
- 2026 example (folded basis): wrecking placed 27, keyword placed 34, union placed 34; first-yes pins 8; transitions 15; first-yes∩wrecking 1, first-yes∩keyword 2, first-yes∩union 2; transition∩wrecking 12, transition∩keyword 14, transition∩union 14.

## Deliverable 3 — t13f-delta-vs-t13b.csv
Folded-minus-T13B deltas only, 862 data rows, no restatement. Every row carries a `basis_label` naming both sides.
- `PRECINCT-YEAR` scope (794 rows): one row per non-zero delta, keyed `precinct|year`, for `WRECKING-PLACED`, `PERMITS-FOLDED`, `DESCRIPTION-DEMOLITION-PLACED`, `UNION-PLACED`, each `FOLDED(TOKEN+BRIDGE) - T13B(TOKEN)`. Restricted to real precinct labels; the `ALL-WARD44` aggregate (all-wreck semantics, not placed) and `UNPLACED-*` labels are excluded so no cross-basis delta is emitted.
- `E19-CONTRAST` scope (68 rows): per-year `WRECKING-PLACED` delta (`FOLDED(TOKEN+BRIDGE) - T13B(TOKEN-PIN10)`) and pin-set deltas (`FOLDED-PLACED - T13B-TOKEN`), basis-consistent comparators throughout.
- Independent recomputation of all 794 precinct-year deltas from the union table × T13B table gave 0 mismatches.

## Acceptance (falsifier each)
- [x] Independent pandas pass (`verify_t13f_independent.py`, does not import the build harness; re-declares the T13R normalization) reproduces the folded union (525/525 rows, 0 cell mismatches across 26 columns) and the E19 contrast (308/308 rows, 0 mismatches). FALSIFIER (any table cell mismatch): not triggered.
- [x] Determinism: two full builds of `build_t13f_fold.py` from pinned inputs → `diff` of sha256 lists empty; all three CSV shas byte-identical. FALSIFIER (sha drift): 0.
- [x] Sum checks: folded wrecking placed = 512 = 3 token + 509 bridge across real precincts; `union`/`permits` partition reconcile to the 18,336-row corpus (both label-restricted and ALL-WARD44 sums = 18,336); ambiguous (28) + unplaced (113) wrecking rows never enter a placed cell (they occupy UNPLACED-* labels with placed 0). FALSIFIER (placed total ≠ 512 or a partition gap): not triggered.
- [x] E19 contrast: every one of the 308 counts carries exactly one `basis_label`; no unlabeled or mixed-basis count. FALSIFIER (unlabeled/mixed basis): not triggered.
- [x] The 509-row reproduction guard asserts the recomputed bridge-placed wrecking set equals the gated `t13r-placed-wrecking-address-bridge.csv` permit-id set exactly (symmetric difference 0); the 17 keyword-only bridge placements are reproduced and asserted.
- [x] T13B and T13R outputs byte-unchanged: `git status --porcelain` over `t13-demolition/`, `t13r-pin-placement/`, and both capture dirs is empty. FALSIFIER: not triggered.

## Determinism
Two consecutive full builds of `build_t13f_fold.py` from the pinned inputs produced byte-identical outputs (`diff` of sha256 lists empty).

| output | sha256 | data rows |
|---|---|---|
| `t13f-precinct-year-demolition-union.csv` | 33ec284efc56edada5d7589c2070c9a99d23554827429811781991616d0ca385 | 525 |
| `t13f-e19-contrast.csv` | 2bc2f329fe931bc3d422fb2843a74b6f21fee13da5a04d077d81aa7cd5393520 | 308 |
| `t13f-delta-vs-t13b.csv` | 7c23594cbc508e7624fd32f8e76c239a0c9a8ffd0ba68a34826056fab04b3f82 | 862 |
| `build_t13f_fold.py` | cd6bc1c5c73b78128c89e6b717335a50c359df6c9dd4e2e9d7d3487a581b3179 | (source) |
| `verify_t13f_independent.py` | dfbda2cdd5c895b2f5e2fcbe598152aa30199266e858e317c0227eeafa84134d | (source) |

## PINS reconciliation
- Metering (cap 70, standing single-station seat cap): T1 turns=4/70 proj=12 (gate verification + schema reads); T1 turns=10/70 proj=20 (T13B/T13R builders + outputs + E19 reads); T1 turns=16/70 proj=26 (skeleton + build harness + probes); T1 turns=22/70 proj=32 (build pass, deliverable inspection, delta basis fix); T1 turns=28/70 proj=40 (independent verifier + determinism + delta check); T1 turns=32/70 proj=44 (close, manifest, ledger). Peak projection 44 < 70; no forced write-first cutoff, no silent breach.
- Read-ordering: charge, T13B close + precinct-year/placement/contrast tables, T13R close + placed bridge + addendum, E19 timing/onsets, wave-manifest, TOKEN-COST-PINS read before the permit/stage-8 corpus; `register.csv` never read (nor referenced); no raw corpus re-read after its first read.
- Batching: gate hashes + bridge/E19 references in one call; schema reads batched; probe, build+inspect, verifier+determinism+delta-check, final sha/row census each batched into single calls.
- Write-first: this close skeleton was written before the build harness and before any corpus-derived computation; sections appended as completed; completion marker written last.
- Tiering/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
- Cost accounting: session persisted (no `--no-session`); session ledger `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/409b9026-b1f3-4717-ba20-a09ee0852ff2.jsonl`: 37 `usage.costUsd` records, sum `0.106982664` USD, last record `0.00106344` USD, measured at close-authoring time. No estimated cost.
- Continuation: not needed; no cap death.

## Completion
ANALYSIS-CLEAN — DONE-T13F
