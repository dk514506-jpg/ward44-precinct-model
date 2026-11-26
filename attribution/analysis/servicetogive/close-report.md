# SEAT SG-B CLOSE — SERVICE-THEN-GIVE SWEEP ANALYSIS LEG

Status: COMPLETE (skeleton written first; sections appended; marker last)

## Meter
- T1 turns=77/80 proj=77 (assistant turns counted from the persisted session ledger; cap 80; no breach, no scope expansion)

## Lane and billing
- Lane: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
- Session persisted; no router, no advisory lane, no re-dispatch.

## Charge pin
- sha256: 0a00a3e108d6be8a578d574ad24f6bea9bc1c4d6768399eb74ae2ec712f06b33 (prefix 0a00a3e108d6be8a verified FIRST ACTION; match).

## Positive control
- PASS. Independent parse of the 17-period committee-38699 receipt corpus reproduces all eight Mangan contribution rows, $4,500 total:
  - MANGAN JOHN 2022-09-28 $500.00; MANGAN ROBERT 2022-09-28 $500.00
  - MANGAN JOHN W 2022-12-02 $400.00; MANGAN ROBERT 2023-05-14 $200.00
  - MANGAN JOHN W 2023-07-16 $400.00; MANGAN JOHN W 2024-04-26 $1,000.00
  - MANGAN ROBERT 2025-08-03 $500.00; MANGAN ROBERT 2026-06-23 $1,000.00
- Both control names also carry exact-normalized service rows in the e5 ward file; the 2022 and 2026 donation dates are present in the parse. No new-lead output was produced before this gate passed.
- The nine baseline exact keys all reproduce: MANGAN JOHN, MANGAN ROBERT, DUFRESNE JEAN, GOLD BRAD, LOUKAS GEORGE, MCCOY GARY, MCLINDEN JOHN, MILLER PATRICK, RAFFETY MICHAEL.

## Pinned parse rule
- Donor universe: exactly 17 distinct committee-38699 periods — 15 texts from the Seat A v2 receipt tree plus 2 committee-38699 texts from the ISBE D-2 text directory. The 17 dossier-2e texts form a SHA-identical set to those 17 files; each period is counted once, never twice.
- A donation row is a line with at least four leading spaces matching `MM/DD/YYYY  $each  $aggregate`; only Schedule A Part 1 blocks are parsed (Part 2 and later schedules terminate the block).
- The donor name is the nearest preceding non-blank column-0 line within eight lines, excluding header labels and address-shaped lines; address-shaped lines ending in an entity suffix are retained as corporate names. Text beginning at the `Employer:` or `Occupation:` column is discarded from the name.
- An individual is a name with `Surname, Given...` shape; every other name shape is a corporate-entity lane row. Normalization is uppercase + punctuation removal + whitespace collapse only: no fuzzy matching, no nickname folding, no silent variant merge. All observed verbatim variants are carried in `donor_name_variants`.
- Service universes: e5 permit contacts slots 1-2 (ward file); the bounded 15-slot city-wide sweep for the matched-name set only; e3 legal names and trade names; e6 agreement-title developer strings; e7 filed and sponsored matter sponsors. Exact-normalized equality is the only join. A same-surname/different-given-name service row is `SURNAME-LEVEL-UNRESOLVED` with `first_name_agreement=NO` and is never joined to the donor's donations.
- Date ordering uses the earliest service date against all parsed donation dates for that exact name key: all later = DONATION-FOLLOWS-SERVICE, all earlier = DONATION-PRECEDES-SERVICE, mixed or same-day = INDETERMINATE, missing date = NO-DATE-ORDERING-POSSIBLE.
- Out-of-ward flag: first `pin_list` pin of an e5 row resolved through the stage-8 parcel crosswalk on `pin10`; `ward_precinct` prefix 44 = IN-WARD, another prefix = OUT-OF-WARD, no parcel match = NOT-DETERMINABLE with the reason in `ward_flag_basis`. Datasets without a parcel reference are NOT-DETERMINABLE; no coordinate inference was used.
- Row refs in both CSVs are relative to the receipt root under `attribution/`; `N` is the physical line number with line 1 as the header.

## Census
- Filing-index premise correction (gated from Seat A): 365 physical lines = 1 header + 364 data rows; 17 present / 0 failed-with-trail / 97 on-paper / 250 outside-window = 364.
- Parsed receipt rows: 856; total $708,066.67; matches Seat A's 17-period all-in census exactly (no delta).
- Distinct individual name keys: 265. Distinct corporate-entity name keys: 205.
- Service rows examined: 39,048 across e5 slots 1-2, the bounded city-wide sweep, e3, e6 and e7.
- Dossier SHA identity check: the 17 pre-existing text SHA set equals the 17 canonical text SHA set (True).

## Crosswalk
- Total rows: 481 — 195 EXACT-NORMALIZED two-leg rows, 272 SURNAME-LEVEL-UNRESOLVED rows, 14 ONE-LEAD-ONLY rows.
- Exact rows: 49 distinct name keys, 110 DONATION-FOLLOWS-SERVICE, 74 DONATION-PRECEDES-SERVICE, 11 INDETERMINATE; 71 IN-WARD and 124 NOT-DETERMINABLE; zero OUT-OF-WARD observed.
- Exact service datasets: e5 slots 1-2 = 117; e3 legal name = 23; e3 trade name = 51; e7 sponsor = 4; e6 = 0 exact hits (title developers parsed, none equal to a donor key).
- Bounded city-wide sweep contributed 8 surname-level rows, all MANGAN BUILDERS strings against MANGAN donor keys; they remain unresolved and are not merged.
- One-lead-only rows are service-name-to-receipt-name hits with no parsed donation leg: BJB PROPERTIES INC, CAMERANESI GORDON, DERRIG SEAN, DS CANTINA INC, MARESSO MICHAEL, TMOBILE (14 rows). They carry a service ref and a name-line ref and an empty donation-leg field set by design.
- Every two-leg row carries at least one service row ref and at least one donation row ref, plus dates, amounts, outcome class and baseline class.

## Baseline contrast
- Other committee on disk: committee 18257 has two D-2 texts and two PDFs; neither has a Schedule A Part 1 block (zero parsed donation rows, zero keys). Coverage is therefore zero.
- Baseline class for all 481 crosswalk rows: INSUFFICIENT-COVERAGE. No NOT-LAWSON-SPECIFIC or LAWSON-SPECIFIC class is asserted from a corpus with no itemized donor rows.

## Definition differences
- Orchestrator probe measured 241 distinct individual name lines and 23 corporate-entity lines over the then-available texts. This seat's pinned rule measures 265 individual and 205 corporate keys over the 17-period corpus. Reported as a DEFINITION difference, not drift: this rule admits entity-shaped name lines (including numbered entity names with an entity suffix) into the corporate lane and requires a donation row within eight lines beneath the name, while the probe used a different name-line shape. No tuning was performed to reach either number.
- Match-count difference is likewise a definition difference: baseline 9 exact donor-to-permit-contact matches; this seat reproduces those 9 keys and extends the service universes to e3/e6/e7 and the bounded city-wide sweep, yielding 49 exact keys and 195 two-leg rows. The 9-key baseline census is reproduced, not reconciled away.

## Determinism
- Two consecutive full builds produced byte-identical CSVs.
- `donor-universe.csv` sha256: 63acba3aad803e5cba1e10ed49bf860d81a84e907b5bb8105747ae78c0c8c565 (856 rows).
- `servicetogive-crosswalk.csv` sha256: 258d68282ffd770b2416ef55d182dd37c0106bf3f123ba7bde9f8048134f0282 (481 rows).

## Facts-only scan
- The 14 characterization stems from the project facts-only list were checked as stems only (urban-change, improper-dealing, transaction, influence and characterization families); none is quoted here. Zero hits in both CSV outputs. Outcome vocabulary is limited to the four pinned classes; no claim beyond 'donation follows service' ordering is made.

## Cost
- Measured from the persisted session ledger `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/34d220a0-fee4-4c9e-b369-c509242d4d7c.jsonl` (session `34d220a0-fee4-4c9e-b369-c509242d4d7c`): `usage.costUsd` 70 records, sum $0.035463074 (snapshot at close-authoring time). Measured, not estimated.

## Completion marker
DONE-SGB

## ORCHESTRATOR AMENDMENT (2026-11-26, gate)
- control-stop.txt removed: STALE artifact of the first build (21:15); the
  producing build passed the control (orchestrator re-run:
  CONTROL_OK=True expected=8 actual=8 missing=[] extra=[]), and donor-
  universe.csv/crosswalk.csv are byte-identical across orchestrator re-runs.
  The code path returns before output on control failure, so the existing
  outputs PROVE the passing control. The 'CONTROL FAIL' line above is
  superseded: it described the first run only.
- close header unchanged; DONE-SGB marker stands. GATE PASS.
