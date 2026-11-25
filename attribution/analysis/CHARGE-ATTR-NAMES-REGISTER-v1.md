# CHARGE-ATTR-NAMES-REGISTER-v1 — named record register (principal-authorized naming module)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Purpose
The principal authorizes NAMED outputs: the graph stays entity-level, but
deliverables may name the people and entities the gated public records name.
This module compiles per-name record registers from gated sources — verbatim,
role-typed, citation-backed. It adds NO new data, NO matching beyond gates,
NO inference.

## Prime directive (verbatim in every deliverable)
Every named fact cites its gated source row (file + sha + row id). A name is
reported ONLY as the records name it — in the role(s) the records give it.
Roles are NOT merged across sources unless an EXISTING gated gate did the
merging (E20's exact-string R1-R4, owner_year sequences, cluster map). Where
the same verbatim string appears in multiple roles, all roles are listed
side by side — same-string-different-role is REPORTED, never resolved.

## Inputs (A0 sha-verify each; absent = STOP-and-report)
- Owner strings + pin sequences: `dossier-2e/dossier-work/d-ownership/owner_year.csv` (407,797)
- Practitioner map: `attribution/behavior/practitioner_by_owner.csv` (96,901)
- Appeal events: `dossier-2e/dossier-work/d-ownership/appeal_reductions.csv` (405,582)
- Donors: `attribution/captures/isbe-d2-38699-contributors.csv` (187 rows)
- Lobbyist clients: `attribution/captures/lob-clients-full.csv` (22,467)
- Lobbyist gifts: `attribution/captures/e2-lobbyist-contributions.csv` (9,315)
- Violations w/ respondents: `attribution/captures/e15-ordinance-violations-ward44.csv` (8,713)
- Trustee strings: `attribution/captures/crs-topclusters-summary.csv` (105)
- E20 bridge: `attribution/analysis/owner-donor-bridge/e20-matched-detail.csv`
- `~/miniconda/bin/python`

## Scope rules
- BUILD GUARD (AMENDMENT-1 A): count-then-build — FIRST deliverable action is
  emitting per-role distinct-name counts (register-counts.csv); then build in
  pinned role order OWNER -> PRACTITIONER -> DONOR -> LOBBYIST-CLIENT ->
  LOBBYIST -> RESPONDENT -> TRUSTEE -> CONTACT-APPLICANT with checkpoint appends after each role; resume
  surface = next unbuilt role. Worst-case volume ~950k rows (judge-census);
  any per-role count > 500k = COUNT-STOP, report, build nothing further.
- INCLUDED role classes: OWNER (E1/owner_year), PRACTITIONER (attorney/agent
  as filed), DONOR (D-2), LOBBYIST-CLIENT (lob-clients), LOBBYIST (E2),
  RESPONDENT (E15 — public ordinance-court records), TRUSTEE (bank trust
  strings only), CONTACT-APPLICANT (E5).
- INCLUDED role classes (per principal correction 2026-11-25): E5
  contact-name and permit-applicant fields ARE named — role class
  CONTACT-APPLICANT, sourced from `attribution/captures/e5-permits-ward44.csv`
  (18,336 rows), verbatim with permit-row citation. The W-1 wall governs the
  GRAPH (no person-name nodes as graph structure), not this register; the
  principal has authorized naming here.
- R-B3 CLARIFIED (what is barred and why): the barred act is INFERENCE, not
  naming. Trustee names (e.g., AMALGAMATED T&S BK of Illinois as trustee on
  deed records) are INCLUDED verbatim — the records name them. What is
  barred: claiming or implying WHO is behind a land trust — e.g., "trust X
  beneficially belongs to person Y" or linking a trustee string to a person
  via address/donor/lobbyist coincidences. The gated records do not name
  trust beneficiaries; producing a register row that supplies one would be
  manufacturing a fact the records do not contain. Same-string-different-role
  rows stay side-by-side and unmerged, per the prime directive.
- EXCLUDED (never named): nothing further beyond R-B3's inference bar; any
  cross-source identity merge not performed by an existing gated gate.
- INPUT-TO-ROLE MAP (AMENDMENT-1 B, pinned): owner_year.csv -> OWNER rows;
  practitioner_by_owner.csv -> PRACTITIONER; isbe-d2 donors -> DONOR;
  lob-clients-full.csv -> LOBBYIST-CLIENT; e15 -> RESPONDENT;
  crs-topclusters-summary -> TRUSTEE (bank trust strings only);
  appeal_reductions.csv -> OWNER-role appeal-event rows ONLY via the
  owner_year (pin10,year) join (no new name source); e2-lobbyist-
  contributions.csv -> LOBBYIST role class ADDED to INCLUDED (lobbyist names
  are record principals of their own gifts); RECIPIENT strings: EXCLUDED with
  reason — recipient-side identity is already gated in LAWSON-RECORD D2 and
  re-emitting it here adds no new record; e20-matched-detail.csv ->
  citation-only bridge CONTEXT, not a name source (its donor strings are
  already emitted by the DONOR class).
- Two-Lawson separation (38699 vs 18257) applies verbatim.
- Every register row: name_verbatim, role_class, source_file, source_sha,
  source_row_ref, the record's own fields verbatim (dates, amounts, pins).

## Deliverables
`attribution/analysis/names-register/`:
- `register.csv` — one row per (name_verbatim, role_class, source_row_ref)
- `register-index.csv` — per distinct name: role classes present, record
  counts per role, source list (NO aggregation across roles)
- `register-close.md` (A0 first; scope rules restated verbatim; adjacent to
  the RESPONDENT census the no-characterization wall is RESTATED VERBATIM
  (E17/E18 lineage: a compiled record index is not a finding of culpability);
  the
  prime directive; census per role class; the 10 largest registers by
  record count listed; determinism note)
- wave-manifest row `NAMES-REGISTER`.

## Acceptance
REGISTER-CLEAN (all rows citation-backed; role classes disjoint per row;
censuses complete; determinism byte-identical re-run) | INPUT-MISSING-STOP |
REGISTER-BREACH-STOP.

## Walls (verbatim)
Verbatim-only; no characterization, no commentary, no adjectives — the
register is a compiled index of gated public records; no beneficial-owner
inference (R-B3); name-match-not-identity carried verbatim from E20;
excluded classes stay excluded; no git commits; no deletions; off-manifest
findings REPORTED, never acted on. Publication/redaction decisions belong
to the principal, not the seat.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 30.
