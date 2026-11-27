[0m
> build · tencent/hy4-flash
[0m
[0m$ [0msha256sum /home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z4-POLICY-TIMELINE-ASSEMBLY-v1.md && printf '\n--- sha16 (first 16 hex) ---\n' && sha256sum /home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z4-POLICY-TIMELINE-ASSEMBLY-v1.md | cut -c1-16
896e30c63889b4700e6c41ab995cada988a3291b87335ea7cbf39fe95a33f935  /home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z4-POLICY-TIMELINE-ASSEMBLY-v1.md

--- sha16 (first 16 hex) ---
896e30c63889b470
[0m
Charge sha16 matches pin `896e30c63889b470`. Now reading the full contract.
[0m→ [0mRead attribution/CHARGE-ATTR-Z4-POLICY-TIMELINE-ASSEMBLY-v1.md
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== FROZEN INPUT SHAS ===" && sha256sum attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv attribution/captures/z3-elms-timeline-v1/z3-diff-census.md attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md attribution/memos/MEMO-T13M-demolition-readout.md && echo "=== row counts ===" && wc -l attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv
=== FROZEN INPUT SHAS ===
463fec4830ac21e03d376647b8416e57f54f57484b6bc9a0e8c2fc3c577b94be  attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv
82e88ec25d6429262c97434407bbb3a0706fa1383e0bbce05e4da2094a1fb321  attribution/captures/z3-elms-timeline-v1/z3-diff-census.md
ec77d79b0adfd1edec9694e4c01b6fba26e7ad9a1e7497f51d88ff8e405d81ab  attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md
a30a7646e6987ac4e239c416b2823384d703c8abfc23f296c1cb0a22fdf03bcf  attribution/memos/MEMO-T13M-demolition-readout.md
=== row counts ===
10899 attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv
[0m
Charge verified. Now measuring the four frozen inputs and locating the pins file.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== locate pins charge ===" && find . -iname '*T13R-PINPLACEMENT*' -print 2>/dev/null && echo "=== attribution tree (depth 3) ===" && find attribution -maxdepth 3 -type d -print 2>/dev/null | sort
=== locate pins charge ===
./attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
=== attribution tree (depth 3) ===
attribution
attribution/analysis
attribution/analysis/clark3839
attribution/analysis/clark3839/isbe-d2-allperiods
attribution/analysis/clark-characteristics
attribution/analysis/cluster-portfolio
attribution/analysis/condition-transitions
attribution/analysis/enforcement-outcomes
attribution/analysis/fine-gap
attribution/analysis/giving-timeline
attribution/analysis/lawson-record
attribution/analysis/linkage-graph
attribution/analysis/linkage-graph-audit
attribution/analysis/machine-scorecard
attribution/analysis/n2-corridor
attribution/analysis/names-register
attribution/analysis/owner-donor-bridge
attribution/analysis/portfolio-geography
attribution/analysis/reduction-market
attribution/analysis/reduction-market/__pycache__
attribution/analysis/renttax-ecological
attribution/analysis/servicetogive
attribution/analysis/servicetogive/__pycache__
attribution/analysis/t13dc-deed-chain
attribution/analysis/t13-demolition
attribution/analysis/t13f2-flippers
attribution/analysis/t13f-fold
attribution/analysis/t13g-asofsitus
attribution/analysis/t13l-lag
attribution/analysis/t13n-ownership
attribution/analysis/t13r-pin-placement
attribution/analysis/targeted-clark
attribution/analysis/targeted-clark-quarantine
attribution/analysis/top20-reductions
attribution/analysis/top20-reductions-v2
attribution/behavior
attribution/captures
attribution/captures/assessor-parcel-addresses-v1
attribution/captures/crs-deeds-corridor-baseline-v1
attribution/captures/crs-deeds-corridor-baseline-v1/__pycache__
attribution/captures/crs-deeds-wrecking-v1
attribution/captures/crs-deeds-wrecking-v1/__pycache__
attribution/captures/crs-topclusters
attribution/captures/e6-details
attribution/captures/isbe-county-permits-v2
attribution/captures/isbe-d2-receipts-v2
attribution/captures/isbe-d2-receipts-v2/raw
attribution/captures/isbe-d2-receipts-v2/text
attribution/captures/isbe-d2-text
attribution/captures/isbe-filings
attribution/captures/tif-pdfs
attribution/captures/tif-pdfs-text
attribution/captures/z2-policy-probe
attribution/captures/z2-policy-probe/samples
attribution/captures/z3-elms-timeline-v1
attribution/captures/z3-elms-timeline-v1/samples
attribution/captures/z3-elms-timeline-v1/z3-details
attribution/memos
attribution/notes
attribution/reviews
attribution/scout
attribution/scout/briefs
[0m
The Z3 index sha16 `463fec4830ac21e0` matches the pinned authoring value. Now verifying the PINS file sha256.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== pins charge sha256 ===" && sha256sum attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md && echo "expected: ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74"
=== pins charge sha256 ===
ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74  attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
expected: ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74
[0m
PINS verified. Now reading the governing documents and data schema in parallel.
[0m→ [0mRead attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
[0m→ [0mRead attribution/memos/MEMO-T13M-demolition-readout.md
[0m→ [0mRead attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md
[0m→ [0mRead attribution/captures/z3-elms-timeline-v1/z3-diff-census.md
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== CSV header ===" && head -n 1 attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv && echo "=== first 3 data rows ===" && sed -n '2,4p' attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv && echo "=== stage dir exists? ===" && ls -la attribution/analysis/z4-policy-timeline/ 2>&1 || echo "NOT PRESENT"
=== CSV header ===
recordNumber,legacyRecordNumber,MATTER-KEY,personId,sponsorId,sponsor_name,filingSponsor,title,introductionDate,finalActionDate,status,subStatus,fileYear,source,FILTER,filingOffice,TIMELINE-ANCHOR,ZONING-RELATED,ZONING-BASIS,REFIL-OF,FLAGS,CHUNK-LOG-ROW
=== first 3 data rows ===
O2023-0001197,O2023-2306,O2023-2306,1628D550-6CF3-ED11-A7C6-001DD804FC2B,1628D550-6CF3-ED11-A7C6-001DD804FC2B,"Lawson, Bennett R.","Lawson, Bennett R.",Exemption from physical barrier requirement for commercial driveway alley access for Over Torstenson Glass,2023-06-21T15:00:00+00:00,2023-07-19T15:00:00+00:00,90-Final,Passed,2023,ELMS-LIST,FILING-SPONSOR,44,2023-07-19T15:00:00+00:00,FALSE,UNCLASSIFIED,,,CL-013
O2023-0001690,O2023-2074,O2023-2074,1628D550-6CF3-ED11-A7C6-001DD804FC2B,1628D550-6CF3-ED11-A7C6-001DD804FC2B,"Lawson, Bennett R.","Lawson, Bennett R.",Exemption from physical barrier requirement for commercial driveway alley access for 3737 N Clark St LLC,2023-06-21T15:00:00+00:00,2023-06-21T15:00:00+00:00,90-Final,Passed,2023,ELMS-LIST,FILING-SPONSOR,44,2023-06-21T15:00:00+00:00,FALSE,UNCLASSIFIED,,,CL-013
O2023-0001691,O2023-2072,O2023-2072,1628D550-6CF3-ED11-A7C6-001DD804FC2B,1628D550-6CF3-ED11-A7C6-001DD804FC2B,"Lawson, Bennett R.","Lawson, Bennett R.",Exemption from physical barrier requirement for commercial driveway alley access for Nurturing Niche Lincoln Park Inc.,2023-06-21T15:00:00+00:00,2023-06-21T15:00:00+00:00,90-Final,Passed,2023,ELMS-LIST,FILING-SPONSOR,44,2023-06-21T15:00:00+00:00,FALSE,UNCLASSIFIED,,,CL-013
=== stage dir exists? ===
ls: cannot access 'attribution/analysis/z4-policy-timeline/': No such file or directory
NOT PRESENT
[0m
Now let me inspect the index CSV schema and existing ledger/manifest conventions.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== ledger candidates ===" && find attribution -maxdepth 2 -iname '*ledger*' -print 2>/dev/null && echo "=== wave-manifest ===" && find attribution -maxdepth 2 -iname '*manifest*' -print 2>/dev/null && echo "=== analysis root files ===" && ls -la attribution/analysis/ | head -50
=== ledger candidates ===
=== wave-manifest ===
attribution/captures/lob-clients-source-manifest.csv
attribution/captures/.manifest-check.json
attribution/captures/e2-source-manifest.csv
attribution/captures/e5-source-manifest.csv
attribution/captures/e11-source-manifest.csv
attribution/captures/e3-source-manifest.csv
attribution/captures/geocache-source-manifest.csv
attribution/captures/tifpdfs-source-manifest.csv
attribution/captures/isbe-source-manifest.csv
attribution/captures/e15-source-manifest.csv
attribution/captures/crs-source-manifest.csv
attribution/captures/e13e14-source-manifest.csv
attribution/captures/e1-source-manifest.csv
attribution/captures/e6e7-source-manifest.csv
attribution/scout/manifest-candidates-VIOL.md
attribution/scout/manifest-candidates-B.md
attribution/scout/MANIFEST-CANDIDATES.md
attribution/scout/manifest-candidates-A.md
attribution/scout/manifest-candidates-C.md
attribution/analysis/wave-manifest.csv
=== analysis root files ===
total 408
drwxrwxr-x 32 greenknight greenknight 12288 Nov 27 09:59 .
drwxrwxr-x  9 greenknight greenknight 16384 Nov 27 17:26 ..
-rw-rw-r--  1 greenknight greenknight  3282 Nov 25 13:37 CHARGE-ATTR-ANA-E16-REDUCTION-MARKET-v1.md
-rw-rw-r--  1 greenknight greenknight  2559 Nov 25 13:37 CHARGE-ATTR-ANA-E17-ENFORCEMENT-OUTCOMES-v1.md
-rw-rw-r--  1 greenknight greenknight  1900 Nov 25 13:37 CHARGE-ATTR-ANA-E18-FINE-GAP-v1.md
-rw-rw-r--  1 greenknight greenknight  2722 Nov 25 13:37 CHARGE-ATTR-ANA-E19-CONDITION-TRANSITIONS-v1.md
-rw-rw-r--  1 greenknight greenknight  3007 Nov 25 13:37 CHARGE-ATTR-ANA-E20-OWNER-DONOR-BRIDGE-v1.md
-rw-rw-r--  1 greenknight greenknight  3213 Nov 25 13:37 CHARGE-ATTR-ANA-E21-MACHINE-SCORECARD-v1.md
-rw-rw-r--  1 greenknight greenknight  3621 Nov 25 13:37 CHARGE-ATTR-ANA-E22-RENTTAX-ECOLOGICAL-v1.md
-rw-rw-r--  1 greenknight greenknight  2687 Nov 25 14:39 CHARGE-ATTR-ANA-GRAPH-AUDIT-v1.md
-rw-rw-r--  1 greenknight greenknight  9658 Nov 25 09:03 CHARGE-ATTR-CLUSTER-PORTFOLIO-v1.md
-rw-rw-r--  1 greenknight greenknight  9832 Nov 25 09:16 CHARGE-ATTR-LAWSON-RECORD-v1.md
-rw-rw-r--  1 greenknight greenknight 14849 Nov 25 14:51 CHARGE-ATTR-LINKAGE-GRAPH-v1.md
-rw-rw-r--  1 greenknight greenknight  6264 Nov 25 14:41 CHARGE-ATTR-NAMES-REGISTER-v1.md
-rw-rw-r--  1 greenknight greenknight 10113 Nov 25 11:56 CHARGE-ATTR-PORTFOLIO-GEOGRAPHY-v1.md
drwxrwxr-x  3 greenknight greenknight  4096 Nov 25 21:11 clark3839
drwxrwxr-x  2 greenknight greenknight  4096 Nov 24 23:49 clark-characteristics
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 09:15 cluster-portfolio
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 13:54 condition-transitions
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 13:47 enforcement-outcomes
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 13:50 fine-gap
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 23:46 giving-timeline
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 09:35 lawson-record
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 15:56 linkage-graph
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 16:00 linkage-graph-audit
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 14:10 machine-scorecard
drwxrwxr-x  2 greenknight greenknight  4096 Nov 27 09:32 n2-corridor
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 15:51 names-register
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 14:03 owner-donor-bridge
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 12:11 portfolio-geography
drwxrwxr-x  3 greenknight greenknight  4096 Nov 25 13:43 reduction-market
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 14:16 renttax-ecological
drwxrwxr-x  3 greenknight greenknight  4096 Nov 25 21:23 servicetogive
drwxrwxr-x  2 greenknight greenknight  4096 Nov 26 23:47 t13dc-deed-chain
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 21:16 t13-demolition
drwxrwxr-x  2 greenknight greenknight  4096 Nov 27 07:57 t13f2-flippers
drwxrwxr-x  2 greenknight greenknight  4096 Nov 26 15:50 t13f-fold
drwxrwxr-x  2 greenknight greenknight  4096 Nov 26 17:05 t13g-asofsitus
drwxrwxr-x  2 greenknight greenknight  4096 Nov 26 17:02 t13l-lag
drwxrwxr-x  2 greenknight greenknight  4096 Nov 26 17:04 t13n-ownership
drwxrwxr-x  2 greenknight greenknight  4096 Nov 26 15:21 t13r-pin-placement
drwxrwxr-x  2 greenknight greenknight 16384 Nov 24 23:14 targeted-clark
drwxrwxr-x  2 greenknight greenknight  4096 Nov 24 21:24 targeted-clark-quarantine
drwxrwxr-x  2 greenknight greenknight  4096 Nov 24 20:49 top20-reductions
drwxrwxr-x  2 greenknight greenknight  4096 Nov 25 07:39 top20-reductions-v2
-rw-rw-r--  1 greenknight greenknight 42217 Nov 27 16:43 wave-manifest.csv
[0m
[0m$ [0mcd /home/greenknight && echo "=== ledger.md files ===" && find . -name 'ledger.md' -print 2>/dev/null && echo "=== wave-manifest header + tail ===" && head -n 2 attribution/analysis/wave-manifest.csv && printf '...\n' && tail -n 8 attribution/analysis/wave-manifest.csv && echo "=== python/pandas ===" && python3 -c "import pandas; print('pandas', pandas.__version__)" 2>&1
=== ledger.md files ===


<shell_metadata>
shell tool terminated command after exceeding timeout 120000 ms. If this command is expected to take longer and is not waiting for interactive input, retry with a larger timeout value in milliseconds.
</shell_metadata>
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== ledger.md files in repo ===" && find . -name 'ledger.md' -print 2>/dev/null; echo "=== any ledger ==="; find . -iname '*ledger*' -print 2>/dev/null | head -30
=== ledger.md files in repo ===
./ledger.md
=== any ledger ===
./attribution/analysis/enforcement-outcomes/e17-outcome-ledger.csv
./ledger.md
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== wave-manifest header ===" && head -n 2 attribution/analysis/wave-manifest.csv && echo "=== tail ===" && tail -n 8 attribution/analysis/wave-manifest.csv && echo "=== pandas ===" && python3 -c "import pandas; print('pandas', pandas.__version__)" 2>&1
=== wave-manifest header ===
slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count
E16-REDUCT,ANALYSIS,ATTR-ANA-E16,,,practitioner_key;certified_reduction_dollars;distinct_pins;appeal_events;dollar_share;HHI,1,2026-11-25,attribution/analysis/reduction-market/e16-concentration.csv,5d61832033b5f729faba7eff6b1d224744b33558b6f60f1ca97b28b468ba808c,529
=== tail ===
Z2P-CLOSE,PROBE,ATTR-Z2-PROBE-POLICY-TIMELINE,,close block inside receipt (metering + budget),markdown,1,2026-11-27,attribution/captures/z2-policy-probe/z2-probe-receipt.md,045d3753de6ba77cf1db07e7fad89dabd84c3601aa9649c9c3b44663bb34267a,1
Z3-CENSUS,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,"diff census (meta.counts both routes, disk diff, FA-NULL, budget, co-sponsorship)",1,2026-11-27,attribution/captures/z3-elms-timeline-v1/z3-diff-census.md,82e88ec25d6429262c97434407bbb3a0706fa1383e0bbce05e4da2094a1fb321,1
Z3-INDEX,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,"matters index (10,898 route occurrences; MATTER-KEY dedup; timeline anchor)",1,2026-11-27,attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv,463fec4830ac21e03d376647b8416e57f54f57484b6bc9a0e8c2fc3c577b94be,10898
Z3-RECON,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,bidirectional reconciliation (23 checks),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/z3-reconciliation.csv,1a890604300c6e90fc8eb8b65cb6c2b7857f8301cf2991272d839ecc21d1e21d,23
Z3-CHUNKLOG,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,fetch log (27 rows; single host; 0 retries/FAIL-OPEN),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/chunk-log.csv,3fc4e8e46daded249e8e35d93810db039649c92feda79224746082d66cd3bf1e,27
Z3-CLOSE,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,"seat close (route, censuses, budget, metering, marker DONE-Z3)",1,2026-11-27,attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md,bad4bd4f155c840835e6f0c4c60f562fcc9ce1e2bab9a391b9907af4d1c917d8,1
Z3-BUILD,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,python source (census/index/reconciliation builder),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/build_z3.py,06f06dc3673bc8d97cd6ec28149d162f6f4ab7204f6ed6dbe44d723df89ab078,1
Z3-FETCH,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,python source (single-host ELMS page fetcher),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/fetch_z3.py,efa60653adf3524e813c3f79ee176af5769f45f0e02d0bd5aadc923bce799ec5,1
=== pandas ===
pandas 2.3.3
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== ledger.md size ===" && wc -l ledger.md && echo "=== ledger tail 30 ===" && tail -n 30 ledger.md
=== ledger.md size ===
448 ledger.md
=== ledger tail 30 ===
- Seat N1 — CHARGE-ATTR-N1-NARRATIVE-SKELETON-v1; charge sha256 803a528eccdccfc9f2473f90414a221e85eb13ad12011f2c30ca5f4ab7b4db0f (sha16 pin 803a528eccdccfc9 verified FIRST ACTION). All pinned frozen inputs re-measured at close: 0 drift; chunk-log 69857ced…99a49 equal at gate and close; parent artifacts byte-unchanged. ZERO network fetches — no web_fetch/web_search/curl/HTTP tool event.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 050fec18-7e80-45be-80fd-47e39510b1d7 persisted; `usage.costUsd` 16 records, sum $0.010942360 measured at close-authoring time. Metering cap 40: `T1 turns=16/40 proj=22`; write-first skeleton, batched checks, index-first reads.
- DELIVERABLE: `attribution/memos/MEMO-N1-lakeview-narrative-skeleton.md` (87 lines; sha 03938966abee68c5dd6aa68936310ee69f2bfddebe15894bf1e4bf74400ceaca); one N1-SKELETON row appended to wave-manifest.csv.
- FINDINGS (facts only): four-phase testable spine — 1990s entry (12/56 commercial/residential 1990–99 deed cells, evidence-thin under G4a/b), 2000s turnover (21/40 deed cells; 192 pairs / 87 parcels, DIFFUSE both sides, 36 COMPLETE / 137 CHAIN-GAP-DECLARED / 19 TRUNCATION-SUSPECT, 2 shared-doc pairs; appreciation OPEN), 2006–08 and 2012–15 bands (130/509 and 148/509, corridor cells 10/66/53/1 and 12/64/72/0), redevelopment/renewal (97 lags, 51 LE0 / 43 NO-INTERSECTION / 3 GT7; 56/58 TRANSITION wrecking-first; 197 observed-band onsets). Eight OPENs, each with a named capture; G4a–d quoted verbatim; all corridor figures are N2 cells [SS], anything else PENDING-N2 or OPEN.
- ACCEPTANCE: every numeric claim maps to artifact+row key and was reproduced at disk; determinism byte-identical re-write (sha 302e7d30f8ef70fe4641722771f13e65a4d16ec9ae206058411fe65017f9fe69 before/after, 0 drift); R-B3 no identity/intent/beneficial-owner language. Memo: attribution/memos/MEMO-N1-lakeview-narrative-skeleton.md — DONE-N1.

## Attribution wave — N3 corridor-baseline deed capture (2026-11-27)
- Seat N3 — CHARGE-ATTR-N3-CORRIDOR-BASELINE-CAPTURE-v1; charge sha256 1450dfb58a4e55d2190364293ef840101e4bb9d395508ab3f82ac419bdc6531c (sha16 pin 1450dfb58a4e55d2 verified FIRST ACTION). All frozen inputs and parents sha-verified before first fetch and re-measured at close: 0 drift; parent T13D chunk-log 69857ced…99a49 unchanged; N2 axis bd462753…88a79 unchanged. Sample n3-sample-parcels.csv written first, sha 227ffc18…46db78, byte-identical after all fetches.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 7869650f-cc71-4719-b043-ad47ad694639 persisted; `usage.costUsd` 40 records, sum $0.022935069 measured at close-authoring time. Metering cap 150: `T1 turns=40/150`.
- DELIVERABLE: `attribution/captures/crs-deeds-corridor-baseline-v1/` — n3-sample-parcels.csv (128; sha 227ffc18…46db78), chunk-log.csv (1,060 data rows; sha 60ef4b96…dcedcf2), fetch-outcomes.csv (128; sha d7606384…2e4be3), deeds-parcels-corridor-baseline.csv (324 rows, verbatim wave1 schema, basis CORRIDOR-BASELINE; sha 95af1e53…021bb), documents-catalog.csv (323; sha 9acc45d6…f99468), build/verification scripts and close. Nine N3-* rows appended to wave-manifest.csv.
- FINDINGS (facts only): 128 sampled pins (16 streets × 8; 38 wave1 pins excluded by pre-registered rule); outcomes DEEDS-CAPTURED 86 / ZERO-DOCS 37 / FAIL-OPEN 5; 3,522 result-page document totals, 3,270 parsed rows, 2,827 EXCLUDED-CLASS rows counted, 119 duplicate result rows deduplicated; 245 DEED-CLASS + 79 NEAR rows, 323 distinct detail docs, 0 NO-TEXT-LAYER, 76 LATEST-DEED flags. Recorded-date buckets PRE-1985 1 / 1985–89 39 / 1990–99 87 / 2000–09 75 / 2010–19 68 / 2020–26 54 over 324 rows. [SS] situs-snapshot caveat carried on every deed row.
- FAILURES: 5 FAIL-OPEN parcels (1429216030, 1428106013, 1420410008, 1421306025, 1428104013), all capped result pages whose SortResultByPin page-2 fetch returned HTTP 200 with page-shape drift on all 3 attempts; 15 FAILED chunk rows, all kind=page. Header prepended to chunk-log after first fetch (no fetch row altered) and fetch-side `near` evidence counter bug declared; NEAR recomputed from frozen HTML. Single host crs.cookcountyclerkil.gov across all fetch URLs; 0 foreign hosts.
- ACCEPTANCE: 128/128 outcome rows, 324/324 unique (pin10,doc_number) rows traced to CAPTURED detail fetches with 0 orphans, 0 name-trace failures, 0 duplicate keys; chunk-log sha 60ef4b96…dcedcf2 measured at close. No analysis over captured deeds in this leg; R-B3 facts only. Close: attribution/captures/crs-deeds-corridor-baseline-v1/close-N3-baseline.md — DONE-N3.

## Attribution wave — Z2 policy-timeline probe (2026-11-27)
- Seat Z2-PROBE — CHARGE-ATTR-Z2-PROBE-POLICY-TIMELINE-v1; charge sha256 3c905359a93e53690aaad0c6f1c122295efbc4ec222f34b832661059e4b555f9 (sha16 pin 3c905359a93e5369 verified FIRST ACTION). Pins surface (E7-FILED/E7-SPONSORED/E7-ZONING/e7-persons/e6-attachment-links/e6e7-manifest/.e6e7-census) sha-verified before first fetch and re-measured at close: 0 drift; 318 e6-details intact.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 60e6d908-093f-456f-8eda-9ac3727918a7 persisted (print-mode single invocation — 1 traceId; transcript+usage flush at completion). `usage.costUsd` 0 records flushed at close-authoring time (buffering fact recorded; measurement command pinned in receipt; no estimate fabricated).
- DELIVERABLE: `attribution/captures/z2-policy-probe/` — z2-probe-receipt.md (sha 045d3753…267a), chunk-log.csv (34 fetch rows, sha 99eba4e0…540d3), samples-manifest.csv (33 saved samples sha-recorded, sha b3605658…1bc24), samples/ (33 files, all ≤5MB). Four Z2P-* rows appended to wave-manifest.csv.
- VERDICT: FEASIBLE-WINDOWED (CONDITIONAL-GO) — sponsor-scoped ELMS route (sponsors/any + introductionDate window, committee as post-filter NOT recall filter) covers 2010-12-08→2026 with 19 SPONSOR-ATTRIBUTED zoning-committee-scoped events (Lawson 11 incl. 7 co-sponsored / Tunney 8 / Hansen EMPTY unresolvable); 1990-2009 leg = named Council-journal archive route (chicityclerk.com paginated index 1981-present → S3 PDFs; year-filter broken as-probed; early-90s PDFs >5MB — 15,463,960 bytes measured; text-layer untested at probe cap, OCR risk declared).
- KEY PROBE FACTS: ordinance text era-split — 2010 born-digital text / 2017 OCR-grade / 2025-2026 image-only (0 fonts, all three modern samples incl. both ward-44 zoning ordinances) → OCR is a material capture cost; controllingBody mutates to City Council on 90-Final (committee-only filters drop enacted items); ELMS rejects startswith/contains in sponsors lambda (HTTP 400); pagination skip/top probed live (tail 3 of 8); TIMELINE ANCHOR = finalActionDate (None while pending → actions[] fallback), introductionDate never the silent anchor; detail schema has NO applicant/attorney fields (name law applies to title prose only, RECURRING-NAME + R-B3).
- BUDGET: 34/40 fetch rows (1 ABORTED >5MB pre-persist, 0 retries); Q2b sub-budget breach DECLARED (13 vs ≤12); 6 hosts, all ledger-listed before first fetch; 0 rate-limit events; bare-GET posture on all hosts.
- ACCEPTANCE: every Q1-Q5 answer cites chunk-log rows or disk artifact+sha; verdict assigned with measured condition; route executable with per-step row citations; coverage reconciled (2010-2026 ELMS + 1990-2009 journal alternative, no silent omission). Close: attribution/captures/z2-policy-probe/z2-probe-receipt.md — DONE-Z2P.
## Attribution wave — Z3 ELMS timeline capture leg (2026-11-27)
- Seat Z3 — CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1; charge sha256 602217668318be0eb37132f27c2e230bad61c620bfc53a429348a4efcd46acb8 (sha16 pin 602217668318be0e verified FIRST ACTION). All frozen inputs sha-verified before first fetch and re-measured at close: 0 drift; e6-details 318 files with per_file map 318/318 re-hash MATCH; T13R pin ce477628… verified. Single host api.chicityclerkelms.chicago.gov; 0 foreign hosts; 0 attachment bytes.
- Lane/billing (observed from session metadata; no dispatch note supplied): OpenRouter lane via opencode CLI; model tencent/hy4-flash; flash tier; cap 150. NOT cmd/Command Code, NOT Nous, NOT Xiaomi — boilerplate not transcribed. Metering surface checked (Hermes usage ledger 4,101 records all nous/GLM; opencode state has no cost field): no usage.costUsd record for this lane/session → UNMEASURED-NO-METER declared, no estimate fabricated (TOKEN-COST-PINS pin 6). T1 turns ≈ 40/150 proj ≈ 46.
- DELIVERABLE: attribution/captures/z3-elms-timeline-v1/ — z3-diff-census.md (49 lines; sha 82e88ec2…fb321), z3-matters-index.csv (10,898 rows; sha 463fec48…b94be), z3-reconciliation.csv (23 rows; sha 1a890604…e21d), chunk-log.csv (27 rows; sha 3fc4e8e4…bf1e), 23 saved list-page samples, z3-details/ EMPTY (trigger 0, declared), build/fetch scripts, close sha bad4bd4f155c840835e6f0c4c60f562fcc9ce1e2bab9a391b9907af4d1c917d8. Seven Z3-* rows appended to wave-manifest.csv.
- FINDINGS (facts only): meta.count Lawson sponsor 367 / Tunney sponsor 5467 / Lawson filing 130 / Tunney filing 4934 (name-string pin 'Tunney, Thomas' confirmed; trailing-space displayName not used). Disk overlap 0/318 on all four → 100% net-new. FA-null 97/367, 92/5467, 28/130, 26/4934; 11 Lawson FA-null rows at 90-Final; file-sponsor sets are full subsets of sponsor-membership. Co-sponsorship 0 (structural, disjoint tenures). filingSponsorId: 130/227/10 (Lawson sponsor), 4934/532/1 (Tunney sponsor); 137-vs-130 name/id divergence = 7 Lawson-named zero-GUID + 3 Johnson-named zero-GUID carried verbatim. ZONING classification structured 19 / title-only 35 / unclassified 10844. MATTER-KEY 5,827 distinct; 7 re-filing groups (survivor later recordNumber, superseded marked REFIL-OF); 0 malformed recordNumbers.
- BUDGET: computed need 266 (23 pages + 243 FA-null detail triggers) > 60 FIXED — SPLIT/breach DECLARED and carried, never hidden, never silently narrowed. Detail leg narrowed to 0 lawful fetches (index needs no actions[]/sponsors[]; FA-null rows carry EMPTY:FA-NULL-LIST-SIDE); list leg carried in full. Actual 27/60 (23 list pages + 4 close-time drift checks), 0 retries, 0 FAIL-OPEN. Close-time meta.count drift 0 on all four routes.
- ACCEPTANCE: determinism byte-identical (census/index/recon re-run 0 sha drift); bidirectional per-route index counts == meta.counts; every index row sourced to CL-xxx; every chunk-log filter names a pinned sponsor; zero-GUID verbatim; timeline anchor verbatim (650 rows where finalActionDate==introductionDate as published, not a default). Close: attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md — DONE-Z3.
[0m
Now exploring the data distribution to design the deliverables.
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv, collections
p='attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv'
rows=list(csv.DictReader(open(p,encoding='utf-8')))
print('rows',len(rows))
for col in ['ZONING-RELATED','ZONING-BASIS','TIMELINE-ANCHOR','REFIL-OF','FILTER','FLAGS','sponsor_name','filingOffice','source','status','subStatus']:
    c=collections.Counter(r[col] for r in rows)
    print('\n##',col,'distinct',len(c))
    for k,v in c.most_common(20): print('  ',repr(k),v)
print('\n## fileYear', sorted(collections.Counter(r['fileYear'] for r in rows).items()))
PY
rows 10898

## ZONING-RELATED distinct 2
   'FALSE' 10844
   'TRUE' 54

## ZONING-BASIS distinct 3
   'UNCLASSIFIED' 10844
   'TITLE-LIMB-TITLE-17' 35
   'STRUCTURED-MATTERCATEGORY-TITLE-17' 19

## TIMELINE-ANCHOR distinct 206
   '2023-05-24T10:00:00+00:00' 1738
   '2015-03-18T10:00:00+00:00' 310
   'EMPTY:FA-NULL-LIST-SIDE' 243
   '2011-04-13T10:00:00+00:00' 205
   '2013-10-16T10:00:00+00:00' 178
   '2019-04-10T10:00:00+00:00' 150
   '2019-06-12T10:00:00+00:00' 148
   '2012-05-09T10:00:00+00:00' 137
   '2017-04-19T10:00:00+00:00' 136
   '2020-04-24T10:00:00+00:00' 136
   '2018-03-28T10:00:00+00:00' 135
   '2014-04-02T10:00:00+00:00' 133
   '2015-04-15T10:00:00+00:00' 132
   '2017-03-29T10:00:00+00:00' 127
   '2019-07-24T10:00:00+00:00' 127
   '2016-03-16T10:00:00+00:00' 123
   '2019-03-13T10:00:00+00:00' 119
   '2016-04-13T10:00:00+00:00' 118
   '2011-05-04T10:00:00+00:00' 114
   '2014-07-30T10:00:00+00:00' 113

## REFIL-OF distinct 8
   '' 10889
   'O2023-0002569' 2
   'O2023-0004776' 2
   'O2023-0004206' 1
   'O2023-0001691' 1
   'O2023-0001692' 1
   'O2023-0001690' 1
   'SO2024-0008918' 1

## FILTER distinct 2
   'SPONSOR-MEMBERSHIP' 5834
   'FILING-SPONSOR' 5064

## FLAGS distinct 2
   '' 10887
   'NULL-FILING-ID' 11

## sponsor_name distinct 2
   'Tunney, Thomas' 10401
   'Lawson, Bennett R.' 497

## filingOffice distinct 54
   '44' 10135
   'Mayor' 142
   '01' 70
   '40' 33
   '43' 33
   '02' 26
   '42' 23
   '47' 22
   '03' 22
   '14' 22
   'Traffic' 20
   '15' 19
   '04' 19
   '49' 15
   '36' 15
   '11' 15
   '50' 13
   '27' 12
   '25' 12
   '32' 11

## source distinct 1
   'ELMS-LIST' 10898

## status distinct 5
   '90-Final' 10776
   '4-In Committee' 94
   '3-Council Introduction' 19
   '5-Council Consideration' 7
   '2-Submitted to Clerk' 2

## subStatus distinct 19
   'Passed' 8173
   'Failed to Pass' 1975
   'Adopted' 495
   'Passed as Substitute' 93
   'Referred' 84
   'Input to Substitute' 24
   'Council Introduction' 19
   'Placed on File' 7
   'Direct Introduction' 4
   'Withdrawn' 4
   'Held in Committee' 3
   'Vetoed' 3
   'Recommended to Pass' 3
   'Re-Referred' 3
   'Deferred and Published' 3
   'Accepted' 2
   'Agreed Calendar' 1
   'Signed' 1
   'Adopted as Substitute' 1

## fileYear [('2010', 94), ('2011', 1264), ('2012', 909), ('2013', 1351), ('2014', 1418), ('2015', 799), ('2016', 1018), ('2017', 687), ('2018', 927), ('2019', 877), ('2020', 532), ('2021', 351), ('2022', 138), ('2023', 102), ('2024', 143), ('2025', 137), ('2026', 151)]
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv, collections
p='attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv'
rows=list(csv.DictReader(open(p,encoding='utf-8')))
print('FILTER x sponsor_name')
c=collections.Counter((r['FILTER'],r['sponsor_name']) for r in rows)
for k,v in sorted(c.items()): print('  ',k,v)

Z=[r for r in rows if r['ZONING-RELATED']=='TRUE']
print('\nZONING TRUE rows:',len(Z),' distinct MATTER-KEY:',len(set(r['MATTER-KEY'] for r in Z)))
for col in ['ZONING-BASIS','FILTER','sponsor_name','fileYear','status','subStatus']:
    print('  Z',col,dict(collections.Counter(r[col] for r in Z)))
print('  Z anchor EMPTY:',sum(1 for r in Z if r['TIMELINE-ANCHOR'].startswith('EMPTY')))
print('  Z REFIL-OF:',[(r['recordNumber'],r['MATTER-KEY'],r['REFIL-OF']) for r in Z if r['REFIL-OF']])

FA=[r for r in rows if r['TIMELINE-ANCHOR'].startswith('EMPTY')]
print('\nFA-NULL rows:',len(FA),' by status:',dict(collections.Counter(r['status'] for r in FA)))
print('FA-NULL 90-Final rows:',sum(1 for r in FA if r['status']=='90-Final'))
print('FA-NULL zoning TRUE:',sum(1 for r in FA if r['ZONING-RELATED']=='TRUE'))
# 1 row status not final but FA populated
NF=[r for r in rows if r['status']!='90-Final' and not r['TIMELINE-ANCHOR'].startswith('EMPTY')]
print('non-90-Final w/ populated FA:',len(NF))
for r in NF: print('   ',r['recordNumber'],r['status'],r['subStatus'],r['fileYear'],r['finalActionDate'],r['ZONING-RELATED'])
R=[r for r in rows if r['recordNumber']=='R2023-773']
print('R2023-773 rows:',len(R))
for r in R: print('   ',r['recordNumber'],r['status'],r['subStatus'],r['TIMELINE-ANCHOR'],r['finalActionDate'],r['introductionDate'],r['ZONING-RELATED'])
PY
FILTER x sponsor_name
   ('FILING-SPONSOR', 'Lawson, Bennett R.') 130
   ('FILING-SPONSOR', 'Tunney, Thomas') 4934
   ('SPONSOR-MEMBERSHIP', 'Lawson, Bennett R.') 367
   ('SPONSOR-MEMBERSHIP', 'Tunney, Thomas') 5467

ZONING TRUE rows: 54  distinct MATTER-KEY: 34
  Z ZONING-BASIS {'TITLE-LIMB-TITLE-17': 35, 'STRUCTURED-MATTERCATEGORY-TITLE-17': 19}
  Z FILTER {'FILING-SPONSOR': 20, 'SPONSOR-MEMBERSHIP': 34}
  Z sponsor_name {'Lawson, Bennett R.': 36, 'Tunney, Thomas': 18}
  Z fileYear {'2024': 4, '2025': 6, '2026': 20, '2023': 6, '2011': 5, '2016': 4, '2021': 4, '2015': 2, '2018': 1, '2012': 1, '2013': 1}
  Z status {'90-Final': 41, '4-In Committee': 9, '2-Submitted to Clerk': 2, '3-Council Introduction': 2}
  Z subStatus {'Passed': 25, 'Referred': 9, 'Accepted': 2, 'Passed as Substitute': 11, 'Council Introduction': 2, 'Failed to Pass': 5}
  Z anchor EMPTY: 16
  Z REFIL-OF: [('O2023-2075', 'O2023-2075', 'SO2024-0008918')]

FA-NULL rows: 243  by status: {'4-In Committee': 94, '90-Final': 122, '2-Submitted to Clerk': 2, '3-Council Introduction': 19, '5-Council Consideration': 6}
FA-NULL 90-Final rows: 122
FA-NULL zoning TRUE: 16
non-90-Final w/ populated FA: 1
    R2023-773 5-Council Consideration Agreed Calendar 2023 2023-05-24T10:00:00+00:00 FALSE
R2023-773 rows: 1
    R2023-773 5-Council Consideration Agreed Calendar 2023-05-24T10:00:00+00:00 2023-05-24T10:00:00+00:00 2023-05-24T10:00:00+00:00 FALSE
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv, collections
p='attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv'
rows=list(csv.DictReader(open(p,encoding='utf-8')))
def final(r): return r['status']=='90-Final'
def fapres(r): return not r['TIMELINE-ANCHOR'].startswith('EMPTY')
def cls(r):
    if fapres(r) and final(r): return 'ENACTED'
    if not fapres(r) and not final(r): return 'PENDING'
    return 'OTHER'
print('class by route occurrences:',dict(collections.Counter(cls(r) for r in rows)))
print('OTHER detail: FA-null+final =',sum(1 for r in rows if not fapres(r) and final(r)),
      ' FA-present+nonfinal =',sum(1 for r in rows if fapres(r) and not final(r)))
print('\nOTHER FA-null+final by FILTER x sponsor:',dict(collections.Counter((r['FILTER'],r['sponsor_name']) for r in rows if not fapres(r) and final(r))))
print('OTHER by ZONING:',dict(collections.Counter(r['ZONING-RELATED'] for r in rows if cls(r)=='OTHER')))
# distinct MATTER-KEY per class (collisions across classes possible)
mk_cls=collections.defaultdict(set)
for r in rows: mk_cls[r['MATTER-KEY']].add(cls(r))
print('\nMATTER-KEY in >1 class:',sum(1 for k,v in mk_cls.items() if len(v)>1))
for k,v in list((k,v) for k,v in mk_cls.items() if len(v)>1)[:10]: print('  ',k,v)
print('distinct MK total:',len(mk_cls))
# distinct MK per class
for c in ['ENACTED','PENDING','OTHER']:
    print('distinct MK in',c,len(set(r['MATTER-KEY'] for r in rows if cls(r)==c)))
# 6-cell census on MATTER-KEY grain (a MK classified by its survivor)
print('\nREFIL-OF rows:')
for r in rows:
    if r['REFIL-OF']: print('  ',r['recordNumber'],r['MATTER-KEY'],'<-',r['REFIL-OF'],r['FILTER'],r['ZONING-RELATED'],cls(r))
# MATTER-KEY groups with >1 distinct recordNumber
g=collections.defaultdict(set)
for r in rows: g[r['MATTER-KEY']].add(r['recordNumber'])
multi={k:v for k,v in g.items() if len(v)>1}
print('\nMATTER-KEY groups with >1 distinct recordNumber:',len(multi))
for k,v in multi.items():
    rr=[r for r in rows if r['MATTER-KEY']==k]
    print('  ',k,'recNums',sorted(v),'rows',len(rr),'refilflags',[r['REFIL-OF'] for r in rr if r['REFIL-OF']])
PY
class by route occurrences: {'ENACTED': 10654, 'PENDING': 121, 'OTHER': 123}
OTHER detail: FA-null+final = 122  FA-present+nonfinal = 1

OTHER FA-null+final by FILTER x sponsor: {('FILING-SPONSOR', 'Lawson, Bennett R.'): 11, ('SPONSOR-MEMBERSHIP', 'Lawson, Bennett R.'): 11, ('FILING-SPONSOR', 'Tunney, Thomas'): 17, ('SPONSOR-MEMBERSHIP', 'Tunney, Thomas'): 83}
OTHER by ZONING: {'FALSE': 120, 'TRUE': 3}

MATTER-KEY in >1 class: 5
   O2023-2074 {'PENDING', 'ENACTED'}
   O2023-2072 {'PENDING', 'ENACTED'}
   O2023-2073 {'PENDING', 'ENACTED'}
   O2023-2071 {'PENDING', 'ENACTED'}
   O2023-2075 {'PENDING', 'ENACTED'}
distinct MK total: 5827
distinct MK in ENACTED 5644
distinct MK in PENDING 93
distinct MK in OTHER 95

REFIL-OF rows:
   O2023-2071 O2023-2071 <- O2023-0004206 SPONSOR-MEMBERSHIP FALSE PENDING
   O2023-2072 O2023-2072 <- O2023-0001691 SPONSOR-MEMBERSHIP FALSE PENDING
   O2023-2073 O2023-2073 <- O2023-0001692 SPONSOR-MEMBERSHIP FALSE PENDING
   O2023-2074 O2023-2074 <- O2023-0001690 SPONSOR-MEMBERSHIP FALSE PENDING
   O2023-2075 O2023-2075 <- SO2024-0008918 SPONSOR-MEMBERSHIP TRUE PENDING
   O2021-1003 O2021-1003 <- O2023-0002569 FILING-SPONSOR FALSE PENDING
   O2022-2138 O2022-2138 <- O2023-0004776 FILING-SPONSOR FALSE PENDING
   O2021-1003 O2021-1003 <- O2023-0002569 SPONSOR-MEMBERSHIP FALSE PENDING
   O2022-2138 O2022-2138 <- O2023-0004776 SPONSOR-MEMBERSHIP FALSE PENDING

MATTER-KEY groups with >1 distinct recordNumber: 7
   O2023-2074 recNums ['O2023-0001690', 'O2023-2074'] rows 3 refilflags ['O2023-0001690']
   O2023-2072 recNums ['O2023-0001691', 'O2023-2072'] rows 3 refilflags ['O2023-0001691']
   O2023-2073 recNums ['O2023-0001692', 'O2023-2073'] rows 3 refilflags ['O2023-0001692']
   O2023-2071 recNums ['O2023-0004206', 'O2023-2071'] rows 3 refilflags ['O2023-0004206']
   O2023-2075 recNums ['O2023-2075', 'SO2024-0008918'] rows 3 refilflags ['SO2024-0008918']
   O2021-1003 recNums ['O2021-1003', 'O2023-0002569'] rows 4 refilflags ['O2023-0002569', 'O2023-0002569']
   O2022-2138 recNums ['O2022-2138', 'O2023-0004776'] rows 4 refilflags ['O2023-0004776', 'O2023-0004776']
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv
p='attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv'
rows=list(csv.DictReader(open(p,encoding='utf-8')))
keys=['O2023-2074','O2023-2072','O2023-2073','O2023-2071','O2023-2075','O2021-1003','O2022-2138']
for k in keys:
    print('=== MK',k)
    for r in rows:
        if r['MATTER-KEY']==k:
            print('   rec',r['recordNumber'],'leg',r['legacyRecordNumber'],'FILTER',r['FILTER'],'REFIL-OF',repr(r['REFIL-OF']),'status',r['status'],'anchor',r['TIMELINE-ANCHOR'][:24],'ZON',r['ZONING-RELATED'],'intro',r['introductionDate'][:10])
PY
=== MK O2023-2074
   rec O2023-0001690 leg O2023-2074 FILTER FILING-SPONSOR REFIL-OF '' status 90-Final anchor 2023-06-21T15:00:00+00:0 ZON FALSE intro 2023-06-21
   rec O2023-0001690 leg O2023-2074 FILTER SPONSOR-MEMBERSHIP REFIL-OF '' status 90-Final anchor 2023-06-21T15:00:00+00:0 ZON FALSE intro 2023-06-21
   rec O2023-2074 leg  FILTER SPONSOR-MEMBERSHIP REFIL-OF 'O2023-0001690' status 5-Council Consideration anchor EMPTY:FA-NULL-LIST-SIDE ZON FALSE intro 2023-05-24
=== MK O2023-2072
   rec O2023-0001691 leg O2023-2072 FILTER FILING-SPONSOR REFIL-OF '' status 90-Final anchor 2023-06-21T15:00:00+00:0 ZON FALSE intro 2023-06-21
   rec O2023-0001691 leg O2023-2072 FILTER SPONSOR-MEMBERSHIP REFIL-OF '' status 90-Final anchor 2023-06-21T15:00:00+00:0 ZON FALSE intro 2023-06-21
   rec O2023-2072 leg  FILTER SPONSOR-MEMBERSHIP REFIL-OF 'O2023-0001691' status 5-Council Consideration anchor EMPTY:FA-NULL-LIST-SIDE ZON FALSE intro 2023-05-24
=== MK O2023-2073
   rec O2023-0001692 leg O2023-2073 FILTER FILING-SPONSOR REFIL-OF '' status 90-Final anchor 2023-06-21T15:00:00+00:0 ZON FALSE intro 2023-06-21
   rec O2023-0001692 leg O2023-2073 FILTER SPONSOR-MEMBERSHIP REFIL-OF '' status 90-Final anchor 2023-06-21T15:00:00+00:0 ZON FALSE intro 2023-06-21
   rec O2023-2073 leg  FILTER SPONSOR-MEMBERSHIP REFIL-OF 'O2023-0001692' status 5-Council Consideration anchor EMPTY:FA-NULL-LIST-SIDE ZON FALSE intro 2023-05-24
=== MK O2023-2071
   rec O2023-0004206 leg O2023-2071 FILTER FILING-SPONSOR REFIL-OF '' status 90-Final anchor 2023-09-14T15:00:00+00:0 ZON FALSE intro 2023-09-14
   rec O2023-0004206 leg O2023-2071 FILTER SPONSOR-MEMBERSHIP REFIL-OF '' status 90-Final anchor 2023-09-14T15:00:00+00:0 ZON FALSE intro 2023-09-14
   rec O2023-2071 leg  FILTER SPONSOR-MEMBERSHIP REFIL-OF 'O2023-0004206' status 3-Council Introduction anchor EMPTY:FA-NULL-LIST-SIDE ZON FALSE intro 2023-05-24
=== MK O2023-2075
   rec SO2024-0008918 leg O2023-2075 FILTER FILING-SPONSOR REFIL-OF '' status 90-Final anchor 2025-09-25T15:00:00+00:0 ZON FALSE intro 2023-05-24
   rec O2023-2075 leg  FILTER SPONSOR-MEMBERSHIP REFIL-OF 'SO2024-0008918' status 3-Council Introduction anchor EMPTY:FA-NULL-LIST-SIDE ZON TRUE intro 2023-05-24
   rec SO2024-0008918 leg O2023-2075 FILTER SPONSOR-MEMBERSHIP REFIL-OF '' status 90-Final anchor 2025-09-25T15:00:00+00:0 ZON FALSE intro 2023-05-24
=== MK O2021-1003
   rec O2021-1003 leg  FILTER FILING-SPONSOR REFIL-OF 'O2023-0002569' status 3-Council Introduction anchor EMPTY:FA-NULL-LIST-SIDE ZON FALSE intro 2021-03-24
   rec O2023-0002569 leg O2021-1003 FILTER FILING-SPONSOR REFIL-OF '' status 4-In Committee anchor EMPTY:FA-NULL-LIST-SIDE ZON FALSE intro 2021-03-24
   rec O2021-1003 leg  FILTER SPONSOR-MEMBERSHIP REFIL-OF 'O2023-0002569' status 3-Council Introduction anchor EMPTY:FA-NULL-LIST-SIDE ZON FALSE intro 2021-03-24
   rec O2023-0002569 leg O2021-1003 FILTER SPONSOR-MEMBERSHIP REFIL-OF '' status 4-In Committee anchor EMPTY:FA-NULL-LIST-SIDE ZON FALSE intro 2021-03-24
=== MK O2022-2138
   rec O2022-2138 leg  FILTER FILING-SPONSOR REFIL-OF 'O2023-0004776' status 3-Council Introduction anchor EMPTY:FA-NULL-LIST-SIDE ZON FALSE intro 2022-07-20
   rec O2023-0004776 leg O2022-2138 FILTER FILING-SPONSOR REFIL-OF '' status 4-In Committee anchor EMPTY:FA-NULL-LIST-SIDE ZON FALSE intro 2022-07-20
   rec O2022-2138 leg  FILTER SPONSOR-MEMBERSHIP REFIL-OF 'O2023-0004776' status 3-Council Introduction anchor EMPTY:FA-NULL-LIST-SIDE ZON FALSE intro 2022-07-20
   rec O2023-0004776 leg O2022-2138 FILTER SPONSOR-MEMBERSHIP REFIL-OF '' status 4-In Committee anchor EMPTY:FA-NULL-LIST-SIDE ZON FALSE intro 2022-07-20
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv, collections
p='attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv'
rows=list(csv.DictReader(open(p,encoding='utf-8')))
# survivor map: MK -> recordNumber named by REFIL-OF (superseded rows marked); else its own recordNumber
mk_rows=collections.defaultdict(list)
for r in rows: mk_rows[r['MATTER-KEY']].append(r)
survivor={}; superseded=[]
for mk,rr in mk_rows.items():
    named=set(r['REFIL-OF'] for r in rr if r['REFIL-OF'])
    if named:
        assert len(named)==1,(mk,named)
        survivor[mk]=named.pop()
        superseded += [r for r in rr if r['REFIL-OF']]
    else:
        recs=set(r['recordNumber'] for r in rr)
        assert len(recs)==1,(mk,recs)
        survivor[mk]=recs.pop()
print('distinct MK',len(mk_rows),'survivors',len(survivor),'superseded rows',len(superseded))
# consistency of survivor rows
inconsistent=[]
for mk,rr in mk_rows.items():
    sv=[r for r in rr if r['recordNumber']==survivor[mk]]
    sig=set((r['TIMELINE-ANCHOR'],r['status'],r['ZONING-RELATED'],r['fileYear']) for r in sv)
    if len(sig)>1: inconsistent.append((mk,sig))
print('survivor-row inconsistent groups:',len(inconsistent))
for x in inconsistent[:10]: print('  ',x)
def fapres(r): return not r['TIMELINE-ANCHOR'].startswith('EMPTY')
def final(r): return r['status']=='90-Final'
def cls(r):
    if fapres(r) and final(r): return 'ENACTED'
    if not fapres(r) and not final(r): return 'PENDING'
    return 'OTHER'
def tenure(r): return 'TUNNEY-2003-2023' if r['sponsor_name']=='Tunney, Thomas' else 'LAWSON-2023-2026'
def year(r):
    return r['TIMELINE-ANCHOR'][:4] if fapres(r) else r['fileYear']
# assignment per MK from sponsor representative
c6=collections.Counter(); cell_mk=collections.defaultdict(list)
for mk,rr in mk_rows.items():
    sv=[r for r in rr if r['recordNumber']==survivor[mk]]
    rep=next((r for r in sv if r['FILTER']=='SPONSOR-MEMBERSHIP'),sv[0])
    key=(rep['ZONING-RELATED'],cls(rep))
    c6[key]+=1; cell_mk[key].append(mk)
print('\n6-cell census (MK grain):')
for z in ['TRUE','FALSE']:
    for s in ['ENACTED','PENDING','OTHER']:
        print('  ',z,s,c6[(z,s)])
print('sum',sum(c6.values()))
# zoning ENACTED series by year/tenure (FA year)
print('\nZONING TRUE ENACTED by year x tenure (MK grain, FA year):')
zc=collections.Counter()
for mk,rr in mk_rows.items():
    sv=[r for r in rr if r['recordNumber']==survivor[mk]]
    rep=next((r for r in sv if r['FILTER']=='SPONSOR-MEMBERSHIP'),sv[0])
    if rep['ZONING-RELATED']=='TRUE' and cls(rep)=='ENACTED':
        zc[(year(rep),tenure(rep))]+=1
for k in sorted(zc): print('  ',k,zc[k])
print('total zoning enacted MK',sum(zc.values()))
PY
distinct MK 5827 survivors 5827 superseded rows 9
survivor-row inconsistent groups: 0

6-cell census (MK grain):
   TRUE ENACTED 23
   TRUE PENDING 8
   TRUE OTHER 2
   FALSE ENACTED 5621
   FALSE PENDING 80
   FALSE OTHER 93
sum 5827

ZONING TRUE ENACTED by year x tenure (MK grain, FA year):
   ('2011', 'TUNNEY-2003-2023') 2
   ('2012', 'TUNNEY-2003-2023') 2
   ('2013', 'TUNNEY-2003-2023') 1
   ('2016', 'TUNNEY-2003-2023') 2
   ('2021', 'TUNNEY-2003-2023') 1
   ('2023', 'LAWSON-2023-2026') 2
   ('2023', 'TUNNEY-2003-2023') 1
   ('2024', 'LAWSON-2023-2026') 2
   ('2025', 'LAWSON-2023-2026') 3
   ('2026', 'LAWSON-2023-2026') 7
total zoning enacted MK 23
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv, collections
p='attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv'
rows=list(csv.DictReader(open(p,encoding='utf-8')))
Z=[r for r in rows if r['ZONING-RELATED']=='TRUE']
for basis in ['STRUCTURED-MATTERCATEGORY-TITLE-17','TITLE-LIMB-TITLE-17']:
    zz=[r for r in Z if r['ZONING-BASIS']==basis]
    print(basis,'route-occ',len(zz),'distinct MK',len(set(r['MATTER-KEY'] for r in zz)),
          'by FILTER',dict(collections.Counter(r['FILTER'] for r in zz)),
          'by tenure',dict(collections.Counter(r['sponsor_name'] for r in zz)))
print('ZONING TRUE route occ',len(Z),'distinct MK',len(set(r['MATTER-KEY'] for r in Z)))
# drift 11+1 at route and MK grain
def fapres(r): return not r['TIMELINE-ANCHOR'].startswith('EMPTY')
fan_final=[r for r in rows if not fapres(r) and r['status']=='90-Final']
print('\nFA-null 90-Final: route',len(fan_final),'distinct MK',len(set(r['MATTER-KEY'] for r in fan_final)))
print('  by FILTER x sponsor',dict(collections.Counter((r['FILTER'],r['sponsor_name']) for r in fan_final)))
print('  ZONING TRUE among them',sum(1 for r in fan_final if r['ZONING-RELATED']=='TRUE'))
fa_pres_nonfinal=[r for r in rows if fapres(r) and r['status']!='90-Final']
print('FA-present non-final: route',len(fa_pres_nonfinal),[(r['recordNumber'],r['MATTER-KEY'],r['status'],r['FILTER'],r['ZONING-RELATED']) for r in fa_pres_nonfinal])
# fileYear vs FA-year shift for zoning TRUE ENACTED survivor
mk_rows=collections.defaultdict(list)
for r in rows: mk_rows[r['MATTER-KEY']].append(r)
surv={}
for mk,rr in mk_rows.items():
    names=set(r['REFIL-OF'] for r in rr if r['REFIL-OF'])
    surv[mk]=names.pop() if names else rr[0]['recordNumber']
def cls(r):
    fa=fapres(r); fin=r['status']=='90-Final'
    return 'ENACTED' if fa and fin else ('PENDING' if not fa and not fin else 'OTHER')
shift=collections.Counter()
for mk,rr in mk_rows.items():
    sv=[r for r in rr if r['recordNumber']==surv[mk]]
    rep=next((r for r in sv if r['FILTER']=='SPONSOR-MEMBERSHIP'),sv[0])
    if rep['ZONING-RELATED']=='TRUE' and cls(rep)=='ENACTED':
        fy=rep['fileYear']; ay=rep['TIMELINE-ANCHOR'][:4]
        shift[(fy,ay)]+=1
print('\nZoning ENACTED (survivor) fileYear->FAyear:',dict(shift))
# FA-null zoning (PENDING/OTHER) by year=fileYear
zc2=collections.Counter()
for mk,rr in mk_rows.items():
    sv=[r for r in rr if r['recordNumber']==surv[mk]]
    rep=next((r for r in sv if r['FILTER']=='SPONSOR-MEMBERSHIP'),sv[0])
    if rep['ZONING-RELATED']=='TRUE' and cls(rep)!='ENACTED':
        zc2[(rep['fileYear'],cls(rep),'TUNNEY' if rep['sponsor_name']=='Tunney, Thomas' else 'LAWSON')]+=1
print('Zoning non-enacted by (fileYear,class,tenure):',dict(sorted(zc2.items())))
PY
STRUCTURED-MATTERCATEGORY-TITLE-17 route-occ 19 distinct MK 12 by FILTER {'SPONSOR-MEMBERSHIP': 12, 'FILING-SPONSOR': 7} by tenure {'Lawson, Bennett R.': 2, 'Tunney, Thomas': 17}
TITLE-LIMB-TITLE-17 route-occ 35 distinct MK 22 by FILTER {'FILING-SPONSOR': 13, 'SPONSOR-MEMBERSHIP': 22} by tenure {'Lawson, Bennett R.': 34, 'Tunney, Thomas': 1}
ZONING TRUE route occ 54 distinct MK 34

FA-null 90-Final: route 122 distinct MK 94
  by FILTER x sponsor {('FILING-SPONSOR', 'Lawson, Bennett R.'): 11, ('SPONSOR-MEMBERSHIP', 'Lawson, Bennett R.'): 11, ('FILING-SPONSOR', 'Tunney, Thomas'): 17, ('SPONSOR-MEMBERSHIP', 'Tunney, Thomas'): 83}
  ZONING TRUE among them 3
FA-present non-final: route 1 [('R2023-773', 'R2023-773', '5-Council Consideration', 'SPONSOR-MEMBERSHIP', 'FALSE')]

Zoning ENACTED (survivor) fileYear->FAyear: {('2024', '2024'): 1, ('2026', '2026'): 6, ('2024', '2025'): 1, ('2025', '2025'): 2, ('2023', '2023'): 2, ('2023', '2024'): 1, ('2025', '2026'): 1, ('2011', '2011'): 2, ('2016', '2016'): 1, ('2021', '2021'): 1, ('2021', '2023'): 1, ('2015', '2016'): 1, ('2011', '2012'): 1, ('2012', '2012'): 1, ('2013', '2013'): 1}
Zoning non-enacted by (fileYear,class,tenure): {('2016', 'OTHER', 'TUNNEY'): 1, ('2018', 'OTHER', 'TUNNEY'): 1, ('2023', 'PENDING', 'LAWSON'): 2, ('2025', 'PENDING', 'LAWSON'): 1, ('2026', 'PENDING', 'LAWSON'): 5}
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv
p='attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv'
rows=list(csv.DictReader(open(p,encoding='utf-8')))
for r in rows:
    if r['MATTER-KEY']=='O2023-2075':
        print(r['recordNumber'],r['FILTER'],'ZON',r['ZONING-RELATED'],'BASIS',r['ZONING-BASIS'],'REFIL-OF',repr(r['REFIL-OF']),'status',r['status'])
PY
SO2024-0008918 FILING-SPONSOR ZON FALSE BASIS UNCLASSIFIED REFIL-OF '' status 90-Final
O2023-2075 SPONSOR-MEMBERSHIP ZON TRUE BASIS STRUCTURED-MATTERCATEGORY-TITLE-17 REFIL-OF 'SO2024-0008918' status 3-Council Introduction
SO2024-0008918 SPONSOR-MEMBERSHIP ZON FALSE BASIS UNCLASSIFIED REFIL-OF '' status 90-Final
[0m
Data model is clear. Now writing the write-first skeletons before building.
[0m$ [0mcd /home/greenknight/ward44-model && mkdir -p attribution/analysis/z4-policy-timeline && echo "created stage dir" && ls -ld attribution/analysis/z4-policy-timeline
created stage dir
drwxrwxr-x 2 greenknight greenknight 4096 Nov 27 17:33 attribution/analysis/z4-policy-timeline
[0m
[0m← [0mWrite attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md
Wrote file successfully.
[0m
[0m← [0mWrite attribution/analysis/z4-policy-timeline/z4-policy-readout.md
Wrote file successfully.
[0m
[0m← [0mWrite attribution/analysis/z4-policy-timeline/build_z4.py
Wrote file successfully.
[0m
Now writing the deterministic builder (source, then derived CSVs).
[0m$ [0mcd /home/greenknight/ward44-model && python3 attribution/analysis/z4-policy-timeline/build_z4.py && echo "=== sha of derived CSVs (run 1) ===" && sha256sum attribution/analysis/z4-policy-timeline/z4-*.csv
Traceback (most recent call last):
  File "/home/greenknight/ward44-model/attribution/analysis/z4-policy-timeline/build_z4.py", line 140, in <module>
    main()
    ~~~~^^
  File "/home/greenknight/ward44-model/attribution/analysis/z4-policy-timeline/build_z4.py", line 70, in main
    with open(INDEX, encoding="utf-8", newline="") as f:
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/home/greenknight/ward44-model/attribution/attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv'
[0m
[0m← [0mEdit attribution/analysis/z4-policy-timeline/build_z4.py
Index: /home/greenknight/ward44-model/attribution/analysis/z4-policy-timeline/build_z4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/analysis/z4-policy-timeline/build_z4.py
+++ /home/greenknight/ward44-model/attribution/analysis/z4-policy-timeline/build_z4.py
@@ -8,11 +8,11 @@
 import csv
 import collections
 import os
 
-ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
-INDEX = os.path.join(ROOT, "attribution", "captures", "z3-elms-timeline-v1", "z3-matters-index.csv")
 STAGE = os.path.dirname(os.path.abspath(__file__))
+ATTRIB = os.path.dirname(os.path.dirname(STAGE))
+INDEX = os.path.join(ATTRIB, "captures", "z3-elms-timeline-v1", "z3-matters-index.csv")
 
 ASSIGN_COLS = [
     "MATTER-KEY", "survivor_recordNumber", "tenure", "zoning_related", "zoning_basis",
     "zoning_true_any_row", "timeline_status", "year", "year_basis",

[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 attribution/analysis/z4-policy-timeline/build_z4.py && echo "=== sha of derived CSVs (run 1) ===" && sha256sum attribution/analysis/z4-policy-timeline/z4-*.csv
index rows 10898 distinct MATTER-KEY 5827
assignment flags: sponsor 5827 filing 5062 refil_of rows 9
series rows 56 census cells 6
  CENSUS ['TRUE', 'ENACTED', 23, 23, 15, 0]
  CENSUS ['TRUE', 'PENDING', 8, 8, 4, 0]
  CENSUS ['TRUE', 'OTHER', 2, 2, 1, 0]
  CENSUS ['FALSE', 'ENACTED', 5621, 5621, 4995, 5]
  CENSUS ['FALSE', 'PENDING', 80, 80, 20, 4]
  CENSUS ['FALSE', 'OTHER', 93, 93, 27, 0]
=== sha of derived CSVs (run 1) ===
caa198d951865b30f703271f920ba2f2bb9ce293aafe90c2e0860a669e08bad2  attribution/analysis/z4-policy-timeline/z4-classification-census.csv
dc39481b3fbce68dd8d32d92768a7007f9cf8bc7659731b9b4f0d9348f3b1bda  attribution/analysis/z4-policy-timeline/z4-matter-key-assignment.csv
d901db094305c34e358e7c97e4de2e4f650c8431bc65995dbe020f97d16777b7  attribution/analysis/z4-policy-timeline/z4-zoning-series.csv
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== before ===" && sha256sum attribution/analysis/z4-policy-timeline/z4-*.csv > /tmp/z4_before.sha && cat /tmp/z4_before.sha && python3 attribution/analysis/z4-policy-timeline/build_z4.py >/dev/null && echo "=== after ===" && sha256sum attribution/analysis/z4-policy-timeline/z4-*.csv > /tmp/z4_after.sha && cat /tmp/z4_after.sha && echo "=== diff ===" && diff /tmp/z4_before.sha /tmp/z4_after.sha && echo "DETERMINISM PASS: byte-identical re-build, 0 sha drift"
=== before ===
caa198d951865b30f703271f920ba2f2bb9ce293aafe90c2e0860a669e08bad2  attribution/analysis/z4-policy-timeline/z4-classification-census.csv
dc39481b3fbce68dd8d32d92768a7007f9cf8bc7659731b9b4f0d9348f3b1bda  attribution/analysis/z4-policy-timeline/z4-matter-key-assignment.csv
d901db094305c34e358e7c97e4de2e4f650c8431bc65995dbe020f97d16777b7  attribution/analysis/z4-policy-timeline/z4-zoning-series.csv
=== after ===
caa198d951865b30f703271f920ba2f2bb9ce293aafe90c2e0860a669e08bad2  attribution/analysis/z4-policy-timeline/z4-classification-census.csv
dc39481b3fbce68dd8d32d92768a7007f9cf8bc7659731b9b4f0d9348f3b1bda  attribution/analysis/z4-policy-timeline/z4-matter-key-assignment.csv
d901db094305c34e358e7c97e4de2e4f650c8431bc65995dbe020f97d16777b7  attribution/analysis/z4-policy-timeline/z4-zoning-series.csv
=== diff ===
DETERMINISM PASS: byte-identical re-build, 0 sha drift
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv, collections
S='attribution/analysis/z4-policy-timeline/'
idx=list(csv.DictReader(open('attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv',encoding='utf-8')))
asg=list(csv.DictReader(open(S+'z4-matter-key-assignment.csv',encoding='utf-8')))
cer=list(csv.DictReader(open(S+'z4-classification-census.csv',encoding='utf-8')))
ser=list(csv.DictReader(open(S+'z4-zoning-series.csv',encoding='utf-8')))
idxmk=set(r['MATTER-KEY'] for r in idx); asgmks=[r['MATTER-KEY'] for r in asg]
print('CONSERVATION: idx MK',len(idxmk),'asg rows',len(asgmks),'asg distinct',len(set(asgmks)))
print('  every idx MK exactly once:', len(asgmks)==len(set(asgmks))==len(idxmk) and set(asgmks)==idxmk)
print('  2x3 cells populated:',len(cer),'all >0:',all(int(r['matter_key_n'])>0 for r in cer))
print('  census sum',sum(int(r['matter_key_n']) for r in cer))
print('  series sum',sum(int(r['matter_key_n']) for r in ser))
# anchor discipline
print('ANCHOR:')
print('  ENACTED rows w/ FA null:',sum(1 for r in asg if r['timeline_status']=='ENACTED' and r['final_action_date_or_empty'].startswith('EMPTY')))
print('  PENDING rows w/ FA present:',sum(1 for r in asg if r['timeline_status']=='PENDING' and not r['final_action_date_or_empty'].startswith('EMPTY')))
print('  ENACTED year != FA year:',sum(1 for r in asg if r['timeline_status']=='ENACTED' and r['year']!=r['final_action_date_or_empty'][:4]))
print('  ENACTED year != introduction year (allowed; FA is anchor):',sum(1 for r in asg if r['timeline_status']=='ENACTED' and r['year']!=r['introduction_date'][:4]))
print('  PENDING/OTHER year_basis non-FILING:',sum(1 for r in asg if r['timeline_status']!='ENACTED' and r['year_basis']!='FILING'))
print('  refil_of total',sum(int(r['refil_of_n']) for r in cer))
PY
CONSERVATION: idx MK 5827 asg rows 5827 asg distinct 5827
  every idx MK exactly once: True
  2x3 cells populated: 6 all >0: True
  census sum 5827
  series sum 5827
ANCHOR:
  ENACTED rows w/ FA null: 0
  PENDING rows w/ FA present: 0
  ENACTED year != FA year: 0
  ENACTED year != introduction year (allowed; FA is anchor): 1378
  PENDING/OTHER year_basis non-FILING: 1
  refil_of total 9
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv
rows=list(csv.DictReader(open('attribution/analysis/z4-policy-timeline/z4-matter-key-assignment.csv',encoding='utf-8')))
for r in rows:
    if r['timeline_status']!='ENACTED' and r['year_basis']!='FILING':
        print({k:r[k] for k in ['MATTER-KEY','timeline_status','year','year_basis','final_action_date_or_empty','status','zoning_related']})
print('PENDING all FILING:',all(r['year_basis']=='FILING' for r in rows if r['timeline_status']=='PENDING'))
PY
{'MATTER-KEY': 'R2023-773', 'timeline_status': 'OTHER', 'year': '2023', 'year_basis': 'FINAL-ACTION', 'final_action_date_or_empty': '2023-05-24T10:00:00+00:00', 'status': '5-Council Consideration', 'zoning_related': 'FALSE'}
PENDING all FILING: True
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv, collections
a=list(csv.DictReader(open('attribution/analysis/z4-policy-timeline/z4-matter-key-assignment.csv',encoding='utf-8')))
en=[r for r in a if r['timeline_status']=='ENACTED']
ys=collections.Counter(int(r['year']) for r in en)
print('ENACTED year range',min(ys),max(ys))
print('by year',dict(sorted(ys.items())))
print('2010 ENACTED MK',ys.get(2010,0))
z=[r for r in a if r['zoning_related']=='TRUE' and r['timeline_status']=='ENACTED']
print('zoning enacted by tenure-year:')
c=collections.Counter((r['tenure'],r['year']) for r in z)
for k in sorted(c): print(' ',k,c[k])
PY
ENACTED year range 2005 2026
by year {2005: 1, 2010: 15, 2011: 404, 2012: 358, 2013: 475, 2014: 542, 2015: 540, 2016: 364, 2017: 340, 2018: 449, 2019: 434, 2020: 288, 2021: 156, 2022: 95, 2023: 944, 2024: 65, 2025: 84, 2026: 90}
2010 ENACTED MK 15
zoning enacted by tenure-year:
  ('LAWSON-2023-2026', '2023') 2
  ('LAWSON-2023-2026', '2024') 2
  ('LAWSON-2023-2026', '2025') 3
  ('LAWSON-2023-2026', '2026') 7
  ('TUNNEY-2003-2023', '2011') 2
  ('TUNNEY-2003-2023', '2012') 2
  ('TUNNEY-2003-2023', '2013') 1
  ('TUNNEY-2003-2023', '2016') 2
  ('TUNNEY-2003-2023', '2021') 1
  ('TUNNEY-2003-2023', '2023') 1
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv
a=list(csv.DictReader(open('attribution/analysis/z4-policy-timeline/z4-matter-key-assignment.csv',encoding='utf-8')))
for r in a:
    if r['timeline_status']=='ENACTED' and int(r['year'])<2010:
        print({k:r[k] for k in ['MATTER-KEY','survivor_recordNumber','tenure','year','year_basis','final_action_date_or_empty','introduction_date','zoning_related','status']})
idx=[r for r in csv.DictReader(open('attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv',encoding='utf-8')) if r['MATTER-KEY']=='O2021-0269']
PY
{'MATTER-KEY': 'CL2011-2359', 'survivor_recordNumber': 'CL2011-2359', 'tenure': 'TUNNEY-2003-2023', 'year': '2005', 'year_basis': 'FINAL-ACTION', 'final_action_date_or_empty': '2005-04-15T10:00:00+00:00', 'introduction_date': '2011-07-28T10:00:00+00:00', 'zoning_related': 'FALSE', 'status': '90-Final'}
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv
rows=list(csv.DictReader(open('attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv',encoding='utf-8')))
bad=[r for r in rows if not r['TIMELINE-ANCHOR'].startswith('EMPTY') and r['TIMELINE-ANCHOR'][:10] < r['introductionDate'][:10]]
print('rows with FA date < introductionDate:',len(bad))
for r in bad[:20]: print(' ',r['recordNumber'],r['MATTER-KEY'],'FA',r['TIMELINE-ANCHOR'][:10],'intro',r['introductionDate'][:10],'status',r['status'],'ZON',r['ZONING-RELATED'])
PY
rows with FA date < introductionDate: 2
  CL2011-2359 CL2011-2359 FA 2005-04-15 intro 2011-07-28 status 90-Final ZON FALSE
  CL2011-2359 CL2011-2359 FA 2005-04-15 intro 2011-07-28 status 90-Final ZON FALSE
[0m
Now checking the session DB for self-visible cost (no network).
[0m$ [0mcd /home/greenknight && echo "=== opencode state files ===" && ls -la ~/.local/state/opencode/ 2>/dev/null; echo "=== candidate session db ==="; find ~/.local/state/opencode -maxdepth 2 -type f 2>/dev/null | head -40; echo "=== grep cost in state ==="; grep -ril 'costUsd\|cost_usd\|cost' ~/.local/state/opencode 2>/dev/null | head -20
=== opencode state files ===
total 52
drwxrwxr-x  3 greenknight greenknight 4096 Oct 23 19:08 .
drwx------ 13 greenknight greenknight 4096 Oct 28 19:16 ..
-rw-rw-r--  1 greenknight greenknight  283 Oct 23 19:04 kv.json
drwxrwxr-x  2 greenknight greenknight 4096 Nov 27 17:29 locks
-rw-rw-r--  1 greenknight greenknight  836 Oct 23 19:08 model.json
-rw-rw-r--  1 greenknight greenknight 4362 Oct 25 11:54 prompt-history.jsonl
=== candidate session db ===
/home/greenknight/.local/state/opencode/prompt-history.jsonl
/home/greenknight/.local/state/opencode/kv.json
/home/greenknight/.local/state/opencode/model.json
=== grep cost in state ===
[0m
[0m$ [0mcd /home/greenknight && echo "=== opencode dirs ===" && ls -d ~/.opencode ~/.cache/opencode ~/.local/share/opencode 2>/dev/null; echo "=== candidate db files (name) ==="; find ~/.local/share/opencode ~/.cache/opencode ~/.opencode -type f \( -name '*.db' -o -name '*.sqlite*' -o -name '*session*' \) 2>/dev/null | head -40; echo "=== env-ish ==="; env 2>/dev/null | grep -i 'opencode\|session' | head -20
=== opencode dirs ===
/home/greenknight/.cache/opencode
/home/greenknight/.local/share/opencode
=== candidate db files (name) ===
/home/greenknight/.local/share/opencode/opencode.db
=== env-ish ===
SESSION_MANAGER=local/Locus:@/tmp/.ICE-unix/3565,unix/Locus:/tmp/.ICE-unix/3565
XDG_SESSION_PATH=/org/freedesktop/DisplayManager/Session0
GNOME_DESKTOP_SESSION_ID=this-is-deprecated
HERMES_TUI_SESSION_TTL_S=86400
HERMES_SESSION_USER_ID=127251882346414080
DESKTOP_SESSION=cinnamon
HERMES_SESSION_USER_ID_ALT=
XDG_SESSION_DESKTOP=cinnamon
XDG_SESSION_TYPE=x11
BROWSER_SESSION_TIMEOUT=300
HERMES_SESSION_CHAT_ID=1544910108654571590
OPENCODE_PID=3451725
OPENCODE=1
HERMES_SESSION_ID=
HERMES_SESSION_PLATFORM=discord
HERMES_CRON_SESSION=
HERMES_UI_SESSION_ID=
HERMES_SESSION_USER_NAME=DallyBob
HERMES_SESSION_PARENT_CHAT_ID=
XDG_SESSION_CLASS=user
[0m
[0m$ [0mcd /home/greenknight && python3 - <<'PY'
import sqlite3
uri='file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro'
con=sqlite3.connect(uri,uri=True)
cur=con.cursor()
tabs=[r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'")]
print('tables',tabs)
for t in tabs:
    cols=[r[1] for r in cur.execute(f'PRAGMA table_info("{t}")')]
    cost=[c for c in cols if 'cost' in c.lower() or 'token' in c.lower() or 'price' in c.lower()]
    if cost: print(t,'cost-ish cols',cost,'all cols',cols)
PY
tables ['workspace', 'data_migration', 'account_state', 'account', 'control_account', 'credential', 'event_sequence', 'event', 'permission', 'project_directory', 'project', 'message', 'part', 'session_context_epoch', 'session_input', 'session_message', 'session', 'todo', 'session_share', 'migration']
account cost-ish cols ['access_token', 'refresh_token', 'token_expiry'] all cols ['id', 'email', 'url', 'access_token', 'refresh_token', 'token_expiry', 'time_created', 'time_updated']
control_account cost-ish cols ['access_token', 'refresh_token', 'token_expiry'] all cols ['email', 'url', 'access_token', 'refresh_token', 'token_expiry', 'active', 'time_created', 'time_updated']
session cost-ish cols ['cost', 'tokens_input', 'tokens_output', 'tokens_reasoning', 'tokens_cache_read', 'tokens_cache_write'] all cols ['id', 'project_id', 'workspace_id', 'parent_id', 'slug', 'directory', 'path', 'title', 'version', 'share_url', 'summary_additions', 'summary_deletions', 'summary_files', 'summary_diffs', 'metadata', 'cost', 'tokens_input', 'tokens_output', 'tokens_reasoning', 'tokens_cache_read', 'tokens_cache_write', 'revert', 'permission', 'agent', 'model', 'time_created', 'time_updated', 'time_compacting', 'time_archived']
[0m
[0m$ [0mcd /home/greenknight && python3 - <<'PY'
import sqlite3, json
uri='file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro'
con=sqlite3.connect(uri,uri=True); con.row_factory=sqlite3.Row
cur=con.cursor()
print('=== recent sessions ===')
for r in cur.execute("SELECT id,slug,directory,model,cost,tokens_input,tokens_output,time_created,time_updated FROM session ORDER BY time_updated DESC LIMIT 12"):
    print(dict(r))
print('=== message cost cols ===')
print([x[1] for x in cur.execute('PRAGMA table_info("message")')])
print('=== part cost cols ===')
print([x[1] for x in cur.execute('PRAGMA table_info("part")')])
PY
=== recent sessions ===
{'id': 'ses_de0a40b94ffexI1C4cSpLhex7D', 'slug': 'proud-sailor', 'directory': '/home/greenknight/ward44-model', 'model': '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 'cost': 0.0030420155000000005, 'tokens_input': 41495, 'tokens_output': 2202, 'time_created': 1795822449771, 'time_updated': 1795822510387}
{'id': 'ses_de0a84f88ffexk8Hz4BztU0m9m', 'slug': 'crisp-harbor', 'directory': '/home/greenknight/ward44-model', 'model': '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 'cost': 0.009017101999999997, 'tokens_input': 69554, 'tokens_output': 11266, 'time_created': 1795822170231, 'time_updated': 1795822509808}
{'id': 'ses_de0d815a3ffeq4Sg0XqZGz4qfE', 'slug': 'lucky-cabin', 'directory': '/home/greenknight/ward44-model', 'model': '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 'cost': 0.012331354000000006, 'tokens_input': 90150, 'tokens_output': 19473, 'time_created': 1795819039324, 'time_updated': 1795819444476}
{'id': 'ses_de0e22d82ffewwnc1CZ1d4xnxa', 'slug': 'glowing-circuit', 'directory': '/home/greenknight/ward44-model', 'model': '{"id":"~z-ai/glm-flash-latest","providerID":"openrouter","variant":"default"}', 'cost': 0.07100085570000002, 'tokens_input': 109657, 'tokens_output': 19397, 'time_created': 1795818377854, 'time_updated': 1795818727441}
{'id': 'ses_de0f0b5bcffell27vfqQSmxvcY', 'slug': 'witty-circuit', 'directory': '/home/greenknight/ward44-model', 'model': '{"id":"~z-ai/glm-flash-latest","providerID":"openrouter","variant":"default"}', 'cost': 0.04636438180000001, 'tokens_input': 101553, 'tokens_output': 12862, 'time_created': 1795817425475, 'time_updated': 1795817889583}
{'id': 'ses_de10fc6dcffe4L1xyiKvyE6dvz', 'slug': 'swift-cactus', 'directory': '/home/greenknight/ward44-model', 'model': '{"id":"~z-ai/glm-flash-latest","providerID":"openrouter","variant":"default"}', 'cost': 0.24312847959999997, 'tokens_input': 86126, 'tokens_output': 32929, 'time_created': 1795815389475, 'time_updated': 1795815894906}
{'id': 'ses_de51b7138ffelOGXivnco9XUVZ', 'slug': 'jolly-cabin', 'directory': '/tmp', 'model': '{"id":"meta/muse-spark-1.3-contributor","providerID":"openrouter","variant":"default"}', 'cost': 0.0, 'tokens_input': 0, 'tokens_output': 0, 'time_created': 1795747516103, 'time_updated': 1795747517053}
{'id': 'ses_deaf21855ffeaxbGe2GyXfkdcG', 'slug': 'cosmic-moon', 'directory': '/home/greenknight/ward44-model/charges/_reviews/site-v1', 'model': '{"id":"meta/muse-spark-1.3-contributor","providerID":"openrouter","variant":"default"}', 'cost': 0.01535443, 'tokens_input': 119541, 'tokens_output': 9659, 'time_created': 1795649562538, 'time_updated': 1795649699801}
{'id': 'ses_deaf3a17cffeOFBEjvR3twcT9h', 'slug': 'nimble-panda', 'directory': '/tmp', 'model': '{"id":"meta/muse-spark-1.3-contributor","providerID":"openrouter","variant":"default"}', 'cost': 0.000882826, 'tokens_input': 8694, 'tokens_output': 14, 'time_created': 1795649461891, 'time_updated': 1795649467769}
{'id': 'ses_deb9096e9ffe02ZujGUra0XTzY', 'slug': 'gentle-lagoon', 'directory': '/home/greenknight/ward44-model', 'model': '{"id":"meta/muse-spark-1.3-contributor","providerID":"openrouter","variant":"default"}', 'cost': 0.014707204, 'tokens_input': 121663, 'tokens_output': 5773, 'time_created': 1795639175446, 'time_updated': 1795639279637}
{'id': 'ses_deb96504effeAtF4YbqWDtTE25', 'slug': 'shiny-garden', 'directory': '/home/greenknight/ward44-model', 'model': '{"id":"meta/muse-spark-1.3-contributor","providerID":"openrouter","variant":"default"}', 'cost': 0.021625838, 'tokens_input': 180235, 'tokens_output': 4288, 'time_created': 1795638800305, 'time_updated': 1795638932703}
{'id': 'ses_deb98ae30ffeB4DB9TzVCYOooV', 'slug': 'curious-river', 'directory': '/home/greenknight/ward44-model', 'model': '{"id":"meta/muse-spark-1.3-contributor","providerID":"openrouter","variant":"default"}', 'cost': 0.020476292, 'tokens_input': 171437, 'tokens_output': 8471, 'time_created': 1795638645199, 'time_updated': 1795638773807}
=== message cost cols ===
['id', 'session_id', 'time_created', 'time_updated', 'data']
=== part cost cols ===
['id', 'message_id', 'session_id', 'time_created', 'time_updated', 'data']
[0m
[0m$ [0mcd /home/greenknight && python3 - <<'PY'
import sqlite3, datetime, json
uri='file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro'
con=sqlite3.connect(uri,uri=True); con.row_factory=sqlite3.Row
cur=con.cursor()
for sid in ['ses_de0a40b94ffexI1C4cSpLhex7D','ses_de0a84f88ffexk8Hz4BztU0m9m']:
    r=cur.execute("SELECT * FROM session WHERE id=?",(sid,)).fetchone()
    print('\nSESSION',sid,'created',datetime.datetime.utcfromtimestamp(r['time_created']/1000),'updated',datetime.datetime.utcfromtimestamp(r['time_updated']/1000),'cost',r['cost'])
    msgs=cur.execute("SELECT data FROM message WHERE session_id=? ORDER BY time_created",(sid,)).fetchall()
    print(' messages',len(msgs))
    for m in msgs[:3]:
        d=json.loads(m['data'])
        print('  role',d.get('role'),'tokens',d.get('tokens'),'cost',d.get('cost'),'text:',str(d.get('text',''))[:140].replace('\n',' '))
PY
<stdin>:7: DeprecationWarning: datetime.datetime.utcfromtimestamp() is deprecated and scheduled for removal in a future version. Use timezone-aware objects to represent datetimes in UTC: datetime.datetime.fromtimestamp(timestamp, datetime.UTC).

SESSION ses_de0a40b94ffexI1C4cSpLhex7D created 2026-11-27 23:34:09.771000 updated 2026-11-27 23:35:15.274000 cost 0.0034920860000000006
 messages 18
  role user tokens None cost None text: 
  role assistant tokens {'total': 9263, 'input': 893, 'output': 65, 'reasoning': 113, 'cache': {'write': 0, 'read': 8192}} cost 6.8552e-05 text: 
  role assistant tokens {'total': 9531, 'input': 256, 'output': 99, 'reasoning': 92, 'cache': {'write': 0, 'read': 9084}} cost 4.94215e-05 text: 

SESSION ses_de0a84f88ffexk8Hz4BztU0m9m created 2026-11-27 23:29:30.231000 updated 2026-11-27 23:35:12.621000 cost 0.009180072499999997
 messages 35
  role user tokens None cost None text: 
  role assistant tokens {'total': 9397, 'input': 8903, 'output': 131, 'reasoning': 363, 'cache': {'write': 0, 'read': 0}} cost 0.000381012 text: 
  role assistant tokens {'total': 9630, 'input': 592, 'output': 68, 'reasoning': 68, 'cache': {'write': 0, 'read': 8902}} cost 5.3181e-05 text:
[0m
[0m$ [0mcd /home/greenknight && python3 - <<'PY'
import sqlite3, datetime
uri='file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro'
con=sqlite3.connect(uri,uri=True); con.row_factory=sqlite3.Row
cur=con.cursor()
for needle in ['BRIEF-BEGIN','Seat Z4','z4-policy-timeline','CHARGE-ATTR-Z4','z3-matters-index']:
    print('=== needle',needle)
    for r in cur.execute("SELECT DISTINCT m.session_id FROM message m WHERE m.data LIKE ? ORDER BY m.session_id",('%'+needle+'%',)):
        s=cur.execute("SELECT id,model,cost,tokens_input,tokens_output FROM session WHERE id=?",(r['session_id'],)).fetchone()
        print(' ',r['session_id'],'cost',s['cost'],'model',s['model'])
PY
=== needle BRIEF-BEGIN
  ses_de0a84f88ffexk8Hz4BztU0m9m cost 0.009435626499999997 model {"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}
=== needle Seat Z4
  ses_de0a40b94ffexI1C4cSpLhex7D cost 0.0039599875000000005 model {"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}
=== needle z4-policy-timeline
  ses_de0a40b94ffexI1C4cSpLhex7D cost 0.0039599875000000005 model {"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}
=== needle CHARGE-ATTR-Z4
  ses_de0a40b94ffexI1C4cSpLhex7D cost 0.0039599875000000005 model {"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}
=== needle z3-matters-index
  ses_de0a40b94ffexI1C4cSpLhex7D cost 0.0039599875000000005 model {"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}
[0m
[0m$ [0mcd /home/greenknight && python3 - <<'PY'
import sqlite3, json
uri='file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro'
con=sqlite3.connect(uri,uri=True); con.row_factory=sqlite3.Row
cur=con.cursor()
for sid in ['ses_de0a84f88ffexk8Hz4BztU0m9m','ses_de0a40b94ffexI1C4cSpLhex7D']:
    print('\n==========',sid)
    msgs=cur.execute("SELECT id,data FROM message WHERE session_id=? ORDER BY time_created",(sid,)).fetchall()
    for m in msgs:
        d=json.loads(m['data']); txt=json.dumps(d)
        if 'BRIEF-BEGIN' in txt or 'Seat Z4' in txt or 'CHARGE-ATTR-Z4' in txt:
            role=d.get('role')
            # extract user text
            def gettext(obj):
                out=[]
                if isinstance(obj,dict):
                    if obj.get('type')=='text' and isinstance(obj.get('text'),str): out.append(obj['text'])
                    for v in obj.values(): out+=gettext(v)
                elif isinstance(obj,list):
                    for v in obj: out+=gettext(v)
                return out
            t=' '.join(gettext(d))[:600]
            print(' msg',m['id'],'role',role,'nchars',len(txt))
            print('   ',t[:400].replace('\n',' '))
PY
========== ses_de0a84f88ffexk8Hz4BztU0m9m
 msg msg_21f57b0be001olrd2k2huKn9FB role user nchars 1089475
    

========== ses_de0a40b94ffexI1C4cSpLhex7D
 msg msg_21f5bf494001bgn244LYC6yh3Z role user nchars 1080652
[0m
[0m$ [0mcd /home/greenknight && python3 - <<'PY'
import sqlite3
uri='file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro'
con=sqlite3.connect(uri,uri=True); con.row_factory=sqlite3.Row
cur=con.cursor()
for needle in ['You are an autonomous execution seat','BRIEF-BEGIN','DONE-Z4','sha256sum FIRST ACTION','896e30c63889b470']:
    print('===',needle)
    for r in cur.execute("SELECT session_id,COUNT(*) n FROM message WHERE data LIKE ? GROUP BY session_id",('%'+needle+'%',)):
        print(' ',r['session_id'],r['n'])
PY
=== You are an autonomous execution seat
  ses_de0a84f88ffexk8Hz4BztU0m9m 1
  ses_de10fc6dcffe4L1xyiKvyE6dvz 1
=== BRIEF-BEGIN
  ses_de0a84f88ffexk8Hz4BztU0m9m 1
  ses_de10fc6dcffe4L1xyiKvyE6dvz 1
=== DONE-Z4
  ses_de0a84f88ffexk8Hz4BztU0m9m 1
=== sha256sum FIRST ACTION
=== 896e30c63889b470
  ses_de0a40b94ffexI1C4cSpLhex7D 1
  ses_de0a84f88ffexk8Hz4BztU0m9m 1
[0m
[0m$ [0mcd /home/greenknight && python3 - <<'PY'
import sqlite3, json
uri='file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro'
con=sqlite3.connect(uri,uri=True); con.row_factory=sqlite3.Row
cur=con.cursor()
for sid in ['ses_de0a84f88ffexk8Hz4BztU0m9m','ses_de0a40b94ffexI1C4cSpLhex7D']:
    m=cur.execute("SELECT data FROM message WHERE session_id=? AND role='user' ORDER BY time_created LIMIT 1",(sid,)).fetchone()
    d=json.loads(m['data'])
    print('\n==',sid,'top keys',list(d.keys()))
    for k,v in d.items():
        if isinstance(v,str): print(' ',k,'str len',len(v),'start',repr(v[:200]))
        elif isinstance(v,list): print(' ',k,'list len',len(v),'first type',type(v[0]).__name__ if v else None)
        elif isinstance(v,dict): print(' ',k,'dict keys',list(v.keys())[:10])
        else: print(' ',k,type(v).__name__,str(v)[:80])
PY
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
sqlite3.OperationalError: no such column: role
[0m
[0m$ [0mcd /home/greenknight && python3 - <<'PY'
import sqlite3, json
uri='file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro'
con=sqlite3.connect(uri,uri=True); con.row_factory=sqlite3.Row
cur=con.cursor()
for sid in ['ses_de0a84f88ffexk8Hz4BztU0m9m','ses_de0a40b94ffexI1C4cSpLhex7D']:
    m=cur.execute("SELECT data FROM message WHERE session_id=? ORDER BY time_created LIMIT 1",(sid,)).fetchone()
    d=json.loads(m['data'])
    print('\n==',sid,'role',d.get('role'),'top keys',list(d.keys()))
    for k,v in d.items():
        if isinstance(v,str): print(' ',k,'str len',len(v),'start',repr(v[:160]))
        elif isinstance(v,list): print(' ',k,'list len',len(v))
        elif isinstance(v,dict): print(' ',k,'dict keys',list(v.keys())[:10])
        else: print(' ',k,type(v).__name__,str(v)[:80])
PY
== ses_de0a84f88ffexk8Hz4BztU0m9m role user top keys ['role', 'time', 'agent', 'model', 'summary']
  role str len 4 start 'user'
  time dict keys ['created']
  agent str len 5 start 'build'
  model dict keys ['providerID', 'modelID']
  summary dict keys ['diffs']

== ses_de0a40b94ffexI1C4cSpLhex7D role user top keys ['role', 'time', 'agent', 'model', 'summary']
  role str len 4 start 'user'
  time dict keys ['created']
  agent str len 5 start 'build'
  model dict keys ['providerID', 'modelID']
  summary dict keys ['diffs']
[0m
[0m$ [0mcd /home/greenknight && python3 - <<'PY'
import sqlite3, json
uri='file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro'
con=sqlite3.connect(uri,uri=True); con.row_factory=sqlite3.Row
cur=con.cursor()
for needle in ['You are an autonomous execution seat','BRIEF-BEGIN','DONE-Z4','Seat Z4']:
    print('===',needle)
    for r in cur.execute("SELECT session_id,COUNT(*) n FROM part WHERE data LIKE ? GROUP BY session_id",('%'+needle+'%',)):
        s=cur.execute("SELECT cost,model FROM session WHERE id=?",(r['session_id'],)).fetchone()
        print(' ',r['session_id'],r['n'],'cost',s['cost'])
PY
=== You are an autonomous execution seat
  ses_de0a40b94ffexI1C4cSpLhex7D 1 cost 0.0039599875000000005
=== BRIEF-BEGIN
  ses_de0a40b94ffexI1C4cSpLhex7D 1 cost 0.0039599875000000005
=== DONE-Z4
  ses_de0a84f88ffexk8Hz4BztU0m9m 7 cost 0.010462376999999998
=== Seat Z4
  ses_de0a84f88ffexk8Hz4BztU0m9m 10 cost 0.010462376999999998
[0m
[0m$ [0mcd /home/greenknight && python3 - <<'PY'
import sqlite3, json
uri='file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro'
con=sqlite3.connect(uri,uri=True); con.row_factory=sqlite3.Row
cur=con.cursor()
for sid in ['ses_de0a40b94ffexI1C4cSpLhex7D','ses_de0a84f88ffexk8Hz4BztU0m9m']:
    print('\n========',sid)
    for p in cur.execute("SELECT id,data FROM part WHERE session_id=? ORDER BY time_created LIMIT 6",(sid,)):
        d=json.loads(p['data'])
        print(' part',p['id'],'type',d.get('type'),'keys',list(d.keys()))
        txt=d.get('text','')
        if isinstance(txt,str) and txt: print('   text start:',repr(txt[:240]))
PY
======== ses_de0a40b94ffexI1C4cSpLhex7D
 part prt_21f5bf499001XVeai3XfVEQENz type text keys ['type', 'text']
   text start: '"You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any poi'
 part prt_21f5bff2f001SfEy67lbd0KPQ0 type step-start keys ['snapshot', 'type']
 part prt_21f5bff33001etUmU6jJkOFgG2 type reasoning keys ['type', 'text', 'time']
   text start: "Let me start by understanding the task. I'm an autonomous execution seat (Seat N4). I need to execute the binding work instructions in the brief. Let me follow the steps carefully.\n\nFirst action: verify the charge sha256 with the pin fb7c84"
 part prt_21f5c011f001Omwzpii3cT3n5e type tool keys ['type', 'tool', 'callID', 'state']
 part prt_21f5c02c4001pSPpp56YOParoG type step-finish keys ['reason', 'snapshot', 'type', 'tokens', 'cost']
 part prt_21f5c02fa0010BnNmEnjRbYe7I type patch keys ['type', 'hash', 'files']

======== ses_de0a84f88ffexk8Hz4BztU0m9m
 part prt_21f57b0c4001DGwOMufiMbc5E8 type text keys ['type', 'text']
   text start: '"You are an autonomous execution seat. The text between BRIEF-BEGIN and BRIEF-END below is YOUR BINDING WORK INSTRUCTION — execute it now with your tools. It is not a document to summarize or review, and there is no human to ask: if any poi'
 part prt_21f57b9fd001AsuxyZms52PweV type step-start keys ['snapshot', 'type']
 part prt_21f57ba01001lABLrqG0IqqJhS type reasoning keys ['type', 'text', 'time']
   text start: "Let me start by understanding my task. I'm seat Z4, and I have a binding work instruction. Let me first read the charge file which is my full contract. But the brief says to verify the sha256 FIRST ACTION — mismatch = STOP.\n\nLet me parse th"
 part prt_21f57c165001k5UYhsS7V8Z4Ej type tool keys ['type', 'tool', 'callID', 'state']
 part prt_21f57c47200125By14rQ2OYkXd type step-finish keys ['reason', 'snapshot', 'type', 'tokens', 'cost']
 part prt_21f57c49f001RtD7Tv9h3OXQdM type patch keys ['type', 'hash', 'files']
[0m
[0m$ [0mcd /home/greenknight && python3 - <<'PY'
import csv
a=list(csv.DictReader(open('ward44-model/attribution/analysis/z4-policy-timeline/z4-matter-key-assignment.csv',encoding='utf-8')))
print('survivor UNCLASSIFIED MK',sum(1 for r in a if r['zoning_basis']=='UNCLASSIFIED'))
print('any-row zoning TRUE MK',sum(1 for r in a if r['zoning_true_any_row']=='TRUE'))
print('no zoning TRUE any row',sum(1 for r in a if r['zoning_true_any_row']=='FALSE'))
PY
survivor UNCLASSIFIED MK 5794
any-row zoning TRUE MK 34
no zoning TRUE any row 5793
[0m
[0m← [0mWrite attribution/analysis/z4-policy-timeline/z4-policy-readout.md
Wrote file successfully.
[0m
Now gathering final measurements for the close: cost, turn count, shas, and parent-artifact drift.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== FROZEN INPUTS RE-MEASURED AT CLOSE ===" && sha256sum attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv attribution/captures/z3-elms-timeline-v1/z3-diff-census.md attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md attribution/memos/MEMO-T13M-demolition-readout.md && echo "=== Z4 OUTPUT SHAS ===" && sha256sum attribution/analysis/z4-policy-timeline/* && echo "=== SESSION COST/TURNS ===" && python3 - <<'PY'
import sqlite3, json, datetime
uri='file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro'
con=sqlite3.connect(uri,uri=True); con.row_factory=sqlite3.Row
cur=con.cursor()
sid='ses_de0a84f88ffexk8Hz4BztU0m9m'
s=cur.execute("SELECT * FROM session WHERE id=?",(sid,)).fetchone()
print('session',sid,'model',s['model'])
print('cost',repr(s['cost']),'tokens_in',s['tokens_input'],'tokens_out',s['tokens_output'],'reasoning',s['tokens_reasoning'],'cache_read',s['tokens_cache_read'])
msgs=cur.execute("SELECT data FROM message WHERE session_id=?",(sid,)).fetchall()
roles=[json.loads(m['data']).get('role') for m in msgs]
print('messages',len(msgs),'assistant turns',roles.count('assistant'),'user',roles.count('user'))
parts=cur.execute("SELECT data FROM part WHERE session_id=?",(sid,)).fetchall()
types={}
for p in parts:
    t=json.loads(p['data']).get('type'); types[t]=types.get(t,0)+1
print('part types',types)
PY
=== FROZEN INPUTS RE-MEASURED AT CLOSE ===
463fec4830ac21e03d376647b8416e57f54f57484b6bc9a0e8c2fc3c577b94be  attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv
82e88ec25d6429262c97434407bbb3a0706fa1383e0bbce05e4da2094a1fb321  attribution/captures/z3-elms-timeline-v1/z3-diff-census.md
ec77d79b0adfd1edec9694e4c01b6fba26e7ad9a1e7497f51d88ff8e405d81ab  attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md
a30a7646e6987ac4e239c416b2823384d703c8abfc23f296c1cb0a22fdf03bcf  attribution/memos/MEMO-T13M-demolition-readout.md
=== Z4 OUTPUT SHAS ===
93773b3314bda840a52767717963912bc9884a6e52ee31edf3e273c89c7f6993  attribution/analysis/z4-policy-timeline/build_z4.py
18e584e8658be52b07167cbe472170780e2ed1e1afd8108c3b3ff71a1c46a473  attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md
caa198d951865b30f703271f920ba2f2bb9ce293aafe90c2e0860a669e08bad2  attribution/analysis/z4-policy-timeline/z4-classification-census.csv
dc39481b3fbce68dd8d32d92768a7007f9cf8bc7659731b9b4f0d9348f3b1bda  attribution/analysis/z4-policy-timeline/z4-matter-key-assignment.csv
5a392c0d195cfca693875060e2c93335aa226889af5d044c1e1b5206b1423b3b  attribution/analysis/z4-policy-timeline/z4-policy-readout.md
d901db094305c34e358e7c97e4de2e4f650c8431bc65995dbe020f97d16777b7  attribution/analysis/z4-policy-timeline/z4-zoning-series.csv
=== SESSION COST/TURNS ===
session ses_de0a84f88ffexk8Hz4BztU0m9m model {"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}
cost 0.012048859 tokens_in 81410 tokens_out 16696 reasoning 24833 cache_read 2243123
messages 45 assistant turns 44 user 1
part types {'text': 11, 'step-start': 44, 'reasoning': 43, 'tool': 50, 'step-finish': 43, 'patch': 43}
[0m
Writing the finalized close (marker still pending — appended last).
[0m← [0mWrite attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md
Wrote file successfully.
[0m
Appending the ledger row.
[0m← [0mEdit ledger.md
Index: /home/greenknight/ward44-model/ledger.md
===================================================================
--- /home/greenknight/ward44-model/ledger.md
+++ /home/greenknight/ward44-model/ledger.md
@@ -445,4 +445,11 @@
 - FINDINGS (facts only): meta.count Lawson sponsor 367 / Tunney sponsor 5467 / Lawson filing 130 / Tunney filing 4934 (name-string pin 'Tunney, Thomas' confirmed; trailing-space displayName not used). Disk overlap 0/318 on all four → 100% net-new. FA-null 97/367, 92/5467, 28/130, 26/4934; 11 Lawson FA-null rows at 90-Final; file-sponsor sets are full subsets of sponsor-membership. Co-sponsorship 0 (structural, disjoint tenures). filingSponsorId: 130/227/10 (Lawson sponsor), 4934/532/1 (Tunney sponsor); 137-vs-130 name/id divergence = 7 Lawson-named zero-GUID + 3 Johnson-named zero-GUID carried verbatim. ZONING classification structured 19 / title-only 35 / unclassified 10844. MATTER-KEY 5,827 distinct; 7 re-filing groups (survivor later recordNumber, superseded marked REFIL-OF); 0 malformed recordNumbers.
 - BUDGET: computed need 266 (23 pages + 243 FA-null detail triggers) > 60 FIXED — SPLIT/breach DECLARED and carried, never hidden, never silently narrowed. Detail leg narrowed to 0 lawful fetches (index needs no actions[]/sponsors[]; FA-null rows carry EMPTY:FA-NULL-LIST-SIDE); list leg carried in full. Actual 27/60 (23 list pages + 4 close-time drift checks), 0 retries, 0 FAIL-OPEN. Close-time meta.count drift 0 on all four routes.
 - ACCEPTANCE: determinism byte-identical (census/index/recon re-run 0 sha drift); bidirectional per-route index counts == meta.counts; every index row sourced to CL-xxx; every chunk-log filter names a pinned sponsor; zero-GUID verbatim; timeline anchor verbatim (650 rows where finalActionDate==introductionDate as published, not a default). Close: attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md — DONE-Z3.
 
+## Attribution wave — Z4 policy timeline assembly + classification (2026-11-27)
+- Seat Z4 — CHARGE-ATTR-Z4-POLICY-TIMELINE-ASSEMBLY-v1; charge sha256 896e30c63889b4700e6c41ab995cada988a3291b87335ea7cbf39fe95a33f935 (sha16 pin 896e30c63889b470 verified FIRST ACTION). Four frozen inputs re-measured with sha256sum at gate and again at close: 0 drift; Z3 index sha16 463fec4830ac21e0 reproduced; PINS charge ce477628… verified. Parent artifacts byte-unchanged. ZERO network fetches (no probe, no corridor join).
+- Lane/billing (observed from own session metadata; boilerplate not transcribed): opencode CLI → OpenRouter provider, model tencent/hy4-flash (exact session model ID openrouter/tencent/hy4-flash), flash tier; session ses_de0a84f88ffexk8Hz4BztU0m9m; cap 60. `usage.costUsd` $0.012048859 measured from the opencode session DB at close-authoring time (self-visible); not EMPTY, no estimate fabricated. T1 turns=44/60 proj=50. Write-first skeleton, batched shells, index-first reads.
+- DELIVERABLE: attribution/analysis/z4-policy-timeline/ — z4-matter-key-assignment.csv (5,827 rows; sha dc39481b…3b1bda), z4-classification-census.csv (6 cells; sha caa198d9…e08bad2), z4-zoning-series.csv (56 rows; sha d901db09…d16777b7), z4-policy-readout.md (sha 5a392c0d…5206b1423b3b), build_z4.py (sha 93773b33…c89c7f6993), close-Z4-policy-timeline.md. Six Z4-* rows appended to wave-manifest.csv.
+- FINDINGS (facts only): 6-cell census (TRUE 23/8/2, FALSE 5621/80/93) = 5,827 MATTER-KEY each once; filter delta sponsor 5,827 / filing 5,062; 9 REFIL-OF rows in 7 groups reported separately. Classifier reproduction: structured 19 route/12 MK any-row/11 survivor; title-only 35 route/22 MK; 54 route/34 any-row/33 survivor; delta 19-vs-35 visible. Zoning ENACTED 23 MK (Tunney 9 / Lawson 14), 6 cross filing-year→FA-year, anchored on FA year; CL2011-2359 FA-before-intro anomaly carried verbatim. 11+1 drift: 94 MK FA-null+90-Final (122 route occ: Lawson sponsor 11, Tunney sponsor 83, Lawson filing 11, Tunney filing 17; 3 zoning TRUE) + 1 MK R2023-773 FA-present+5-Council (the '+1'); 88 PENDING MK excluded from enacted series. T13M bands 2006-08 130/512 and 2012-15 148/512 cited as context counts only. Pre-2010 HANSEN 1990-2002 EMPTY:PRE-ELMS-GAP and TUNNEY 2003-2010 EMPTY:PRE-2011-ELMS-TUNNEY, journal leg named, never interpolated.
+- ACCEPTANCE: conservation (5,827 = 5,827 = 5,827, 6 cells populated, 0 silent/double matter); classifier reproduction exact with structured/title-only separate; anchor discipline (0 ENACTED FA-null, 0 PENDING FA-present, 0 introductionDate substitution); determinism byte-identical re-build (3 CSVs, 0 sha drift); zero network fetches. NON-GOALS upheld: no direction mining, no corridor join, no narrative memo, no causal zoning→demolition claim; R-B3 facts only. Close: attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md — DONE-Z4.
+

[0m
Appending the completion marker last.
[0m← [0mEdit attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md
Index: /home/greenknight/ward44-model/attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md
===================================================================
--- /home/greenknight/ward44-model/attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md
+++ /home/greenknight/ward44-model/attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md
@@ -48,5 +48,5 @@
 - Cost: `usage.costUsd` measured from the opencode session DB (self-visible), session ses_de0a84f88ffexk8Hz4BztU0m9m: $0.012048859 at close-authoring time (tokens_in 81,410 / tokens_out 16,696 / reasoning 24,833 / cache_read 2,243,123). No estimate fabricated (TOKEN-COST-PINS pin 6). Not EMPTY — the metering surface is self-visible here.
 - Checkpoint metering: T1 turns=16/60 proj=22 (post-verification); T1 turns=31/60 proj=40 (post-build, determinism PASS); T1 turns=44/60 proj=50 (close-authoring). Cap 60 not approached. Write-first skeleton, batched shells, index-first reads, no re-reads of unchanged files.
 
 ## Completion marker
-(pending — DONE-Z4 appended last)
+DONE-Z4

[0m
[0m$ [0mcd /home/greenknight/ward44-model && sha256sum attribution/analysis/z4-policy-timeline/* && echo "=== manifest last line ===" && tail -n 1 attribution/analysis/wave-manifest.csv
93773b3314bda840a52767717963912bc9884a6e52ee31edf3e273c89c7f6993  attribution/analysis/z4-policy-timeline/build_z4.py
545f236f0aee0528bc4bee80c3407f26eaea4f809da96a9cbb25e1c4feacb2f6  attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md
caa198d951865b30f703271f920ba2f2bb9ce293aafe90c2e0860a669e08bad2  attribution/analysis/z4-policy-timeline/z4-classification-census.csv
dc39481b3fbce68dd8d32d92768a7007f9cf8bc7659731b9b4f0d9348f3b1bda  attribution/analysis/z4-policy-timeline/z4-matter-key-assignment.csv
5a392c0d195cfca693875060e2c93335aa226889af5d044c1e1b5206b1423b3b  attribution/analysis/z4-policy-timeline/z4-policy-readout.md
d901db094305c34e358e7c97e4de2e4f650c8431bc65995dbe020f97d16777b7  attribution/analysis/z4-policy-timeline/z4-zoning-series.csv
=== manifest last line ===
Z3-FETCH,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,python source (single-host ELMS page fetcher),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/fetch_z3.py,efa60653adf3524e813c3f79ee176af5769f45f0e02d0bd5aadc923bce799ec5,1
[0m
[0m← [0mEdit attribution/analysis/wave-manifest.csv
Index: /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv
===================================================================
--- /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv
+++ /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv
@@ -138,4 +138,10 @@
 Z3-CHUNKLOG,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,fetch log (27 rows; single host; 0 retries/FAIL-OPEN),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/chunk-log.csv,3fc4e8e46daded249e8e35d93810db039649c92feda79224746082d66cd3bf1e,27
 Z3-CLOSE,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,"seat close (route, censuses, budget, metering, marker DONE-Z3)",1,2026-11-27,attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md,bad4bd4f155c840835e6f0c4c60f562fcc9ce1e2bab9a391b9907af4d1c917d8,1
 Z3-BUILD,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,python source (census/index/reconciliation builder),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/build_z3.py,06f06dc3673bc8d97cd6ec28149d162f6f4ab7204f6ed6dbe44d723df89ab078,1
 Z3-FETCH,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,python source (single-host ELMS page fetcher),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/fetch_z3.py,efa60653adf3524e813c3f79ee176af5769f45f0e02d0bd5aadc923bce799ec5,1
+Z4-ASSIGN,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,"per-MATTER-KEY classification census (5,827; survivor dedup; REFIL-OF separate)",1,2026-11-27,attribution/analysis/z4-policy-timeline/z4-matter-key-assignment.csv,dc39481b3fbce68dd8d32d92768a7007f9cf8bc7659731b9b4f0d9348f3b1bda,5827
+Z4-CENSUS,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,2x3 fully-populated census (filter/refil columns),1,2026-11-27,attribution/analysis/z4-policy-timeline/z4-classification-census.csv,caa198d951865b30f703271f920ba2f2bb9ce293aafe90c2e0860a669e08bad2,6
+Z4-SERIES,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,per (tenure,year,zoning,status) matter counts,1,2026-11-27,attribution/analysis/z4-policy-timeline/z4-zoning-series.csv,d901db094305c34e358e7c97e4de2e4f650c8431bc65995dbe020f97d16777b7,56
+Z4-READOUT,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,"timeline readout (zoning events, 11+1 drift, T13M context, pre-ELMS gaps)",1,2026-11-27,attribution/analysis/z4-policy-timeline/z4-policy-readout.md,5a392c0d195cfca693875060e2c93335aa226889af5d044c1e1b5206b1423b3b,1
+Z4-BUILD,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,python source (deterministic builder),1,2026-11-27,attribution/analysis/z4-policy-timeline/build_z4.py,93773b3314bda840a52767717963912bc9884a6e52ee31edf3e273c89c7f6993,1
+Z4-CLOSE,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,"seat close (verification, acceptance, metering, marker DONE-Z4)",1,2026-11-27,attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md,545f236f0aee0528bc4bee80c3407f26eaea4f809da96a9cbb25e1c4feacb2f6,1

[0m
Appending wave-manifest rows for each output.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== marker ===" && tail -n 2 attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md && echo "=== ledger Z4 ===" && grep -c 'Attribution wave — Z4' ledger.md && echo "=== manifest Z4 rows ===" && grep -c '^Z4-' attribution/analysis/wave-manifest.csv && echo "=== close sha in manifest vs disk ===" && grep '^Z4-CLOSE,' attribution/analysis/wave-manifest.csv | cut -d, -f10 && sha256sum attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md | cut -d' ' -f1
=== marker ===
## Completion marker
DONE-Z4
=== ledger Z4 ===
1
=== manifest Z4 rows ===
6
=== close sha in manifest vs disk ===
1
545f236f0aee0528bc4bee80c3407f26eaea4f809da96a9cbb25e1c4feacb2f6
[0m
[0m$ [0mcd /home/greenknight/ward44-model && grep '^Z4-CLOSE,' attribution/analysis/wave-manifest.csv && echo "---" && grep -c '545f236f0aee0528bc4bee80c3407f26eaea4f809da96a9cbb25e1c4feacb2f6' attribution/analysis/wave-manifest.csv
Z4-CLOSE,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,"seat close (verification, acceptance, metering, marker DONE-Z4)",1,2026-11-27,attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md,545f236f0aee0528bc4bee80c3407f26eaea4f809da96a9cbb25e1c4feacb2f6,1
---
1
[0m
DONE-Z4
