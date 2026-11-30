# CLOSE — Alignment diagnosis (corner-residual overlay), LABELED RESCUE

**RESCUE LABEL:** authored by the ORCHESTRATOR, not a seat. Both dispatched
seats died by turn-cap AFTER completing all substance (seat 1: residuals +
stats + summary + plate; continuation: translation test + plate re-render)
and BEFORE writing this close. Per the no-third-spin rule, the gate completes
the interrupted documentation/verification leg; the adjudication below is
ruled from the seats' own printed evidence, verified at disk by the gate.

Charge: `map-fabric/CHARGE-ALIGN-CORNER-RESIDUAL-v1.md` (+ continuation
`map-fabric/CHARGE-ALN-CONTINUATION-v1.md`). Authority: principal order
2026-11-29 "Yes lets do #2 first"; lane cmd/GOAT deepseek-v4.1-flash per
principal correction.

## Frozen inputs — sha256 verified verbatim at FIRST ACTION by seat 1 and re-verified by the gate

| input | sha256 |
|---|---|
| raw/stage-8/P1-parcels-2021-ward.geojson | ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74 |
| verified/stage-1/M2-precincts-2025.zip | 32eb5cfd5709902e84ae20339d4c5929865175ec48bee31d0d33068e820628fd |
| verified/stage-1/M1-precincts-2023-2024.zip | 989f6930ae4fed30e51b2eae6401be35dcdb15d0485f00e40f090b969ec4b873 |
| verified/stage-1/M3-precincts-2013-2022-LEGACY.zip | 6059cfda3bd81d8ddd0a817ae323c0712a6ddc78087e323db2466ff863e4b31d |
| raw/stage-8/P2-osm-streets-ward.geojson | f38fe25a6c8325cf7174c0a79eaeadeb7697a57193cf435cc0715cf61ab15e51 |
| verified/stage-1/M4-ward44-boundary.geojson | cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56 |

## Completed units (verified at disk)

- `corner-residuals.csv` — 4,907 corners (39,875 raw vertices / 21,630
  unique; corner set = within 30 m of M2 net), canonical by corner_id.
- `residual-stats.csv` — 12-cell stratum × generation cross-product.
- `plate-alignment.png` — 3 panels, vision-checked by the gate (below).
- `_scratch/summary.json` — seat 1's own rule engine (A1/A2/HA/HB).
- `_scratch/translation_test.json` — continuation's independent shift search.

## Determinism (gate-executed)

Re-run of `build_alignment.py` copied to scratch with ONLY the output path
patched and the M1/M2/M3 input structure replicated: **corner-residuals.csv
and residual-stats.csv BYTE-IDENTICAL**; script-internal P1 sha matches the
frozen sha. (First naive attempt failed on CWD-relative input resolution —
the known lesson, not a defect of the build.)

## Vision (gate-executed on plate-alignment.png)

Panels legible and accurate; recut-edge window shows M3 (red) hugging
parcel corners (median 0.7 m in-window) with M2 offset away; ward-wide
residuals scatter in mixed directions (no uniform lean); no rendering
defects. One cosmetic typo in a panel title ("all-recuv" → "all-recut")
— declared, not fixed (no third seat for one character).

## Adjudication — both readings, rule by pinned mechanism

**H-B (systematic transformation offset): REJECTED on evidence.**
- Mean residual VECTOR ratio ≤ 0.23 in every stratum × generation
  (ALL|M2 = 0.032) — no coherent translation/rotation direction.
- Independent brute-force shift search (continuation): best shift
  (1 m, −3 m) improves mean residual by **0.65%** — nothing to shift away.
- CRS declarations uniform (CRS84) — gate-recorded before dispatch.
Reading: the offset is NOT in the coordinate frames.

**H-A (vintage drift at recut edges): the rule letter does NOT fire; a
real vintage OBSERVATION exists but is window-sensitive.**
- Rule letter: A1 (recut M2 median ≥ 3× non-recut M2 median) = **False**
  (4.96 m vs 9.98 m — inverted direction from the charge's prediction);
  A2 (M3-legacy aligns better than M2 at recut edges) = **True**
  (1.46 m vs 4.96 m on the 643-corner RECUT-EDGE stratum; in the plate's
  recut window 0.7 m vs 4.0 m). HA = A1 AND A2 = False → H-A does not
  fire as written.
- Reading A (vintage component, narrow): the pct-8 recut edge is the one
  place where the legacy lines sit materially closer to 2021 parcels —
  consistent with the recut having moved lines off their parcel-drawn
  base there (recut-net length 387.7 m).
- Reading B (window artifact): the corridor-level subset (n=127) shows
  med M3 9.20 vs med M2 9.55 — nearly no contrast. The M3 advantage is
  concentrated in the broad stratum and vanishes on the narrow corridor;
  treat the vintage observation as SUGGESTIVE, not established.
- Declared: the F3 rule's predicted direction was the charge's own
  authoring error (AUTHORING DEFECT 3 below) — the evidence was scored
  against the mechanism's intent, not the erroneous letter.

**The dominant structural fact (neither hypothesis's headline):**
non-recut-edge median residual is **~10 m, uniform, and directionless**
under BOTH M1 and M2 (identical to the decimal — the two current
generations are effectively one geometry), and per-precinct medians are
9.9–12.3 m everywhere except pct 8 (4.57 m) and pct 3 (5.62 m). The
parcel-corner → OSM street-centerline median distance is ALSO 9.98 m —
the same magnitude. This is a **layer-base convention gap**: the city's
precinct polygon layer is not drawn on parcel-corner vertices; both it
and the street network sit ~10 m off parcel corners in a reproducible,
directionless way. It is a render-precision property of the SOURCE
LAYERS, not drift introduced by our pipeline.

## Verdict

**NEITHER fires as written** (H-B rejected; H-A does not meet its rule),
with two DECLARED observations carried for the principal:
1. A suggestive vintage component at the pct-4/8 recut edges (M3 closer
   to 2021 parcels; window-sensitive, not established).
2. A uniform ~10 m directionless base-convention offset between the
   parcel layer and the current-generation precinct layer, ward-wide.

**Operational consequence for the production map run:** PROCEED. The
offset is a property of the public source layers, not our pipeline;
at production render scales (ward-wide and precinct plates) a ~10 m
base offset is sub-pixel to marginal; the map fabric and parcel-master
need NO rebuild. One carried caveat: any FUTURE product that asserts
parcel-corner-precise precinct overlays (e.g. door-to-door parcel-level
targeting) should state the ~10 m source-layer precision limit.

## Metering

| seat | lane | cost (transcript-summed, cmd/GOAT) |
|---|---|---|
| ALN (cap 35, cap-killed after substance) | cmd deepseek-v4.1-flash | $0.046416 |
| ALNc continuation (cap 12, cap-killed before close) | cmd deepseek-v4.1-flash | $0.020113 |
| **total (measured)** | | **$0.066529** |

## Defect ledger

1. Seat 1 cap-death at turn 35 (substance complete, close missing) —
   resolved by continuation; turn-cap sized below the work for a
   render-heavy diagnosis (ACCEPTED, cap economics standing lesson).
2. Continuation cap-death at turn 12 (close + determinism missing) —
   two same-shape deaths → orchestrator labeled rescue per no-third-spin.
3. AUTHORING DEFECT (charge, this file's author): F3's H-A rule encoded
   the predicted contrast direction backwards (predicted recut residuals
   LARGER under M2; the vintage mechanism actually implies recut edges
   where M3 aligns better). Evidence scored against mechanism intent;
   letter mismatch declared.
4. Cosmetic: plate panel-(a) title typo "all-recuv" — declared, unfixed.
5. Window-sensitivity of the recet M3 contrast (stratum n=643 vs corridor
   n=127 give different contrasts) — declared above; any future
   vintage claim must pre-register its window.

DONE-ALN
