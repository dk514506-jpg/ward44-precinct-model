# e19-close — CHARGE-ATTR-ANA-E19-CONDITION-TRANSITIONS-v1

## A0 baseline (first file action; recorded before any deliverable was written)

- recorded_at: 2026-11-25 (session persisted; A0 command run first)
- charge_id: CHARGE-ATTR-ANA-E19-CONDITION-TRANSITIONS-v1
- git HEAD (full sha): `5a8b3b95a2a9feacc7b5b2f891018d8c268271db`
- python: `~/miniconda/bin/python` — Python 3.13.13
- git status --short (verbatim at A0):

```
?? $COMMANDCODE_SCRATCHPAD/
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ANA-E19.log
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-D2EXTRACT.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/CAP-PORTGEOb.log
?? logs/CAP-PORTGEOd.log
?? logs/CAP-PORTGEOe.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
```

- INPUT-MISSING-STOP / SHA-MISMATCH-STOP check (all three files present; all shas measured at A0):

| input | pinned sha | measured sha | verdict | data rows |
|---|---|---|---|---|
| `attribution/captures/e13-reschar-ward-universe.csv` | `84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662` (e13e14-source-manifest.csv) | `84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662` | MATCH | 83,588 |
| `dossier-2e/dossier-work/d-ownership/owner_year.csv` | `ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392` (LINKAGE-GRAPH INPUTS / close-D1) | `ba217009a0c985b264b0768db628c3af87f636c20f7bd58d17f2966fc11c3392` | MATCH | 407,797 |
| `attribution/captures/e5-permits-ward44.csv` | `554c8289ea13ba2d29d8f5af0caa0419b74fec782c7d7e5c8e15f0284897a66e` (AMENDMENT-1 A1 / e5-source-manifest.csv) | `554c8289ea13ba2d29d8f5af0caa0419b74fec782c7d7e5c8e15f0284897a66e` | MATCH | 18,336 |

- No STOP condition fired. Analysis proceeds.

## Exact join keys and derivation rules (measured, mechanical)

1. **E13 panel key.** `pin` is 14 characters on all 83,588 data rows; `pin10 = pin[:10]`.
   Snapshot year = `int(float(year))`; 8,840 rows carried the `.0` year form and were
   normalized. One snapshot per `(pin10, year)`: lowest numeric `card`, ties by
   lexicographically smallest `row_id`. Measured: 5,582 groups have more than one row;
   136 groups have no card 1. Conflicting-class groups were counted, never resolved:
   `cdu` 52, `char_repair_cnd` 707, `char_renovation` 318. Empty class values are
   carried as `BLANK`.
2. **Ownership-change event.** `dossier-2e/dossier-work/d-ownership/owner_year.csv`:
   `pin10` verbatim; year = `int(year)`; `owner_name` non-blank (23 blank rows excluded
   and counted). Per pin10, rows sorted by `(year, original file row index)`; adjacent
   rows with unequal verbatim owner strings emit an event at the later row's year
   (LINKAGE-GRAPH A3(e)). Measured: 402,641 adjacent pairs, 301,563 adjacent string
   changes, 272,595 of those with the same year on both rows. No string normalization,
   merging, or identity resolution.
3. **Permit event.** `attribution/captures/e5-permits-ward44.csv`: `pin_list` split on
   `|` and whitespace; tokens of exactly 10 digits kept as `pin10` (9,710 tokens
   accepted, 1 rejected, 8,901 rows blank). Event year = `issue_date[:4]` (0 blank
   issue years). Join to E13 is exact 10-digit `pin10` string only; no address inference.
4. **Transition definition.** Consecutive **observed** snapshots in ascending year order
   per pin. Absent years are structural source absence and are never interpolated.
   Change year = year of the later snapshot. Distance = absolute year difference to the
   nearest event year; ties resolved to the smallest event year.
5. **A6 buckets / columns.** `owner_event_status` and `permit_event_status` carry
   explicit `WITH-EVENTS` / `WITHOUT-EVENTS`; no event year or distance is written for a
   pin lacking that event type. `event_bucket` = `PINS-WITH-EVENTS` if either event type
   exists, else `PINS-NO-EVENTS`. `CELL` rows carry `n` per
   `event_type × event_bucket × distance_years`; no-event cells carry `NA` distance.

## Measured results (all figures from the CSVs)

- **Panel census** (`e19-panel-census.csv`, 2,965 data rows): 2,925 distinct pin10 with
  77,968 snapshots. `>=5` years: 2,901 pins / 77,908 snapshots; `>=10`: 2,856 /
  77,563; `>=20`: 2,741 / 75,822. `YEAR-COVERAGE` rows span 1999–2026;
  `PIN-COVERAGE` rows carry each pin's observed years verbatim as a `;`-joined list.
- **CDU transition matrix** (`e19-cdu-transition-matrix.csv`): 75,043 consecutive
  transitions, 8 from→to pairs; 97 class changes. Off-diagonal `n`: `AV→BLANK` 79,
  `GD→AV` 14, `AV→GD` 2, `VG→AV` 2.
- **Repair-condition matrix** (`e19-repair-transition-matrix.csv`): the same 75,043
  consecutive transitions, 16 from→to pairs; full matrix including all diagonal cells.
- **Event timing** (`e19-transition-event-timing.csv`): 97 `TRANSITION` rows (n=1 each)
  plus 38 `CELL` rows; total `n` across rows = 291. Cell sums by event type and bucket:
  OWNER-CHANGE WITH-EVENTS 69 / WITHOUT-EVENTS 26 / NO-EVENTS 2; PERMIT WITH-EVENTS 83 /
  WITHOUT-EVENTS 12 / NO-EVENTS 2. Distance-valued cells (including distance 0) carry
  their own `n`; no-event pins have blank nearest-year/distance fields.
- **Renovation** (`e19-renovation-onsets.csv`): 600 pins with a `Yes` onset; first-Yes
  years range 1999–2026. Per-year onset counts are on `ONSET-YEAR` rows; 2,325 pins
  have no `Yes` (explicit `BLANK` row) and the `TOTAL` row carries 600.

## Determinism note

Build command (no network, no git writes, idempotent manifest append):
`~/miniconda/bin/python attribution/analysis/condition-transitions/build_condition_transitions.py`.
Executed, then re-executed from disk; both runs produced byte-identical outputs.
Inputs re-hashed after the re-run: all three remain MATCH to their A0 pins.

| file | run 1 sha256 | run 2 sha256 | verdict |
|---|---|---|---|
| `e19-panel-census.csv` | `1b766aa896342ae11d30971f1107d7c42d2a014866adf80c0cbb18c7025d85ac` | same | BYTE-IDENTICAL |
| `e19-cdu-transition-matrix.csv` | `7dbc3604aa8705fdf3f525fe65b607f486b3abc4ed0148cb37610151350682e5` | same | BYTE-IDENTICAL |
| `e19-repair-transition-matrix.csv` | `22d49e25df8dbcc12aa65167de393131caab0981de34a34240e2b880ac95882a` | same | BYTE-IDENTICAL |
| `e19-transition-event-timing.csv` | `6a6bbc79ca6c0d089ac70000d501771e2a69d8bc9cb4c5820cf7dab6c209d040` | same | BYTE-IDENTICAL |
| `e19-renovation-onsets.csv` | `2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126` | same | BYTE-IDENTICAL |
| `build_condition_transitions.py` | `389239ea31fb7499f399b6530947db269e38788b1d62bcf4a2c996e534ee7d18` | same | BYTE-IDENTICAL |
| `attribution/analysis/wave-manifest.csv` | `6de10a72ec10e63567f43ffc7498d808d54705a9e8e73b2b2c9784d4391689f9` | same | BYTE-IDENTICAL (row `E19-CONDTRANS` appended once) |

## Deliverables

Five CSVs (`e19-panel-census.csv`, `e19-cdu-transition-matrix.csv`,
`e19-repair-transition-matrix.csv`, `e19-transition-event-timing.csv`,
`e19-renovation-onsets.csv`), `build_condition_transitions.py` (determinism harness),
this close file, and the `E19-CONDTRANS` row in `attribution/analysis/wave-manifest.csv`.

## Off-manifest findings (REPORTED, not acted on)

- One E5 `pin_list` value is the literal placeholder `XXXXXXXXXX` on permit `100458677`
  (issue date `2012-09-19`); it fails the 10-digit token rule, is counted as
  `PIN-TOKEN-REJECTED=1`, and contributes no event. String quoted verbatim; no inference.
- `e5-close.md` characterized `pin_list` as "sparse, informational; NOT a join key".
  E19 uses it as the only permit-to-pin field because the charge pins E5 directly;
  the governance caveat is disclosed here.
- `owner_year` carries multiple owner strings on one `(pin10, year)` (e.g. 3 distinct
  strings on 7,633 groups, 4 on 3,787). The pinned adjacent-row rule therefore emits
  272,595 same-year changes; counted verbatim, not resolved.

## Walls held

Facts only; owner strings verbatim; no characterization; structural absence recorded and
never interpolated; no git commits; no deletions; off-manifest findings reported above.
Facts-only scan over all deliverables: ran, 0 hits (stems not reproduced here).

## Verdict

**ANALYSIS-CLEAN** — all five CSVs present; A0 shas and row counts verified; determinism
byte-identical on re-run; no respondent-name or owner-string leakage into the transition
matrices; WITH/WITHOUT and PINS-NO-EVENTS buckets kept separate with `n` on every cell.
