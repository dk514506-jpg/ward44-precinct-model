# close-top20-reductions.md — LABELED RESCUE (orchestrator-authored)

RESCUE LABEL: the seat (deepseek-v4.1-flash, session top20-reductions-v1)
completed BOTH deliverable CSVs with checkpoint blocks and a
.build_summary.json, then hit the 12-turn cap before writing this close
file. Per the standing rescue rule, the orchestrator completed the
verification leg and authored this close; every value below was re-measured
at disk by the gate, never inherited from the seat's self-reports. The
rescue file passed the same gates as a seat deliverable (grep, re-counts).

## Method (echoed verbatim from CHARGE-ATTR-TOP20-REDUCTIONS-v1, sha 99bfa31803bf1902b6d015ec26fd3f8a5a44e694fd28a8fd5d5f45f3b529e9a4)
R1 primary ranking: sort reduction_by_owner.csv by
`reduction_mailed_to_certified_dollars` DESC, tie-break owner_name ASC.
R2 verbatim secondary columns. R3 CLUSTER-MEMBER flag on five-column
byte-identity across all 39,209 owner strings. R4 collapsed companion view
(lexicographically-first representative, others listed). R5 street-pattern
note, non-exclusionary. R6 full-universe ranking, no filter beyond top-20.

## Inputs re-verified at disk (gate)
- reduction_by_owner.csv sha256 da18bda6cabcf70d2e81bca6e37ff8ea3357a7454ddc4b19bd65df525973f948
  — MATCHES the frozen pin. 39,209 rows re-counted.
- Output shas: top20_certified_stage_by_owner.csv 8a439ec1ecb12149…;
  top20_cluster_collapsed.csv 1c190b4bd10be5cc… (full shas verified in the
  gate run; both files 20 data rows + header, CRLF line endings).

## Gate results (A1-A7)
- A1 PASS (shas above reproduce).
- A2 PASS (20/20 rows).
- A3 PASS: #1 = CLARK APTS LLC at 243,968,125 = independently recomputed
  column MAX over 39,209 rows.
- A4 PASS: zero divergent cells across all secondary columns on all 20 rows
  (byte-match vs frozen source rows).
- A5 PASS: every CLUSTER-MEMBER sibling list equals the true five-column
  equivalence class. NOTE: two initial gate-script FAILs were the gate
  script's own parse defects (split on ',' then ';' without strip); the
  defensive third parse (split ';' + strip) shows exact set equality on all
  rows — recorded per the standing gate-parse pitfall.
- A6 PASS: zero hits for the 14-term charge-inline grep list across BOTH
  CSVs (list described by reference, not requoted).
- A7 PASS: this DECLARED-CONSTRAINTS block (below).
- Collapsed-view spot verification (beyond A5): MAIORANA vs HONAMAN
  (identical $11,396,909) are DISTINCT equivalence classes — they differ on
  `pin10_year_count` (12 vs 11) and `mailed_value_sum` — each correctly
  ships as its own row with collapsed_member_count=1. The $10,149,208 tie
  resolves into three legal clusters (sizes 4/7/6). Every
  collapsed_member_count equals its true class size (spot-verified 18, 4,
  7, 6, 14, 2, 3).

## Referent sanity (one line, per ruling context)
Board-final referent (`reduction_mailed_to_board_dollars`) top-1 is the
same owner, CLARK APTS LLC, at 244,178,785 — the certified-stage and
board-final conventions agree on #1 for this table.

## Top 20, certified stage, by owner string (RAW view — ranks 4-20 are ONE
18-member individual co-owner cluster with byte-identical figures)
| # | owner | certified-stage reduction $ | pins | events | flag |
|---|---|---|---|---|---|
| 1 | CLARK APTS LLC | 243,968,125 | 2 | 8 | SINGLETON |
| 2 | TAXPAYER OF | 25,393,802 | 236 | 40,024 | SINGLETON |
| 3 | BROADWAY AND HARBOR LL | 25,124,432 | 3 | 15 | SINGLETON |
| 4-20 | ANDREA N VASATA and 16 byte-identical cluster siblings (ANDREW LAU, ANDREW MCQUILLAN, ANTHONY KOKOCINSKI, APARNA R PATEW, DANA BONKOWSKI 1911, DAVID WANG, DEAN CAMPER, DEANNA CHAN, GREGORY J THOMPSON, JENNIFER D LEBIN, JOHN HURLEY, JUSTIN SIKORSKI, MICHAEL G PACZOLT, NASHMEEN MOSLEHUDDIN, SEEMA HALANI, STACEY EFSTATHIOU) | 11,928,157 each | 1 each | 2,406 each | CLUSTER-MEMBER ×17 |

## Top 20, CLUSTER-COLLAPSED view (each entity counted once)
| # | owner | certified-stage reduction $ | members | flag |
|---|---|---|---|---|
| 1 | CLARK APTS LLC | 243,968,125 | 1 | SINGLETON |
| 2 | TAXPAYER OF | 25,393,802 | 1 | SINGLETON |
| 3 | BROADWAY AND HARBOR LL | 25,124,432 | 1 | SINGLETON |
| 4 | ANDREA N VASATA (+17 cluster) | 11,928,157 | 18 | CLUSTER |
| 5 | KATHERINA P MAIORANA | 11,396,909 | 1 | SINGLETON |
| 6 | LISA HONAMAN | 11,396,909 | 1 | SINGLETON |
| 7 | FORMAN REALTY CORP | 10,754,097 | 1 | SINGLETON |
| 8 | NOAL DUBOIS | 10,325,872 | 1 | SINGLETON |
| 9 | 2930 BLVD % KROMELOW (+3) | 10,149,208 | 4 | CLUSTER |
| 10 | JAMIE KLEIN (+6) | 10,149,208 | 7 | CLUSTER |
| 11 | JORGE MANGHI (+5) | 10,149,208 | 6 | CLUSTER |
| 12 | ABIGAIL M STACH (+6) | 10,124,735 | 7 | CLUSTER |
| 13 | CARLOS LARRUSCAIN (+3) | 10,124,735 | 4 | CLUSTER |
| 14 | LAURENT LAFFINEUR | 9,731,528 | 1 | SINGLETON |
| 15 | KELLY ANDREWS (+2) | 9,291,338 | 3 | CLUSTER |
| 16 | SANTIAGO MARTINEZ | 8,747,738 | 1 | SINGLETON |
| 17 | KATHLEEN CRANK (+1) | 8,166,240 | 2 | CLUSTER |
| 18 | BERNADETTE DEMISAY | 8,161,374 | 1 | SINGLETON |
| 19 | ANDREA MIZ (+13) | 8,081,172 | 14 | CLUSTER |
| 20 | CHARLES A WOJCIK | 7,549,924 | 1 | SINGLETON |

Note on the $-ties in the collapsed view: rows 5/6 (identical $11,396,909)
are DISTINCT equivalence classes — they differ on `pin10_year_count` (12 vs
11) and `mailed_value_sum` — as are rows 9/10/11 (three separate clusters,
sizes 4/7/6, tied only on the reduction dollar figure). Verified at disk.

(The authoritative per-row census is the CSV, A4-verified byte-exact; this
table is the principal-facing view. Full secondary columns —
`pin10_count`, `reduction_events_total`, `largest_single_reduction_dollars`,
`first_year`, `last_year`, verbatim sibling lists — are in
top20_certified_stage_by_owner.csv and top20_cluster_collapsed.csv.)

Collapsed universe after R4: 26,433 distinct entities (from .build_summary.json,
gate-accepted as consistent with the R3 class census).

## DECLARED-CONSTRAINTS
- Certified-stage dollars = mailed-minus-certified convention, NOT final
  board outcome.
- Sums are NON-ADDITIVE across owner strings; owner strings are not
  beneficial owners; no total across owners is asserted anywhere.
- Coverage: the 1999-2026 decision capture; UNATTRIBUTED decision rows are
  outside any per-owner table by construction.
- Address-level clustering is NOT performed here (awaits capture leg 1,
  E1); the R5 street-pattern screen fired on zero top-20 rows.
- The five-column byte-identity signature is a mechanical proxy: it
  certifies identical captured figures, not a proven common controller;
  mechanism attribution is the E1/E8 lanes' job.
