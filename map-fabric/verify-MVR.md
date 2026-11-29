# MVR verification close — ward-fabric layer

Seat: MVR (independent verifier). Charge: `map-fabric/CHARGE-MAP-WARD-FABRIC-v1.md`.
Lane/billing (verbatim): **opencode lane via OpenRouter, model tencent/hy4-flash
(principal-named 2026-11-29; DB model field is billing truth).**
NO-FETCH observed: all derivations from disk only; no network call made. Cap 80
observed (metering below, far under cap). Write-first, marker last: this close is
written before the `DONE-MVR` marker reply.

## Taint receipt

| item | value |
|---|---|
| Charge sha256, FIRST ACTION (verbatim) | `ec5270f0f04b106866ca99799abf220086e1913b73ece57f9d898996086822b5` |
| Blind re-derivation completed (UTC) | `2026-11-29T04:08:28.320978+00:00` |
| First `parcel-master.csv` read (UTC) | `2026-11-29T04:08:42Z` |
| Gap (derivation strictly precedes master) | ~14 s, correct ordering |
| Blind inputs hashed at derivation | class_translation.csv `5632f889…`, w44_parcels_stage8.csv `24775f4d…`, n4-parcels-ward44.geojson `2cbdd23d…`, b1-footprints-ward44.geojson `26d77ebf…` |
| Blind rule source | FOLDED AMENDMENTS B2/B3 + `tables/class_translation.csv` only |
| Master opened only after derivation | yes; full artifacts read after `04:08:42Z` |

The blind derivation classified the sample from RAW sources (stage8, N4, b1,
dictionary) with **no master read**. Blind result JSON (with its own timestamp)
is preserved; `verify_fabric.py` consumes it via `MVR_BLIND_RESULT`.

## Re-derivation results

Rules re-derived independently: 54 official CCAO classes / 8 buckets from
`class_translation.csv`; signal precedence numeric `unit_count` > class bucket >
footprint stories/area; bands `single family|duplex|three-flat|4-6|7-12|13-30|
31-50|51+|UNKNOWN`; count ladder 1/2/3/4-6/7-12/13-30/31-50/≥51; designation
buckets (condominium/business/institutional) are not rental bands; third-signal
stories ladder 1→single family, 2→duplex, 3→three-flat, 4-6→4-6, ≥7→UNKNOWN.

- Full 5,230-row re-derivation from RAW vs delivered master: **0 disagreements**
  on `(unit_band, band_source)` and on collision tagging.
- 200-parcel stratified sample across **14 `band × band_source` cells**:
  **200/200 exact agreement** (seed 4412202601 in the blind run; seed 44 in the
  reproducible check script). Cells: `13-30|count, 31-50|count, 4-6|count,
  4-6|footprint-inferred, 51+|count, 7-12|count, UNKNOWN|UNKNOWN, UNKNOWN|class,
  duplex|count, duplex|footprint-inferred, single family|class,
  single family|footprint-inferred, three-flat|count, three-flat|footprint-inferred`.
- Blind derivation (pre-master) found 12 count/class cells and **1,044 count-vs-class
  collisions**, exactly the defect-2 population; the 2 footprint-inferred cells
  plus `UNKNOWN|class` account for the delivered 14-cell table.

## Reconciliation table (recomputed independently)

| figure | recomputed | expected | match |
|---|---|---|---|
| Master rows / distinct pin10 | 5,230 / 5,137 | 5,230 / 5,137 | yes |
| Duplicate pin10 values / excess polygons | 49 / 93 | 49 / 93 | yes |
| UNKNOWN band | 1,692 (32.4%) | 1,692 (32.4%) | yes |
| unit_count zero / blank / zero-or-blank | 4,029 / 157 / 4,186 (80.0%) | 4,186 (80.0%) | yes |
| e15 data rows (B10) / geocoded | 8,713 / 8,710 | 8,713 | yes |
| 2020+ slice rows / nonzero-fine | 539 / 191 | 539 / 191 | yes |
| Violations join address / pip / unmatched | 211 / 227 / 101 | 211 / 227 / 101 | yes |
| Fine totals: matched / all | 324,130.0 / 388,465.0 | 324,130.0 / 388,465.0 | yes |
| Assessment-UNKNOWN | 395 (7.6%) | 395 (7.6%) | yes |
| Designations business / condominium / institutional / school | 719 / 1,044 / 244 / 1 | 719 / 1,044 / 244 / 1 | yes |
| Band source class / count / footprint-inferred / UNKNOWN | 2,547 / 1,044 / 1,445 / 194 | 14-cell table | yes |
| Precinct join rate | 100% | 100% | yes |

## Determinism

`build_msd.py` re-run; byte-identical (sha256) to the delivered baseline for all
**13 artifacts**: parcel-master, pin10-collision register, violations join detail,
violations unmatched, parceltype cross-tab, unit-count census, unknown-by-band-source,
build log, and all five plates. Re-run rc=0, mismatches=[].

## B1–B12 clause table

| clause | requirement | evidence | verdict |
|---|---|---|---|
| B1 | row-per-polygon 5,230; 49-pin10 register / 93 excess; precinct 100% | 5,230 unique `poly_id`; register 49 rows; 5,137 distinct pin10; 100% precinct | PASS |
| B2 | class→band from dictionary; bucket resolution; count>class>footprint; collisions logged | 54 classes/8 buckets; exact 5,230 re-derivation 0 disagreements; 1,092 collision rows (1,044 count-vs-class + 49 class-field − 1 overlap) | PASS (see defect 2) |
| B3 | band_source every row; UNKNOWN honest; per-band/source table | all rows sourced; 14-cell table; UNKNOWN 1,692 (32.4%) | PASS |
| B4 | address exact-match then PIP; method per row; unmatched listed | 211 address / 227 pip / 101 unmatched; unmatched file 101 rows | PASS |
| B5 | open-case dispositions; fine_total = imposed+admin; 539/191 | 0 open-case mismatches; 324,130.0 / 388,465.0; 539 rows, 191 nonzero | PASS |
| B6 | no CRS in n4/b1; bbox acceptance; explicit CRS strings in outputs | n4 40,186 coords / b1 66,594 coords, 0 out of bbox; no CRS member; streets `crs_string=EPSG:4326 (WGS84 lon/lat; OGC:CRS84 axis order)`, `crs` name CRS84; distances in EPSG:32616 | PASS |
| B7 | per-band × per-source UNKNOWN table; 4,029 zero, 157 blank, 4,186 (80.0%) | 14-cell table; census 4,029/157/4,186 | PASS |
| B8 | school via name/address match; ∅ is GAP | 1 school row (Hawthorne, `3319 N CLIFTON AVE`) with evidence string; no invented band | PASS |
| B9 | business = commercial_mixed (19 classes); proximity dropped | 719 business rows, all commercial_mixed bucket; no proximity field | PASS |
| B10 | e15 = 8,713 data rows (header corrected) | 8,713 | PASS |
| B11 | assessed_value 395 zero/blank → assessment-UNKNOWN, no imputation | 395; raw↔master pin sets equal | PASS |
| B12 | footprint vintage ~2015 stamped on every inferred band | 1,445 footprint-inferred rows, all stamped `syp8-uezg ~2015; height column ABSENT` | PASS |

Geometry extras: nearest-street spot-check 12/12 independent recomputations match
master name/type/distance; all 5,230 polygons `geometry_valid=1`.

## Defect-2 assessment (interpretation point)

Population: **1,044 rows** (1,040 condominium + 4 institutional) carry a
count-derived rental band while their designation flag is set; all 1,044 are
collision-tagged (`count-vs-class:condominium` 1,040,
`count-vs-class:institutional_exempt` 4).

Does the written precedence SUPPORT the count-first reading? **Only on the bare
precedence sentence.** B2/B3 states `unit_count (numeric) > official class
bucket > footprint stories/area`, which the builder applied literally to every
row. But the same amendment explicitly rules `condominium → designation
"condominium" (NOT a rental band)`, `institutional_exempt → institutional`,
and adopts the TE4 correction that rejected pattern-guessed bands on 48.2% of
parcels. A precedence order among *signals* does not license manufacturing a
rental band for a *designation* class; count-first here reproduces the very
error TE4 rejected. Weight of authority therefore favors bucket-first for
designation rows: `unit_band=UNKNOWN` as a designation (not a rented band), with
`condominium=1`/`institutional=1` retained. Verdict for MNJ: **SOUND-WITH-
AMENDMENTS** on this clause — the literal reading is defensible but not the
charge's evident intent; do NOT rebuild (per brief).

Is the alternate reproducible? **Yes.** The delivered `signal_collision` tag
names the colliding class and sits on exactly the affected rows; combined with
`class_code`, `class_bucket`, `condominium`, `institutional`, and `unit_count`
columns, a downstream seat can deterministically reassign those 1,044 rows to
the bucket-first outcome without re-deriving from RAW. The collision tag is the
audit hook that makes defect 2 reversible.

## Metering block

| field | value |
|---|---|
| session title | `SEAT-MVR-or` |
| session_id | `ses_dda83fcc5ffeSWxfuZEJzATQCR` |
| `usage.costUsd` (from opencode DB `session.cost`, billing truth) | `0.0113885605` USD at close-capture |
| DB model field (verbatim) | `{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}` |
| tokens in / out / reasoning / cache-read / cache-write | 74,764 / 15,278 / 15,890 / 2,130,688 / 0 |
| source | `~/.local/share/opencode/opencode.db`, read-only query |
| cap | 80 — not approached |

Note: `usage.costUsd` is not a literal DB column; it is reported from
`session.cost`, consistent with the lane's billing convention. Cost is live and
may advance between close-capture and final marker.

## Verdict

Independent verification: **SOUND-WITH-AMENDMENTS** — all executed artifacts are
deterministic and all measured figures reconcile; the single interpretation
defect (count-first rental bands on 1,044 designation rows) is tagged and
reproducibly reversible but should be bucket-first per the charge's intent.

Machine-readable results: `map-fabric/mvr-verify-results.json` (30/30 checks
PASS). Script: `map-fabric/verify_fabric.py`.

DONE-MVR
