---
charge_id: CHARGE-TGT-REPS-QA-PANEL-v1
issued: 2026-11-28
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-28 order: three-body panel review of
  the representations-panel charge for QA, token efficiency + cost-effective
  practices mechanically enforced without harming performance/output
  quality, and charge-element improvements for better outcome.
addressee seats: three review bodies (same staging discipline as PANEL5)
  - TA2 architect-first: meta muse ember (opencode lane, OpenRouter)
  - TE2 engineer, pairwise-on-TA2: tencent/hy4-flash (opencode lane, OpenRouter)
  - TJ2 judge, independent-blind: meta muse spark 1.3 contributor
    (opencode lane, OpenRouter; judge pedigree: PJ5)
status: DISPATCHED on explicit principal order 2026-11-28 (review panel
  only; the UNDER-REVIEW representations panel itself remains STAGED)
stage: target-sheet/representations-panel/reviews/

## SUBJECTS (sha-pinned; verify FIRST ACTION)
1. target-sheet/CHARGE-TGT-REPRESENTATIONS-PANEL-v1.md
   sha256 pin 049a16ebac2eedf2 (amended with TJNE author-blind judge seat)
2. charges/_dispatch/prompt-TGT-reps-or.md (dispatch template; sha
   recorded at first read)

## REVIEW MANDATE (all three bodies address all three)
M1 CHARGE QUALITY — schema completeness, stance consistency (hypothesis-
   testing vs latent-support boundary; plank-to-bloc deferral; the five
   problematizations as accepted premises), acceptance falsifiers
   strength, seat-assignment soundness, fold-plan soundness (incl. the
   author-blind protocol: anonymization order, provenance re-attachment,
   whether TJNE sees the four on-record representations).
M2 TOKEN & COST EFFICIENCY — mechanically enforceable practices only:
   budget gates (turn caps, checkpoint metering), read scoping (which
   files each seat must read vs may read; the KNOWLEDGE-MAP layering vs
   whole-file reads), output-length discipline (per-candidate length
   caps? field-length caps?), redundancy elimination across the 4+1
   seats, cost-metering enforcement points. Each proposal must state the
   mechanical form (a gate line, a cap, a read-list) — never prose
   exhortation — and must NOT degrade output quality: identify which
   current language already protects quality so cuts don't remove it.
M3 IMPROVEMENTS — concrete amendments to charge elements (fewer/better
   fields, sharper falsifiers, missing lenses, unstated risks like
   cross-seat convergence from shared brief, diversity-constraint
   gaming, TJNE anonymization failure modes). Blocking vs advisory
   labeled, PA5/RVA conventions (Sx-Ay numbering, verdict
   SOUND-WITH-AMENDMENTS vocabulary).

## SEAT TASKS
- TA2 (architect-first): full M1-M3 pass, blocking-first. Verdict file
  reviews/verdict-TA2.md, write-first, marker last.
- TE2 (engineer): reads TA2's verdict, independently re-measures its
  claims against disk, concurs/dissent/extends per item, adds own
  findings. reviews/verdict-TE2.md.
- TJ2 (judge, independent-blind): does NOT read TA2/TE2. Independent
  pass over the subjects on M1-M3, then a meta-verdict on TA2/TE2 files
  after its own pass is written (two sections, own pass first).
  reviews/verdict-TJ2.md.
- Each body: NO-FETCH (repo files only), facts-only, determinism n/a
  (prose deliverable) but byte-stable close; metering block with
  measured usage.costUsd; ledger row; reply DONE-TA2 / DONE-TE2 /
  DONE-TJ2.

## ACCEPTANCE (falsifier each)
- [ ] All three M-mandates addressed by all three bodies. FALSIFIER:
      any mandate without a verdict section.
- [ ] Every efficiency proposal carries a mechanical form + a
      quality-protection note. FALSIFIER: any exhortation-only
      proposal, any cut without a named quality protection.
- [ ] Blocking/advisory labeled per finding. FALSIFIER: unlabeled
      material findings.
- [ ] TJ2's own pass written before its meta-verdict section.
      FALSIFIER: any reference to TA2/TE2 content in TJ2's own pass.
- [ ] Zero fetches; metering measured. FALSIFIER: any fetch event or
      UNMEASURED close.

## FOLD
Orchestrator folds verdicts (disk-adjudicates conflicts, e.g. two
bodies claiming different measured figures), produces
reviews/FOLD-TGT-REPS-QA.md with blocking amendment sets; amendments
apply to the representations-panel charge on PRINCIPAL RATIFICATION
ONLY; the representations panel re-pins and dispatches on principal
order.

## PINS
Session persisted; costUsd measured from opencode DB. Tiering: flash tier.
Cap 80 per seat. Write-first, marker last.
