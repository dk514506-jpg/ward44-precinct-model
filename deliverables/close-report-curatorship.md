# CLOSE REPORT — CHARGE-2E-WORKSPACE-CURATORSHIP-v3 (G6)
# Owned by the CURATOR seat (closes last). Consolidates BOTH seats' per-goal status.

## STATUS AT CLOSE

- Curator seat: COMPLETE this run (2026-11-24). Deliverable:
  deliverables/curatorial-report-2e.md.
- Docent seat: COMPLETE (deliverable written after the curator's close-time
  check; read this run). Deliverable: deliverables/docent-legibility-review.md.

## PER-GOAL STATUS — CURATOR (self-reported, evidence in curatorial-report-2e.md)

- G1 ACQUISITION LEDGER: DONE. Every stage 0-8b plus the 2e slices covered with
  object counts; 10 unacquired gaps named with blockers (evictions pre-measured,
  aldermanic menu unlocated, speed-hump layer FOIA-blocked, historical slice pending,
  donor dossier v2 STAGED, etc.).
- G2 CATALOG REVIEW: DONE. 5 spot-checked ledger claims named before checking; all 5
  reproduce at disk (printed derivations in the report). 4 missing entries, 2 stale
  entries, 1 denominator legibility risk reported; treatments proposed, none applied.
- G3 CONSERVATION REPORT: DONE. All 16 baseline untracked entries classified
  (15 accession candidates, 0 refuse, 1 live-workspace snapshot file) with proposed
  dispositions; staleness, duplication and format risks (3.3MB interactive HTML,
  73.9MB fixed-width dump, 46MB slice CSV) recorded. Nothing moved or deleted.
- G4 EXHIBITION PROPOSALS: DONE. 3 proposals, 6/7/7 catalog references respectively,
  all 19 references verified to resolve at disk; one-sentence thesis each.
- G6 CLOSE REPORT: this file.
- Curator declared gaps: bundle-1 contents not exhaustively inventoried (ambiguity
  A-1); full raw-vs-verified sha sweep not run (proposed treatment); historical slice
  outputs absent at snapshot (ambiguity A-2).
- Curator ambiguities: A-1 (bundle-1 contents), A-2 (historical slice start state),
  A-3 (stage-2d ballots denominator), A-4 (stage-8b manifest) — recorded in
  curatorial-report-2e.md#AMBIGUITIES, none resolved silently.

## PER-GOAL STATUS — DOCENT (self-reported, evidence in docent-legibility-review.md)

- G5 LEGIBILITY REVIEW: DONE. Headline findings: 9 artifact classes
  first-contact-tested (tables CSVs, map PNGs, render code, manifests,
  deliverables, ledger, bundles, raw/verified archives, dossier-2e); a
  23-object walk log with per-object first-contact scores; a 14-question
  ledger (each question pinned to a named object, answered / not-answered /
  partial); 4 label proposals (L1-L4, exact proposed text, facts-only — plus
  an L5 ACS header in the prioritized fix list); facts-only grep 0 hits.
  Notable findings: verified/ holds stages 1, 2, 4, 5 only while the ledger
  records PASS gates through 8b — stages 7/8b gate-passed copies are absent
  from verified/ (Question Q10 / label proposal L4); interactive HTML render
  verification remains an open gap (Q6/L3 — structural check only, no
  browser-render check, plus a recorded principal-side load failure).
- Docent declared gaps: maps/*.png in-image content read for only 2 of the
  family (f5a, p8b_44002) — the rest covered via maps/README.md one hop
  away; bundle-3 zip README not byte-compared against maps/README.md
  (ambiguity A-1); stage-2d manifest question texts not read (existence
  recorded via ledger); HEAD baseline differs from the charge's authoring
  HEAD (ambiguity A-3, reported not tuned).
- Docent ambiguities (from docent-legibility-review.md#AMBIGUITIES): A-1
  (bundle-3 zip README vs live maps/README.md divergence),
  A-2 (verified/ absence for stages 7-8b — deliberate design vs incomplete
  provenance move), A-3 (HEAD baseline drift: charge 4ab6a68 vs observed
  5451b84 docent / d8f1e2e curator), A-4 (p8 vs p8b static families —
  superseded reading unsupported by an on-object marker). None resolved
  silently.

## CONSOLIDATED AMBIGUITIES

- From the curator (4): A-1, A-2, A-3, A-4 as listed above.
- From the docent (4): A-1 bundle-3 zip README vs maps/README.md divergence;
  A-2 verified/ stages 7/8b absence (deliberate scope vs incomplete
  provenance move); A-3 HEAD baseline drift across charge authoring and both
  seat runs; A-4 p8/p8b supersession without on-object markers — recorded in
  docent-legibility-review.md#AMBIGUITIES, none resolved silently.
- Cross-seat factual disagreements: none observed. The two seats' overlapping
  observations (HEAD drift, verified/ stage coverage, dossier-2e slice
  snapshot growth) are consistent per the docent's cross-seat notes; the
  docent's A-2 overlaps the curator's G1/G3 territory and both report the
  same measured state. Adjudicator for any later disagreement: the
  orchestrator, by measuring the disputed point at disk (charge AMBIGUITY
  DISCIPLINE section).

## WRITE BOUNDARY (A6) — re-measured at close

- HEAD at close: 5451b84 (moved from the A0 baseline d8f1e2e by another party's
  commit mid-run; this seat ran no git write operations).
- git status --short at close: the only new entries beyond the A0 baseline are the
  curator's two deliverable paths plus new untracked paths under
  dossier-2e/slices/historical/ (another seat's live workspace — SNAPSHOT rule,
  excluded from the write check). One baseline entry, raw/stage-8/, left the
  untracked set via the other party's commit.
- Facts-only grep gate: 0 hits in both curator deliverables
  (deliverables/curatorial-report-2e.md, deliverables/close-report-curatorship.md).
