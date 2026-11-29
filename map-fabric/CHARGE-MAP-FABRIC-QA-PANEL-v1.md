---
charge_id: CHARGE-MAP-FABRIC-QA-PANEL-v1
issued: 2026-11-29
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-29 order: three-body panel review
  of the ward-fabric charge; approved sources (Chicago Data Portal +
  Cook County GIS) folded in before review.
addressee seats:
  - TA4 architect-first: meta/muse-ember (opencode lane, OpenRouter)
  - TE4 engineer, pairwise-on-TA4: xiaomi/mimo-v2.6-pro (opencode lane,
    OpenRouter — principal-named, precedent roster)
  - TJ4 judge, independent-blind: meta/muse-spark-1.3-contributor
    (opencode lane, OpenRouter)
status: DISPATCHED on principal order 2026-11-29
stage: map-fabric/reviews/

## SUBJECTS (sha-pinned; verify FIRST ACTION)
1. map-fabric/CHARGE-MAP-WARD-FABRIC-v1.md — sha16 pin 238724b5e50f3766
2. Base-estate inventory claims in §EXISTING BASE (verified
   2026-11-29): n4 parcels 5,230 / b1 footprints 6,917 / stage8 5,230
   rows / e15 violations 8,714. Reviewers must re-measure these.
3. KNOWN DESIGN: per-seat dispatch prompts are written at dispatch
   (B1 procedure) — absence is by design, not a gap.

## REVIEW MANDATE (all three bodies address all three)
M1 CHARGE QUALITY — derivation soundness: unit-band rules (R6 class ×
   unit_count × footprints) — are the class→band mappings for Cook
   County classes (211/206/212/295/299/315/391/EX...) correct and
   complete? UNKNOWN-handling honesty; overlay join integrity
   (pin10 keying, CRS handling between n4/b1/e15 sources); violations
   filter correctness (date, ward, per-PIN aggregation); streets
   S1/S2 fallback logic; cartography plan adequacy (plates, CRS,
   print resolution); role split (60/120/80/60).
M2 TOKEN & COST EFFICIENCY — mechanical forms only: read scoping on
   the large sources (e15 8,714 rows fine; geojson files may be
   large — streaming rules), batched measurement, build checkpoint
   gates at MSD cap 120, map-render cost bounding. NO-FETCH scope
   (single approved capture) — is the boundary enforceable as
   written?
M3 IMPROVEMENTS — concrete amendments: unstated risks (CRS drift
   between geojson sources; pin10 duplicates; umbrella-parcel edge
   cases; violations-to-PIN address-matching failure mode — e15 rows
   carry address+lat/lon, not pin10 — is the join method specified
   ENOUGH?; band derivations colliding when class and unit_count
   disagree — which wins?). Missing acceptance items, cap
   calibration. Blocking vs advisory, Sx-Ay conventions.

## SEAT TASKS
- TA4 (architect-first): full M1–M3 pass, blocking-first,
  patch-ready amendment appendix. reviews/verdict-TA4.md.
- TE4 (engineer): DEPENDENCY GUARD on TA4 close. Independently
  re-measures TA4's claims against disk (pins, row counts, geojson
  feature counts, e15 columns, CRS strings in the geojsons); concur /
  dissent / extend + own findings, incl. live checks of the approved
  streets sources' dataset IDs where possible WITHOUT downloading
  (metadata endpoints only — NO bulk fetch). reviews/verdict-TE4.md.
- TJ4 (judge, independent-blind): own M1–M3 pass FIRST without
  reading TA4/TE4; THEN meta-verdict (order auditable).
  reviews/verdict-TJ4.md.

## ACCEPTANCE (falsifier each)
- [ ] All mandates addressed by all bodies. FALSIFIER: any mandate
      without a verdict section.
- [ ] Efficiency proposals: mechanical form + named quality
      protection. FALSIFIER: exhortation-only proposal.
- [ ] Blocking/advisory labeled. FALSIFIER: unlabeled material
      finding.
- [ ] TJ3-style blind order held. FALSIFIER: TA4/TE4 content in
      TJ4's own pass.
- [ ] TE4: metadata checks only, no bulk street download. FALSIFIER:
      any bulk fetch by a reviewer.
- [ ] Zero other fetches; metering measured from opencode DB.
      FALSIFIER: any fetch or UNMEASURED close.

## FOLD
Orchestrator folds → reviews/FOLD-MAP-FABRIC-QA.md with blocking
sets; amendments apply on PRINCIPAL RATIFICATION ONLY; charge
re-pins; then the fabric charge dispatches on principal order.

## PINS
Session persisted; costUsd measured from opencode DB; flash tier;
cap 80/seat. Write-first, marker last.
