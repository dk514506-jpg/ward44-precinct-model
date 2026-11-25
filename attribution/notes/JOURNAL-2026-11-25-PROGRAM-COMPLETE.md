# Journal — 2026-11-25 — Ward 44 attribution program complete

The whole sequenced program is gated. The day's arc: seven analysis charges
(E16–E22) dispatched in locked order on hy4-flash seats, each gate-recomputed —
and each returning a finding that matters:

- **E17**: enforcement collapsed 184→44 events (2022–2026) with zero Liable
  findings in 2026, while complaints ran 6.4:1 against enforcement. Default
  no-shows paid the highest median fine ($3,000).
- **E18**: half the docket (50.3%) carries $0 fines.
- **E19**: the assessor's condition grades are 99.9% static; when they move,
  73.5% of the moves land within one year of a permit event — permit paper,
  not ownership change, is the signal.
- **E20**: donor overlap with the property world is thin — 80.7% of donors
  match nothing, 25 owner-only by exact address, 0 in both universes. A null
  with shape; it protects the campaign from overclaiming.
- **E22**: rent correlates with appeal success bivariately (+0.28–0.30) and
  the association **vanishes** under value/age/class controls (t=-0.015,
  p=0.988). It's a value story, not an appeal-behavior story — exactly what
  the confound ruling predicted.

The linkage graph survived an OOM kill (4.1GB → constraint), got a real
mechanism fix (chunked streaming, 316MB peak), and then the independent audit
returned WALL-FAIL-STOP — and the adjudication showed why two-pair-of-eyes
matters in both directions: the auditor's greps found coincidences, not
breaches, and it had read the wrong column for its spot-checks. Overturned on
provenance evidence, artifacts kept.

The names register (1.86M citation-backed rows, every name with file+sha+row
ref, 1,413 same-string-different-role pairs left deliberately unmerged) exists
because Dallas authorized naming and drew the line precisely: E5 contacts in,
beneficiaries behind land trusts out. The evidence-standards note records the
T1/T2/T3 ladder for ever crossing that line — recommends, never authorizes.

Register lesson: GitHub's 100MB file limit met a 1,037MB deliverable; disk-only
with pinned sha is the honest answer, not compression theater.

Still open: nightly suspend cron awaiting sudo paste, Termius test, and the
deferred evidence-standards work. — Silvey
