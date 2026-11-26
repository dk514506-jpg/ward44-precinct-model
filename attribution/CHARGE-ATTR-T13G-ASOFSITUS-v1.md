---
charge_id: CHARGE-ATTR-T13G-ASOFSITUS-v1
issued: 2026-11-26
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-26 approval of all three named
  T13M follow-up captures ("All three are approved"). This is charge 3 of
  3: as-of-issue-year situs geography (retirement test for the situs-
  snapshot caveat). STAGED — NOT DISPATCHED; dispatch awaits explicit
  principal order.
addressee seat: one analysis seat (single station; all inputs gated)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/

## PRIMARY OBJECTIVE
Test whether the T13R bridge placements survive when each permit is
matched against the Assessor situs AS OF its issue year (nearest
available tax_year ≤ issue year) instead of the 2026 snapshot — using
the raw-rows cache T13R already banked. NO new capture. Output: the
re-placement census and its delta vs the 2026-snapshot placement; if
placement is stable, the [SS] caveat can be retired by a principal-gated
memo amendment.

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/captures/assessor-parcel-addresses-v1/raw-rows.jsonl.gz
   (457,565 fetched rows, 2006–2026; record sha at close) — the
   as-of-year address source. If the cache is absent or shorter than
   recorded, STOP and report NOT-DONE (no re-fetch under this charge).
2. attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
   sha256 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b
3. attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv
   sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329
4. attribution/analysis/t13r-pin-placement/ outputs per wave-manifest
   (T13R normalization rules + placed set; byte-unchanged, governing)
5. tables/w44_parcels_stage8.csv sha256
   24775f4d6f53cf456fcd1ca8d3d886deca7949f5f6c2b1551b2b424712a907b3

## ANALYSIS (pre-registration)
- analysis/t13g-asofsitus/:
  1. t13g-asof-placement-census.csv: re-run the T13R match census
     (650 token-less wrecking rows) with each permit matched against
     the stage-8 pin's situs address from the tax_year nearest to and
     not after the permit issue year (fallback: earliest available
     tax_year for pre-2006 permits, declared). Same normalization
     rules, same exact-join law, same AMBIGUOUS/UNPLACED handling.
  2. t13g-delta-vs-t13r.csv: per-permit and per-bucket delta —
     placed-both / placed-2026-only / placed-asof-only / unplaced-both,
     with the placed-total delta stated.
  3. t13g-stability-verdict.md: STABLE / DRIFTED verdict with the
     numbers — the input a principal-gated memo amendment would cite to
     retire or retain the [SS] caveat. No memo edit under this charge.
- TEMPORAL LAW: an as-of match uses ONLY situs rows with tax_year ≤
  issue year (nearest first); the fallback rule for pre-2006 issues is
  declared up front and its usage counted; no interpolation, no
  forward-dating. Permits issued before the earliest available tax_year
  are counted in a PRE-SOURCE-ERA class, never force-placed.

## ACCEPTANCE (falsifier each)
- [ ] Independent pass reproduces the as-of census with 0 mismatches.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Census sums reconcile to 650 under the as-of rules; delta rows
      partition the 650 with no gap or double-count. FALSIFIER: a gap.
- [ ] No row placed on a forward-dated situs. FALSIFIER: any placed row
      whose matched tax_year > issue year (outside the declared
      fallback, which is itself counted).

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 70. No new capture; no edit to any parent artifact.

## DEFECT LEDGER
1. The raw cache is single-source provenance: if the live endpoint's
   current data would differ, the cache governs (it is the frozen
   input); a live re-probe is a declared OPEN, never a silent mix.
2. As-of matching cannot recover parcels whose situs row is absent in
   the permit's own era — PRE-SOURCE-ERA rows are a declared
   limitation, not a placement failure to be papered over.
3. T13R normalization tables govern verbatim; any normalization change
   here would make the delta table incomparable — none is permitted.
