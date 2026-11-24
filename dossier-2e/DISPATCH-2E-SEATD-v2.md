---
dispatch_id: DISPATCH-2E-SEATD-v2
supersedes: DISPATCH-2E-SEATD-v1 (phase shape decomposed per principal: 90-120
  turn phases broken into micro-seats of one goal each, 15-40 turns, tracked
  in the campaign todo list D1-D10)
charge_contract: /home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md
  (sha ec304c9cef85e6209b7d28b98615b7fb508e432dc9a8dd702a596df6dc99ffbe — THE
  CHARGE WINS)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — decompose further; todo lists + criteria of
  success per unit
status: STAGED — dispatch awaits the principal's explicit order
stage: /home/greenknight/ward44-model/dossier-2e/dossier-work/d-ownership

## MICRO-SEAT PLAN (todo items D1-D10; each is ONE goal, its own brief, its
## own gate. The authoritative todo with success criteria lives in the
## campaign todo list; the brief for each micro-seat embeds ITS item verbatim
## plus the shared always-on rules.)

| todo | seat (profile) | goal (charge) | cap | handoff |
|---|---|---|---|---|
| D1 | builder | G0 verification + G1 owner-year table | 15 | owner_year.csv + verification table |
| D2 | builder | G2 clusters | 20 | ownership_clusters.csv |
| D3 | builder | G3 reduction history | 30 | appeal_reductions.csv + by-owner/by-cluster |
| D4 | builder | G4 appeal-decision facts | 20 | appeal_decisions.csv |
| D5 | builder | G5 ratios + G6 class shifts | 20 | sale_ratios.csv + class_shifts.csv |
| D6 | orchestrator | gate D1-D5 | — | GATES-2e.md entry |
| D7 | mechanic | boundary + shas + grep | 15 | verification-mechanic.md part 1 |
| D8 | mechanic | independent numeric reproduction | 30 | verification-mechanic.md part 2 (REPRODUCED/DISCREPANT per check) |
| D9 | author | appendix + close report (from D7/D8-verified outputs ONLY) | 40 | ownership-reduction-appendix.md + close-report-d.md |
| D10 | orchestrator | final gate + promote | — | GATES-2e.md close entry |

## SHARED BRIEF TEXT (embedded in every micro-seat brief, verbatim)

- You are one micro-seat of an assembly line executing ONE goal of
  CHARGE-2E-SEATD-OWNERSHIP-v1 (read it first; THE CHARGE WINS). Your brief
  names your single goal, its success criteria, and your exact writable paths.
- First action (all builder seats): G0 sha verification of every frozen input
  (charge table + pinned R6/stage8 shas); print the 12-line table; any
  mismatch = STOP and report NOT-DONE.
- Writable scope: ONLY your named output files under
  dossier-2e/dossier-work/d-ownership/. Never git write; never rm/delete; no
  cleanup; no cost figures. Absolute paths only.
- Facts-only grep list (charge-inline, zero hits) applies to your outputs.
- Record ambiguities in your close file under AMBIGUITIES; never resolve
  silently; never stall.
- Compute: ~/miniconda/bin/python; chunked reads on the 88MB BOR capture and
  457K-row SLICE-B; write intermediates to disk as produced.
- Builder seats read the prior phase's close file (in d-ownership/) for
  shared definitions (rollup policy, de-dup policy, exclusion rules) — they
  inherit definitions, they do not re-derive or alter them. Close file per
  seat: d-ownership/close-<todo>.md with per-task status vs the success
  criteria, AMBIGUITIES, and a HANDOFF block (paths + shas + row counts).
- Mechanic seats: self-reports from other seats carry zero weight; re-derive
  with your own code from the frozen inputs; verdict REPRODUCED/DISCREPANT
  per check; a DISCREPANT routes to the adjudicator (standby).
- Author seat: numbers quoted from MECHANIC-VERIFIED CSVs with the source
  file named inline; the author recomputes nothing; facts-only guardrail.

## SEQUENCING

D1 -> D2 -> D3 -> D4 -> D5 (linear; each consumes prior outputs and the
shared definitions) -> D6 orchestrator gate -> D7 + D8 (mechanic, may run
concurrently) -> D9 author (gated on D7/D8 PASS) -> D10 final gate.
A failed micro-seat STOPS the line; the todo item is cancelled and a revised
item added — the line never skips a gate.
