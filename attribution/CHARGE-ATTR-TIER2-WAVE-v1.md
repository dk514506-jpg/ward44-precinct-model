---
charge_id: CHARGE-ATTR-TIER2-WAVE-v1
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-25 authorization of Tier 2 light
  threads (T8-T12 of THREADS-MEMO-2026-11-25.md). STAGED — NOT DISPATCHED.
addressee seats: parallel wave, one seat per suite (5 seats)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/

## PRIMARY OBJECTIVE
Execute five light-capture/register threads. T8/T12 are analysis-only over
existing captures; T9 is a register join; T11 is targeted-API; T12 coding.
NO bulk capture.

## FROZEN INPUTS
- 554c8289ea13ba2d attribution/captures/e5-permits-ward44.csv (contact cols)
- 883f0bc11a1714be attribution/captures/e2-lobbyist-contributions.csv
- af82e50042039afd attribution/captures/lob-clients-full.csv
- 82c1808ccd6999de attribution/captures/geocache-cluster-addresses.csv
- 9232082a64470c42 tables/w44_transit_points.csv (n/a here; reference)
- 94bd5c3188a821bf attribution/analysis/linkage-graph/nodes.csv
- ba4f00fe8026c1b8 attribution/analysis/linkage-graph/edges.csv
- e11-feed-entries.csv + the three feed XMLs (attribution/captures/, shas in
  e11-source-manifest.csv)
- names-register index: attribution/analysis/names-register/register-index.csv
  (register.csv is DISK-ONLY, 1,037MB — index is the git lane; a register
  scan must read the disk file read-only)
> Re-derive figures at disk; report differences; do not tune.

## SUITES
- T8 OFFICER-CONTACT → analysis/t8-officers/: census of contact_1/2 names
  and types in e5-permits; roles already carried in the register as
  CONTACT-APPLICANT (57,678 E5 register rows) — join, rank, and map who
  applies across the ward; no new capture.
- T9 REGISTER ROLE-ENRICHMENT → analysis/t9-role-enrich/: node_id →
  register name join (exact normalized; count-then-build; unmerged
  same-string-diff-role carried verbatim); output per-node role-class
  table + updated census; resolves NQ-2 data for the staged site v2
  without rebuilding the graph.
- T10 CRS TRUST CHAINS → NOT A BUILD TASK. Standing deferral behind
  NOTE-STANDARDS-OF-EVIDENCE-TRUST-OWNERSHIP.md; principal-gated. This
  wave does NOT touch CRS. (Carried so the authorization is explicit.)
- T11 OPENCORPORATES TARGETED → analysis/t11-opencor/: named top-20 owner
  entity strings only (list from top20 v2), ≤200 requests (free-tier cap),
  officers/UBO where IL coverage exists; coverage UNMEASURED → per-entity
  result may be NO-COVERAGE, never guessed; manifest row per call batch.
- T12 NEWS-FEED CODING → analysis/t12-feeds/: code e11-feed-entries (75)
  for ward-44 property/owner/entity mentions with the name index; output
  coded table + per-precinct/geocache tie-out; UNVERIFIED tags on any
  name-match below exact.

## ACCEPTANCE (per suite, falsifier each)
- [ ] Counts re-derived at disk by an independent pass quoted in the close;
      T11 request count ≤ 200 with per-batch manifest rows. FALSIFIER: any
      unquoted figure or request-count breach.
- [ ] T9 join reconciles: every node's role classes trace to register rows
      via name_source_row_ref. FALSIFIER: any node whose classes cannot be
      traced; unmerged-role rows silently merged.
- [ ] Determinism byte-identical for all csv outputs; T11 network results
      deterministic per snapshot hash. FALSIFIER: sha drift.
- [ ] No inference beyond stated rules (T12 tags; T9 verbatim roles).

## NON-GOALS
No bulk capture; no CRS; no graph rebuild; no new seats' own scraping.

## DEFECT LEDGER
1. e5 contact fields are free-text — normalize by the register's rules only;
   unmatched stays unmatched.
2. T11 free tier resets monthly — if the cap blocks completion, declare
   partial with the batch manifest, never overrun.
3. e11 feeds were captured 2026-11-25; anything published after capture is
   out of scope (state the as-of date in the close).
