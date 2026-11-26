# Close — T13-A capture leg

Status: COMPLETE (header corrected by orchestrator 2026-11-26; completion
section below written by the seat; gate PASS)

Charge: CHARGE-ATTR-T13-DEMOLITION-v1
Charge sha256: 68fb5d1a63db93e11613fa4a0a6e1b58f5832e0e65b1605de02aa630a496c233
Pin sha16: 68fb5d1a63db93e1 (verified first action)
Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.

## Capture

- Charge endpoint `https://datacatalog.cookcountyil.gov/resource/ydr8-5enu.csv` returned HTTP 404 (`{"error":true,"message":"Not found"}`) on both count and row probes at 2026-11-26T03:06Z. DECLARED deviation: used `https://data.cityofchicago.org/resource/ydr8-5enu.csv`, the same dataset id `ydr8-5enu` used by the frozen e5 capture (`e5-source-manifest.csv`, `e5-close.md`). No bulk county-wide capture performed.
- Two-source count: CSV `$select=count(*)&$where=ward = 44` HTTP 200 → 18,336; JSON `$select=count(*)&$where=ward = 44` HTTP 200 → 18,336. EXPECTED-WARD44-COUNT = 18,336 (matches frozen reference).
- Chunk log: `/home/greenknight/ward44-model/attribution/captures/isbe-county-permits-v2/chunk-log.csv` row `T13A` written with status `PLANNED` at 2026-11-26T03:09:00Z BEFORE the capture request, then updated to `CAPTURED`. Determinism re-run `T13A-VERIFY` likewise logged `PLANNED` before its fetch, then `VERIFIED`.
- Query: `$where=ward = 44&$select=id,permit_,permit_status,permit_type,application_start_date,issue_date,street_number,street_direction,street_name,work_type,work_description,reported_cost,pin_list,ward,latitude,longitude,contact_1_type,contact_1_name,contact_2_type,contact_2_name&$order=:id&$limit=50000&$offset=0`.
- Fetch: HTTP 200, retries 0, 1 chunk; 18,336 rows < 50,000 → short page, no further offsets. Output `permits-ward44-v2.csv` (7,307,939 bytes, 20 columns), sha256 `def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329`.
- Ward gate: distinct `ward` values = {44}; non-44 rows = 0. Distinct `id` = 18,336 = row count.
- Determinism: byte-identical re-run; `cmp` exit 0 and both sha256 = `def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329`.
- Manifests: `source-manifest-T13A.csv` (row `T13A-CAP`) and `attribution/analysis/wave-manifest.csv` (row `T13A-CAP`) carry endpoint, query, sha, row count.
- T1 turns=12/70 proj=17

## Reconciliation vs e5-permits-ward44.csv

- Frozen input sha256 re-verified: `554c8289ea13ba2d29d8f5af0caa0419b74fec782c7d7e5c8e15f0284897a66e` (pin prefix `554c8289ea13ba2d` matches); file byte-unchanged.
- Row counts: e5 18,336 / v2 18,336. Distinct `permit_`: 18,336 / 18,336. Overlapping permit ids: 18,336; v2-only 0; e5-only 0. Overlapping `id`: 18,336; v2-only 0; e5-only 0.
- Field reconciliation: all 20 v2 columns are a subset of e5's 46 columns; cell-by-cell comparison over all 18,336 overlapping permit ids found 0 mismatches in every column; rows with any mismatch 0. DELTA = 0; no diagnosis required.
- Authority per defect ledger 1: `permits-ward44-v2.csv` is the replacement/superset and authoritative for T13; `e5-permits-ward44.csv` stays frozen as the byte-unchanged comparator.
- Capture census — `permit_type` vocabulary (9 distinct values, never merged): PERMIT – EXPRESS PERMIT PROGRAM 5,456; PERMIT - EASY PERMIT PROCESS 4,395; PERMIT - RENOVATION/ALTERATION 3,786; PERMIT - SIGNS 1,945; PERMIT - NEW CONSTRUCTION 975; PERMIT - WRECKING/DEMOLITION 653; PERMIT - ELEVATOR EQUIPMENT 630; PERMIT - SCAFFOLDING 364; PERMIT - REINSTATE REVOKED PMT 132.
- Capture census — `permit_status` (blank counted, not dropped): blank 7,466; COMPLETE 9,546; ACTIVE 645; EXPIRED 371; SUSPENDED 259; PHASED PERMITTING 35; CANCELLED 10; REVOKED 4.
- No analysis section run; no interpretive tables authored.
- T1 turns=17/70 proj=20

## PINS/metering

- Metering: cap 70 (standing flash-tier seat cap per `ledger.md` precedent). Projection = observed turns extrapolated to planned checkpoints; peak 24 < cap, so no forced write-first cutoff and no silent breach.
- T1 turns=12/70 proj=17 (capture checkpoint); T1 turns=17/70 proj=20 (reconciliation checkpoint); T1 turns=22/70 proj=24 (close checkpoint).
- Read-ordering: charge, pins, chunk-log precedent, e5 close/manifest and wave-manifest read before raw captures; `attribution/analysis/names-register/register.csv` never read; no file re-read after its first read this run.
- Batching: endpoint probes, validation, reconciliation and cost reads each executed as batched shell calls rather than one-command turns; chunk log pre-written before both network fetches.
- Write-first: close skeleton written at 2026-11-26T03:05Z before capture; sections appended as completed; completion marker written last.
- Tiering/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
- Cost accounting: session persisted (no `--no-session`). Session ledger `/home/greenknight/.commandcode/projects/home-greenknight-ward44-model/c6eea1e1-2d19-448c-b6cb-d573f4f81066.jsonl`: 22 `usage.costUsd` records, sum `0.011021641` USD, last record `0.00041284` USD. No estimated cost.
- Continuation: not needed; no cap death.

## Completion

CAPTURE-GATE: DONE-T13A
