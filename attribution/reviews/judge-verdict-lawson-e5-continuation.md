# JUDGE VERDICT — CONTINUATION, CHARGE-ATTR-LAWSON-RECORD-v1 + CHARGE-ATTR-CAP-E5-PERMITS-v1 (AMENDMENT-1 fold verification)

Continuation judge seat. Predecessor: attribution/reviews/judge-verdict-lawson-e5.md (REC
DISPATCH-READY-WITH-AMENDMENTS — A-REGEX MAJOR precondition + A-SPONSORCOL, A-CWD-REC, A-SORT,
A-NORM; E5 DISPATCH-READY with cosmetic A-COLCOUNT). This file is the ONLY artifact written by
this review. Scope: verify the two amended texts fold all six amendments; NO new disk
measurements beyond max 5 spot-verifies of prior findings (0 of 5 used — no re-measurement was
needed; all folds are text-verifiable against the amended charges). No seat launched; no network
probe; no git write; no deletion; no charge/dispatch/manifest/capture artifact touched.

Amended texts verified against the continuation mandate pins (sha256sum at disk):
- attribution/analysis/CHARGE-ATTR-LAWSON-RECORD-v1.md — 169 lines; sha256
  93bc33ec88efdd8d228ed1a234a92738030d75e3bba74ddfaa9aea2c2f9b6912 — MATCHES the mandate pin exactly.
- attribution/captures/CHARGE-ATTR-CAP-E5-PERMITS-v1.md — 112 lines; sha256
  84e0b22d757ecd84115b18526beb60d3332e9d53a845e0bba81b59de67303fa4 — MATCHES the mandate pin exactly.

Line references below are to the amended files as read in full this review.

## Per-amendment verdicts

- **A-REGEX** — FOLDED-VERIFIED (REC R2, L49-61 + amendment log L162-163). Every criterion present:
  case-insensitive (L51 "CASE-INSENSITIVELY"); street-name and suffix as SEPARATE groups (L52-53);
  optional period after the direction letter (L51-52); suffix vocabulary covering abbreviated AND
  spelled-out forms with the full ten-pair list St/Street … Cir/Circle (L53-55); a printed
  SUFFIX-NORMALIZATION MAP (Road→RD, Avenue→AVE, Street→ST, …) applied to BOTH the E6 triple and
  the E3 address triple before the ADDR-EXACT comparison, both sides normalized identically
  (L55-58); exact regex + map printed in the close file (L58-59); counted-not-guessed kept
  (L59-60); the judge probe figure cited (L60-61 "Judge feasibility probe: 210/318"; prior
  measurement "0/318" cited at L50 and L163). The re-specification satisfies the amendment's
  required edit as written — the exact regex text is required in the close file (mandated), not in
  the charge. The defect class the predecessor measured (0/318; suffix alternation trapped inside
  the third capture group; mixed-case/period/spelled-out surface forms) is addressed on both axes
  (structure + surface form).
- **A-SPONSORCOL** — FOLDED-VERIFIED (REC D1, L80-81 + amendment log L164-165). filingSponsor
  carried verbatim as a dealings_map.csv column; its value-count distribution printed in the
  census; the log carries the judge-measured composition (42 distinct values, Lawson 137/367),
  matching the predecessor's SV3 exactly.
- **A-CWD-REC** — FOLDED-VERIFIED (REC L7-8 + amendment log L166-167). Dedicated "## Working
  directory (A-CWD-REC)" section: "Every action runs from `/home/greenknight/ward44-model`" —
  mirrors E5's binding; the repo-relative-output-path hazard is closed.
- **A-SORT** — FOLDED-VERIFIED (REC Determinism check, L109-113). Canonical output ordering
  required ("Every output CSV is written in a stated canonical sort order (sorted by its first key
  column, then remaining columns ascending)") AND the clean-copy reading is disambiguated
  ("'Clean copy' means a clean OUTPUT directory with the inputs unchanged") — both halves of the
  required edit present.
- **A-NORM** — FOLDED-VERIFIED (REC R6, L75 + amendment log L169). The required clause is present
  verbatim: "normalized (for D4's three-way zero rule) = case-folded + whitespace-trimmed, per
  R1." Cosmetic observation, no action: the splice into R6's opening line duplicates the phrase
  "NO identity resolution" (once before, once after the inserted clause) — wording redundancy
  only; the semantic content of R6 is unchanged and the required clause is unambiguous.
- **A-COLCOUNT** — FOLDED-VERIFIED (E5 L27, L46, L69 + AMENDMENT-1 note L109-112). The operative
  size-anchor paragraph now reads "this charge's 46-column ward-scoped select (A-COLCOUNT)" (L27);
  the page template reads "$select=<the 46 columns above>" (L46); the census reads "exact column
  names (46)" (L69). The select list at L38 counted mechanically: 16 core + 15 contact_N_type +
  15 contact_N_name = 46 exactly. The only remaining "~49" occurrences are inside the AMENDMENT-1
  note itself (L110), which documents the correction — no stale operative wording survives.

## Continuation verdict

Six of six amendments FOLDED-VERIFIED; zero OPEN. The predecessor's single MAJOR precondition
(A-REGEX) is satisfied, so the ANALYSIS charge's amendment contingency is discharged; the E5
cosmetic item is folded in the same pass. Both amended files reproduce their mandate pins exactly.
No new defects introduced by the folds (the one cosmetic splice redundancy in R6 is noted above
and does not open any amendment). No spot-check budget consumed (0 of 5).

Per-charge dispositions (post-fold):
- CHARGE-ATTR-LAWSON-RECORD-v1 (ANALYSIS): DISPATCH-READY (was DISPATCH-READY-WITH-AMENDMENTS;
  all five amendments folded and verified).
- CHARGE-ATTR-CAP-E5-PERMITS-v1 (CAPTURE): DISPATCH-READY (A-COLCOUNT folded).

DISPATCH-READY
