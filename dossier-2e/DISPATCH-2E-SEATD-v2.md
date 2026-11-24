---
dispatch_id: DISPATCH-2E-SEATD-v2
supersedes: DISPATCH-2E-SEATD-v1 (phase shape decomposed per principal: 90-120
  turn phases broken into micro-seats of one goal each, 15-40 turns, tracked
  in the campaign todo list D1-D10)
charge_contract: /home/greenknight/ward44-model/dossier-2e/CHARGE-2E-SEATD-OWNERSHIP-v1.md
  (sha a4d9de18e9b8b31a89f48ea5e54f52a2b3fcae1e20d1005d79bc44583dc8ea0a — THE
  CHARGE WINS. Amendment 2026-11-24, principal directive: G7 overlap section
  covers the FULL 95-entity roster uniformly; no entity named/prioritized by
  the principal's attention; supersedes sha ec304c9c... .)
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

| todo | role | model (principal ruling 2026-11-24) | goal (charge) | cap | handoff |
|---|---|---|---|---|---|
| D1-D5 | builder | tencent/hy4-flash (cmd/GOAT) | G0/G1 verification+owner-year; G2 clusters; G3 reductions; G4 decisions; G5/G6 ratios+shifts (one micro-seat per goal) | 15-30 each | per-goal CSVs + close-<todo>.md |
| D6 | orchestrator | — | gate D1-D5 | — | GATES-2e.md entry |
| D7-D8 | mechanic | minimax/minimax-m3.1-flash (cmd/GOAT) | boundary/sha/grep check; independent numeric reproduction (own code) | 15/30 | verification-mechanic.md |
| D9 | author | deepseek/deepseek-v4.1-flash (cmd/GOAT) | appendix + close report (from verified outputs ONLY) | 40 | ownership-reduction-appendix.md + close-report-d.md |
| D10 | orchestrator | — | final gate + promote | — | GATES-2e.md close entry |
| standby | adjudicator | meta/muse-spark-1.3-contributor (OpenRouter, opencode lane) | adjudicate measured disputes (D8 DISCREPANT) | as needed | verdict file |

MODEL LANE VERIFICATION (2026-11-24): all three cmd ids live on the GOAT
catalog (149 models scanned: deepseek/deepseek-v4.1-flash = default,
minimax/minimax-m3.1-flash, tencent/hy4-flash all present);
meta/muse-spark-1.3-contributor live on the OpenRouter catalog.
Briefs: dossier-2e/dossier-work/d-ownership/briefs/D-D<1,2,3,4,5,7,8,9>-brief.md.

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
