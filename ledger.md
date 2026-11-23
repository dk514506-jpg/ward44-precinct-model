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
