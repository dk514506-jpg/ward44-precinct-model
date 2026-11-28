# V2 — PRE-REGISTERED RULE DECLARATION / WRITE-FIRST SKELETON

Charge: `attribution/CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1.md`
Charge sha256: `ab8037a87086f966ce32e5993b29eae5142e141d287eca60752d5c14cb3180cb`
sha16 pin: `ab8037a87086f966` — verified FIRST ACTION — MATCH.

This file is written FIRST, before any counted deliverable. Rules below are
applied as written, never re-tuned. The completion marker is written
only in the close, LAST; it does not appear here.

## Gate (verified before any rule or count)

- 8 frozen-input files sha256-verified: 8/8 MATCH, 0 mismatch (N4 geojson
  + taxpin; B1 by-pin + geojson; n2 axis; e13 reschar; deeds wave1; t13
  year-contrast).
- Dependency guards: N4 parcel-geometry layer GATED (close-N4 present, its
  two outputs pinned above); B1 building-footprint layer GATED (close-B1
  present, its two outputs pinned above, "N4 dependency GATED"). Both gated
  before this seat ran; no partial run.
- Chunk-log (relative frozen input family, NO-FETCH seat):
  `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv` sha256
  `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49`
  recorded at gate; re-measured at close; no ledger touched by this seat.

## Lane / billing (verbatim, as directed)

This seat runs on the opencode lane via OpenRouter, model
openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi
local CLI. Session persisted; usage.costUsd measured from the opencode DB
at close. Cap 60; flash tier.

## Universe

5,133 axis PIN10 from `attribution/analysis/n2-corridor/n2-corridor-axis.csv`
(data rows = skip first caveat line). Every axis PIN10 appears exactly once in
`v2-vacant-parcels.csv` with a declared status; no silent PIN. N4 physical /
collapse dedup is NOT the count universe (axis PIN10 is); B1 and N4 join to
the axis PIN10 with 0 axis pins unmatched.

## Declared ratio (ground coverage)

`footprint_ratio = B1 footprint_area_m2_sum (per pin10) / N4 area_m2 (per
pin10)`, where N4 area_m2 is the sum of the `area_m2` property over all N4
polygon features carrying that pin10 (49 multi-part pins summed, never split).
B1 house convention: footprint projection m² / N4 area m², EPSG:6454,
GROUND-COVERAGE, NOT GFA/parcel; the N4 area field and EPSG are consumed from
the N4 close, never re-derived. No ft²/m² mixing.

PARKING_RATIO_THRESHOLD = 0.05 (5% ground coverage), pre-registered here
before any count. Applied as written; never re-tuned. "Near zero" is read as
ground coverage strictly below this threshold.

## Class-anchored VACANT rule (anchor = EMPTY)

VACANT iff no footprint polygon AND assessor class is in a vacant-compatible
set drawn ONLY from a source measured to carry vacant-land class codes.
Measured: no PA5-S5-A2 vacant-class source is reachable at disk. The only
frozen assessor-class surface, e13, has 21 distinct class values, all
202–297 (residential), with NO 1xx vacant-land class. Therefore the
vacant-compatible set is EMPTY: `no-vacant-class-source`; no PIN is labeled
VACANT; the footprint-absence universe is reported as a PROXY cohort only and
every such PIN is counted, never labeled VACANT. The rule is never weakened
to "footprint absence = vacant".

## Parking rule (anchor = EMPTY; e14 rung retired)

PARKING-SUSPECT iff footprint_ratio < PARKING_RATIO_THRESHOLD AND (class is
parking-indicative per the class census OR e14 parking fields). The e14
"parking fields" rung is RETIRED: e14 is not a frozen input here and was
measured nonblank on 0/1,553 `parking` and 5/1,553 `parkingsf` rows. The e13
class census carries no parking-indicative class (residential 202–297 only).
Therefore the parking anchor is EMPTY: `no-parking-class-source`; no PIN is
labeled PARKING-SUSPECT. The below-threshold cohort is counted, declared as
ratio-only, never labeled. The PARKING-SUSPECT label, wherever it could fire,
carries "proxy (no land-use layer)".

## e13 class-year rule (for the reported class_code column only)

e13 is (pin14, year, card) with years in mixed format (e.g. 1999, 2026.0).
For each pin14 take the row with the greatest numeric year (card order breaks
ties, first card). Map pin14 -> pin10 = first 10 digits. Where several pin14
units share a pin10, the class_code is that of the latest-year row of the
lexicographically smallest pin14. No e13 row => class_code BLANK with reason
`NO-E13-CLASS`; blank is kept blank, never imputed. This column is reported,
not used to manufacture a vacant or parking label (both anchors are EMPTY).

## Precinct rule

precinct = N4 `ward_precinct` of the polygon feature with the greatest
area_m2 for that pin10; ties break to the lexicographically smallest
precinct. 2 straddler PIN10 carry more than one precinct value and are
declared; no geometry identity is used.

## Status assignment (falsifier-safe, one status per axis PIN)

- footprint_n > 0 => `BUILT`.
- footprint_n == 0 => `UNRESOLVED` with reason
  `NO-FOOTPRINT;NO-VACANT-CLASS-SOURCE;FOOTPRINT-ABSENCE-PROXY`
  (anchor EMPTY => not VACANT; parking anchor EMPTY => not PARKING-SUSPECT).
- `VACANT` and `PARKING-SUSPECT` are never assigned under the declared EMPTY
  anchors; a footprint-absent non-vacant-class PIN is never labeled VACANT.

## Demolition-band cross-tab (frozen inputs 5–6 only)

teardown-lot cohort = axis pin10s with a wrecking placement in
`deeds-parcels-wave1.csv` (frozen input 5) that are labeled VACANT in
`v2-vacant-parcels.csv`; band years from `t13-year-contrast.csv` (frozen
input 6). Inputs 5–6 are frozen (shas verified), so the clause is computed:
the cohort is EMPTY (0) because VACANT is EMPTY; counted, no causal language.
Both sources are used exactly as frozen; no other demolition source is read.

## Planned artifacts (skeleton)

- `v2-rule-declaration.md` — this file (written first, byte-stable).
- `v2-class-census.csv` — class census from frozen e13 (vacant/parking membership).
- `v2-vacant-parcels.csv` — 5,133 rows, one status per axis PIN.
- `v2-parking-parcels.csv` — 5,133 rows, ratio + declared flag, anchor EMPTY.
- `v2-summary.md` — ward/corridor/precinct counts + demolition cross-tab + OPEN.
- `build_v2_vacant_land.py` — deterministic stdlib build; two re-runs identical.
- `verify_v2_vacant_land.py` — independent stdlib verifier (no build import).
- `close-V2-vacant-land.md` — close + metering + usage.costUsd + marker LAST.

## OPEN (named, never fabricated here)

- No vacant-land class source reachable (PA5-S5-A2); no parking class source.
- e14 parking fields retired (not frozen; effectively empty).
- No land-use / improvement / market layer; parking-suspect is a proxy only.
- e19 per-PIN condition onsets: no artifact at disk; named secondary view,
  not computed; only the aggregate `e19_transitions_n` column exists in input 6.
- Footprint vintage gaps (defect 1): missing footprint on a built-class parcel
  is a layer artifact; residual ambiguity counted.
- Vacant-class tax status can lag actual use (defect 3); cross-tab with e19
  is OPEN, not computed.
- No causal, use-improvement, or market judgments anywhere.
