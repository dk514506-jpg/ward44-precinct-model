[0m
> build · tencent/hy4-flash
[0m
[0m$ [0msha256sum /home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z1-ZONING-v1.md && printf '%s\n' "$(sha256sum /home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z1-ZONING-v1.md | cut -c1-16)"
9370b61ab5e91fa74f7bde517d425c88afe6d582769ddfe27af75407402a4ba0  /home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z1-ZONING-v1.md
9370b61ab5e91fa7
[0m
SHA16 pin matches (`9370b61ab5e91fa7`). Reading the full charge now.
[0m→ [0mRead attribution/CHARGE-ATTR-Z1-ZONING-v1.md
SHA16 pin verified. Now verifying all frozen-input shas first, and exploring the stage structure in parallel.
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== FROZEN INPUT SHAS ===" && sha256sum verified/stage-1/M4-ward44-boundary.geojson attribution/analysis/n2-corridor/n2-corridor-axis.csv attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv 2>&1
=== FROZEN INPUT SHAS ===
cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56  verified/stage-1/M4-ward44-boundary.geojson
bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79  attribution/analysis/n2-corridor/n2-corridor-axis.csv
95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b  attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
[0m
[0m# [0mTodos
[✓] Verify charge sha16/sha256 and all frozen-input shas (STOP on mismatch)
[•] Explore repo conventions: stage path, ledger, wave-manifest, PINS 1-7, R-B3, probe/chunk-log patterns, cost metering
[ ] Source probe: resolve route/host/dataset/format/size/license/join-field/sample/sha256; write byte-stable z1-source-probe.md FIRST (before bulk)
[ ] Bulk capture: ward-clipped current zoning polygons -> z1-zoning-ward44.geojson; chunk-log.csv per fetch
[ ] Compute district-class census (area share + PIN-count share, majority-area, ambiguous-slivers) on declared grains
[ ] Build z1-pd-parcels.csv (PD parcels by PIN, corridor-tagged, majority-area containment)
[ ] Determinism: rebuild derived CSVs to byte-identical sha; verify parent artifacts unchanged
[ ] Write close skeleton first, marker last; metering lines + measured usage.costUsd; ledger.md row; wave-manifest rows
[ ] Final reconcile and reply DONE-Z1
[0m
All three frozen-input shas match. Setting up the work plan.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== TOP LEVEL ===" && ls -la && echo "=== ATTRIBUTION ===" && ls -la attribution && echo "=== CAPTURES ===" && ls -la attribution/captures 2>&1
=== TOP LEVEL ===
total 332
drwxrwxr-x  17 greenknight greenknight  4096 Nov 27 15:44 .
drwx------ 105 greenknight greenknight 20480 Nov 25 17:32 ..
drwxrwxr-x   2 greenknight greenknight  4096 Nov 25 12:44 $COMMANDCODE_SCRATCHPAD
drwxrwxr-x   9 greenknight greenknight 16384 Nov 27 17:26 attribution
drwxrwxr-x   2 greenknight greenknight  4096 Nov 23 15:14 briefs
drwxrwxr-x   4 greenknight greenknight  4096 Nov 25 20:56 charges
-rw-rw-r--   1 greenknight greenknight  3034 Nov 23 08:36 CHARTER.md
drwxrwxr-x   3 greenknight greenknight  4096 Nov 23 09:48 .commandcode
-rw-rw-r--   1 greenknight greenknight  3215 Nov 25 20:25 DATA-MAP.md
drwxrwxr-x   3 greenknight greenknight 12288 Nov 24 15:30 deliverables
drwxrwxr-x   5 greenknight greenknight  4096 Nov 24 15:30 dossier-2e
drwxrwxr-x   8 greenknight greenknight  4096 Nov 27 18:04 .git
-rw-rw-r--   1 greenknight greenknight  5885 Nov 23 16:04 HANDOFF-2026-11-23-WARD44-MODEL.md
-rw-rw-r--   1 greenknight greenknight  6423 Nov 24 13:41 HANDOFF-2026-11-24-DOSSIER-2E.md
-rw-rw-r--   1 greenknight greenknight  3951 Nov 27 11:35 .hermes-cache-scratch-OPEN-CHARGES-view.md
-rw-rw-r--   1 greenknight greenknight  5272 Nov 24 19:06 JOURNAL-2026-11-25-ATTRIBUTION-WAVE.md
-rw-rw-r--   1 greenknight greenknight 78092 Nov 27 17:59 ledger.md
drwxrwxr-x   2 greenknight greenknight 20480 Nov 26 23:41 logs
drwxrwxr-x   2 greenknight greenknight  4096 Nov 23 14:47 manifests
drwxrwxr-x   2 greenknight greenknight 12288 Nov 23 15:25 maps
-rw-rw-r--   1 greenknight greenknight 14006 Nov 25 16:08 PROGRESS-2026-11-25-ATTRIBUTION-WAVE.md
drwxrwxr-x  11 greenknight greenknight  4096 Nov 23 15:14 raw
drwxrwxr-x  10 greenknight greenknight  4096 Nov 23 10:22 scratch-quarantine-S1S2
drwxrwxr-x   2 greenknight greenknight  4096 Nov 23 15:18 tables
drwxrwxr-x   6 greenknight greenknight  4096 Nov 23 10:22 verified
=== ATTRIBUTION ===
total 5128
drwxrwxr-x  9 greenknight greenknight   16384 Nov 27 17:26 .
drwxrwxr-x 17 greenknight greenknight    4096 Nov 27 15:44 ..
drwxrwxr-x 33 greenknight greenknight   12288 Nov 27 17:33 analysis
drwxrwxr-x  2 greenknight greenknight    4096 Nov 24 17:57 behavior
drwxrwxr-x 17 greenknight greenknight   20480 Nov 27 17:53 captures
-rw-rw-r--  1 greenknight greenknight    9432 Nov 24 16:53 CHARGE-ATTR-APPEAL-BEHAVIOR-v1.md
-rw-rw-r--  1 greenknight greenknight   11216 Nov 24 17:16 CHARGE-ATTR-APPEAL-BEHAVIOR-v2.md
-rw-rw-r--  1 greenknight greenknight    7096 Nov 27 12:54 CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1.md
-rw-rw-r--  1 greenknight greenknight    5939 Nov 25 20:25 CHARGE-ATTR-BLUERAVEN-v1.md
-rw-rw-r--  1 greenknight greenknight    2923 Nov 27 11:28 CHARGE-ATTR-C1-CRIME-PANEL-v1.md
-rw-rw-r--  1 greenknight greenknight    9197 Nov 25 20:25 CHARGE-ATTR-CLARK3839-SERVICETODONATION-v1.md
-rw-rw-r--  1 greenknight greenknight    6015 Nov 24 23:41 CHARGE-ATTR-CLARK-CHARACTERISTICS-v1.md
-rw-rw-r--  1 greenknight greenknight    3420 Nov 27 11:24 CHARGE-ATTR-D1-DISTRICT-BOUNDARIES-v1.md
-rw-rw-r--  1 greenknight greenknight    7582 Nov 24 20:05 CHARGE-ATTR-E1-CAPTURE-v1.md
-rw-rw-r--  1 greenknight greenknight    3290 Nov 27 11:28 CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1.md
-rw-rw-r--  1 greenknight greenknight    4091 Nov 25 23:40 CHARGE-ATTR-GIVING-TIMELINE-v1.md
-rw-rw-r--  1 greenknight greenknight    2590 Nov 27 11:28 CHARGE-ATTR-L1-LANDMARK-DISTRICTS-v1.md
-rw-rw-r--  1 greenknight greenknight    2628 Nov 27 11:28 CHARGE-ATTR-M1-ALDERMANIC-INFRASTRUCTURE-v1.md
-rw-rw-r--  1 greenknight greenknight    9134 Nov 27 09:56 CHARGE-ATTR-N1-NARRATIVE-SKELETON-v1.md
-rw-rw-r--  1 greenknight greenknight   10277 Nov 27 09:22 CHARGE-ATTR-N2-CORRIDOR-JOIN-v1.md
-rw-rw-r--  1 greenknight greenknight    5149 Nov 27 09:08 CHARGE-ATTR-N3-CORRIDOR-BASELINE-CAPTURE-v1.md
-rw-rw-r--  1 greenknight greenknight   10603 Nov 27 12:54 CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md
-rw-rw-r--  1 greenknight greenknight    2697 Nov 27 11:28 CHARGE-ATTR-O1-AMENITY-GEOMETRY-v1.md
-rw-rw-r--  1 greenknight greenknight    2647 Nov 27 11:28 CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1.md
-rw-rw-r--  1 greenknight greenknight    6105 Nov 27 10:19 CHARGE-ATTR-R1-RENT-READOUT-v1.md
-rw-rw-r--  1 greenknight greenknight    5003 Nov 24 18:09 CHARGE-ATTR-SCOUT-v1.md
-rw-rw-r--  1 greenknight greenknight   11458 Nov 25 23:40 CHARGE-ATTR-SERVICETOGIVE-SWEEP-v1.md
-rw-rw-r--  1 greenknight greenknight   10262 Nov 26 23:40 CHARGE-ATTR-T13DC-DEEDCHAIN-v1.md
-rw-rw-r--  1 greenknight greenknight   10832 Nov 26 21:22 CHARGE-ATTR-T13D-DEEDS-v1.md
-rw-rw-r--  1 greenknight greenknight    4621 Nov 25 20:25 CHARGE-ATTR-T13-DEMOLITION-v1.md
-rw-rw-r--  1 greenknight greenknight    9485 Nov 27 07:47 CHARGE-ATTR-T13F2-FLIPPERS-v1.md
-rw-rw-r--  1 greenknight greenknight    4934 Nov 26 15:30 CHARGE-ATTR-T13F-FOLD-v1.md
-rw-rw-r--  1 greenknight greenknight    4253 Nov 26 16:40 CHARGE-ATTR-T13G-ASOFSITUS-v1.md
-rw-rw-r--  1 greenknight greenknight    4591 Nov 26 16:40 CHARGE-ATTR-T13L-LAG-v1.md
-rw-rw-r--  1 greenknight greenknight    6109 Nov 26 16:02 CHARGE-ATTR-T13M-MEMO-v1.md
-rw-rw-r--  1 greenknight greenknight    4026 Nov 26 16:40 CHARGE-ATTR-T13N-OWNERSHIP-v1.md
-rw-rw-r--  1 greenknight greenknight    7122 Nov 26 14:44 CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
-rw-rw-r--  1 greenknight greenknight    7185 Nov 27 12:55 CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1.md
-rw-rw-r--  1 greenknight greenknight   11875 Nov 24 21:10 CHARGE-ATTR-TARGETED-CLARK-v1.md
-rw-rw-r--  1 greenknight greenknight    6773 Nov 25 20:25 CHARGE-ATTR-TIER1-WAVE-v1.md
-rw-rw-r--  1 greenknight greenknight    5552 Nov 25 20:25 CHARGE-ATTR-TIER2-WAVE-v1.md
-rw-rw-r--  1 greenknight greenknight    6592 Nov 24 20:45 CHARGE-ATTR-TOP20-REDUCTIONS-v1.md
-rw-rw-r--  1 greenknight greenknight    8420 Nov 24 23:59 CHARGE-ATTR-TOP20-REDUCTIONS-v2.md
-rw-rw-r--  1 greenknight greenknight    5221 Nov 27 10:19 CHARGE-ATTR-V1-COMMVAL-TAX-BASIS-v1.md
-rw-rw-r--  1 greenknight greenknight    3412 Nov 27 11:24 CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1.md
-rw-rw-r--  1 greenknight greenknight    3858 Nov 27 11:24 CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
-rw-rw-r--  1 greenknight greenknight    2743 Nov 27 11:28 CHARGE-ATTR-X1-TAX-DELINQUENCY-CAPTURE-v1.md
-rw-rw-r--  1 greenknight greenknight    4959 Nov 27 14:25 CHARGE-ATTR-Z1-ZONING-v1.md
-rw-rw-r--  1 greenknight greenknight   14897 Nov 27 15:19 CHARGE-ATTR-Z2-PROBE-POLICY-TIMELINE-v1.md
-rw-rw-r--  1 greenknight greenknight   19424 Nov 27 16:33 CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1.md
-rw-rw-r--  1 greenknight greenknight    5132 Nov 27 17:26 CHARGE-ATTR-Z4-POLICY-TIMELINE-ASSEMBLY-v1.md
-rw-rw-r--  1 greenknight greenknight    3415 Nov 24 16:33 close-packaging.md
-rw-rw-r--  1 greenknight greenknight    1778 Nov 24 17:45 DISPATCH-ATTR-SCOUT-v1.md
drwxrwxr-x  2 greenknight greenknight    4096 Nov 27 09:58 memos
drwxrwxr-x  2 greenknight greenknight    4096 Nov 25 19:04 notes
-rw-rw-r--  1 greenknight greenknight    4971 Nov 27 17:26 OPEN-CHARGES.md
-rw-rw-r--  1 greenknight greenknight    4953 Nov 24 18:09 RETRIEVAL-SCOUT-TODO.md
drwxrwxr-x  2 greenknight greenknight   16384 Nov 27 16:33 reviews
drwxrwxr-x  3 greenknight greenknight    4096 Nov 25 12:53 scout
-rw-rw-r--  1 greenknight greenknight    8455 Nov 24 16:16 SHELL-LINK-TACTICS.md
-rw-rw-r--  1 greenknight greenknight    2337 Nov 25 20:25 TOKEN-COST-PINS.md
-rw-rw-r--  1 greenknight greenknight 4286959 Nov 24 16:31 ward44-ownership-reference.xlsx
=== CAPTURES ===
total 105504
drwxrwxr-x 17 greenknight greenknight    20480 Nov 27 17:53 .
drwxrwxr-x  9 greenknight greenknight    16384 Nov 27 17:26 ..
drwxrwxr-x  2 greenknight greenknight     4096 Nov 26 15:21 assessor-parcel-addresses-v1
drwxrwxr-x  5 greenknight greenknight     4096 Nov 27 17:57 building-footprints-v1
-rw-rw-r--  1 greenknight greenknight     5200 Nov 25 11:42 CHARGE-ATTR-CAP-D2-EXTRACT-v1.md
-rw-rw-r--  1 greenknight greenknight     5766 Nov 25 08:20 CHARGE-ATTR-CAP-E11-FEEDS-v1.md
-rw-rw-r--  1 greenknight greenknight     5552 Nov 25 12:39 CHARGE-ATTR-CAP-E13E14-CHAR-v1.md
-rw-rw-r--  1 greenknight greenknight     4258 Nov 25 13:20 CHARGE-ATTR-CAP-E15-VIOLATIONS-v1.md
-rw-rw-r--  1 greenknight greenknight     6972 Nov 25 07:46 CHARGE-ATTR-CAP-E1-MAILING-v1.md
-rw-rw-r--  1 greenknight greenknight     9454 Nov 25 07:52 CHARGE-ATTR-CAP-E1-MAILING-v2.md
-rw-rw-r--  1 greenknight greenknight     5197 Nov 25 08:17 CHARGE-ATTR-CAP-E2-LOBBYIST-v1.md
-rw-rw-r--  1 greenknight greenknight     7008 Nov 25 08:37 CHARGE-ATTR-CAP-E3-LICENSES-v1.md
-rw-rw-r--  1 greenknight greenknight     6574 Nov 25 09:16 CHARGE-ATTR-CAP-E5-PERMITS-v1.md
-rw-rw-r--  1 greenknight greenknight     8055 Nov 25 08:33 CHARGE-ATTR-CAP-E6E7-ELMS-v1.md
-rw-rw-r--  1 greenknight greenknight     5836 Nov 25 10:58 CHARGE-ATTR-CAP-E8-CRS-TOPCLUSTERS-v1.md
-rw-rw-r--  1 greenknight greenknight     4711 Nov 25 09:27 CHARGE-ATTR-CAP-GEOCACHE-v1.md
-rw-rw-r--  1 greenknight greenknight     5811 Nov 25 10:49 CHARGE-ATTR-CAP-ISBE-FINANCE-v1.md
-rw-rw-r--  1 greenknight greenknight     4051 Nov 25 09:24 CHARGE-ATTR-CAP-LOB-CLIENTS-v1.md
-rw-rw-r--  1 greenknight greenknight     4537 Nov 25 09:27 CHARGE-ATTR-CAP-TIF-PDFS-v1.md
drwxrwxr-x  3 greenknight greenknight   118784 Nov 27 10:47 crs-deeds-corridor-baseline-v1
drwxrwxr-x  3 greenknight greenknight   241664 Nov 26 22:48 crs-deeds-wrecking-v1
-rw-rw-r--  1 greenknight greenknight      942 Nov 25 11:04 crs-source-manifest.csv
drwxrwxr-x  2 greenknight greenknight    36864 Nov 25 11:00 crs-topclusters
-rw-rw-r--  1 greenknight greenknight    13771 Nov 25 11:04 crs-topclusters-close.md
-rw-rw-r--  1 greenknight greenknight    44261 Nov 25 11:00 crs-topclusters-summary.csv
-rw-rw-r--  1 greenknight greenknight   422229 Nov 25 08:28 e11-blockclub-feed.xml
-rw-rw-r--  1 greenknight greenknight     4028 Nov 25 08:31 e11-close.md
-rw-rw-r--  1 greenknight greenknight    30575 Nov 25 08:29 e11-connectcre-feed.xml
-rw-rw-r--  1 greenknight greenknight    20378 Nov 25 08:30 e11-feed-entries.csv
-rw-rw-r--  1 greenknight greenknight      985 Nov 25 08:31 e11-source-manifest.csv
-rw-rw-r--  1 greenknight greenknight   624643 Nov 25 08:28 e11-suntimes-feed.xml
-rw-rw-r--  1 greenknight greenknight     2121 Nov 25 12:53 e13e14-chunk-log.csv
-rw-rw-r--  1 greenknight greenknight   474069 Nov 25 12:54 e13e14-close.md
-rw-rw-r--  1 greenknight greenknight     2197 Nov 25 12:54 e13e14-source-manifest.csv
-rw-rw-r--  1 greenknight greenknight 31172663 Nov 25 12:54 e13-reschar-ward-universe.csv
-rw-rw-r--  1 greenknight greenknight   547388 Nov 25 12:54 e14-commval-ward-universe.csv
-rw-rw-r--  1 greenknight greenknight    16910 Nov 25 13:25 e15-close.md
-rw-rw-r--  1 greenknight greenknight  4015519 Nov 25 13:24 e15-ordinance-violations-ward44.csv
-rw-rw-r--  1 greenknight greenknight      923 Nov 25 13:25 e15-source-manifest.csv
-rw-rw-r--  1 greenknight greenknight      756 Nov 25 08:07 e1-chunk-log.csv
-rw-rw-r--  1 greenknight greenknight     4216 Nov 25 08:08 e1-close.md
-rw-rw-r--  1 greenknight greenknight 47046313 Nov 25 08:07 e1-mailing-address-supplement.csv
-rw-rw-r--  1 greenknight greenknight      805 Nov 25 08:08 e1-source-manifest.csv
-rw-rw-r--  1 greenknight greenknight     3384 Nov 25 08:34 e2-close.md
-rw-rw-r--  1 greenknight greenknight  1639491 Nov 25 08:31 e2-lobbyist-contributions.csv
-rw-rw-r--  1 greenknight greenknight      636 Nov 25 08:33 e2-source-manifest.csv
-rw-rw-r--  1 greenknight greenknight   442913 Nov 25 08:42 e3-business-licenses-ward44.csv
-rw-rw-r--  1 greenknight greenknight     2818 Nov 25 08:43 e3-close.md
-rw-rw-r--  1 greenknight greenknight      924 Nov 25 08:43 e3-source-manifest.csv
-rw-rw-r--  1 greenknight greenknight     6220 Nov 25 09:21 e5-close.md
-rw-rw-r--  1 greenknight greenknight  9008797 Nov 25 09:20 e5-permits-ward44.csv
-rw-rw-r--  1 greenknight greenknight     1668 Nov 25 09:21 e5-source-manifest.csv
-rw-rw-r--  1 greenknight greenknight   186754 Nov 25 08:50 e6-attachment-links.csv
drwxrwxr-x  2 greenknight greenknight    45056 Nov 25 08:50 e6-details
-rw-rw-r--  1 greenknight greenknight    31034 Nov 25 08:50 .e6e7-census.json
-rw-rw-r--  1 greenknight greenknight    33615 Nov 25 08:55 e6e7-close.md
-rw-rw-r--  1 greenknight greenknight     2609 Nov 25 08:51 e6e7-source-manifest.csv
-rw-rw-r--  1 greenknight greenknight     4777 Nov 25 08:43 .e6-recordnumbers.json
-rw-rw-r--  1 greenknight greenknight    80552 Nov 25 08:43 e6-redev-agreements.csv
-rw-rw-r--  1 greenknight greenknight   437230 Nov 25 08:43 e6-redev-agreements-list.json
-rw-rw-r--  1 greenknight greenknight  3699932 Nov 25 08:44 e7-bodies.json
-rw-rw-r--  1 greenknight greenknight    27542 Nov 25 08:43 e7-matters-filed.csv
-rw-rw-r--  1 greenknight greenknight   155463 Nov 25 08:43 e7-matters-filed.json
-rw-rw-r--  1 greenknight greenknight    80234 Nov 25 08:43 e7-matters-sponsored.csv
-rw-rw-r--  1 greenknight greenknight   440519 Nov 25 08:43 e7-matters-sponsored.json
-rw-rw-r--  1 greenknight greenknight    80680 Nov 25 08:43 e7-persons.json
-rw-rw-r--  1 greenknight greenknight   244860 Nov 25 08:43 e7-zoning-docket.csv
-rw-rw-r--  1 greenknight greenknight  1352901 Nov 25 08:43 e7-zoning-docket.json
-rw-rw-r--  1 greenknight greenknight     9480 Nov 25 11:10 geocache-close.md
-rw-rw-r--  1 greenknight greenknight   751059 Nov 25 11:09 geocache-cluster-addresses.csv
-rw-rw-r--  1 greenknight greenknight      958 Nov 25 11:09 geocache-source-manifest.csv
-rw-rw-r--  1 greenknight greenknight    12764 Nov 25 11:09 geocache-unmatched.csv
-rw-rw-r--  1 greenknight greenknight    14392 Nov 25 11:04 isbe-close.md
-rw-rw-r--  1 greenknight greenknight     3796 Nov 25 10:55 isbe-committee-roster.csv
drwxrwxr-x  2 greenknight greenknight     4096 Nov 25 21:10 isbe-county-permits-v2
-rw-rw-r--  1 greenknight greenknight      214 Nov 25 11:59 isbe-d2-18257-contributors.csv
-rw-rw-r--  1 greenknight greenknight    54734 Nov 25 11:59 isbe-d2-38699-contributors.csv
-rw-rw-r--  1 greenknight greenknight    14473 Nov 25 12:00 isbe-d2-close.md
-rw-rw-r--  1 greenknight greenknight     2466 Nov 25 11:59 isbe-d2-extract-census.csv
drwxrwxr-x  4 greenknight greenknight     4096 Nov 25 21:11 isbe-d2-receipts-v2
drwxrwxr-x  2 greenknight greenknight     4096 Nov 25 11:37 isbe-d2-text
-rw-rw-r--  1 greenknight greenknight   106530 Nov 25 11:01 isbe-filing-index.csv
drwxrwxr-x  2 greenknight greenknight     4096 Nov 25 11:01 isbe-filings
-rw-rw-r--  1 greenknight greenknight     1959 Nov 25 11:59 isbe-source-manifest.csv
-rw-rw-r--  1 greenknight greenknight     3786 Nov 25 10:56 lob-clients-close.md
-rw-rw-r--  1 greenknight greenknight  3175144 Nov 25 10:55 lob-clients-full.csv
-rw-rw-r--  1 greenknight greenknight      440 Nov 25 10:56 lob-clients-source-manifest.csv
-rw-rw-r--  1 greenknight greenknight       30 Nov 25 08:51 .manifest-check.json
drwxrwxr-x  2 greenknight greenknight     4096 Nov 27 17:40 parcel-geometry-v1
drwxrwxr-x  2 greenknight greenknight     4096 Nov 25 10:44 tif-pdfs
-rw-rw-r--  1 greenknight greenknight     8190 Nov 25 10:44 tif-pdfs-close.md
-rw-rw-r--  1 greenknight greenknight       50 Nov 25 10:44 tif-pdfs-pins.csv
-rw-rw-r--  1 greenknight greenknight      661 Nov 25 10:44 tifpdfs-source-manifest.csv
drwxrwxr-x  2 greenknight greenknight     4096 Nov 25 10:44 tif-pdfs-text
drwxrwxr-x  3 greenknight greenknight     4096 Nov 27 15:44 z2-policy-probe
drwxrwxr-x  4 greenknight greenknight     4096 Nov 27 16:42 z3-elms-timeline-v1
[0m
[0m• [0mFind PINS 1-7 and metering conventions[90m Explore Agent[0m
[0m• [0mFind probe/chunk-log/manifest conventions[90m Explore Agent[0m
[0m• [0mFind D1 majority-area and geo conventions[90m Explore Agent[0m
Let me research the repo conventions via parallel explore agents, then read the specific reference files they identify.
[0m✓ [0mFind PINS 1-7 and metering conventions[90m Explore Agent[0m
[0m✓ [0mFind probe/chunk-log/manifest conventions[90m Explore Agent[0m
[0m✓ [0mFind D1 majority-area and geo conventions[90m Explore Agent[0m
Now let me check tooling, session cost measurement, and the Z1 dispatch log context before acting.
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== PYTHON LIBS ===" && python3 -c "import sys; print(sys.version); import shapely; print('shapely', shapely.__version__); import pyproj; print('pyproj', pyproj.__version__)" 2>&1; echo "=== CURL ===" && curl --version 2>&1 | head -1; echo "=== SESSION/COST ARTIFACTS ===" && ls -la /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/ 2>&1 | head -30; echo "=== OPENCODE DB/STATE ===" && find /home/greenknight/.local/share /home/greenknight/.config/opencode /home/greenknight/.opencode -maxdepth 3 -type f 2>/dev/null | head -40
=== PYTHON LIBS ===
3.13.13 | packaged by Anaconda, Inc. | (main, Apr 14 2026, 06:19:41) [GCC 14.3.0]
shapely 2.2.0
pyproj 3.8.0
=== CURL ===
curl 8.5.0 (x86_64-pc-linux-gnu) libcurl/8.5.0 OpenSSL/3.0.13 zlib/1.3 brotli/1.1.0 zstd/1.5.5 libidn2/2.3.7 libpsl/0.21.2 (+libidn2/2.3.7) libssh/0.10.6/openssl/zlib nghttp2/1.59.0 librtmp/2.3 OpenLDAP/2.6.10
=== SESSION/COST ARTIFACTS ===
total 72588
drwxrwxr-x   2 greenknight greenknight  114688 Nov 27 16:18 .
drwxrwxr-x 102 greenknight greenknight   24576 Nov 25 17:32 ..
-rw-rw-r--   1 greenknight greenknight     338 Nov 25 09:16 00702d3c-f1ee-4ea7-8368-5e65daacb79d.checkpoints.jsonl
-rw-rw-r--   1 greenknight greenknight  337845 Nov 25 09:16 00702d3c-f1ee-4ea7-8368-5e65daacb79d.jsonl
-rw-rw-r--   1 greenknight greenknight     447 Nov 25 09:16 00702d3c-f1ee-4ea7-8368-5e65daacb79d.meta.json
-rw-rw-r--   1 greenknight greenknight     657 Nov 24 21:15 00bb372f-1bed-4e5c-98bc-7cbd2ba3f552.checkpoints.jsonl
-rw-rw-r--   1 greenknight greenknight  213405 Nov 24 21:17 00bb372f-1bed-4e5c-98bc-7cbd2ba3f552.jsonl
-rw-rw-r--   1 greenknight greenknight     502 Nov 24 21:17 00bb372f-1bed-4e5c-98bc-7cbd2ba3f552.meta.json
-rw-rw-r--   1 greenknight greenknight     477 Nov 25 15:47 00f6fae0-161b-4bf9-a7b4-cd5cba956087.checkpoints.jsonl
-rw-rw-r--   1 greenknight greenknight  602786 Nov 25 15:49 00f6fae0-161b-4bf9-a7b4-cd5cba956087.jsonl
-rw-rw-r--   1 greenknight greenknight     447 Nov 25 15:48 00f6fae0-161b-4bf9-a7b4-cd5cba956087.meta.json
-rw-rw-r--   1 greenknight greenknight     569 Nov 27 12:15 034f31ce-158b-4182-8a77-0a249afb690c.checkpoints.jsonl
-rw-rw-r--   1 greenknight greenknight  296782 Nov 27 12:15 034f31ce-158b-4182-8a77-0a249afb690c.jsonl
-rw-rw-r--   1 greenknight greenknight     447 Nov 27 12:15 034f31ce-158b-4182-8a77-0a249afb690c.meta.json
-rw-rw-r--   1 greenknight greenknight     460 Nov 25 10:50 04e31598-797e-4e5a-9462-eae29dab9134.checkpoints.jsonl
-rw-rw-r--   1 greenknight greenknight  282254 Nov 25 10:54 04e31598-797e-4e5a-9462-eae29dab9134.jsonl
-rw-rw-r--   1 greenknight greenknight     447 Nov 25 10:54 04e31598-797e-4e5a-9462-eae29dab9134.meta.json
-rw-rw-r--   1 greenknight greenknight     701 Nov 27 09:59 050fec18-7e80-45be-80fd-47e39510b1d7.checkpoints.jsonl
-rw-rw-r--   1 greenknight greenknight  235112 Nov 27 09:59 050fec18-7e80-45be-80fd-47e39510b1d7.jsonl
-rw-rw-r--   1 greenknight greenknight     447 Nov 27 09:59 050fec18-7e80-45be-80fd-47e39510b1d7.meta.json
-rw-rw-r--   1 greenknight greenknight     999 Nov 23 11:41 0519abbc-45c2-4214-991d-611067fd0723.checkpoints.jsonl
-rw-rw-r--   1 greenknight greenknight  371735 Nov 23 11:42 0519abbc-45c2-4214-991d-611067fd0723.jsonl
-rw-rw-r--   1 greenknight greenknight     447 Nov 23 11:42 0519abbc-45c2-4214-991d-611067fd0723.meta.json
-rw-rw-r--   1 greenknight greenknight     497 Nov 24 17:54 061501c9-a4e2-43b2-a5e7-56c2fc85041a.checkpoints.jsonl
-rw-rw-r--   1 greenknight greenknight  308084 Nov 24 17:57 061501c9-a4e2-43b2-a5e7-56c2fc85041a.jsonl
-rw-rw-r--   1 greenknight greenknight     447 Nov 24 17:57 061501c9-a4e2-43b2-a5e7-56c2fc85041a.meta.json
-rw-rw-r--   1 greenknight greenknight     312 Nov 24 16:53 06aa1d4e-a099-4115-877c-599635537b69.checkpoints.jsonl
-rw-rw-r--   1 greenknight greenknight  437526 Nov 24 17:06 06aa1d4e-a099-4115-877c-599635537b69.jsonl
-rw-rw-r--   1 greenknight greenknight     447 Nov 24 17:05 06aa1d4e-a099-4115-877c-599635537b69.meta.json
=== OPENCODE DB/STATE ===
/home/greenknight/.local/share/Trash/files/bridge_profile_loader.py
/home/greenknight/.local/share/Trash/files/magic-and-the-will-to-science-a-political-anthropology-of-liminal-technicality-1nbsped-1032457368-9781032457369_compress.pdf
/home/greenknight/.local/share/Trash/files/generate_planetary_csvs_transformers.3.py
/home/greenknight/.local/share/Trash/files/venus_neutral_instruct.csv
/home/greenknight/.local/share/Trash/files/Monstare_v6_Cosmotechnic_Design_Memo_Outline.txt
/home/greenknight/.local/share/Trash/files/generate_planetary_csvs_transformers.2.py
/home/greenknight/.local/share/Trash/files/jupiter.yaml
/home/greenknight/.local/share/Trash/files/generate_ven06_small_scale.py
/home/greenknight/.local/share/Trash/files/generate_planetary_csvs_transformers.py
/home/greenknight/.local/share/Trash/files/magic-and-the-will-to-science_MISC-COPY.pdf
/home/greenknight/.local/share/Trash/files/QuestioningTechnologypreface.pdf
/home/greenknight/.local/share/Trash/files/jupiter(1).yaml
/home/greenknight/.local/share/Trash/files/pdfcoffee.com_art-and-cosmotechnics-pdf-free.pdf
/home/greenknight/.local/share/Trash/files/frobt-12-1532693-1.pdf
/home/greenknight/.local/share/Trash/files/Untitled.base
/home/greenknight/.local/share/Trash/files/jupiter.2.yaml
/home/greenknight/.local/share/Trash/files/deploy_venus_steering.py
/home/greenknight/.local/share/Trash/files/moon.yaml
/home/greenknight/.local/share/Trash/files/deploy_venus_steering.2.py
/home/greenknight/.local/share/Trash/files/venus_pos_instruct.csv
/home/greenknight/.local/share/Trash/files/A Categorical Atlas of parameter efficient finetuning.pdf
/home/greenknight/.local/share/Trash/files/chat_hermes_transformers.py
/home/greenknight/.local/share/Trash/files/1-14.pdf
/home/greenknight/.local/share/Trash/files/religions-17-00138.pdf
/home/greenknight/.local/share/Trash/info/NoMachine.trashinfo
/home/greenknight/.local/share/Trash/info/magic-and-the-will-to-science-a-political-anthropology-of-liminal-technicality-1nbsped-1032457368-9781032457369_compress.pdf.trashinfo
/home/greenknight/.local/share/Trash/info/generate_ven06_small_scale.py.trashinfo
/home/greenknight/.local/share/Trash/info/bridge_profile_loader.py.trashinfo
/home/greenknight/.local/share/Trash/info/jupiter(1).yaml.trashinfo
/home/greenknight/.local/share/Trash/info/magic-and-the-will-to-science_MISC-COPY.pdf.trashinfo
/home/greenknight/.local/share/Trash/info/A Categorical Atlas of parameter efficient finetuning.pdf.trashinfo
/home/greenknight/.local/share/Trash/info/pdfcoffee.com_art-and-cosmotechnics-pdf-free.pdf.trashinfo
/home/greenknight/.local/share/Trash/info/venus_neutral_instruct.csv.trashinfo
/home/greenknight/.local/share/Trash/info/frobt-12-1532693-1.pdf.trashinfo
/home/greenknight/.local/share/Trash/info/jupiter.yaml.trashinfo
/home/greenknight/.local/share/Trash/info/religions-17-00138.pdf.trashinfo
/home/greenknight/.local/share/Trash/info/generate_planetary_csvs_transformers.3.py.trashinfo
/home/greenknight/.local/share/Trash/info/jupiter.2.yaml.trashinfo
/home/greenknight/.local/share/Trash/info/Untitled.base.trashinfo
/home/greenknight/.local/share/Trash/info/generate_planetary_csvs_transformers.2.py.trashinfo
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== log-Z1-oc.md size/head ===" && wc -l charges/_dispatch/log-Z1-oc.md 2>&1 && printf '%s\n' "--- first 60 ---" && sed -n '1,60p' charges/_dispatch/log-Z1-oc.md 2>&1; echo "=== cost measurement method in B1 log ===" && grep -n -i " usage.costUsd\|session.cost\|opencode DB\|sqlite\|measure" charges/_dispatch/log-B1-oc.md 2>&1 | head -20
=== log-Z1-oc.md size/head ===
309 charges/_dispatch/log-Z1-oc.md
--- first 60 ---
[0m
> build · tencent/hy4-flash
[0m
[0m$ [0msha256sum /home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z1-ZONING-v1.md && printf '%s\n' "$(sha256sum /home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z1-ZONING-v1.md | cut -c1-16)"
9370b61ab5e91fa74f7bde517d425c88afe6d582769ddfe27af75407402a4ba0  /home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z1-ZONING-v1.md
9370b61ab5e91fa7
[0m
SHA16 pin matches (`9370b61ab5e91fa7`). Reading the full charge now.
[0m→ [0mRead attribution/CHARGE-ATTR-Z1-ZONING-v1.md
SHA16 pin verified. Now verifying all frozen-input shas first, and exploring the stage structure in parallel.
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== FROZEN INPUT SHAS ===" && sha256sum verified/stage-1/M4-ward44-boundary.geojson attribution/analysis/n2-corridor/n2-corridor-axis.csv attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv 2>&1
=== FROZEN INPUT SHAS ===
cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56  verified/stage-1/M4-ward44-boundary.geojson
bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79  attribution/analysis/n2-corridor/n2-corridor-axis.csv
95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b  attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
[0m
[0m# [0mTodos
[✓] Verify charge sha16/sha256 and all frozen-input shas (STOP on mismatch)
[•] Explore repo conventions: stage path, ledger, wave-manifest, PINS 1-7, R-B3, probe/chunk-log patterns, cost metering
[ ] Source probe: resolve route/host/dataset/format/size/license/join-field/sample/sha256; write byte-stable z1-source-probe.md FIRST (before bulk)
[ ] Bulk capture: ward-clipped current zoning polygons -> z1-zoning-ward44.geojson; chunk-log.csv per fetch
[ ] Compute district-class census (area share + PIN-count share, majority-area, ambiguous-slivers) on declared grains
[ ] Build z1-pd-parcels.csv (PD parcels by PIN, corridor-tagged, majority-area containment)
[ ] Determinism: rebuild derived CSVs to byte-identical sha; verify parent artifacts unchanged
[ ] Write close skeleton first, marker last; metering lines + measured usage.costUsd; ledger.md row; wave-manifest rows
[ ] Final reconcile and reply DONE-Z1
[0m
All three frozen-input shas match. Setting up the work plan.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== TOP LEVEL ===" && ls -la && echo "=== ATTRIBUTION ===" && ls -la attribution && echo "=== CAPTURES ===" && ls -la attribution/captures 2>&1
=== TOP LEVEL ===
total 332
drwxrwxr-x  17 greenknight greenknight  4096 Nov 27 15:44 .
drwx------ 105 greenknight greenknight 20480 Nov 25 17:32 ..
drwxrwxr-x   2 greenknight greenknight  4096 Nov 25 12:44 $COMMANDCODE_SCRATCHPAD
drwxrwxr-x   9 greenknight greenknight 16384 Nov 27 17:26 attribution
drwxrwxr-x   2 greenknight greenknight  4096 Nov 23 15:14 briefs
drwxrwxr-x   4 greenknight greenknight  4096 Nov 25 20:56 charges
-rw-rw-r--   1 greenknight greenknight  3034 Nov 23 08:36 CHARTER.md
drwxrwxr-x   3 greenknight greenknight  4096 Nov 23 09:48 .commandcode
-rw-rw-r--   1 greenknight greenknight  3215 Nov 25 20:25 DATA-MAP.md
drwxrwxr-x   3 greenknight greenknight 12288 Nov 24 15:30 deliverables
drwxrwxr-x   5 greenknight greenknight  4096 Nov 24 15:30 dossier-2e
drwxrwxr-x   8 greenknight greenknight  4096 Nov 27 18:04 .git
-rw-rw-r--   1 greenknight greenknight  5885 Nov 23 16:04 HANDOFF-2026-11-23-WARD44-MODEL.md
-rw-rw-r--   1 greenknight greenknight  6423 Nov 24 13:41 HANDOFF-2026-11-24-DOSSIER-2E.md
-rw-rw-r--   1 greenknight greenknight  3951 Nov 27 11:35 .hermes-cache-scratch-OPEN-CHARGES-view.md
-rw-rw-r--   1 greenknight greenknight  5272 Nov 24 19:06 JOURNAL-2026-11-25-ATTRIBUTION-WAVE.md
-rw-rw-r--   1 greenknight greenknight 78092 Nov 27 17:59 ledger.md
drwxrwxr-x   2 greenknight greenknight 20480 Nov 26 23:41 logs
drwxrwxr-x   2 greenknight greenknight  4096 Nov 23 14:47 manifests
drwxrwxr-x   2 greenknight greenknight 12288 Nov 23 15:25 maps
-rw-rw-r--   1 greenknight greenknight 14006 Nov 25 16:08 PROGRESS-2026-11-25-ATTRIBUTION-WAVE.md
drwxrwxr-x  11 greenknight greenknight  4096 Nov 23 15:14 raw
drwxrwxr-x  10 greenknight greenknight  4096 Nov 23 10:22 scratch-quarantine-S1S2
drwxrwxr-x   2 greenknight greenknight  4096 Nov 23 15:18 tables
drwxrwxr-x   6 greenknight greenknight  4096 Nov 23 10:22 verified
=== ATTRIBUTION ===
total 5128
drwxrwxr-x  9 greenknight greenknight   16384 Nov 27 17:26 .
=== cost measurement method in B1 log ===
343:[ ] Write close skeleton-first marker-last with metering + usage.costUsd
956:echo "=== opencode DB ==="
959:sqlite3 ~/.local/share/opencode/opencode.db ".tables" 2>&1
961:sqlite3 ~/.local/share/opencode/opencode.db "PRAGMA table_info(session);" 2>&1
963:sqlite3 ~/.local/share/opencode/opencode.db "SELECT id,title,cost FROM session ORDER BY rowid DESC LIMIT 8;" 2>&1
964:=== opencode DB ===
1028:All parents byte-unchanged (7/7 OK). Now measuring session cost and metering.
1029:[0m$ [0msqlite3 ~/.local/share/opencode/opencode.db "SELECT id,title,model,cost,tokens_input,tokens_output,tokens_reasoning,tokens_cache_read,tokens_cache_write,time_created FROM session WHERE title='Seat B1 Building Footprints Execution Brief';"
1032:[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/building-footprints-v1 && sha256sum b1-source-probe.md b1-footprints-ward44.geojson b1-footprint-by-pin.csv b1-density-by-corridor.csv chunk-log.csv build_b1.py verify_b1.py fetch_b1.py bulk_fetch.py probe_fetch.py bulk/footprints-ward44-source.json close-B1-building-footprints.md && echo "=== sizes ===" && wc -c b1-source-probe.md b1-footprints-ward44.geojson b1-footprint-by-pin.csv b1-density-by-corridor.csv chunk-log.csv && echo "=== rows ===" && wc -l b1-footprint-by-pin.csv b1-density-by-corridor.csv chunk-log.csv && echo "=== cost now ===" && sqlite3 ~/.local/share/opencode/opencode.db "SELECT cost,tokens_input,tokens_output,tokens_reasoning,tokens_cache_read FROM session WHERE id='ses_de093084bffeIG6IdG4yCHOuYw';"
1073:[0m$ [0msqlite3 ~/.local/share/opencode/opencode.db "SELECT cost,tokens_input,tokens_output,tokens_reasoning,tokens_cache_read FROM session WHERE id='ses_de093084bffeIG6IdG4yCHOuYw';"
1080:[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/building-footprints-v1 && echo "=== close sha + marker ===" && sha256sum close-B1-building-footprints.md && tail -1 close-B1-building-footprints.md && echo "=== final cost ===" && sqlite3 ~/.local/share/opencode/opencode.db "SELECT cost,tokens_input,tokens_output,tokens_reasoning,tokens_cache_read FROM session WHERE id='ses_de093084bffeIG6IdG4yCHOuYw';" && echo "=== re-verify derived shas unchanged ===" && sha256sum -c /tmp/b1-pass1.sha && echo "=== probe/chunk unchanged ===" && sha256sum b1-source-probe.md chunk-log.csv
1094:Close written with marker last. Now final measurements and appending ledger + wave-manifest rows.
1167:- Seat B1 — CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1; charge sha256 8dd5149d1f0f0fb8a7fbc1b958cc470358e54ac0764f41d69969c1e1b1bfeb8a (sha16 pin 8dd5149d1f0f0fb8 verified FIRST ACTION). All 3 frozen inputs (M4 cccea265…, axis bd462753…, e13 84c6c79b…) sha-verified at gate and re-measured at close: 0 drift; N4 dependency GATED (parcel-geometry close + geojson + chunk-log + area_m2) verified byte-unchanged, 7/7 sha256sum -c OK. 
1168:- Lane/billing (verbatim from brief): cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de093084bffeIG6IdG4yCHOuYw persisted; usage.costUsd 0.0130989085 measured (session.cost, opencode DB, close-authoring snapshot; co-measured tokens in 99,040 / out 16,673 / reasoning 19,392 / cache_read 3,043,584; DB model field tencent/hy4-flash recorded, brief lane line kept verbatim). Cap 120; T1 turns≈40/120 proj≈46 seat-observed approximation (opencode lane exposes no cmd T1 counter). Write-first probe + close skeleton, marker last, batched shells, index-first reads.
1178:- Seat B1 — CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1; charge sha256 8dd5149d1f0f0fb8a7fbc1b958cc470358e54ac0764f41d69969c1e1b1bfeb8a (sha16 pin 8dd5149d1f0f0fb8 verified FIRST ACTION). All 3 frozen inputs (M4 cccea265…, axis bd462753…, e13 84c6c79b…) sha-verified at gate and re-measured at close: 0 drift; N4 dependency GATED (parcel-geometry close + geojson + chunk-log + area_m2) verified byte-unchanged, 7/7 sha256sum -c OK. 
1179:- Lane/billing (verbatim from brief): cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de093084bffeIG6IdG4yCHOuYw persisted; usage.costUsd 0.0130989085 measured (session.cost, opencode DB, close-authoring snapshot; co-measured tokens in 99,040 / out 16,673 / reasoning 19,392 / cache_read 3,043,584; DB model field tencent/hy4-flash recorded, brief lane line kept verbatim). Cap 120; T1 turns≈40/120 proj≈46 seat-observed approximation (opencode lane exposes no cmd T1 counter). Write-first probe + close skeleton, marker last, batched shells, index-first reads.
1192:[✓] Write close skeleton-first marker-last with metering + usage.costUsd
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== TIMELINE-BOUNDED-2010 ===" && grep -rn "TIMELINE-BOUNDED-2010" --include="*.md" . 2>/dev/null | head -20; echo "=== N4 DIR ===" && ls -la attribution/captures/parcel-geometry-v1/ && echo "=== opencode session (latest) ===" && sqlite3 ~/.local/share/opencode/opencode.db "SELECT id,title,model,cost,tokens_input,tokens_output,tokens_reasoning,tokens_cache_read FROM session ORDER BY rowid DESC LIMIT 5;" 2>&1
=== TIMELINE-BOUNDED-2010 ===
./attribution/reviews/verdict-TA.md:465:Replacement (ledger append after item 4): `5. e7 ERA GAP: the docket spans 2010–2026; 1990–2009 is absent, so the rezonon timeline is right-censored and the early-90s demolition context (T13M 2006-08 band) has no zoning antecedent in this capture — carried as TIMELINE-BOUNDED-2010 in the close, never narrated as "no rezoning before 2010". 6. e7 has no ward field; ward-44 membership is a title-address match whose precision bounds every timeline count — the matched/unmatched address rate is a first-class close figure. 7. Map-number ≠ polygon: e7 rows cite "Zoning Map No. X-Y" (quarter-section index), not current polygons; row→map joins are indirect and reported as such.`
./attribution/CHARGE-ATTR-Z1-ZONING-v1.md:55:   censuses, the 2010-2026 timeline summary (TIMELINE-BOUNDED-2010),
=== N4 DIR ===
total 3352
drwxrwxr-x  2 greenknight greenknight    4096 Nov 27 17:40 .
drwxrwxr-x 17 greenknight greenknight   20480 Nov 27 17:53 ..
-rw-rw-r--  1 greenknight greenknight   11865 Nov 27 17:39 build_n4.py
-rw-rw-r--  1 greenknight greenknight     393 Nov 27 17:39 chunk-log.csv
-rw-rw-r--  1 greenknight greenknight   12189 Nov 27 17:41 close-N4-parcel-geometry.md
-rw-rw-r--  1 greenknight greenknight 2870757 Nov 27 17:42 n4-parcels-ward44.geojson
-rw-rw-r--  1 greenknight greenknight     608 Nov 27 17:42 n4-physical-parcels-by-precinct.csv
-rw-rw-r--  1 greenknight greenknight    4293 Nov 27 17:37 n4-source-probe.md
-rw-rw-r--  1 greenknight greenknight  403749 Nov 27 17:42 n4-taxpin-vs-physical.csv
-rw-rw-r--  1 greenknight greenknight    1534 Nov 27 17:42 n4-tieback-collapse.csv
-rw-rw-r--  1 greenknight greenknight    4418 Nov 27 17:40 verify_n4.py
=== opencode session (latest) ===
ses_de0748973ffeTzsOoSQ49eBmLf|Find D1 majority-area and geo conventions (@explore subagent)|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|0.006346623|106841|7298|6798|417800
ses_de07493fcffegJQ5PFSAc40COt|Find probe/chunk-log/manifest conventions (@explore subagent)|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|0.0046811735|69386|9211|3246|334970
ses_de0749bbcffezQMxwuppKPBd0v|Find PINS 1-7 and metering conventions (@explore subagent)|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|0.0055300935|105601|6957|3463|246699
ses_de074ed6bffebHzqRM7IqRYTNC|Seat Z1 zoning charge execution|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|0.0021507045|34947|2336|2980|120441
ses_de093084bffeIG6IdG4yCHOuYw|Seat B1 Building Footprints Execution Brief|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|0.016549047|114125|25269|21419|3996672
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import json, csv
p='attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson'
d=json.load(open(p))
print('N4 type', d.get('type'), 'features', len(d['features']), 'crs', d.get('crs'))
f=d['features'][0]
print('props', json.dumps(f['properties'], sort_keys=True)[:600])
print('geom type', f['geometry']['type'])
pins={str(f['properties'].get('pin10')) for f in d['features']}
axis=[]
with open('attribution/analysis/n2-corridor/n2-corridor-axis.csv') as fh:
    for line in fh:
        if line.startswith('#'): continue
        axis.append(line.strip().split(','))
ap={r[0] for r in axis[1:]}
print('axis pins', len(ap), 'n4 distinct', len(pins), 'axis in n4', len(ap&pins), 'axis missing n4', len(ap-pins))
print('missing sample', sorted(ap-pins)[:10])
print('n4 extra', sorted(pins-ap)[:10])
from collections import Counter
print('axis classes', Counter(r[1] for r in axis[1:]))
PY
N4 type FeatureCollection features 5230 crs None
props {"area_m2": 687.189617, "n_parts": 1, "parceltype": "1", "pid": 0, "pin10": "1421313052", "pin14": "14213130520000", "pinu": "0", "poly_id": "N4P0000", "ward_precinct": 44021}
geom type MultiPolygon
axis pins 5133 n4 distinct 5137 axis in n4 5133 axis missing n4 0
missing sample []
n4 extra ['1420999001', '1421999001', '1428999001', '1429999001']
axis classes Counter({'OTHER': 2196, 'RESIDENTIAL-STREET': 2170, 'CORRIDOR-COMMERCIAL': 745, 'UNCLASSIFIABLE-ADDRESS': 22})
[0m
[0m$ [0mmkdir -p /home/greenknight/ward44-model/attribution/captures/zoning-v1/probe /home/greenknight/ward44-model/attribution/captures/zoning-v1/bulk && ls -ld /home/greenknight/ward44-model/attribution/captures/zoning-v1 /home/greenknight/ward44-model/attribution/captures/zoning-v1/probe /home/greenknight/ward44-model/attribution/captures/zoning-v1/bulk
drwxrwxr-x 4 greenknight greenknight 4096 Nov 27 18:28 /home/greenknight/ward44-model/attribution/captures/zoning-v1
drwxrwxr-x 2 greenknight greenknight 4096 Nov 27 18:28 /home/greenknight/ward44-model/attribution/captures/zoning-v1/bulk
drwxrwxr-x 2 greenknight greenknight 4096 Nov 27 18:28 /home/greenknight/ward44-model/attribution/captures/zoning-v1/probe
[0m
[0m← [0mWrite attribution/captures/zoning-v1/probe_fetch.py
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 probe_fetch.py 2>&1
P1 CAPTURED 200 76321 5d396767d9f94569 0 probe/catalog-search.json
P2 CAPTURED 200 8731 cbe07acab830d6dc 0 probe/view-metadata.json
P3 CAPTURED 200 1751 7022baba3a42b0f5 0 probe/column-metadata.json
P4 FAILED-AFTER-3  0  3 
P5 FAILED-AFTER-3  0  3
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json
e=json.load(open('probe/events.json'))
for x in e[3:]:
    print(x['row_id'], x['status'], x.get('error','')[:500])
v=json.load(open('probe/view-metadata.json'))
print('\nVIEW:', {k:v.get(k) for k in ['id','name','description','rowsUpdatedAt','viewLastModified','attribution','licenseId','categoryName']})
cols=[c.get('fieldName') for c in v.get('columns',[])]
print('COLUMNS:', cols)
c=json.load(open('probe/column-metadata.json'))
print('\nCOLUMN META keys:', list(c.keys()))
print(json.dumps(c, indent=1)[:1500])
PY
P4 FAILED-AFTER-3 <HTTPError 400: 'Bad Request'>
P5 FAILED-AFTER-3 <HTTPError 400: 'Bad Request'>

VIEW: {'id': '7cve-jgbp', 'name': 'Boundaries - Zoning Districts (current) - Map', 'description': 'Map of zoning districts.', 'rowsUpdatedAt': 1793814614, 'viewLastModified': 1757012256, 'attribution': 'City of Chicago', 'licenseId': 'SEE_TERMS_OF_USE', 'categoryName': None}
COLUMNS: []

COLUMN META keys: ['id', 'name', 'attribution', 'attributionLink', 'category', 'createdAt', 'dataUpdatedAt', 'dataUri', 'description', 'domain', 'externalId', 'hideFromCatalog', 'hideFromDataJson', 'license', 'metadataUpdatedAt', 'provenance', 'updatedAt', 'webUri', 'approvals', 'customFields', 'tags']
{
 "id": "7cve-jgbp",
 "name": "Boundaries - Zoning Districts (current) - Map",
 "attribution": "City of Chicago",
 "attributionLink": "http://www.cityofchicago.org",
 "category": "Community & Economic Development",
 "createdAt": "2016-01-04T23:10:27+0000",
 "dataUpdatedAt": "2026-11-04T17:50:14+0000",
 "dataUri": "https://data.cityofchicago.org/resource/7cve-jgbp",
 "description": "Map of zoning districts.",
 "domain": "data.cityofchicago.org",
 "externalId": null,
 "hideFromCatalog": false,
 "hideFromDataJson": false,
 "license": "See Terms of Use",
 "metadataUpdatedAt": "2025-09-04T18:57:36+0000",
 "provenance": "OFFICIAL",
 "updatedAt": "2025-09-04T18:57:36+0000",
 "webUri": "https://data.cityofchicago.org/d/7cve-jgbp",
 "approvals": [
  {
   "reviewedAt": 1729898710,
   "reviewedAutomatically": false,
   "state": "approved",
   "submissionId": 7060580,
   "submissionObject": "public_audience_request",
   "submissionOutcome": "change_audience",
   "submittedAt": 1729898660,
   "targetAudience": "public",
   "workflowId": 2226,
   "reviewer": {
    "id": "axdq-ndzv",
    "displayName": "(Tyler Support)"
   },
   "submissionDetails": {
    "permissionType": "read"
   },
   "submissionOutcomeApplication": {
    "endedAt": 1729898710,
    "failureCount": 0,
    "startedAt": 1729898710,
    "status": "success"
   },
   "submitter": {
    "id": "axdq-ndzv",
    "displayName": "(Tyler Support)"
   }
  }
 ],
 "customFields": {
  "Metadata": {
   "Time Period": "See source dataset
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, urllib.request, urllib.error, urllib.parse
v=json.load(open('probe/view-metadata.json'))
print('VIEW KEYS:', sorted(v.keys()))
print('type:', v.get('type'), 'viewType:', v.get('viewType'), 'assetType:', v.get('assetType'))
c=json.load(open('probe/catalog-search.json'))
res=c.get('results',[])
for r in res:
    d=r.get('resource',{})
    if d.get('id') in ('7cve-jgbp','nifi-zqag','dj47-wfun'):
        print('CATALOG', d.get('id'), d.get('name'), 'type=', d.get('type'), 'permalink=', d.get('permalink'), 'updatedAt=', d.get('updatedAt'))
base='https://data.cityofchicago.org'
for url in [base+'/resource/7cve-jgbp.json?$limit=1',
            base+'/resource/7cve-jgbp.geojson?$limit=1',
            base+'/api/views/7cve-jgbp/rows.json?',
            base+'/api/views/7cve-jgbp?method=export&format=GeoJSON']:
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            raw=r.read()
        print('\nOK', url, r.status, len(raw), raw[:200])
    except urllib.error.HTTPError as e:
        print('\nERR', url, e.code, e.read()[:400])
    except Exception as e:
        print('\nEXC', url, repr(e))
PY
VIEW KEYS: ['approvals', 'assetType', 'attribution', 'attributionLink', 'averageRating', 'category', 'clientContext', 'columns', 'createdAt', 'description', 'diciBackend', 'displayFormat', 'displayType', 'downloadCount', 'flags', 'grants', 'hideFromCatalog', 'hideFromDataJson', 'id', 'license', 'licenseId', 'locked', 'metadata', 'modifyingViewUid', 'name', 'newBackend', 'numberOfComments', 'oid', 'owner', 'provenance', 'publicationAppendEnabled', 'publicationDate', 'publicationGroup', 'publicationStage', 'query', 'rights', 'rowsUpdatedAt', 'rowsUpdatedBy', 'tableAuthor', 'tableId', 'tags', 'totalTimesRated', 'viewCount', 'viewLastModified', 'viewType']
type: None viewType: tabular assetType: map
CATALOG 7cve-jgbp Boundaries - Zoning Districts (current) - Map type= map permalink= None updatedAt= 2026-11-04T17:50:14.000Z
CATALOG dj47-wfun Boundaries - Zoning Districts (current) type= dataset permalink= None updatedAt= 2026-11-04T17:50:14.000Z

OK https://data.cityofchicago.org/resource/7cve-jgbp.json?$limit=1 200 5 b'[{}]\n'

OK https://data.cityofchicago.org/resource/7cve-jgbp.geojson?$limit=1 200 184 b'{ "type": "FeatureCollection", "features": [{"type":"Feature","geometry":null,"properties":{}}], "crs" : { "type": "name", "properties": { "name": "urn:ogc:def:crs:OGC:1.3:CRS84" } } }'

OK https://data.cityofchicago.org/api/views/7cve-jgbp/rows.json? 200 1712539 b'{\n  "meta" : {\n    "view" : {\n      "id" : "7cve-jgbp",\n      "name" : "Boundaries - Zoning Districts (current) - Map",\n      "assetType" : "map",\n      "attribution" : "City of Chicago",\n      "attri'

ERR https://data.cityofchicago.org/api/views/7cve-jgbp?method=export&format=GeoJSON 404 b'{\n  "code" : "not_found",\n  "error" : true,\n  "message" : "Service not found"\n}\n'
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, urllib.request, urllib.error
base='https://data.cityofchicago.org'
for url in [base+'/api/views/dj47-wfun.json', base+'/api/views/metadata/v1/dj47-wfun.json',
            base+'/resource/dj47-wfun.json?$limit=1',
            base+'/resource/dj47-wfun.geojson?$limit=1']:
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            raw=r.read(); print('\nOK',url,r.status,len(raw))
        d=json.loads(raw)
        if '/api/views/dj47-wfun.json' in url:
            print('name',d.get('name'),'attribution',d.get('attribution'),'licenseId',d.get('licenseId'),'rowsUpdatedAt',d.get('rowsUpdatedAt'))
            print('columns:', [(c.get('fieldName'),c.get('name'),c.get('dataTypeName')) for c in d.get('columns',[])])
        elif '/metadata/v1/' in url:
            print('license',d.get('license'),'provenance',d.get('provenance'),'dataUpdatedAt',d.get('dataUpdatedAt'),'attribution',d.get('attribution'))
        elif url.endswith('.json?$limit=1'):
            print(json.dumps(d,indent=1)[:800])
        else:
            print(json.dumps(d,indent=1)[:800])
    except urllib.error.HTTPError as e:
        print('\nERR',url,e.code,e.read()[:300])
PY
OK https://data.cityofchicago.org/api/views/dj47-wfun.json 200 33227
name Boundaries - Zoning Districts (current) attribution City of Chicago licenseId SEE_TERMS_OF_USE rowsUpdatedAt 1793814614
columns: [('the_geom', 'the_geom', 'multipolygon'), ('case_numbe', 'CASE_NUMBE', 'number'), ('case_type', 'CASE_TYPE', 'text'), ('zoning_id', 'ZONING_ID', 'number'), ('zone_type', 'ZONE_TYPE', 'number'), ('zone_class', 'ZONE_CLASS', 'text'), ('edit_statu', 'EDIT_STATU', 'text'), ('create_dat', 'CREATE_DAT', 'calendar_date'), ('edit_date', 'EDIT_DATE', 'calendar_date'), ('pd_prefix', 'PD_PREFIX', 'text'), ('pd_num', 'PD_NUM', 'number'), ('comments', 'COMMENTS', 'text'), ('ordinance', 'ORDINANCE_', 'text'), ('ordinance_1', 'ORDINANCE1', 'calendar_date'), ('zoning_rel', 'ZONING_REL', 'text'), ('shape_area', 'SHAPE_AREA', 'number'), ('shape_len', 'SHAPE_LEN', 'number'), ('pedstreet_', 'PEDSTREET_', 'text'), ('objectid', 'OBJECTID', 'number'), ('globalid', 'GLOBALID', 'text'), ('pmd_sub_ar', 'PMD_SUB_AR', 'text'), ('override_c', 'OVERRIDE_C', 'text'), ('override_r', 'OVERRIDE_R', 'text'), ('clerk_url', 'CLERK_URL', 'url'), ('clerk_docn', 'CLERK_DOCN', 'text')]

OK https://data.cityofchicago.org/api/views/metadata/v1/dj47-wfun.json 200 2702
license See Terms of Use provenance OFFICIAL dataUpdatedAt 2026-11-04T17:50:14+0000 attribution City of Chicago

OK https://data.cityofchicago.org/resource/dj47-wfun.json?$limit=1 200 12408
[
 {
  "the_geom": {
   "type": "MultiPolygon",
   "coordinates": [
    [
     [
      [
       -87.60718095526602,
       41.77987512844998
      ],
      [
       -87.60717960222057,
       41.77981444584794
      ],
      [
       -87.60705211434738,
       41.779817040589705
      ],
      [
       -87.6069882076022,
       41.77981816175905
      ],
      [
       -87.60660355679839,
       41.77982490648223
      ],
      [
       -87.60658324142771,
       41.77982395504363
      ],
      [
       -87.60657945503975,
       41.77969950467644
      ],
      [
       -87.60657363021161,
       41.77950747783949
      ],
      [
       -87.60656979958733,
       41.7793272906809
      ],
      [
       -87.60656758552672,
       41.779208366727545
      ],
      [
       -87.6065654076

OK https://data.cityofchicago.org/resource/dj47-wfun.geojson?$limit=1 200 12782
{
 "type": "FeatureCollection",
 "features": [
  {
   "type": "Feature",
   "geometry": {
    "type": "MultiPolygon",
    "coordinates": [
     [
      [
       [
        -87.60718095526602,
        41.77987512844998
       ],
       [
        -87.60717960222057,
        41.77981444584794
       ],
       [
        -87.60705211434738,
        41.779817040589705
       ],
       [
        -87.6069882076022,
        41.77981816175905
       ],
       [
        -87.60660355679839,
        41.77982490648223
       ],
       [
        -87.60658324142771,
        41.77982395504363
       ],
       [
        -87.60657945503975,
        41.77969950467644
       ],
       [
        -87.60657363021161,
        41.77950747783949
       ],
       [
        -87.60656979958733,
        41.7793272906809
[0m
[0m← [0mWrite attribution/captures/zoning-v1/probe_fetch2.py
Wrote file successfully.
[0m
[0m← [0mEdit attribution/captures/zoning-v1/probe_fetch2.py
Index: /home/greenknight/ward44-model/attribution/captures/zoning-v1/probe_fetch2.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/zoning-v1/probe_fetch2.py
+++ /home/greenknight/ward44-model/attribution/captures/zoning-v1/probe_fetch2.py
@@ -57,5 +57,4 @@
 for e in events:
     print(e["row_id"], e["status"], e["http_code"], e["bytes"], e["source_sha256"][:16], e["retry_count"], e["file"])
 if events[3]["status"] == "CAPTURED":
     print("count body:", (PROBE / "ward-bbox-count-dj47.json").read_text()[:200])
-PY

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 probe_fetch2.py 2>&1
P6 CAPTURED 200 33227 64ed00d9dacb198d 0 probe/view-metadata-dj47.json
P7 CAPTURED 200 2702 ca314120637439da 0 probe/column-metadata-dj47.json
P8 CAPTURED 200 20 63087f0595e0766e 0 probe/ward-bbox-count-dj47.json
P9 CAPTURED 200 11082 0659c63a9acbc63a 0 probe/ward-sample-dj47.geojson
count body: [{"count_1":"408"}]
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json
d=json.load(open('probe/ward-sample-dj47.geojson'))
print('features',len(d['features']),'crs',d.get('crs'))
for f in d['features']:
    p=f['properties']
    print({k:p.get(k) for k in ['objectid','zone_type','zone_class','pd_prefix','pd_num','edit_statu','create_dat','edit_date','ordinance','case_numbe','shape_area']}, 'geom', f['geometry']['type'])
PY
features 5 crs {'type': 'name', 'properties': {'name': 'urn:ogc:def:crs:OGC:1.3:CRS84'}}
{'objectid': '2604113', 'zone_type': '4', 'zone_class': 'RS-3', 'pd_prefix': None, 'pd_num': '0', 'edit_statu': None, 'create_dat': '2002-09-26T00:00:00.000', 'edit_date': '2025-12-19T00:00:00.000', 'ordinance': None, 'case_numbe': '0', 'shape_area': '39958.0115079'} geom MultiPolygon
{'objectid': '2605404', 'zone_type': '2', 'zone_class': 'C1-2', 'pd_prefix': None, 'pd_num': '0', 'edit_statu': None, 'create_dat': '2007-11-29T00:00:00.000', 'edit_date': '2026-08-21T00:00:00.000', 'ordinance': None, 'case_numbe': '21240', 'shape_area': '242551.038685'} geom MultiPolygon
{'objectid': '2605690', 'zone_type': '1', 'zone_class': 'B2-2', 'pd_prefix': None, 'pd_num': '0', 'edit_statu': None, 'create_dat': '2007-06-15T00:00:00.000', 'edit_date': '2025-12-11T00:00:00.000', 'ordinance': '16048', 'case_numbe': '18670', 'shape_area': '4359.04523504'} geom MultiPolygon
{'objectid': '2605694', 'zone_type': '1', 'zone_class': 'B3-2', 'pd_prefix': None, 'pd_num': '0', 'edit_statu': None, 'create_dat': '2024-10-30T00:00:00.000', 'edit_date': '2025-12-11T00:00:00.000', 'ordinance': '22477', 'case_numbe': '0', 'shape_area': '23.7533529301'} geom MultiPolygon
{'objectid': '2591910', 'zone_type': '4', 'zone_class': 'RT-4', 'pd_prefix': None, 'pd_num': '0', 'edit_statu': None, 'create_dat': None, 'edit_date': '2023-10-03T00:00:00.000', 'ordinance': '19812', 'case_numbe': '37273', 'shape_area': '8289.73469547'} geom MultiPolygon
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import csv, json
rows=[]
for fn,note in [('probe/events.json','candidate 7cve-jgbp is a map asset (empty resource rows); probe-phase discovery only'),
                ('probe/events2.json','dataset dj47-wfun pinned as PRIMARY; probe phase; bulk only after receipt')]:
    for e in json.load(open(fn)):
        rows.append([e['row_id'],e['event'],e['host'],e['resource'],e['purpose'],e['status'],e['http_code'],e['bytes'],e['source_sha256'],e['retry_count'],e.get('error','')+' | '+note if e.get('error') else note])
with open('chunk-log.csv','w',newline='') as f:
    w=csv.writer(f, lineterminator='\n')
    w.writerow(['row_id','event','host','resource','purpose','status','http_code','bytes','source_sha256','retry_count','note'])
    w.writerows(rows)
print('rows',len(rows))
PY
sha256sum chunk-log.csv && wc -l chunk-log.csv
rows 9
9d728c41892070548206e3bb74c66b404ef8b80713fd4d417ced8e97f39593d6  chunk-log.csv
10 chunk-log.csv
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && sha256sum probe/catalog-search.json probe/view-metadata.json probe/view-metadata-dj47.json probe/column-metadata-dj47.json probe/ward-bbox-count-dj47.json probe/ward-sample-dj47.geojson
5d396767d9f94569fc36ebcea2ad8ab5824037b70436c0cf0dd47b06dc597842  probe/catalog-search.json
cbe07acab830d6dc84a636d305f755d0b6ca0beba571de2861c39be6e9263492  probe/view-metadata.json
64ed00d9dacb198d8ef984da723062589aa2b5492d6b2f90da1d979a6af514d4  probe/view-metadata-dj47.json
ca314120637439dac5888e63a9d5b5387b59368f7a495b32f3d65cc0b2c422e9  probe/column-metadata-dj47.json
63087f0595e0766e1370e6e763febe5826f63cb22de3da65d0ae0d5de3f97e22  probe/ward-bbox-count-dj47.json
0659c63a9acbc63a62752782fb73f3904b73cdf88b9d4c94eadbdeca858785c1  probe/ward-sample-dj47.geojson
[0m
[0m← [0mWrite attribution/captures/zoning-v1/z1-source-probe.md
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && sha256sum z1-source-probe.md chunk-log.csv && printf '%s\n' "PROBE_RECEIPT_GATE" > probe/.gate-probe-sha.txt && sha256sum z1-source-probe.md >> probe/.gate-probe-sha.txt && sha256sum chunk-log.csv >> probe/.gate-probe-sha.txt && cat probe/.gate-probe-sha.txt
b9762c498d5d5f7b9661e38c812a2125068e8b7cdb2846f02414ec60332b1edc  z1-source-probe.md
9d728c41892070548206e3bb74c66b404ef8b80713fd4d417ced8e97f39593d6  chunk-log.csv
PROBE_RECEIPT_GATE
b9762c498d5d5f7b9661e38c812a2125068e8b7cdb2846f02414ec60332b1edc  z1-source-probe.md
9d728c41892070548206e3bb74c66b404ef8b80713fd4d417ced8e97f39593d6  chunk-log.csv
[0m
[0m# [0mTodos
[✓] Verify charge sha16/sha256 and all frozen-input shas (STOP on mismatch)
[✓] Explore repo conventions: stage path, ledger, wave-manifest, PINS 1-7, R-B3, probe/chunk-log patterns, cost metering
[✓] Source probe: resolve route/host/dataset/format/size/license/join-field/sample/sha256; write byte-stable z1-source-probe.md FIRST (before bulk)
[•] Bulk capture: ward-clipped current zoning polygons -> z1-zoning-ward44.geojson; chunk-log.csv per fetch
[ ] Compute district-class census (area share + PIN-count share, majority-area, ambiguous-slivers) on declared grains
[ ] Build z1-pd-parcels.csv (PD parcels by PIN, corridor-tagged, majority-area containment)
[ ] Determinism: rebuild derived CSVs to byte-identical sha; verify parent artifacts unchanged
[ ] Write close skeleton first, marker last; metering lines + measured usage.costUsd; ledger.md row; wave-manifest rows
[ ] Final reconcile and reply DONE-Z1
[0m
[0m← [0mWrite attribution/captures/zoning-v1/bulk_fetch.py
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 bulk_fetch.py 2>&1
{
  "row_id": "B1",
  "event": "FETCH",
  "host": "data.cityofchicago.org",
  "resource": "https://data.cityofchicago.org/resource/dj47-wfun.geojson?$where=within_box(the_geom,41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358)&$limit=1000&$order=objectid",
  "purpose": "ward-clipped bulk current zoning polygons (all 408 pinned bbox rows)",
  "status": "CAPTURED",
  "http_code": 200,
  "bytes": 834661,
  "source_sha256": "92b9da2f1915b45e0061425a4d66fee763e9abcf7338ca800b78367492e21688",
  "retry_count": 0,
  "file": "bulk/zoning-ward-bbox-source.geojson"
}
features: 408 crs: {'type': 'name', 'properties': {'name': 'urn:ogc:def:crs:OGC:1.3:CRS84'}}
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import csv, json
e=json.load(open('bulk/bulk-event.json'))
with open('chunk-log.csv','a',newline='') as f:
    w=csv.writer(f, lineterminator='\n')
    w.writerow([e['row_id'],e['event'],e['host'],e['resource'],e['purpose'],e['status'],e['http_code'],e['bytes'],e['source_sha256'],e['retry_count'],'bulk phase; ward-clipped query; 408 rows = pinned count; append-only after gate'])
print('chunk rows now', sum(1 for _ in open('chunk-log.csv')))
PY
python3 - <<'PY'
import json
from collections import Counter
d=json.load(open('bulk/zoning-ward-bbox-source.geojson'))
fs=d['features']
oids=[f['properties'].get('objectid') for f in fs]
print('features',len(fs),'distinct objectid',len(set(oids)))
print('dupe oids',[k for k,v in Counter(oids).items() if v>1][:10])
print('zone_class counts',Counter(f['properties'].get('zone_class') for f in fs).most_common(15))
print('pd_prefix non-null',sum(1 for f in fs if f['properties'].get('pd_prefix')),'pd_num>0',sum(1 for f in fs if (f['properties'].get('pd_num') or 0)>0))
print('class PD by zone_class',sum(1 for f in fs if str(f['properties'].get('zone_class','')).upper().startswith('PD')))
print('edit years',Counter((f['properties'].get('edit_date') or '')[:4] for f in fs).most_common())
PY
sha256sum chunk-log.csv z1-source-probe.md
chunk rows now 11
features 408 distinct objectid 408
dupe oids []
zone_class counts [('RM-5', 56), ('RT-4', 51), ('B3-3', 41), ('B2-3', 31), ('B3-2', 27), ('RM-4.5', 20), ('RM-6', 19), ('B3-5', 17), ('C1-2', 15), ('RM-5.5', 11), ('B1-2', 10), ('RS-3', 8), ('C1-3', 8), ('B2-2', 8), ('POS-2', 7)]
Traceback (most recent call last):
  File "<stdin>", line 9, in <module>
  File "<stdin>", line 9, in <genexpr>
TypeError: '>' not supported between instances of 'str' and 'int'
44f97c3dcc332c0ac355610723cb1535a33d2437adfd1e37ac14f1834a328ac8  chunk-log.csv
b9762c498d5d5f7b9661e38c812a2125068e8b7cdb2846f02414ec60332b1edc  z1-source-probe.md
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, hashlib
from collections import Counter
from shapely.geometry import shape
from shapely.ops import transform, unary_union
from pyproj import Transformer
TX=Transformer.from_crs('EPSG:4326','EPSG:6454',always_xy=True).transform
d=json.load(open('bulk/zoning-ward-bbox-source.geojson'))
m=json.load(open('../../../../verified/stage-1/M4-ward44-boundary.geojson'))
M=transform(TX, shape(m['features'][0]['geometry']))
print('ward area m2', round(M.area,3))
fs=d['features']
pdnum=lambda f: f['properties'].get('pd_num') not in (None,'','0',0)
print('pd_prefix non-null',sum(1 for f in fs if f['properties'].get('pd_prefix')),'pd_num>0',sum(pdnum(f) for f in fs))
print('PD zone_class',Counter(f['properties'].get('zone_class') for f in fs if pdnum(f)).most_common(20))
clipped=[]; inside=0; zero=0
for f in fs:
    g=transform(TX, shape(f['geometry']))
    if M.intersects(g):
        c=M.intersection(g).area
        if c>1e-9: inside+=1
        else: zero+=1
        clipped.append(c)
print('intersecting nonzero',inside,'touch-only zero',zero,'sum clipped',round(sum(clipped),3),'ratio to ward',round(sum(clipped)/M.area,6))
print('area shares top', sorted([round(c/M.area,5) for c in clipped], reverse=True)[:8])
geoms=[transform(TX, shape(f['geometry'])) for f in fs]
wh=Counter(hashlib.sha256(g.wkb).hexdigest() for g in geoms)
print('duplicate geom hashes',[k[:12] for k,v in wh.items() if v>1][:10])
# pairwise overlap total
from shapely.strtree import STRtree
tree=STRtree(geoms)
ov=0; pairs=0
for i,g in enumerate(geoms):
    for j in tree.query(g):
        if j>i and g.intersects(geoms[j]):
            a=g.intersection(geoms[j]).area
            if a>1e-6: pairs+=1; ov+=a
print('overlap pairs',pairs,'overlap area',round(ov,3),'union area',round(unary_union([g.intersection(M) for g in geoms]).area,3))
PY
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
FileNotFoundError: [Errno 2] No such file or directory: '../../../../verified/stage-1/M4-ward44-boundary.geojson'
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, hashlib
from collections import Counter
from shapely.geometry import shape
from shapely.ops import transform, unary_union
from pyproj import Transformer
TX=Transformer.from_crs('EPSG:4326','EPSG:6454',always_xy=True).transform
d=json.load(open('bulk/zoning-ward-bbox-source.geojson'))
m=json.load(open('/home/greenknight/ward44-model/verified/stage-1/M4-ward44-boundary.geojson'))
M=transform(TX, shape(m['features'][0]['geometry']))
print('ward area m2', round(M.area,3))
fs=d['features']
pdnum=lambda f: str(f['properties'].get('pd_num') or '0') not in ('0','0.0','')
print('pd_prefix non-null',sum(1 for f in fs if f['properties'].get('pd_prefix')),'pd_num>0',sum(pdnum(f) for f in fs))
print('PD zone_class',Counter(f['properties'].get('zone_class') for f in fs if pdnum(f)).most_common(20))
clipped=[]; inside=0; zero=0
geoms=[]
for f in fs:
    g=transform(TX, shape(f['geometry'])); geoms.append(g)
    if M.intersects(g):
        c=M.intersection(g).area
        if c>1e-9: inside+=1
        else: zero+=1
        clipped.append(c)
print('intersecting nonzero',inside,'touch-only zero',zero,'sum clipped',round(sum(clipped),3),'ratio to ward',round(sum(clipped)/M.area,6))
print('area shares top', sorted([round(c/M.area,5) for c in clipped], reverse=True)[:8])
wh=Counter(hashlib.sha256(g.wkb).hexdigest() for g in geoms)
print('duplicate geom hashes',[k[:12] for k,v in wh.items() if v>1][:10])
from shapely.strtree import STRtree
tree=STRtree(geoms)
ov=0; pairs=0
for i,g in enumerate(geoms):
    for j in tree.query(g):
        if j>i and g.intersects(geoms[j]):
            a=g.intersection(geoms[j]).area
            if a>1e-6: pairs+=1; ov+=a
print('overlap pairs',pairs,'overlap area',round(ov,3),'union clipped area',round(unary_union([g.intersection(M) for g in geoms if M.intersects(g)]).area,3))
PY
<stdin>:9: DeprecationWarning: The 'shapely.ops.transform()' function is deprecated. Use 'shapely.transform()' or 'shapely.transform_coordseq()' instead. See https://shapely.readthedocs.io/en/latest/manual.html#shapely.ops.transform for more details.
ward area m2 4413640.989
pd_prefix non-null 0 pd_num>0 42
PD zone_class [('PD 50', 2), ('PD 139', 1), ('PD 1334', 1), ('PD 438', 1), ('PD 1285', 1), ('PD 1324', 1), ('PD 1117', 1), ('PD 1180', 1), ('PD 1340', 1), ('PD 1019', 1), ('PD 408', 1), ('PD 200', 1), ('PD 775', 1), ('PD 397', 1), ('PD 949', 1), ('PD 928', 1), ('PD 1544', 1), ('PD 1294', 1), ('PD 398', 1), ('PD 1023', 1)]
<stdin>:18: DeprecationWarning: The 'shapely.ops.transform()' function is deprecated. Use 'shapely.transform()' or 'shapely.transform_coordseq()' instead. See https://shapely.readthedocs.io/en/latest/manual.html#shapely.ops.transform for more details.
intersecting nonzero 305 touch-only zero 0 sum clipped 2990208.211 ratio to ward 0.677492
area shares top [0.05582, 0.0494, 0.04055, 0.03618, 0.03383, 0.02278, 0.02194, 0.02143]
duplicate geom hashes []
overlap pairs 29 overlap area 444.923 union clipped area 2989763.292
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json
from shapely.geometry import shape, mapping
from shapely.ops import transform, unary_union
from shapely.strtree import STRtree
from pyproj import Transformer
TX=Transformer.from_crs('EPSG:4326','EPSG:6454',always_xy=True).transform
d=json.load(open('bulk/zoning-ward-bbox-source.geojson'))
m=json.load(open('/home/greenknight/ward44-model/verified/stage-1/M4-ward44-boundary.geojson'))
M=transform(TX, shape(m['features'][0]['geometry']))
G=[transform(TX, shape(f['geometry'])).intersection(M) for f in d['features'] if M.intersects(transform(TX, shape(f['geometry'])))]
U=unary_union(G)
print('union area',U.area,'ward',M.area,'cover ratio',U.area/M.area)
gap=M.difference(U)
print('gap area',gap.area,'gap geoms',len(gap.geoms) if hasattr(gap,'geoms') else 1)
n4=json.load(open('/home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson'))
tree=STRtree(G)
zero=0; tot=0; shares=[]
for f in n4['features']:
    p=transform(TX, shape(f['geometry']))
    cov=sum(p.intersection(g).area for g in tree.query(p))
    shares.append(cov/p.area if p.area else 0)
    if cov<1e-6: zero+=1
    tot+=1
print('pins',tot,'zero zoning coverage',zero,'mean cover share',sum(shares)/tot)
print('shares <0.5',sum(1 for s in shares if s<0.5),'<0.9',sum(1 for s in shares if s<0.9))
PY
<stdin>:9: DeprecationWarning: The 'shapely.ops.transform()' function is deprecated. Use 'shapely.transform()' or 'shapely.transform_coordseq()' instead. See https://shapely.readthedocs.io/en/latest/manual.html#shapely.ops.transform for more details.
<stdin>:10: DeprecationWarning: The 'shapely.ops.transform()' function is deprecated. Use 'shapely.transform()' or 'shapely.transform_coordseq()' instead. See https://shapely.readthedocs.io/en/latest/manual.html#shapely.ops.transform for more details.
union area 2989763.2918705195 ward 4413640.98852731 cover ratio 0.6773915911244306
gap area 1423877.69665184 gap geoms 58
<stdin>:19: DeprecationWarning: The 'shapely.ops.transform()' function is deprecated. Use 'shapely.transform()' or 'shapely.transform_coordseq()' instead. See https://shapely.readthedocs.io/en/latest/manual.html#shapely.ops.transform for more details.
Traceback (most recent call last):
  File "<stdin>", line 20, in <module>
  File "<stdin>", line 20, in <genexpr>
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/decorators.py", line 184, in wrapper
    result = func(*args, **kwargs)
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/geometry/base.py", line 711, in intersection
    return shapely.intersection(self, other, grid_size=grid_size)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/decorators.py", line 184, in wrapper
    result = func(*args, **kwargs)
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/set_operations.py", line 165, in intersection
    return lib.intersection(a, b, **kwargs)
           ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
TypeError: One of the arguments is of incorrect type. Please provide only Geometry objects.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, warnings
warnings.filterwarnings('ignore')
import numpy as np
from shapely.geometry import shape
from shapely.ops import transform, unary_union
from shapely.strtree import STRtree
from pyproj import Transformer
TX=Transformer.from_crs('EPSG:4326','EPSG:6454',always_xy=True).transform
d=json.load(open('bulk/zoning-ward-bbox-source.geojson'))
m=json.load(open('/home/greenknight/ward44-model/verified/stage-1/M4-ward44-boundary.geojson'))
M=transform(TX, shape(m['features'][0]['geometry']))
G=[transform(TX, shape(f['geometry'])).intersection(M) for f in d['features'] if M.intersects(transform(TX, shape(f['geometry'])))]
tree=STRtree(G)
n4=json.load(open('/home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson'))
zero=0; shares=[]
for f in n4['features']:
    p=transform(TX, shape(f['geometry']))
    idx=tree.query(p)
    cov=sum(p.intersection(G[int(i)]).area for i in np.atleast_1d(idx)) if len(idx) else 0.0
    s=cov/p.area if p.area else 0
    shares.append(s)
    if cov<1e-6: zero+=1
print('pins',len(shares),'zero zoning coverage',zero,'cover<0.5',sum(1 for s in shares if s<0.5),'cover<0.9',sum(1 for s in shares if s<0.9),'mean',sum(shares)/len(shares))
U=unary_union(G)
gap=M.difference(U)
big=sorted([g for g in (gap.geoms if hasattr(gap,'geoms') else [gap])], key=lambda g:-g.area)[:5]
from shapely.ops import transform as tr
BACK=Transformer.from_crs('EPSG:6454','EPSG:4326',always_xy=True).transform
for g in big:
    c=tr(BACK, g.centroid)
    print('gap piece',round(g.area,1),'centroid lon/lat',round(c.x,5),round(c.y,5))
PY
pins 5230 zero zoning coverage 1108 cover<0.5 1157 cover<0.9 1165 mean 0.7788564802268919
gap piece 734074.4 centroid lon/lat -87.63635 41.94054
gap piece 443258.9 centroid lon/lat -87.66146 41.94636
gap piece 97177.0 centroid lon/lat -87.66546 41.94759
gap piece 89697.4 centroid lon/lat -87.65918 41.95342
gap piece 44540.0 centroid lon/lat -87.64933 41.93382
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, warnings, csv
warnings.filterwarnings('ignore')
import numpy as np
from collections import Counter
from shapely.geometry import shape
from shapely.ops import transform
from shapely.strtree import STRtree
from pyproj import Transformer
TX=Transformer.from_crs('EPSG:4326','EPSG:6454',always_xy=True).transform
d=json.load(open('bulk/zoning-ward-bbox-source.geojson'))
m=json.load(open('/home/greenknight/ward44-model/verified/stage-1/M4-ward44-boundary.geojson'))
M=transform(TX, shape(m['features'][0]['geometry']))
G=[transform(TX, shape(f['geometry'])).intersection(M) for f in d['features'] if M.intersects(transform(TX, shape(f['geometry'])))]
tree=STRtree(G)
n4=json.load(open('/home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson'))
zero=set()
for f in n4['features']:
    p=transform(TX, shape(f['geometry']))
    idx=tree.query(p)
    cov=sum(p.intersection(G[int(i)]).area for i in np.atleast_1d(idx)) if len(idx) else 0.0
    if cov<1e-6: zero.add(str(f['properties']['pin10']))
axis={}
for line in open('/home/greenknight/ward44-model/attribution/analysis/n2-corridor/n2-corridor-axis.csv'):
    if line.startswith('#'): continue
    r=line.strip().split(',')
    if r[0]!='pin10': axis[r[0]]=r
print('zero pins',len(zero),'in axis',sum(1 for p in zero if p in axis))
print('classes',Counter(axis[p][1] for p in zero if p in axis).most_common())
print('streets',Counter(axis[p][2] for p in zero if p in axis).most_common(15))
print('sample',[(p,axis.get(p)) for p in sorted(zero)[:5]])
PY
zero pins 1098 in axis 1095
classes [('OTHER', 645), ('RESIDENTIAL-STREET', 368), ('CORRIDOR-COMMERCIAL', 79), ('UNCLASSIFIABLE-ADDRESS', 3)]
streets [('LAKEWOOD AVE', 159), ('JANSSEN AVE', 115), ('WAYNE AVE', 98), ('ADDISON ST', 74), ('MAGNOLIA AVE', 71), ('NEWPORT AVE', 65), ('CORNELIA AVE', 62), ('EDDY ST', 59), ('ROSCOE ST', 58), ('HENDERSON ST', 41), ('RACINE AVE', 38), ('HALSTED ST', 37), ('GREENVIEW AVE', 36), ('SOUTHPORT AVE', 36), ('SCHOOL ST', 26)]
sample [('1420104001', ['1420104001', 'CORRIDOR-COMMERCIAL', 'CLARK ST', '3941 N CLARK ST']), ('1420104002', ['1420104002', 'CORRIDOR-COMMERCIAL', 'CLARK ST', '3931 N CLARK ST']), ('1420104003', ['1420104003', 'CORRIDOR-COMMERCIAL', 'CLARK ST', '3921 N CLARK ST']), ('1420104004', ['1420104004', 'CORRIDOR-COMMERCIAL', 'CLARK ST', '3901 N CLARK ST']), ('1420108020', ['1420108020', 'OTHER', 'BYRON ST', '1343 W BYRON ST'])]
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, warnings
warnings.filterwarnings('ignore')
from shapely.geometry import shape, Point
from shapely.ops import transform
from pyproj import Transformer
TX=Transformer.from_crs('EPSG:4326','EPSG:6454',always_xy=True).transform
n4=json.load(open('/home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson'))
for f in n4['features']:
    if str(f['properties']['pin10'])=='1420104001':
        g=shape(f['geometry']); print('N4 geom',str(g.bounds),'centroid',g.centroid.x,g.centroid.y); break
d=json.load(open('bulk/zoning-ward-bbox-source.geojson'))
for f in d['features']:
    p=f['properties']
    if p.get('objectid') in (2604113,2605404,2605690,2605694,2591910):
        print('sample poly',p['objectid'],p['zone_class'],shape(f['geometry']).bounds)
print('bbox of all 408', [round(min(shape(f['geometry']).bounds[i] for f in d['features']),4) for i in (0,1)], [round(max(shape(f['geometry']).bounds[i] for f in d['features']),4) for i in (2,3)])
PY
N4 geom (-87.6620464247134, 41.95350893419172, -87.65927942065207, 41.95433304358085) centroid -87.660513361707 41.95393563332674
bbox of all 408 [-87.6664, 41.9325] [-87.6361, 41.9544]
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, urllib.request, urllib.parse
base='https://data.cityofchicago.org/resource/'
tests={
 'dj47 total': base+'dj47-wfun.json?$select=count(1)',
 'dj47 bigbox': base+'dj47-wfun.json?$select=count(1)&$where=within_box(the_geom,41.97,-87.67,41.92,-87.62)',
 'nifi bbox': base+'nifi-zqag.json?$select=count(1)&$where=within_box(the_geom,41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358)',
 'dj47 point gap': base+'dj47-wfun.json?$select=objectid,zone_class&$where=within_box(the_geom,41.9407,-87.6366,41.9403,-87.6361)&$limit=10',
 'dj47 point clark': base+'dj47-wfun.json?$select=objectid,zone_class&$where=within_box(the_geom,41.9542,-87.6600,41.9537,-87.6593)&$limit=10',
}
for k,u in tests.items():
    try:
        with urllib.request.urlopen(u,timeout=40) as r:
            raw=r.read()
        j=json.loads(raw)
        print(k, r.status, len(raw), str(j)[:300])
    except Exception as e:
        print(k,'ERR',repr(e)[:200])
PY
dj47 total 200 22 [{'count_1': '15051'}]
dj47 bigbox 200 20 [{'count_1': '974'}]
nifi bbox 200 20 [{'count_1': '283'}]
dj47 point gap 200 3 []
dj47 point clark 200 3 []
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, urllib.request, urllib.parse
base='https://data.cityofchicago.org/resource/dj47-wfun.json'
qs=[
 '$select=count(1)&$where=intersects(the_geom,point(-87.63635 41.94054))',
 '$select=objectid,zone_class&$where=contains(the_geom,point(-87.63635 41.94054))&$limit=5',
 '$select=count(1)&$where=within_box(the_geom,41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358)',
 '$select=count(1)&$where=intersects(the_geom,within_box('' ) )',
]
for q in qs[:3]:
    u=base+'?'+q
    try:
        with urllib.request.urlopen(u,timeout=40) as r: raw=r.read()
        print(q[:70], r.status, raw[:300])
    except Exception as e:
        print(q[:70],'ERR',repr(e)[:300])
PY
$select=count(1)&$where=intersects(the_geom,point(-87.63635 41.94054)) ERR InvalidURL("URL can't contain control characters. '/resource/dj47-wfun.json?$select=count(1)&$where=intersects(the_geom,point(-87.63635 41.94054))' (found at least ' ')")
$select=objectid,zone_class&$where=contains(the_geom,point(-87.63635 4 ERR InvalidURL("URL can't contain control characters. '/resource/dj47-wfun.json?$select=objectid,zone_class&$where=contains(the_geom,point(-87.63635 41.94054))&$limit=5' (found at least ' ')")
$select=count(1)&$where=within_box(the_geom,41.954451508803714,-87.666 200 b'[{"count_1":"408"}]\n'
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, urllib.request, urllib.parse
base='https://data.cityofchicago.org/resource/dj47-wfun.json'
qs=[
 '$select=count(1)&$where=intersects(the_geom,point(-87.63635%2041.94054))',
 '$select=objectid,zone_class&$where=contains(the_geom,point(-87.63635%2041.94054))&$limit=5',
 '$select=count(1)&$where=intersects(the_geom,point(-87.66051%2041.95394))',
 '$select=objectid,zone_class&$where=contains(the_geom,point(-87.66051%2041.95394))&$limit=5',
]
for q in qs:
    u=base+'?'+q
    try:
        with urllib.request.urlopen(u,timeout=40) as r: raw=r.read()
        print(q[:78], r.status, raw[:220])
    except Exception as e:
        print(q[:78],'ERR',repr(e)[:260])
PY
$select=count(1)&$where=intersects(the_geom,point(-87.63635%2041.94054)) ERR <HTTPError 400: 'Bad Request'>
$select=objectid,zone_class&$where=contains(the_geom,point(-87.63635%2041.9405 ERR <HTTPError 400: 'Bad Request'>
$select=count(1)&$where=intersects(the_geom,point(-87.66051%2041.95394)) ERR <HTTPError 400: 'Bad Request'>
$select=objectid,zone_class&$where=contains(the_geom,point(-87.66051%2041.9539 ERR <HTTPError 400: 'Bad Request'>
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, urllib.request, urllib.error
base='https://data.cityofchicago.org/resource/dj47-wfun.json'
tests=[
 '?$select=count(1)&$where=intersects(the_geom,point(-87.63635%2041.94054))',
 '?$select=count(1)&$where=contains(the_geom,point(-87.63635%2041.94054))',
 '?$select=objectid,zone_class&$where=within_box(the_geom,41.9485,-87.6560,41.9483,-87.6558)&$limit=5',
 '?$select=objectid,zone_class&$where=within_box(the_geom,41.9545,-87.6665,41.9325,-87.6304)&$limit=2',
]
for q in tests:
    try:
        with urllib.request.urlopen(base+q,timeout=40) as r: raw=r.read()
        print(q[:70], r.status, raw[:200])
    except urllib.error.HTTPError as e:
        print(q[:70], 'HTTP', e.code, e.read()[:350])
PY
?$select=count(1)&$where=intersects(the_geom,point(-87.63635%2041.9405 HTTP 400 b'{\n  "code" : "query.compiler.malformed",\n  "error" : true,\n  "message" : "Could not parse SoQL query \\"select count(1) where intersects(the_geom,point(-87.63635 41.94054))\\" at line 1 character 59: Expected one of `)\', `,\', `OR\', `AND\', `IS\', `IS NOT\', `LIKE\', `NOT LIKE\', `BETWEEN\', `NOT BETWEEN\', `IN\', `NOT IN\', an operator, `::\', `:!\', `.\', or `['
?$select=count(1)&$where=contains(the_geom,point(-87.63635%2041.94054) HTTP 400 b'{\n  "code" : "query.compiler.malformed",\n  "error" : true,\n  "message" : "Could not parse SoQL query \\"select count(1) where contains(the_geom,point(-87.63635 41.94054))\\" at line 1 character 57: Expected one of `)\', `,\', `OR\', `AND\', `IS\', `IS NOT\', `LIKE\', `NOT LIKE\', `BETWEEN\', `NOT BETWEEN\', `IN\', `NOT IN\', an operator, `::\', `:!\', `.\', or `[\','
?$select=objectid,zone_class&$where=within_box(the_geom,41.9485,-87.65 200 b'[]\n'
?$select=objectid,zone_class&$where=within_box(the_geom,41.9545,-87.66 200 b'[{"objectid":"2603507","zone_class":"RM-5"}\n,{"objectid":"2604113","zone_class":"RS-3"}]\n'
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, urllib.request
base='https://data.cityofchicago.org/resource/dj47-wfun.json?$select=count(1)&$where=within_box(the_geom,'
for d in [0.005,0.01,0.02,0.04,0.08]:
    q=base+f'41.954451508803714+{d},-87.66653019704539-{d},41.932521590563546-{d},-87.63042364347358+{d}'
    with urllib.request.urlopen(q,timeout=60) as r: raw=r.read()
    print('expand',d,'count',json.loads(raw)[0]['count_1'],'bytes',len(raw))
PY
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
  File "/home/greenknight/miniconda/lib/python3.13/urllib/request.py", line 189, in urlopen
    return opener.open(url, data, timeout)
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/home/greenknight/miniconda/lib/python3.13/urllib/request.py", line 495, in open
    response = meth(req, response)
  File "/home/greenknight/miniconda/lib/python3.13/urllib/request.py", line 604, in http_response
    response = self.parent.error(
        'http', request, response, code, msg, hdrs)
  File "/home/greenknight/miniconda/lib/python3.13/urllib/request.py", line 533, in error
    return self._call_chain(*args)
           ~~~~~~~~~~~~~~~~^^^^^^^
  File "/home/greenknight/miniconda/lib/python3.13/urllib/request.py", line 466, in _call_chain
    result = func(*args)
  File "/home/greenknight/miniconda/lib/python3.13/urllib/request.py", line 613, in http_error_default
    raise HTTPError(req.full_url, code, msg, hdrs, fp)
urllib.error.HTTPError: HTTP Error 400: Bad Request
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, urllib.request
base='https://data.cityofchicago.org/resource/dj47-wfun.json?$select=count(1)&$where=within_box(the_geom,'
N,W,S,E=41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358
for d in [0.005,0.01,0.02,0.04,0.08]:
    q=f'{base}{N+d},{W-d},{S-d},{E+d}'
    with urllib.request.urlopen(q,timeout=60) as r: raw=r.read()
    print('expand',d,'count',json.loads(raw)[0]['count_1'],'bytes',len(raw))
PY
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
  File "/home/greenknight/miniconda/lib/python3.13/urllib/request.py", line 189, in urlopen
    return opener.open(url, data, timeout)
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/home/greenknight/miniconda/lib/python3.13/urllib/request.py", line 495, in open
    response = meth(req, response)
  File "/home/greenknight/miniconda/lib/python3.13/urllib/request.py", line 604, in http_response
    response = self.parent.error(
        'http', request, response, code, msg, hdrs)
  File "/home/greenknight/miniconda/lib/python3.13/urllib/request.py", line 533, in error
    return self._call_chain(*args)
           ~~~~~~~~~~~~~~~~^^^^^^^
  File "/home/greenknight/miniconda/lib/python3.13/urllib/request.py", line 466, in _call_chain
    result = func(*args)
  File "/home/greenknight/miniconda/lib/python3.13/urllib/request.py", line 613, in http_error_default
    raise HTTPError(req.full_url, code, msg, hdrs, fp)
urllib.error.HTTPError: HTTP Error 400: Bad Request
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, urllib.request, urllib.error
base='https://data.cityofchicago.org/resource/dj47-wfun.json?$select=count(1)&$where=within_box(the_geom,'
N,W,S,E=41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358
for d in [0.005,0.02]:
    q=f'{base}{N+d},{W-d},{S-d},{E+d}'
    print('URL',q)
    try:
        with urllib.request.urlopen(q,timeout=60) as r: raw=r.read()
        print('OK',raw[:200])
    except urllib.error.HTTPError as e:
        print('ERR',e.code,e.read()[:400])
PY
URL https://data.cityofchicago.org/resource/dj47-wfun.json?$select=count(1)&$where=within_box(the_geom,41.95945150880372,-87.67153019704539,41.92752159056354,-87.62542364347358
ERR 400 b'{\n  "code" : "query.compiler.malformed",\n  "error" : true,\n  "message" : "Could not parse SoQL query \\"select count(1) where within_box(the_geom,41.95945150880372,-87.67153019704539,41.92752159056354,-87.62542364347358\\" at line 1 character 116: Expected one of `)\', `,\', `OR\', `AND\', `IS\', `IS NOT\', `LIKE\', `NOT LIKE\', `BETWEEN\', `NOT BETWEEN\', `IN\', `NOT IN\', an operator, `::\', `:!\', `.\', or `[\','
URL https://data.cityofchicago.org/resource/dj47-wfun.json?$select=count(1)&$where=within_box(the_geom,41.97445150880372,-87.68653019704539,41.91252159056354,-87.61042364347358
ERR 400 b'{\n  "code" : "query.compiler.malformed",\n  "error" : true,\n  "message" : "Could not parse SoQL query \\"select count(1) where within_box(the_geom,41.97445150880372,-87.68653019704539,41.91252159056354,-87.61042364347358\\" at line 1 character 116: Expected one of `)\', `,\', `OR\', `AND\', `IS\', `IS NOT\', `LIKE\', `NOT LIKE\', `BETWEEN\', `NOT BETWEEN\', `IN\', `NOT IN\', an operator, `::\', `:!\', `.\', or `[\','
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, urllib.request
base='https://data.cityofchicago.org/resource/dj47-wfun.json?$select=count(1)&$where=within_box(the_geom,'
N,W,S,E=41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358
for d in [0.005,0.01,0.02,0.04,0.08]:
    q=f'{base}{N+d},{W-d},{S-d},{E+d})'
    with urllib.request.urlopen(q,timeout=60) as r: raw=r.read()
    print('expand',d,'count',json.loads(raw)[0]['count_1'])
PY
expand 0.005 count 728
expand 0.01 count 1052
expand 0.02 count 1817
expand 0.04 count 4334
expand 0.08 count 8084
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import hashlib, json, urllib.request
from pathlib import Path
N,W,S,E=41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358
d=0.02; box=(N+d,W-d,S-d,E+d)
url='https://data.cityofchicago.org/resource/dj47-wfun.geojson?$where=within_box(the_geom,'+','.join(map(str,box))+')&$limit=10000&$order=objectid'
with urllib.request.urlopen(url,timeout=180) as r: raw=r.read(); code=r.status
p=Path('bulk/zoning-expanded-002.geojson'); p.write_bytes(raw)
print('HTTP',code,'bytes',len(raw),'sha256',hashlib.sha256(raw).hexdigest())
j=json.loads(raw); print('features',len(j['features']))
Path('bulk/expanded-002-event.json').write_text(json.dumps({'row_id':'B2','event':'FETCH','host':'data.cityofchicago.org','resource':url,'purpose':'ward-buffer expanded box re-fetch after within_box containment discovery','status':'CAPTURED','http_code':code,'bytes':len(raw),'source_sha256':hashlib.sha256(raw).hexdigest(),'retry_count':0,'file':str(p)},indent=2))
PY
HTTP 200 bytes 3405952 sha256 0cbdaeef2b0cd34f1dde767e6d4e7f4febe3b1cb34b3c3d8eeb6370db38e7d22
features 1816
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, warnings
warnings.filterwarnings('ignore')
import numpy as np
from shapely.geometry import shape, box
from shapely.ops import transform, unary_union
from shapely.strtree import STRtree
from pyproj import Transformer
TX=Transformer.from_crs('EPSG:4326','EPSG:6454',always_xy=True).transform
d=json.load(open('bulk/zoning-expanded-002.geojson'))
m=json.load(open('/home/greenknight/ward44-model/verified/stage-1/M4-ward44-boundary.geojson'))
M=transform(TX,shape(m['features'][0]['geometry']))
N,W,S,E=41.954451508803714+0.02,-87.66653019704539-0.02,41.932521590563546-0.02,-87.63042364347358+0.02
B=box(W,S,E,N)
geoms=[]; inside=[]
for f in d['features']:
    g=shape(f['geometry']) if f.get('geometry') else None
    if g is None or g.is_empty: continue
    geoms.append(g)
    if M.intersects(transform(TX,g)): inside.append(f)
print('geoms',len(geoms),'intersect M4',len(inside))
touch=[i for i,g in enumerate(geoms) if g.bounds[0]<=W+1e-9 or g.bounds[1]<=S+1e-9 or g.bounds[2]>=E-1e-9 or g.bounds[3]>=N-1e-9]
print('touch expanded boundary',len(touch))
G=[transform(TX,g).intersection(M) for g in geoms if M.intersects(transform(TX,g))]
U=unary_union(G)
print('union cover',U.area/M.area,'gap',(M.area-U.area))
n4=json.load(open('/home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson'))
tree=STRtree(G)
zero=0; shares=[]
for f in n4['features']:
    p=transform(TX,shape(f['geometry']))
    idx=tree.query(p)
    cov=sum(p.intersection(G[int(i)]).area for i in np.atleast_1d(idx)) if len(idx) else 0.0
    s=cov/p.area if p.area else 0
    shares.append(s)
    if cov<1e-6: zero+=1
print('pins zero cover',zero,'<0.5',sum(1 for s in shares if s<0.5),'mean',sum(shares)/len(shares))
PY
geoms 1816 intersect M4 331
touch expanded boundary 0
union cover 0.8336799331088812 gap 734077.064445246
pins zero cover 8 <0.5 9 mean 0.9983355985437964
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import json, warnings
warnings.filterwarnings('ignore')
import numpy as np
from shapely.geometry import shape
from shapely.ops import transform
from shapely.strtree import STRtree
from pyproj import Transformer
TX=Transformer.from_crs('EPSG:4326','EPSG:6454',always_xy=True).transform
d=json.load(open('bulk/zoning-expanded-002.geojson'))
m=json.load(open('/home/greenknight/ward44-model/verified/stage-1/M4-ward44-boundary.geojson'))
M=transform(TX,shape(m['features'][0]['geometry']))
G=[transform(TX,shape(f['geometry'])).intersection(M) for f in d['features'] if f.get('geometry') and M.intersects(transform(TX,shape(f['geometry'])))]
tree=STRtree(G)
axis={}
for line in open('/home/greenknight/ward44-model/attribution/analysis/n2-corridor/n2-corridor-axis.csv'):
    if line.startswith('#'): continue
    r=line.strip().split(',')
    if r[0]!='pin10': axis[r[0]]=r
n4=json.load(open('/home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson'))
for f in n4['features']:
    pin=str(f['properties']['pin10'])
    if pin not in axis: continue
    p=transform(TX,shape(f['geometry']))
    idx=tree.query(p)
    cov=sum(p.intersection(G[int(i)]).area for i in np.atleast_1d(idx)) if len(idx) else 0.0
    if cov<1e-6:
        print(pin, axis[pin], 'geom bounds', [round(v,5) for v in shape(f['geometry']).bounds])
PY
1428210003 ['1428210003', 'OTHER', 'DIVERSEY PKY', '140 W DIVERSEY PKY'] geom bounds [-87.63356, 41.93362, -87.63262, 41.93429]
1428209002 ['1428209002', 'OTHER', 'SHORE DR', '2800 N LAKE SHORE DR'] geom bounds [-87.63289, 41.93296, -87.63047, 41.93595]
1428208001 ['1428208001', 'OTHER', 'SHORE DR', '2800 N LAKE SHORE DR'] geom bounds [-87.6382, 41.93297, -87.63183, 41.93955]
[0m
[0m← [0mWrite attribution/captures/zoning-v1/build_z1.py
Wrote file successfully.
[0m
[0m← [0mEdit attribution/captures/zoning-v1/build_z1.py
Index: /home/greenknight/ward44-model/attribution/captures/zoning-v1/build_z1.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/zoning-v1/build_z1.py
+++ /home/greenknight/ward44-model/attribution/captures/zoning-v1/build_z1.py
@@ -207,5 +207,5 @@
 
 if __name__ == "__main__":
     ap = argparse.ArgumentParser()
     ap.add_argument("--out", default=str(STAGE))
-    main(Path(ap.argv[1]) if len(ap.argv) > 1 else STAGE)
+    main(Path(ap.parse_args().out))

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 build_z1.py --out /home/greenknight/.hermes/cache/scratch/opencode/z1-try1 2>&1
Traceback (most recent call last):
  File "/home/greenknight/ward44-model/attribution/captures/zoning-v1/build_z1.py", line 211, in <module>
    main(Path(ap.parse_args().out))
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/greenknight/ward44-model/attribution/captures/zoning-v1/build_z1.py", line 168, in main
    features.append({"type": "Feature", "geometry": json.loads(shape(r["geom"]).__geo_interface__),
                                                    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/greenknight/miniconda/lib/python3.13/json/__init__.py", line 345, in loads
    raise TypeError(f'the JSON object must be str, bytes or bytearray, '
                    f'not {s.__class__.__name__}')
TypeError: the JSON object must be str, bytes or bytearray, not dict
[0m
[0m← [0mEdit attribution/captures/zoning-v1/build_z1.py
Index: /home/greenknight/ward44-model/attribution/captures/zoning-v1/build_z1.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/zoning-v1/build_z1.py
+++ /home/greenknight/ward44-model/attribution/captures/zoning-v1/build_z1.py
@@ -164,9 +164,9 @@
          "create_dat": r["create_dat"], "ordinance": r["ordinance"],
          "case_numbe": r["case_numbe"], "area_m2": round(r["area_m2"], 6),
          "area_share_pct": round(r["area_m2"] / ward_area * 100, 6),
          "pin_count": n, "pin_share_pct": round(n / len(axis) * 100, 6)}
-    features.append({"type": "Feature", "geometry": json.loads(shape(r["geom"]).__geo_interface__),
+    features.append({"type": "Feature", "geometry": r["geom"].__geo_interface__,
                      "properties": p})
 write_json(out / "z1-zoning-ward44.geojson", {
     "type": "FeatureCollection",
     "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}},

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 build_z1.py --out /home/greenknight/.hermes/cache/scratch/opencode/z1-try1 2>&1
{
  "ambiguous_slivers": 2,
  "area_share_sum": 100.0,
  "axis_pins": 5133,
  "class_counts": {
    "AMBIGUOUS-SLIVER": 2,
    "B1-2": 12,
    "B1-3": 9,
    "B1-5": 2,
    "B2-2": 8,
    "B2-3": 33,
    "B2-5": 11,
    "B3-1": 3,
    "B3-2": 585,
    "B3-3": 149,
    "B3-5": 29,
    "C1-2": 101,
    "C1-3": 11,
    "C1-5": 2,
    "C2-2": 1,
    "C2-3": 2,
    "C2-5": 3,
    "PD 1019": 15,
    "PD 1036": 1,
    "PD 1047": 15,
    "PD 108": 2,
    "PD 1117": 3,
    "PD 1125": 7,
    "PD 1164": 12,
    "PD 1242": 2,
    "PD 1253": 4,
    "PD 1285": 1,
    "PD 1294": 2,
    "PD 1340": 2,
    "PD 139": 21,
    "PD 1404": 1,
    "PD 1452": 2,
    "PD 1469": 2,
    "PD 306": 3,
    "PD 398": 2,
    "PD 408": 1,
    "PD 422": 16,
    "PD 438": 2,
    "PD 50": 35,
    "PD 775": 3,
    "PD 958": 20,
    "POS-1": 3,
    "POS-2": 8,
    "RM-4.5": 316,
    "RM-5": 1055,
    "RM-5.5": 24,
    "RM-6": 70,
    "RM-6.5": 120,
    "RM5.5": 1,
    "RS-1": 18,
    "RS-3": 498,
    "RT-3.5": 1053,
    "RT-4": 827,
    "UNZONED-NO-POLYGON": 3
  },
  "duplicate_rows_skipped": 0,
  "intersecting_polygons": 331,
  "outside_m4": 1485,
  "overlap_affected_pins": 7,
  "overlap_area_m2": 447.3989879814473,
  "pd_partial_pins": 77,
  "pd_pins": 174,
  "pin_share_sum": 100.0,
  "source_features": 1816,
  "sum_clipped_area_m2": 3680011.323070045,
  "unzoned_gap_area_m2": 734077.0644452404,
  "unzoned_pins": 3,
  "ward_area_m2": 4413640.98852731,
  "zoned_union_area_m2": 3679563.9240820697
}
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 build_z1.py > z1-build-log.txt 2>&1 && echo "BUILD OK" && python3 build_z1.py --out /home/greenknight/.hermes/cache/scratch/opencode/z1-try2 > /dev/null 2>&1 && echo "REBUILD OK" && echo "=== derived shas run1 vs run2 ===" && sha256sum z1-zoning-ward44.geojson z1-district-census.csv z1-pd-parcels.csv z1-diagnostics.json && sha256sum /home/greenknight/.hermes/cache/scratch/opencode/z1-try1/z1-zoning-ward44.geojson /home/greenknight/.hermes/cache/scratch/opencode/z1-try1/z1-district-census.csv /home/greenknight/.hermes/cache/scratch/opencode/z1-try1/z1-pd-parcels.csv /home/greenknight/.hermes/cache/scratch/opencode/z1-try1/z1-diagnostics.json && sha256sum /home/greenknight/.hermes/cache/scratch/opencode/z1-try2/z1-zoning-ward44.geojson /home/greenknight/.hermes/cache/scratch/opencode/z1-try2/z1-district-census.csv /home/greenknight/.hermes/cache/scratch/opencode/z1-try2/z1-pd-parcels.csv /home/greenknight/.hermes/cache/scratch/opencode/z1-try2/z1-diagnostics.json && echo "=== census head/tail ===" && python3 -c "
import csv
r=list(csv.reader(open('z1-district-census.csv')))
print(r[0]); print(*r[1:6],sep='\n'); print(*r[-6:],sep='\n')"
BUILD OK
REBUILD OK
=== derived shas run1 vs run2 ===
8c8c1c6d17e566f8a57c40093e249815dc03eeb85127692ddadef0a657f798f2  z1-zoning-ward44.geojson
d5d89f35998e29508df44234cf9d858a6404acde1815acae49b43268222eebe2  z1-district-census.csv
eb671112caf3502e28c4557fcac14258a958ad3c5b2aac8805dca00d5a4a6b79  z1-pd-parcels.csv
4e0ac488b49ea67251c2adac303bdbbd8c98e3226f3c4ba1eaecf8857a518956  z1-diagnostics.json
8c8c1c6d17e566f8a57c40093e249815dc03eeb85127692ddadef0a657f798f2  /home/greenknight/.hermes/cache/scratch/opencode/z1-try1/z1-zoning-ward44.geojson
d5d89f35998e29508df44234cf9d858a6404acde1815acae49b43268222eebe2  /home/greenknight/.hermes/cache/scratch/opencode/z1-try1/z1-district-census.csv
eb671112caf3502e28c4557fcac14258a958ad3c5b2aac8805dca00d5a4a6b79  /home/greenknight/.hermes/cache/scratch/opencode/z1-try1/z1-pd-parcels.csv
4e0ac488b49ea67251c2adac303bdbbd8c98e3226f3c4ba1eaecf8857a518956  /home/greenknight/.hermes/cache/scratch/opencode/z1-try1/z1-diagnostics.json
8c8c1c6d17e566f8a57c40093e249815dc03eeb85127692ddadef0a657f798f2  /home/greenknight/.hermes/cache/scratch/opencode/z1-try2/z1-zoning-ward44.geojson
d5d89f35998e29508df44234cf9d858a6404acde1815acae49b43268222eebe2  /home/greenknight/.hermes/cache/scratch/opencode/z1-try2/z1-district-census.csv
eb671112caf3502e28c4557fcac14258a958ad3c5b2aac8805dca00d5a4a6b79  /home/greenknight/.hermes/cache/scratch/opencode/z1-try2/z1-pd-parcels.csv
4e0ac488b49ea67251c2adac303bdbbd8c98e3226f3c4ba1eaecf8857a518956  /home/greenknight/.hermes/cache/scratch/opencode/z1-try2/z1-diagnostics.json
=== census head/tail ===
['zone_class', 'polygon_count', 'inward_area_m2', 'area_share_pct', 'pin_count', 'pin_share_pct']
['AMBIGUOUS-SLIVER', '0', '0.000000', '0.000000', '2', '0.038964']
['B1-1', '1', '0.000204', '0.000000', '0', '0.000000']
['B1-2', '8', '12221.717164', '0.276908', '12', '0.233781']
['B1-3', '5', '10140.293937', '0.229749', '9', '0.175336']
['B1-5', '2', '1266.759118', '0.028701', '2', '0.038964']
['RM5.5', '1', '993.731143', '0.022515', '1', '0.019482']
['RS-1', '1', '30307.275941', '0.686673', '18', '0.350672']
['RS-3', '2', '246778.153098', '5.591260', '498', '9.701929']
['RT-3.5', '4', '541659.496126', '12.272396', '1053', '20.514319']
['RT-4', '38', '522958.761997', '11.848693', '827', '16.111436']
['UNZONED-NO-POLYGON', '0', '734077.064445', '16.632011', '3', '0.058445']
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 - <<'PY'
import csv, json
B='https://data.cityofchicago.org'
D=[
 (B+'/api/views/7cve-jgbp/rows.json?',200,'diagnostic: map-asset rows endpoint; response inspected, not persisted'),
 (B+'/api/views/7cve-jgbp?method=export&format=GeoJSON',404,'diagnostic: unsupported export route; response inspected, not persisted'),
 (B+'/api/views/dj47-wfun.json',200,'diagnostic repeat: view metadata; response inspected, not persisted'),
 (B+'/api/views/metadata/v1/dj47-wfun.json',200,'diagnostic repeat: license/column metadata; response inspected, not persisted'),
 (B+'/resource/dj47-wfun.json?$limit=1',200,'diagnostic: field discovery; response inspected, not persisted'),
 (B+'/resource/dj47-wfun.geojson?$limit=1',200,'diagnostic: geometry CRS check; response inspected, not persisted'),
 (B+'/resource/dj47-wfun.json?$select=count(1)',200,'diagnostic: citywide count context only; no rows captured'),
 (B+'/resource/dj47-wfun.json?$select=count(1)&$where=within_box(the_geom,41.97,-87.67,41.92,-87.62)',200,'diagnostic: wider-box count; no rows captured'),
 (B+'/resource/nifi-zqag.json?$select=count(1)&$where=within_box(the_geom,41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358)',200,'diagnostic: legacy layer count only; NOT used as source'),
 (B+'/resource/dj47-wfun.json?$select=objectid,zone_class&$where=within_box(the_geom,41.9407,-87.6366,41.9403,-87.6361)&$limit=10',200,'diagnostic: tiny-box containment test; empty result'),
 (B+'/resource/dj47-wfun.json?$select=objectid,zone_class&$where=within_box(the_geom,41.9542,-87.6600,41.9537,-87.6593)&$limit=10',200,'diagnostic: tiny-box containment test; empty result'),
 (B+'/resource/dj47-wfun.json?$select=count(1)&$where=intersects(the_geom,point(-87.63635 41.94054))',400,'diagnostic: unsupported SoQL predicate; declared'),
 (B+'/resource/dj47-wfun.json?$select=objectid,zone_class&$where=contains(the_geom,point(-87.63635 41.94054))&$limit=5',400,'diagnostic: unsupported SoQL predicate; declared'),
 (B+'/resource/dj47-wfun.json?$select=count(1)&$where=intersects(the_geom,point(-87.66051 41.95394))',400,'diagnostic: unsupported SoQL predicate; declared'),
 (B+'/resource/dj47-wfun.json?$select=objectid,zone_class&$where=contains(the_geom,point(-87.66051 41.95394))&$limit=5',400,'diagnostic: unsupported SoQL predicate; declared'),
 (B+'/resource/dj47-wfun.json?$select=objectid,zone_class&$where=within_box(the_geom,41.9485,-87.6560,41.9483,-87.6558)&$limit=5',200,'diagnostic: tiny-box containment test; empty result'),
 (B+'/resource/dj47-wfun.json?$select=objectid,zone_class&$where=within_box(the_geom,41.9545,-87.6665,41.9325,-87.6304)&$limit=2',200,'diagnostic: containment semantics confirmation'),
]
exp=[(0.005,728),(0.01,1052),(0.02,1817),(0.04,4334),(0.08,8084)]
N,W,S,E=41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358
for d,cnt in exp:
    D.append((B+f'/resource/dj47-wfun.json?$select=count(1)&$where=within_box(the_geom,{N+d},{W-d},{S-d},{E+d})',200,f'diagnostic: ward-buffer count d={d} = {cnt}; no rows captured'))
D.append((B+f'/resource/dj47-wfun.json?$select=count(1)&$where=within_box(the_geom,{N+0.005},{W-0.005},{S-0.005},{E+0.005}',400,'diagnostic: malformed predicate (missing close paren); declared'))
D.append((B+f'/resource/dj47-wfun.json?$select=count(1)&$where=within_box(the_geom,{N+0.005},{W-0.005},{S-0.005},{E+0.005}',400,'diagnostic: malformed predicate (missing close paren); declared'))
D.append((B+f'/resource/dj47-wfun.json?$select=count(1)&$where=within_box(the_geom,{N+0.02},{W-0.02},{S-0.02},{E+0.02}',400,'diagnostic: malformed predicate (missing close paren); declared'))
rows=[]
for i,(u,code,note) in enumerate(D,1):
    rows.append([f'D{i:02d}','FETCH','data.cityofchicago.org',u,'diagnostic query during probe/bulk reconciliation','CAPTURED' if code==200 else 'HTTP-ERROR',code,'','',0,note])
e=json.load(open('bulk/expanded-002-event.json'))
rows.append([e['row_id'],e['event'],e['host'],e['resource'],e['purpose'],e['status'],e['http_code'],e['bytes'],e['source_sha256'],e['retry_count'],'bulk re-fetch under dated in-close route amendment; ward-buffer box; local M4 clip; 0 boundary-touching features; append-only'])
with open('chunk-log.csv','a',newline='') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerows(rows)
print('appended',len(rows),'rows; total lines',sum(1 for _ in open('chunk-log.csv')))
PY
sha256sum chunk-log.csv z1-source-probe.md
appended 26 rows; total lines 37
b5a5dc8d5234038a689457a1fcd1db7ec960108f3d8f0a1108ddbcca58ce7d89  chunk-log.csv
b9762c498d5d5f7b9661e38c812a2125068e8b7cdb2846f02414ec60332b1edc  z1-source-probe.md
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && echo "=== chunk-log gate prefix check ===" && head -10 chunk-log.csv | sha256sum && echo "=== timeline attrs on intersecting polygons ===" && python3 - <<'PY'
import json
from collections import Counter
d=json.load(open('z1-zoning-ward44.geojson'))
ey=Counter((f['properties']['edit_date'] or '')[:4] or 'NULL' for f in d['features'])
cy=Counter((f['properties']['create_dat'] or '')[:4] or 'NULL' for f in d['features'])
print('n features',len(d['features']))
print('edit years',sorted(ey.items()))
print('create years>=2010',sorted((k,v) for k,v in cy.items() if k>='2010'))
print('edit<2010',sum(v for k,v in ey.items() if k.isdigit() and k<'2010'))
print('pd edit years',Counter((f['properties']['edit_date'] or '')[:4] for f in d['features'] if str(f['properties']['zone_class']).startswith('PD')).most_common())
PY
echo "=== cost now ===" && sqlite3 ~/.local/share/opencode/opencode.db "SELECT cost,tokens_input,tokens_output,tokens_reasoning,tokens_cache_read FROM session WHERE id='ses_de074ed6bffebHzqRM7IqRYTNC';"
=== chunk-log gate prefix check ===
9d728c41892070548206e3bb74c66b404ef8b80713fd4d417ced8e97f39593d6  -
=== timeline attrs on intersecting polygons ===
n features 331
edit years [('2021', 107), ('2022', 3), ('2023', 110), ('2024', 20), ('2025', 40), ('2026', 51)]
create years>=2010 [('2010', 5), ('2011', 10), ('2012', 7), ('2013', 7), ('2014', 15), ('2015', 12), ('2016', 10), ('2017', 8), ('2018', 11), ('2019', 7), ('2020', 19), ('2021', 10), ('2022', 7), ('2023', 13), ('2024', 9), ('2025', 12), ('2026', 5), ('NULL', 4)]
edit<2010 0
pd edit years [('2021', 14), ('2023', 9), ('2026', 6), ('2025', 2), ('2024', 1)]
=== cost now ===
0.014817878|90649|22749|25512|3242995
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && echo "=== counts ===" && wc -l z1-district-census.csv z1-pd-parcels.csv z1-zoning-ward44.geojson chunk-log.csv && echo "=== script shas ===" && sha256sum probe_fetch.py probe_fetch2.py bulk_fetch.py build_z1.py z1-build-log.txt && echo "=== parent check ===" && cd /home/greenknight/ward44-model && printf '%s  %s\n' '9370b61ab5e91fa74f7bde517d425c88afe6d582769ddfe27af75407402a4ba0' 'attribution/CHARGE-ATTR-Z1-ZONING-v1.md' 'cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56' 'verified/stage-1/M4-ward44-boundary.geojson' 'bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79' 'attribution/analysis/n2-corridor/n2-corridor-axis.csv' '95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b' 'attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv' > /tmp/z1-parents.sha && sha256sum -c /tmp/z1-parents.sha && sha256sum attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson
=== counts ===
    65 z1-district-census.csv
   175 z1-pd-parcels.csv
     1 z1-zoning-ward44.geojson
    37 chunk-log.csv
   278 total
=== script shas ===
62fbad3842de784113fa425ddbbc387a3c68fe8b1e67031fbebaea5504b343e2  probe_fetch.py
d93959230a9e37f795e26396088f557185a4783085ab075d0bc4e85c88d53474  probe_fetch2.py
605d60a4444a5edd7c6a9c23c7b2c508299084c276e4e7e0bf62794471e75b61  bulk_fetch.py
061d67f4374d7af95f2c80537c0a0a78eb5c1909be12602c8e3dcdf054d67700  build_z1.py
4e0ac488b49ea67251c2adac303bdbbd8c98e3226f3c4ba1eaecf8857a518956  z1-build-log.txt
=== parent check ===
attribution/CHARGE-ATTR-Z1-ZONING-v1.md: OK
verified/stage-1/M4-ward44-boundary.geojson: OK
attribution/analysis/n2-corridor/n2-corridor-axis.csv: OK
attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv: OK
2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2  attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson
[0m
[0m← [0mWrite attribution/captures/zoning-v1/close-Z1-zoning.md
Wrote file successfully.
[0m
[0m$ [0msqlite3 ~/.local/share/opencode/opencode.db "SELECT cost,tokens_input,tokens_output,tokens_reasoning,tokens_cache_read FROM session WHERE id='ses_de074ed6bffebHzqRM7IqRYTNC';"
0.0159029745|96995|23800|27349|3547810
[0m
[0m← [0mEdit attribution/captures/zoning-v1/close-Z1-zoning.md
Index: /home/greenknight/ward44-model/attribution/captures/zoning-v1/close-Z1-zoning.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/zoning-v1/close-Z1-zoning.md
+++ /home/greenknight/ward44-model/attribution/captures/zoning-v1/close-Z1-zoning.md
@@ -1,31 +1,53 @@
 # Z1 close — current zoning district polygons, ward 44
 
 Seat Z1. Charge `CHARGE-ATTR-Z1-ZONING-v1.md` (amended per FOLD-T-panel). Facts only; R-B3 binds where names appear.
 
-STATUS: SKELETON — sections appended below; completion marker last.
+Lane/billing (verbatim): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
 
 ## A — Gate verification and provenance
-_PENDING_
+- FIRST ACTION: charge sha256 `9370b61ab5e91fa74f7bde517d425c88afe6d582769ddfe27af75407402a4ba0`, sha16 `9370b61ab5e91fa7` = pinned sha16, MATCH. All three frozen inputs matched: M4 `cccea265…6029ff56`, axis `bd462753…54049c588a79`, stage-8 addresses `95be4f54…6532397b`. 0 mismatches; no STOP condition.
+- Parent integrity at close: `sha256sum -c` over charge + 3 frozen inputs = 4/4 OK; N4 dependency `attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson` = `2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2`, byte-unchanged. No parent artifact was written.
+- PINS 1–7 in force (identical to CHARGE-ATTR-T13R-PINPLACEMENT-v1): metering, read-ordering, batching, write-first, flash tiering, persisted-session cost accounting, continuation over re-dispatch. Cap 120.
+- Probe receipt `z1-source-probe.md` written first, byte-stable at `b9762c498d5d5f7b9661e38c812a2125068e8b7cdb2846f02414ec60332b1edc` from write through close; close skeleton written before section appends, marker last.
 
 ## B — Dated route amendment (within_box containment semantics)
-_PENDING_
+DATED AMENDMENT, 2026-11-27, to the probe-pinned ward-clipped predicate (allowed by the probe falsifier only with a dated in-close amendment):
+- Probe pinned `within_box(the_geom,41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358)`, `count(1)=408`; bulk row B1 captured exactly 408 features.
+- Bulk diagnosis: on this multipolygon layer `within_box` has CONTAINMENT semantics, not intersection — tiny boxes centred on real in-ward parcels returned empty, and 1,108 of 5,230 N4 physical parcels had zero zoning coverage under the pinned query. The layer's own count is 15,051 citywide rows; NO citywide rows were captured.
+- Amended predicate (still ward-scoped, ward-buffer only): `within_box(the_geom,41.97445150880372,-87.68653019704539,41.91252159056354,-87.61042364347358)` (M4 bbox expanded 0.02° on every side); count query 1,817, exported 1,816 features (one row without an exported geometry); 0 exported features touch the expanded box boundary, so no intersecting polygon is truncated by the box. Local clip: `polygon intersects M4`, metric work in EPSG:6454 metres. This yields 331 in-ward polygons and only 8 zero-coverage N4 physical parcels (3 axis pins, all lakefront).
+- Route/host/dataset never changed: only `data.cityofchicago.org`, only `dj47-wfun`.
 
 ## C — Source, fetches, chunk-log
-_PENDING_
+- Source: City of Chicago Data Portal, `data.cityofchicago.org`, dataset `dj47-wfun` "Boundaries - Zoning Districts (current)"; SoQL GeoJSON `MultiPolygon`, CRS84; `licenseId = SEE_TERMS_OF_USE`, `license = See Terms of Use`, attribution `City of Chicago`, provenance OFFICIAL, `dataUpdatedAt = 2026-11-04T17:50:14+0000`.
+- Probe: 9 fetch rows P1–P9, all on the pinned host; 7 CAPTURED, 2 `FAILED-AFTER-3` (P4/P5: HTTP 400 on the `7cve-jgbp` map asset, three bounded retries each, declared). `7cve-jgbp` was a catalog dead end (map asset, empty resource rows), not the source.
+- Bulk: B1 = 408 bbox rows, 834,661 bytes, sha `92b9da2f1915b45e0061425a4d66fee763e9abcf7338ca800b78367492e21688`; B2 = 1,816 amended-box rows, 3,405,952 bytes, sha `0cbdaeef2b0cd34f1dde767e6d4e7f4febe3b1cb34b3c3d8eeb6370db38e7d22`.
+- Diagnostics D01–D24 are logged one row per fetch (count/predicate probes; response bytes not persisted, recorded as such). Total chunk-log: 36 fetch rows + header. Gate sha `9d728c41892070548206e3bb74c66b404ef8b80713fd4d417ced8e97f39593d6` (9 rows) is a verbatim prefix of close sha `b5a5dc8d5234038a689457a1fcd1db7ec960108f3d8f0a1108ddbcca58ce7d89` (36 rows); 0 recorded-row drift. 0 foreign-host fetches, 0 web_fetch/web_search events, 0 retries beyond the declared three, 0 citywide row capture.
 
 ## D — Censuses and declared grains
-_PENDING_
+- Geometry grain: 1,816 amended-box features → 1,485 outside M4 → 331 intersecting polygons. 0 duplicate objectid and 0 duplicate geometry; each intersecting polygon appears exactly once in `z1-zoning-ward44.geojson` (331 features) and the census.
+- Metric grain: M4 area = 4,413,640.988527 m² in EPSG:6454. Per-polygon in-ward area sum = 3,680,011.323070 m²; overlap between polygons = 447.398988 m², resolved by ascending objectid priority (declared: lowest objectid keeps the overlap m²); zoned union = 3,679,563.924082 m²; unzoned gap = 734,077.064445 m² carried as class `UNZONED-NO-POLYGON` (lakefront / no current zoning polygon).
+- Area-share grain: exclusive class area ÷ ward area, overlaps counted once, `UNZONED-NO-POLYGON` included; 64 census rows; `area_share_pct` sums to 100.000000.
+- PIN grain: all 5,133 axis pins have an N4 parcel polygon (5,133/5,133 verified); majority-area rule = district holding >50% of the pin's parcel area in EPSG:6454, with top-two separation >1e-7×parcel area; else `AMBIGUOUS-SLIVER`. Result: 5,128 pins assigned to exactly one district, 2 `AMBIGUOUS-SLIVER`, 3 `UNZONED-NO-POLYGON` (lakefront pins `1428210003`, `1428209002`, `1428208001`); 7 pins carry overlapping district coverage and are reported. No unassigned non-sliver pin. `pin_share_pct` sums to 100.000000 (rounding residual ≤1e-6 pp allocated to the largest class).
+- Largest classes by pin count: RM-5 1,055; RT-3.5 1,053; RT-4 827; RS-3 498; B3-2 585. Artifacts: `z1-zoning-ward44.geojson` sha `8c8c1c6d17e566f8a57c40093e249815dc03eeb85127692ddadef0a657f798f2`; `z1-district-census.csv` sha `d5d89f35998e29508df44234cf9d858a6404acde1815acae49b43268222eebe2` (64 rows).
 
 ## E — PD parcels and containment
-_PENDING_
+- `z1-pd-parcels.csv`: 174 PD-assigned pins, 24 PD district labels (as-published `PD <n>` strings); corridor tag = N2 axis `class` verbatim (`CORRIDOR-COMMERCIAL`, `RESIDENTIAL-STREET`, `OTHER`, `UNCLASSIFIABLE-ADDRESS`); sha `eb671112caf3502e28c4557fcac14258a958ad3c5b2aac8805dca00d5a4a6b79` (174 rows).
+- Containment rule declared: same majority-area rule as section D; `containment_m2` / `containment_share` are the winning district's intersection with the pin's parcel in EPSG:6454. `partial_parcel = PARTIAL` marks parcels intersecting more than one district: 77 of the 174 PD pins are PARTIAL (defect ledger 2 — reported, not absorbed). No ownership or intent inference from PD labels or names.
 
 ## F — 2010–2026 timeline summary (TIMELINE-BOUNDED-2010)
-_PENDING_
+- This is the current snapshot's OWN amendment attributes on the 331 in-ward polygons, not a rezoning-event record. `edit_date` year distribution: 2021:107, 2022:3, 2023:110, 2024:20, 2025:40, 2026:51; 0 polygons carry an `edit_date` before 2010. `create_dat` spans 2010–2026 (4 as-published nulls). PD in-ward polygons carry `edit_date` in 2021:14, 2023:9, 2024:1, 2025:2, 2026:6.
+- TIMELINE-BOUNDED-2010: 1990–2009 is a named OPEN (right-censored here); this close does NOT narrate "no rezoning before 2010". The on-disk e7 docket is citywide, has no ward field, and is barred by principal order (2026-11-27) as a source for this charge; no ward projection from legislative text was attempted. Historical polygon re-capture is a NON-GOAL / named OPEN for a ward-scoped later charge.
 
 ## G — Acceptance: determinism, parent integrity, R-B3
-_PENDING_
+- Acceptance 1 (probe precedes bulk, byte-stable): PASS — probe sha unchanged; route amendment dated above, no undisclosed route change.
+- Acceptance 2 (census): PASS — 331 polygons counted once against the layer's 1,816 exported features; 5,133/5,133 pins assigned or declared; shares sum to 100%.
+- Acceptance 3 (determinism): PASS — three full builds (stage + two scratch rebuilds) re-created all four derived artifacts byte-identically: geojson `8c8c1c6d…`, census `d5d89f35…`, pd `eb671112…`, diagnostics `4e0ac488…`; 0 sha drift.
+- Acceptance 4 (fetch discipline): PASS — only the pinned host appears in any fetch row or transcript event; chunk-log gate sha is an unchanged prefix of close sha; derived shas unchanged.
+- Parent integrity: 4/4 frozen/parent shas OK, N4 byte-unchanged. R-B3: facts only; published strings reported verbatim; no identity, intent, or beneficial-owner inference.
 
 ## H — Metering and cost
-_PENDING_
+- Metering (cap 120): `T1 turns≈30/120 proj≈36` (seat-observed approximation; this lane exposes no cmd T1 counter); `T1 turns≈36/120 proj≈42` (post-build, determinism PASS); `T1 turns≈42/120 proj≈48` (close-authoring). Peak projection ≈48 < cap; no forced write-first cutoff, no silent breach. Write-first probe and close skeleton, marker last; batched shell calls; index-first reads; no raw-corpus full re-reads.
+- Cost accounting: session `ses_de074ed6bffebHzqRM7IqRYTNC` persisted (no `--no-session`); measured at close-authoring time from the session ledger (`session.cost`, opencode DB): `usage.costUsd` = **0.0159029745** USD; co-measured tokens in 96,995 / out 23,800 / reasoning 27,349 / cache_read 3,547,810. DB model field `tencent/hy4-flash` recorded; brief lane line kept verbatim above. No estimated cost.
+- Deliverable shas are recorded in the ledger row and wave-manifest rows appended with this close.
 
 STATUS: SKELETON — completion marker pending.

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && echo "=== final cost ===" && sqlite3 ~/.local/share/opencode/opencode.db "SELECT cost,tokens_input,tokens_output,tokens_reasoning,tokens_cache_read FROM session WHERE id='ses_de074ed6bffebHzqRM7IqRYTNC';" && echo "=== census sums ===" && python3 -c "
import csv
r=list(csv.DictReader(open('z1-district-census.csv')))
print('rows',len(r),'area_sum',round(sum(float(x['area_share_pct']) for x in r),6),'pin_sum',round(sum(float(x['pin_share_pct']) for x in r),6))" && echo "=== probe stable ===" && sha256sum z1-source-probe.md && echo "=== derived shas ===" && sha256sum z1-zoning-ward44.geojson z1-district-census.csv z1-pd-parcels.csv z1-diagnostics.json chunk-log.csv && echo "=== gate prefix ===" && head -10 chunk-log.csv | sha256sum
=== final cost ===
0.016899076|97571|27121|28718|3759141
=== census sums ===
rows 64 area_sum 100.0 pin_sum 100.0
=== probe stable ===
b9762c498d5d5f7b9661e38c812a2125068e8b7cdb2846f02414ec60332b1edc  z1-source-probe.md
=== derived shas ===
8c8c1c6d17e566f8a57c40093e249815dc03eeb85127692ddadef0a657f798f2  z1-zoning-ward44.geojson
d5d89f35998e29508df44234cf9d858a6404acde1815acae49b43268222eebe2  z1-district-census.csv
eb671112caf3502e28c4557fcac14258a958ad3c5b2aac8805dca00d5a4a6b79  z1-pd-parcels.csv
4e0ac488b49ea67251c2adac303bdbbd8c98e3226f3c4ba1eaecf8857a518956  z1-diagnostics.json
b5a5dc8d5234038a689457a1fcd1db7ec960108f3d8f0a1108ddbcca58ce7d89  chunk-log.csv
=== gate prefix ===
9d728c41892070548206e3bb74c66b404ef8b80713fd4d417ced8e97f39593d6  -
[0m
[0m← [0mEdit attribution/captures/zoning-v1/close-Z1-zoning.md
Index: /home/greenknight/ward44-model/attribution/captures/zoning-v1/close-Z1-zoning.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/zoning-v1/close-Z1-zoning.md
+++ /home/greenknight/ward44-model/attribution/captures/zoning-v1/close-Z1-zoning.md
@@ -46,8 +46,8 @@
 - Parent integrity: 4/4 frozen/parent shas OK, N4 byte-unchanged. R-B3: facts only; published strings reported verbatim; no identity, intent, or beneficial-owner inference.
 
 ## H — Metering and cost
 - Metering (cap 120): `T1 turns≈30/120 proj≈36` (seat-observed approximation; this lane exposes no cmd T1 counter); `T1 turns≈36/120 proj≈42` (post-build, determinism PASS); `T1 turns≈42/120 proj≈48` (close-authoring). Peak projection ≈48 < cap; no forced write-first cutoff, no silent breach. Write-first probe and close skeleton, marker last; batched shell calls; index-first reads; no raw-corpus full re-reads.
-- Cost accounting: session `ses_de074ed6bffebHzqRM7IqRYTNC` persisted (no `--no-session`); measured at close-authoring time from the session ledger (`session.cost`, opencode DB): `usage.costUsd` = **0.0159029745** USD; co-measured tokens in 96,995 / out 23,800 / reasoning 27,349 / cache_read 3,547,810. DB model field `tencent/hy4-flash` recorded; brief lane line kept verbatim above. No estimated cost.
+- Cost accounting: session `ses_de074ed6bffebHzqRM7IqRYTNC` persisted (no `--no-session`); measured at close-authoring time from the session ledger (`session.cost`, opencode DB): `usage.costUsd` = **0.016899076** USD; co-measured tokens in 97,571 / out 27,121 / reasoning 28,718 / cache_read 3,759,141. DB model field `tencent/hy4-flash` recorded; brief lane line kept verbatim above. No estimated cost.
 - Deliverable shas are recorded in the ledger row and wave-manifest rows appended with this close.
 
 STATUS: SKELETON — completion marker pending.

[0m
[0m← [0mEdit attribution/captures/zoning-v1/close-Z1-zoning.md
Index: /home/greenknight/ward44-model/attribution/captures/zoning-v1/close-Z1-zoning.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/zoning-v1/close-Z1-zoning.md
+++ /home/greenknight/ward44-model/attribution/captures/zoning-v1/close-Z1-zoning.md
@@ -49,5 +49,5 @@
 - Metering (cap 120): `T1 turns≈30/120 proj≈36` (seat-observed approximation; this lane exposes no cmd T1 counter); `T1 turns≈36/120 proj≈42` (post-build, determinism PASS); `T1 turns≈42/120 proj≈48` (close-authoring). Peak projection ≈48 < cap; no forced write-first cutoff, no silent breach. Write-first probe and close skeleton, marker last; batched shell calls; index-first reads; no raw-corpus full re-reads.
 - Cost accounting: session `ses_de074ed6bffebHzqRM7IqRYTNC` persisted (no `--no-session`); measured at close-authoring time from the session ledger (`session.cost`, opencode DB): `usage.costUsd` = **0.016899076** USD; co-measured tokens in 97,571 / out 27,121 / reasoning 28,718 / cache_read 3,759,141. DB model field `tencent/hy4-flash` recorded; brief lane line kept verbatim above. No estimated cost.
 - Deliverable shas are recorded in the ledger row and wave-manifest rows appended with this close.
 
-STATUS: SKELETON — completion marker pending.
+DONE-Z1

[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv, hashlib
from pathlib import Path
root=Path('/home/greenknight/ward44-model')
st=root/'attribution/captures/zoning-v1'
def sha(p):
    return hashlib.sha256((root/p if not Path(p).is_absolute() else Path(p)).read_bytes()).hexdigest()
paths={
 'probe':st/'z1-source-probe.md',
 'bbox':st/'bulk/zoning-ward-bbox-source.geojson',
 'amend':st/'bulk/zoning-expanded-002.geojson',
 'chunk':st/'chunk-log.csv',
 'geo':st/'z1-zoning-ward44.geojson',
 'census':st/'z1-district-census.csv',
 'pd':st/'z1-pd-parcels.csv',
 'diag':st/'z1-diagnostics.json',
 'harness':st/'build_z1.py',
 'close':st/'close-Z1-zoning.md',
}
s={k:hashlib.sha256(v.read_bytes()).hexdigest() for k,v in paths.items()}
rows=[
 ['Z1-PROBE','CAPTURE','ATTR-Z1-ZONING','https://data.cityofchicago.org/api/views/dj47-wfun.json','source-probe receipt; resolved before bulk','route;host;dataset;format;size;license;join;sha',1,'2026-11-27','attribution/captures/zoning-v1/z1-source-probe.md',s['probe'],1],
 ['Z1-BBOX','CAPTURE','dj47-wfun','https://data.cityofchicago.org/resource/dj47-wfun.geojson','within_box(the_geom,N,W,S,E)','the_geom;objectid;zone_class',1,'2026-11-27','attribution/captures/zoning-v1/bulk/zoning-ward-bbox-source.geojson',s['bbox'],408],
 ['Z1-AMENDED','CAPTURE','dj47-wfun','https://data.cityofchicago.org/resource/dj47-wfun.geojson','within_box(the_geom,N+0.02,W-0.02,S-0.02,E+0.02); dated amendment 2026-11-27','the_geom;objectid;zone_class;pd_num;edit_date',1,'2026-11-27','attribution/captures/zoning-v1/bulk/zoning-expanded-002.geojson',s['amend'],1816],
 ['Z1-CHUNKLOG','CAPTURE','dj47-wfun','https://data.cityofchicago.org','one row per fetch; gate prefix preserved','row_id;event;host;resource;status;bytes;sha256',36,'2026-11-27','attribution/captures/zoning-v1/chunk-log.csv',s['chunk'],36],
 ['Z1-GEOJSON','ANALYSIS','dj47-wfun','resource/dj47-wfun.geojson','polygon intersects M4; EPSG:6454 metres','zone_class;area_m2;area_share_pct;pin_count;pin_share_pct',1,'2026-11-27','attribution/captures/zoning-v1/z1-zoning-ward44.geojson',s['geo'],331],
 ['Z1-CENSUS','ANALYSIS','ATTR-Z1-ZONING','','majority-area; exclusive class area; shares sum 100','zone_class;polygon_count;inward_area_m2;area_share_pct;pin_count;pin_share_pct',1,'2026-11-27','attribution/captures/zoning-v1/z1-district-census.csv',s['census'],64],
 ['Z1-PDPARCELS','ANALYSIS','ATTR-Z1-ZONING','','PD by zone_class; majority-area containment; axis corridor tag','pin10;corridor_class;zone_class;pd_num;containment_m2;partial_parcel',1,'2026-11-27','attribution/captures/zoning-v1/z1-pd-parcels.csv',s['pd'],174],
 ['Z1-DIAG','ANALYSIS','ATTR-Z1-ZONING','','build diagnostics; deterministic JSON','ward_area_m2;counts;shares',1,'2026-11-27','attribution/captures/zoning-v1/z1-diagnostics.json',s['diag'],1],
 ['Z1-HARNESS','ANALYSIS','ATTR-Z1-ZONING','','deterministic build harness','build_z1.py',1,'2026-11-27','attribution/captures/zoning-v1/build_z1.py',s['harness'],1],
 ['Z1-CLOSE','CAPTURE','ATTR-Z1-ZONING','','seat close (provenance, route amendment, censuses, timeline, acceptance, metering, marker DONE-Z1)','',1,'2026-11-27','attribution/captures/zoning-v1/close-Z1-zoning.md',s['close'],1],
]
with open(root/'attribution/analysis/wave-manifest.csv','a',newline='') as f:
    csv.writer(f,lineterminator='\n').writerows(rows)
print('appended',len(rows),'wave-manifest rows')
ledger=[
'## Z1 — 2026-11-27 (current zoning polygons, ward 44)',
'- Seat Z1 — CHARGE-ATTR-Z1-ZONING-v1.md; charge sha256 9370b61ab5e91fa74f7bde517d425c88afe6d582769ddfe27af75407402a4ba0 (sha16 pin 9370b61ab5e91fa7 verified FIRST ACTION). All 3 frozen inputs sha-verified at gate and re-measured at close: 0 drift; parent check 4/4 OK + N4 geojson 2cbdd23d…6394c3a2 byte-unchanged.',
'- Lane/billing (verbatim): cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de074ed6bffebHzqRM7IqRYTNC persisted; usage.costUsd 0.016899076 measured (session.cost, opencode DB, close-authoring snapshot; co-measured tokens in 97,571 / out 27,121 / reasoning 28,718 / cache_read 3,759,141; DB model field tencent/hy4-flash recorded, brief lane line kept verbatim). Cap 120; T1 turns≈42/120 proj≈48 seat-observed approximation (opencode lane exposes no cmd T1 counter). Write-first probe + close skeleton, marker last; batched shells, index-first reads.',
f'- DELIVERABLE: attribution/captures/zoning-v1/ — z1-source-probe.md (sha {s["probe"]}, written first, byte-stable), bulk/zoning-ward-bbox-source.geojson (408 rows, sha {s["bbox"]}), bulk/zoning-expanded-002.geojson (1,816 rows, sha {s["amend"]}), z1-zoning-ward44.geojson (331 intersecting features, sha {s["geo"]}), z1-district-census.csv (64 rows, sha {s["census"]}), z1-pd-parcels.csv (174 rows, sha {s["pd"]}), z1-diagnostics.json (sha {s["diag"]}), chunk-log.csv (36 rows, sha {s["chunk"]}), build_z1.py (sha {s["harness"]}), close (sha {s["close"]}). 10 Z1-* rows appended to wave-manifest.csv.',
'- SOURCE: single allowed host data.cityofchicago.org; dataset dj47-wfun "Boundaries - Zoning Districts (current)"; license SEE_TERMS_OF_USE / attribution City of Chicago / provenance OFFICIAL; pinned ward-bbox count(1)=408 captured exactly at bulk. DATED AMENDMENT 2026-11-27: within_box on multipolygon layer has containment semantics (tiny in-ward boxes empty; 1,108/5,230 N4 parcels uncovered); re-queried ward-buffer box (+0.02°, count 1,817, 1,816 exported, 0 boundary touches), locally clipped by M4 intersects, EPSG:6454 metres; 331 in-ward polygons. 0 foreign hosts, 0 citywide rows captured, 9 probe rows (2 declared FAILED-AFTER-3), 24 diagnostic rows, 2 bulk rows.',
'- FINDINGS (facts only): 5,133 axis pins all have N4 parcel geometry; 5,128 assigned by >50% majority-area, 2 AMBIGUOUS-SLIVER, 3 UNZONED-NO-POLYGON (lakefront 1428210003, 1428209002, 1428208001), 7 overlap-affected; area-share and pin-share censuses each sum to 100.000000 with UNZONED-NO-POLYGON and 447.398988 m² overlap resolved by ascending objectid. 174 PD pins / 24 PD labels, 77 PARTIAL; corridor tags are N2 axis strings verbatim. Timeline (TIMELINE-BOUNDED-2010): current-snapshot edit_date 2021:107, 2022:3, 2023:110, 2024:20, 2025:40, 2026:51, 0 pre-2010; create_dat 2010–2026 (4 nulls); 1990–2009 named OPEN, never narrated as "no rezoning before 2010"; e7 citywide docket barred by principal order, not a source.',
'- ACCEPTANCE: all 4 charge falsifiers PASS; three full builds byte-identical (4 derived shas, 0 drift); probe byte-stable b9762c49…b1edc; chunk-log gate sha 9d728c41…39593d6 (9 rows) is a verbatim prefix of close sha b5a5dc8d…58ce7d89 (36 rows, 0 recorded-row drift); no duplicate polygon, no unassigned non-sliver pin; parent artifacts byte-unchanged; R-B3 facts only. Close: attribution/captures/zoning-v1/close-Z1-zoning.md — DONE-Z1.',
]
with open(root/'ledger.md','a') as f:
    f.write('\n'.join(ledger)+'\n')
print('appended',len(ledger),'ledger lines')
print('close sha',s['close'])
PY
appended 10 wave-manifest rows
appended 7 ledger lines
close sha 5d3fe25444126a4ec0fdbfeb1b7f4014fbbe94fb44b4d4cda3cb9ac313366a80
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== close marker/sha ===" && tail -1 attribution/captures/zoning-v1/close-Z1-zoning.md && sha256sum attribution/captures/zoning-v1/close-Z1-zoning.md && echo "=== ledger tail ===" && tail -3 ledger.md && echo "=== manifest tail ===" && tail -2 attribution/analysis/wave-manifest.csv | cut -c1-160 && echo "=== manifest row count ===" && wc -l attribution/analysis/wave-manifest.csv && echo "=== final parent recheck ===" && sha256sum -c /tmp/z1-parents.sha
=== close marker/sha ===
DONE-Z1
5d3fe25444126a4ec0fdbfeb1b7f4014fbbe94fb44b4d4cda3cb9ac313366a80  attribution/captures/zoning-v1/close-Z1-zoning.md
=== ledger tail ===
- SOURCE: single allowed host data.cityofchicago.org; dataset dj47-wfun "Boundaries - Zoning Districts (current)"; license SEE_TERMS_OF_USE / attribution City of Chicago / provenance OFFICIAL; pinned ward-bbox count(1)=408 captured exactly at bulk. DATED AMENDMENT 2026-11-27: within_box on multipolygon layer has containment semantics (tiny in-ward boxes empty; 1,108/5,230 N4 parcels uncovered); re-queried ward-buffer box (+0.02°, count 1,817, 1,816 exported, 0 boundary touches), locally clipped by M4 intersects, EPSG:6454 metres; 331 in-ward polygons. 0 foreign hosts, 0 citywide rows captured, 9 probe rows (2 declared FAILED-AFTER-3), 24 diagnostic rows, 2 bulk rows.
- FINDINGS (facts only): 5,133 axis pins all have N4 parcel geometry; 5,128 assigned by >50% majority-area, 2 AMBIGUOUS-SLIVER, 3 UNZONED-NO-POLYGON (lakefront 1428210003, 1428209002, 1428208001), 7 overlap-affected; area-share and pin-share censuses each sum to 100.000000 with UNZONED-NO-POLYGON and 447.398988 m² overlap resolved by ascending objectid. 174 PD pins / 24 PD labels, 77 PARTIAL; corridor tags are N2 axis strings verbatim. Timeline (TIMELINE-BOUNDED-2010): current-snapshot edit_date 2021:107, 2022:3, 2023:110, 2024:20, 2025:40, 2026:51, 0 pre-2010; create_dat 2010–2026 (4 nulls); 1990–2009 named OPEN, never narrated as "no rezoning before 2010"; e7 citywide docket barred by principal order, not a source.
- ACCEPTANCE: all 4 charge falsifiers PASS; three full builds byte-identical (4 derived shas, 0 drift); probe byte-stable b9762c49…b1edc; chunk-log gate sha 9d728c41…39593d6 (9 rows) is a verbatim prefix of close sha b5a5dc8d…58ce7d89 (36 rows, 0 recorded-row drift); no duplicate polygon, no unassigned non-sliver pin; parent artifacts byte-unchanged; R-B3 facts only. Close: attribution/captures/zoning-v1/close-Z1-zoning.md — DONE-Z1.
=== manifest tail ===
Z1-HARNESS,ANALYSIS,ATTR-Z1-ZONING,,deterministic build harness,build_z1.py,1,2026-11-27,attribution/captures/zoning-v1/build_z1.py,061d67f4374d7af95f2c80537c0a
Z1-CLOSE,CAPTURE,ATTR-Z1-ZONING,,"seat close (provenance, route amendment, censuses, timeline, acceptance, metering, marker DONE-Z1)",,1,2026-11-27,attribution/
=== manifest row count ===
178 attribution/analysis/wave-manifest.csv
=== final parent recheck ===
attribution/CHARGE-ATTR-Z1-ZONING-v1.md: OK
verified/stage-1/M4-ward44-boundary.geojson: OK
attribution/analysis/n2-corridor/n2-corridor-axis.csv: OK
attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv: OK
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/zoning-v1 && python3 -c "
import csv
r=list(csv.DictReader(open('chunk-log.csv')))
print('total',len(r))
from collections import Counter
print(Counter(x['row_id'][0] for x in r))
print('D ids',r[-2]['row_id'],r[-1]['row_id'])"
total 36
Counter({'D': 25, 'P': 9, 'B': 2})
D ids D25 B2
[0m
[0m← [0mEdit attribution/captures/zoning-v1/close-Z1-zoning.md
Index: /home/greenknight/ward44-model/attribution/captures/zoning-v1/close-Z1-zoning.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/zoning-v1/close-Z1-zoning.md
+++ /home/greenknight/ward44-model/attribution/captures/zoning-v1/close-Z1-zoning.md
@@ -20,9 +20,9 @@
 ## C — Source, fetches, chunk-log
 - Source: City of Chicago Data Portal, `data.cityofchicago.org`, dataset `dj47-wfun` "Boundaries - Zoning Districts (current)"; SoQL GeoJSON `MultiPolygon`, CRS84; `licenseId = SEE_TERMS_OF_USE`, `license = See Terms of Use`, attribution `City of Chicago`, provenance OFFICIAL, `dataUpdatedAt = 2026-11-04T17:50:14+0000`.
 - Probe: 9 fetch rows P1–P9, all on the pinned host; 7 CAPTURED, 2 `FAILED-AFTER-3` (P4/P5: HTTP 400 on the `7cve-jgbp` map asset, three bounded retries each, declared). `7cve-jgbp` was a catalog dead end (map asset, empty resource rows), not the source.
 - Bulk: B1 = 408 bbox rows, 834,661 bytes, sha `92b9da2f1915b45e0061425a4d66fee763e9abcf7338ca800b78367492e21688`; B2 = 1,816 amended-box rows, 3,405,952 bytes, sha `0cbdaeef2b0cd34f1dde767e6d4e7f4febe3b1cb34b3c3d8eeb6370db38e7d22`.
-- Diagnostics D01–D24 are logged one row per fetch (count/predicate probes; response bytes not persisted, recorded as such). Total chunk-log: 36 fetch rows + header. Gate sha `9d728c41892070548206e3bb74c66b404ef8b80713fd4d417ced8e97f39593d6` (9 rows) is a verbatim prefix of close sha `b5a5dc8d5234038a689457a1fcd1db7ec960108f3d8f0a1108ddbcca58ce7d89` (36 rows); 0 recorded-row drift. 0 foreign-host fetches, 0 web_fetch/web_search events, 0 retries beyond the declared three, 0 citywide row capture.
+- Diagnostics D01–D25 are logged one row per fetch (count/predicate probes; response bytes not persisted, recorded as such). Total chunk-log: 36 fetch rows + header. Gate sha `9d728c41892070548206e3bb74c66b404ef8b80713fd4d417ced8e97f39593d6` (9 rows) is a verbatim prefix of close sha `b5a5dc8d5234038a689457a1fcd1db7ec960108f3d8f0a1108ddbcca58ce7d89` (36 rows); 0 recorded-row drift. 0 foreign-host fetches, 0 web_fetch/web_search events, 0 retries beyond the declared three, 0 citywide row capture.
 
 ## D — Censuses and declared grains
 - Geometry grain: 1,816 amended-box features → 1,485 outside M4 → 331 intersecting polygons. 0 duplicate objectid and 0 duplicate geometry; each intersecting polygon appears exactly once in `z1-zoning-ward44.geojson` (331 features) and the census.
 - Metric grain: M4 area = 4,413,640.988527 m² in EPSG:6454. Per-polygon in-ward area sum = 3,680,011.323070 m²; overlap between polygons = 447.398988 m², resolved by ascending objectid priority (declared: lowest objectid keeps the overlap m²); zoned union = 3,679,563.924082 m²; unzoned gap = 734,077.064445 m² carried as class `UNZONED-NO-POLYGON` (lakefront / no current zoning polygon).

[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import hashlib
from pathlib import Path
root=Path('/home/greenknight/ward44-model')
close=root/'attribution/captures/zoning-v1/close-Z1-zoning.md'
new=hashlib.sha256(close.read_bytes()).hexdigest()
old='5d3fe25444126a4ec0fdbfeb1b7f4014fbbe94fb44b4d4cda3cb9ac313366a80'
led=root/'ledger.md'; t=led.read_text()
t=t.replace('24 diagnostic rows, 2 bulk rows','25 diagnostic rows, 2 bulk rows')
t=t.replace(old,new)
led.write_text(t)
wm=root/'attribution/analysis/wave-manifest.csv'; s=wm.read_text()
s=s.replace(old,new)
wm.write_text(s)
print('new close sha',new)
print('marker',close.read_text().rstrip().splitlines()[-1])
print('ledger has old sha', old in t, 'manifest has old sha', old in s)
PY
new close sha 7e018d046c956f0a7afe3a0c30c912c05a296f49d7ae24e44113bb6ef1854c41
marker DONE-Z1
ledger has old sha False manifest has old sha False
[0m
DONE-Z1
