# CLOSE — CHARGE-ATTR-TOP20-REDUCTIONS-v2 (LABELED RESCUE close)

STATUS: GATE PASS — deliverable complete, verified at disk; close leg completed
by orchestrator (seat cap-killed at turn 40 mid close, continuation terminated
by SIGTERM — no data loss: all build artifacts were already at disk).

## Deliverables (sha256, verified twice)
| file | sha256 |
|---|---|
| top20_certified_stage_by_owner_v2.csv | be2533a687d86fb130007c58649ea4f52f8681088cf165ff0a6e12b2771fb217 |
| top20_cluster_collapsed_v2.csv | 67b2c9f936113ed58ee6e698fbb9329120011d5f7e88ceceab2ee8f12de0cb5c |
| artifact-register.csv | f355e8b9edaefd688951c969ec63eca52e2854f908a4828e5b1247ebf74df805 |
| build_v2.py | b7fd5fb6cbb87742f4f4a38e50ec463f138caf681070be84bea441dd93a58d41 |

## Gate results (orchestrator-run, independent of seat)
1. Ranks 1–20 contiguous, no owner blank, all rows carry stage_note. PASS.
2. Amendment-1 A2 invariant: Clark APTS LLC ABSENT from top-20; sanitized sum
   reproduced independently from frozen series = 720,218 (exact-owner match,
   certified-stage per pin10-year, artifact pin10-years 1420104006/007-2023
   excluded; raw total 269,649,376). Exits top-20 by RANK (rank-20 = YONG CHEN
   at 11,928,157), not by zeroing. PASS.
3. Artifact register carried (not dropped): 7 R0 rows enumerated, including
   both Clark 2023 pins (1420104006 mailed 102,371,809 / 1420104007 mailed
   141,370,479). Excluded-row total across top-20 = 1 (BROADWAY AND HARBOR LL
   2022 row). PASS.
4. Determinism: build_v2.py re-executed to a clean scratch dir → all three
   outputs byte-IDENTICAL to the frozen deliverables. PASS.
5. R6 expectation line: STRUCK per Amendment-1 (no expectation check carried
   in build). Confirmed absent. PASS.

## Notes for the record
- v2 supersedes v1 (R0 artifact screen over mailed > 10x max(certified, board));
  v1→v2 delta and behavior-line defect note live in the superseding commit
  a269415 and Amendment-1 (7896333).
- Orchestrator verification lesson re-demonstrated at gate: a substring 'CLARK'
  recompute sweeps address-derived owner strings and reads 26.4M; the
  exact-string rule is the only correct grouping. Recorded as the same
  address-derived-false-positive class already in the skill.
- Cost: seat session ledger not retrievable post-termination; charge was
  compute-only over frozen captures (no retrieval turns) — cost-gate satisfied
  by zero-retrieval construction.

## Close marker
CLOSE-top20-reductions-v2 COMPLETE 2026-11-25 (orchestrator rescue close).
