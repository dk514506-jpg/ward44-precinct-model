You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any point is unclear, make the reasonable interpretation and proceed. Your final reply must be only the completion receipt line the brief names.

BRIEF-BEGIN

# SEAT P2-R1 — Falsifier 4.3 Fix Cycle (CHARGE-PRODUCTION-MAP-RUN-v1)

## Profile
You are a deterministic build mechanic executing an authorized fix cycle from the Phase 2 QA verdict. Fix narrowly, rebuild deterministically, re-verify. No `git commit`/`git push`.

## FIRST ACTION — Gate A
`sha256sum charges/CHARGE-PRODUCTION-MAP-RUN-v1.md` must equal `b7bbdd7ddade202e7ca19350f12d5a9a963cc60d0d6d696f8af75c94383f938d`. Mismatch: STOP, `NOT-DONE`.

## Defect (from CLOSE-P2-QA.md §4.3 — read it)
`scripts/build_ecosystem_data.py` `pct_breaks()` (≈L323–347) picks the smallest "nice" step from a list including 2, so tight-spread percentage domains yield even steps (Harris: breaks `[84,86,88,90,92]`), violating Charge §4.3's rule that P3/P4 `breaks` on n=21 layers must be integer multiples of 5.

## Authorized Fix (narrow scope)
1. Patch `pct_breaks()` so candidate steps are drawn from {1, 5, 10, 25, 50, 100, 250, 500, 1k, 2.5k, 5k, 10k, 25k, 50k, 100k} — remove step 2 — and so percentage-domain breaks land on multiples of 5. Expected Harris result: breaks `[85, 90]` on window [82.71, 93.98] (or an equivalent multiples-of-5 set covering the domain; no dead top class).
2. Verify NO other contest regresses: print every contest's breaks after the change; each must be multiples of 5 (percentage domains) or round dollar thresholds (dollar domains keep their existing round sets, e.g. Biggs [55,60,65], income [100000,150000,200000,250000]).
3. Rebuild: two consecutive `~/miniconda/bin/python scripts/build_ecosystem_data.py` runs; digests over `site/data` AND `site/tiles` must be identical across runs (record both pairs).
4. Re-run Phase 2 falsifier 4.3 mechanically and record PASS with raw output. Spot re-run 4.4 data-truth counts (21 precincts; 5,230/2,736; 15,690 permits; per-category counts unchanged: demolition 484, new_construction 899, renovation 3340, express_easy 8158).
5. Do NOT touch scripts/render_plates_d2.py, the plates, or site/dist in this fix cycle — note in the close that plate regeneration against the updated contests.json is deferred to the orchestrator's disposition (record as OPEN if you believe plates are affected: state exactly which numbers changed).

## Close File
Append a section `## P2-R1 FIX CYCLE` to `deliverables/production-run/CLOSE-P2-QA.md` (do not overwrite the QA verdict): old vs new breaks table, determinism digest pairs, falsifier 4.3 PASS output, OPEN items, END with literal line `DONE-PROD-P2-R1`.

## Caps
30 tool turns · 20k output tokens · $0.20.

## Completion Receipt
End with exactly `DONE-PROD-P2-R1` (or `NOT-DONE` + one-line reason).

BRIEF-END
