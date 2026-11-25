# FOLD — CHARGE-W44-SITE-v1 three-body panel (site-v1)

AS-OF: 2026-11-25. Bodies: ARCHITECT tencent/hy4-flash (NOT-CONFORMANT) /
ENGINEER deepseek-deepseek-v4.1-flash (CONFORMANT-WITH-CONDITIONS) / JUDGE
openrouter-meta-muse-spark-1.3-contributor (CONFORMANT-WITH-CONDITIONS).
Briefs sha-pinned in frozen-inputs.sha256; verdicts at verdict-*.md with
REVIEW-COMPLETE markers (verified present). Orchestrator machine-verified the
load-bearing claims at disk before folding.

## Verified at disk by the orchestrator (this session)
- precinct_rollup.csv 44019: reduction_certified_dollars=19,806,313.00,
  pin10_count=304, owner_string_count=1447; 44019 IS rank 1 among the 21
  44xxx precincts. (Charge's "44-019 $19.8M" was right in value, wrong in
  citation — it pointed at top20 rank, which is TAXPAYER OF $25,393,802.)
- FRIENDS OF BENNETT LAWSON = N0042767 (RECIPIENT, e2): degree 0 in edges.csv.
- N0014818 FULTON GRACE REALTY: PDYAD 10 / CLUSTER-membership 3 / WEAK 1
  (engineer's verbatim recompute reproduced exactly).
- PDYAD target_ref node-id 96,901/96,901; source_ref never a node id:
  11,414 empty / 12,419 literal ' | ' / 73,068 other text (engineer's
  64,729 figure STRUCK; conclusion unaffected).
- transit in_ward 118/442 (114 bus + 4 rail). master header carries
  ward_precinct (rename applies to the M1 GEOMETRY attribute).
- Proposed new frozen-input shas all reproduced: 6e3e0c235a7479a1 rollup,
  0cddeea38ef22e5d pip_audit, e6463b97a87cadb9 4A, c2734142ca1e7389 swing,
  24775f4d6f53cf45 parcels_stage8.

## Convergent findings (2+ bodies) — AMENDED into v2
1. Edge-endpoint resolution contract (architect B1, engineer B2) — C2 table
   adopted with measured source_ref census corrected; non-node endpoints
   render as typed chips; practitioner strings never become node types.
2. Orphan worked example (architect B2, engineer M2, judge F-J1) — replaced
   by N0014818 10/3/1 with the verbatim command; N0042767 retained as a
   REQUIRED degree-0 empty-state demonstration.
3. file:// fetch blocked (architect B3, engineer B3) — classic <script>
   bundle.js (window.W44), ~9MB interned, 15MB hard ceiling; on overflow,
   ≤64 numbered script shards by node-id hash; delete the fetch clause.
4. Five missing frozen inputs (architect NQ, engineer B1, judge F-J2) —
   ORCHESTRATOR RULING: freeze all five (shas verified above); this serves
   the principal's ruled intent (accuracy) and changes nothing.
5. Dossier example wrong table (architect B4, engineer M1, judge F-J2) —
   falsifier restated from the verified rollup row; top-20 kept separate.
6. Column provenance manifest (architect M2, engineer C5, judge F-J3) —
   require authored tables/COLUMN-PROVENANCE.csv; legend vintage verbatim
   from it; inventing a vintage fails; 'not stated' fallback label.
7. 4A/4B column whitelist (architect, engineer M4) — contest-128 columns
   only from the frozen 4A file; sbp_2026_* (contest 121) stays populated.
8. Recipient isolation as known data limit (architect, engineer C10, judge
   F-J7) — ledger entry + required empty-state UI; no donor network implied;
   chain ends at name-level WEAK matches.
9. Privacy tripwire (judge P-J7, engineer NQ) — INTERNAL-ONLY banner +
   do-not-distribute README warning + no export/share control. ORCHESTRATOR
   RULING (owned decision): adopted as mechanical enforcement of the
   principal's ruled posture; falsify-with-the-principal marker recorded.
10. Canonical recompute command (architect, engineer C4, judge F-J6) —
    engineer's exact python3 csv recompute pinned; awk/cut struck.
11. Transit overlay filter (architect, engineer m2) — in_ward=True only.
12. Offline falsifier scoped (architect, engineer m4/C6, judge F-J10) —
    fetchable-resource refs only; prototype declared NOT a template (CDNs +
    OSM tiles); exact falsifier commands adopted from C6.
13. evidence_row_id opaque string (all three) — no implied hyperlink;
    per-edge-type evidence targets; 'source row not bundled' state.

## Single-source findings — orchestrator ruling (all adopted, mechanical)
- Value-per-m2 aggregation (engineer C9): median over in-ward R5 parcels,
  min-n 30 else 'insufficient parcels — not data'; parcel file frozen.
- Cap 35 -> 50 (engineer M8) with turn plan retained.
- Coverage floor 95% non-null (judge F-J4) with enumerated 4A exceptions.
- Determinism conjoined with census + no-timestamp + sorted keys, 6dp
  (judge F-J5, engineer m5, architect improvement 9 — convergent in part).
- DOM assertions via window.__W44 (judge F-J9, engineer C6).
- Out-of-ward rollup rows filter precinct_id LIKE 44% (engineer m7).
- ward_preci rename, flag_* Y/N rendering, duplicate-name index returns
  list (engineer m1/m8/m6).

## NAMED QUESTIONS for the principal (intent-adjacent, NOT amended)
- NQ-1 (judge J-Q1, engineer NQ): beyond 'never deploy/copy out', is any
  principal-level control wanted for the PII-bearing bundle (e.g. a
  PII-redacted build flag)? The banner/README/export-control tripwire is
  adopted as minimal mechanical enforcement; anything stronger is intent.
- NQ-2 (judge J-Q2): is RECIPIENT-node isolation (2,304/2,318 edgeless;
  14 total RECIPIENT references graph-wide) an acceptable v1 explorer
  limitation, or should G4 scope narrow to OWNER/LICENSE-NAME until the
  register-role join lands? v2 keeps full scope with honest empty-states.

## Provenance / contaminations check
Blind check by sibling-name grep of verdict files: architect/engineer/judge
files do not name each other's models or verdict paths (grep run — 0 hits
outside BASIS headings). Shared shingles trace to shared frozen inputs and
brief-mandated schema wording (accepted classes). Engineer's 64,729 figure
struck by measurement; recorded as corrected history in v2.
