# Close — Seat Z3 (ELMS timeline capture leg)
Status: COMPLETE — skeleton written first; sections appended; marker appended LAST.
Charge: CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1 (sha256 602217668318be0eb37132f27c2e230bad61c620bfc53a429348a4efcd46acb8; sha16 pin 602217668318be0e verified FIRST ACTION).

## Route and host ledger (entered at skeleton time)
- Host of record (ONLY): https://api.chicityclerkelms.chicago.gov — ELMS /matter and /matter/recordNumber endpoints.
- FETCH LAW: single host; no attachment bytes; no journal/S3/wikipedia; no citywide query without sponsor filter; no controllingBody recall filter; no filingOffice/ward recall filter.
- Filter of record (primary): sponsors/any(s: s/sponsorName eq '{NAME}') and introductionDate ge {START}T00:00:00Z and introductionDate le {END}T23:59:59Z.
  - Tunney: NAME='Tunney, Thomas'; window 2003-01-01 .. 2023-05-15.
  - Lawson: NAME='Lawson, Bennett R.'; window 2023-05-23 .. 2026-12-31.
- Secondary (measured recall delta): filingSponsorId eq '{ID}' with same date window; IDs pinned from e7-persons.
- $select pin (list pages): recordNumber,fileYear,status,subStatus,filingSponsor,filingSponsorId,introductionDate,finalActionDate,shortTitle,title,matterCategory,controllingBody,type,legacyRecordNumber,filingOffice. Host returned the full 35-key list schema (selector ignored as probed); all index fields are list-side.
- Paging pin: top=/skip= (never $limit); top=500 disk-proven page size.
- FALSIFIER CHECK: every chunk-log URL is on the single host of record; 0 foreign hosts.

## Charge & frozen-input verification
- Charge sha256 602217668318be0eb37132f27c2e230bad61c620bfc53a429348a4efcd46acb8 (sha16 602217668318be0e) verified FIRST ACTION, before any fetch.
- e6e7-source-manifest.csv a94264ee20f7fc7603bdd846e042ae08447f67fa19ae2bc398708272faa4e2d6 = pin; e7-persons.json f351b75f04780f5b4114f8d859d2f4c00ce9d57973c9c8da602af1a2c5316ba4 = pin; e7-matters-filed.csv b65c7cefd6f0b06e8d03c9c926528ac0635265ba58e833084d6cecab34eecfba = pin; T13R charge ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74 = pin; z2-probe-receipt.md re-measured beab63a2810ef6c715fd0f3fb8092ef50e08d85419da6709962be76fbe3d3edb (no sha pin stated for it in charge; gate re-measurement).
- e6-details/: file count 318 = pin; .e6e7-census.json per_file = 318 entries, 318 re-hash MATCH, 0 MISMATCH (both recorded, per FROZEN INPUT 4). Aggregate dir sha 2d1005d811bdeaec5401418369dcdad3850dc06ddaf82b129b848d307e3464b8 cited for continuity only, not the verification target.
- Re-measured at close-authoring time: all above 0 drift; parent artifacts byte-unchanged.
- Roster IDs verified against e7-persons.json: Tunney F4014176-F888-EC11-8D20-001DD804FD38 (ward 44, displayName 'Tunney, Thomas ' trailing space — NOT used); Lawson 1628D550-6CF3-ED11-A7C6-001DD804FC2B (ward 44).
- NAME-STRING PIN used in every sponsors/any query: 'Tunney, Thomas' and 'Lawson, Bennett R.' exactly. The trailing-space displayName and startswith/contains (measured HTTP 400) were not used. Tunney meta.count 5467 confirms no 0-count name-string defect.

## Diff census (computed before any detail fetch)
- FIRST deliverable z3-diff-census.md (49 lines; sha 82e88ec25d6429262c97434407bbb3a0706fa1383e0bbce05e4da2094a1fb321), computed before any detail fetch; 0 detail fetches executed anywhere in the leg. Re-run on unchanged inputs byte-identical (same sha) — determinism PASS.
- meta.count (capture time) = close-time re-read: Lawson sponsor 367/367, Tunney sponsor 5467/5467, Lawson filing 130/130, Tunney filing 4934/4934 — DRIFT NOTE: delta 0 on all four routes (4 count-only fetches logged CL-024..CL-027).
- Disk diff: e6-details 318-record recordNumber base; overlap 0 on all four routes; net-new = 367 + 5467 + 130 + 4934 route occurrences (100%, as declared in EFFICIENCY 1). No detail re-fetch of any e6-details recordNumber — gate PASS.
- FA-NULL (detail-trigger population, keyed on FA-NULL never status): Lawson sponsor 97/367 (charge full-surface reference 98/367; 1-row delta is the introductionDate window, carried as measured), Tunney sponsor 92/5467, Lawson filing 28/130, Tunney filing 26/4934. 11 Lawson FA-null rows carry status '90-Final' and 1 R2023-773 at '5-Council Consideration' carries a populated FA — measured status/FA drift, not a defect.
- Co-sponsorship: Lawson∩Tunney sponsor-membership recordNumbers = 0 — structural 0 (disjoint tenures; sponsors[] null on all fetched rows), never a silent measurement.
- filingSponsorId distribution (verbatim; zero-GUID never coerced): Lawson sponsor 130 pinned / 227 foreign / 10 zero-GUID; Tunney sponsor 4934 / 532 / 1; filing-sponsor routes 130/0/0 and 4934/0/0. The 137-vs-130 name/id divergence is exactly the 7 Lawson-named zero-GUID rows; 3 further zero-GUID rows filed by 'Johnson, Brandon' are carried verbatim with NULL-FILING-ID.
- ZONING-RELATED classification (DEFECT 4 precedence): structured '| Title 17' 19 (Lawson sponsor 2/367, matching the charge premise), title-limb only 35, unclassified 10844; structured and title-only counts reported separately, delta visible.

## Budget table (planned vs actual; cap 60 FIXED)
| item | planned (computed need) | actual | note |
|---|---|---|---|
| primary-route list pages | ceil(367/500)+ceil(5467/500)=1+11=12 | 12 | sponsor-membership |
| secondary-route list pages | ceil(130/500)+ceil(4934/500)=1+10=11 | 11 | filing-sponsor recall delta |
| FA-NULL detail-trigger population | 97+92+28+26=243 | 0 | detail leg narrowed to 0 (declared below) |
| computed total need | 23+243=266 (>60) | — | SPLIT / breach DECLARED, never hidden |
| close-time drift count re-reads | 4 | 4 | CL-024..CL-027 |
| TOTAL fetch requests (cap 60) | 266 computed / 60 cap | 27 | 23 pages + 4 drift; 0 retries, 0 FAIL-OPEN |
- DECLARATION: computed need exceeds the FIXED 60 cap — Z2P sub-budget-breach convention (breach declared and carried, never hidden, never silently narrowed). The narrowed scope is the DETAIL leg only: 0 detail fetches, lawful because the index requires no per-action history and no sponsors[] (both null on list rows; co-sponsorship structurally 0); FA-null rows lawfully carry EMPTY:FA-NULL-LIST-SIDE per EFFICIENCY 2, so z3-details/ is EMPTY with trigger count 0 declared. The LIST leg is carried in full (23 pages). Actual 27/60 <= 60.

## Reconciliation & acceptance
- z3-matters-index.csv: 10,898 rows (sha 463fec4830ac21e03d376647b8416e57f54f57484b6bc9a0e8c2fc3c577b94be), one per route occurrence: Lawson sponsor 367 / Tunney sponsor 5467 / Lawson filing 130 / Tunney filing 4934 — each == its meta.count. MATTER-KEY dedup: 5,827 distinct MATTER-KEY; 7 multi-record re-filing groups; later recordNumber is SURVIVOR, superseded rows kept and marked REFIL-OF (9 marked occurrences). Both rows kept; matter count uses MATTER-KEY, row count reports both.
- z3-reconciliation.csv: 23 rows (sha 1a890604300c6e90fc8eb8b65cb6c2b7857f8301cf2991272d839ecc21d1e21d), bidirectional: per-alderman index rows vs meta.count per route, unique-recordNumber conservation, disk-overlap 0, net-new, FA-null; filingSponsorId distribution; co-sponsorship 0; name/id divergence 7+3. 1 DECLARED row (surface zero-GUID 10 vs Lawson-named class 7), with reason — not an undeclared count gap.
- [x] Diff census precedes detail fetches; byte-stable re-run; 0 disk re-fetch. [x] Bidirectional reconciliation: 0 undeclared gaps; every row sourced to CL-xxx chunk-log row (DISK-REUSE unused, 0 overlap). [x] Roster completeness: every cited chunk-log row's filter names a pinned sponsor; zero-GUID carried verbatim (11 FLAGS=NULL-FILING-ID); 0 malformed recordNumbers. [x] Timeline anchor: 10,655 rows carry published finalActionDate; 243 carry EMPTY:FA-NULL-LIST-SIDE; introductionDate carried alongside, never substituted. 650 rows have finalActionDate == introductionDate as published in the source (verbatim, not a silent default). [x] Determinism: derived CSVs re-built byte-identical (0 sha drift). [x] chunk-log sha recorded and unchanged; single host. [x] Budget: computed need 266 declared; actual 27 <= 60; no required field dropped.
- z3-details/: EMPTY, 0 files — lawful EMPTY outcome with trigger count 0 declared (above).

## Chunk-log sha & single-host discipline
- chunk-log.csv sha 3fc4e8e46daded249e8e35d93810db039649c92feda79224746082d66cd3bf1e — 27 data rows, all FETCHED, 0 retries, 0 FAIL-OPEN, 0 declared fetch-failed pages.
- 23 saved list-page samples in samples/ (one per page), each byte-saved with sha in its chunk-log row; 4 drift-check rows are count-only notes (sha field carries the page sha plus '(count-only, not saved)').
- 0 foreign hosts; 0 attachment/PDF bytes; 0 citywide queries; 0 full-text mining. Host ledger entered at skeleton time and unchanged.

## Metering (lane/billing)
- Lane/billing (observed from this session's own metadata; no dispatch note supplied — boilerplate from prior seats NOT transcribed): OpenRouter lane via the opencode CLI; model tencent/hy4-flash; flash tier; charge cap 150. Not cmd/Command Code, not Nous, not Xiaomi.
- Metering surface checked: ~/.hermes/cache/scratch/usage_ledger_per_request.jsonl (4,101 records, all provider=nous / model=~z-ai/glm-flash-latest, no record for this lane/session), ~/.hermes/cron/usage_audit.jsonl (1 cron record), ~/.local/state/opencode/ (model.json + kv.json + prompt-history.jsonl; no cost/usage field).
- `usage.costUsd`: UNMEASURED-NO-METER — this lane's metering surface exposes no usage.costUsd record for this session. No estimate fabricated (TOKEN-COST-PINS pin 6: estimated cost = authoring defect). Reported as measured-status fact, not a guess.

## ORCHESTRATOR AMENDMENT (2026-11-27, gate)
COST METERING CORRECTION: the metering surface DOES expose this
session's cost — the opencode session DB (session
ses_de0d815a3ffeq4Sg0XqZGz4qfE, model tencent/hy4-flash via OpenRouter):
43 assistant records, measured cost $0.0123314 (sum of message-level
cost fields, re-read by the orchestrator at gate). The seat's
UNMEASURED-NO-METER disposition is superseded; no estimated figure was
fabricated by the seat, so no defect — the session id was simply not
self-visible to the seat. Lane/billing record: opencode lane →
OpenRouter (tencent/hy4-flash), NOT cmd/GOAT (GOAT was out of credits;
principal-directed lane switch).
- T1 turns ≈ 40/150, proj ≈ 46 (self-counted tool invocations at close-authoring time). Cap 150 not approached. Write-first skeleton, batched shells, index-first reads, no re-reads of unchanged files.

## Completion marker
DONE-Z3
