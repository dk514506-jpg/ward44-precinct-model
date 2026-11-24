---
charge_id: CHARGE-2E-WORKSPACE-CURATORSHIP-v2
supersedes: CHARGE-2E-WORKSPACE-CURATORSHIP-v1 (kept for provenance; v1's
  audit/navigability role concepts were REPLACED by principal direction
  2026-11-24 with profession-accurate definitions — curator as steward of the
  evidence collection, docent as interpreter for visitors; SOUL.md contracts
  of both profiles already carry the revised concepts)
subject: Curation of the ward44 evidence collection — acquisition audit,
  cataloging, conservation review, and the first guided tours
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directives 2026-11-24 — commission curator and
  docent as first-class profiles; revise the role concepts to the actual
  museum professions; then review the project for polish and organization
addressee_seats:
  - CURATOR seat — profile ~/.hermes/profiles/curator/ (SOUL.md governs)
  - DOCENT seat — profile ~/.hermes/profiles/docent/ (SOUL.md governs);
    cmd -p --yolo --tools-all -m deepseek/deepseek-v4.1-flash, --max-turns 100
    (flash tier per dated principal lane ruling, overriding the roles.json
    micro cap)
status: STAGED — dispatch awaits the principal's explicit order
stage: /home/greenknight/ward44-model
scope: read-only across /home/greenknight/ward44-model; LIVE seat workspaces
  under dossier-2e/slices/* observed as timestamped snapshots, never tidied

## PRIMARY OBJECTIVE

The curator conducts the first formal stewardship review of the campaign's
evidence collection — every verified dataset, gate receipt, manifest, map and
deliverable is an OBJECT — and issues a curated state-of-the-collection report:
acquisition ledger (what entered, what was refused, what gaps remain
unacquired), catalog quality (does every object carry its entry), conservation
report (drift, staleness, duplication, format decay, with prescribed
treatments), and an exhibition proposal (which objects hang together for the
campaign's next decisions, under what labels, and why — e.g. a dossier
exhibition, a displacement exhibition, a ground-game exhibition).
The docent then gives the collection its FIRST GUIDED TOURS: narrated walks
through the actual artifacts, audience-aware, every interpretive claim tied to
an object on the record. Deliverable: one curatorial report + one tour
document (the principal's tour), plus the tour's offer list for other
audiences. A report or tour whose claims cannot be traced to objects on disk
fails this charge.

## SECONDARY GOALS (dependency order)

- G1 ACQUISITION LEDGER (curator): reconcile what the collection holds vs what
  the campaign touched. For each stage (0-8b, 2e slices): objects acquired
  (count + key artifacts), objects refused or quarantined (with reasons), and
  UNACQUIRED GAPS the campaign's own questions imply (e.g. evictions = declared
  gap; aldermanic menu = unlocated; speed-hump layer = FOIA-blocked) — each
  named as a curatorial acquisition decision awaiting the principal, not a
  defect.
- G2 CATALOG REVIEW (curator): does every object carry its catalog entry?
  Manifests, sha pins, ledger claims vs disk reality (spot-check stage counts),
  one-line purpose per table/map, single discoverable index. Report entries
  missing, stale, or contradictory, with prescribed treatments.
- G3 CONSERVATION REPORT (curator): condition survey — stale documents
  describing superseded state, duplicate objects, format risks (3.3MB
  interactive HTML, fixed-width dumps), untracked-stray backlog classified as
  ACCESSION CANDIDATES vs REFUSE (each candidate with a proposed disposition;
  nothing moved or deleted).
- G4 EXHIBITION PROPOSAL (curator): 2-3 proposed exhibitions for the current
  campaign moment (e.g. "The Displacement Case" — census leg + parcel sales +
  permits; "Follow the Money" — donor census + PTAX + tax-sale buyers once the
  dossier lands; "Ground Game" — target-sheet inputs), each naming its objects
  (by catalog reference), its intended visitor, and the thesis of the
  juxtaposition.
- G5 FIRST GUIDED TOURS (docent): deliverables/docent-tour-principal.md — a
  narrated walk through the actual collection for the principal's decision
  context: stops at named objects (opened and cited), the story that connects
  them (the campaign's evidentiary arc: who lives here, what changed, who
  bought, what the voters said), and honest stops where the collection is
  silent. Plus docent-tour-offers.md listing the volunteer tour and journalist
  tour as described offers (not written). Interpretation beyond the evidence
  is labeled INTERPRETATION.
- G6 CLOSE REPORT: deliverables/close-report-curatorship.md — per-goal status,
  declared gaps, ambiguities. No cost figures from the seats.

## RULING CONTEXT (do not reopen)

- REVIEW-AND-PROPOSE: no file in the workspace is edited, moved, renamed or
  deleted; acquisitions, deaccessions, conservation treatments and exhibition
  builds all await ratified rulings (later charges).
- The seats never run git write operations. Live slice workspaces are
  read-only snapshots with timestamps.
- Messaging stays EDITORIAL-ONLY territory of the principal: the docent's
  tours narrate evidence; they do not write campaign messaging.
- Facts-only guardrail applies verbatim to the tour document (the dossier
  charge's grep list), except that the tour may carry labeled INTERPRETATION
  paragraphs — the label is what makes them honest.

## ACCEPTANCE (each with falsifier)

- A1 acquisition ledger covers every stage plus the 2e slices, each with
  object counts and named refusals/gaps. FALSIFIER: a stage absent from the
  ledger; a gap claim without the named blocker.
- A2 catalog review includes at least 5 spot-checked ledger claims re-derived
  at disk, with discrepancies reported as measured. FALSIFIER: a spot check
  with no printed derivation, or a discrepancy reconciled instead of reported.
- A3 conservation report classifies every untracked stray path (measured via
  git status) as accession-candidate or refuse with a proposed disposition.
  FALSIFIER: an unclassified path; a disposition applied rather than proposed.
- A4 exhibition proposals each name >= 5 objects by catalog reference and a
  one-sentence thesis. FALSIFIER: an exhibition of unnamed objects or without
  a thesis.
- A5 the tour document cites >= 10 distinct objects by path, each actually
  opened (the docent's walk log records what was opened); every number in the
  tour traces to a cited object; interpretive paragraphs carry the
  INTERPRETATION label. FALSIFIER: an untraceable number; a claimed stop whose
  object is not in the walk log; an unlabeled inference.
- A6 zero writes outside the three deliverable paths + close report.
  FALSIFIER: any other file modified (git status at gate shows only the
  deliverables as new).

## NON-GOALS

- No edits, moves, deletions, or exhibition construction (later charges).
- No campaign messaging, framing, or recommendations (editorial layer is the
  principal's).
- No touching live seat workspaces beyond observation.

## DEFECT LEDGER

- D1: role concepts were revised mid-authoring by the principal (v1's
  audit/navigability drafts superseded); the profiles' SOUL.md contracts are
  the governing definitions — this charge defers to them on any conflict.
- D2: the curator's own catalog-review scope overlaps the orchestrator's
  ledger.md; findings there are proposals, ledger.md remains
  orchestrator-owned.
- D3: live slice workspaces are moving targets; SNAPSHOT-marked observations.
- D4: the dossier charge (v2) is not yet dispatched; the docent's tour covers
  the collection as it stands at walk time and notes the dossier as pending.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- HEAD commit, stage count (ledger.md sections), table count, map count,
  untracked-stray count: all re-derived by the seats at walk time and printed.
