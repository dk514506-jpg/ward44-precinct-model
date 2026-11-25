# REVIEW BRIEF — CHARGE-W44-SITE-v1 (three-body panel)

You are one of three independent review bodies (ARCHITECT / ENGINEER / JUDGE)
reviewing a staged charge before its build seat is dispatched. This is a
principal-ordered quality-assurance panel. Your job: ensure the charge will
produce an ACCURATE and EFFECTIVE interactive model of Chicago Ward 44 (Kalen
Luciano campaign vs incumbent Bennett Lawson), and improve it — not merely
grade it.

## Subject under review
/home/greenknight/ward44-model/charges/CHARGE-W44-SITE-v1.md
(pinned sha256 prefix e27d09c72f431563 — verify FIRST ACTION; mismatch = STOP, report NOT-DONE)

## Read-only context you MAY consult (probe mandate)
Filesystem reads and read-only commands are PERMITTED and EXPECTED — verify
claims at disk rather than guessing about executability. All paths relative to
/home/greenknight/ward44-model/:
- 5c9590bdf401a9fb  maps/render_stage8b_interactive.py  (prior interactive prototype renderer)
- 56bf77016501732a  tables/w44_precinct_master.csv       (21-precinct data spine)
- 94bd5c3188a821bf  attribution/analysis/linkage-graph/nodes.csv  (43,767 rows)
- ba4f00fe8026c1b8  attribution/analysis/linkage-graph/edges.csv  (100,985 rows)
- tables/w44_signals_precincts.csv, w44_acs_precincts.csv, w44_factions.csv,
  w44_institutions.csv, w44_transit_points.csv
- maps/prototype_interactive.html (3.3MB prior artifact), maps/README.md
Do NOT modify anything. Do NOT read other bodies' verdict files
(charges/_reviews/site-v1/verdict-*.md other than your own) — blindness is by
design; do not penalize it.

## Verdict schema (write ONLY your own verdict file)
File: /home/greenknight/ward44-model/charges/_reviews/site-v1/verdict-<ROLE>.md
Sections in order:
1. VERDICT — one of CONFORMANT / CONFORMANT-WITH-CONDITIONS / NOT-CONFORMANT
2. FINDINGS — each: severity BLOCKER/MAJOR/MINOR + charge section + why it
   matters for accuracy or efficacy of the site as a ward model
3. POINTS OF IMPROVEMENT — concrete, executable amendments (proposed text ok)
4. WHAT IS MISSING — gaps in the charge
5. BASIS — files actually read (paths + sha prefix where checked)
End the file with a final line: REVIEW-COMPLETE
Write incrementally (skeleton first, sections as completed, marker last).

## Boundaries
- The principal's stated intent (map + dossier panel + link-graph explorer,
  internal-only privacy posture, file:// static site, no deployment) is FIXED;
  findings that would change intent are NAMED QUESTIONS, not amendments.
- The charge is judged for the quality of the FUTURE WEBSITE as an interactive
  ward model: correctness of joins/labels/provenance, data integrity
  (UNOFFICIAL/ESTIMATE flags), interaction efficacy (layer toggles, dossier,
  graph exploration), and falsifiability of acceptance.
- Turn economy: batch shell commands; do not re-read files you have read.


## YOUR ANGLE — ARCHITECT
Design coherence: does the charge's G1-G5 structure actually compose into one
site (shared bundle, no duplicated derivations)? Fidelity of carried
conditions to their sources (censuses, provenance labels, district-scoping
rules). Assess whether the derived-bundle partition design (~15MB budget,
per-node adjacency) is the right architecture for 43,767 nodes / 100,985
edges in a static file:// site, or whether the wrong architecture makes the
explorer unusable. Flag any place the site's information architecture loses
campaign utility (e.g. precinct -> portfolio -> owners -> donors chain).

## YOUR ANGLE — ENGINEER
Buildability: could YOU execute G1-G5 start-to-finish from the charge alone
without guessing? Check each acceptance item has a runnable falsifier (exact
commands exist, paths exist, inputs shas match disk). Verify at disk: does
render_stage8b_interactive.py expose a joinable precinct key that matches
w44_precinct_master.csv? Is the 15MB bundle budget arithmetically plausible
for the graph + geometry + tables? Is the turn cap realistic for the
section inventory? Name every ambiguity you would have to guess at.

## YOUR ANGLE — JUDGE
Adversarial lens: where can a builder satisfy the LETTER of an acceptance
item while defeating its INTENT? Stress each falsifier for gaming (e.g.
byte-identical determinism on a trivially empty bundle; neighborhood edge
reconciliation on a pruned index; '21/21 join' with null-only columns).
Audit the defect ledger: are the named deferrals actually harmless to defer,
and are there defects the ledger misses? Check the privacy ruling is
mechanically enforced (nothing in the charge stops the bundle shipping
owner/donor detail if the artifact later leaves the repo — is that a named
question?).
