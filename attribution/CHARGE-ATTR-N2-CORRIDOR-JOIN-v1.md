---
charge_id: CHARGE-ATTR-N2-CORRIDOR-JOIN-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction to reassess data
  against the Lakeview narrative (Southport/Belmont/Halsted + residential
  streets, gentrification since the 90s); corridor stratification named
  the cheapest conversion of ward-level findings into corridor statements.
addressee seat: one analysis seat (single station; NO network fetches)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/n2-corridor/

## PRIMARY OBJECTIVE
Build the CORRIDOR AXIS as a new frozen input — every ward-44 pin10
classified as CORRIDOR-COMMERCIAL (Belmont Ave, Halsted St, Clark St,
Southport Ave frontage), RESIDENTIAL-STREET (the 16 named residential
streets), or OTHER — and re-cut every gated pin-level artifact by
corridor: deeds, wrecking placements, renovation onsets, signed
wrecking→renovation lags, and flip pairs. Output: deterministic CSVs
under analysis/n2-corridor/ plus a corridor readout summary.

## CORRIDOR AXIS DEFINITION (pre-registered; applied as written)
- CORRIDOR-COMMERCIAL: property_address street segment ∈ {BELMONT AVE,
  HALSTED ST, CLARK ST, SOUTHPORT AVE}.
- RESIDENTIAL-STREET: ∈ {SHEFFIELD AVE, MELROSE ST, ROSCOE ST,
  WELLINGTON AVE, ALDINE AVE, OAKDALE AVE, CORNELIA AVE, HAWTHORNE PL,
  CLIFTON AVE, NEWPORT AVE, LAKEWOOD AVE, BUCKINGHAM PL, KENMORE AVE,
  ORCHARD ST, BRIAR PL, SURF ST}.
- Classification by the street-name regex over property_address
  (number + optional direction + street + type); address = the stage-8
  2026 snapshot; [SS] caveat inherited and pinned in the output header
  rows. One pin10 → exactly one class (first matching rule;
  CORRIDOR-COMMERCIAL wins on multi-address parcels, declared, not
  silent).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
   sha256 95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b
2. attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
   sha256 b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697
3. attribution/analysis/condition-transitions/e19-renovation-onsets.csv
   sha256 2aa629644e7f6dd13b813659a06236dc836eeec0cc688de69c88c9ff249ca126
   (filter record_type rows with numeric year; the 1999 first-snapshot
   mass is CARRIED as its own band, never dropped silently)
4. attribution/analysis/t13l-lag/t13l-pin-join.csv
   sha256 ce05f7ad7654cf5048a7e5013a50909057910dc32124ad024e6fdf503ad584ae
5. attribution/analysis/t13dc-deed-chain/t13dc-flip-census.csv
   sha256 4771ca49b55b776d6f2f206c0c20d6fc8dce7e069c333aaac1b0785c53a47c4b
6. attribution/analysis/t13f2-flippers/t13f2-flip-pairs.csv
   sha256 78aec6d4ec4ad8bf80628e64d404e942b35a61722e238dc11b7284c48d947deb
7. attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv
   sha256 32fe4d41435a13103dbe8777c667f55b2ff457119a69ad70cf6d8fbee183ed8a

## ANALYSIS (pre-registration)
Under analysis/n2-corridor/:
1. n2-corridor-axis.csv: pin10, class, street, address; full 18,187-row
   universe classified; class census in the close.
2. n2-deeds-by-corridor.csv: the 841 wave-1 deeds × (corridor, decade
   bucket 1985-89/90s/00s/10s/20s) counts; consideration-presence rate
   per cell.
3. n2-wrecking-by-corridor.csv: 512-basis placed wrecking × (corridor,
   year); the two T13M bands re-read per corridor.
4. n2-onsets-by-corridor.csv: numeric-year E19 onsets × (corridor, year),
   1999 band labeled FIRST-SNAPSHOT-ARTIFACT.
5. n2-lag-by-corridor.csv: T13L signed lags × corridor (buckets ≤0, 1-3,
   4-7, >7 per T13L convention).
6. n2-flips-by-corridor.csv: the 192 flip pairs × corridor of the parcel.
7. n2-summary.md: corridor readout — which corridors carry the
   demolition bands, where the transition wave sits, flip activity by
   corridor; every corridor-empty cell declared EMPTY (a null result is
   a result), never dropped.
- NO-FETCH LAW absolute (all inputs at disk); PROBE-FETCH = gate FAIL.

## ACCEPTANCE (falsifier each)
- [ ] Axis census reconciles: every classified pin10 sums to 18,187
      across the three classes. FALSIFIER: any count gap.
- [ ] Deed re-cut reconciles to 841 rows and wrecking re-cut to the
      512-basis exactly. FALSIFIER: any count gap (bidirectional).
- [ ] Onset re-cut reconciles to the 630-row onset file (including the
      404 first-snapshot band). FALSIFIER: any count gap.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Zero network fetches (ledger audited; chunk-log sha
      69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49
      unchanged). FALSIFIER: any fetch event or sha change.

## NON-GOALS
No corridor inference beyond the declared classes; no new captures; no
memo edits; no N1 narrative claims (the summary reports, it does not
narrate).

## DEFECT LEDGER
1. Corridor classes rest on the 2026 situs snapshot [SS] — a parcel
   renumbered/re-addressed since the 90s is classified by today's
   address; carried as caveat in every output header, never resolved
   here.
2. Commercial frontage is street-name-based, not land-use-based — a
   residential building on Belmont is CORRIDOR-COMMERCIAL; declared.
3. Multi-address parcels (con dos) take CORRIDOR-COMMERCIAL precedence;
   the affected count is reported in the close, never silent.
4. Flip pairs are corridor-tagged by the PARCEL's class only; buyer/
   seller residence geography is unknown and out of scope.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 70. Session persisted; costUsd measured. Tiering: flash tier.
