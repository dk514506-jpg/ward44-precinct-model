---
charge_id: CHARGE-ATTR-R1-RENT-READOUT-v1
issued: 2026-11-27
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-27 direction: "let's dig into the
  rent numbers" within the Lakeview narrative program (Southport/Belmont/
  Halsted + residential streets, gentrification since the 90s).
addressee seat: one analysis seat (single station; NO network fetches)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/r1-rent/

## PRIMARY OBJECTIVE
Produce the corridor-grain rent readout from the gated captures: (leg A)
commercial corridor rents per SF from the e14 assessor commercial
valuations at its two assessment snapshots (2021, 2024) — a measured
rent delta on corridor parcels; (leg B) residential gross rent from the
e22 block-group panel joined to corridor composition via a pre-registered
pin→block-group crosswalk rebuilt from the M5 census-block file by the
e22 build's recorded method. NO-FETCH LAW (all inputs at disk).

## FROZEN INPUTS (verify sha FIRST ACTION)
1. attribution/captures/e14-commval-ward-universe.csv
   sha256 439ddeba08c538660904e979772f4dd0158a1f9a4bb672008c71f33bc3b87211
2. attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv
   sha256 1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9
3. attribution/analysis/renttax-ecological/build_renttax_ecological.py
   sha256 0e349a04f88029f6f9521b36255ff8ccfdcbe8c299eff7418bd231da10fc38d7 (the recorded method for pin→block assignment)
4. verified/stage-1/M5-census-blocks-2020.csv
   sha256 fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278
5. attribution/analysis/n2-corridor/n2-corridor-axis.csv
   sha256 bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79
6. attribution/analysis/renttax-ecological/e22-close.md
   sha256 d9af0fa835d50ab27faaf9e5258f372af753f8e88f15dccbf7e083d9ed294c66
7. attribution/analysis/portfolio-geography/pip_audit.csv
   sha256 0cddeea38ef22e5df8d20e40fb8585691c41b4504fc45a8b0673d7f61831d9ae
   (cluster lon/lat — the coordinate source the e22 block assignment
   actually reads)
8. attribution/analysis/cluster-portfolio/pin10_cluster_map.csv
   sha256 e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce
   (pin10→cluster_id — the pin-to-cluster chain the e22 method
   actually uses)

## ANALYSIS (pre-registration)
Under analysis/r1-rent/:
1. r1-pin-block-crosswalk.csv: pin10 → BLOCK-GROUP geoid (12-digit, =
   M5 block_full[:12]), built by re-running the e22 build's
   assign_block_groups method VERBATIM (build_renttax_ecological.py
   l.188–209): for each row of pip_audit.csv take the cluster lon/lat,
   point-in-polygon against the M5 block polygons (STRtree, shapely;
   ties resolve by ascending geoid), write block_full[:12], and carry
   that geoid to every pin in the cluster via pin10_cluster_map.csv.
   This is a CLUSTER-level assignment carried to pins, NEVER a
   parcel-centroid point-in-block; the grain is block-GROUP, not
   census block (a 15-digit block is a DIFFERENT method and is out of
   scope here). Interpreter: ~/miniconda/bin/python with shapely+numpy
   present (the e22 A0 environment); a bare python3 is not the pinned
   interpreter. Coverage census: pins assigned / unassigned (with
   reason), expected 2,856 assigned + 2,277 unassigned = 5,133 per
   e22-close.md; any other split = method divergence, enumerated never
   absorbed. pin10 = the first ten digits of keypin (digits(keypin)
   [:10], the e22 load_controls rule). PARCEL/ROW IDENTITY: a
   (pin10, year) cell may hold >1 e14 row (measured: 52 cells, max 7;
   23 duplicate (keypin,year), max 4; 15 pin10s collapse >1 keypin).
   Declare in the crosswalk/summary the aggregation used per cell
   (row-count is the count of e14 ROWS; any per-pin mean/median states
   its denominator as rows-present OR pin-collapsed, never mixed).
2. r1-commercial-rent-by-corridor.csv (leg A): e14 rows joined to the
   corridor axis on keypin→pin10; per (corridor, year 2021/2024):
   row count, adj_rent_sf present-n / mean / median, finalmarketvalue
   present-n / mean / median, caprate present-n / mean. Parcel =
   pin10. A paired parcel is a pin10 with ≥1 e14 row in 2021 AND ≥1 in
   2024 (measured 693 pin10 both-years; 249 with adj_rent_sf in both;
   649 finalmarketvalue in both). Where a pin10 carries multiple rows
   in one year, state the per-year representative rule (row-identity
   key or declared collapse) BEFORE pairing, so a pin is counted in
   the paired pool xor the unpaired pool under one definition; all
   values as-recorded, never
   imputed; blank = PRESENT-n exclusion, declared per cell.
   SHARED-CELL-IDENTITY: these (corridor, year) row counts and the
   caprate present-n/mean are the SAME cells V1 leg A reports over the
   same e14 rows; R1 and V1 must agree cell-for-cell (same pin10 rule
   per R1-A2, same boundary-mode-free e14 universe). V1 re-derives and
   matches R1's counts or the divergence is declared; two populations
   for one fact is a FAIL.
3. r1-residential-rent-by-corridor.csv (leg B): e22 WARD44_ONLY panel
   rows (median_gross_rent, n_rent_blank) × block group; each block
   group annotated with its corridor composition from the crosswalk
   (commercial/residential/other pin counts); corridor-level rent
   readout = PARCEL-WEIGHTED MEAN OF BLOCK-GROUP MEDIANS (n_parcels
   weights; explicitly NOT a corridor median — a mean of ACS
   block-group medians, labeled as such in every cell) over block
   groups whose dominant corridor class is stated as a SEPARATE column (dominant-class
   attribution declared, never silent; mixed block groups carry their
   split). CITYWIDE_IN_UNIVERSE variant used only as the comparison
   baseline, labeled.
4. r1-summary.md: the rent readout — corridor commercial rent/SF
   levels and 2021→2024 paired delta; residential gross-rent levels by
   corridor composition; every blank/absence declared; every OPEN
   named (tenant-level rents, lease series, pre-2021 rents are NOT in
   any gated input — the 90s/2000s rent story has no data leg and is
   declared so, never narrated).
- NO-FETCH LAW absolute; PROBE-FETCH = gate FAIL.

## ACCEPTANCE (falsifier each)
- [ ] Leg A conservation: every e14 row with a resolvable corridor
      lands in exactly one (corridor, year) cell; unresolvable count
      declared. FALSIFIER: any count gap.
- [ ] Paired-delta census: paired parcels counted once per year-pair;
      FALSIFIER: a parcel counted in both paired and unpaired pools.
- [ ] Leg B conservation: e22 WARD44_ONLY/INCLUDING_APPROX rows
      reconcile to their panel row count exactly (51 rows measured;
      EXCLUDING_APPROX = 46 and both = 97 carried only as declared
      sensitivity slices, never mixed into the primary); crosswalk
      coverage census sums to the axis 5,133 pins (2,856 assigned +
      2,277 unassigned). FALSIFIER: any count gap at the named slice.
- [ ] Crosswalk method identity: block assignment reproduces the e22
      panel's own n_parcels per geoid EXACTLY (inputs are byte-pinned
      and the method is deterministic; any nonzero n_parcels delta at
      any geoid = method divergence = FAIL, enumerated never absorbed).
      FALSIFIER: any geoid whose n_parcels differs from
      e22-blockgroup-panel.csv (WARD44_ONLY/INCLUDING_APPROX) by any
      amount.
- [ ] Determinism: outputs are re-produced by RE-RUNNING the same
      build procedure (not by paraphrase or re-write); byte-identical
      shas required. FALSIFIER: any re-run sha drift.
- [ ] Zero network fetches: no web_fetch, web_search, curl, or any
      HTTP/browser/search tool event in the seat's persisted cmd-lane
      session transcript (the jsonl whose usage.costUsd records the
      close sums); the only network-host strings in outputs are inert
      text already present in frozen inputs. The seat re-measures
      attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv sha256
      at gate AND at close and asserts equality with
      69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49.
      FALSIFIER: any fetch/search tool event or any chunk-log sha
      change.

## NON-GOALS
No tenant-level or lease data (not captured; OPEN named); no rent
series before 2021 (not captured; declared); no tax computation (V1
owns it); no causal language; R-B3 facts-only (e14 owner/taxpayer
columns are read for EXCLUSION of blank records only, never quoted as
identities).

## DEFECT LEDGER
1. e14 is the assessor's valuation-model rent (adj_rent_sf), not
   observed market rents — carried as a basis caveat in every leg-A
   cell, never restated as observed rents.
2. e22 median_gross_rent is ACS ecological at block-group grain — no
   parcel-level rent exists; the corridor join is compositional, and
   the dominant-class attribution is declared per row.
3. Two assessment snapshots (2021, 2024) are NOT a series: the paired
   delta is a measured two-point change, never a trend.
4. The pin→block crosswalk re-derivation may drift from the e22
   panel's original assignment (build-environment differences); the
   tolerance census in the acceptance governs; drift is enumerated,
   never absorbed.
5. e14 covers parcels in the assessor's commercial valuation universe
   — selection onto that universe is a basis fact; the coverage census
   vs the corridor axis states it.
6. The pin→block-group crosswalk is CLUSTER-level, not
   parcel-location: a pin inherits its cluster's geoid from a single
   cluster lon/lat (pip_audit.csv), so parcels in one cluster share
   one geoid. Losses are structural, not errors: 140 clusters carry no
   lon/lat (428 pins), 618 clusters hit no block polygon, 664 hit
   outside the 23 ACS tracts, 2,277 of 5,133 pins get no block group.
   Any leg-B statement is a cluster-assignment fact carried to
   parcels; it is never a parcel-centroid measurement and is never
   narrated as per-parcel geography.

## PINS — 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.
Cap 70. Session persisted; costUsd measured. Tiering: flash tier.
