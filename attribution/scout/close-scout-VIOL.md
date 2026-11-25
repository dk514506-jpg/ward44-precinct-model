# close-scout-VIOL — LABELED RESCUE close (orchestrator-written)

**Verdict: SCOUT-CLEAN** (per the seat's own header in
`manifest-candidates-VIOL.md`, sha `56409191be2c…`). The seat cap-killed at
turn 20 AFTER the manifest was complete (all 5 sections + probe ledger on
disk; verdict declared in the manifest header) and BEFORE writing this close
file plus a cosmetic label rename it had planned (sketch `RETR-1..3` vs probe
ledger `V1–V6` — assessed non-colliding: the namespaces are disjoint and the
sketch ids are RETR-prefixed; no rename required). Per the close-leg rescue
law the orchestrator completes the interrupted verification leg; no third
seat spin.

## A0 baseline (seat-recorded, verbatim)
- HEAD at seat start: `8aebbf0aa957d6140a5adeb044fc84d95c7a6d9f`
- Seat tidied nothing, committed nothing, deleted nothing; probes read-only.

## Gate verification (orchestrator, live re-query spot-checks — 2 of 2 MATCH)
1. `6br9-quuz` citywide count(*) = 825,531; `$where=ward=44` = **8,713** —
   MATCH (scout W1/W2: 8,713).
2. `22u3-xenr` `$where=within_box(location, 41.93262443439, -87.666490899749,
   41.954394844908, -87.631834025188)` = **34,503** — MATCH (scout B1).
3. 311 baseline reproduction: scout P7b = 652 ward-44 Building Violation rows
   in the gated R1 window — MATCHES gated `verified/stage-5/R1-311.csv`
   (652) and the A-311BASE judge finding.
(No CSV was captured; manifest-only gate, per brief.)

## Key scout findings (facts)
- Baseline `v6vf-nfxy` (311 SRs): ward-44 all-time 93,768; Building
  Violation all-time 2,063 / 24-month 652 (gated artifact reproduces);
  `6mkv` is a computed-region field code, NOT a dataset id (404 proven) —
  stage-5 manifest ambiguity resolved.
- RANK 1 retrieval candidate `6br9-quuz` (Ordinance Violations): native
  `ward` column, Buildings-issuing 100% of ward-44 rows, named respondents,
  violation codes/descriptions, 2000→2026 depth, daily cadence, 8,713 rows
  all-time / 102 in 24 months. RECOMMENDED.
- RANK 2 `22u3-xenr` (Building Violations): 34,503 bbox rows all-time /
  1,335 bbox 24-month; NO ward column — polygon spatial join required before
  any capture (bbox is an approximation; orchestrator must lock scope).
- RANK 3 `7nii-7srd` (vacant/abandoned historical): 90 ward-44 rows,
  2010–2018, frozen — cross-check only.
- REJECTED with evidence: `6mkv` (404), `ezdy-f2qs` (403 non-tabular),
  `awqx-tuwv` (alias of 6br9-quuz, identical count), `kc9i-wq85` (0 ward-44
  rows), `crg5-4zyp` (0 ward-44 rows), `ujwc-724r` (0 ward-44 rows — MMRP
  excludes ward 44).
- SCOUT-EMPTY (measured): no DANGEROUS SR class in ward 44; catalog
  `unsafe building` query → 0 results.
- Seat probe-author errors disclosed and retried (E1–E7); none fetched data.

## Retrieval-manifest lock (orchestrator decision recorded here)
- RETR-1 (`6br9-quuz`, `$where= ward=44`, all-time 8,713 rows, 17 columns)
  is LOCKED as the primary violations retrieval source; expected counts
  pinned above; a capture charge may now be authored against it.
- RETR-2 (`22u3-xenr`) stays UNLOCKED pending the polygon-join scope
  decision — its bbox counts are upper bounds, not ward-44 counts.
- RETR-3 not recommended for current-state claims (stale tail).

## Cost
Seat: GOAT cmd lane, `tencent/hy4-flash`, cap 20 (cap-kill at 20; read-only
probes only). Cost ledger path as per wave convention.
