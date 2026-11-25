# CLOSE — CHARGE-ATTR-ANA-GRAPH-AUDIT-v1

Read-only second-pair-of-eyes structural audit of the LINKAGE-GRAPH build deliverables.
No build-script execution, no rebuild, no fixes, no deletions, no git commits.

## A0 BASELINE (first file action)

git HEAD (full sha): `d4fd0beed0367fc9bf38702ebe9f00da0939cd0a`

git status --short (verbatim at audit first action):

```
?? $COMMANDCODE_SCRATCHPAD/
?? attribution/analysis/names-register/register.csv
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/reviews/judge-prompt-cap-e1.md
?? attribution/reviews/judge-verdict-cap-e1.md
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-D2EXTRACT.log
?? logs/CAP-D2EXTRACTb.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/CAP-PORTGEOb.log
?? logs/CAP-PORTGEOd.log
?? logs/CAP-PORTGEOe.log
?? logs/GRAPH-AUDIT.log
?? logs/JUDGE-CAP-E1.log
?? logs/LINKAGE-GRAPH.log
```

### A0 input sha verification

| input | measured sha256 | pin | result |
|---|---|---|---|
| linkage-graph/nodes.csv | 94bd5c3188a821bf2ded657acc823f186a678f61a45ac7d167916a0882f54b13 | close census run1 == run2 | MATCH |
| linkage-graph/edges.csv | ba4f00fe8026c1b8bf56a5fb80d0688fb5868f1d22c718d7dfedbbfa15c8e398 | close census run1 == run2 | MATCH |
| linkage-graph/entity_events_dated.csv | 75d7f3e5cd142360c22e513d893e569e001b67ff7ad6c96452467270424887e5 | close census run1 == run2 | MATCH |
| linkage-graph/entity_events_yearly.csv | 9e53d207d5461a84de76f9b2aade4d9f52577f59221e86b2bd373fa341b2dde6 | close census run1 == run2 | MATCH |
| linkage-graph/cluster_geography.csv | 303f741a9a5cc11063bcf3871f7bade94ca1c3f5554b3fe7a9bddd4a2c5debe6 | close census run1 == run2 | MATCH |
| linkage-graph/indicator_flags.csv | 2d140bf1c3689894e12228e65a0ef72fbe6e27e827c20c0a57bc890cb4151c97 | close census run1 == run2 | MATCH |
| linkage-graph/build_linkage_graph.py | 427c6db78208fa3e68509e270e3d20ccbd7e079430e4740229b97ad75445bd96 | close census run1 == run2 | MATCH (not executed) |
| CHARGE-ATTR-LINKAGE-GRAPH-v1.md (spec) | d1e45024929a4e5c8c74f83a0f447b57ae88f6a9d8543a22f8f7bd8c72f8173c | audit charge `4b897601…` | MISMATCH — REPORTED (see below) |

A0 defect (REPORTED, never fixed): the audit charge pins spec sha `4b897601…`
(the AMENDMENT-2 totality judge version, commit `dfaf638`). The on-disk spec is
AMENDMENT-3 (commit `ef8a21e`), sha `d1e45024…`, byte-identical to `git show HEAD`.
AMENDMENT-3 is a resume/OOM-recovery contract; it states all AMENDMENT-2 terms
verbatim and adds no node type, edge type, deliverable or wall exception. The
closing build was gated under this AMENDMENT-3 spec, so the audit proceeds
against the on-disk/HEAD spec and records the stale pin as evidence.
No input is absent; no STOP-and-report condition triggered.

## AUDIT RESULTS (recomputed from disk; no input modified)

Every check below was recomputed by read-only CSV parsing. No build script was
executed, no deliverable was rebuilt, fixed, tidied or deleted, and no commit was made.

### 1. Schema conformance

- 27 checks run; 1 FAIL. See `audit-schema.csv`.
  - FAIL TYPES-edges: expected=ADDR-EXACT,CLUSTER-CO-ADDRESS,NAME-EXACT-WEAK,PRACTITIONER-DYAD; observed=CLUSTER-CO-ADDRESS:4042,NAME-EXACT-WEAK:42,PRACTITIONER-DYAD:96901.
- Row-type censuses: node types E6-TITLE-ENTITY=42, LICENSE-NAME=1683, LOBBYIST=515, OWNER=39209, RECIPIENT=2318;
  edge types CLUSTER-CO-ADDRESS=4042, NAME-EXACT-WEAK=42, PRACTITIONER-DYAD=96901.

### 2. Duplicate / ID census

- duplicate node ids 0; duplicate (type,entity_string) keys 0;
  duplicate (src,dst,type) edge keys 1732; blank evidence_row_id 0;
  self-loops 0; unknown node-id refs 0;
  orphan nodes 4505 of 43767.
- blank source_ref by edge type: {"PRACTITIONER-DYAD": 11414} — REPORTED, not fixed.
- See `audit-ids.csv` for every row.

### 3. Degree profile

- Global weak components (isolates included) 7091; largest component 27526.
- Per-node-type n / mean / median / max / top-10 node ids / induced components are in
  `audit-degrees.csv`; top-10 keys are `node_id` values, not barred person or donor strings.

### 4. Wall scan

- W-1 matches 2418; W-2 matches 2; W-3 annotation hits 0.
- Method and per-wall counts: `audit-wall-scan.md`. Verdict: WALL-FAIL-STOP.

### 5. TOTALITY census

- Close TOTALITY rows found 12; required AMENDMENT-2 artifacts 12.
- Issues: NONE.

### 6. Cited-figure spot-check (6 groups, multi-cell)

- D3 gift windows within_90: cited=3586; measured=3586; PASS (lawson-record/gift_window_flags.csv).
- D3 gift windows within_365: cited=13218; measured=13218; PASS (lawson-record/gift_window_flags.csv).
- E20 OWNER-ONLY: cited=25; measured=25; PASS (owner-donor-bridge/e20-match-census.csv).
- E20 LOBBYIST-CLIENT-ONLY: cited=4; measured=4; PASS (owner-donor-bridge/e20-match-census.csv).
- E20 BOTH: cited=0; measured=0; PASS (owner-donor-bridge/e20-match-census.csv).
- E20 NEITHER: cited=121; measured=121; PASS (owner-donor-bridge/e20-match-census.csv).
- E20 TOTAL: cited=150; measured=150; PASS (owner-donor-bridge/e20-match-census.csv).
- pip_audit ASSIGNED: cited=2345; measured=0; FAIL (portfolio-geography/pip_audit.csv).
- pip_audit APPROX-BOUNDARY: cited=939; measured=0; FAIL (portfolio-geography/pip_audit.csv).
- pip_audit NOT-ASSIGNED: cited=758; measured=0; FAIL (portfolio-geography/pip_audit.csv).
- E19 73.5% within 1yr: cited=73.5%; measured=62.9% (61/97 transitions with permit_distance_years<=1); owner<=1 10/97; REPORT (condition-transitions/e19-transition-event-timing.csv).
- E21 practitioner rows: cited=528; measured=528; PASS (portfolio-geography/practitioner_geography.csv).
- E22 controlled t/p: cited=-0.015 / 0.988; measured=-0.015 / 0.988; PASS (renttax-ecological/e22-ols.csv).

### Reported defects (never fixed in place)

- A0 spec sha pin `4b897601…` is stale: on-disk/HEAD spec is AMENDMENT-3 `d1e45024…`.
- PRACTITIONER-DYAD source_ref blank on all rows; reported as key-shape observation.

## VERDICT

WALL-FAIL-STOP
