# DATA-MAP — Ward 44 estate navigation (read this first)
Updated: 2026-11-25. Companion to CHARTER.md and TOKEN-COST-PINS.md.
One page. If a question is answered by an index below, DO NOT walk the tree.

## Layers (what → where → key/index)
- **Precinct spine (21 rows)** — `tables/w44_precinct_master.csv` (92 cols;
  join key ward_precinct) + signals/ACS/factions/institutions/transit
  siblings. M1 geometry: `verified/stage-1/M1-precincts-2023-2024.zip`
  (geometry attr `ward_preci`); boundary M4.
- **Citywide elections** — `tables/referenda_2026_precincts.csv` (15,493),
  turnout_2026 (1,292), schoolboard_2026 (7,922), BCH 2024,
  swing_bch_to_surcharge, crosswalk_legacy_to_2023 (74).
- **E-lane captures** — `attribution/captures/` (38 csv): e1 mailing 457K,
  e2 lobbyist, e3 licenses, e5 permits 18,336, e6 redev, e7 Legistar,
  e13/e14 characteristics, e15 violations, lob-clients 22,467, isbe
  filing-index 365 + d2 texts 21 files + contributors 187, geocache,
  crs-topclusters. Source shas: `isbe-source-manifest.csv` et al.
- **Analysis suites (12, all gated)** — `attribution/analysis/*/`: each dir
  has outputs + `close*.md` (A0 baselines, off-manifest findings) +
  `wave-manifest.csv` (dataset sha/row registry — THE dataset index).
- **Behavior line** — `attribution/behavior/`: owner_appeal_behavior
  (27,818 owner strings), practitioner_by_owner (96,901 pairs),
  practitioner_overlap (401 entities).
- **Linkage graph** — `attribution/analysis/linkage-graph/`: nodes 43,767 /
  edges 100,985 / cluster_geography / entity_events_*. Close carries the
  endpoint-schema contract (read before any edge join).
- **Names register** — `attribution/analysis/names-register/`:
  register.csv 1,037MB DISK-ONLY (grep/row-ref only, never full read);
  `register-index.csv` is the git lane (67,538 names × role classes) —
  USE THIS FIRST.
- **Dossier 2e** — `dossier-2e/`: appeals slices, ownership work
  (owner_year 407,797 rows), gates, plans. Frozen input shas live in each
  charge's FROZEN INPUTS block.
- **Maps** — `maps/`: ~30 static PNGs + README (methods/vintages);
  render_map.py regenerates any column. Interactive site (staged, not
  built): maps/site/ per CHARGE-W44-SITE-v2.
- **Charges (7 STAGED, none dispatched)** — `charges/CHARGE-W44-SITE-v2.md`
  + `attribution/CHARGE-ATTR-*.md` (TIER1, TIER2, T13, BLUERAVEN,
  CLARK3839, SERVICETOGIVE). Each: FROZEN INPUTS shas, PINS block,
  falsifier acceptance.
- **Reviews/judges** — `attribution/reviews/` + `charges/_reviews/site-v1/`
  (verdicts + FOLD.md).
- **Thread planning** — `attribution/notes/THREADS-MEMO-2026-11-25.md`
  (15 threads, tiers), `attribution/TOKEN-COST-PINS.md`.
- **Ledger/handoffs** — `ledger.md` (append-only gates+costs),
  `PROGRESS-2026-11-25-ATTRIBUTION-WAVE.md` (program state),
  `JOURNAL-2026-11-25-ATTRIBUTION-WAVE.md`.

## Standing navigation rules
- Dataset lookup: wave-manifest.csv before globbing.
- Name lookup: register-index.csv before register.csv.
- Figure lookup: the suite's close-report census before recomputing.
- Key contracts: linkage-graph close (edge endpoints), site-v2 EDGE
  RESOLUTION section, portfolio-geography close (EPSG offsets).
