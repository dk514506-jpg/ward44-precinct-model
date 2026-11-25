# JUDGE VERDICT — ANA SUITE (E16–E22) — CONTINUATION (AMENDMENT-1 FOLD VERIFICATION)

Continuation judge session: 2026-11-25. Scope: verify the A1–A6 folds in the
seven staged analysis charges against the prior verdict
(attribution/reviews/judge-verdict-ana-suite.md, DISPATCH-READY-WITH-
AMENDMENTS) per the principal's continuation charge
(attribution/reviews/judge-prompt-ana-cont.md). Disk-only, no network.
HARD RULES honored: no new disk measurements; spot-verify ledger 0/5 —
SV1–SV5 from the prior verdict are cited, never re-run.

## AMENDED-SHA VERIFICATION (principal-ordered "verify at disk")

| charge | pinned prefix | disk sha256 (first 12) | match |
|---|---|---|---|
| E16-REDUCTION-MARKET-v1 | 18c5493e2e2b | fe0fe90d01ef | **FAIL** |
| E17-ENFORCEMENT-OUTCOMES-v1 | 8ef1f4442394 | 8ef1f4442394 | MATCH |
| E18-FINE-GAP-v1 | 21ac3de15dbf | 21ac3de15dbf | MATCH |
| E19-CONDITION-TRANSITIONS-v1 | 2f9ce4e9f4f0 | 2f9ce4e9f4f0 | MATCH |
| E20-OWNER-DONOR-BRIDGE-v1 | 448fc260a1e3 | 448fc260a1e3 | MATCH |
| E21-MACHINE-SCORECARD-v1 | f36543f5a37c | f36543f5a37c | MATCH |
| E22-RENTTAX-ECOLOGICAL-v1 | fbd8d3fd24ff | fbd8d3fd24ff | MATCH |

6/7 MATCH. E20 equals the declared final partial-fold sha exactly as the
principal stated.

**E16 sha-pin FAIL — diagnosis (no data measured):** disk E16 re-hashes
stably to `fe0fe90d01efa3a7f0130701eba6afceb4816457284da1a2657dc2866c4a605c`
(3,282 bytes, mtime 2026-11-25 13:37:29 — batch-identical with E17's write,
whose pin matches). The pinned prefix `18c5493e` appears nowhere on disk
except inside the continuation prompt itself; `fe0fe90d` appears nowhere on
disk at all; logs/ATTR-PACK.log records neither. Conclusion: the disk file is
the fold-complete state (all E16-scoped folds verified verbatim below, all
invariants intact), but the principal's pinned E16 sha corresponds to a state
that is not on disk and is not recorded anywhere. The pin is unverifiable —
under this operation's own gate grammar a failed sha pin is a gate fail for
that artifact, independent of content correctness.

## FOLD LEDGER — one line per amendment per charge

### E16 — CHARGE-ATTR-ANA-E16-REDUCTION-MARKET-v1
- A1: N/A (E19-scoped).
- A2: FOLDED-VERIFIED — spec 2 pins the derivation verbatim (lines 30–34):
  "certified < mailed = WIN, equal = FLAT, greater = LOSS", within-unit,
  "no external outcome-label column exists (appeal_reductions has none)";
  n per class carried by spec 4 ("Every figure carries its n", line 37).
  A2's never-aggregate guard (practitioner_by_owner.csv nonadditive
  win/flat/loss columns) is subsumed rather than restated: the derivation
  source is pinned to appeal_reductions and no charge path aggregates those
  columns — consistent, no conflict.
- A3: FOLDED-VERIFIED — inputs name owner_year.csv (407,797 rows, sha
  `ba217009…`) and practitioner_by_owner.csv (96,901 rows, sha `51239c05…`)
  with "AMENDMENT-1 A3: named explicitly; practitioner_geography is a rollup
  and cannot serve specs 1/3" (lines 16–20); appeal_reductions.csv named with
  405,582 rows, sha `525c5ef3…` (lines 13–15).
- A4: N/A (E21-scoped).
- A5: FOLDED-VERIFIED — deliverables pin `attribution/analysis/wave-manifest.csv`
  with "AMENDMENT-1 A5: pinned wave-manifest path; create with the
  dossier-2e/slices/source_manifest.csv column schema if absent" (line 44);
  the prior self-referential e16-source-manifest.csv phrasing is gone.
- A6: N/A (E19/E22-scoped).
- SHA PIN: FAIL (see table) — disk bytes not certifiable against the
  principal's amended-sha pin.
- FINAL: NOT-DISPATCH-READY — solely on the uncertifiable amended-sha pin;
  fold content is complete, verbatim, and mutually consistent; remedy is
  mechanical: principal re-pins `fe0fe90d01ef…` (or restores and re-verifies
  the pinned state) and re-issues. No analysis rework indicated. NOTE: E16
  heads the principal's locked dispatch sequence, so this re-pin is
  sequence-critical.

### E17 — CHARGE-ATTR-ANA-E17-ENFORCEMENT-OUTCOMES-v1
- A1: N/A. A2: N/A (no win/flat/loss surface). A3: N/A. A4: N/A.
- A5: FOLDED-VERIFIED — line 36 pins `attribution/analysis/wave-manifest.csv`
  with the A5 clause and row id E17-ENFORCE.
- A6: N/A.
- FINAL: DISPATCH-READY

### E18 — CHARGE-ATTR-ANA-E18-FINE-GAP-v1
- A1: N/A. A2: N/A. A3: N/A. A4: N/A.
- A5: FOLDED-VERIFIED — line 29, same pinned path and clause, row id
  E18-FINEGAP.
- A6: N/A.
- FINAL: DISPATCH-READY

### E19 — CHARGE-ATTR-ANA-E19-CONDITION-TRANSITIONS-v1
- A1: FOLDED-VERIFIED — permit-events input pins
  `attribution/captures/e5-permits-ward44.csv` directly with sha `554c8289…`
  and states "the LINKAGE-GRAPH INPUTS table has no E5 row" (lines 16–18);
  the dangling pointer found in the prior verdict is eliminated. Gate facts
  cited from prior-verdict SV5 (18,336 rows, 46 cols, sha `554c8289…766e`
  per e5-close.md), not re-measured.
- A2: N/A. A3: N/A. A4: N/A.
- A5: FOLDED-VERIFIED — line 40, row id E19-CONDTRANS.
- A6(a): FOLDED-VERIFIED — spec 3 carries "AMENDMENT-1 A6: every cell carries
  its n; rows with no event data count in a PINS-NO-EVENTS bucket, never
  blended" (lines 27–28); the retained "PINS-WITH-EVENTS vs
  PINS-WITHOUT-EVENTS as separate columns — no imputation" (lines 30–32) is
  the same separation, not a contradiction: bucket and columns both forbid
  blending/imputation of no-event pins.
- A6(b): N/A (E22-scoped).
- FINAL: DISPATCH-READY

### E20 — CHARGE-ATTR-ANA-E20-OWNER-DONOR-BRIDGE-v1
- A1: N/A. A2: N/A. A4: N/A. A6: N/A.
- A3: OPEN — no A3 fold exists in E20 at disk: the owner universe and the
  certified-dollar source remain LINKAGE-GRAPH INPUTS pointer phrases
  (lines 15–16, 32–33); practitioner_by_owner.csv / owner_year.csv /
  appeal_reductions.csv are not named. Scope note: the prior verdict scoped
  A3 to (E16, E20, E21); the principal's continuation charge scopes A3 to
  E16+E21 and declares "E20's earlier partial-fold sha 448fc260 is the
  final" — E20's disk state (A5 folded, A3 leg not; disk sha 448fc260a1e3
  MATCH) is exactly that declared final state. WAIVED BY PRINCIPAL.
  Non-blocking on the merits: every pointed-to input resolved at disk in
  prior-verdict SV5 (owner_year `ba217009…`, appeal_reductions `525c5ef3…`,
  e1-mailing-address-supplement `e1269fca…`), A0 sha-verify remains
  executable through the INPUTS table, and practitioner_by_owner.csv is
  correctly absent from E20 (specs 1–4 have no practitioner dimension). The
  open item is naming hygiene only; no safety or executability defect.
- A5: FOLDED-VERIFIED — line 42 pins `attribution/analysis/wave-manifest.csv`
  with the A5 clause, row id E20-BRIDGE.
- FINAL: DISPATCH-READY (per the principal's final-state lock; the A3 open
  item above is recorded and waived)

### E21 — CHARGE-ATTR-ANA-E21-MACHINE-SCORECARD-v1
- A1: N/A. A6: N/A.
- A2: FOLDED-VERIFIED — spec 2 invokes "A2's pinned win/flat/loss derivation:
  certified < mailed = WIN, equal = FLAT, greater = LOSS" (lines 38–40);
  n per cell carried by "Every cell a counted fact" (line 9).
- A3: FOLDED-VERIFIED — appeal_reductions.csv (405,582, sha `525c5ef3…`),
  practitioner_by_owner.csv (96,901, sha `51239c05…`), owner_year.csv
  (407,797, sha `ba217009…`) named with "AMENDMENT-1 A3/A4: named explicitly"
  (lines 12–16).
- A4: FOLDED-VERIFIED — the geography chain is pinned verbatim (lines 16–21):
  owner strings -> owner_year pin10s ->
  `attribution/analysis/cluster-portfolio/pin10_cluster_map.csv` (5,133) ->
  `pip_audit.csv` BY `cluster_id`, with "pip_audit is cluster-granular, it
  has NO pin10 column — the chain runs through the cluster map, never
  directly" -> precinct_id; precinct_rollup.csv (gated 1691f89) serves the
  per-precinct spec 3. Matches prior-verdict A4 exactly.
- A5: FOLDED-VERIFIED — line 47, row id E21-SCORECARD.
- FINAL: DISPATCH-READY

### E22 — CHARGE-ATTR-ANA-E22-RENTTAX-ECOLOGICAL-v1
- A1: N/A. A2: N/A. A3: N/A. A4: N/A.
- A5: FOLDED-VERIFIED — line 51, row id E22-RENTTAX.
- A6(b): FOLDED-VERIFIED — spec 4 carries the BLANK-bucket rule (lines 39–42):
  "any parcel with blank certified/mailed/rent values counts in an explicit
  BLANK bucket per column and is excluded from that column's statistics
  (never zero-filled, never silently dropped; the close prints each BLANK
  count)" — matches prior-verdict A6(b) semantics (counted, excluded with n
  restated, never zero-filled).
- A6(a): N/A (E19-scoped).
- statsmodels presence (judge's bonus finding): OPEN (nonmaterial) — E22's
  input line retains the original conditional ("numpy; statsmodels if
  present — A0 probe; if absent, numpy-only OLS with the formula stated in
  the close", lines 24–25) and does NOT note the verified presence of
  statsmodels 0.14.6 on the miniconda stack. Not folded. Nonmaterial per the
  principal's pre-issued disposition: the A0 probe deterministically resolves
  positively at dispatch, and both branches produce the pinned OLS with the
  numpy-only fallback retained by design.
- FINAL: DISPATCH-READY

## MUTUAL-CONSISTENCY CHECKS (cross-charge)

- win/flat/loss: E16 fold ≡ E21 fold ≡ E22's already-pinned success
  definition ("share with certified < mailed") — same rule, same source
  table, same within-unit semantics. Consistent.
- Wave manifest: one path (`attribution/analysis/wave-manifest.csv`), one
  schema source (`dossier-2e/slices/source_manifest.csv` — exists at disk;
  header: slice_id, scope, dataset_id, endpoint, query_template, fields,
  chunk_count, captured_at, file, sha256, row_count — the A5-applicable
  subset (dataset_id, file, sha256, row_count) is present), identical
  create-if-absent + append clause in all seven, six distinct row ids
  (E17-ENFORCE, E18-FINEGAP, E19-CONDTRANS, E20-BRIDGE, E21-SCORECARD,
  E22-RENTTAX; E16 states its row without an id suffix). No pre-existing
  file at the pinned path (read-miss and workspace glob both confirm) —
  create-if-absent semantics hold, no schema collision.
- E19 labels: PINS-NO-EVENTS bucket ≡ PINS-WITHOUT-EVENTS column (one
  separation, dual label; both forbid blending/imputation).
- Invariants re-checked textually after the folds (all unchanged): STATUS
  STAGED lines in all seven; turn caps 25/25/15/30/25/25/30; non-`---`
  first bytes (`# CHARGE-…`) in all seven; output trees unchanged and
  pairwise disjoint; all walls intact verbatim (E16 boundary wall; E17/E18
  respondent-name walls; E20 flag-not-filter + "name/address match is not
  evidence of identity" + R-B3 + two-Lawson separation; E22
  ECOLOGICAL-ASSOCIATION + declared limit + confound statement).
- Verified bytes are the working tree (git status: all seven charges
  modified, uncommitted) — the state dispatch will launch.

## SPOT-VERIFY LEDGER

0/5 used. SV1–SV5 (prior verdict) cited, never re-run, per the HARD RULE.
Disk actions this session: sha256 of the seven amended charge files
(principal-ordered verification of NEW pins — the prior verdict pinned no
charge-file shas); on the single pin failure, re-hash + mtime stat + prefix
grep as drift diagnostics (no data opened); existence/header check of the A5
schema source; read-miss + glob confirming no wave-manifest.csv pre-exists.
No data file re-opened, no count or statistic recomputed.

## CONTINUATION VERDICT

Amendment-1 folds verified verbatim and mutually consistent at disk for all
scoped pairs: A1→E19 ✓; A2→E16,E21 ✓; A3→E16,E21 ✓ (E20 leg OPEN — waived by
the principal's final-state lock, pointers resolvable per SV5); A4→E21 ✓;
A5→all seven ✓; A6(a)→E19 ✓, A6(b)→E22 ✓. Amended shas 6/7 MATCH; E16's pin
FAILS at disk (disk `fe0fe90d01ef…`, pinned `18c5493e2e2b`, neither recorded
on disk; file stable and fold-complete). Three OPEN items recorded, two
non-blocking by disposition (E20×A3 waived; E22×statsmodels self-resolving
at A0), one blocking-and-mechanical (E16 sha re-pin).

FINAL LINES: E16 NOT-DISPATCH-READY (sha re-pin required; folds complete) |
E17 DISPATCH-READY | E18 DISPATCH-READY | E19 DISPATCH-READY |
E20 DISPATCH-READY | E21 DISPATCH-READY | E22 DISPATCH-READY

CONTINUATION VERDICT: 6/7 DISPATCH-READY; E16 blocked solely on its
amended-sha pin. The prior DISPATCH-READY-WITH-AMENDMENTS matures to
dispatch-ready for six of seven charges on verified folds. Because E16 heads
the principal's locked sequence (E16→E22 sequential with per-charge gates,
LINKAGE-GRAPH last), the sequence is blocked at its head until the principal
re-pins E16 (`fe0fe90d01efa3a7f0130701eba6afceb4816457284da1a2657dc2866c4a605c`)
or restores and re-verifies the pinned state. No charge dispatched by this
verdict; all seven remain STATUS STAGED awaiting the principal's explicit
launch order. No commits made; no deletions; this file is the only artifact
written.

## ORCHESTRATOR RESOLUTION (2026-11-25): E16 sha re-pin
Root cause of the E16 pin mismatch, established from the edit history: the
launcher's amended-sha pin `18c5493e2e2b` was captured AFTER the A1-A3 folds
but BEFORE the final A5 manifest-path edit (which rewrote the manifest row to
the pinned `attribution/analysis/wave-manifest.csv` form). Disk content
`fe0fe90d01ef` is that final fold-complete state — a stale-pin defect in the
continuation prompt, not a content defect in the charge. RE-PINNED:
E16 amended sha `fe0fe90d01efa3a7…` (disk-verified, batch-written with E17
13:37:29, re-hash stable). E16 thereby stands DISPATCH-READY on the same
terms as E17-E22. Both OPEN items (E20×A3 waived-by-final-state,
E22×statsmodels nonmaterial) stand as recorded.
