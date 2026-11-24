---
dispatch_id: DISPATCH-2E-DONOR-DOSSIER-v1
charge_contract: /home/greenknight/ward44-model/dossier-2e/CHARGE-2E-DONOR-DOSSIER-v2.md
  (sha 8295b4984875ee725757301f9b15fe3feb3d1ada99af8b39c73bfa63411b02b9 — THE
  CHARGE WINS; this dispatch binds seats and sequencing, it does not alter the
  contract; sha updated 2026-11-24 after the G5 all-donors scope clarification,
  principal-directed)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — assembly-line decomposition approved 2026-11-24
status: STAGED — dispatch awaits the principal's explicit order
stage: /home/greenknight/ward44-model/dossier-2e
workspaces:
  - seat A: dossier-2e/dossier-work/a-census/
  - seat B: dossier-2e/dossier-work/b-crossmatch/
  - seat C: dossier-2e/dossier-work/c-assembly/
lane_all_seats: cmd -p --yolo --tools-all -m deepseek/deepseek-v4.1-flash,
  session PERSISTED, turn caps per seat below. Model id live-resolved against
  the cmd catalog immediately before each phase's launch.
sequencing: STRICTLY LINEAR A -> B -> C. Each phase launches only after the
  previous phase's gate PASS (orchestrator gates: sha reproduction of handoff
  artifacts + falsifier spot-checks). A stalled or failed phase STOPS the line;
  no phase may substitute another's work.

## ROLES AND FILE OWNERSHIP (disjoint; violations are gate FAILs)

- SEAT A — CENSUS & ROSTER (charge G0, G1, G2; --max-turns 100)
  owns: a-census/**, tables/donor_census.csv, tables/donor_entity_roster.csv
  (written under its workspace; orchestrator promotes to dossier-2e/tables/ at
  gate). G0 scope: NEW retrievals only (ISBE D-2 filings, Socrata p9p7-vfqc,
  SOS entity lookups) — the frozen reference material is already manifest-locked
  (REFERENCE-MANIFEST-2e.csv, sha 5feb9211...) and must NOT be re-manifested or
  re-retrieved.
  handoff artifacts (sha-pinned in its own manifest, verified by orchestrator
  before B launches): donor_census.csv, donor_entity_roster.csv (with Peak/JBJ
  resolution rows), a-census/source_manifest_a.csv, close section in
  a-census/close-a.md.
- SEAT B — CROSS-MATCH (charge G3 + G3c; --max-turns 100)
  owns: b-crossmatch/**, tables/donor_property_hits.csv,
  tables/donor_tier2_unverified.csv (promoted at gate).
  inputs (frozen): A's roster + REFERENCE-MANIFEST-2e.csv objects. FIRST ACTION:
  verify every reference-manifest sha and A's handoff shas reproduce; mismatch =
  STOP, report NOT-DONE, never re-retrieve.
  executes: the charge's JOIN clause exactly — DONOR-role name joins, the
  declaration_id recovery (dwt7-rycp), the roster x SLICE-J tax-sale join
  (principal ruling), JOIN ROLE RULE (historical/context never name-joined);
  prints the join code it ran; G3c CRS verification tier per the charge
  (per-entity queries, courtesy delays, no bulk, free summaries only).
  handoff: donor_property_hits.csv, donor_tier2_unverified.csv,
  b-crossmatch/close-b.md with join code + match counts.
- SEAT C — NEWS & ASSEMBLY (charge G4, G5, G6; --max-turns 100)
  owns: c-assembly/**, deliverables/donor-development-dossier.md,
  dossier-2e/close-report-2e.md (promoted at gate).
  inputs: B's hits + tier-2 files, A's roster/census. FIRST ACTION: same sha
  verification of its inputs.
  executes: G4 news ties (URL + date + verbatim sentence per tie; 403/bot-block
  -> UNVERIFIED-RESOLUTION -> tier-2), G5 dossier assembly (per-entity sections,
  RESOLUTIONS section for Peak/JBJ and every ABSENT-DECLARED entity, UNVERIFIED
  TIER-2 appendix, FACTS ONLY banner), G6 close report schema per the charge.
  G6 records BOTH prior seats' per-goal status from their close files
  (consolidation, not re-derivation).

## ALWAYS-ON RULES (binding on every seat, verbatim)

- The charge document is your contract; "THE CHARGE WINS" over this dispatch
  where they conflict — report the conflict, never resolve it silently.
- Write files first, in small appends (<= 2 KB), verifying growth after each;
  never pipe a command whose exit code carries meaning; never clean up — files
  on disk are the deliverable.
- Record ambiguities in your own close file under AMBIGUITIES (both readings +
  evidence + the reading you proceeded on); never resolve silently; never stall.
- Facts-only: the charge's grep list applies to every deliverable; zero hits.
- Absolute paths only; never trust a CLI default model id; never run git write
  operations; never issue rm/delete; no cost figures written by seats.
- Batch probes (< 6 tool results per turn); one model per session; facts already
  verified in the charge are cited, not re-measured.
- If your input artifact is absent or unverified when you start: STOP and report
  NOT-DONE with the named blocker — never substitute another phase's work.

## HANDOFF CONTRACT

Each phase's close file ends with a HANDOFF block: artifact paths + sha256 +
row counts + the one-line status of each of its goals. The orchestrator gates
the block (reproduces shas, spot-checks one falsifier per charge-acceptance
item mapped to that phase) before launching the next seat. Gate results are
recorded in dossier-2e/GATES-2e.md.

## COST

Per-seat cost measured from session ledgers (usage.costUsd) at each phase gate;
breach of the campaign's cost discipline is a gate FAIL blocking the next
phase, waivable only by explicit principal amendment. Expected order of
magnitude per seat: $0.02-$0.05 (measured run rate this campaign).
