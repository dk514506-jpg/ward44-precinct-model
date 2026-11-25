---
charge_id: CHARGE-ATTR-SCOUT-v1
subject: Discovery-only scout fan-out for the attribution wave — E1-E11 probed,
  manifest candidates assembled; READ-ONLY (no downloads, no captures)
issued: 2026-11-24
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — "proceed with the three seat scout charge"
  2026-11-24. STAGED: judge review offered before dispatch; launch requires
  the principal's explicit order naming it.
status: STAGED FOR JUDGE / DISPATCH
stage: /home/greenknight/ward44-model/attribution/scout/
related: attribution/RETRIEVAL-SCOUT-TODO.md (the item list, with on-disk
  context the seats must cite rather than re-derive)

## SHAPE (not an assembly line — a concurrent fan-out by access mode)
Three independent probe seats run CONCURRENTLY; there is no dependency chain.
The orchestrator assembles the manifest candidates at the gate.

| seat | model (cmd/GOAT) | cap | items | mode |
|---|---|---|---|---|
| SCOUT-A | tencent/hy4-flash | 25 | E1-E5 | Socrata /api/views metadata probes (one pattern, five datasets) |
| SCOUT-B | deepseek/deepseek-v4.1-flash | 36 | E6, E7, E8, E10 | session-driven browser probes (fragile pages; blocked-page-recovery discipline) |
| SCOUT-C | tencent/hy4-flash | 15 | E9, E11 | light availability probes (registry alternatives, news feeds) |

## PER-ITEM TARGET VERDICTS (three-way; a silent skip is a gate FAIL)
Each item ends in exactly one of:
- PROBED — with: verified dataset id ON ITS OWN DOMAIN (or verified session
  access path), field list from /api/views metadata (never $limit=1 samples
  for field presence), count(*) hard value where obtainable, PIN/address key
  fields named, ward-scope filter path named, capture-size estimate.
- SCOUT-BLOCKED — with the named blocker and the attempt trail (bounded
  attempts, <= 3 per item, then stop).
- DECLARED-GAP — the source cannot serve the item; the reason is measured,
  not assumed.

## HARD RULES
- READ-ONLY: no downloads, no captures, no writes outside each seat's own
  two files (manifest-candidates-<seat>.md + close-scout-<seat>.md).
- Federated-catalog trap: every Socrata id verified via /api/views/<id>.json
  ON THE NAMED HOST; a catalog hit proves nothing.
- Field presence from METADATA ONLY; sample rows omit all-null columns.
- Scout-probed counts are HARD gate values for any later retrieval manifest.
- No entity-name querying beyond what an item requires; no principal-named
  entity sampling (MIRROR RULE).
- Facts-only discipline on all scout outputs; no cost figures; no git
  writes; intermediates in /tmp only.

## ACCEPTANCE (each with falsifier)
- S-A1: all 11 items carry a three-way verdict across the three seats, no
  item silent. FALSIFIER: any item without a verdict.
- S-A2: every PROBED Socrata item shows the id verified on the domain that
  serves the id (for E4/E5 the id is discovered during the probe; for E1
  the serving domain is datacatalog.cookcountyil.gov) plus a metadata field
  list. FALSIFIER: a field list from sample rows; an id verified only via
  catalog search.
- S-A3: every SCOUT-BLOCKED item carries an attempt trail <= 3 bounded
  attempts. FALSIFIER: a blocker with no trail; a hammering pattern.
- S-A4: session probes record the working access path step-by-step (URL
  forms, tokens/session handling) sufficient for a capture seat to follow
  without rediscovery. FALSIFIER: "it works" without the path.
- S-A5: boundary — seat writes confined to attribution/scout/ (each seat's
  own two files) with /tmp intermediates exempt and the orchestrator's log
  redirection to logs/ATTR-SCOUT-{A,B,C}.log explicitly NOT a seat
  violation. FALSIFIER: any file outside attribution/scout/ and /tmp
  created or modified BY A SEAT.

## DISPATCH NOTE
Staged. Judge review COMPLETE: DISPATCH-READY-WITH-AMENDMENTS; all 12
amendments (A1-A9, A13-A15) applied to the briefs/charge/todo in the same
editing pass, A10/A11 applied to the todo (verdict file:
attribution/reviews/judge-verdict-attr-scout-v1.md, sha pinned below). The
prompt IS the brief file for each seat — the exact per-seat invocations,
all three launched CONCURRENTLY in background before any is gated:

  cd ~/ward44-model && cmd -p --yolo --tools-all --max-turns 25 -m tencent/hy4-flash "$(cat attribution/scout/briefs/SCOUT-A-brief.md)" > logs/ATTR-SCOUT-A.log 2>&1
  cmd -p --yolo --tools-all --max-turns 36 -m deepseek/deepseek-v4.1-flash "$(cat attribution/scout/briefs/SCOUT-B-brief.md)" > logs/ATTR-SCOUT-B.log 2>&1
  cmd -p --yolo --tools-all --max-turns 15 -m tencent/hy4-flash "$(cat attribution/scout/briefs/SCOUT-C-brief.md)" > logs/ATTR-SCOUT-C.log 2>&1

The orchestrator then gates at disk — the named checks: 11 verdicts present
(one per item, no silent skip), each seat's two output files present and
non-empty, no stray files inside attribution/scout/, no seat write outside
its stage — and only then assembles attribution/scout/MANIFEST-CANDIDATES.md.
Judge verdict sha: pinned at attribution/reviews/ at dispatch time.
