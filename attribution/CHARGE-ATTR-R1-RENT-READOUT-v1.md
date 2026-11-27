---
charge_id: CHARGE-ATTR-R1-RENT-READOUT-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: "let's dig into the
  rent numbers" within the Lakeview narrative program (Southport/Belmont/
  Halsted + residential streets, gentrification since the 90s).
addressee seat: one analysis seat (single station; NO network fetches)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/r1-rent/

## PRIMARY OBJECTIVE
Produce the corridor-grain rent readout from the gated captures: (leg A)
commercial corridor rents per SF from the e14 assessor commercial
valuations at its two assessment snapshots (2021, 2024) — a measured
rent delta on corridor parcels; (leg B) residential gross rent from the
e22 block-group panel joined to corridor composition via a pre-registered
pin→block-group crosswalk rebuilt from the M5 census-block file by the
e22 build's recorded method. NO-FETCH LAW (all inputs at disk).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/captures/e14-commval-ward-universe.csv
   sha256 439ddeba08c538660904e979772f4dd0158a1f9a4bb672008c71f33bc3b87211
2. attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv
   sha256 1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9
3. attribution/analysis/renttax-ecological/build_renttax_ecological.py
   sha256 0e349a04f88029f6f9521b36255ff8ccfdcbe8c299eff7418bd231da10fc38d7 (the recorded method for pin→block assignment)
4. verified/stage-1/M5-census-blocks-2020.csv
   sha256 fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278
5. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
6. attribution/analysis/renttax-ecological/e22-close.md
   sha256 d9af0fa835d50ab27faaf9e5258f372af753f8e88f15dccbf7e083d9ed294c66

## ANALYSIS (pre-registration)
Under analysis/r1-rent/:
1. r1-pin-block-crosswalk.csv: pin10 → census block GEOID, built by
   re-running the e22 build's block-assignment method over the M5 file
   (point-in-block by the same rule the e22 build records; the method
   is REUSED VERBATIM, never re-invented). Coverage census: pins
   assigned / unassigned (with reason).
2. r1-commercial-rent-by-corridor.csv (leg A): e14 rows joined to the
   corridor axis on keypin→pin10; per (corridor, year 2021/2024):
   row count, adj_rent_sf present-n / mean / median, finalmarketvalue
   present-n / mean / median, caprate present-n / mean. Parcels
   appearing in BOTH years get a paired delta readout (paired rows
   counted, never mixed with unpaired); all values as-recorded, never
   imputed; blank = PRESENT-n exclusion, declared per cell.
3. r1-residential-rent-by-corridor.csv (leg B): e22 WARD44_ONLY panel
   rows (median_gross_rent, n_rent_blank) × block group; each block
   group annotated with its corridor composition from the crosswalk
   (commercial/residential/other pin counts); corridor-level rent
   readout = parcel-weighted summary over block groups whose dominant
   corridor class is stated as a SEPARATE column (dominant-class
   attribution declared, never silent; mixed block groups carry their
   split). CITYWIDE_IN_UNIVERSE variant used only as the comparison
   baseline, labeled.
4. r1-summary.md: the rent readout — corridor commercial rent/SF
   levels and 2021→2024 paired delta; residential gross-rent levels by
   corridor composition; every blank/absence declared; every OPEN
   named (tenant-level rents, lease series, pre-2021 rents are NOT in
   any gated input — the 90s/2000s rent story has no data leg and is
   declared so, never narrated).
- NO-FETCH LAW absolute; PROBE-FETCH = gate FAIL.

## ACCEPTANCE (falsifier each)
- [ ] Leg A conservation: every e14 row with a resolvable corridor
      lands in exactly one (corridor, year) cell; unresolvable count
      declared. FALSIFIER: any count gap.
- [ ] Paired-delta census: paired parcels counted once per year-pair;
      FALSIFIER: a parcel counted in both paired and unpaired pools.
- [ ] Leg B conservation: e22 WARD44_ONLY rows reconcile to the panel
      row count exactly; crosswalk coverage census sums to the axis
      5,133 pins. FALSIFIER: any count gap.
- [ ] Crosswalk method identity: block assignment reproduces the e22
      panel's own n_parcels per geoid within declared tolerance
      (differences enumerated, never absorbed). FALSIFIER: any geoid
      count drift beyond the declared tolerance.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Zero network fetches; chunk-log sha
      69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49
      unchanged. FALSIFIER: any fetch event or sha change.

## NON-GOALS
No tenant-level or lease data (not captured; OPEN named); no rent
series before 2021 (not captured; declared); no tax computation (V1
owns it); no causal language; R-B3 facts-only (e14 owner/taxpayer
columns are read for EXCLUSION of blank records only, never quoted as
identities).

## DEFECT LEDGER
1. e14 is the assessor's valuation-model rent (adj_rent_sf), not
   observed market rents — carried as a basis caveat in every leg-A
   cell, never restated as observed rents.
2. e22 median_gross_rent is ACS ecological at block-group grain — no
   parcel-level rent exists; the corridor join is compositional, and
   the dominant-class attribution is declared per row.
3. Two assessment snapshots (2021, 2024) are NOT a series: the paired
   delta is a measured two-point change, never a trend.
4. The pin→block crosswalk re-derivation may drift from the e22
   panel's original assignment (build-environment differences); the
   tolerance census in the acceptance governs; drift is enumerated,
   never absorbed.
5. e14 covers parcels in the assessor's commercial valuation universe
   — selection onto that universe is a basis fact; the coverage census
   vs the corridor axis states it.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 70. Session persisted; costUsd measured. Tiering: flash tier.
