You are an independent pre-dispatch judge for an ANALYSIS charge.
Review attribution/analysis/CHARGE-ATTR-LINKAGE-GRAPH-v1.md
(sha256 932f8273e0851513e689e449da943d7d20c76e4663eb310a04c5aa733e0709bb)
under five fixed lenses. DO NOT launch anything. Disk-only verification; NO
network; max 5 spot-verifies. Append lenses INCREMENTALLY to
attribution/reviews/judge-verdict-linkage-graph.md (create first).

MANDATORY DATA-ACCESS TABLE check: every input path verified at disk for
existence, row counts, and the exact columns each deliverable needs. This
charge depends on the IN-FLIGHT cluster-portfolio outputs (not yet gated) —
verify the charge's PRECONDITION mechanism is sound (sha verification against
the gated close file at first action, PRECONDITION-FAIL-STOP) rather than
the outputs themselves.

Author-supplied pre-computed facts (trust; spot-verify at most 5):
- Gated inputs: e1 (457,565, sha e1269fca…), owner_year (407,797, sha ba217009…),
  appeal_reductions (405,582, sha 525c5ef3…), e2 (9,315, sha 883f0bc1…),
  e3 (1,419, sha fb1d50a5…), practitioner_by_owner.csv (96,901 pairs, sha
  51239c05… per PROGRESS-2026-11-25-ATTRIBUTION-WAVE.md), practitioner_overlap.csv
  (401 entities >=3 owners, sha e18dcfb9…).
- e6-redev-agreements.csv (318) and e7-matters-sponsored.csv (367) gated at
  9d43338 — column names in the e6e7 close/census.
- owner_year.csv carries a property_address column (header verified earlier today).
- E6 title structure: developer entity string precedes ' to provide' (scout example:
  'Redevelopment agreement with Oak-Larrabee LLC to provide tax increment financing...').
- E2 has no employer column; E3 no individual holder column; 31 E2 rows pre-2000;
  35 E3 rows lack lat/lon.
- Precedents: LAWSON-RECORD D3 (±90/±365 window flags) and its R5/R6 walls; cluster-portfolio AMENDMENT-1 patterns.

LENSES:
L1 EXECUTABILITY — cap 40 for ~830k input rows + pairwise-vs-cluster-level edge design (R2 keeps CLUSTER-CO-ADDRESS at cluster level, avoiding pairwise explosion — is that sufficient?); node universe size sane; event-join sizes bounded?
L2 ACCEPTANCE INTEGRITY — node/edge censuses mechanically checkable; determinism well-defined; is 'every edge carries evidence_row_id' checkable by the gate (recompute a sample? state how the gate verifies)?
L3 ATTRIBUTION/DATA SAFETY — edge labels: is NAME-EXACT-WEAK sufficient protection against identity conflation? R1's E6-TITLE-ENTITY split rule (' to provide' / ' for TIF') — is the mechanical split well-defined for titles that match neither pattern (counted, not guessed)?
L4 BOUNDARY — R6 walls: no characterization, no identity resolution, no shell score, no ranking by flag count. Airtight? Absorption note for E present? A0 + precondition first-action present?
L5 COORDINATION — HARD PRECONDITION on in-flight cluster-portfolio outputs: is PRECONDITION-FAIL-STOP a clean defined close? Output paths disjoint from other seats? GOAT cmd lane, session persisted, cd bound, non-`---` first byte.

Final line: overall verdict token, exactly one of
DISPATCH-READY | DISPATCH-READY-WITH-AMENDMENTS | NOT-DISPATCH-READY.
