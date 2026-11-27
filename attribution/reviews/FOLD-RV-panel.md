# FOLD — three-body blind review of CHARGE-ATTR-R1-RENT-READOUT-v1 and CHARGE-ATTR-V1-COMMVAL-TAX-BASIS-v1

Date: 2026-11-27. Panel: RVJ (judge, meta/muse-spark-1.3-contributor), RVA (architect,
deepseek/deepseek-v4.1-flash), RVE (engineer, z-ai/glm-5.3-flash). All cmd/GOAT.
Blind check: PASS mechanically — novel shared 8-shingles are mandated header boilerplate
and convergent-defect-citation of the same subject artifact; no structural copying
(label schemes body-specific). Subjects byte-unchanged (verified by all three bodies;
orchestrator re-confirmed).

## Verdicts
- R1: SOUND-WITH-AMENDMENTS (3/3 bodies).
- V1: SOUND-WITH-AMENDMENTS (3/3 bodies).

## Convergent findings (≥2 bodies; all verified or verifiable at disk)
- F1 (3/3, BLOCKING): R1's crosswalk leg is unexecutable from the frozen set AND at the
  wrong grain. The e22 "recorded method" (build_renttax_ecological.py lines 20-21, 202)
  depends on attribution/analysis/portfolio-geography/pip_audit.csv +
  attribution/analysis/cluster-portfolio/pin10_cluster_map.csv — neither frozen — and
  truncates geoids to 12 digits (block GROUP), not census blocks. Orchestrator verified
  at disk. → R1-A1 (RVJ/RVA/RVE), V1-A1 (RVA), V1-A3/R1-A1 (RVE).
- F2 (3/3): leg-A e14 join needs an explicit keypin→pin10 derivation rule and a
  within-year paired-pool consolidation rule (paired parcels disjoint from unpaired).
  → R1-A2 (RVJ/RVA/RVE), R1-A4 (RVJ), V1-A1/V1-A3 (RVE/RVA).
- F3 (3/3): leg B must pin the e22 variant/boundary_mode slice (WARD44_ONLY/…) and its
  aggregation definition; "declared tolerance" for the crosswalk-method check must be an
  exact number. → R1-A3 (RVJ/RVA/RVE), R1-A4 (RVA).
- F4 (2/3): V1's frozen-inputs-by-reference ("identical to R1 items 1-6") repeats the
  N1-A1 defect class the judge previously struck — inline all six SHAs.
  → V1-A1 (RVJ), V1-A3 (RVE). Verified pattern-class: real.
- F5 (3/3): NO-FETCH/determinism acceptance lines need the operational form (prohibited
  event list, ledger path, inert-host carve-out) — the T13F2Q-A9 precedent.
  → R1-A5 (RVJ/RVA), V1-A5 (RVA/RVE).

## Single-source findings (verified before adoption)
- F6 (RVA only, BLOCKING, VERIFIED AT DISK): V1's tax leg computes the wrong object —
  build line 244: mean_effective_rate = mean(reduction_dollars / certified_value), an
  APPEAL-REDUCTION ratio, not a property-tax rate; e14 carries no tax column. V1's
  leg B must be re-scoped: report the appeal-reduction measure AS THAT (labeled), and
  make the true tax-bill series (Treasurer capture) the named capture. → V1-A2.

## Fold verdict
Both charges are well-structured but NOT DISPATCHABLE as written: R1 has three
dispatch-blockers, V1 has three (one of which — V1-A2 — changes what the charge
measures). All amendments are TEXT repairs the charges need before dispatch (class:
text-repair-before-next-dispatch); no activation-side conditions, no gate-script legs.
V1's dependency on R1's gated crosswalk stands, with the grain corrected to block
GROUP per F1.

## Admissions of record
- Orchestrator defect (repeated): by-reference sha/dependency pins inside charge text
  (R1 item 3 build-script sha was inline but its DEPENDENCIES were not; V1 items 1-6
  by-reference). Third instance of the class after N1-A1 and N2-A9; the class rule is
  now: every transitive dependency a seat must read is frozen by path+sha in the charge.
- Orchestrator defect: "census block" language vs the method's actual block-GROUP grain
  — basis language in charges must name the geodetic grain the method produces.
- Orchestrator defect: V1 leg B named a column by its label ("effective rate") without
  checking the producing script's semantics — labels in upstream artifacts are not
  definitions.

## Cost (measured, cmd/GOAT)
RVJ $0.015492+ (6+ recs at read time), RVA $0.014360 (9 recs), RVE $0.009441/5 recs
per its own receipt (ledger to reconcile at fold-commit). Panel total ≈ $0.04.
