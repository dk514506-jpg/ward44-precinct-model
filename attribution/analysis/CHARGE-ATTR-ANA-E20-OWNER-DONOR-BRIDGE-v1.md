# CHARGE-ATTR-ANA-E20-OWNER-DONOR-BRIDGE-v1 — donor × owner-universe × lobbyist-client match rates (compute-only)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Purpose
Measured match rates between the incumbent committee's disclosed donors and
the gated ownership/lobbying universes. Flag-not-filter; exact-string rules
pinned; no inference.

## Inputs (A0 sha-verify; absent = STOP-and-report)
- `attribution/captures/isbe-d2-38699-contributors.csv` (187 rows, 150
  distinct donors; name/address/employer/occupation verbatim)
- The gated owner universe (E1 mailing 457k rows; owner strings + C/O
  patterns — table named in the LINKAGE-GRAPH charge INPUTS section)
- `attribution/captures/lob-clients-full.csv` (22,467 rows; 928 C/O rows)
- `~/miniconda/bin/python`

## Match rules (pinned; print every rule in the close)
R1 exact normalized name match (case/whitespace/punct-normalized);
R2 exact normalized address match; R3 donor employer vs client-entity name
exact normalized; R4 C/O-pattern containment (`C/O` handling per the E1
gate conventions). NO fuzzy matching, NO nickname folding, NO initials
expansion — unmatched stays unmatched. Every match row carries which rule
fired and both source verbatims.

## Analysis spec (compute verbatim)
1. Match census: donors matched to owner universe (by rule), to lobbyist
   clients (by rule), to both, to neither — with n per cell.
2. Matched-donor detail table: donor name (verbatim), match rule, matched
   owner string (verbatim), matched pin10 count for that owner, total
   certified reduction dollars for that owner's pins (from the gated
   appeal-reduction source named in the LINKAGE-GRAPH charge).
3. Dollar overlay: for matched donors, their donation sum vs the matched
   owner's certified reduction sum — two separate columns, never combined.
4. The LAWSON-RECORD gift-window flags (±90d/±365d) apply at the
   recipient level already gated; cite those counts, do not recompute.

## Deliverables
`attribution/analysis/owner-donor-bridge/`: `e20-match-census.csv`,
`e20-matched-detail.csv`, `e20-close.md` (A0 first; ALL match rules
verbatim; determinism note), appended row to `attribution/analysis/wave-manifest.csv` (AMENDMENT-1 A5: pinned wave-manifest path; create with the dossier-2e/slices/source_manifest.csv column schema if absent) id E20-BRIDGE appended.

## Acceptance
ANALYSIS-CLEAN (all outputs; determinism byte-identical re-run) |
INPUT-MISSING-STOP | ANAL-BREACH-STOP.

## Walls (verbatim)
Facts only; flag-not-filter (matches are recorded, never treated as
identity or as causation — the close states "name/address match is not
evidence of identity" verbatim); no beneficial-owner inference (R-B3);
two-Lawson separation rules from the D2 gate apply to any Lawson string;
no git commits; no deletions; off-manifest findings REPORTED.

## Cost gate
GOAT-billed cmd lane, session persisted. Turn cap: 25.
