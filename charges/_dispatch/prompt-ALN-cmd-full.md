EXECUTE THE FOLLOWING CHARGE VERBATIM. It is your binding work
instruction — execute it now with your tools. It is not a document to
summarize or review, and there is no human to ask: if any point is
unclear, make the reasonable interpretation and proceed. Your final
reply must be only the completion receipt line the charge names.

Working directory: every action runs from /home/greenknight/ward44-model;
all paths in the charge are repo-relative to that root. Python:
/home/greenknight/miniconda/bin/python (geopandas/shapely/matplotlib
installed). Batched shell commands per turn; write-first skeleton for
the close file, append sections, completion marker last. Cost metering:
session persisted; record turns and usage in the close.

CHARGE-BEGIN

---
charge_id: CHARGE-ALIGN-CORNER-RESIDUAL-v1
issued_by: Silvey (orchestrator)
authority: principal order 2026-11-29, verbatim "Yes lets do #2 first" (#2 =
  ALIGNMENT DIAGNOSIS from HANDOFF-2026-11-23 open item 2) — perform-order,
  author + dispatch same turn per standing exception
status: DISPATCHED 2026-11-29 (principal order above)
model: cmd lane (GOAT billing), deepseek/deepseek-v4.1-flash, --max-turns 35 —
  lane CORRECTED per principal correction 2026-11-29 ("cmd via goat plan I
  hope!"); the initially-staged opencode/hy4-flash line is superseded and no
  opencode seat was ever fired (one warmup probe killed before any charge read)
deliverable_dir: /home/greenknight/ward44-model/map-fabric/alignment/
---

# CHARGE — Corner-residual alignment diagnosis (map lane)

## OBJECTIVE

Discriminate two named hypotheses for the observed streets/lots-vs-precincts
misalignment, by MEASURED residuals — no verdict without numbers:

- **H-A (vintage drift):** the parcel layer is a 2021 snapshot
  (P1-parcels-2021); precinct boundaries were remapped in 2022. Residuals
  concentrate on recut edges (W44 pct 4/8 in M2) and vanish elsewhere.
  Decisive contrast: at recut edges, parcel corners should align to the
  M3 LEGACY (2013-22) lines and NOT to M2 (2025).
- **H-B (systematic offset):** a precision/transformation offset between
  layers. Predicts a ward-wide systematic residual VECTOR
  (translation/rotation-dominated), uniform across recut and non-recut
  edges. (Gross CRS mismatch is already ruled out: all layers declare
  CRS84/4326 — recorded 2026-11-29.)

Also report, without interpreting: parcel-corner residual to nearest OSM
street centerline is NOT a coincidence test (parcels are setback from
centerlines by design) — carry it only as a magnitude reference if needed;
do NOT build an H-B verdict on it.

## FROZEN INPUTS (sha256 measured 2026-11-29, NO-FETCH lane — disk only)

| input | sha256 |
|---|---|
| raw/stage-8/P1-parcels-2021-ward.geojson (5,230 features, EPSG:4326) | ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74 |
| verified/stage-1/M2-precincts-2025.zip (shapefile inside) | 32eb5cfd5709902e84ae20339d4c5929865175ec48bee31d0d33068e820628fd |
| verified/stage-1/M1-precincts-2023-2024.zip | 989f6930ae4fed30e51b2eae6401be35dcdb15d0485f00e40f090b969ec4b873 |
| verified/stage-1/M3-precincts-2013-2022-LEGACY.zip | 6059cfda3bd81d8ddd0a817ae323c0712a6ddc78087e323db2466ff863e4b31d |
| raw/stage-8/P2-osm-streets-ward.geojson | f38fe25a6c8325cf7174c0a79eaeadeb7697a57193cf435cc0715cf61ab15e51 |
| verified/stage-1/M4-ward44-boundary.geojson | cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56 |

FIRST ACTION: sha256sum all six, record verbatim, STOP on any mismatch.

## METHOD

1. Unzip M1/M2/M3 to the deliverable dir (gitignored scratch subdirs ok).
2. Working CRS: EPSG:26916 (Illinois East State Plane, meters) for ALL
   residual computation. Declare the transform; work in meters only.
3. Corner set: extract ALL parcel polygon vertices (P1); dedupe coincident
   points; keep corners within 30 m of any M2 precinct boundary segment.
   Print the corner count (must be ≥ 1,000 — else STOP and report the
   count, do not relax the buffer silently).
4. For each corner × each precinct generation (M2, M1, M3): residual =
   distance to that generation's nearest precinct boundary segment
   (shapely distance to the boundary geometry of the ward's 21 precincts;
   do not snap to vertices only).
5. Stratify every corner: RECUT-EDGE (near pct-4 or pct-8 M2 boundary),
   NON-RECUT-EDGE, INTERIOR-AWAY (near no M2 edge).
6. Deliverable table: corner_id, pin10 (if P1 carries it), x, y (26916),
   residual_m per generation, stratum, nearest_precinct.
7. Stats block (all printed in close): per-stratum n / median / p90 /
   max residual per generation; mean residual VECTOR (dx, dy, magnitude)
   per stratum per generation (the translation test: mean-vector magnitude
   vs mean distance — ratio > 0.5 = systematic offset signal); per-precinct
   median residual under M2.

## ACCEPTANCE (each with its falsifier)

- F1: corner count printed, ≥ 1,000, census reproducible by re-run.
- F2: stats block printed per stratum × generation — no derived claim in
  the close that is not in the table.
- F3: H-A/H-B/neither verdict is RULE-BASED and printed: state which rule
  fired (recut-vs-non-recut contrast ≥ 3× median at M2 + M3-alignment at
  recut edges = H-A; mean-vector ratio > 0.5 uniform across strata = H-B;
  both = report both, ranked). A verdict sentence without its rule numbers
  is an authoring defect.
- F4: ONE diagnostic plate (3600×2400 PNG): zoomed corner views (≥ 3
  panels: one recut edge, one non-recut edge, one ward-wide residual map),
  parcels vs M2 vs M3 lines, residuals colored. Vision-check the plate
  yourself before close (legend legible, panels labeled).
- F5: determinism — two builds byte-identical (canonical ordering by
  corner_id; PNG metadata suppressed per standing pins).

## DELIVERABLES

- map-fabric/alignment/corner-residuals.csv (the table)
- map-fabric/alignment/residual-stats.csv (the stats block, machine-readable)
- map-fabric/alignment/plate-alignment.png
- map-fabric/alignment/close-alignment.md (method, shas, stats, verdict,
  metering; write-first, marker last)

## DEFECT LEDGER

1. P1 parcel vertices are corner approximations of curved features where
   they exist — ACCEPTED ( Cook County parcels are polygonal; any curvature
   error is uniform across the three generation contrasts and cannot
   manufacture the stratified pattern).
2. If the M3 zip's precinct ids do not join cleanly to M2 ids for the
   recut contrast, report the join census and run the contrast on the
   GEOGRAPHIC intersection of precinct polygons (name the pct labels from
   the master table, not fuzzy ids) — declare, never backfill.

## NON-GOALS

No fix, no re-render, no production map, no source re-fetch. Diagnosis
only — the production-run charge is separately gated on this verdict.

CHARGE-END

When map-fabric/alignment/close-alignment.md exists, complete, with its completion marker as the final line, reply with the single line DONE-ALN and stop.
