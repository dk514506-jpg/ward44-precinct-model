---
charge_id: CHARGE-2E-WORKSPACE-CURATORSHIP-v1
subject: Workspace curation review — identify polish and organizing-infrastructure
  targets across the ward44 campaign
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directive 2026-11-24 Discord DM — authorize the
  curator and docent to review the project and identify polish/organizing needs
addressee_seats:
  - name: CURATOR seat
    definition: FIRST-CLASS PROFILE (commissioned 2026-11-24; role concept
      REVISED by principal direction the same day — the curator is the STEWARD
      OF THE EVIDENCE COLLECTION, modeled on the actual museum profession:
      acquisition decisions (with declared refusals), authentication
      (sha/gate receipts as certificates), cataloging (every object carries
      its entry), conservation (drift/staleness/duplication with prescribed
      treatments), and exhibition (what hangs together, in what order, under
      what labels, and WHY). Acquisitions/deaccessions/reorders are proposals
      to the principal, never self-applied. The earlier audit-only draft is
      superseded; SOUL.md governs.
    lane: profile ~/.hermes/profiles/curator/ (SOUL.md role contract);
      `cmd -p --yolo --tools-all` under that profile; session persisted;
      model live-resolved at dispatch.
  - name: DOCENT seat
    definition: FIRST-CLASS PROFILE (commissioned 2026-11-24; role concept
      REVISED by principal direction the same day — the docent INTERPRETS the
      collection for visitors, modeled on the actual museum profession:
      guided tours that tell the story connecting the objects, audience-aware
      (principal / campaign volunteer / journalist are different tours over
      the same evidence), every interpretive claim traceable to a collection
      object, mid-tour Q&A answered from the record, and interpretation beyond
      the evidence labeled as INTERPRETATION). The earlier navigability-audit
      draft is superseded; SOUL.md governs. The seat-caster roles.json row
      remains the casting rubric.
    lane: profile ~/.hermes/profiles/docent/ (SOUL.md role contract);
      `cmd -p --yolo --tools-all -m deepseek/deepseek-v4.1-flash`, session
      persisted, --max-turns 100. PRINCIPAL RULING 2026-11-24: flash tier
      assigned by Dallas directly — dated lane ruling overriding the
      roles.json micro cap for this dispatch.
status: STAGED — charge anatomy complete; dispatch awaits the principal's
  explicit order (standing law: authoring never launches)
stage: /home/greenknight/ward44-model
scope: review-only across /home/greenknight/ward44-model (excluding
  dossier-2e/slices/ seat workspaces with LIVE dispatched seats)

## PRIMARY OBJECTIVE

Produce a curated polish-and-organization report for the ward44 campaign
workspace: the curator audits the mechanical estate (skills, ledgers, scripts,
git hygiene, manifest/gate infrastructure) and the docent audits the human
navigability of the same tree (does the project explain itself to a newcomer).
The deliverable is a single prioritized proposal document. This charge
AUTHORIZES NO EDITS to the workspace — every recommendation is a proposal for
the principal to ratify into later charges. A report that lists only
cosmetic nits while a structural break (an ungated artifact, a stale ledger
claim, an unfindable deliverable) goes unnamed fails this charge.

## SECONDARY GOALS (dependency order)

- G1 CURATOR MECHANICAL AUDIT: inventory and assess —
  (a) repo hygiene: gitignore coverage (raw/ captures, large binaries),
      untracked-stray backlog (the pre-existing untracked dirs recorded at
      stage commits), commit/tag discipline vs the charter's stage protocol;
  (b) infrastructure reuse: which one-off scripts in the estate duplicate an
      existing instrument (render_map.py, charge_pins-style gates, census
      helpers) and which repeated patterns deserve promotion to named
      instruments;
  (c) ledger/manifest integrity: do ledger.md claims match disk (spot-check
      stage counts and hashes); are all manifests discoverable from one index;
  (d) skills-layer: which campaign procedures lived only in chat this session
      and should be promoted to skill entries (per the standing convention).
- G2 DOCENT NAVIGABILITY AUDIT: walk the tree as a newcomer —
  (a) entry points: can a fresh reader find CHARTER.md, the ledger, the
      current-stage state, and the deliverables in under two minutes? What is
      missing (a top-level README/index, a maps gallery index, a glossary of
      stage codes)?
  (b) artifact findability: are the 20+ tables, 10+ maps, and bundle zips
      discoverable and self-describing (naming, one-line purpose per file)?
  (c) dangling references: files referenced by ledger/manifests/reports that
      do not exist at the stated path (or under a different extension).
  (d) staleness: documents that describe superseded state without a
      SUPERSEDED marker.
- G3 CONSOLIDATED PROPOSAL: deliverables/workspace-curation-proposal.md —
  one prioritized table (P1 structural / P2 hygiene / P3 cosmetic), each row:
  finding, evidence (path+line), proposed fix, owning charge sketch, effort
  class. Separate section: INFRASTRUCTURE PROPOSALS — instruments worth
  commissioning (with the charter's instruments-over-one-offs rule applied).
  Separate section: THINGS THAT ARE FINE — explicitly cleared areas, so the
  principal sees the audit had a floor, not just a ceiling.

## RULING CONTEXT (do not reopen)

- REVIEW-ONLY. No file in the workspace is edited, moved, renamed, or deleted
  by either seat. The dossier-2e/slices/{census,context,historical}/
  directories hold LIVE or PENDING seat work — read-only, and their in-flight
  state is reported as observed, never tidied.
- The seats never run git write operations (status/log/diff are fine; no
  add/commit/checkout).
- Findings that would change locked decisions or principal rulings are routed
  to the principal as named questions, not fixed.
- Costs come from session ledgers at gate; seats never write cost figures.

## ACCEPTANCE (each with falsifier)

- A1 the proposal document exists with all three sections (prioritized table,
  infrastructure proposals, cleared-areas) and every finding row carries
  path-level evidence. FALSIFIER: a finding row without a resolvable
  path; a missing section.
- A2 curator audit covers the four domains in G1 with at least one measured
  observation each (counts, not adjectives — e.g. "N untracked paths",
  "M scripts duplicating pattern X"). FALSIFIER: any domain asserted with
  no count or example.
- A3 docent audit includes a timed newcomer walk (the seat records what path
  a fresh reader would take and where it stalls) and a dangling-reference
  list produced by an actual link-check pass, not by memory. FALSIFIER: a
  dangling-reference claim with no check method; a walk with no recorded path.
- A4 zero writes outside deliverables/workspace-curation-proposal.md and the
  close report. FALSIFIER: any other file modified (orchestrator diffs at
  gate; git status must show only the two deliverable paths as new).
- A5 every named question to the principal is explicitly marked NAMED
  QUESTION with a recommendation; no recommendation is silently applied.
  FALSIFIER: any proposal whose text implies it was or will be auto-applied.
- A6 close report (deliverables/close-report-curatorship.md) lists per-goal
  status, every declared gap, and ambiguities. FALSIFIER: any EMPTY slot
  carrying a value.

## NON-GOALS

- No edits, moves, deletions, renames anywhere in the workspace.
- No execution of the proposals (they become later charges if ratified).
- No touching live seat workspaces beyond read-only observation.
- No new skills installed or curated as part of this charge (the curator's
  skill-layer findings are PROPOSALS; actual skill promotion is a later
  gated step).

## DEFECT LEDGER

- D1: RESOLVED 2026-11-24: the DOCENT role exists in the estate (roof
  seat-caster roles.json, guided-tour role, micro cost cap) — the earlier
  "newly defined" claim was an authoring error, corrected by principal.
  The lane model id is live-resolved at dispatch within the micro cap.
- D2: the curator's consolidate mode is off by estate default; this charge
  uses the curator in status/audit mode only — no consolidation runs.
- D3: live seat workspaces (dossier-2e/slices/*) are moving targets; findings
  about them carry a timestamp and are marked SNAPSHOT.
- D4: untracked-stray backlog predates this campaign (recorded in earlier
  stage receipts); the audit classifies it, it does not clean it.

## MEASURED BASELINE (re-derive at disk; do not tune to match)

- Workspace: /home/greenknight/ward44-model, git repo, HEAD at the commit
  recorded in dossier-2e (re-derive with git log --oneline -1).
- Known pre-existing untracked strays: the raw/stage-* dirs and scratch
  quarantine recorded in earlier receipts. Re-derive the current list with
  git status --short; report the count.
