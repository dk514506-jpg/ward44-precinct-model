# TOKEN-COST-PINS — standing token/cost conventions (2026-11-25)

Grounded in measured wave economics: per-seat cost is pennies ($0.006–$0.04,
session-ledger measured); the dominant cost driver is RE-DISPATCH after cap
deaths and convention slips, plus seat turns burned re-reading corpora an
index already answers. Judge rounds are NOT a cost target — they stay.

## The seven pins (inserted verbatim into every staged charge)
1. METERING — T1 checkpoint metering: `T1 turns=<n>/<cap> proj=<peak>`;
   projection breach forces write-first completion, never silent overrun.
2. READ-ORDERING — indexes/manifests first; raw corpora only via index
   row-refs (register.csv 1,037MB is disk-only, grep/row-ref access only).
3. BATCHING — batch shell commands; never a turn on a single wc/sha.
4. WRITE-FIRST — skeleton first action, append sections, marker last.
5. TIERING — flash tiers for capture/analysis; Nous FREE lane for advisory
   judges only with principal approval; routers barred from gated seats.
6. COST ACCOUNTING — sessions persisted; usage.costUsd recorded in close +
   ledger.md; estimated cost = authoring defect.
7. CONTINUATION OVER RE-DISPATCH — cap death with artifacts → micro-
   continuation scoped to missing sections; never full re-run, never
   re-submission of fetched data.

## Judge rounds: retained (principal ruling 2026-11-25)
Every staged charge keeps its judge review before dispatch. Efficiency
applies to seat execution, not to review independence. Advisory pre-passes
may run on the Nous FREE lane to keep judge spend flat, but the judge gate
itself is never skipped to save tokens.

## Navigation layer
- DATA-MAP.md (repo root) — one-page estate index: what lives where, keyed
  by layer with row counts. Read FIRST in any new session instead of
  re-walking the tree.
- wave-manifest.csv — dataset-level sha/row registry (append-only).
- register-index.csv — the git-lane name index; use it instead of
  register.csv whenever possible.

## Application discipline
- New charges: paste the PINS block verbatim (anchor: before ## NON-GOALS).
- Existing staged charges: amended in one atomic batch (2026-11-25, 7 files).
- Gate item: a close report that records no usage.costUsd and no metering
  trace reads as UNMEASURED — gate FAIL on cost accounting, not a warning.
