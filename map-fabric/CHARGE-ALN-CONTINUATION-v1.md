---
charge_id: CHARGE-ALIGN-CORNER-RESIDUAL-v1 (continuation amendment, leg C)
issued_by: Silvey (orchestrator)
authority: principal perform-order 2026-11-29 "Yes lets do #2 first" (same
  charge; continuation of a cap-killed seat per the resume contract)
status: DISPATCHED 2026-11-29
model: cmd lane (GOAT billing), deepseek/deepseek-v4.1-flash, --max-turns 12
deliverable_dir: /home/greenknight/ward44-model/map-fabric/alignment/
---

# CONTINUATION AMENDMENT — ALN leg C (adjudication + close)

Your predecessor (same charge, cap 35) died AFTER building all substance
and BEFORE the close. Its final log line: plate title fix + determinism
check pending. Do NOT rebuild the analysis. Resume from disk.

## COMPLETED UNITS (verify before proceeding — sha + spot-read)

| unit | evidence |
|---|---|
| corner-residuals.csv (4,907 rows + header) | verify row count, canonical ordering by corner_id |
| residual-stats.csv (12 rows: 3 strata + ALL, × M1/M2/M3) | verify the 12-row cross-product exactly |
| plate-alignment.png (3600×2400) | PIL open + size check |
| build_alignment.py, build_plate.py | read-only |

Frozen inputs and their shas are in the parent charge
map-fabric/CHARGE-ALIGN-CORNER-RESIDUAL-v1.md — sha-verify all six FIRST
ACTION, record verbatim, STOP on mismatch.

## YOUR LEGS (in order)

1. DETERMINISM: re-run build_alignment.py to a scratch output dir (copy
   script, patch output path only, replicate input resolution), byte-compare
   corner-residuals.csv + residual-stats.csv against the frozen copies.
   Record byte-identical or the diff.
2. PLATE: fix the title accuracy the predecessor flagged, re-render if you
   change anything, then VISION-CHECK your own plate (legend legible,
   panels labeled, recut vs non-recut panels distinguishable).
3. ADJUDICATION (the heart — per the mid-validation adjudication rule):
   the interim stats do NOT fire the parent charge's rules as literally
   written. State BOTH readings with their referents and rule by the
   pinned mechanism:
   - H-B CHECK: mean-vector ratio ≤ 0.23 in EVERY stratum×generation —
     no translation/rotation component. A uniform DIRECTIONLESS ~10 m
     residual at non-recut edges (M1 ≡ M2 identically) is NOT a
     transformation offset; it indicates the current-generation precinct
     lines are drawn/generalized off a different base than the 2021
     parcel polygons. Say so explicitly, with the numbers.
   - H-A CHECK: at RECUT edges M3-legacy aligns 3.4× better than M2
     (median 1.460 m vs 4.959 m) — a vintage signature in the CONTRAST
     direction the F3 rule did not anticipate (the rule predicted recut
     residuals LARGER under M2). Rule explicitly: does the letter of F3
     fire? (No — recut M2 median < non-recut M2 median.) Does the
     M3-contrast evidence nevertheless support a vintage component?
     Print the full per-stratum distribution (median/p90/max) and the
     recut-edge M2-vs-M3 comparison; rule on the pinned mechanism's
     INTENT (discriminate vintage vs offset), naming any rule-letter
     mismatch as an authoring defect of the charge, not silence.
   - CARRY the ruling verbatim into close-alignment.md, including what
     it means for the production map run (does the parcel layer need a
     fix, do the precinct lines need a better source, or neither —
     state the operational consequence in one sentence per finding).
4. CLOSE: write map-fabric/alignment/close-alignment.md (write-first,
   append sections, marker last): method recap, six input shas, the
   completed-unit verification, determinism result, adjudication with
   both readings, verdict (H-A / H-B / MIXED / NEITHER, with rule
   numbers and any rule-letter mismatch declared), metering (turns,
   cost estimate + persisted-session usage), defect ledger (predecessor
   cap-death + any rule-letter mismatch). FINAL LINE: DONE-ALN.

## ACCEPTANCE

- F1: all six input shas verified verbatim in the close.
- F2: determinism result stated (byte-identical or explained diff).
- F3: adjudication contains BOTH readings + the rule decision, and the
  verdict sentence names its rule numbers.
- F4: close ends with DONE-ALN as the last line.

## NON-GOALS

No rebuild of the residual table, no re-fetch, no fix to any geometry,
no production render. Close + adjudication only.
