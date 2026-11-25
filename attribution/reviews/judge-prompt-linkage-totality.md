INDEPENDENT PRE-DISPATCH JUDGE — LINKAGE-GRAPH charge, TOTALITY AUDIT.
Disk-only; NO network; max 6 spot-verifies. Write lenses INCREMENTALLY to
attribution/reviews/judge-verdict-linkage-totality.md (create first).

CHARGE UNDER REVIEW: attribution/analysis/CHARGE-ATTR-LINKAGE-GRAPH-v1.md
(amended sha printed by the launcher; judge verifies the sha match itself).

REVIEW QUESTION (from the principal): does this charge accurately assess and
represent THE TOTALITY of the data now gated on disk? The charge was authored
before the later capture wave; the estate has since grown. Audit specifically:

1. INPUT COVERAGE: enumerate the charge's INPUTS section; then enumerate the
   gated estate as of now and diff. New artifacts the charge does NOT name:
   e13-reschar-ward-universe.csv (83,588, gate 4299e98), e14-commval (1,553),
   e15-ordinance-violations-ward44.csv (8,713, sha 64f52de9, gate 8fa455f),
   isbe-d2-38699-contributors.csv (187 donors, gate 8e85610), lob-clients-full.csv
   (22,467, gate 6769c0c), geocache outputs (gate c0e2ec7), crs-topclusters
   (gate 5d89203), portfolio-geography outputs (pip_audit/precinct_rollup/
   practitioner_geography, gate 1691f89), reduction-market/enforcement-outcomes/
   fine-gap/condition-transitions/owner-donor-bridge/machine-scorecard/
   renttax-ecological analysis outputs (gates 3f1ec14..3f24fe6).
   For each: should the linkage graph ingest it (does it carry entity/edge
   material the graph misses), and is the charge's node/edge schema extensible
   to it, or would inclusion require schema amendments?
2. EDGE-SCHEMA ADEQUACY: do the charge's node types (owner, practitioner,
   entity, parcel/cluster, committee/recipient, event) suffice to represent
   the new artifacts' relations (donor->committee, permit-applicant->parcel,
   violation->parcel, practitioner->precinct)?
3. WALL COMPATIBILITY: the new artifacts carry walls (flag-not-filter,
   name-match-not-identity E20, ECOLOGICAL E22, person-name exclusions E17/E18)
   — does the charge's boundary section (R7 no-interpretation) cover them, or
   does graph construction risk re-identifying or interpreting what those
   gates fenced?
4. STALENESS: any input sha or count in the charge now stale vs disk?
5. Feasibility at cap 40 given the enlarged estate.

HARD RULES: amendments must be mechanical and foldable (cite exact insertion
points); do NOT redesign the graph. If the totality is representable only by
an AMENDMENT, specify it precisely.

Final line exactly one of: DISPATCH-READY | DISPATCH-READY-WITH-AMENDMENTS |
NOT-DISPATCH-READY.
