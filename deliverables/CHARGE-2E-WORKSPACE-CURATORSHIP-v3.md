---
charge_id: CHARGE-2E-WORKSPACE-CURATORSHIP-v3
supersedes: CHARGE-2E-WORKSPACE-CURATORSHIP-v2 (kept for provenance; v3 fixes
  judge round 3's 10 findings — objective/gate contradictions, missing curator
  lane, untriggerable A6 baseline, unnamed catalog namespace, coordination gaps)
subject: Curation of the ward44 evidence collection — acquisition audit, cataloging,
  conservation review, exhibition proposals, and the legibility review
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directives 2026-11-24 — first-class curator and
  docent profiles; curator = steward of the evidence collection; docent =
  LEGIBILITY (first-contact tests, wayfinding, question ledgers, label
  proposals — NOT narration)
addressee_seats:
  - CURATOR seat — profile ~/.hermes/profiles/curator/ (SOUL.md governs);
    lane: cmd -p --yolo --tools-all -m deepseek/deepseek-v4.1-flash, session
    persisted, --max-turns 100.
  - DOCENT seat — profile ~/.hermes/profiles/docent/ (SOUL.md governs; the
    seat-caster roles.json row is the casting rubric); lane: hermes -p docent
    one-shot under the docent profile, model ~z-ai/glm-flash-latest on Nous
    (PRINCIPAL RULING 2026-11-24: profile seats routed via Nous are seated on
    the profile's own model, GLM-flash-latest — replaces both the flash-tier
    cmd-lane ruling and the mimo substitution for the docent dispatch),
    session persisted, --max-turns 100.
status: STAGED — dispatch awaits the principal's explicit order
stage: /home/greenknight/ward44-model

## PRIMARY OBJECTIVE

The CURATOR conducts the first formal stewardship review of the campaign's
evidence collection — every verified dataset, gate receipt, manifest, map and
deliverable is an OBJECT — and issues a curated state-of-the-collection report:
acquisition ledger (what entered, what was refused, what gaps remain
unacquired), catalog review (does every object carry its entry), conservation
report (drift, staleness, duplication, format decay, with prescribed
treatments), and exhibition proposals (which objects hang together for the
campaign's next decisions, under what labels, and why).
The DOCENT conducts the legibility review: the collection tested for
understandability by a visitor who has never seen it — first-contact tests,
wayfinding maps, question ledgers, and facts-only label proposals. No narration,
no tour documents, no audience offers. A report whose claims cannot be traced
to objects on disk fails this charge.

## DELIVERABLE PATHS (exhaustive; writes outside them fail A6)

- CURATOR: deliverables/curatorial-report-2e.md
- DOCENT: deliverables/docent-legibility-review.md
- G6 close report: deliverables/close-report-curatorship.md (owned by the
  CURATOR seat, which closes last; it records the docent's per-goal status
  from the docent's own close section, not by re-deriving it)

## SECONDARY GOALS (dependency order)

- G1 ACQUISITION LEDGER (curator): reconcile what the collection holds vs what
  the campaign touched, per stage (0-8b, 2e slices): objects acquired (count +
  key artifacts), refused/quarantined objects (with reasons), and UNACQUIRED
  GAPS the campaign's own questions imply (evictions = pre-measured gap;
  aldermanic menu = unlocated; speed-hump layer = FOIA-blocked) — each named as
  a curatorial acquisition decision awaiting the principal, not a defect.
- G2 CATALOG REVIEW (curator): does every object carry its entry? Manifests,
  sha pins, ledger claims vs disk reality. CATALOG REFERENCE CONVENTION
  (binding for G2/G4 and both seats): an object is cited as one of
  manifests/<file>, tables/<file>#<row-id-or-line>, maps/<file>,
  deliverables/<file>, or ledger.md#<stage-heading>. Report entries missing,
  stale, or contradictory, with prescribed treatments.
- G3 CONSERVATION REPORT (curator): classify every untracked stray path
  (measured via git status --short at run time) as ACCESSION CANDIDATE or
  REFUSE, each with a proposed disposition; plus staleness (documents
  describing superseded state without a SUPERSEDED marker — quote both texts),
  duplication, and format risks (3.3MB interactive HTML, fixed-width dumps).
  Nothing is moved or deleted.
- G4 EXHIBITION PROPOSALS (curator): 2-3 proposed exhibitions for the current
  campaign moment (e.g. "The Displacement Case" — census leg + parcel sales +
  demolitions; "Follow the Money" — donor census + PTAX + tax-sale buyers,
  pending the dossier; "Ground Game" — target-sheet inputs), each naming >= 5
  objects by catalog reference and a one-sentence thesis of the juxtaposition.
- G5 LEGIBILITY REVIEW (docent): (a) FIRST-CONTACT TEST over each artifact
  class (tables, maps, manifests, deliverables, bundles): what can an
  uninformed reader determine from the object alone in its first minute —
  name, source, date, meaning of columns/legend, trust signal — and what
  fails; (b) WAYFINDING MAP of the actual paths between objects, produced by
  traversal (walk log records every file opened), with broken/missing links
  named at both endpoints; (c) QUESTION LEDGER — >= 10 questions a visitor
  would ask at specific exhibits, each tied to a named object, and whether the
  object or a label answers it; unanswered questions become LABEL PROPOSALS
  with exact proposed text; (d) a prioritized legibility fix list (which label,
  on what object, removes the most confusion).
- G6 CLOSE REPORT (curator): deliverables/close-report-curatorship.md — both
  seats' per-goal status, every declared gap, ambiguities encountered.

## AMBIGUITY DISCIPLINE (SOUL.md override for this charge)

The SOUL.md ambiguity-file rule is satisfied per-seat for this charge: each
seat records ambiguities in ITS OWN deliverable under a heading "AMBIGUITIES"
(both readings + evidence + the non-goal-adjacent reading taken). There is no
shared ambiguities file; the curator's G6 consolidates them. If the two seats
DISAGREE on a fact (e.g. a path exists per one seat, not the other), neither
resolves it: both record it, and the ORCHESTRATOR adjudicates at gate by
measuring the disputed point at disk — the adjudicator for cross-seat
disagreement is the orchestrator, named here.

## FACTS-ONLY GUARDRAIL (binding, inline)

All deliverables are FACTS-ONLY. Fixed-string grep list applied to both
deliverables at gate: [gentrif, corrupt, pay-to-play, kickback, upscale,
displac, speculat, patronage, shady, scheme, "tied to", "linked to",
"bought the alderman", capture] — zero hits required, NO verbatim-quote
carve-out in this charge (label proposals describe provenance, coverage,
method and limits only). No prose sentence may appear outside a fact-bearing
field or a label-proposal field. The single exception: if a SOUL.md-mandated
observation requires a labeled INTERPRETATION paragraph, it must carry the
literal heading prefix "INTERPRETATION:" and is exempt from the grep ONLY
within that paragraph.

## RULING CONTEXT (do not reopen)

- REVIEW-AND-PROPOSE: no file is edited, moved, renamed or deleted;
  acquisitions, deaccessions, treatments and exhibition builds await ratified
  rulings (later charges).
- The seats never run git write operations (status/log/diff fine).
- LIVE-WORKSPACE SNAPSHOT RULE (definitional, judge round 3): a "snapshot" is
  a TIMESTAMPED OBSERVATION written into the seat's own deliverable (path,
  observation, timestamp) — never a file copy. Findings about
  dossier-2e/slices/* workspaces carry the observation timestamp and are
  marked SNAPSHOT; they are excluded from A6's write check (those files are
  another seat's live work).
- Messaging stays the principal's editorial layer. The docent's label
  proposals describe; they do not frame.

## ACCEPTANCE (each with falsifier)

- A0 WRITE-BOUNDARY BASELINE: each seat, as its FIRST ACTION, records in its
  own deliverable the observed git HEAD (git rev-parse --short HEAD) and its
  full `git status --short` output at start. A6 is graded against that
  recorded baseline: the gate re-runs git status and requires that the only
  NEW entries beyond the baseline are the seat's own deliverable path (and,
  for the curator, the close report). FALSIFIER: any new modified/untracked
  path not in the baseline and not the seat's deliverable; a missing baseline.
- A1 acquisition ledger covers every stage plus the 2e slices, each with
  object counts and named refusals/gaps. FALSIFIER: a stage absent from the
  ledger; a gap claim without the named blocker.
- A2 catalog review includes exactly the 5 spot-checked ledger claims it
  names in a list BEFORE checking (e.g. stage row counts, manifest shas), each
  with its printed derivation at disk. FALSIFIER: fewer than 5 named claims
  checked; any check without a printed derivation; any discrepancy reconciled
  instead of reported.
- A3 conservation report classifies EVERY path in the measured git status
  stray set as accession-candidate or refuse with a proposed disposition.
  FALSIFIER: an unclassified path; a disposition applied rather than proposed.
- A4 exhibition proposals: >= 2 proposals, each naming >= 5 objects by catalog
  reference (per the G2 convention) and a one-sentence thesis. FALSIFIER: an
  exhibition with fewer than 5 resolvable references or no thesis.
- A5 legibility review: FIRST-CONTACT results for EVERY artifact class the
  docent enumerates at start (the class list is part of the deliverable); a
  wayfinding map whose walk log names every file opened (>= 15 files);
  >= 10 question-ledger entries each tied to a named object; >= 3 label
  proposals with exact proposed text. FALSIFIER: an artifact class with no
  first-contact result; a wayfinding or question entry whose object was not
  opened per the walk log; fewer than the named minimums; a label proposal
  with editorial language (grep list above).
- A6 write boundary (graded against A0 baselines; snapshot-rule observations
  about live workspaces are observations, not writes). FALSIFIER: any new
  modified/untracked path beyond the baseline and the seat's own deliverables.
- A7 close report exists, covers both seats' per-goal status, declared gaps,
  and consolidated ambiguities. FALSIFIER: a seat's goals absent from the
  close report.

## NON-GOALS

- No edits, moves, deletions, or exhibition construction (later charges).
- No campaign messaging, framing, or recommendations (editorial layer is the
  principal's).
- No touching live seat workspaces beyond timestamped observation.

## DEFECT LEDGER

- D1: role concepts were revised twice by the principal during authoring; the
  profiles' SOUL.md contracts govern on role-concept conflict, and this v3's
  objective/G5 now match them (v2's residual tour language removed).
- D2: the curator's catalog-review scope overlaps the orchestrator's ledger.md;
  findings there are proposals; ledger.md remains orchestrator-owned.
- D3: the dossier charge v2 is STAGED (not dispatched) as of this charge's
  authoring — verified at disk 2026-11-24; the docent's review notes it as a
  pending object, and the tour-of-record distinction is moot under the
  legibility mandate.
- D4: pre-existing untracked strays predate this campaign; the conservation
  report classifies them, it does not clean them.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- HEAD at authoring: 4ab6a68 (re-derive with git rev-parse --short HEAD; report
  any difference). Stage count, table count, map count, untracked-stray count:
  all re-derived by the seats at run time and printed.
