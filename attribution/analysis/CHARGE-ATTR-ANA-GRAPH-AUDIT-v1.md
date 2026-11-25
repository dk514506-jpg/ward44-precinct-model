# CHARGE-ATTR-ANA-GRAPH-AUDIT-v1 — independent structural audit of the LINKAGE-GRAPH deliverables (assembly-line QA stage)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch (fires immediately after the LINKAGE-GRAPH build gates). Seat prompt
body; begins with a non-`---` text character.

## Purpose
Second-pair-of-eyes structural QA on the built graph, by a seat that did NOT
build it. Read-only over the build's deliverables + the amended charge.

## Inputs (A0 sha-verify; absent = STOP-and-report)
- The LINKAGE-GRAPH build deliverables (paths/shas per its close file)
- `attribution/analysis/CHARGE-ATTR-LINKAGE-GRAPH-v1.md` (amended sha
  `4b897601…`) — the spec to audit against
- No build-script execution; no rebuild. Read + recompute counts only.

## Audit spec (execute verbatim)
1. SCHEMA CONFORMANCE: per deliverable CSV — header == spec; row-type census
   matches the spec's node/edge types exactly; no undeclared columns.
2. DUPLICATE/ID CENSUS: duplicate node keys per type; duplicate edge keys
   (src,dst,type); orphan nodes (no incident edges); self-loop count.
3. DEGREE PROFILE: per node type — n, mean/median/max degree; top 10 by
   degree (keys verbatim); components count and largest-component size.
4. WALL SCAN (grep-level, per AMENDMENT-2): W-1 — zero nodes/edges keyed on
   E15 respondents or E5 contact names (test: no node key appears as a
   verbatim respondent/contact string from sampled source rows); W-2 — zero
   D2 donor-string nodes; W-3 — zero edges/nodes carrying E22 rates or
   appeal-success annotations. Print the scan method and per-wall PASS/FAIL
   with counts.
5. TOTALITY CENSUS: the close's TOTALITY table present and complete (one
   row per AMENDMENT-2-dispositioned artifact with gate commit + reason).
6. CITED-FIGURE SPOT-CHECK: up to 6 cited figures in the close vs their
   gated sources (e.g., D3 windows, E20 census cells).

## Deliverables
`attribution/analysis/linkage-graph-audit/`: `audit-schema.csv`,
`audit-ids.csv`, `audit-degrees.csv`, `audit-wall-scan.md`,
`audit-close.md` (A0 first; verdict vocabulary below).

## Acceptance
AUDIT-CLEAN (all checks run; wall scan all PASS; defects REPORTED with
evidence, never fixed in place) | WALL-FAIL-STOP (any wall scan FAIL — stop,
report, change nothing) | AUDIT-BREACH-STOP.

## Walls (verbatim)
Read-only: no fixing, no rebuilding, no tidying; findings REPORTED for the
orchestrator; no git commits; no deletions; respondent/applicant/donor names
appear in audit outputs ONLY as membership counts, never as emitted keys.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 12.
