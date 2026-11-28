# G1 boundary-vintage handling — ERA-SPLIT record

Charge: `CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1.md`. Frozen boundary input
`M4-ward44-boundary.geojson` sha256 cccea265…6029ff56 (verified FIRST ACTION);
frozen 2010+ BG anchor `e22-blockgroup-panel.csv` sha256 1c9dc8fc…389f52d9
(verified FIRST ACTION). Rule reference: PA5-S2-A3 as cited by the charge.

## Declaration

ERA-SPLIT panels are used. NO tract crosswalk is applied. At probe time no
published tract crosswalk was resolved on the allowed host ladder; the
crosswalk rung is therefore EMPTY (unreachable), and the charge's alternative
— era-split panels — is selected and pinned before bulk. No era or level is
silently spliced; every panel row carries `geography_level` (TRACT for 1990/
2000, BLOCK-GROUP for 2010/2020/ACS) and `year`/`vintage` labels.

## Pinned geoid sets and grain

| era | source vintage | grain | geoid set | count |
|---|---|---|---|---|
| 1990 | 1990 decennial (unreachable) | TRACT | M4 ward-44 11-digit tract list | 23 |
| 2000 | 2000 dec SF1 + SF3 | TRACT | same 11-digit tract list (API uses 4-digit code) | 23 |
| 2010 | 2010 dec SF1 | BLOCK-GROUP | e22 `WARD44_ONLY`/`INCLUDING_APPROX` 12-digit set | 51 |
| 2020 | 2020 dec PL 94-171 | BLOCK-GROUP | same e22 12-digit set | 51 |
| ACS 2019 / 2024 | ACS 5-year | BLOCK-GROUP | same e22 12-digit set | 51 each |

The 23-tract ward-44 list is the stage-4 geometry-correct set (M4, not the
stale M5 ward tag), cross-checked against the 23 tracts present in the e22
ward-44 BG set. The 51-BG list is the exact `WARD44_ONLY` `INCLUDING_APPROX`
slice of frozen input 2 — 51 rows, 0 widening.

## Code-derivation rule (naming only, not a boundary claim)

- 2000 API tract code = 11-digit tract `[5:9]` (e.g. 17031060400 → `0604`);
  2020/2010/ACS API tract clause = `[5:11]` (`060400`). This is a published
  code-format difference, not a boundary equivalence.
- 12-digit BG geoid = state(2) + county(3) + tract(6) + BG(1), reconstructed
  from the API's `state`/`county`/`tract`/`block group` fields and intersected
  with the pinned BG set. 2 out-of-ward BG rows per BG source were excluded
  by that intersection (never written to the panel).
- Tracts 17031831900/17031832000 return HTTP 204 at 2000 codes `8319`/`8320`:
  their 2000 cells are `EMPTY:unreachable-2000-tract-code-204`, not mapped to
  any other tract.

## Crosswalk verdict

No crosswalk row was manufactured. Boundary-vintage differences are carried
as separate era panels keyed by each era's own published GEOID. A pinned
geography absent in a source vintage is `EMPTY:geography-absent-in-vintage`.
Zero such absences occurred for the pinned BG set; the 2 excluded rows were
out-of-ward BGs returned by a tract-scoped query, removed by the pinned-set
intersection. No tract-level aggregation above published grain was performed.
