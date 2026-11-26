---
charge_id: CHARGE-ATTR-T13-DEMOLITION-v1
issued: 2026-11-25
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-25 authorization of "the demolition
  leg" (T13, THREADS-MEMO). STAGED — NOT DISPATCHED.
addressee seat: one capture seat + one analysis seat (sequential pipeline)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/

## PRIMARY OBJECTIVE
Capture the county-wide building-permit dataset (ydr8-5enu,
datacatalog.cookcountyil.gov) under a STRICT ward-44 + column-slice gate, then
build the demolition/wrecking analysis: physical-destruction leg of the
disinvestment theory, per precinct and per owner-cluster over time.

## CAPTURE SPEC (pre-registration in the charge per standing law)
- Endpoint: https://datacatalog.cookcountyil.gov/resource/ydr8-5enu.csv
- FILTER: ward=44 ONLY (the county-wide 853,832-row table is NOT captured in
  bulk; the size gate stands — ~0.3-0.4GB name-bearing slice rejected by
  prior ruling).
- COLUMNS: id, permit_, permit_status, permit_type, application_start_date,
  issue_date, street_number, street_direction, street_name, work_type,
  work_description, reported_cost, pin_list, contact_1_type, contact_1_name,
  contact_2_type, contact_2_name (the captured ward-44 file already carries
  lat/lon; keep if free).
- Chunk pattern: $limit=50000 ordered slices, chunk log before each capture
  (E1/E13 precedent); two-source count vs a $select=count(*) probe.
- FROZEN REFERENCE INPUT: 554c8289ea13ba2d e5-permits-ward44.csv (18,336 rows;
  the new capture must reconcile: same-source rows for overlapping permits
  must match or the delta is DECLARED and diagnosed).

## ANALYSIS (after capture gates)
- analysis/t13-demolition/: wrecking/demolition share per precinct per year;
  cost distribution; operator/contact census (joins the T8 register lane);
  demolition-vs-renovation contrast against E19 condition transitions and
  T1 outputs (if T1 wave has gated; else standalone tables). Data-quality
  wall: pre-2000 rows and blank-status rows counted, not dropped.

## ACCEPTANCE (falsifier each)
- [ ] Two-source row count equal or delta DECLARED with diagnosis.
      FALSIFIER: silent count mismatch.
- [ ] Precinct/year demolition census reproduced by an independent pass.
- [ ] Determinism byte-identical re-runs.
- [ ] No row outside ward=44 in the captured artifact. FALSIFIER: any
      non-44 ward value.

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
No county-wide bulk download; no out-of-ward permit capture (T14-class
thread stays principal-gated); no inference language beyond demolition facts.

## DEFECT LEDGER
1. e5-permits already gated — the new capture is a REPLACEMENT/SUPERSET;
   keep e5 byte-unchanged; version the new artifact -v2 and record which is
   authoritative per the misattribution rule.
2. contact fields free-text — register rules only.
3. permit_type vocabulary drift across years — count the vocabulary, never
   silently merge types.
