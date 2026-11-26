---
charge_id: CHARGE-ATTR-TIER1-WAVE-v1
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-25 authorization of Tier 1 compute-only
  threads (T1-T7 of attribution/notes/THREADS-MEMO-2026-11-25.md). STAGED —
  NOT DISPATCHED; authoring is not a launch.
addressee seats: parallel wave, one seat per suite (7 seats), cmd GOAT lane
  flash tier per lane law; per-suite close + wave-manifest row each
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/

## PRIMARY OBJECTIVE
Execute seven compute-only analysis suites over frozen, sha-verified
artifacts already at disk — NO new capture, NO external requests. Each suite
writes outputs + close + wave-manifest row under its own directory.

## FROZEN INPUTS (verify sha FIRST ACTION; mismatch = STOP, NOT-DONE)
- b76b51ee9494a260 attribution/analysis/cluster-portfolio/cluster_portfolio.csv
- 1b766aa896342ae1 attribution/analysis/condition-transitions/e19-panel-census.csv
- 2aa629644e7f6dd1 attribution/analysis/condition-transitions/e19-renovation-onsets.csv
- 6fa4018f8786f7fe attribution/analysis/enforcement-outcomes/e17-outcome-ledger.csv
- 3c06d09710c7d5bb attribution/analysis/fine-gap/e18-fine-distribution.csv
- ff705c25455ab216 attribution/analysis/owner-donor-bridge/e20-matched-detail.csv
- 756c07623edd0362 attribution/analysis/lawson-record/gift_window_flags.csv
- 67b2c9f936113ed5 attribution/analysis/top20-reductions-v2/top20_cluster_collapsed_v2.csv
- af82e50042039afd attribution/captures/lob-clients-full.csv
- 883f0bc11a1714be attribution/captures/e2-lobbyist-contributions.csv
- b65c7cefd6f0b06e attribution/captures/e7-matters-filed.csv
- f9eb2e513bfcf27a attribution/captures/e7-matters-sponsored.csv
- d0f5168c01b54e0d attribution/captures/e6-redev-agreements.csv
- 2cf8030f978cffef attribution/captures/isbe-d2-38699-contributors.csv
- 30833e4000aeb5da tables/turnout_2026_precincts.csv
- c2734142ca1e7389 tables/swing_bch_to_surcharge.csv
- eb4a1f0083c82996 tables/crosswalk_legacy_to_2023.csv
- 6e3e0c235a7479a1 attribution/analysis/portfolio-geography/precinct_rollup.csv
- 82c1808ccd6999de attribution/captures/geocache-cluster-addresses.csv
Plus (verified sha 0cddeea38ef22e5d) attribution/analysis/portfolio-geography/
pip_audit.csv and (24775f4d6f53cf45) tables/w44_parcels_stage8.csv.
> Re-derive every figure at disk; report differences; do not tune to match.

## SUITES (T-numbers per THREADS-MEMO; one seat each)
- T1 CONDITION-REDUCTION COUPLING → analysis/t1-condition-coupling/: join E19
  transitions/renovation-onsets to cluster_portfolio + pip_audit; per-owner
  and per-precinct onset-rate contrast for reduction-concentrated vs other
  portfolios; falsifier: T1 rates table re-derivable by one python pass.
- T2 NET-FISCAL LEDGER → analysis/t2-net-fiscal/: fines (E17/E18) vs
  certified reductions per top-20 owner; net-dollar table; falsifier: each
  owner's net reproduced from source rows verbatim.
- T3 TIMING COINCIDENCE → analysis/t3-gift-timing/: gift_window_flags ±90d /
  ±365d against E20-linked appeal-event dates; census only, NO inference
  language beyond the T1/T2/T3 note's vocabulary (coincidence ≠ causation).
- T4 DONOR GEOGRAPHY → analysis/t4-donor-geography/: D2-38699 donors → E20
  matches → pins → precincts (parcels crosswalk) vs swing + rollup layers.
- T5 OFFICIAL-RECORD LEDGER → analysis/t5-official-record/: e7 matters
  filed/sponsored by year/type; e6 TIF agreements by developer + geography
  (parcels crosswalk); zoning-docket outcome census. NOTHING on disk covers
  this leg today; it is the largest new case surface.
- T6 LOBBY CENSUS → analysis/t6-lobby/: lob-clients-full industry/agency
  census for ward-44-linked principals + E2 gifts by employer.
- T7 TURNOUT/SWING HISTORY → analysis/t7-cycle-history/: 2023/2024 returns
  (verified/stage-2) via crosswalk_legacy_to_2023 + 2026 turnout per
  precinct; incumbent-coalition stability vs machine footprint (T1 output).
Legacy-geography joins carry the LEGACY flag.

## ACCEPTANCE (per suite; falsifier each)
- [ ] Outputs + close + wave-manifest row exist; census counts reproduced by
      an independent one-liner in the close. FALSIFIER: any declared number
      not re-derived at disk.
- [ ] No new network requests in any suite (compute-only). FALSIFIER: any
      outbound call in logs.
- [ ] Determinism: re-run byte-identical for every csv output. FALSIFIER:
      any sha drift across runs.
- [ ] No attribution language beyond the rules stated per suite (esp. T3).
      FALSIFIER: any causal verb outside the sanctioned vocabulary.

## PINS — token/cost discipline (standing, from TOKEN-COST-PINS.md)
1. METERING: every checkpoint line logs `T1 turns=<n>/<cap> proj=<peak>` where
   proj = turns_used/turns_elapsed extrapolated; projection > cap forces
   write-first completion (append remaining sections, close, stop) — no
   silent breach, no mid-air scope expansion.
2. READ-ORDERING: read index/manifest artifacts FIRST
   (wave-manifest.csv, register-index.csv, source manifests, close-report
   headers); NEVER load a raw corpus where the index answers the question —
   register.csv (1,037MB, disk-only) is grep/row-ref access only, never a
   full read. Never re-read a file the seat has already read this run.
3. BATCHING: batch shell commands (one call, multiple greps/passes); never
   spend a turn on a single wc/sha that could ride an existing batch.
4. WRITE-FIRST: deliverable skeleton written first action, sections appended
   as completed, completion marker last — a cap death then leaves salvage.
5. TIERING: assigned seat model is the cheapest tier that can carry the leg
   (flash tiers for capture/analysis); advisory/judge passes route to the
   Nous FREE lane only with principal approval; routers barred from
   attribution-gated seats.
6. COST ACCOUNTING: sessions PERSISTED (no --no-session) on every metered
   seat; `usage.costUsd` from the session ledger recorded in the close and
   ledger.md — estimated cost is an authoring defect.
7. CONTINUATION OVER RE-DISPATCH: a cap death with artifacts at disk gets a
   micro-continuation scoped to the missing sections only — never a full
   re-run, never a re-submission of data already fetched.
## NON-GOALS
No new capture; no graph rebuild; no edits to gated artifacts; no site work.

## DEFECT LEDGER
1. cluster_portfolio's practitioner-event credit inflation (TAXPAYER OF
   2,229 events/236 pins, disclosed in e16 close) — carry verbatim, label;
   do not silently resolve.
2. Legacy join may null some 2023→2026 precinct cells — nulls counted,
   never zero-filled.
3. T4 donors without a pin path read 'no geographic placement', never
   assigned by name guess.
