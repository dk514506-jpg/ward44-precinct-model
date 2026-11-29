# Verdict — Seat MNJ (adjudicator, ward-fabric layer)

Charge: `map-fabric/CHARGE-MAP-WARD-FABRIC-v1.md`
Charge sha256 (FIRST ACTION, verbatim): `ec5270f0f04b106866ca99799abf220086e1913b73ece57f9d898996086822b5`

## Dependency guard (verified before any adjudication)

- `map-fabric/verify-MVR.md` exists, complete, marker `DONE-MVR` present at line 145. PASS.
- `map-fabric/streets-v1/close-MCA.md` exists, complete, marker `DONE-MCA` present. PASS.
- `map-fabric/close-MSD.md` exists, complete, marker `DONE-MSD` present. PASS.
- NO-FETCH observed across all upstream seats (disk-only derivations; single bounded streets capture under approved source S1 `pr57-gg9e`). PASS.

## Lane / billing (verbatim)

- opencode lane via OpenRouter, model nvidia/nemotron-3.5-super-vl (charge pin; DB model field is billing truth).
- Session title: `SEAT-MNJ-or`; session id `ses_dd6493accffeVyRMLOfGNEPqof`.
- `usage.costUsd` (opencode DB `session.cost`, billing truth): `0.00831542` USD.
- DB model field (verbatim): `{"id":"nvidia/nemotron-3.5-super-vl","providerID":"openrouter","variant":"default"}`.
- Tokens: input 29,556 / output 792 / reasoning 1,242 / cache_read 148,336 / cache_write 0.
- Cap 60 — not approached.

## §TASKS MNJ — Adjudication findings

### 1. Completeness vs the charge spec

Every deliverable in §OBJECTIVE and §FOLDED AMENDMENTS B1–B12 is present and evidenced on disk.

| §OBJECTIVE deliverable | Evidence | Status |
|---|---|---|
| Integrated ward-fabric model: every parcel + footprint, keyed to precinct | `parcel-master.csv` 5,230 rows × 47 cols; precinct join 100% (21 precincts) | Present |
| Unit-band classification (8 bands + UNKNOWN) | `unit_band` on every row; `band_source` on every row | Present |
| Three overlays: property value, tax assessment, code violations since 2020 | `assessed_value` + `assessment_unknown`; `fine_total`/`viol_open_case` per PIN; deed consideration corridor-subset | Present |
| Missing base layers: streets, school parcels, business parcels | `streets-v1/streets.geojson` (767 features); school yield 1 (Hawthorne); business 719 | Present |
| Rendered map product | 5 plates at 3600×2400, 200 dpi in `exports/plates/` | Present |
| Parcel-master table joinable on pin10/precinct | `poly_id` grain; pin10-collision register for 49 dups | Present |

| §FOLDED AMENDMENT B1–B12 | MVR clause-table verdict | MNJ confirmation |
|---|---|---|
| B1 — 5,230 row-per-polygon; 49-pin10 register / 93 excess; precinct 100% | PASS | Confirmed: 5,230 `poly_id`; register 49 rows; 5,137 distinct pin10; 100% precinct |
| B2 — class→band from dictionary (54 classes/8 buckets); bucket→band; count>class>footprint; collisions logged | PASS | Confirmed: 0 disagreements on full 5,230 re-derivation; `signal_collision` tag on 1,092 rows |
| B3 — band_source every row; UNKNOWN honest; per-band/source table | PASS | Confirmed: 4 legal source values; 14-cell table |
| B4 — address match then PIP; method per row; unmatched listed | PASS | Confirmed: 211 address / 227 PIP / 101 unmatched; unmatched file present |
| B5 — open-case dispositions; fine_total = imposed+admin; 539/191 | PASS | Confirmed: 324,130.0 matched / 388,465.0 all; 539 rows, 191 nonzero |
| B6 — no CRS in n4/b1; bbox acceptance; explicit CRS strings in outputs | PASS | Confirmed: 0 out-of-bbox coords; `EPSG:4326` string written; nearest-street 12/12 |
| B7 — per-band × per-source UNKNOWN table; 4,029 zero / 157 blank / 4,186 (80.0%) | PASS | Confirmed: census matches exactly |
| B8 — school via name/address match; ∅ is GAP | PASS | Confirmed: 1 school (Hawthorne, pin10 `1420415018`); no invented band |
| B9 — business = commercial_mixed (19 classes); proximity dropped | PASS | Confirmed: 719 business rows; no proximity field |
| B10 — e15 = 8,713 data rows (header corrected) | PASS | Confirmed: 8,713 data rows |
| B11 — assessed_value 395 zero/blank → assessment-UNKNOWN, no imputation | PASS | Confirmed: 395 (7.6%); raw↔master pin sets equal |
| B12 — footprint vintage ~2015 stamped on every inferred band | PASS | Confirmed: 1,445 footprint-inferred rows, all stamped `syp8-uezg ~2015; height column ABSENT` |

### 2. Honesty of GAP lines and UNKNOWN reporting

| GAP / UNKNOWN item | Reported figure | Reconciled | Status |
|---|---|---|---|
| UNKNOWN band | 1,692 / 5,230 = 32.4% | MVR recompute 1,692 (32.4%) match | Honest |
| unit_count zero / blank / zero-or-blank | 4,029 / 157 / 4,186 = 80.0% | MVR recompute 4,029/157/4,186 match | Honest |
| UNMATCHED violations (2020+) | 101 rows listed | `violations-unmatched-2020p.csv` 101 rows; never dropped or guessed | Honest |
| Citywide FMV | Declared GAP (deed data corridor-subset only; 198 pin10s / 201 polygon rows) | Charge defect 2; no imputation | Declared GAP |
| School yield | 1 (Hawthorne, address+name match; ∅ would have been legal) | MVR designation count school=1 | Declared yield |
| Assessment-UNKNOWN | 395 (7.6%) | MVR recompute 395 match | Honest, never imputed |

All GAP lines are declared, not hidden. No band value is invented. No imputation anywhere.

### 3. QA fold blocking set B1–B12

All twelve blocking clauses are satisfied per the MVR B1–B12 clause table (all PASS) and independently confirmed above. The fold record `map-fabric/reviews/FOLD-MAP-FABRIC-QA.md` (ratified 2026-11-29) is consistent with the delivered artifacts.

### 4. Defect-2 assessment (bucket-first vs count-first) — MVR weighing, concurred

Population: 1,044 rows (1,040 condominium + 4 institutional_exempt) carry a count-derived rental band while their designation flag (`condominium=1` / `institutional=1`) is set; all 1,044 are collision-tagged (`count-vs-class:condominium` 1,040, `count-vs-class:institutional_exempt` 4).

Does the written precedence support count-first? Only on the bare precedence sentence. B2/B3 states `unit_count (numeric) > official class bucket > footprint stories/area`, which the builder applied literally. But the same amendment explicitly rules `condominium → designation "condominium" (NOT a rental band)`, `institutional_exempt → institutional`, and adopts the TE4 correction rejecting pattern-guessed bands on 48.2% of parcels. A precedence order among *signals* does not license manufacturing a rental band for a *designation* class; count-first here reproduces the very error TE4 rejected.

Weight of authority therefore favors **bucket-first** for designation rows: `unit_band=UNKNOWN` as a designation (not a rental band), with `condominium=1` / `institutional=1` retained.

The alternate is reproducible: the `signal_collision` tag names the colliding class and sits on exactly the affected rows; combined with `class_code`, `class_bucket`, `condominium`, `institutional`, and `unit_count` columns, a downstream seat can deterministically reassign those 1,044 rows to the bucket-first outcome without re-deriving from RAW. The collision tag is the audit hook that makes defect 2 reversible.

## RECOMMENDED-AMENDMENT (principal-ratification item)

**unit_band=UNKNOWN on the 1,044 collision-tagged designation rows** (1,040 `count-vs-class:condominium`, 4 `count-vs-class:institutional_exempt`), designation flags (`condominium`, `institutional`) retained. The artifact itself is **NOT rebuilt** unless the principal orders it; the amendment stands as a principal-ratification item per the brief.

## Verdict

**SOUND-WITH-AMENDMENTS**

All executed artifacts are deterministic (13/13 byte-identical rebuild; `mvr-verify-results.json` 30/30 PASS; `verify_msd.py` 29/29 PASS). All measured figures reconcile. The single interpretation defect (count-first rental bands on 1,044 designation rows) is tagged, reproducibly reversible, and should be bucket-first per the charge's evident intent. Blocking set B1–B12 fully satisfied. No blocking set remains unsatisfied; nothing is hidden; no GAP line is dishonest.

Metering within cap 60 (costUsd 0.00831542, session `SEAT-MNJ-or`).

DONE-MNJ