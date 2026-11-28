---
charge_id: CHARGE-TGT-MODEL-QA-PANEL-v1
issued: 2026-11-28
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-28 order: three-body QA panel review
  of the model-synthesis charge; seat muse spark 1.3 contributor, muse
  ember, and mimo v2.6 pro via opencode/OpenRouter.
addressee seats:
  - TA3 architect-first: meta/muse-ember (opencode lane, OpenRouter)
  - TE3 engineer, pairwise-on-TA3: xiaomi/mimo-v2.6-pro (opencode lane,
    OpenRouter — principal-named for these seats, overriding the
    local-CLI default)
  - TJ3 judge, independent-blind: meta/muse-spark-1.3-contributor
    (opencode lane, OpenRouter)
status: DISPATCHED on explicit principal order 2026-11-28
stage: target-sheet/model/reviews/

## SUBJECTS (sha-pinned; verify FIRST ACTION)
1. target-sheet/CHARGE-TGT-MODEL-SYNTHESIS-v1.md — sha16 pin
   f020bbcdf6a4bc63
2. NOTE FOR REVIEWERS: per-seat dispatch prompts for the three bodies
   are WRITTEN AT DISPATCH with fresh pins (standing B1 procedure) —
   their absence at review time is known design, not a gap; the review
   may still evaluate whether the charge carries everything the prompts
   must inherit.

## REVIEW MANDATE (all three bodies address all three)
M1 CHARGE QUALITY — layer-composition soundness (L1 spine + L2 recourse
   + L3 measurement + L4 critique: do they compose without circular
   dependencies?); axiomize discipline completeness (Model IR, units,
   unit-scale fail-closed, correlated uncertainty, run records,
   portable export — anything missing?); acceptance falsifier strength;
   role split soundness (TSY 150 / TVR 80 / TNJ 60); policy-object
   boundary (weights in → allocations out; no ranked list) — is the
   bar enforceable as written?
M2 TOKEN & COST EFFICIENCY — mechanically enforceable practices only:
   read scoping (17-candidate corpus vs the four selected layers —
   must/may lists), output caps on the build artifacts, batched
   measurement, checkpoint gates at the heavy build seat's cap 150,
   determinism re-run cost bounding. Each proposal: mechanical form +
   named quality protection. NO-FETCH is already absolute — review
   whether the axiomize-CLI discipline (local subprocess) needs any
   additional gate lines.
M3 IMPROVEMENTS — concrete amendments: unstated risks (compositional
   circularity L2→L4→L2; double-counting of capacity between L1 and
   L2; the priors problem — edges/capacities are declared priors, does
   the charge make their uncertainty propagate honestly?; TVR
   independence given shared source corpus), missing acceptance items
   (e.g. unit-audit review, export validation, TVR re-derivation
   bounds), role-cap calibration. Blocking vs advisory labeled,
   Sx-Ay conventions, SOUND-WITH-AMENDMENTS vocabulary.

## SEAT TASKS
- TA3 (architect-first): full M1–M3 pass, blocking-first,
  patch-ready amendment appendix. reviews/verdict-TA3.md.
- TE3 (engineer): reads TA3's verdict, independently re-measures its
  claims against disk (pins, paths, axiomize capabilities, prior-panel
  costs), concur/dissent/extend per item + own findings.
  reviews/verdict-TE3.md.
- TJ3 (judge, independent-blind): OWN PASS first over the subjects
  (M1–M3) without reading TA3/TE3; THEN meta-verdict section (reading
  order auditable in the file). reviews/verdict-TJ3.md.

## ACCEPTANCE (falsifier each)
- [ ] All three mandates addressed by all three bodies. FALSIFIER: any
      mandate without a verdict section.
- [ ] Every efficiency proposal: mechanical form + named quality
      protection. FALSIFIER: exhortation-only proposal.
- [ ] Blocking/advisory labeled per finding. FALSIFIER: unlabeled
      material finding.
- [ ] TJ3 own-pass-before-meta order. FALSIFIER: any TA3/TE3 content
      in TJ3's own pass.
- [ ] Zero fetches; metering measured from opencode DB. FALSIFIER:
      any fetch event or UNMEASURED close.

## FOLD
Orchestrator folds (disk-adjudicates figure conflicts), produces
reviews/FOLD-TGT-MODEL-QA.md with blocking sets; amendments apply on
PRINCIPAL RATIFICATION ONLY; charge re-pins; dispatch prompts written
with fresh pins; model charge dispatches on principal order.

## PINS
Session persisted; costUsd measured from opencode DB. Tiering: flash
tier. Cap 80 per seat. Write-first, marker last.
