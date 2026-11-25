Independent pre-dispatch judge for SEVEN staged analysis charges (compute-only,
all inputs gated). Disk-only; NO network; max 5 spot-verifies TOTAL. Write
lenses INCREMENTALLY to attribution/reviews/judge-verdict-ana-suite.md
(create first).

Charges (paths under attribution/analysis/):
1. CHARGE-ATTR-ANA-E16-REDUCTION-MARKET-v1.md — practitioner concentration
   (top shares + HHI), client-form gradient (verbatim-string pattern rules),
   repeat practitioner-client pairs.
2. CHARGE-ATTR-ANA-E17-ENFORCEMENT-OUTCOMES-v1.md — E15 disposition ledger,
   by year/code, E13-attribute join census (unjoined counted).
3. CHARGE-ATTR-ANA-E18-FINE-GAP-v1.md — fine/admin-cost distributions, by
   code/year, Liable-vs-rest.
4. CHARGE-ATTR-ANA-E19-CONDITION-TRANSITIONS-v1.md — E13 28-year panel,
   cdu/repair transition matrices, transition-to-event timing.
5. CHARGE-ATTR-ANA-E20-OWNER-DONOR-BRIDGE-v1.md — donor x owner-universe x
   lob-clients exact-string match rates (R1-R4 rules pinned, NO fuzzy);
   flag-not-filter wall.
6. CHARGE-ATTR-ANA-E21-MACHINE-SCORECARD-v1.md — practitioner outcome x
   client-form x precinct x gated gift-window composite (N/A-GATED rule).
7. CHARGE-ATTR-ANA-E22-RENTTAX-ECOLOGICAL-v1.md — block-group panel, rent vs
   appeal-success/effective-rate with value/age/class controls, OLS,
   ECOLOGICAL-ASSOCIATION wall.

Author-supplied facts (trust; spot-verify <=5):
- Key gated artifacts: e15 (8,713 rows, sha 64f52de9), e13 (83,588), e14
  (1,553), practitioner_geography (528), pip_audit/precinct_rollup (gate
  1691f89), lob-clients-full (22,467), isbe-d2 donors (187/150), lawson-record
  gated deliverables carry gift-window counts (3,586 +/-90d). Appeal outcome
  rows + owner_year + E5 permit tables are sha-pinned in
  CHARGE-ATTR-LINKAGE-GRAPH-v1.md INPUTS (charges 1/4/5/6/7 reference them
  by that pointer deliberately — verify the pointer resolves).
- miniconda python has numpy; statsmodels unverified (E22 has an A0 probe +
  numpy-only fallback).
- Two-Lawson separation (38699 vs 18257) and no-beneficial-owner rules are
  standing (R-B3).

LENSES: L1 executability (turn caps 15-30; single-purpose compute seats);
L2 acceptance integrity (determinism re-runs; blanks counted not zero-filled;
every figure carries n); L3 attribution/data safety (person-name columns:
E17/E18 outputs exclude respondent names; E20 verbatim + flag-not-filter);
L4 boundary (no characterization; ECOLOGICAL wall in E22; gift-window
linkage only as gated); L5 coordination (disjoint output trees; GOAT lane;
session persisted; non-'---' first bytes; no commits).

Final line exactly one of: DISPATCH-READY | DISPATCH-READY-WITH-AMENDMENTS |
NOT-DISPATCH-READY.
