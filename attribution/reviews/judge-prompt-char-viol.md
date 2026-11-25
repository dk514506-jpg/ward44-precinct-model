Independent pre-dispatch judge for TWO staged charges. Disk-only; NO network;
max 5 spot-verifies. Append lenses INCREMENTALLY to
attribution/reviews/judge-verdict-char-viol.md (create first).

1. attribution/captures/CHARGE-ATTR-CAP-E13E14-CHAR-v1.md (sha256 printed by
   the launcher log; verify the file matches the sha it prints)
   — capture: Assessor residential characteristics (x54s-btds, plain 14-char
   pin, 1999-present) + commercial valuation (csik-bsws, DASHED 17-char pin,
   2021-present) over the gated 5,133-pin universe, 11 chunks of 500 pin10s,
   composed SOQL substring filters per the skill record, per-chunk count
   sums as EXPECTED, year-coverage table, format probes FIRST.
2. attribution/scout/briefs/CHARGE-ATTR-SCOUT-VIOL-v1.md (sha256 also printed
   by the launcher; verify match)
   — read-only discovery scout for building-code-violation sources
   (311 SR class vs Buildings datasets), probe-evidenced candidates only,
   manifest out, no retrieval.

Author-supplied facts (trust; spot-verify <=5):
- Skill record pins BOTH datasets with their format traps (x54s-btds plain
  pin; csik-bsws DASHED pin, bare-14 returns zero silently); one snapshot
  per year; residential coverage ends when parcel leaves residential classes
  (structural absence -> year-coverage table).
- Gated universe: 5,133 distinct pin10s, 11 chunks of 500 (E1 precedent,
  chunk-log + resume surface, 457,565-row capture ran CAPTURE-CLEAN).
- R1-311 gated stage-5 (29,470 rows) but its top SR types carry NO building
  violation class; no violations artifact anywhere on disk — the scout is
  justified.
- Expected scale: E13 possibly >100k rows (5,133 pins x up to 27 snapshots);
  E14 ~25-30k (2021-2026); pagination + chunk logging mandatory; SIZE-GATE
  semantics should exist (like the E1 charge).

LENSES: L1 executability (caps 35/20; chunking; per-chunk counts); L2
acceptance integrity (per-chunk EXPECTED sums; chunk-count-0-is-a-result
rule; year-coverage as deliverable); L3 attribution/data safety (format
traps pinned; composed SOQL; characteristics are property data — note if any
field is person-adjacent); L4 boundary (facts only; no interpretation of
condition/renovation fields); L5 coordination (disjoint outputs; GOAT lanes;
session persisted; non-'---' first bytes; scout read-only).

Final line exactly one of: DISPATCH-READY | DISPATCH-READY-WITH-AMENDMENTS |
NOT-DISPATCH-READY.
