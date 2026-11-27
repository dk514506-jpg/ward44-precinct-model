---
charge_id: CHARGE-ATTR-V1-COMMVAL-TAX-BASIS-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: "prepare to assess
  commercial value and property taxes" within the Lakeview narrative
  program. PREPARE = stage the analysis charge; dispatch awaits
  explicit principal order.
addressee seat: one analysis seat (single station; NO network fetches)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/v1-commval-tax/

## PRIMARY OBJECTIVE
Assess commercial property value and the property-tax basis from the
gated captures: (leg A) e14 commercial final market values by corridor
at the two assessment snapshots (2021, 2024) with paired-parcel deltas
and income-approach fields where populated (noi, caprate, egi);
(leg B) the property-tax basis from e22 — mean certified value and
mean effective rate by block group with corridor composition — plus
an explicit statement of what a full tax-bill series would require
(named capture). NO-FETCH LAW.

## FROZEN INPUTS (verify sha FIRST ACTION)
1-6. IDENTICAL to CHARGE-ATTR-R1-RENT-READOUT-v1 items 1-6 (same six
   files, same sha256 pins — verify them there; this charge re-states
   the paths only:
   e14-commval-ward-universe.csv; e22-blockgroup-panel.csv;
   build_renttax_ecological.py (sha256 0e349a04f88029f6f9521b36255ff8ccfdcbe8c299eff7418bd231da10fc38d7); verified/stage-1/
   M5-census-blocks-2020.csv; n2-corridor-axis.csv; e22-close.md).
7. attribution/analysis/r1-rent/r1-pin-block-crosswalk.csv — the R1
   crosswalk, FROZEN ONLY IF R1 HAS GATED (this charge dispatches
   after R1's gate; if R1 is not gated at dispatch time this charge is
   NOT DISPATCHABLE — declared dependency, never run in parallel with
   R1).

## ANALYSIS (pre-registration)
Under analysis/v1-commval-tax/:
1. v1-commval-by-corridor.csv (leg A): e14 × corridor (via keypin→
   pin10→axis) × year: row counts, finalmarketvalue present-n/mean/
   median, incomemarketvalue present-n/mean, noi/caprate/egi
   present-n/means, taxpayer-present count (count only, never
   quoted); paired 2021↔2024 parcels: value delta distribution
   (raw dollars and percent, as-recorded), median paired delta per
   corridor.
2. v1-tax-basis-by-corridor.csv (leg B): block groups × corridor
   composition (R1 crosswalk): mean_certified_value, mean_effective_
   rate, n_effective_rate_blank; implied per-parcel certified-value
   burden = mean_certified_value × mean_effective_rate computed ONLY
   as the product of two published panel means with the composition
   caveat inline (an ecological approximation, labeled APPROX-PRODUCT,
   never restated as a parcel tax bill).
3. v1-tax-gap-statement.md: what the gated data can and cannot say
   about property taxes — effective-rate panel exists at block grain
   for one period; NO tax-bill series, NO year-over-year tax paid
   series exists in any frozen input; the named capture (Cook County
   Treasurer tax-bill history per pin, or the assessor's tax
   calculation export) is specified with route, grain, and columns;
   the 2021→2024 reassessment cycle's visibility limits stated.
- NO-FETCH LAW absolute; PROBE-FETCH = gate FAIL.

## ACCEPTANCE (falsifier each)
- [ ] Leg A conservation: every e14 row with resolvable corridor lands
      in exactly one (corridor, year) cell; unresolvable declared.
      FALSIFIER: any count gap.
- [ ] Paired census: paired parcels disjoint from unpaired; delta
      computed only where both years numeric. FALSIFIER: any mixed
      pool or imputed delta.
- [ ] Leg B conservation: panel rows reconcile exactly; crosswalk
      coverage sums to 5,133. FALSIFIER: any count gap.
- [ ] APPROX-PRODUCT rows carry the label in-file; FALSIFIER: any
      unlabeled product restated as a bill.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] Zero network fetches; chunk-log sha
      69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49
      unchanged. FALSIFIER: any fetch event or sha change.

## NON-GOALS
No tax-bill capture in this charge (named in the gap statement for a
later capture charge); no rent computation (R1 owns it); no causal or
burden-fairness language; R-B3 facts-only (owner/taxpayer columns
counted, never quoted).

## DEFECT LEDGER
1. e14 market values are assessor model outputs at two snapshots —
   level and paired delta only; a "value trend" language is barred.
2. Certified value × effective rate is an ecological product of two
   means (APPROX-PRODUCT) — it bounds nothing at parcel grain and is
   labeled everywhere it appears.
3. Assessment-cycle artifacts: 2021 vs 2024 straddle a reassessment
   cycle; level changes mix market movement with reassessment
   mechanics — stated, never separated here.
4. Exemptions, appeals (e22 appeal_success_rate exists at block
   grain), and the E19 renovation universe interact with taxes in ways
   this charge does not model — named, not computed.
5. Commercial-universe selection (defect ledger 5 of R1) inherits here.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 60. Session persisted; costUsd measured. Tiering: flash tier.
