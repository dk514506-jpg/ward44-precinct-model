---
dispatch_id: DISPATCH-2E-SEATD-v1
charge_contract: /home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md
  (sha ec304c9cef85e6209b7d28b98615b7fb508e432dc9a8dd702a596df6dc99ffbe — THE
  CHARGE WINS; this dispatch binds roles, sequencing and file ownership, it
  does not alter the contract)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal), directive 2026-11-24 — decompose Seat D across
  subagents using the estate's existing profile roles
status: STAGED — dispatch awaits the principal's explicit order
stage: /home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership

## ROLE ASSIGNMENT (existing first-class profiles; one role per phase)

| Phase | Profile | Role in this dispatch | Turn cap |
|---|---|---|---|
| 1 | BUILDER (~/.hermes/profiles/builder/) | executes the charge's computations G0-G6: verification, owner-year table, clusters, reduction history, appeal-decision facts, ratios, class shifts — all output CSVs | 120 |
| 2 | MECHANIC (~/.hermes/profiles/mechanic/) | independent verifier: re-runs key computations from the frozen inputs with its own code, reproduces headline numbers, checks shas + write boundary + grep gate; self-reports from Phase 1 carry zero weight | 90 |
| 3 | AUTHOR (~/.hermes/profiles/author/) | assembles the facts-only deliverables from the MECHANIC-VERIFIED outputs: ownership-reduction-appendix.md + close-report-d.md (G7); numbers are quoted from verified CSVs, never recomputed | 90 |
| — | ADJUDICATOR (~/.hermes/profiles/adjudicator/) | STANDBY — dispatched only if Phase 2's verification disagrees with Phase 1's outputs on a measured fact; adjudicates by measuring at disk per the campaign rule | as needed |

Model lane: profile seats run via `hermes -p <role> -z "<brief>" --in
/home/greenknight/ward44-model --yolo`, seated on each profile's own default
model (~z-ai/glm-flash-latest on Nous) per the principal's standing ruling of
2026-11-24 (profile seats routed via Nous use the profile's own model).
Compute note: Phase 1's brief instructs ~/miniconda/bin/python + chunked reads.

## SEQUENCING (linear; each phase gates before the next)

1. BUILDER: first action = G0 sha verification of ALL frozen inputs (charge
   table + pinned R6/stage8 shas); any mismatch = STOP, report NOT-DONE.
   Deliverables (all in its workspace): owner_year.csv, ownership_clusters.csv,
   appeal_reductions.csv, reduction_by_owner.csv, reduction_by_cluster.csv,
   appeal_decisions.csv, sale_ratios.csv, class_shifts.csv, close-builder.md
   (per-goal status, AMBIGUITIES, HANDOFF block: paths + shas + row counts +
   the join/rollup code printed verbatim).
2. Orchestrator gate: reproduce every handoff sha; spot-check one acceptance
   falsifier mapped to each goal (A0-A6); record in GATES-2e.md.
3. MECHANIC: re-derives AT LEAST: the cluster count and top-10 clusters by PIN
   count, one full reduction history for a named pin10 (its own code, from
   frozen inputs), one ratio row, the class-shift count, all handoff shas, the
   write boundary (git status vs builder's recorded baseline), the grep gate.
   Verdict file: d-ownership/verification-mechanic.md with
   REPRODUCED/DISCREPANT per check. Any DISCREPANT = ADJUDICATOR dispatch.
4. AUTHOR: writes ownership-reduction-appendix.md (facts-only, grep gate,
   dossier-overlap section labeled by mechanism) + close-report-d.md
   (consolidating all phases' statuses from their close files, AMBIGUITIES,
   HANDOFF). Numbers quoted from MECHANIC-VERIFIED outputs with their source
   CSV named; the author recomputes nothing.

## ALWAYS-ON RULES (verbatim for every seat)

- The charge is the contract; THE CHARGE WINS over this dispatch on conflict —
  report the conflict, never resolve silently.
- Write files first, in small appends (<= 2 KB), verifying growth; never pipe
  a command whose exit code carries meaning; never clean up — files on disk
  are the deliverable; NEVER rm/delete; never run git write operations
  (status/log/diff fine).
- Writable scope: Phase 1 = d-ownership/ except verification-mechanic.md;
  Phase 2 = d-ownership/verification-mechanic.md ONLY; Phase 3 =
  d-ownership/ownership-reduction-appendix.md + close-report-d.md ONLY.
  Reads of the whole repo are fine; writes outside the named paths fail the
  gate.
- Facts-only grep list (charge-inline) applies to every deliverable; zero hits.
- Record ambiguities in your own close/verdict file under AMBIGUITIES; never
  resolve silently; never stall.
- Absolute paths only; never trust a CLI default model id; batch probes;
  compute with ~/miniconda/bin/python and chunked reads on the large captures.
- No cost figures written by seats.

## HANDOFF CONTRACT

Each phase's close/verdict file ends with a HANDOFF block: artifact paths +
sha256 + row counts + one-line per-goal status. The orchestrator gates the
block before launching the next phase and records results in GATES-2e.md.
Phase 2's verdict is the gate for Phase 3 (the author writes only from
verified numbers).
