Independent pre-dispatch judge for TWO staged charges. Disk-only; NO network;
max 5 spot-verifies. Write lenses INCREMENTALLY to
attribution/reviews/judge-verdict-audit-names.md (create first).

1. attribution/analysis/CHARGE-ATTR-ANA-GRAPH-AUDIT-v1.md — read-only second-
   pair-of-eyes QA seat for the LINKAGE-GRAPH build (fires after build gates):
   schema conformance, duplicate/orphan census, degree profile, WALL SCAN
   (W-1 respondent/applicant, W-2 donor nodes, W-3 ecological annotations —
   grep-level PASS/FAIL), TOTALITY census completeness, <=6 cited-figure
   spot-checks. Cap 12. WALL-FAIL-STOP.
2. attribution/analysis/CHARGE-ATTR-NAMES-REGISTER-v1.md — principal-
   AUTHORIZED naming module: per-name record register from gated public
   records (owner/practitioner/donor/lobbyist-client/respondent/trustee
   role classes), verbatim + citation-backed (file+sha+row ref per row),
   roles never merged across sources unless an existing gated gate merged
   them; same-string-different-role reported side-by-side, never resolved.
   EXCLUDED: E5 contact/applicant names (W-1 extension), beneficial-owner/
   trust-beneficiary inference (R-B3), non-gated merges. Cap 30.

Author-supplied facts (trust; spot-verify <=5):
- All inputs gated with shas (owner_year ba217009, practitioner_by_owner
  51239c05, appeal_reductions 525c5ef3, e15 64f52de9, e2 883f0bc1, donors
  gate 8e85610, lob-clients 6769c0c, crs 5d89203, E20 gate 19233d9).
- The naming authorization is EXPLICIT from the principal (this session);
  privacy posture: names only as public records name them, roles typed,
  publication/redaction decisions reserved to the principal (stated in the
  charge walls). The graph itself stays entity-level per AMENDMENT-2
  (W-1/W-2/W-3, sha 4b897601).
- Two-Lawson separation (38699 vs 18257) is standing law.

LENSES: L1 executability (caps 12/30; register volume estimate: distinct
names across role classes — is register.csv bounded? ask for a count-then-
build guard if unbounded); L2 acceptance integrity (determinism; citation-
backed rows verifiable); L3 attribution/data safety (does the register leak
anything NOT already public in gated records? E5 exclusion sufficient? is
the E15 respondent class appropriately confined to court-record context?);
L4 boundary (no characterization; prime directive verbatim; same-string-
different-role rule sound?); L5 coordination (fires after graph build gates;
disjoint trees; GOAT lane; session persisted).

Final line per charge: DISPATCH-READY | DISPATCH-READY-WITH-AMENDMENTS |
NOT-DISPATCH-READY.
