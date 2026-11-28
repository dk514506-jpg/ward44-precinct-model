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
(leg B) the ASSESSED-VALUE basis plus appeal-reduction proxy from e22
— mean certified value and mean appeal-reduction fraction (panel
column mean_effective_rate, defined reduction/certified) by block
group with corridor composition; NO property-tax amount or levy rate
exists in any frozen input (e14 carries only taxdist/taxpayer labels,
no tax column) — plus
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
   crosswalk, FROZEN and DEPENDENT. DISPATCH GUARD (unchanged in
   force): this charge dispatches only after R1's gate; if R1 is not
   gated at dispatch this charge is NOT DISPATCHABLE and is never run
   in parallel with R1. AT DISPATCH the orchestrator measures this
   file's sha256 and records it at gate; STOP on mismatch or absence.
   GRAIN GUARD: the crosswalk MUST be pin10 → 12-digit block-GROUP
   geoid (= M5 block_full[:12], R1-A1); if R1 shipped any other grain
   (e.g. 15-digit census block) this charge is NOT DISPATCHABLE,
   because leg B joins at block-group.

## ANALYSIS (pre-registration)
Under analysis/v1-commval-tax/:
1. v1-commval-by-corridor.csv (leg A): e14 × corridor (via keypin→
   pin10→axis) × year: row counts, finalmarketvalue present-n/mean/
   median, incomemarketvalue present-n/mean, noi/caprate/egi
   present-n/means, taxpayer-present count (count only, never
   quoted); paired 2021↔2024 parcels (parcel = pin10, first ten
   digits of keypin): value delta distribution (raw dollars and
   percent, as-recorded), median paired delta per corridor. A
   (pin10, year) cell may hold >1 e14 row (measured 52 cells, max 7;
   23 duplicate (keypin,year); 15 pin10 collapse >1 keypin) — state
   the per-year representative/multi-row rule BEFORE pairing so each
   pin10 is in the paired pool xor the unpaired pool under one
   definition (measured 693 both-year pin10; 649 finalmarketvalue-
   both).
2. v1-tax-basis-by-corridor.csv (leg B): block GROUPS (12-digit geoid
   = M5 block_full[:12]; the e22 panel grain) × corridor composition
   (R1 crosswalk): mean_certified_value, mean_effective_rate,
   n_effective_rate_blank; certified-value-scaled APPEAL-REDUCTION
   proxy = mean_certified_value × mean_effective_rate, computed ONLY
   as the product of two published panel means (both from
   e22-blockgroup-panel.csv). CRITICAL BASIS NOTE: e22
   mean_effective_rate is DEFINED as reduction_dollars /
   certified_value_sum (e22-close.md l.102) — an APPEAL-REDUCTION
   fraction, NOT a property-tax/levy rate; the product therefore
   equals mean appeal-reduction dollars per event, NOT a tax burden.
   It is labeled APPROX-PRODUCT and as an appeal-reduction proxy in
   every cell, and is never restated as a tax bill, a tax rate, or a
   "burden."
3. v1-tax-gap-statement.md: what the gated data can and cannot say
   about property taxes — an appeal-reduction proxy panel exists at
   block-GROUP grain for one period (mean_effective_rate =
   reduction/certified — NOT a tax rate); NO tax-bill series, NO
   year-over-year tax paid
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
- [ ] Leg B conservation: the named panel slice
      WARD44_ONLY/INCLUDING_APPROX reconciles exactly (51 rows
      measured; EXCLUDING_APPROX 46 and both 97 carried only as
      declared sensitivity, never mixed into the primary); crosswalk
      coverage sums to 5,133 (2,856 assigned + 2,277 unassigned).
      FALSIFIER: any count gap at the named slice.
- [ ] APPROX-PRODUCT rows carry the label in-file; FALSIFIER: any
      unlabeled product restated as a bill.
- [ ] Determinism: outputs are re-produced by RE-RUNNING the same
      build procedure (not by paraphrase or re-write); byte-identical
      shas required. FALSIFIER: any re-run sha drift.
- [ ] Zero network fetches: no web_fetch, web_search, curl, or any
      HTTP/browser/search tool event in the seat's persisted cmd-lane
      session transcript (the jsonl whose usage.costUsd records the
      close sums); the only network-host strings are inert text
      already present in frozen inputs. The seat re-measures
      attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv sha256
      at gate AND close and asserts equality with
      69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49.
      FALSIFIER: any fetch/search tool event, any chunk-log sha
      change, or any re-run sha drift.

## NON-GOALS
No tax-bill capture in this charge (named in the gap statement for a
later capture charge); no rent computation (R1 owns it); no causal or
burden-fairness language; R-B3 facts-only (owner/taxpayer columns
counted, never quoted).

## DEFECT LEDGER
1. e14 market values are assessor model outputs at two snapshots —
   level and paired delta only; a "value trend" language is barred.
2. e22 mean_effective_rate is an APPEAL-REDUCTION proxy
   (reduction_dollars / certified_value_sum), NOT a property-tax
   rate; no tax amount or levy rate exists in any frozen input.
   Certified value × mean_effective_rate is therefore an
   appeal-reduction-dollar product, an ecological product of two
   means (APPROX-PRODUCT) that bounds nothing at parcel grain and is
   labeled, as an appeal-reduction proxy, everywhere it appears.
3. Assessment-cycle artifacts: 2021 vs 2024 straddle a reassessment
   cycle; level changes mix market movement with reassessment
   mechanics — stated, never separated here.
4. Exemptions, appeals (e22 appeal_success_rate exists at block-GROUP
   grain, 12-digit geoid), and the E19 renovation universe interact
   with taxes in ways this charge does not model — named, not
   computed.
5. Commercial-universe selection (defect ledger 5 of R1) inherits here.
6. The R1 crosswalk is CLUSTER-level (pin inherits its cluster's
   block-group geoid; R1 defect ledger 6 inherits). Every leg-B
   corridor composition rests on a cluster assignment carried to
   parcels, not a parcel-centroid measurement; 2,277 of 5,133 pins
   carry no block group. Stated in every leg-B header.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 60. Session persisted; costUsd measured. Tiering: flash tier.
