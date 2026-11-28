[0m
> build · tencent/hy4-flash
[0m
[0m$ [0msha256sum /home/greenknight/ward44-model/attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
bbc3e95138dc27fa72c364fcc5ff7df536ebc924d94c0771676317c6fb96c194  /home/greenknight/ward44-model/attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
[0m
Hash matches pin (`bbc3e95138dc27fa`). Reading charge.
[0m→ [0mRead attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
Now verify all frozen-input hashes and the PINS charge. Let me explore the tree and compute hashes in parallel.
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== sha checks ===" && for f in \
  attribution/analysis/n2-corridor/n2-corridor-axis.csv \
  attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv \
  attribution/captures/e6e7-source-manifest.csv \
  attribution/captures/e13-reschar-ward-universe.csv \
  attribution/captures/e14-commval-ward-universe.csv ; do
  if [ -f "$f" ]; then sha256sum "$f"; else echo "MISSING: $f"; fi
done
echo "=== e6-details count ===" && ls -1 attribution/captures/e6-details/ 2>/dev/null | wc -l
echo "=== T13R charge file ===" && ls attribution/*T13R* attribution/**/*T13R* 2>/dev/null
=== sha checks ===
bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79  attribution/analysis/n2-corridor/n2-corridor-axis.csv
b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697  attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
a94264ee20f7fc7603bdd846e042ae08447f67fa19ae2bc398708272faa4e2d6  attribution/captures/e6e7-source-manifest.csv
84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662  attribution/captures/e13-reschar-ward-universe.csv
439ddeba08c538660904e979772f4dd0158a1f9a4bb672008c71f33bc3b87211  attribution/captures/e14-commval-ward-universe.csv
=== e6-details count ===
318
=== T13R charge file ===
attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
[0m
[0m$ [0mcd /home/greenknight/ward44-model && sha256sum attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md && echo "--- expected: ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74 ---" && echo "=== stage dir ===" && ls -la attribution/captures/value-panel-v1/ 2>/dev/null || echo "stage dir absent"
ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74  attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
--- expected: ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74 ---
=== stage dir ===
stage dir absent
[0m
[0m# [0mTodos
[✓] Verify charge + all frozen-input + PINS hashes FIRST
[•] Read context: T13R PINS/R-B3, n2 axis, e6e7 manifest, e13/e14 CSVs, deeds wave1, ledger, wave-manifest, chunk-log conventions
[ ] Run source probe (only ladder hosts); write vp1-source-probe.md receipt FIRST, byte-stable
[ ] Build vp1-market-panel.csv and vp1-sales-panel.csv under conservation + determinism
[ ] Build vp1-crosscheck.csv with raw + distinct grains and dedup declaration
[ ] Determinism: re-derive CSVs to byte-identical sha; verify parent artifacts unchanged
[ ] Write close skeleton first, marker last; metering + usage.costUsd; ledger.md row; wave-manifest rows
[ ] Reply DONE-VP1 and stop
[0m
All hashes verified (charge, 5 frozen inputs, T13R pin, 318 e6-details). Setting up plan and reading context.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== attribution top ===" && ls -la attribution/ && echo "=== captures ===" && ls -la attribution/captures/ && echo "=== analysis ===" && ls -la attribution/analysis/
=== attribution top ===
total 5136
drwxrwxr-x  9 greenknight greenknight   16384 Nov 27 17:26 .
drwxrwxr-x 17 greenknight greenknight    4096 Nov 27 15:44 ..
drwxrwxr-x 33 greenknight greenknight   12288 Nov 27 17:33 analysis
drwxrwxr-x  2 greenknight greenknight    4096 Nov 24 17:57 behavior
drwxrwxr-x 20 greenknight greenknight   20480 Nov 27 18:45 captures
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
-rw-rw-r--  1 greenknight greenknight    9423 Nov 27 19:35 CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
-rw-rw-r--  1 greenknight greenknight    2743 Nov 27 11:28 CHARGE-ATTR-X1-TAX-DELINQUENCY-CAPTURE-v1.md
-rw-rw-r--  1 greenknight greenknight    4959 Nov 27 14:25 CHARGE-ATTR-Z1-ZONING-v1.md
-rw-rw-r--  1 greenknight greenknight   14897 Nov 27 15:19 CHARGE-ATTR-Z2-PROBE-POLICY-TIMELINE-v1.md
-rw-rw-r--  1 greenknight greenknight   19424 Nov 27 16:33 CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1.md
-rw-rw-r--  1 greenknight greenknight    5132 Nov 27 17:26 CHARGE-ATTR-Z4-POLICY-TIMELINE-ASSEMBLY-v1.md
-rw-rw-r--  1 greenknight greenknight    3415 Nov 24 16:33 close-packaging.md
-rw-rw-r--  1 greenknight greenknight    1778 Nov 24 17:45 DISPATCH-ATTR-SCOUT-v1.md
drwxrwxr-x  2 greenknight greenknight    4096 Nov 27 09:58 memos
drwxrwxr-x  2 greenknight greenknight    4096 Nov 25 19:04 notes
-rw-rw-r--  1 greenknight greenknight    5153 Nov 27 19:36 OPEN-CHARGES.md
-rw-rw-r--  1 greenknight greenknight    4953 Nov 24 18:09 RETRIEVAL-SCOUT-TODO.md
drwxrwxr-x  2 greenknight greenknight   16384 Nov 27 19:35 reviews
drwxrwxr-x  3 greenknight greenknight    4096 Nov 25 12:53 scout
-rw-rw-r--  1 greenknight greenknight    8455 Nov 24 16:16 SHELL-LINK-TACTICS.md
-rw-rw-r--  1 greenknight greenknight    2337 Nov 25 20:25 TOKEN-COST-PINS.md
-rw-rw-r--  1 greenknight greenknight 4286959 Nov 24 16:31 ward44-ownership-reference.xlsx
=== captures ===
total 105516
drwxrwxr-x 20 greenknight greenknight    20480 Nov 27 18:45 .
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
drwxrwxr-x  5 greenknight greenknight     4096 Nov 27 18:52 district-boundaries-v1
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
drwxrwxr-x  4 greenknight greenknight     4096 Nov 27 18:47 transit-v1
drwxrwxr-x  3 greenknight greenknight     4096 Nov 27 15:44 z2-policy-probe
drwxrwxr-x  4 greenknight greenknight     4096 Nov 27 16:42 z3-elms-timeline-v1
drwxrwxr-x  4 greenknight greenknight     4096 Nov 27 18:34 zoning-v1
=== analysis ===
total 428
drwxrwxr-x 33 greenknight greenknight 12288 Nov 27 17:33 .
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
-rw-rw-r--  1 greenknight greenknight 59163 Nov 27 18:55 wave-manifest.csv
drwxrwxr-x  2 greenknight greenknight  4096 Nov 27 17:34 z4-policy-timeline
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== ledger files ===" && find . -iname '*ledger*' -type f 2>/dev/null && echo "=== chunk-log files ===" && find . -iname '*chunk-log*' -type f 2>/dev/null && echo "=== wave-manifest head ===" && sed -n '1,5p' attribution/analysis/wave-manifest.csv && echo "=== close-packaging ===" && cat attribution/close-packaging.md
=== ledger files ===
./attribution/analysis/enforcement-outcomes/e17-outcome-ledger.csv
./ledger.md
=== chunk-log files ===
./attribution/captures/e13e14-chunk-log.csv
./attribution/captures/z3-elms-timeline-v1/chunk-log.csv
./attribution/captures/isbe-county-permits-v2/chunk-log.csv
./attribution/captures/district-boundaries-v1/chunk-log.csv
./attribution/captures/e1-chunk-log.csv
./attribution/captures/parcel-geometry-v1/chunk-log.csv
./attribution/captures/zoning-v1/chunk-log.csv
./attribution/captures/building-footprints-v1/chunk-log.csv
./attribution/captures/crs-deeds-corridor-baseline-v1/chunk-log.csv
./attribution/captures/assessor-parcel-addresses-v1/chunk-log.csv
./attribution/captures/z2-policy-probe/chunk-log.csv
./attribution/captures/isbe-d2-receipts-v2/chunk-log.csv
./attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv
./attribution/captures/transit-v1/chunk-log.csv
./dossier-2e/slices/historical/chunk-log-historical.csv
./dossier-2e/slices/context/chunk-log-context.csv
./dossier-2e/slices/chunk-log.csv
=== wave-manifest head ===
slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count
E16-REDUCT,ANALYSIS,ATTR-ANA-E16,,,practitioner_key;certified_reduction_dollars;distinct_pins;appeal_events;dollar_share;HHI,1,2026-11-25,attribution/analysis/reduction-market/e16-concentration.csv,5d61832033b5f729faba7eff6b1d224744b33558b6f60f1ca97b28b468ba808c,529
E17-ENFORCE,ANALYSIS,ATTR-ANA-E17,,,case_disposition;events;events_n;imposed_fine_n;imposed_fine_median;imposed_fine_sum;admin_costs_n;admin_costs_median;admin_costs_sum,1,2026-11-25,attribution/analysis/enforcement-outcomes/e17-outcome-ledger.csv,6fa4018f8786f7fe5ea9bca1e4adcc5549cd1a282f7bf4e00d67d8c4353c714f,8
E18-FINEGAP,ANALYSIS,ATTR-ANA-E18,,,metric;bin_type;bin;n;dollar_sum;bin_low;bin_high;median_usd,1,2026-11-25,attribution/analysis/fine-gap/e18-fine-distribution.csv,3c06d09710c7d5bb420e81e55a6fb81d56795c964caaf71601c2fbbb62467c49,85
E19-CONDTRANS,ANALYSIS,ATTR-ANA-E19,,,axis;value;pins;snapshots;years;n,1,2026-11-25,attribution/analysis/condition-transitions/e19-panel-census.csv,1b766aa896342ae11d30971f1107d7c42d2a014866adf80c0cbb18c7025d85ac,2965
=== close-packaging ===
# close-packaging.md — PACKAGING MICRO-SEAT (principal-directed convenience
# packaging; labeled ORCHESTRATOR RESCUE on the verification/close leg)

- Deliverable: attribution/ward44-ownership-reference.xlsx (sha256
  a9846a81d24581a74c1afbaf08568d08822d8023f3c3ae8ad53ccd75fce6da59, 4.29MB).
- Seat: tencent/hy4-flash, cap 14 — exit 8 AFTER the workbook was fully
  written; the verification leg died on an openpyxl read-only max_row quirk.
  The orchestrator completed the interrupted leg (its own gate duty) and
  authored this file. The workbook was NOT modified after the seat's write
  (sha measured before verification).
- Writable scope honored: only the xlsx under attribution/ (+ this rescue
  file). No git write by the seat; no deletions; no cost figures.

## Per-sheet status vs source (orchestrator verification, exact)

| sheet | source | rows sheet vs source | header match | spot-checks |
|---|---|---|---|---|
| README | authored (sources table) | 15 content rows | n/a | lists all 7 source shas + quorum statement |
| Reduction by Owner | reduction_by_owner.csv (da18bda6…) | 39,209 / 39,209 PASS | PASS (36/36? 18 cols exact) | first+last data row byte-equal vs CSV: PASS |
| Reduction by Cluster | reduction_by_cluster.csv (5b13d210…) | 5,086 / 5,086 PASS | PASS | — |
| Clusters | ownership_clusters.csv (3828684e…) | 5,086 / 5,086 PASS | PASS | — |
| Class Shifts | class_shifts.csv (11b249c4…) | 239 / 239 PASS | PASS | — |
| Roster | donor_entity_roster.csv (b278f69b…) | 95 / 95 PASS | PASS | — |
| Per-Year History | quoted, close-D3.md §5 verified table | 28 data rows + title/header | PASS (7 cols) | 1999/2000/2001 rows byte-equal to the gate table |
| Decision Outcomes | quoted, appendix §6 + close-D4 §7 | 14 data rows | PASS (8 cols) | every value row carries source_file + section + line |

## Verification method (rescue)
openpyxl read_only iteration for row counts; headers compared cell-for-cell
to the CSV headers; Reduction by Owner first/last data rows compared
field-for-field (string-normalized) against the CSV; quoted sheets read in
full. VERDICT: PASS on all 8 sheets.

## AMBIGUITIES (both readings + reading taken)
1. Sheet cell typing. Reading A: force numeric conversion on all numeric-
   looking cells. Reading B: write values as openpyxl received them from the
   verbatim copy pass. Reading taken: B (the seat wrote clean numerics as
   numbers where the CSV cell was numeric; verification compared as strings,
   which is the lossless comparison).
2. Decision Outcomes "quoted only" scope. Reading A: only the three BOR
   outcome counts. Reading B: also the Assessor-leg year-coverage lines with
   named gate-source rows. Reading taken: B — every row names its source
   file, section, and line, so nothing in the sheet is uncited.

## HANDOFF
- artifact: attribution/ward44-ownership-reference.xlsx
- sha256: a9846a81d24581a74c1afbaf08568d08822d8023f3c3ae8ad53ccd75fce6da59
- per-sheet data rows: README 15 | Reduction by Owner 39,209 |
  Reduction by Cluster 5,086 | Clusters 5,086 | Class Shifts 239 |
  Roster 95 | Per-Year History 28 | Decision Outcomes 14
- Sources all gate-verified artifacts, shas re-verified first action by the
  seat (its log carries the 7-line sha table, 7/7 MATCH).
- No derived figures: the only non-verbatim sheets are the two quoted-census
  sheets, each value carrying its source citation inline.
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== ledger tail ===" && tail -n 25 ledger.md && echo "=== T13R charge (PINS) ===" && cat attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md && echo "=== names register charge (R-B3) ===" && cat attribution/analysis/CHARGE-ATTR-NAMES-REGISTER-v1.md
=== ledger tail ===
- DELIVERABLE: attribution/captures/building-footprints-v1/ — b1-source-probe.md (sha f4a1bf05…3f6628, written first, byte-stable), bulk/footprints-ward44-source.json (9,675 rows, sha c61a08e8…4028b878), b1-footprints-ward44.geojson (6,917 intersecting features, sha 26d77ebf…d90), b1-footprint-by-pin.csv (5,135 rows, sha 8ab05abe…e84), b1-density-by-corridor.csv (5 rows, sha 4760ea89…f575), chunk-log.csv (10 rows, sha b4ed1290…dc7b95), build/verify/fetch harnesses, close (sha 62168782…99befb1). 12 B1-* rows appended to wave-manifest.csv.
- SOURCE: single allowed host data.cityofchicago.org; dataset syp8-uezg "Building Footprints" (City of Chicago), license SEE_TERMS_OF_USE / attribution City of Chicago; ward-clipped within_box M4 bbox count(1)=9,675 pinned at probe; 5 probe fetches + 5 ordered bulk chunks, 0 retries, 0 foreign hosts, 0 full-county download. Vintage caveat: 2015 footprint layer vs 2021 N4 vs 2026 PIN universe (defect 1). No height column (absence declared); year_built/stories/no_stories as-published.
- FINDINGS (facts only): 9,675 bbox rows = 0 dup + 2,758 outside M4 + 6,917 intersecting; centroid→N4 join 6,911 joined / 3 unjoined / 56 ambiguous (declared smallest-area tie rule), 4 footprints on 2 non-axis aggregate pins (1421999001, 1428999001). Universe 2,925 RESIDENTIAL-E13 + 2,208 OUT-OF-UNIVERSE-NON-E13 + 2 NON-AXIS = 5,135; e13 2,795 FOOTPRINT-PRESENT + 130 FOOTPRINT-ABSENT = 2,925 (none neither). Assessor per-PIN latest-year card SUM: 206 multi-card / 200 differing (per-PIN rule); example PIN14 14201080110000 = 3,619+960=4,579 ft²; global-2026 alt 198/194 not used (premise note on example carried in close). ±20% tolerance: OUT-OF-TOL-LOW 2,561 / HIGH 39, WITHIN-LOW 143 / HIGH 36, NO-FOOTPRINT 130, ZERO-ASSESSOR 16, OUT-OF-UNIVERSE 2,210; deltas both ways enumerated, never absorbed. ft²=m²×10.7639 explicit. Ground coverage m²/m² per corridor: COMMERCIAL 0.510648, RESIDENTIAL 0.529990, OTHER 0.432123, UNCLASSIFIABLE 0.062366, WARD 0.472599; GFA/parcel not mixed.
- ACCEPTANCE: independent verifier (no build import) INDEPENDENT-PASS CLEAN — 0 failures over 28 checks; two full builds byte-identical (3 derived shas, 0 drift); probe byte-stable; chunk-log gate sha 253f52d8…6691cb11 (5 rows) is verbatim prefix of close sha b4ed1290…dc7b95 (10 rows, append-only, 0 recorded-row drift); parents 7/7 OK; R-B3 facts only. Close: attribution/captures/building-footprints-v1/close-B1-building-footprints.md — DONE-B1.
## Z1 — 2026-11-27 (current zoning polygons, ward 44)
- Seat Z1 — CHARGE-ATTR-Z1-ZONING-v1.md; charge sha256 9370b61ab5e91fa74f7bde517d425c88afe6d582769ddfe27af75407402a4ba0 (sha16 pin 9370b61ab5e91fa7 verified FIRST ACTION). All 3 frozen inputs sha-verified at gate and re-measured at close: 0 drift; parent check 4/4 OK + N4 geojson 2cbdd23d…6394c3a2 byte-unchanged.
- Lane/billing (verbatim): cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de074ed6bffebHzqRM7IqRYTNC persisted; usage.costUsd 0.016899076 measured (session.cost, opencode DB, close-authoring snapshot; co-measured tokens in 97,571 / out 27,121 / reasoning 28,718 / cache_read 3,759,141; DB model field tencent/hy4-flash recorded, brief lane line kept verbatim). Cap 120; T1 turns≈42/120 proj≈48 seat-observed approximation (opencode lane exposes no cmd T1 counter). Write-first probe + close skeleton, marker last; batched shells, index-first reads.
- DELIVERABLE: attribution/captures/zoning-v1/ — z1-source-probe.md (sha b9762c498d5d5f7b9661e38c812a2125068e8b7cdb2846f02414ec60332b1edc, written first, byte-stable), bulk/zoning-ward-bbox-source.geojson (408 rows, sha 92b9da2f1915b45e0061425a4d66fee763e9abcf7338ca800b78367492e21688), bulk/zoning-expanded-002.geojson (1,816 rows, sha 0cbdaeef2b0cd34f1dde767e6d4e7f4febe3b1cb34b3c3d8eeb6370db38e7d22), z1-zoning-ward44.geojson (331 intersecting features, sha 8c8c1c6d17e566f8a57c40093e249815dc03eeb85127692ddadef0a657f798f2), z1-district-census.csv (64 rows, sha d5d89f35998e29508df44234cf9d858a6404acde1815acae49b43268222eebe2), z1-pd-parcels.csv (174 rows, sha eb671112caf3502e28c4557fcac14258a958ad3c5b2aac8805dca00d5a4a6b79), z1-diagnostics.json (sha 4e0ac488b49ea67251c2adac303bdbbd8c98e3226f3c4ba1eaecf8857a518956), chunk-log.csv (36 rows, sha b5a5dc8d5234038a689457a1fcd1db7ec960108f3d8f0a1108ddbcca58ce7d89), build_z1.py (sha 061d67f4374d7af95f2c80537c0a0a78eb5c1909be12602c8e3dcdf054d67700), close (sha 7e018d046c956f0a7afe3a0c30c912c05a296f49d7ae24e44113bb6ef1854c41). 10 Z1-* rows appended to wave-manifest.csv.
- SOURCE: single allowed host data.cityofchicago.org; dataset dj47-wfun "Boundaries - Zoning Districts (current)"; license SEE_TERMS_OF_USE / attribution City of Chicago / provenance OFFICIAL; pinned ward-bbox count(1)=408 captured exactly at bulk. DATED AMENDMENT 2026-11-27: within_box on multipolygon layer has containment semantics (tiny in-ward boxes empty; 1,108/5,230 N4 parcels uncovered); re-queried ward-buffer box (+0.02°, count 1,817, 1,816 exported, 0 boundary touches), locally clipped by M4 intersects, EPSG:6454 metres; 331 in-ward polygons. 0 foreign hosts, 0 citywide rows captured, 9 probe rows (2 declared FAILED-AFTER-3), 25 diagnostic rows, 2 bulk rows.
- FINDINGS (facts only): 5,133 axis pins all have N4 parcel geometry; 5,128 assigned by >50% majority-area, 2 AMBIGUOUS-SLIVER, 3 UNZONED-NO-POLYGON (lakefront 1428210003, 1428209002, 1428208001), 7 overlap-affected; area-share and pin-share censuses each sum to 100.000000 with UNZONED-NO-POLYGON and 447.398988 m² overlap resolved by ascending objectid. 174 PD pins / 24 PD labels, 77 PARTIAL; corridor tags are N2 axis strings verbatim. Timeline (TIMELINE-BOUNDED-2010): current-snapshot edit_date 2021:107, 2022:3, 2023:110, 2024:20, 2025:40, 2026:51, 0 pre-2010; create_dat 2010–2026 (4 nulls); 1990–2009 named OPEN, never narrated as "no rezoning before 2010"; e7 citywide docket barred by principal order, not a source.
- ACCEPTANCE: all 4 charge falsifiers PASS; three full builds byte-identical (4 derived shas, 0 drift); probe byte-stable b9762c49…b1edc; chunk-log gate sha 9d728c41…39593d6 (9 rows) is a verbatim prefix of close sha b5a5dc8d…58ce7d89 (36 rows, 0 recorded-row drift); no duplicate polygon, no unassigned non-sliver pin; parent artifacts byte-unchanged; R-B3 facts only. Close: attribution/captures/zoning-v1/close-Z1-zoning.md — DONE-Z1.

## Attribution wave — T1 transit-geometry capture leg (2026-11-27) — DONE-T1
- Seat T1 — CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1; charge sha256 025c33ba81835b70da24903e907af0084e72f822f9264db846338eeaa7f0919f (sha16 pin 025c33ba81835b70 verified FIRST ACTION). All 3 frozen inputs (M4 cccea265…6029ff56, axis bd462753…8a79, P1 ad5624e6…f5e69c74) + 2 reuse artifacts (w44_transit_points 9232082a…437de0af3, T2-rail-stations f7786ee7…b106babe) sha-verified at gate and re-measured at close: 0 drift.
- Lane/billing (verbatim from brief): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de064c3a1ffes70p2gZwHzTYl5 persisted; `usage.costUsd` 0.013444021500000002 measured from opencode session DB `session.cost` at close-authoring time (tokens in 148,631 / out 14,595 / reasoning 16,532 / cache read 2,579,062; DB model field tencent/hy4-flash / provider openrouter recorded, brief lane line kept verbatim). Cap 80; flash tier. Write-first probe + close skeleton, marker last.
- DELIVERABLE: `attribution/captures/transit-v1/` — t1-source-probe.md (ef00f31d…6134d9, written first, byte-stable), t1-rail-lines.geojson (8 ward-intersecting features, 6 Brown-labeled, sha 5820bbf8…64bc1), t1-stations.geojson (22 stations within R, 14 Brown, sha d6a95196…f65cd), t1-pin-station-distance.csv (5,133 rows, sha 3b9caf6a…d30e71a), chunk-log.csv (9 fetch rows, sha f0a890cf…8eec0), bulk/stations-source.json (145, sha cdbeb743…c8e7) + bulk/lines-source.json (153, sha c1502a65…b89), build/verify/fetch harnesses, close (ad774d44…76b). Eleven T1-* rows appended to wave-manifest.csv.
- SOURCE: single allowed host data.cityofchicago.org; datasets 3tzw-cg4m (CTA 'L' Rail Stations, 145 points, August 2024 vintage) and xbyr-jnvx (CTA 'L' Rail Lines, 153 multiline features, July 2024 vintage); license "See Terms of Use" / attribution City of Chicago / Data Owner Chicago Transit Authority / provenance OFFICIAL. Join fields station_id+longname and source `lines`/`legend` verified on 5-row samples. 1 discovery + 6 probe + 2 bulk fetches, 0 retries, 0 foreign hosts, 0 geocoder. Shapefile consumed as Socrata GeoJSON resource of the same pinned dataset ids (declared interpretation).
- FINDINGS (facts only): EPSG:6454 metres; PIN point = largest-part P1 representative interior point; pipeline reproduces T2 reference distances exactly (Diversey 7 m, Sheridan 132 m, Fullerton 828 m, Wilson 1,148 m, Lawrence 1,656 m, in-ward four 0 m) while CTA-source points differ by ≤30 m and are reported separately. Radius R=3,000 m from any P1 parcel (not bbox) yields 22 stations; in-ward four confirmed (Addison-North Main=Red, Belmont-North Main=Red/Brown/Purple, Southport=Brown, Wellington=Brown/Purple-Express), Diversey surfaced. Coverage: Paulina (1310, Brown) and Brown-Line Addison ('Addison-Ravenswood' 1440, Brown) PRESENT in CTA source, absent from OSM/S7c — both in the 14-station Brown roster, never silently omitted; probe outside-roster expectations Sheridan/Wilson refined by source to Red and Red/Purple. Band census LE400 2,570 / 400-800 2,035 / 800-1600 526 / GT1600 2 = 5,133, one band per pin, GT1600 pins 1428209002 and 1428210003 named. 10 ADDR-UNKNOWN pins flagged with geometry, 0 dropped; distance range 4.115–1,791.715 m. 8 rail segments intersect M4, 6 Brown-labeled. No bus/ridership/narrative.
- ACCEPTANCE: all 4 charge falsifiers PASS; two full builds byte-identical (3 derived shas, 0 drift); independent verifier INDEPENDENT-PASS CLEAN (0 failures over 24 checks); probe byte-stable; chunk-log gate sha is the unchanged close sha (0 row/byte drift); parents byte-unchanged; R-B3 facts only. Close: attribution/captures/transit-v1/close-T1-transit.md — DONE-T1.
- Seat D1 — CHARGE-ATTR-D1-DISTRICT-BOUNDARIES-v1.md; charge sha256 c42ae332c06b32706b266b04756c1713bbc42093c12a9f8e386d1556f4c345ec (sha16 pin c42ae332c06b3270 verified FIRST ACTION, before any read). Frozen inputs: M4 cccea265…6029ff56 MATCH, axis bd462753…54049c588a79 MATCH, TIF pins path discrepancy recorded (charge names tif-pdfs/tif-pdfs-pins.csv; on-disk attribution/captures/tif-pdfs-pins.csv header-only 50B sha 0b0374e2…0018 pinned at first read; no pre-pinned sha so no STOP). Parent check 5/5 OK + N4 geojson 2cbdd23d…6394c3a2 byte-unchanged.
- Lane/billing (verbatim): cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de064c30affeCl7ndVYyfJH860 persisted; usage.costUsd 0.0102029915 measured (session.cost, opencode DB, close-authoring snapshot; tokens in 110,076 / out 16,397 / reasoning 13,698 / cache_read 1,414,656 / cache_write 0; DB model field tencent/hy4-flash, brief lane line verbatim). Cap 80; T1 turns≈34/80 proj≈42 seat-observed approximation (opencode lane exposes no cmd T1 counter). Write-first probe + close skeleton, marker last; batched shells, index-first reads.
- DELIVERABLE: attribution/captures/district-boundaries-v1/ — d1-source-probe.md (sha 511aaafc0a44a5e55c2b2591b892fd08feddf3d64e2f0d77ce356ea4c0059e8e, written first, byte-stable), bulk/ssa-ward-bbox-source.geojson (5 rows, sha 252492b254e36b94d19c1cbb1c9c6ca47125534d61d528de98ede158de712dff), bulk/tif-ward-bbox-source.geojson (1 row, sha d9cec5d39d513e62b0df6c2297a2d8fa04e4c732f1b0c9c8c4d7df5bcf4789b3), d1-ssa-ward44.geojson (5 features, sha e74304fb21d590336a4248f2e75d19dae96a302c5acb30781a53fc6d1ee4c0c8), d1-tif-ward44.geojson (1 feature, sha 12e0f1712248fcf7980c74ce24f8b2133bcebfbc2257ca041cc02f81c90ce5cb), d1-district-parcels.csv (5,133 rows, sha 6fe4f1c2aa3c67af2ed22c1a6f8b52ea5dd4028e154de67c1e975bffdda9ef11), d1-district-census.csv (7 rows, sha 5aaf8bdd232bd258908c4199824766a487478196a9f1b6ec722fbd911b488310), d1-tif-crosscheck.csv (4,290 rows, sha a75515dade202c611e2170f1bf4791f013721bfeab92faa294b24371b4ccb156), d1-diagnostics.json (sha 66764cb9298eb37f26475a995ba5d5ca1f0124872151cfb45e63c563f59312d7), chunk-log.csv (18 rows, sha c28d0c756409e3e67ecddae81f2f5c711c12ba3fee20b45612db626949294f55), build_d1.py (sha cc5c7f630d764761b187ef79bb2eeaa7fef0258e434a66b43c332c8bd994ef86), verify_d1.py (sha 78f2461c8ab027df614a9984d42cdafe67dc996686faa1350877e1815f6eadfa), close (sha 467ef1fa437afafb21a834db8229e19578e8d0fc677135b1ec6452b6d440b388). 13 D1-* rows appended to wave-manifest.csv.
- SOURCE: single allowed host data.cityofchicago.org; datasets cmr6-dn8c "Boundaries - Special Service Areas" (dataUpdatedAt 2025-12-08T19:38:21+0000) and eejr-xtfb "Boundaries - Tax Increment Financing Districts" (dataUpdatedAt 2026-09-29T17:35:43+0000); license SEE_TERMS_OF_USE / See Terms of Use / attribution City of Chicago / provenance official. Predicate intersects(the_geom, M4-bbox WKT) pinned after within_box containment diagnosis (SSA 1 vs 5, TIF 0 vs 1); local clip intersects M4; EPSG:6454 metres. 16 probe + 2 bulk fetches, all HTTP 200 on pinned host, 0 foreign hosts, 0 citywide rows, bounded retry 3. Chunk-log gate sha 54dcace6ccfca6b8e041b7c67a7e352485fd932edb759a76f22886ff92e0c35f (16 rows) = exact sha of first 17 lines of final 19-line file, 0 recorded-row drift.
- FINDINGS (facts only): 5 SSA districts intersect ward 44 (SSA# 8, SSA#23, SSA#18, SSA#17-2025, SSA#27), 1 TIF (T-180 "Red and Purple Modernization Phase One Project"; ref T-180, approval_d 2016-11-30, expiration 2052-12-31); ward area 4,413,640.988527 m², SSA inward area sum 1,053,720.593021 m², TIF 2,832,378.790385 m². 5,133/5,133 axis pins have N4 geometry. Majority-area rule (>50% of parcel area in EPSG:6454): SSA 1,200 majority / 352 AMBIGUOUS-SLIVER / 3,581 no-district, 44 multi-district pins; TIF 4,255 majority / 35 sliver / 843 no-district. SSA#23 has 23 member pins but 0 majority — reported. SSA levy rate/year NOT-PUBLISHED-IN-LAYER, no levy computed. TIF bidirectional cross-check: PDF pin set EMPTY (0 rows; tif-pdfs-close.md: 0 PDF targets, 0 downloads, 0 PIN rows), polygon-derived 4,290 pins; MATCHED 0, PDF_ONLY 0, POLYGON_ONLY 4,290 enumerated — delta reported, never absorbed; PDF-pin capture a named OPEN. Corridor tags are N2 axis strings verbatim.
- ACCEPTANCE: all 5 charge falsifiers PASS; two full builds byte-identical (6 derived artifact shas, 0 drift); independent verify_d1.py 25/25 PASS, 0 count gaps; probe byte-stable 511aaafc…0059e8e; no duplicate district, no unassigned non-sliver pin; parent artifacts byte-unchanged; R-B3 facts only. Close: attribution/captures/district-boundaries-v1/close-D1-districts.md — DONE-D1.
=== T13R charge (PINS) ===
---
charge_id: CHARGE-ATTR-T13R-PINPLACEMENT-v1
issued: 2026-11-26
issued_by: Silvey (orchestrator)
authority: Dallas (principal) — 2026-11-26 authorization to author the
  placement-gap follow-up after T13B close, including reversal of the T13
  ruling "coordinate/address inference deliberately not used" via a
  deterministic address→PIN crosswalk (no coordinate/geocode inference).
  STAGED — NOT DISPATCHED.
addressee seat: one capture seat + one analysis seat (sequential pipeline)
status: STAGED — NOT DISPATCHED
stage: /home/greenknight/ward44-model/attribution/analysis/

## PRIMARY OBJECTIVE
Close (or bound) the T13B placement gap: 650 of 653 ward-44 wrecking
permit-type rows carry no PIN10 token and are UNPLACED, so precinct-year
wrecking share rests on 3 placed permits. Place the token-less wrecking
rows deterministically against the stage-8 parcel universe via the
Assessor parcel-address bridge; every unplaced row stays UNPLACED.

## FROZEN REFERENCE INPUTS (verify sha FIRST ACTION of each seat)
1. attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv
   sha256 def43f7c5a6ebfefb358b0ee3fc407f0238ce20cae7865579d7aae1ff5cb8329
   (18,336 rows; the T13B analysis corpus)
2. tables/w44_parcels_stage8.csv (5,230 rows; pin10 universe and
   ward_precinct placement target) — record sha at close.
3. T13B outputs under analysis/t13-demolition/ per
   analysis/wave-manifest.csv rows T13B-* — authoritative baseline
   (t13-placement-census.csv sha c3edbd6c84fef5db2144553d53bd9064367309f0743707d31d7ff5a2e1820300).

## CAPTURE SPEC (pre-registration in the charge per standing law)
- Endpoint: https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv
  (Assessor - Parcel Addresses; situs + mailing addresses of Cook County
  parcels, pin10 field included).
- FILTER: pin10 IN (stage-8 pin10 universe from w44_parcels_stage8.csv,
  5,230 values, chunked $where IN queries ~200 per chunk). The full
  countywide table is NOT captured (size gate stands).
- COLUMNS: pin, pin10, tax_year, property_address, property_city,
  property_state, property_zip.
- MULTIPLE TAX YEARS: if the endpoint returns multiple rows per pin10
  across tax_year, keep the latest tax_year per pin10 and count the
  superseded rows; never silently dedupe.
- Chunk pattern: chunk log before each capture (E1/E13/T13 precedent);
  two-source row count vs a $select=count(*) probe on the same $where.
- FROZEN OUTPUT: attribution/captures/assessor-parcel-addresses-v1/
  parcel-addresses-stage8.csv with sha recorded in the close.

## ANALYSIS (after capture gates)
- analysis/t13r-pin-placement/:
  1. Address normalization RULES, declared before matching: case-fold,
     strip unit designators (#, APT, UNIT and suffix), strip punctuation,
     expand directionals only per a declared lookup table, street-name
     suffix canonicalization per the same table. No fuzzy matching; no
     geocoding; no coordinate inference. A row matching >1 distinct
     pin10 = AMBIGUOUS, counted, not placed.
  2. Match the 650 token-less wrecking permit-type rows (and the
     description-keyword-only demolition slice, reported separately) to
     the bridge on normalized property_address → pin10 → ward_precinct.
  3. Report: match-rate census (placed / no-address-token /
     address-no-bridge-hit / ambiguous), updated precinct-year wrecking
     share table, and a delta table vs the T13B 3-permit baseline.
  4. Census-only pass over the 1,736 UNPLACED-PIN10-NOT-IN-STAGE8 class:
     how many bridge to a stage-8 pin via property_address (declared
     contradiction count), no reclassification without the same rules.
- T13B outputs remain byte-unchanged and authoritative; T13R outputs are
  an addendum layer and must label themselves as such.

## ACCEPTANCE (falsifier each)
- [ ] Two-source row count equal or delta DECLARED with diagnosis.
      FALSIFIER: silent count mismatch.
- [ ] Independent pandas pass reproduces the match-rate census and the
      placed-row set with 0 mismatches.
- [ ] Determinism byte-identical re-runs. FALSIFIER: sha drift.
- [ ] No row placed by fuzzy/geocode/coordinate inference; every placed
      row traces to an exact normalized-address hit. FALSIFIER: any
      placed row whose match fails an exact-string replay.
- [ ] AMBIGUOUS and UNPLACED rows counted, never dropped. FALSIFIER:
      placed + ambiguous + unplaced != census total.

## PINS — token/cost discipline (standing, from TOKEN-COST-PINS.md)
1. METERING: every checkpoint line logs `T1 turns=<n>/<cap> proj=<peak>`
   where proj = turns_used/turns_elapsed extrapolated; projection > cap
   forces write-first completion (append remaining sections, close,
   stop) — no silent breach, no mid-air scope expansion.
2. READ-ORDERING: read index/manifest artifacts FIRST (wave-manifest.csv,
   close-t13B-analysis.md headers, source manifests); NEVER load a raw
   corpus where the index answers the question; register.csv (1,037MB,
   disk-only) is grep/row-ref access only, never a full read. Never
   re-read a file the seat has already read this run.
3. BATCHING: batch shell commands (one call, multiple greps/passes);
   never spend a turn on a single wc/sha that could ride an existing
   batch.
4. WRITE-FIRST: deliverable skeleton written first action, sections
   appended as completed, completion marker last — a cap death then
   leaves salvage.
5. TIERING: assigned seat model is the cheapest tier that can carry the
   leg (flash tiers for capture/analysis); advisory/judge passes route
   to the Nous FREE lane only with principal approval; routers barred
   from attribution-gated seats.
6. COST ACCOUNTING: sessions PERSISTED (no --no-session) on every
   metered seat; `usage.costUsd` from the session ledger recorded in the
   close and ledger.md — estimated cost is an authoring defect.
7. CONTINUATION OVER RE-DISPATCH: a cap death with artifacts at disk
   gets a micro-continuation scoped to the missing sections only —
   never a full re-run, never a re-submission of data already fetched.

## NON-GOALS
No countywide bulk download; no geocoding or coordinate-based placement;
no out-of-ward permit capture; no reclassification of T13B outputs; no
inference language beyond placement facts.

## DEFECT LEDGER
1. RULING CHANGE IS EXPLICIT: T13B ruled address inference out; this
   charge reverses that ruling only for exact-normalized-address joins
   against a captured Assessor bridge — scope-cited above. Any broader
   inference is out of scope without new principal authorization.
2. Address normalization is the defect class: the declared lookup tables
   (directionals, suffixes, unit designators) bound the transform; any
   row whose normalization is not covered by the tables stays UNPLACED.
3. Assessor addresses are situs/mailing snapshots — a demolition may
   post-date or pre-date the address record; year-of-address is NOT
   asserted anywhere, and the delta table must carry this caveat.
4. pin10 collision inside stage-8 (multiple precincts per pin10): the
   3-placed baseline already carries this class; count collisions, do
   not split.
=== names register charge (R-B3) ===
# CHARGE-ATTR-NAMES-REGISTER-v1 — named record register (principal-authorized naming module)

STATUS: STAGED — dispatch awaits the principal's explicit order naming this
launch. Seat prompt body; begins with a non-`---` text character.

## Purpose
The principal authorizes NAMED outputs: the graph stays entity-level, but
deliverables may name the people and entities the gated public records name.
This module compiles per-name record registers from gated sources — verbatim,
role-typed, citation-backed. It adds NO new data, NO matching beyond gates,
NO inference.

## Prime directive (verbatim in every deliverable)
Every named fact cites its gated source row (file + sha + row id). A name is
reported ONLY as the records name it — in the role(s) the records give it.
Roles are NOT merged across sources unless an EXISTING gated gate did the
merging (E20's exact-string R1-R4, owner_year sequences, cluster map). Where
the same verbatim string appears in multiple roles, all roles are listed
side by side — same-string-different-role is REPORTED, never resolved.

## Inputs (A0 sha-verify each; absent = STOP-and-report)
- Owner strings + pin sequences: `dossier-2e/dossier-work/d-ownership/owner_year.csv` (407,797)
- Practitioner map: `attribution/behavior/practitioner_by_owner.csv` (96,901)
- Appeal events: `dossier-2e/dossier-work/d-ownership/appeal_reductions.csv` (405,582)
- Donors: `attribution/captures/isbe-d2-38699-contributors.csv` (187 rows)
- Lobbyist clients: `attribution/captures/lob-clients-full.csv` (22,467)
- Lobbyist gifts: `attribution/captures/e2-lobbyist-contributions.csv` (9,315)
- Violations w/ respondents: `attribution/captures/e15-ordinance-violations-ward44.csv` (8,713)
- Trustee strings: `attribution/captures/crs-topclusters-summary.csv` (105)
- E20 bridge: `attribution/analysis/owner-donor-bridge/e20-matched-detail.csv`
- `~/miniconda/bin/python`

## Scope rules
- BUILD GUARD (AMENDMENT-1 A): count-then-build — FIRST deliverable action is
  emitting per-role distinct-name counts (register-counts.csv); then build in
  pinned role order OWNER -> PRACTITIONER -> DONOR -> LOBBYIST-CLIENT ->
  LOBBYIST -> RESPONDENT -> TRUSTEE -> CONTACT-APPLICANT with checkpoint appends after each role; resume
  surface = next unbuilt role. Worst-case volume ~950k rows (judge-census);
  any per-role count > 500k = COUNT-STOP, report, build nothing further.
- INCLUDED role classes: OWNER (E1/owner_year), PRACTITIONER (attorney/agent
  as filed), DONOR (D-2), LOBBYIST-CLIENT (lob-clients), LOBBYIST (E2),
  RESPONDENT (E15 — public ordinance-court records), TRUSTEE (bank trust
  strings only), CONTACT-APPLICANT (E5).
- INCLUDED role classes (per principal correction 2026-11-25): E5
  contact-name and permit-applicant fields ARE named — role class
  CONTACT-APPLICANT, sourced from `attribution/captures/e5-permits-ward44.csv`
  (18,336 rows), verbatim with permit-row citation. The W-1 wall governs the
  GRAPH (no person-name nodes as graph structure), not this register; the
  principal has authorized naming here.
- R-B3 CLARIFIED (what is barred and why): the barred act is INFERENCE, not
  naming. Trustee names (e.g., AMALGAMATED T&S BK of Illinois as trustee on
  deed records) are INCLUDED verbatim — the records name them. What is
  barred: claiming or implying WHO is behind a land trust — e.g., "trust X
  beneficially belongs to person Y" or linking a trustee string to a person
  via address/donor/lobbyist coincidences. The gated records do not name
  trust beneficiaries; producing a register row that supplies one would be
  manufacturing a fact the records do not contain. Same-string-different-role
  rows stay side-by-side and unmerged, per the prime directive.
- EXCLUDED (never named): nothing further beyond R-B3's inference bar; any
  cross-source identity merge not performed by an existing gated gate.
- INPUT-TO-ROLE MAP (AMENDMENT-1 B, pinned): owner_year.csv -> OWNER rows;
  practitioner_by_owner.csv -> PRACTITIONER; isbe-d2 donors -> DONOR;
  lob-clients-full.csv -> LOBBYIST-CLIENT; e15 -> RESPONDENT;
  crs-topclusters-summary -> TRUSTEE (bank trust strings only);
  appeal_reductions.csv -> OWNER-role appeal-event rows ONLY via the
  owner_year (pin10,year) join (no new name source); e2-lobbyist-
  contributions.csv -> LOBBYIST role class ADDED to INCLUDED (lobbyist names
  are record principals of their own gifts); RECIPIENT strings: EXCLUDED with
  reason — recipient-side identity is already gated in LAWSON-RECORD D2 and
  re-emitting it here adds no new record; e20-matched-detail.csv ->
  citation-only bridge CONTEXT, not a name source (its donor strings are
  already emitted by the DONOR class).
- Two-Lawson separation (38699 vs 18257) applies verbatim.
- Every register row: name_verbatim, role_class, source_file, source_sha,
  source_row_ref, the record's own fields verbatim (dates, amounts, pins).

## Deliverables
`attribution/analysis/names-register/`:
- `register.csv` — one row per (name_verbatim, role_class, source_row_ref)
- `register-index.csv` — per distinct name: role classes present, record
  counts per role, source list (NO aggregation across roles)
- `register-close.md` (A0 first; scope rules restated verbatim; adjacent to
  the RESPONDENT census the no-characterization wall is RESTATED VERBATIM
  (E17/E18 lineage: a compiled record index is not a finding of culpability);
  the
  prime directive; census per role class; the 10 largest registers by
  record count listed; determinism note)
- wave-manifest row `NAMES-REGISTER`.

## Acceptance
REGISTER-CLEAN (all rows citation-backed; role classes disjoint per row;
censuses complete; determinism byte-identical re-run) | INPUT-MISSING-STOP |
REGISTER-BREACH-STOP.

## Walls (verbatim)
Verbatim-only; no characterization, no commentary, no adjectives — the
register is a compiled index of gated public records; no beneficial-owner
inference (R-B3); name-match-not-identity carried verbatim from E20;
excluded classes stay excluded; no git commits; no deletions; off-manifest
findings REPORTED, never acted on. Publication/redaction decisions belong
to the principal, not the seat.

## Cost gate
GOAT-billed cmd lane, session persisted (--no-session prohibited). Turn cap: 30.
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== n2 axis (head) ===" && sed -n '1,4p' attribution/analysis/n2-corridor/n2-corridor-axis.csv && echo "rows:" && wc -l attribution/analysis/n2-corridor/n2-corridor-axis.csv && echo "=== e13 head ===" && sed -n '1,3p' attribution/captures/e13-reschar-ward-universe.csv && echo "=== e14 head ===" && sed -n '1,3p' attribution/captures/e14-commval-ward-universe.csv && echo "=== deeds wave1 head ===" && sed -n '1,3p' attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv && echo "=== e6e7 manifest ===" && cat attribution/captures/e6e7-source-manifest.csv
=== n2 axis (head) ===
# [SS] caveat: corridor classes derive from the 2026 stage-8 situs snapshot (parcel-addresses-stage8.csv); year-of-address is not asserted, so a class reflects today's address, not necessarily the address at deed/permit/onset year.
pin10,class,street,address
1420104001,CORRIDOR-COMMERCIAL,CLARK ST,3941 N CLARK ST
1420104002,CORRIDOR-COMMERCIAL,CLARK ST,3931 N CLARK ST
rows:
5135 attribution/analysis/n2-corridor/n2-corridor-axis.csv
=== e13 head ===
"pin","year","card","class","township_code","tieback_key_pin","tieback_proration_rate","card_proration_rate","cdu","pin_is_multicard","pin_num_cards","pin_is_multiland","pin_num_landlines","char_yrblt","char_bldg_sf","char_land_sf","char_beds","char_rooms","char_fbath","char_hbath","char_frpl","char_type_resd","char_cnst_qlty","char_apts","char_attic_fnsh","char_gar1_att","char_gar1_area","char_gar1_size","char_gar1_cnst","char_attic_type","char_bsmt","char_ext_wall","char_heat","char_repair_cnd","char_bsmt_fin","char_roof_cnst","char_use","char_site","char_ncu","char_renovation","char_porch","char_air","char_tp_plan","row_id"
"14201040070000","1999","1","211","73",,"1.0","0.0","AV","false","1","true","2","1896","2364",,"4","10","2","0","0","2 Story","Average","Two","None","No","No","1 cars","Frame","None","Full","Masonry","Warm Air Furnace","Average","Unfinished","Tar + Gravel","Multi-Family","Not Relevant To Value","0",,"Frame Enclosed","No Central A/C","Stock Plan","1420104007000011999"
"14201040070000","2000","1","211","73",,"1.0","0.0","AV","false","1","true","2","1896","2364",,"4","10","2","0","0","2 Story","Average","Two","None","No","No","1 cars","Frame","None","Full","Masonry","Warm Air Furnace","Average","Unfinished","Tar + Gravel","Multi-Family","Not Relevant To Value","0",,"Frame Enclosed","No Central A/C","Stock Plan","1420104007000012000"
=== e14 head ===
"keypin","pins","year","township","sheet","class_es","studiounits","_1brunits","_2brunits","_3brunits","_4brunits","tot_units","address","adj_rent_sf","aprx_comm_sf","apt","avgdailyrate","bldgsf","gross_building_area","caprate","carwash","category","ceilingheight","cost_day_bed","costapproach_sf","covidadjvacancy","ebitda","egi","excesslandarea","excesslandval","exp","f_r","finalmarketvalue","finalmarketvalue_bed","finalmarketvalue_key","finalmarketvalue_sf","finalmarketvalue_unit","idphlicense","incomemarketvalue","incomemarketvalue_sf","investmentrating","land_bldg","landsf","model","nbhd","netrentablesf","noi","oiltankvalue_atypicaloby","owner","parking","parkingsf","pctownerinterest","permit_partial_demovalue","permit_partial_demovalue_reason","pgi","property_name_description","property_type_use","reportedoccupancy","revenuebed_day","revpar","roomrev","salecompmarketvalue_sf","sap","sapdeduction","saptier","stories","subclass2","taxdist","taxpayer","totalrevreported","totalexp","totallandval","totalrev","townregion","vacancy","yearbuilt"
"14-20-104-023-0000","14-20-104-023-0000","2024","Lake View","T73_SplitClassProperties","5-17",,,,,,,"3801 N CLARK CHICAGO",,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,"Multifamily",,,,,,,,,,,,,"Multifamily-Mixed Use, Primarily Commercial",,,,,,,,,,,"73117",,,,,,,,
"14-20-104-023-0000","14-20-104-023-0000","2024","Lake View","T73_SplitClassProperties","5-17",,,,,,,"3801 N CLARK CHICAGO",,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,"5-17",,,,,,,,,,,,,"Retail-Multi Tenant",,,,,,,,,,,"73117",,,,,,,,
=== deeds wave1 head ===
pin10,pin14,ward_precinct,basis,doc_number,internal_doc_id,doc_id,doc_type_result,doc_type_normalized,doc_class,document_type_detail,recorded_date,execution_date,consideration,grantors,grantees,legal_reference,latest_deed_flag,text_layer,result_total_docs,page_rows,result_page_sha256,detail_page_sha256,text_dump_sha256,wrecking_permits,sell_through_ordering,ss_caveat
1420113003,14201130030000,44016,BRIDGE,2632020253,45887870,458878705,TRUSTEES DEED,TRUSTEES DEED,DEED-CLASS-NEAR,TRUSTEES DEED,11/16/2026,10/26/2026,,LAND TRUST CO TR;CHICAGO TITLE LAND TRUST CO TR;TRUST NUMBER 8002392017,GUERTIN JAYNE C;SCHLOTT MICHAEL J,14-20-113-003-0000,,TEXT-LAYER,21,21,4205f01eff9a6de3cf6ac76f17282a86e64f805b5a5e4a3bf6dec0be2bbb70ba,84b48ecce182dbe44ec2915e9529218d07b259cc9e8c7e7b3545841dcb1fc120,77927de3b2114ded6adaf0b60f67738f8a723c4cb0d2e71c0462af5f0b876196,2733834:2016-04-14,2733834:DEMOLITION-BEFORE-SALE,T13L-[SS]-SITUS-SNAPSHOT
1420113003,14201130030000,44016,BRIDGE,2317929146,44455137,444551375,WARRANTY DEED,WARRANTY DEED,DEED-CLASS,WARRANTY DEED,6/28/2023,6/16/2023,"$2,500,000.00",HUGHES MAGDALEN TRUST;MAGDALEN HUGHES TRUST;HUGHES MAGDALEN TR;HUGHES ADAM J TR;HUGHES ADAM J TRUST;ADAM J HUGHES TRUST,CHICAGO TITLE LAND TRUST CO TR,14-20-113-003-0000,LATEST-DEED,TEXT-LAYER,21,21,4205f01eff9a6de3cf6ac76f17282a86e64f805b5a5e4a3bf6dec0be2bbb70ba,58afeb0f9063462565ca7bb318528ef3a7ffb4757f22e06f8dbe3078ca450e3f,5897490527b7260be929e07dbbe33c847b7af63c435c83f024cce40d8953fc70,2733834:2016-04-14,2733834:DEMOLITION-BEFORE-SALE,T13L-[SS]-SITUS-SNAPSHOT
=== e6e7 manifest ===
slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count
E6-LIST,ELMS,api.chicityclerkelms.chicago.gov,https://api.chicityclerkelms.chicago.gov/matter,/matter?top=100&skip={skip}&filter=matterCategory%20eq%20'AGREEMENTS%20%7C%20Redevelopment'&sort=introductionDate%20desc,"recordNumber,title,introductionDate,fileYear,status,controllingBody",4,2026-11-25T14:51:22Z,e6-redev-agreements-list.json,0c702d4fed8c8335e9ac54543b7f97fdcbead9e01b43afe6323166136ed17e70,318
E6-DETAIL,ELMS,api.chicityclerkelms.chicago.gov,https://api.chicityclerkelms.chicago.gov/matter/recordNumber/{recordNumber},/matter/recordNumber/{recordNumber},"recordNumber,attachments(fileName,attachmentType,path)",318,2026-11-25T14:51:22Z,e6-details/,2d1005d811bdeaec5401418369dcdad3850dc06ddaf82b129b848d307e3464b8,318
E7-FILED,ELMS,api.chicityclerkelms.chicago.gov,https://api.chicityclerkelms.chicago.gov/matter,/matter?top=500&skip={skip}&filter=filingSponsorId%20eq%20'1628D550-6CF3-ED11-A7C6-001DD804FC2B',"recordNumber,title,introductionDate,fileYear,status,controllingBody,filingSponsor",1,2026-11-25T14:51:22Z,e7-matters-filed.json,d8d37861a8a8076ae31ac99279bd0e21d830315a9d2906cd6749cb480ce5b62e,130
E7-SPONSORED,ELMS,api.chicityclerkelms.chicago.gov,https://api.chicityclerkelms.chicago.gov/matter,"/matter?top=500&skip={skip}&filter=sponsors/any(s:%20s/sponsorName%20eq%20'Lawson,%20Bennett%20R.')","recordNumber,title,introductionDate,fileYear,status,controllingBody,filingSponsor",1,2026-11-25T14:51:22Z,e7-matters-sponsored.json,bf6288cbf2de18ac433d68b2e60265331c12d38a8b27ef73cce3d1bd9019e250,367
E7-ZONING,ELMS,api.chicityclerkelms.chicago.gov,https://api.chicityclerkelms.chicago.gov/matter,"/matter?top=500&skip={skip}&filter=controllingBody%20eq%20'Committee%20on%20Zoning,%20Landmarks%20and%20Building%20Standards'","recordNumber,title,introductionDate,fileYear,status,controllingBody,filingSponsor",3,2026-11-25T14:51:22Z,e7-zoning-docket.json,69289b137b0394497edea9d44d0b712ebe1b22d0b1235188e87329ff113ac86d,1035
E7-PERSONS,ELMS,api.chicityclerkelms.chicago.gov,https://api.chicityclerkelms.chicago.gov/person,/person?top=500,"data[].personId,data[].firstName,data[].lastName,data[].isActive",1,2026-11-25T14:51:22Z,e7-persons.json,f351b75f04780f5b4114f8d859d2f4c00ce9d57973c9c8da602af1a2c5316ba4,123
E7-BODIES,ELMS,api.chicityclerkelms.chicago.gov,https://api.chicityclerkelms.chicago.gov/body,/body?top=500,"data[].bodyId,data[].bodyName,data[].members[]",1,2026-11-25T14:51:22Z,e7-bodies.json,085374bae3c013d9170ca6577c1f79b4f674246270fdccdee7865ad32d6564c8,140
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== e13e14 chunk-log ===" && cat attribution/captures/e13e14-chunk-log.csv && echo "=== e13e14 source-manifest ===" && cat attribution/captures/e13e14-source-manifest.csv && echo "=== crs-deeds-wrecking chunk-log (head) ===" && sed -n '1,8p' attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv && echo "=== crs-source-manifest ===" && cat attribution/captures/crs-source-manifest.csv
=== e13e14 chunk-log ===
dataset,chunk_index,chunk_size,pin_first,pin_last,expected_count,count_http_status,count_retries,capture_http_statuses,capture_retries,rows_fetched,page_count,delta,status,recorded_at
E13,0,500,1420104001,1420124015,10875,200,0,200,0,10875,1,0,CAPTURED,2026-11-25T18:47:17Z
E13,1,500,1420124016,1420304010,8855,200,0,200,0,8855,1,0,CAPTURED,2026-11-25T18:47:32Z
E13,2,500,1420304011,1420323033,11764,200,0,200,0,11764,1,0,CAPTURED,2026-11-25T18:48:21Z
E13,3,500,1420323035,1420408053,8238,200,0,200,0,8238,1,0,CAPTURED,2026-11-25T18:48:49Z
E13,4,500,1420408054,1420420046,8859,200,0,200,0,8859,1,0,CAPTURED,2026-11-25T18:49:12Z
E13,5,500,1420420049,1421308074,5539,200,0,200,0,5539,1,0,CAPTURED,2026-11-25T18:49:50Z
E13,6,500,1421308075,1428105062,4540,200,0,200,0,4540,1,0,CAPTURED,2026-11-25T18:50:24Z
E13,7,500,1428105063,1428120043,5147,200,0,200,0,5147,1,0,CAPTURED,2026-11-25T18:50:55Z
E13,8,500,1428120044,1429209012,8022,200,0,200,0,8022,1,0,CAPTURED,2026-11-25T18:51:45Z
E13,9,500,1429209013,1429227020,9931,200,0,200,0,9931,1,0,CAPTURED,2026-11-25T18:52:21Z
E13,10,137,1429227021,1429999001,1818,200,0,200,0,1818,1,0,CAPTURED,2026-11-25T18:52:53Z
E14,0,500,1420104001,1420124015,101,200,0,200,0,101,1,0,CAPTURED,2026-11-25T18:52:55Z
E14,1,500,1420124016,1420304010,133,200,0,200,0,133,1,0,CAPTURED,2026-11-25T18:53:01Z
E14,2,500,1420304011,1420323033,80,200,0,200,0,80,1,0,CAPTURED,2026-11-25T18:53:02Z
E14,3,500,1420323035,1420408053,116,200,0,200,0,116,1,0,CAPTURED,2026-11-25T18:53:08Z
E14,4,500,1420408054,1420420046,105,200,0,200,0,105,1,0,CAPTURED,2026-11-25T18:53:09Z
E14,5,500,1420420049,1421308074,199,200,0,200,0,199,1,0,CAPTURED,2026-11-25T18:53:16Z
E14,6,500,1421308075,1428105062,261,200,0,200,0,261,1,0,CAPTURED,2026-11-25T18:53:17Z
E14,7,500,1428105063,1428120043,265,200,0,200,0,265,1,0,CAPTURED,2026-11-25T18:53:18Z
E14,8,500,1428120044,1429209012,159,200,0,200,0,159,1,0,CAPTURED,2026-11-25T18:53:22Z
E14,9,500,1429209013,1429227020,80,200,0,200,0,80,1,0,CAPTURED,2026-11-25T18:53:22Z
E14,10,137,1429227021,1429999001,54,200,0,200,0,54,1,0,CAPTURED,2026-11-25T18:53:28Z
=== e13e14 source-manifest ===
slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count
E13-CHAR,DONOR,x54s-btds,https://datacatalog.cookcountyil.gov/resource/x54s-btds.csv,"$where=substring(pin,1,10) IN ({chunk_pins})&$select=*&$order=:id&$limit=50000&$offset={offset}","pin,year,card,class,township_code,tieback_key_pin,tieback_proration_rate,card_proration_rate,cdu,pin_is_multicard,pin_num_cards,pin_is_multiland,pin_num_landlines,char_yrblt,char_bldg_sf,char_land_sf,char_beds,char_rooms,char_fbath,char_hbath,char_frpl,char_type_resd,char_cnst_qlty,char_apts,char_attic_fnsh,char_gar1_att,char_gar1_area,char_gar1_size,char_gar1_cnst,char_attic_type,char_bsmt,char_ext_wall,char_heat,char_repair_cnd,char_bsmt_fin,char_roof_cnst,char_use,char_site,char_ncu,char_renovation,char_porch,char_air,char_tp_plan,row_id",11,2026-11-25T18:54:05Z,e13-reschar-ward-universe.csv,84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662,83588
E14-CHAR,DONOR,csik-bsws,https://datacatalog.cookcountyil.gov/resource/csik-bsws.csv,"$where=substring(replace(keypin,'-',''),1,10) IN ({chunk_pins})&$select=*&$order=:id&$limit=50000&$offset={offset}","keypin,pins,year,township,sheet,class_es,studiounits,_1brunits,_2brunits,_3brunits,_4brunits,tot_units,address,adj_rent_sf,aprx_comm_sf,apt,avgdailyrate,bldgsf,gross_building_area,caprate,carwash,category,ceilingheight,cost_day_bed,costapproach_sf,covidadjvacancy,ebitda,egi,excesslandarea,excesslandval,exp,f_r,finalmarketvalue,finalmarketvalue_bed,finalmarketvalue_key,finalmarketvalue_sf,finalmarketvalue_unit,idphlicense,incomemarketvalue,incomemarketvalue_sf,investmentrating,land_bldg,landsf,model,nbhd,netrentablesf,noi,oiltankvalue_atypicaloby,owner,parking,parkingsf,pctownerinterest,permit_partial_demovalue,permit_partial_demovalue_reason,pgi,property_name_description,property_type_use,reportedoccupancy,revenuebed_day,revpar,roomrev,salecompmarketvalue_sf,sap,sapdeduction,saptier,stories,subclass2,taxdist,taxpayer,totalrevreported,totalexp,totallandval,totalrev,townregion,vacancy,yearbuilt",11,2026-11-25T18:54:05Z,e14-commval-ward-universe.csv,439ddeba08c538660904e979772f4dd0158a1f9a4bb672008c71f33bc3b87211,1553
=== crs-deeds-wrecking chunk-log (head) ===
fetch_id,pin10,pin14,kind,planned_at,status,url,http_status,bytes,doc_count,sha256,reason_code,evidence
1420113003:result:id1=14201130030000,1420113003,14201130030000,result,2026-11-27T03:37:19Z,PLANNED,https://crs.cookcountyclerkil.gov/Search/ResultByPin?id1=14201130030000,,,,,,
1420113003:result:id1=14201130030000,1420113003,14201130030000,result,2026-11-27T03:37:19Z,CAPTURED,https://crs.cookcountyclerkil.gov/Search/ResultByPin?id1=14201130030000,200,42280,-1,4205f01eff9a6de3cf6ac76f17282a86e64f805b5a5e4a3bf6dec0be2bbb70ba,,parsed below
1420113003:detail:dId=NDU4ODc4NzA1&hId=ZTc3MDVjOGUzMTBjMWV,1420113003,14201130030000,detail,2026-11-27T03:37:20Z,PLANNED,https://crs.cookcountyclerkil.gov/Document/Detail?dId=NDU4ODc4NzA1&hId=ZTc3MDVjOGUzMTBjMWVjMjc1NDI1YzQyMGVhZjAzZDBlOTMyNjhlZWJmZDAxODc3MDRmMWRhYmYxNmYxMjBhNg2,,,,,,
1420113003:detail:dId=NDU4ODc4NzA1&hId=ZTc3MDVjOGUzMTBjMWV,1420113003,14201130030000,detail,2026-11-27T03:37:20Z,CAPTURED,https://crs.cookcountyclerkil.gov/Document/Detail?dId=NDU4ODc4NzA1&hId=ZTc3MDVjOGUzMTBjMWVjMjc1NDI1YzQyMGVhZjAzZDBlOTMyNjhlZWJmZDAxODc3MDRmMWRhYmYxNmYxMjBhNg2,200,29084,1,84b48ecce182dbe44ec2915e9529218d07b259cc9e8c7e7b3545841dcb1fc120,,doc_number=2632020253; text_dump=stdlib-HTMLParser
1420113003:detail:dId=NDQ0NTUxMzc1&hId=ZDZiODhkNWEwZGNhNjg,1420113003,14201130030000,detail,2026-11-27T03:37:23Z,PLANNED,https://crs.cookcountyclerkil.gov/Document/Detail?dId=NDQ0NTUxMzc1&hId=ZDZiODhkNWEwZGNhNjgwMGE0Y2JlZjkyNWIyZjcyMGMzMDllYWNjZmUzMTRjYWFhZDAyZmE4Y2E0MWNkYzViNw2,,,,,,
1420113003:detail:dId=NDQ0NTUxMzc1&hId=ZDZiODhkNWEwZGNhNjg,1420113003,14201130030000,detail,2026-11-27T03:37:23Z,CAPTURED,https://crs.cookcountyclerkil.gov/Document/Detail?dId=NDQ0NTUxMzc1&hId=ZDZiODhkNWEwZGNhNjgwMGE0Y2JlZjkyNWIyZjcyMGMzMDllYWNjZmUzMTRjYWFhZDAyZmE4Y2E0MWNkYzViNw2,200,30513,1,58afeb0f9063462565ca7bb318528ef3a7ffb4757f22e06f8dbe3078ca450e3f,,doc_number=2317929146; text_dump=stdlib-HTMLParser
1420113003:detail:dId=NDI2NTAxOTg1&hId=OWE0ZjhkNjJkYjc3YzF,1420113003,14201130030000,detail,2026-11-27T03:37:26Z,PLANNED,https://crs.cookcountyclerkil.gov/Document/Detail?dId=NDI2NTAxOTg1&hId=OWE0ZjhkNjJkYjc3YzFjMGFkZjgzNjIzODMyMzM1Nzk4N2Y2MGRlODlkY2JlNzJjMzRmNDcwMzM0Zjk2MDIyNg2,,,,,,
=== crs-source-manifest ===
slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count
E8-TOPCLUSTERS,CRS,crs.cookcountyclerkil.gov,https://crs.cookcountyclerkil.gov/Search/ResultByPin?id1={pin14},"GET /Search/ResultByPin?id1={pin14} per PIN (fresh cookie jar; GET route needs no token). Optional 1 free GET /Document/Detail?dId=base64(docid)&hId={hash} for the max-recorded DEED row only. Trust lane where a trust number is revealed: POST /Search/Additional?Index=%23collapse7 (TrustNumber={n}) -> GET /Search/ResultByTrustNum?id1={n}. Sequential, 3s spacing. No images purchased.","row_kind,pin10,cluster_id,query_url,doc_count,latest_doc_type,latest_doc_date,grantee_verbatim,trust_number_if_any,trustee_names_verbatim,view_source,sort_source,page_sha256,detail_page_sha256,blocker",90,2026-11-25T17:00Z,attribution/captures/crs-topclusters-summary.csv,5d7f2305e4d177d7e56c03a555aeca5ba93eedd8115a36050ff715a82cb3dbeb,105
[0m
Let me check network access to the only two allowed hosts and locate the session DB for metering.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== probe datacatalog (allowed host) ===" && curl -sS -m 20 -o /tmp/vp1_probe_x54s_count -w "HTTP=%{http_code} SIZE=%{size_download} TIME=%{time_total}\n" "https://datacatalog.cookcountyil.gov/resource/x54s-btds.csv?\$select=count(*)" 2>&1 | tail -5 && echo "body:" && cat /tmp/vp1_probe_x54s_count 2>/dev/null && echo && echo "=== probe CRS (allowed host) ===" && curl -sS -m 20 -o /tmp/vp1_probe_crs -w "HTTP=%{http_code} SIZE=%{size_download} TIME=%{time_total}\n" "https://crs.cookcountyclerkil.gov/" 2>&1 | tail -5
=== probe datacatalog (allowed host) ===
curl: (28) Operation timed out after 20002 milliseconds with 0 bytes received
HTTP=000 SIZE=0 TIME=20.002387
body:
[0m
[0m$ [0mecho "=== CRS host probe ===" && curl -sS -m 15 -o /tmp/vp1_probe_crs -w "HTTP=%{http_code} SIZE=%{size_download}\n" "https://crs.cookcountyclerkil.gov/" 2>&1 | tail -5; echo "=== datacatalog retry w/ IPv4 ==="; curl -4 -sS -m 15 -o /tmp/vp1_probe2 -w "HTTP=%{http_code} SIZE=%{size_download}\n" "https://datacatalog.cookcountyil.gov/resource/csik-bsws.csv?\$select=count(*)" 2>&1 | tail -5; echo "=== DNS ==="; getent hosts datacatalog.cookcountyil.gov crs.cookcountyclerkil.gov 2>&1 | head
=== CRS host probe ===
HTTP=302 SIZE=124
=== datacatalog retry w/ IPv4 ===
HTTP=200 SIZE=17
=== DNS ===
52.206.68.26    nlb.aws-us-east-1-fedramp-prod.socrata.net datacatalog.cookcountyil.gov h-riwamoovee.socrata.com
52.206.140.199  nlb.aws-us-east-1-fedramp-prod.socrata.net datacatalog.cookcountyil.gov h-riwamoovee.socrata.com
52.206.140.205  nlb.aws-us-east-1-fedramp-prod.socrata.net datacatalog.cookcountyil.gov h-riwamoovee.socrata.com
2606:4700::6811:dd0b crs.cookcountyclerkil.gov
2606:4700::6811:de0b crs.cookcountyclerkil.gov
[0m
Network is reachable via IPv4. Locating opencode session DB for cost metering, and probing dataset catalog on the allowed host.
[0m$ [0mecho "=== opencode DB candidates ==="; find /home/greenknight -maxdepth 6 \( -iname 'opencode.db' -o -iname '*.sqlite' -o -iname 'session*.db' -o -iname 'opencode*.db*' \) 2>/dev/null | head -30; echo "=== ~/.config/opencode / ~/.local/share ==="; ls -la /home/greenknight/.config/opencode 2>/dev/null; ls -la /home/greenknight/.local/share/opencode 2>/dev/null; echo "=== env ==="; env | grep -i -E 'opencode|session|cmd|api' | sed 's/=.*/=<set>/'
=== opencode DB candidates ===
/home/greenknight/.local/share/xreader/hsts-storage.sqlite
/home/greenknight/.local/share/ice/firefox/OnlineChat4519/permissions.sqlite
/home/greenknight/.local/share/opencode/opencode.db-shm
/home/greenknight/.local/share/opencode/opencode.db.bak-20261126
/home/greenknight/.local/share/opencode/opencode.db-shm.bak-20261126
/home/greenknight/.local/share/opencode/opencode.db
/home/greenknight/.local/share/opencode/opencode.db-wal.bak-20261126
/home/greenknight/.local/share/opencode/opencode.db-wal
/home/greenknight/.local/share/krita/resourcecache.sqlite
/home/greenknight/.local/share/ai.unsloth.studio/hsts-storage.sqlite
/home/greenknight/.n8n/database.sqlite
/home/greenknight/.config/Signal/sql/db.sqlite
/home/greenknight/.config/Code/agentSessionData/14670531-ffa3-42a0-82d0-782e377ceb13/session.db
/home/greenknight/.config/Code/agentSessionData/f83c62a9-6af7-49e5-8646-a2bd9768fab7/session.db
/home/greenknight/.config/Code/agentSessionData/f59f1c2b-e45b-4168-a898-6fac98e89ae0/session.db
/home/greenknight/.config/Code/agentSessionData/default-Y29waWxvdGNsaTovZjc4YzNiYzgtZjNhOS00YmY5LThhYWUtMTE4YWIyY2RkMzAz/session.db
/home/greenknight/.config/Code/agentSessionData/7afc40fd-7588-4b5c-894f-a6a579e9b380/session.db
/home/greenknight/.config/Code/agentSessionData/b2684ff5-be12-43c4-8063-9eb7084b76ce/session.db
/home/greenknight/.config/Code/agentSessionData/a1a83cfa-1e74-44ae-8313-671affae65ab/session.db
/home/greenknight/.config/Code/agentSessionData/c72e9528-a1d7-4974-82b5-5ace816c9b5e--Z---z------my/session.db
/home/greenknight/.config/Code/agentSessionData/a35e725c-b9dd-4e29-8e4b-7e81fcd581c0/session.db
/home/greenknight/.config/Code/agentSessionData/064806a8-411b-4d64-8027-cacccbcb557b/session.db
/home/greenknight/.config/Code/agentSessionData/4bdaab5c-b766-463c-8826-a3eb5636f12a----z----i---/session.db
/home/greenknight/.config/Code/agentSessionData/a473081b-1851-49bf-9332-ccc89ea5849d--Z---z------my/session.db
/home/greenknight/.config/Code/agentSessionData/default-Y29waWxvdGNsaTovMTdlM2ZhYTAtZTM0YS00ZGRhLWI0ZGItM2Y2N2NjMTk2YjEw/session.db
/home/greenknight/.config/Code/agentSessionData/076a7ded-e6b5-4a35-8052-e3ab80615af7/session.db
/home/greenknight/.config/Code/agentSessionData/default-Y29waWxvdGNsaTovMDY0ODA2YTgtNDExYi00ZDY0LTgwMjctY2FjY2NiY2I1NTdi/session.db
/home/greenknight/.config/Code/agentSessionData/d09b466a-97dd-4858-a50f-8bfe2b07fa92--Z---z------my/session.db
/home/greenknight/.config/Code/agentSessionData/default-Y29waWxvdGNsaTovYjI2ODRmZjUtYmUxMi00M2M0LTgwNjMtOWViNzA4NGI3NmNl/session.db
/home/greenknight/.config/Code/agentSessionData/b2684ff5-be12-43c4-8063-9eb7084b76ce--Z---z------my/session.db
=== ~/.config/opencode / ~/.local/share ===
total 160
drwxrwxr-x  3 greenknight greenknight  4096 Nov 20 13:39 .
drwxr-xr-x 43 greenknight greenknight 12288 Nov 25 16:32 ..
-rw-rw-r--  1 greenknight greenknight    63 Sep 11 14:37 .gitignore
drwxrwxr-x 29 greenknight greenknight  4096 Sep 11 14:37 node_modules
-rw-------  1 greenknight greenknight  9157 Nov 20 13:39 opencode.json
-rw-------  1 greenknight greenknight  6871 Oct 20 20:02 opencode.json.bak-default-20261021T082729
-rw-------  1 greenknight greenknight  8799 Nov  2 07:32 opencode.json.bak-prebenchdispatch-20261102
-rw-------  1 greenknight greenknight  7576 Oct 28 21:37 opencode.json.bak-precommandcode-20261028
-rw-------  1 greenknight greenknight  9036 Nov  2 13:01 opencode.json.bak-pre-hy4-20261120T133912
-rw-rw-r--  1 greenknight greenknight    65 Sep 11 14:37 package.json
-rw-rw-r--  1 greenknight greenknight 14633 Sep 11 14:37 package-lock.json
total 2472344
drwxrwxr-x  7 greenknight greenknight       4096 Nov 27 19:27 .
drwxr-xr-x 38 greenknight greenknight      12288 Nov 22 21:13 ..
-rw-------  1 greenknight greenknight         21 Oct 20 19:59 auth.json
drwxrwxr-x  2 greenknight greenknight       4096 Sep 11 14:37 log
-rw-r--r--  1 greenknight greenknight 1710891008 Nov 27 20:19 opencode.db
-rw-r--r--  1 greenknight greenknight  791392256 Nov 26 20:34 opencode.db.bak-20261126
-rw-r--r--  1 greenknight greenknight      32768 Nov 27 20:20 opencode.db-shm
-rw-r--r--  1 greenknight greenknight      32768 Nov 26 20:34 opencode.db-shm.bak-20261126
-rw-r--r--  1 greenknight greenknight    4692712 Nov 27 20:20 opencode.db-wal
-rw-r--r--  1 greenknight greenknight   24530512 Nov 26 20:34 opencode.db-wal.bak-20261126
drwxrwxr-x  2 greenknight greenknight       4096 Sep 11 14:36 repos
drwxrwxr-x  8 greenknight greenknight       4096 Nov 24 07:59 snapshot
drwxrwxr-x  3 greenknight greenknight       4096 Oct 23 13:38 storage
drwxrwxr-x  2 greenknight greenknight       4096 Nov 27 18:44 tool-output
=== env ===
SESSION_MANAGER=<set>
XDG_SESSION_PATH=<set>
GNOME_DESKTOP_SESSION_ID=<set>
HERMES_TUI_SESSION_TTL_S=<set>
HERMES_SESSION_USER_ID=<set>
DESKTOP_SESSION=<set>
HERMES_SESSION_USER_ID_ALT=<set>
XDG_SESSION_DESKTOP=<set>
XDG_SESSION_TYPE=<set>
BROWSER_SESSION_TIMEOUT=<set>
HERMES_SESSION_CHAT_ID=<set>
OPENCODE_PID=<set>
OPENCODE=<set>
HERMES_SESSION_ID=<set>
HERMES_SESSION_PLATFORM=<set>
HERMES_CRON_SESSION=<set>
HERMES_UI_SESSION_ID=<set>
HERMES_SESSION_USER_NAME=<set>
HERMES_SESSION_PARENT_CHAT_ID=<set>
XDG_SESSION_CLASS=<set>
HERMES_SESSION_MESSAGE_ID=<set>
HERMES_SESSION_CHAT_NAME=<set>
CUSTOM_PROVIDER_API_KEY=<set>
HERMES_SESSION_PROFILE=<set>
HERMES_SESSION_CHAT_TYPE=<set>
HERMES_SESSION_THREAD_ID=<set>
HERMES_SESSION_SCOPE_ID=<set>
HERMES_SESSION_SOURCE=<set>
GDMSESSION=<set>
DBUS_SESSION_BUS_ADDRESS=<set>
HERMES_SESSION_KEY=<set>
[0m
[0m$ [0mecho "session ids:"; echo "HERMES_SESSION_ID=$HERMES_SESSION_ID"; echo "HERMES_SESSION_THREAD_ID=$HERMES_SESSION_THREAD_ID"; echo "OPENCODE_PID=$OPENCODE_PID"; echo "OPENCODE=$OPENCODE"; echo "=== sqlite3? ==="; which sqlite3; echo "=== schema (session table) ==="; sqlite3 -readonly /home/greenknight/.local/share/opencode/opencode.db ".schema session" 2>&1 | head -40
session ids:
HERMES_SESSION_ID=20261127_073434_7b24401f
HERMES_SESSION_THREAD_ID=
OPENCODE_PID=3647019
OPENCODE=1
=== sqlite3? ===
/home/greenknight/miniconda/bin/sqlite3
=== schema (session table) ===
CREATE TABLE `session` (
          `id` text PRIMARY KEY,
          `project_id` text NOT NULL,
          `workspace_id` text,
          `parent_id` text,
          `slug` text NOT NULL,
          `directory` text NOT NULL,
          `path` text,
          `title` text NOT NULL,
          `version` text NOT NULL,
          `share_url` text,
          `summary_additions` integer,
          `summary_deletions` integer,
          `summary_files` integer,
          `summary_diffs` text,
          `metadata` text,
          `cost` real DEFAULT 0 NOT NULL,
          `tokens_input` integer DEFAULT 0 NOT NULL,
          `tokens_output` integer DEFAULT 0 NOT NULL,
          `tokens_reasoning` integer DEFAULT 0 NOT NULL,
          `tokens_cache_read` integer DEFAULT 0 NOT NULL,
          `tokens_cache_write` integer DEFAULT 0 NOT NULL,
          `revert` text,
          `permission` text,
          `agent` text,
          `model` text,
          `time_created` integer NOT NULL,
          `time_updated` integer NOT NULL,
          `time_compacting` integer,
          `time_archived` integer,
          CONSTRAINT `fk_session_project_id_project_id_fk` FOREIGN KEY (`project_id`) REFERENCES `project`(`id`) ON DELETE CASCADE
        );
CREATE INDEX `session_project_idx` ON `session` (`project_id`);
CREATE INDEX `session_workspace_idx` ON `session` (`workspace_id`);
CREATE INDEX `session_parent_idx` ON `session` (`parent_id`);
[0m
[0m$ [0msqlite3 -readonly /home/greenknight/.local/share/opencode/opencode.db "SELECT id, slug, datetime(time_created/1000,'unixepoch') AS created, cost, model, directory FROM session WHERE directory LIKE '%ward44-model%' ORDER BY time_created DESC LIMIT 8;" 2>&1
ses_de00cf216ffeoadGi0vFt8OClk|brave-otter|2026-11-28 02:19:12|0.0032886785|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|/home/greenknight/ward44-model
ses_de0386643ffeyHgFrjiL9o5TdO|swift-eagle|2026-11-28 01:31:44|0.0099498995|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|/home/greenknight/ward44-model
ses_de03c86cdffeZHYZFTRmG824IZ|crisp-lagoon|2026-11-28 01:27:13|0.0080348905|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|/home/greenknight/ward44-model
ses_de03c86e7ffeReGbbQyA5ATDrk|quiet-star|2026-11-28 01:27:13|0.0146795815|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|/home/greenknight/ward44-model
ses_de064c30affeCl7ndVYyfJH860|quiet-harbor|2026-11-28 00:43:17|0.016183062|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|/home/greenknight/ward44-model
ses_de064c3a1ffes70p2gZwHzTYl5|silent-wolf|2026-11-28 00:43:16|0.0160923295|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|/home/greenknight/ward44-model
ses_de0748973ffeTzsOoSQ49eBmLf|gentle-circuit|2026-11-28 00:26:03|0.006346623|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|/home/greenknight/ward44-model
ses_de07493fcffegJQ5PFSAc40COt|crisp-engine|2026-11-28 00:26:00|0.0046811735|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}|/home/greenknight/ward44-model
[0m
[0m$ [0mdate -u '+%Y-%m-%d %H:%M:%S UTC'; sqlite3 -readonly /home/greenknight/.local/share/opencode/opencode.db "SELECT id, slug, datetime(time_created/1000,'unixepoch') created, datetime(time_updated/1000,'unixepoch') updated, cost FROM session WHERE directory='/home/greenknight/ward44-model' ORDER BY time_updated DESC LIMIT 4;" 2>&1
2026-11-28 02:20:39 UTC
ses_de00cf216ffeoadGi0vFt8OClk|brave-otter|2026-11-28 02:19:12|2026-11-28 02:20:36|0.0034012585
ses_de0386643ffeyHgFrjiL9o5TdO|swift-eagle|2026-11-28 01:31:44|2026-11-28 01:34:48|0.0099498995
ses_de03c86e7ffeReGbbQyA5ATDrk|quiet-star|2026-11-28 01:27:13|2026-11-28 01:31:24|0.0146795815
ses_de03c86cdffeZHYZFTRmG824IZ|crisp-lagoon|2026-11-28 01:27:13|2026-11-28 01:30:44|0.0080348905
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures && mkdir -p value-panel-v1/bulk && ls -ld value-panel-v1 value-panel-v1/bulk
drwxrwxr-x 3 greenknight greenknight 4096 Nov 27 20:20 value-panel-v1
drwxrwxr-x 2 greenknight greenknight 4096 Nov 27 20:20 value-panel-v1/bulk
[0m
All hashes verified and session identified (`ses_de00cf216ffeoadGi0vFt8OClk`). Now creating the stage and a fetch harness that logs every fetch to the allowed hosts only.
[0m← [0mWrite attribution/captures/value-panel-v1/fetch_vp1.py
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python fetch_vp1.py
wrote /home/greenknight/ward44-model/attribution/captures/value-panel-v1/chunk-log.csv
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && echo "=== chunk-log ===" && cat chunk-log.csv && echo "=== bodies ===" && for f in bulk/*.bin; do printf "%-40s %8s bytes  sha=%s\n" "$f" "$(wc -c < "$f")" "$(sha256sum "$f" | cut -c1-16)"; done
=== chunk-log ===
fetch_id,host,kind,url,attempt,http_status,bytes,sha256,status,reason_code,recorded_at
DC-X54S-COUNT,datacatalog.cookcountyil.gov,count,https://datacatalog.cookcountyil.gov/resource/x54s-btds.csv?$select=count(*),1,200,19,68e80a421f399461e5d5afbc861a72e70425f8cde1a549ef5a398c1e2f64f872,CAPTURED,,2026-11-28T02:21:03Z
DC-X54S-YEARS,datacatalog.cookcountyil.gov,years,"https://datacatalog.cookcountyil.gov/resource/x54s-btds.csv?$select=year,$group=year&$order=year",1,400,0,,FAILED,HTTP_OR_CURL_ERROR,2026-11-28T02:21:05Z
DC-X54S-YEARS,datacatalog.cookcountyil.gov,years,"https://datacatalog.cookcountyil.gov/resource/x54s-btds.csv?$select=year,$group=year&$order=year",2,400,0,,FAILED,HTTP_OR_CURL_ERROR,2026-11-28T02:21:06Z
DC-X54S-YEARS,datacatalog.cookcountyil.gov,years,"https://datacatalog.cookcountyil.gov/resource/x54s-btds.csv?$select=year,$group=year&$order=year",3,400,0,,FAILED,HTTP_OR_CURL_ERROR,2026-11-28T02:21:06Z
DC-X54S-YEARS,datacatalog.cookcountyil.gov,years,"https://datacatalog.cookcountyil.gov/resource/x54s-btds.csv?$select=year,$group=year&$order=year",3,,0,,FAILED-AFTER-3,BOUNDED-RETRY-EXHAUSTED,2026-11-28T02:21:06Z
DC-X54S-SAMPLE,datacatalog.cookcountyil.gov,sample,"https://datacatalog.cookcountyil.gov/resource/x54s-btds.csv?$where=substring(pin,1,10)%3D%271420104001%27&$limit=5&$order=:id",1,200,635,2baaa3e2a048fea95afa7c7aeb6f334c53cc8591979b4f02f306202ad333c940,CAPTURED,,2026-11-28T02:21:43Z
DC-CSIK-COUNT,datacatalog.cookcountyil.gov,count,https://datacatalog.cookcountyil.gov/resource/csik-bsws.csv?$select=count(*),1,200,17,527e723bb387da1a726799891da0d456fedfbfe44758c0f13894a553716db605,CAPTURED,,2026-11-28T02:21:44Z
DC-CSIK-YEARS,datacatalog.cookcountyil.gov,years,"https://datacatalog.cookcountyil.gov/resource/csik-bsws.csv?$select=year,$group=year&$order=year",1,400,0,,FAILED,HTTP_OR_CURL_ERROR,2026-11-28T02:21:45Z
DC-CSIK-YEARS,datacatalog.cookcountyil.gov,years,"https://datacatalog.cookcountyil.gov/resource/csik-bsws.csv?$select=year,$group=year&$order=year",2,400,0,,FAILED,HTTP_OR_CURL_ERROR,2026-11-28T02:21:45Z
DC-CSIK-YEARS,datacatalog.cookcountyil.gov,years,"https://datacatalog.cookcountyil.gov/resource/csik-bsws.csv?$select=year,$group=year&$order=year",3,400,0,,FAILED,HTTP_OR_CURL_ERROR,2026-11-28T02:21:46Z
DC-CSIK-YEARS,datacatalog.cookcountyil.gov,years,"https://datacatalog.cookcountyil.gov/resource/csik-bsws.csv?$select=year,$group=year&$order=year",3,,0,,FAILED-AFTER-3,BOUNDED-RETRY-EXHAUSTED,2026-11-28T02:21:46Z
DC-CSIK-SAMPLE,datacatalog.cookcountyil.gov,sample,https://datacatalog.cookcountyil.gov/resource/csik-bsws.csv?$limit=5&$order=:id,1,200,2839,f319ef6d4f29505c5b7c4bfe712e5017b85c0e9083605dca498246b53eb20507,CAPTURED,,2026-11-28T02:21:46Z
DC-3723-COUNT,datacatalog.cookcountyil.gov,count,https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv?$select=count(*),1,200,19,628eb472774d600c6b48a3bb911e31cfb0409b47b1992d521c55eaee2e0655ea,CAPTURED,,2026-11-28T02:21:50Z
DC-3723-SAMPLE,datacatalog.cookcountyil.gov,sample,https://datacatalog.cookcountyil.gov/resource/3723-97qp.csv?$where=pin10%3D%271420104001%27&$limit=5&$order=:id,1,200,985,deaecac3393289fa669cce8e57f550e636991b79c87c5e27219ab57e27871c7e,CAPTURED,,2026-11-28T02:21:50Z
DC-CERT-CATALOG,datacatalog.cookcountyil.gov,discovery,https://datacatalog.cookcountyil.gov/api/datasets.json?q=certified%20value&limit=20,1,404,0,,FAILED,HTTP_OR_CURL_ERROR,2026-11-28T02:21:50Z
DC-CERT-CATALOG,datacatalog.cookcountyil.gov,discovery,https://datacatalog.cookcountyil.gov/api/datasets.json?q=certified%20value&limit=20,2,404,0,,FAILED,HTTP_OR_CURL_ERROR,2026-11-28T02:21:50Z
DC-CERT-CATALOG,datacatalog.cookcountyil.gov,discovery,https://datacatalog.cookcountyil.gov/api/datasets.json?q=certified%20value&limit=20,3,404,0,,FAILED,HTTP_OR_CURL_ERROR,2026-11-28T02:21:51Z
DC-CERT-CATALOG,datacatalog.cookcountyil.gov,discovery,https://datacatalog.cookcountyil.gov/api/datasets.json?q=certified%20value&limit=20,3,,0,,FAILED-AFTER-3,BOUNDED-RETRY-EXHAUSTED,2026-11-28T02:21:51Z
DC-CERT-CATALOG2,datacatalog.cookcountyil.gov,discovery,https://datacatalog.cookcountyil.gov/api/catalog/v1?q=certified%20assessed%20value&limit=20,1,200,264757,f3fae1bec5532b6675d1a68bc7e0c347198ce1422c45926552306e16f8c826d9,CAPTURED,,2026-11-28T02:21:51Z
DC-77TZ-META,datacatalog.cookcountyil.gov,metadata,https://datacatalog.cookcountyil.gov/api/views/77tz-riq7,1,200,11342,32885743b075083bec44ac2078e69e6363b70332e8d600bb90ff48b292853c67,CAPTURED,,2026-11-28T02:21:52Z
CRS-RESULT-SAMPLE,crs.cookcountyclerkil.gov,crs,https://crs.cookcountyclerkil.gov/Search/ResultByPin?id1=14201130030000,1,200,42280,2d82a5590fa6ebdc48409acdde4110865b81f8072e896af52fe9f964205a86bc,CAPTURED,,2026-11-28T02:21:52Z
=== bodies ===
bulk/crs_result_sample.bin                  42280 bytes  sha=2d82a5590fa6ebdc
bulk/dc_3723_count.bin                         19 bytes  sha=628eb472774d600c
bulk/dc_3723_sample.bin                       985 bytes  sha=deaecac3393289fa
bulk/dc_77tz_meta.bin                       11342 bytes  sha=32885743b075083b
bulk/dc_cert_catalog2.bin                  264757 bytes  sha=f3fae1bec5532b66
bulk/dc_cert_catalog.bin                       93 bytes  sha=d45c4a4faf520e35
bulk/dc_csik_count.bin                         17 bytes  sha=527e723bb387da1a
bulk/dc_csik_sample.bin                      2839 bytes  sha=f319ef6d4f29505c
bulk/dc_csik_years.bin                       5047 bytes  sha=1e76e7eeaac247d9
bulk/dc_x54s_count.bin                         19 bytes  sha=68e80a421f399461
bulk/dc_x54s_sample.bin                       635 bytes  sha=2baaa3e2a048fea9
bulk/dc_x54s_years.bin                        469 bytes  sha=1a30c26774719111
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && echo "=== counts ===" && for f in bulk/dc_x54s_count.bin bulk/dc_csik_count.bin bulk/dc_3723_count.bin; do printf "%s: " "$f"; cat "$f"; echo; done && echo "=== x54s sample ===" && cat bulk/dc_x54s_sample.bin && echo "=== csik sample (first 2 lines) ===" && sed -n '1,2p' bulk/dc_csik_sample.bin && echo "=== 3723 sample ===" && cat bulk/dc_3723_sample.bin && echo "=== years error bodies ===" && cat bulk/dc_x54s_years.bin && echo && sed -n '1,3p' bulk/dc_csik_years.bin
=== counts ===
bulk/dc_x54s_count.bin: "count"
"30656402"

bulk/dc_csik_count.bin: "count"
"109409"

bulk/dc_3723_count.bin: "count"
"50672323"

=== x54s sample ===
"pin","year","card","class","township_code","tieback_key_pin","tieback_proration_rate","card_proration_rate","cdu","pin_is_multicard","pin_num_cards","pin_is_multiland","pin_num_landlines","char_yrblt","char_bldg_sf","char_land_sf","char_beds","char_rooms","char_fbath","char_hbath","char_frpl","char_type_resd","char_cnst_qlty","char_apts","char_attic_fnsh","char_gar1_att","char_gar1_area","char_gar1_size","char_gar1_cnst","char_attic_type","char_bsmt","char_ext_wall","char_heat","char_repair_cnd","char_bsmt_fin","char_roof_cnst","char_use","char_site","char_ncu","char_renovation","char_porch","char_air","char_tp_plan","row_id"
=== csik sample (first 2 lines) ===
"keypin","pins","year","township","sheet","class_es","studiounits","_1brunits","_2brunits","_3brunits","_4brunits","tot_units","address","adj_rent_sf","aprx_comm_sf","apt","avgdailyrate","bldgsf","gross_building_area","caprate","carwash","category","ceilingheight","cost_day_bed","costapproach_sf","covidadjvacancy","ebitda","egi","excesslandarea","excesslandval","exp","f_r","finalmarketvalue","finalmarketvalue_bed","finalmarketvalue_key","finalmarketvalue_sf","finalmarketvalue_unit","idphlicense","incomemarketvalue","incomemarketvalue_sf","investmentrating","land_bldg","landsf","model","nbhd","netrentablesf","noi","oiltankvalue_atypicaloby","owner","parking","parkingsf","pctownerinterest","permit_partial_demovalue","permit_partial_demovalue_reason","pgi","property_name_description","property_type_use","reportedoccupancy","revenuebed_day","revpar","roomrev","salecompmarketvalue_sf","sap","sapdeduction","saptier","stories","subclass2","taxdist","taxpayer","totalrevreported","totalexp","totallandval","totalrev","townregion","vacancy","yearbuilt"
"01-02-202-045-0000","01-02-202-045-0000","2022","Barrington","5-17s","5-17",,,,,,,"340  LAGESCHULTE BARRINGTON","7.776000000000001",,,,"9586.0",,"0.09",,,,,,,,,,"0.0","0.15000000000000002",,"633366.1919999999",,,"66.07199999999999",,,"66.096",,"D",,"20944.0",,,,"57023.66303999999",,,,,,,,"74540.73599999999",,"Retail-Storefront",,,,,"66.048",,,,,,,,,,,,,"0.1","1975.0"
=== 3723 sample ===
"pin","pin10","year","prop_address_full","prop_address_city_name","prop_address_state","prop_address_zipcode_1","mail_address_name","mail_address_full","mail_address_city_name","mail_address_state","mail_address_zipcode_1","owner_address_name","owner_address_full","owner_address_city_name","owner_address_state","owner_address_zipcode_1","row_id"
"14201040010000","1420104001","2018","3941 N CLARK ST","CHICAGO","IL","60613",,,,,,"EXEMPT",,,,,"142010400100002018"
"14201040010000","1420104001","2017","3941 N CLARK ST","CHICAGO","IL","60613",,,,,,"EXEMPT",,,,,"142010400100002017"
"14201040010000","1420104001","2016","3941 N CLARK ST","CHICAGO","IL","60613",,,,,,"EXEMPT",,,,,"142010400100002016"
"14201040010000","1420104001","2011","3941 N CLARK ST","CHICAGO","IL","60613",,,,,,"EXEMPT",,,,,"142010400100002011"
"14201040010000","1420104001","2022","3941 N CLARK ST","CHICAGO","IL","60613",,,,,,"WUNDERS CEMETERY ASSN","3963 N CLARK ST","CHICAGO","IL","60613","142010400100002022"
=== years error bodies ===
{"message":"Query coordinator error: query.soql.no-such-column; No such column: $group; position: Map(row -> 1, column -> 16, line -> \"SELECT `year`, `$group` = `year` AS `$group_year` ORDER BY `year` ASC NULL LAST\\n               ^\")","errorCode":"query.soql.no-such-column","data":{"column":"$group","dataset":"golf.49426","position":{"row":1,"column":16,"line":"SELECT `year`, `$group` = `year` AS `$group_year` ORDER BY `year` ASC NULL LAST\n               ^"}}}
{"message":"Query coordinator error: query.soql.no-such-column; No such column: $group; position: Map(row -> 1, column -> 1159, line -> \"SELECT `keypin`, `pins`, `year`, `township`, `sheet`, `class_es`, `studiounits`, `_1brunits`, `_2brunits`, `_3brunits`, `_4brunits`, `tot_units`, `address`, `adj_rent_sf`, `aprx_comm_sf`, `apt`, `avgdailyrate`, `bldgsf`, `gross_building_area`, `caprate`, `carwash`, `category`, `ceilingheight`, `cost_day_bed`, `costapproach_sf`, `covidadjvacancy`, `ebitda`, `egi`, `excesslandarea`, `excesslandval`, `exp`, `f_r`, `finalmarketvalue`, `finalmarketvalue_bed`, `finalmarketvalue_key`, `finalmarketvalue_sf`, `finalmarketvalue_unit`, `idphlicense`, `incomemarketvalue`, `incomemarketvalue_sf`, `investmentrating`, `land_bldg`, `landsf`, `model`, `nbhd`, `netrentablesf`, `noi`, `oiltankvalue_atypicaloby`, `owner`, `parking`, `parkingsf`, `pctownerinterest`, `permit_partial_demovalue`, `permit_partial_demovalue_reason`, `pgi`, `property_name_description`, `property_type_use`, `reportedoccupancy`, `revenuebed_day`, `revpar`, `roomrev`, `salecompmarketvalue_sf`, `sap`, `sapdeduction`, `saptier`, `stories`, `subclass2`, `taxdist`, `taxpayer`, `totalrevreported`, `totalexp`, `totallandval`, `totalrev`, `townregion`, `vacancy`, `yearbuilt` |> SELECT `year`, `$group` = `year` AS `$group_year` ORDER BY `year` ASC NULL LAST\\n                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      ^\")","errorCode":"query.soql.no-such-column","data":{"column":"$group","dataset":"juliett.5608","position":{"row":1,"column":1159,"line":"SELECT `keypin`, `pins`, `year`, `township`, `sheet`, `class_es`, `studiounits`, `_1brunits`, `_2brunits`, `_3brunits`, `_4brunits`, `tot_units`, `address`, `adj_rent_sf`, `aprx_comm_sf`, `apt`, `avgdailyrate`, `bldgsf`, `gross_building_area`, `caprate`, `carwash`, `category`, `ceilingheight`, `cost_day_bed`, `costapproach_sf`, `covidadjvacancy`, `ebitda`, `egi`, `excesslandarea`, `excesslandval`, `exp`, `f_r`, `finalmarketvalue`, `finalmarketvalue_bed`, `finalmarketvalue_key`, `finalmarketvalue_sf`, `finalmarketvalue_unit`, `idphlicense`, `incomemarketvalue`, `incomemarketvalue_sf`, `investmentrating`, `land_bldg`, `landsf`, `model`, `nbhd`, `netrentablesf`, `noi`, `oiltankvalue_atypicaloby`, `owner`, `parking`, `parkingsf`, `pctownerinterest`, `permit_partial_demovalue`, `permit_partial_demovalue_reason`, `pgi`, `property_name_description`, `property_type_use`, `reportedoccupancy`, `revenuebed_day`, `revpar`, `roomrev`, `salecompmarketvalue_sf`, `sap`, `sapdeduction`, `saptier`, `stories`, `subclass2`, `taxdist`, `taxpayer`, `totalrevreported`, `totalexp`, `totallandval`, `totalrev`, `townregion`, `vacancy`, `yearbuilt` |> SELECT `year`, `$group` = `year` AS `$group_year` ORDER BY `year` ASC NULL LAST\n                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      ^"}}}
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python -c "
import json
d=json.load(open('bulk/dc_cert_catalog2.bin'))
print('keys:', list(d.keys()))
print('resultCount:', d.get('resultCount'))
res=d.get('results',[])
print('n results:', len(res))
for r in res[:25]:
    rid=r.get('resource',{})
    print('-', r.get('id'), '|', rid.get('name'), '|', (rid.get('description') or '')[:110].replace(chr(10),' '))
"
keys: ['results', 'resultSetSize', 'timings', 'warnings']
resultCount: None
n results: 20
- None | Assessor - Assessed Values | Land, building, and total assessed values for all Cook County parcels, from 1999 to present. The Assessor's Of
- None | Assessor [Archived 05-18-2022] - Residential Assessments | This data contains every residential Property Index Number (PIN) and corresponding Assessed Values from signif
- None | Assessor [Archived 05-11-2022] - Cook County Property Assessments | Every assessed value in Cook County 2010 to 2020, and appeal indicators. Each PIN has three stages of assessme
- None | Board of Review Appeal Decision History | Historic land, building, and total assessed values for all Cook County parcels appealed with the Board of Revi
- None | Assessor - Appeals | <i><b>Data Quality Warning:</b> Appeals for many years are currently missing from this dataset as we repopulat
- None | Asmt - Certified | Certified assessment data updated monthly. Contains certified values of the last supplement, including Market,
- None | Assessor - Residential Single and Multi-Family Improvement Characteristics | Residential single- and multi-family (fewer than 7 units) property characteristics collected and maintained by
- None | Assessor - Residential Condominium Unit Characteristics | Residential condominium unit characteristics collected and maintained by the Assessor's office for all of Cook
- None | Delinquent Tax Values | This dataset shows all of the prior year delinquent tax amounts in Clermont County.  The Dataset includes owne
- None | Collin CAD Appraisal Data - 2023 | 2023 Certified Appraisal Data with supplemental updates
- None | Collin CAD Appraisal Data - 2025 | 2025 Certified Appraisal Data with supplemental updates
- None | Assessor - Property Tax-Exempt Parcels | Parcels with property tax-exempt status across all of Cook County per tax year, from Tax Year 2022 on, with ge
- None | School District Yearly Market Value Report Certified 2016 Community and Economic Development | State Tax Equalization Board's 2016 School District Yearly Market Values, as of August 16, 2017. A note of ca
- None | Collin CAD Appraisal Data - Preliminary | Current Year Preliminary Appraisal Data
- None | Managed Long-Term Care Performance Data: Beginning 2014 | The Managed Long-Term Care (MLTC) performance data is an annual evaluation (semi-annual prior to 2022) of New 
- None | Current and Proposed Long-term Rural Enterprise Zone Facilities | Available in most rural enterprise zones, the Long-Term Rural Enterprise Zone Facilities Program offers a prop
- None | Collin CAD Appraisal Data - 2022 | 2022 Certified Appraisal Data with supplemental updates
- None | Planning Stats | Planning, demographic and other important statistics from the City of Franklin's strategic plan
- None | Collin CAD Appraisal Data - 2021 | 2021 Certified Appraisal Data with supplemental updates
- None | Collin CAD Appraisal Data - 2020 | 2020 Certified Appraisal Data with supplemental updates
[0m
The catalog search surfaced an "Asmt - Certified" dataset. I must resolve whether it carries per-PIN certified values. Inspecting it now.
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python -c "
import json
d=json.load(open('bulk/dc_cert_catalog2.bin'))
for r in d['results']:
    rid=r.get('resource',{})
    if 'ertified' in (rid.get('name') or '') or 'ertified' in (rid.get('description') or ''):
        print('NAME:', rid.get('name'))
        print('ID:', r.get('id'), 'resourceId:', rid.get('id'))
        print('LINK:', r.get('link'))
        print('DESC:', (rid.get('description') or '')[:600].replace(chr(10),' '))
        print('COLUMNS:', [c.get('fieldName') for c in rid.get('columnsFieldNames',[])][:40] if rid.get('columnsFieldNames') else 'n/a')
        print('METADATA keys:', list(rid.keys()))
        print('---')
"
NAME: Assessor - Assessed Values
ID: None resourceId: uzyt-m557
LINK: https://datacatalog.cookcountyil.gov/Property-Taxation/Assessor-Assessed-Values/uzyt-m557
DESC: Land, building, and total assessed values for all Cook County parcels, from 1999 to present. The Assessor's Office uses these values for reporting, evaluating assessment performance over time, and research.  When working with Parcel Index Numbers (PINs) make sure to zero-pad them to 14 digits. Some datasets may lose leading zeros for PINs when downloaded.  This data is parcel-level. Each row contains the assessed values for a single PIN for a single year. Important notes:<ul><li>Assessed values are available in three stages: 1) mailed, these are the initial values estimated by the Assessor's O
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Assessor [Archived 05-11-2022] - Cook County Property Assessments
ID: None resourceId: tnes-dgyi
LINK: https://datacatalog.cookcountyil.gov/Property-Taxation/Assessor-Archived-05-11-2022-Cook-County-Property-/tnes-dgyi
DESC: Every assessed value in Cook County 2010 to 2020, and appeal indicators. Each PIN has three stages of assessments each year: CCAO Mailed, CCAO Certified, and Board of Review (BOR) Certified final values. This allows comparison in assessments across agencies.
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Board of Review Appeal Decision History
ID: None resourceId: 7pny-nedm
LINK: https://datacatalog.cookcountyil.gov/Property-Taxation/Board-of-Review-Appeal-Decision-History/7pny-nedm
DESC: Historic land, building, and total assessed values for all Cook County parcels appealed with the Board of Review, from 2010 to present. The Board of Review uses these values for reporting, evaluating assessment performance over time, and research.  When working with Parcel Index Numbers (PINs) make sure to zero-pad them to 14 digits. Some datasets may lose leading zeros for PINs when downloaded  This data is parcel-level. Each row contains the assessed values for a single PIN for a single year. Important notes: •	Assessed values are available when the Board of Review closes appeals and certifi
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Assessor - Appeals
ID: None resourceId: y282-6ig3
LINK: https://datacatalog.cookcountyil.gov/Property-Taxation/Assessor-Appeals/y282-6ig3
DESC: <i><b>Data Quality Warning:</b> Appeals for many years are currently missing from this dataset as we repopulate our system of record with updated records. We will update this text when the data has been added.</i>  Land, building, and total assessed values, pre and post-appeal with the Cook County Assessor’s office, for all Cook County parcels, from 1999 to present. The Assessor's Office uses these values for reporting, evaluating assessment performance over time, and research.  When working with Parcel Identification Numbers (PINs) make sure to zero-pad them to 14 digits. Some datasets may lo
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Asmt - Certified
ID: None resourceId: yeqp-u7bx
LINK: https://data.wcad.org/dataset/Asmt-Certified/yeqp-u7bx
DESC: Certified assessment data updated monthly. Contains certified values of the last supplement, including Market, assessed, and taxable value.
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Assessor - Residential Single and Multi-Family Improvement Characteristics
ID: None resourceId: x54s-btds
LINK: https://datacatalog.cookcountyil.gov/Property-Taxation/Assessor-Residential-Single-and-Multi-Family-Impro/x54s-btds
DESC: Residential single- and multi-family (fewer than 7 units) property characteristics collected and maintained by the Assessor's Office for all of Cook County, from 1999 to present. The office uses this data primarily for valuation and reporting.  When working with Parcel Index Numbers (PINs) make sure to zero-pad them to 14 digits. Some datasets may lose leading zeros for PINs when downloaded.  Current property class codes, their levels of assessment, and descriptions can be found <a href="https://prodassets.cookcountyassessoril.gov/s3fs-public/form_documents/classcode.pdf">on the Assessor's web
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Assessor - Residential Condominium Unit Characteristics
ID: None resourceId: 3r7i-mrz4
LINK: https://datacatalog.cookcountyil.gov/Property-Taxation/Assessor-Residential-Condominium-Unit-Characterist/3r7i-mrz4
DESC: Residential condominium unit characteristics collected and maintained by the Assessor's office for all of Cook County, from 1999 to present. The office uses this data primarily for valuation, assessments, and reporting.  When working with Parcel Index Numbers (PINs) make sure to zero-pad them to 14 digits. Some datasets may lose leading zeros for PINs when downloaded.  This data is unit-level. Each 14-digit PIN represents one condominium unit. The first 10 digits of each PIN are the condominium building. Additional notes: <ul><li>The Assessor's Office has historically not tracked any internal,
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Delinquent Tax Values
ID: None resourceId: q52y-wzm4
LINK: https://internal.opendata.clermontauditor.org/Auditor/Delinquent-Tax-Values/q52y-wzm4
DESC: This dataset shows all of the prior year delinquent tax amounts in Clermont County.  The Dataset includes owner information, delinquent tax amount, certified delinquent year and  total appraised and assessed value of the property.
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Collin CAD Appraisal Data - 2023
ID: None resourceId: khef-anha
LINK: https://data.texas.gov/dataset/Collin-CAD-Appraisal-Data-2023/khef-anha
DESC: 2023 Certified Appraisal Data with supplemental updates
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Collin CAD Appraisal Data - 2025
ID: None resourceId: vffy-snc6
LINK: https://data.texas.gov/dataset/Collin-CAD-Appraisal-Data-2025/vffy-snc6
DESC: 2025 Certified Appraisal Data with supplemental updates
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Assessor - Property Tax-Exempt Parcels
ID: None resourceId: vgzx-68gb
LINK: https://datacatalog.cookcountyil.gov/Property-Taxation/Assessor-Property-Tax-Exempt-Parcels/vgzx-68gb
DESC: Parcels with property tax-exempt status across all of Cook County per tax year, from Tax Year 2022 on, with geographic coordinates and addresses.  Properties of religious, charitable, and educational organizations, as well as units of federal, state and local governments, can be eligible for exemption from property taxes. The Illinois Department of Revenue (IDOR) ultimately grants qualified organizations with property tax exempt status, with additional administration by the Board of Review and/or Assessor.  Learn more <a href="https://www.cookcountyboardofreview.com/what-we-do/property-tax-exe
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: School District Yearly Market Value Report Certified 2016 Community and Economic Development
ID: None resourceId: miq6-hsyp
LINK: https://data.pa.gov/Local-Government/School-District-Yearly-Market-Value-Report-Certifi/miq6-hsyp
DESC: State Tax Equalization Board's 2016 School District Yearly Market Values, as of August 16, 2017. A note of caution:   A municipality can update information at any time after submission of a form.  The Municipal Statistics site is built to reflect any data updates, the following day, in the Public Reports section of the Municipal Statistics site. http://munstats.pa.gov/public/
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Managed Long-Term Care Performance Data: Beginning 2014
ID: None resourceId: cmqt-68bp
LINK: https://health.data.ny.gov/Health/Managed-Long-Term-Care-Performance-Data-Beginning-/cmqt-68bp
DESC: The Managed Long-Term Care (MLTC) performance data is an annual evaluation (semi-annual prior to 2022) of New York state-certified MLTC plans. Rates are calculated for each performance measure by plan and describe their population, quality of care, and enrollees’ satisfaction. These data also present the statewide demographic profile of MLTC enrollees and statewide rates of emergency room, hospital, and nursing home utilization. Refer to the Measures document to learn more about specific MLTC measures. In the future, as more evaluations are performed, measures can be trended over time. Refer t
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Current and Proposed Long-term Rural Enterprise Zone Facilities
ID: None resourceId: re77-krua
LINK: https://data.oregon.gov/Revenue-Expense/Current-and-Proposed-Long-term-Rural-Enterprise-Zo/re77-krua
DESC: Available in most rural enterprise zones, the Long-Term Rural Enterprise Zone Facilities Program offers a property tax abatement of up to 15 years, as compared to the Standard Program's three to five years. Under this program – beginning after the calendar year in which the facility is permitted or ready for use and occupancy – the qualifying facility of a certified business firm is not subject to local property taxes over the following 7 to 15 years. Prior to that point (e.g., during construction), facility property would also be exempt.  This dataset includes company specific information for
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Collin CAD Appraisal Data - 2022
ID: None resourceId: vtby-uz4n
LINK: https://data.texas.gov/dataset/Collin-CAD-Appraisal-Data-2022/vtby-uz4n
DESC: 2022 Certified Appraisal Data with supplemental updates
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Collin CAD Appraisal Data - 2021
ID: None resourceId: cwex-zmku
LINK: https://data.texas.gov/dataset/Collin-CAD-Appraisal-Data-2021/cwex-zmku
DESC: 2021 Certified Appraisal Data with supplemental updates
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
NAME: Collin CAD Appraisal Data - 2020
ID: None resourceId: hkzz-rrn8
LINK: https://data.texas.gov/dataset/Collin-CAD-Appraisal-Data-2020/hkzz-rrn8
DESC: 2020 Certified Appraisal Data with supplemental updates
COLUMNS: n/a
METADATA keys: ['name', 'id', 'resource_name', 'parent_fxf', 'description', 'attribution', 'attribution_link', 'contact_email', 'type', 'updatedAt', 'createdAt', 'metadata_updated_at', 'data_updated_at', 'page_views', 'columns_name', 'columns_field_name', 'columns_datatype', 'columns_description', 'columns_format', 'download_count', 'provenance', 'lens_view_type', 'lens_display_type', 'locked', 'backend', 'blob_mime_type', 'hide_from_data_json', 'publication_date']
---
[0m
Critical finding: the catalog search surfaced `uzyt-m557` "Assessor - Assessed Values" (parcel-level, per-PIN, with **certified** stages) on the **allowed** host. The "Asmt - Certified" hit is on a foreign host (`data.wcad.org`, a TX county) — barred. Resolving `uzyt-m557` and fixing the year queries now.
[0m← [0mWrite attribution/captures/value-panel-v1/fetch_vp1_probe2.py
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python fetch_vp1_probe2.py && echo "=== new rows ===" && tail -n 9 chunk-log.csv && echo "=== uzyt meta columns ===" && /home/greenknight/miniconda/bin/python -c "
import json
d=json.load(open('bulk/dc_uzyt_meta.bin'))
print('name:', d.get('name'))
print('rows:', d.get('rowsUpdatedAt'), '| updatedAt:', d.get('viewLastModified'))
cols=d.get('columns',[])
print('n cols:', len(cols))
for c in cols:
    print(' -', c.get('fieldName'), '|', c.get('name'))
print('license/attribution:', d.get('attribution'))
"
probe2 appended
=== new rows ===
CRS-RESULT-SAMPLE,crs.cookcountyclerkil.gov,crs,https://crs.cookcountyclerkil.gov/Search/ResultByPin?id1=14201130030000,1,200,42280,2d82a5590fa6ebdc48409acdde4110865b81f8072e896af52fe9f964205a86bc,CAPTURED,,2026-11-28T02:21:52Z
DC-UZYT-META,datacatalog.cookcountyil.gov,metadata,https://datacatalog.cookcountyil.gov/api/views/uzyt-m557,1,200,40872,2fa9b30db0a19c65f36f9a6e7a4739feaea476f2a0f75f3e1cfe188c3a3e4fa0,CAPTURED,,2026-11-28T02:22:35Z
DC-UZYT-SAMPLE,datacatalog.cookcountyil.gov,sample,https://datacatalog.cookcountyil.gov/resource/uzyt-m557.csv?$limit=5&$order=:id,1,200,862,ab4b7e4579aafc04b6c65c2300d32b0e235464ac9374005e168329b9ec377900,CAPTURED,,2026-11-28T02:22:36Z
DC-UZYT-YEARS,datacatalog.cookcountyil.gov,years,https://datacatalog.cookcountyil.gov/resource/uzyt-m557.csv?$select=year&$group=year&$order=year,1,200,203,c44118f95b92eb0855b7d71b6697bdf2a3be0567b9c030db8ee3323cf540f5f6,CAPTURED,,2026-11-28T02:22:49Z
DC-X54S-YEARS2,datacatalog.cookcountyil.gov,years,https://datacatalog.cookcountyil.gov/resource/x54s-btds.csv?$select=year&$group=year&$order=year,1,200,209,cf26d9ed9b6e45d270c3d5b7ffd6ba53df84f9667b6e3c629703e7c462c124fb,CAPTURED,,2026-11-28T02:22:56Z
DC-CSIK-YEARS2,datacatalog.cookcountyil.gov,years,https://datacatalog.cookcountyil.gov/resource/csik-bsws.csv?$select=year&$group=year&$order=year,1,200,42,a89e8619b5458c5af64e14fccfe31fd724b7aa4bb0ea887170e8d99ccf1d7227,CAPTURED,,2026-11-28T02:22:56Z
DC-TNES-META,datacatalog.cookcountyil.gov,metadata,https://datacatalog.cookcountyil.gov/api/views/tnes-dgyi,1,200,24123,ad652bb526dc260510bdb95e60ddc8951f68bf98c8fabc4d875f6343bc021ad0,CAPTURED,,2026-11-28T02:22:56Z
DC-Y282-META,datacatalog.cookcountyil.gov,metadata,https://datacatalog.cookcountyil.gov/api/views/y282-6ig3,1,200,54747,663e72bdbe36b56e77150b5721ea12a9599b9fcbdf49756e1718f71428ab36d7,CAPTURED,,2026-11-28T02:22:57Z
DC-X54S-SAMPLE2,datacatalog.cookcountyil.gov,sample,https://datacatalog.cookcountyil.gov/resource/x54s-btds.csv?$limit=5&$order=:id,1,200,2287,be55c40db834df5e57bce310e0c663c114c08f8a5e60f2c8c90134351f35e42b,CAPTURED,,2026-11-28T02:22:57Z
=== uzyt meta columns ===
name: Assessor - Assessed Values
rows: 1794744007 | updatedAt: 1792515961
n cols: 19
 - pin | pin
 - year | tax_year
 - class | class
 - township_code | township_code
 - township_name | township_name
 - nbhd | neighborhood_code
 - mailed_bldg | mailed_bldg
 - mailed_land | mailed_land
 - mailed_tot | mailed_tot
 - mailed_hie | mailed_hie
 - certified_bldg | certified_bldg
 - certified_land | certified_land
 - certified_tot | certified_tot
 - certified_hie | certified_hie
 - board_bldg | board_bldg
 - board_land | board_land
 - board_tot | board_tot
 - board_hie | board_hie
 - row_id | row_id
license/attribution: Cook County Assessor's Office
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && echo "=== UZYT years ===" && cat bulk/dc_uzyt_years.bin && echo "=== X54S years ===" && cat bulk/dc_x54s_years2.bin && echo "=== CSI K years ===" && cat bulk/dc_csik_years2.bin && echo "=== UZYT sample ===" && cat bulk/dc_uzyt_sample.bin && echo "=== X54S sample2 ===" && cat bulk/dc_x54s_sample2.bin && echo "=== meta summary ===" && /home/greenknight/miniconda/bin/python -c "
import json
for n in ['uzyt','tnes','y282']:
 d=json.load(open('bulk/dc_'+n+'_meta.bin'))
 print(n, '|', d.get('name'), '| rows=',d.get('rowsUpdatedAt'),'| attribution=',d.get('attribution'),'| desc=',(d.get('description') or '')[:160].replace(chr(10),' '))
"
=== UZYT years ===
"year"
"1999"
"2000"
"2001"
"2002"
"2003"
"2004"
"2005"
"2006"
"2007"
"2008"
"2009"
"2010"
"2011"
"2012"
"2013"
"2014"
"2015"
"2016"
"2017"
"2018"
"2019"
"2020"
"2021"
"2022"
"2023"
"2024"
"2025"
"2026"
=== X54S years ===
"year"
"1999"
"2000"
"2001"
"2002"
"2003"
"2004"
"2005"
"2006"
"2007"
"2008"
"2009"
"2010"
"2011"
"2012"
"2013"
"2014"
"2015"
"2016"
"2017"
"2018"
"2019"
"2020"
"2021"
"2022"
"2023"
"2024.0"
"2025.0"
"2026.0"
=== CSI K years ===
"year"
"2021"
"2022"
"2023"
"2024"
"2025"
=== UZYT sample ===
"pin","year","class","township_code","township_name","nbhd","mailed_bldg","mailed_land","mailed_tot","mailed_hie","certified_bldg","certified_land","certified_tot","certified_hie","board_bldg","board_land","board_tot","board_hie","row_id"
"32213210090000","2020","202","12","Bloom","12111","2287","1007","3294","0","2287","1007","3294","0","2287","1007","3294","0","322132100900002020"
"32214030050000","2020","EX","12","Bloom","12111","0","0","0","0","0","0","0","0","0","0","0","0","322140300500002020"
"32214040370000","2020","EX","12","Bloom","12111","0","0","0","0","0","0","0","0","0","0","0","0","322140403700002020"
"32214110080000","2020","EX","12","Bloom","12111","0","0","0","0","0","0","0","0","0","0","0","0","322141100800002020"
"32214180030000","2020","EX","12","Bloom","12111","0","0","0","0","0","0","0","0","0","0","0","0","322141800300002020"
=== X54S sample2 ===
"pin","year","card","class","township_code","tieback_key_pin","tieback_proration_rate","card_proration_rate","cdu","pin_is_multicard","pin_num_cards","pin_is_multiland","pin_num_landlines","char_yrblt","char_bldg_sf","char_land_sf","char_beds","char_rooms","char_fbath","char_hbath","char_frpl","char_type_resd","char_cnst_qlty","char_apts","char_attic_fnsh","char_gar1_att","char_gar1_area","char_gar1_size","char_gar1_cnst","char_attic_type","char_bsmt","char_ext_wall","char_heat","char_repair_cnd","char_bsmt_fin","char_roof_cnst","char_use","char_site","char_ncu","char_renovation","char_porch","char_air","char_tp_plan","row_id"
"01011000020000","1999","1","205","10",,"1.0","0.0","AV","false","1","false","1","1901","1835",,"4","7","2","1","1","2 Story","Average","None","None","No","No","2 cars","Frame","Partial","Full","Frame","Hot Water Steam","Average","Unfinished","Shingle + Asphalt","Single-Family","Not Relevant To Value","0",,"Frame Enclosed","No Central A/C","Architect","0101100002000011999"
"01011000020000","2000","1","205","10",,"1.0","0.0","AV","false","1","false","1","1901","1835",,"4","7","2","1","1","2 Story","Average","None","None","No","No","2 cars","Frame","Partial","Full","Frame","Hot Water Steam","Average","Unfinished","Shingle + Asphalt","Single-Family","Not Relevant To Value","0",,"Frame Enclosed","No Central A/C","Architect","0101100002000012000"
"01011000020000","2001","1","205","10",,"1.0","0.0","AV","false","1","false","1","1901","1835",,"4","7","2","1","1","2 Story","Average","None","None","No","No","2 cars","Frame","Partial","Full","Frame","Hot Water Steam","Average","Unfinished","Shingle + Asphalt","Single-Family","Not Relevant To Value","0",,"Frame Enclosed","No Central A/C","Architect","0101100002000012001"
"01011000020000","2002","1","205","10",,"1.0","0.0","AV","false","1","false","1","1901","1835",,"4","7","2","1","1","2 Story","Average","None","None","No","No","2 cars","Frame","Partial","Full","Frame","Hot Water Steam","Average","Unfinished","Shingle + Asphalt","Single-Family","Not Relevant To Value","0",,"Frame Enclosed","Central A/C","Architect","0101100002000012002"
"01011000040000","2000","1","218","10",,"1.0","0.0","AV","false","1","false","1","1881",,,,,,,,,"Average",,,,,,,,,,,,,,,,"0",,,,,"0101100004000012000"
=== meta summary ===
uzyt | Assessor - Assessed Values | rows= 1794744007 | attribution= Cook County Assessor's Office | desc= Land, building, and total assessed values for all Cook County parcels, from 1999 to present. The Assessor's Office uses these values for reporting, evaluating a
tnes | Assessor [Archived 05-11-2022] - Cook County Property Assessments | rows= 1631123420 | attribution= None | desc= Every assessed value in Cook County 2010 to 2020, and appeal indicators. Each PIN has three stages of assessments each year: CCAO Mailed, CCAO Certified, and Bo
y282 | Assessor - Appeals | rows= 1795456049 | attribution= Cook County Assessor's Office | desc= <i><b>Data Quality Warning:</b> Appeals for many years are currently missing from this dataset as we repopulate our system of record with updated records. We wi
[0m
Certified source resolved (`uzyt-m557`, `certified_tot`, 1999–2026). E14 source offers 2021–2025 (on-disk only 2021/2024) → refresh needed. Now profiling frozen inputs to size the fetch.
[0m$ [0mcd /home/greenknight/ward44-model && /home/greenknight/miniconda/bin/python - <<'PY'
import csv, collections
axis=set()
with open('attribution/analysis/n2-corridor/n2-corridor-axis.csv',newline='',encoding='utf-8') as f:
    r=csv.DictReader(l for l in f if not l.startswith('#'))
    for row in r: axis.add(row['pin10'])
print('AXIS pins:',len(axis))
# e14
e14pins=set(); e14years=collections.Counter(); e14py=set(); e14rows=0; fmv_rows=0
with open('attribution/captures/e14-commval-ward-universe.csv',newline='',encoding='utf-8') as f:
    for row in csv.DictReader(f):
        e14rows+=1
        p=row['keypin'].replace('-','')[:10]; e14pins.add(p); y=row['year']; e14years[y]+=1; e14py.add((p,y))
        if (row.get('finalmarketvalue') or '').strip(): fmv_rows+=1
print('E14 rows',e14rows,'pins',len(e14pins),'years',dict(e14years),'distinct(pin,year)',len(e14py),'fmv-nonblank',fmv_rows)
print('E14 pins in axis:',len(e14pins&axis))
# e13
def ny(y):
    y=y.strip()
    try:
        f=float(y)
        return str(int(f)) if f==int(f) else y
    except: return y
e13pins=set(); e13years=collections.Counter(); e13rows=0
with open('attribution/captures/e13-reschar-ward-universe.csv',newline='',encoding='utf-8') as f:
    for row in csv.DictReader(f):
        e13rows+=1; e13pins.add(row['pin'][:10]); e13years[ny(row['year'])]+=1
print('E13 rows',e13rows,'pins',len(e13pins),'years plain/float: min',min(e13years),'max',max(e13years))
print('E13 pins in axis:',len(e13pins&axis))
union=(e14pins|e13pins)&axis
print('Value-surface union axis pins:',len(union),'| no-value-row axis pins:',len(axis-union))
# deeds
drows=[]; full=collections.Counter(); consider=0; doc=collections.Counter(); axis_hits=0
with open('attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv',newline='',encoding='utf-8') as f:
    for row in csv.DictReader(f):
        drows.append(row); p=row['pin10']; axis_hits+= p in axis
        full[tuple(sorted(row.items()))]+=1
        c=(row.get('consideration') or '').strip()
        if c: consider+=1
        doc[row['doc_type_normalized']]+=1
print('DEEDS rows',len(drows),'axis rows',axis_hits,'distinct full rows',len(full),'dups',sum(v-1 for v in full.values()))
print('consideration-bearing raw',consider,'doc types',dict(doc))
PY
AXIS pins: 5133
E14 rows 1553 pins 744 years {'2024': 792, '2021': 761} distinct(pin,year) 1437 fmv-nonblank 1469
E14 pins in axis: 744
E13 rows 83588 pins 2925 years plain/float: min 1999 max 2026
E13 pins in axis: 2925
Value-surface union axis pins: 3589 | no-value-row axis pins: 1544
DEEDS rows 841 axis rows 841 distinct full rows 683 dups 158
consideration-bearing raw 705 doc types {'TRUSTEES DEED': 139, 'WARRANTY DEED': 366, 'DEED IN TRUST': 93, 'SPECIAL WARRANTY DEED': 43, 'CORRECTED DEED': 3, 'DEED': 20, 'QUIT CLAIM DEED': 148, 'TRUST DEED': 27, 'CORRECTED WARRANTY DEED': 1, 'CORRECTED QUIT CLAIM DEED': 1}
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== CRS probe sample contains pin14? ===" && grep -o '14201130030000' attribution/captures/value-panel-v1/bulk/crs_result_sample.bin | wc -l && echo "=== sales recorded_date range (wave1) ===" && /home/greenknight/miniconda/bin/python - <<'PY'
import csv,datetime
ds=[]
with open('attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv',newline='',encoding='utf-8') as f:
    for r in csv.DictReader(f):
        s=r['recorded_date'].strip()
        if s:
            d=datetime.datetime.strptime(s,'%m/%d/%Y').date(); ds.append(d)
print('n dated',len(ds),'min',min(ds),'max',max(ds))
PY
=== CRS probe sample contains pin14? ===
6
=== sales recorded_date range (wave1) ===
n dated 841 min 1985-07-30 max 2026-11-16
[0m
[0m← [0mWrite attribution/captures/value-panel-v1/vp1-source-probe.md
Wrote file successfully.
[0m
All probe rungs resolved. Writing the FIRST deliverable (byte-stable source-probe receipt) before any bulk fetch.
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && sha256sum vp1-source-probe.md && cp vp1-source-probe.md /tmp/vp1-probe-snapshot.md && sha256sum /tmp/vp1-probe-snapshot.md
9945550c94b00bb50c7feb804fb809a7c662ec64a0b9864f59e5c5a9d3ca779d  vp1-source-probe.md
9945550c94b00bb50c7feb804fb809a7c662ec64a0b9864f59e5c5a9d3ca779d  /tmp/vp1-probe-snapshot.md
[0m
Probe receipt pinned (sha `9945550c…3ca779d`). Now the bulk harness: chunked certified + E14 refresh fetches, all logged.
[0m← [0mWrite attribution/captures/value-panel-v1/fetch_vp1_bulk.py
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python fetch_vp1_bulk.py
axis 5133 chunks 11 market-gap pins 4389
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python - <<'PY'
import csv, collections, glob, os
rows=list(csv.DictReader(open('chunk-log.csv',newline='')))
print('chunk-log rows:',len(rows))
st=collections.Counter((r['kind'],r['status']) for r in rows)
for k,v in sorted(st.items()): print(' ',k,v)
print('foreign hosts:', set(r['host'] for r in rows) - {'datacatalog.cookcountyil.gov','crs.cookcountyclerkil.gov'})
print('FAILED rows:')
for r in rows:
    if r['status'].startswith('FAILED'): print('  ',r['fetch_id'],r['http_status'],r['reason_code'])
print('--- bulk files ---')
for p in sorted(glob.glob('bulk/certified-chunk*.csv'))+sorted(glob.glob('bulk/market-*.csv')):
    n=max(0,sum(1 for _ in open(p))-1)
    print(os.path.basename(p), os.path.getsize(p),'bytes', n,'rows')
PY
chunk-log rows: 132
  ('bulk-certified', 'CAPTURED') 15
  ('bulk-market-gap', 'FAILED') 33
  ('bulk-market-gap', 'FAILED-AFTER-3') 11
  ('bulk-market-new', 'FAILED') 33
  ('bulk-market-new', 'FAILED-AFTER-3') 11
  ('count', 'CAPTURED') 3
  ('crs', 'CAPTURED') 1
  ('discovery', 'CAPTURED') 1
  ('discovery', 'FAILED') 3
  ('discovery', 'FAILED-AFTER-3') 1
  ('metadata', 'CAPTURED') 4
  ('sample', 'CAPTURED') 5
  ('years', 'CAPTURED') 3
  ('years', 'FAILED') 6
  ('years', 'FAILED-AFTER-3') 2
foreign hosts: set()
FAILED rows:
   DC-X54S-YEARS 400 HTTP_OR_CURL_ERROR
   DC-X54S-YEARS 400 HTTP_OR_CURL_ERROR
   DC-X54S-YEARS 400 HTTP_OR_CURL_ERROR
   DC-X54S-YEARS  BOUNDED-RETRY-EXHAUSTED
   DC-CSIK-YEARS 400 HTTP_OR_CURL_ERROR
   DC-CSIK-YEARS 400 HTTP_OR_CURL_ERROR
   DC-CSIK-YEARS 400 HTTP_OR_CURL_ERROR
   DC-CSIK-YEARS  BOUNDED-RETRY-EXHAUSTED
   DC-CERT-CATALOG 404 HTTP_OR_CURL_ERROR
   DC-CERT-CATALOG 404 HTTP_OR_CURL_ERROR
   DC-CERT-CATALOG 404 HTTP_OR_CURL_ERROR
   DC-CERT-CATALOG  BOUNDED-RETRY-EXHAUSTED
   MKT-NEW-C00 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C00 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C00 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C00  BOUNDED-RETRY-EXHAUSTED
   MKT-NEW-C01 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C01 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C01 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C01  BOUNDED-RETRY-EXHAUSTED
   MKT-NEW-C02 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C02 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C02 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C02  BOUNDED-RETRY-EXHAUSTED
   MKT-NEW-C03 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C03 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C03 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C03  BOUNDED-RETRY-EXHAUSTED
   MKT-NEW-C04 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C04 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C04 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C04  BOUNDED-RETRY-EXHAUSTED
   MKT-NEW-C05 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C05 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C05 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C05  BOUNDED-RETRY-EXHAUSTED
   MKT-NEW-C06 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C06 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C06 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C06  BOUNDED-RETRY-EXHAUSTED
   MKT-NEW-C07 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C07 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C07 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C07  BOUNDED-RETRY-EXHAUSTED
   MKT-NEW-C08 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C08 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C08 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C08  BOUNDED-RETRY-EXHAUSTED
   MKT-NEW-C09 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C09 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C09 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C09  BOUNDED-RETRY-EXHAUSTED
   MKT-NEW-C10 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C10 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C10 400 HTTP_OR_CURL_ERROR
   MKT-NEW-C10  BOUNDED-RETRY-EXHAUSTED
   MKT-GAP-C00 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C00 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C00 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C00  BOUNDED-RETRY-EXHAUSTED
   MKT-GAP-C01 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C01 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C01 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C01  BOUNDED-RETRY-EXHAUSTED
   MKT-GAP-C02 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C02 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C02 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C02  BOUNDED-RETRY-EXHAUSTED
   MKT-GAP-C03 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C03 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C03 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C03  BOUNDED-RETRY-EXHAUSTED
   MKT-GAP-C04 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C04 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C04 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C04  BOUNDED-RETRY-EXHAUSTED
   MKT-GAP-C05 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C05 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C05 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C05  BOUNDED-RETRY-EXHAUSTED
   MKT-GAP-C06 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C06 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C06 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C06  BOUNDED-RETRY-EXHAUSTED
   MKT-GAP-C07 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C07 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C07 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C07  BOUNDED-RETRY-EXHAUSTED
   MKT-GAP-C08 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C08 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C08 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C08  BOUNDED-RETRY-EXHAUSTED
   MKT-GAP-C09 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C09 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C09 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C09  BOUNDED-RETRY-EXHAUSTED
   MKT-GAP-C10 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C10 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C10 400 HTTP_OR_CURL_ERROR
   MKT-GAP-C10  BOUNDED-RETRY-EXHAUSTED
--- bulk files ---
certified-chunk-00-off0.csv 1761675 bytes 18752 rows
certified-chunk-01-off0.csv 1918777 bytes 20458 rows
certified-chunk-02-off0.csv 1900477 bytes 20223 rows
certified-chunk-03-off0.csv 1803932 bytes 19199 rows
certified-chunk-04-off0.csv 2762890 bytes 29496 rows
certified-chunk-05-off0.csv 2587664 bytes 27752 rows
certified-chunk-06-off0.csv 4642602 bytes 50000 rows
certified-chunk-06-off50000.csv 3971370 bytes 43024 rows
certified-chunk-07-off0.csv 4637071 bytes 50000 rows
certified-chunk-07-off50000.csv 568757 bytes 5923 rows
certified-chunk-08-off0.csv 4619800 bytes 50000 rows
certified-chunk-08-off100000.csv 1781489 bytes 18922 rows
certified-chunk-08-off50000.csv 4626655 bytes 50000 rows
certified-chunk-09-off0.csv 2600000 bytes 27813 rows
certified-chunk-10-off0.csv 2429192 bytes 26003 rows
market-gap-chunk-00.csv 20925 bytes 0 rows
market-gap-chunk-01.csv 20565 bytes 0 rows
market-gap-chunk-02.csv 20601 bytes 0 rows
market-gap-chunk-03.csv 20601 bytes 0 rows
market-gap-chunk-04.csv 20853 bytes 0 rows
market-gap-chunk-05.csv 20097 bytes 0 rows
market-gap-chunk-06.csv 18441 bytes 0 rows
market-gap-chunk-07.csv 18225 bytes 0 rows
market-gap-chunk-08.csv 18981 bytes 0 rows
market-gap-chunk-09.csv 20673 bytes 0 rows
market-gap-chunk-10.csv 20313 bytes 0 rows
market-new-chunk-00.csv 22497 bytes 0 rows
market-new-chunk-01.csv 22497 bytes 0 rows
market-new-chunk-02.csv 22497 bytes 0 rows
market-new-chunk-03.csv 22497 bytes 0 rows
market-new-chunk-04.csv 22497 bytes 0 rows
market-new-chunk-05.csv 22497 bytes 0 rows
market-new-chunk-06.csv 22497 bytes 0 rows
market-new-chunk-07.csv 22497 bytes 0 rows
market-new-chunk-08.csv 22497 bytes 0 rows
market-new-chunk-09.csv 22497 bytes 0 rows
market-new-chunk-10.csv 22353 bytes 0 rows
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && head -c 1200 bulk/market-new-chunk-00.csv; echo; echo "=== certified sample row ==="; sed -n '1,2p' bulk/certified-chunk-00-off0.csv
{"message":"Query coordinator error: query.soql.no-such-column; No such column: row_id; position: Map(row -> 1, column -> 1269, line -> \"SELECT `keypin`, `pins`, `year`, `township`, `sheet`, `class_es`, `studiounits`, `_1brunits`, `_2brunits`, `_3brunits`, `_4brunits`, `tot_units`, `address`, `adj_rent_sf`, `aprx_comm_sf`, `apt`, `avgdailyrate`, `bldgsf`, `gross_building_area`, `caprate`, `carwash`, `category`, `ceilingheight`, `cost_day_bed`, `costapproach_sf`, `covidadjvacancy`, `ebitda`, `egi`, `excesslandarea`, `excesslandval`, `exp`, `f_r`, `finalmarketvalue`, `finalmarketvalue_bed`, `finalmarketvalue_key`, `finalmarketvalue_sf`, `finalmarketvalue_unit`, `idphlicense`, `incomemarketvalue`, `incomemarketvalue_sf`, `investmentrating`, `land_bldg`, `landsf`, `model`, `nbhd`, `netrentablesf`, `noi`, `oiltankvalue_atypicaloby`, `owner`, `parking`, `parkingsf`, `pctownerinterest`, `permit_partial_demovalue`, `permit_partial_demovalue_reason`, `pgi`, `property_name_description`, `property_type_use`, `reportedoccupancy`, `revenuebed_day`, `revpar`, `roomrev`, `salecompmarketvalue_sf`, `sap`, `sapdeduction`, `saptier`, `stories`, `subclass2`, `taxdist`, `taxpayer`, `totalrevreported`,
=== certified sample row ===
"pin","year","township_code","township_name","class","certified_bldg","certified_land","certified_tot","certified_hie","row_id"
"14201040080000","2002","73","Lake View","211","33712","8179","41891",,"142010400800002002"
[0m
Market queries failed: `row_id` doesn't exist on `csik-bsws`. Fixing the column list and re-running only the market fetches (bound retries already logged).
[0m← [0mWrite attribution/captures/value-panel-v1/fetch_vp1_market.py
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python fetch_vp1_market.py && /home/greenknight/miniconda/bin/python - <<'PY'
import csv,glob,os,collections
rows=list(csv.DictReader(open('chunk-log.csv',newline='')))
m=[r for r in rows if r['fetch_id'].startswith('MKT-')]
print('market rows',len(m),'status',collections.Counter(r['status'] for r in m))
for p in sorted(glob.glob('bulk/market-new-chunk*.csv'))[:2]:
    lines=open(p).read().splitlines()
    print(os.path.basename(p),'rows',len(lines)-1,'| header:',lines[0][:120])
    print('  first:',lines[1][:160] if len(lines)>1 else 'NONE')
print('--- gap ---')
p='bulk/market-gap-chunk-00.csv'; lines=open(p).read().splitlines()
print(os.path.basename(p),'rows',len(lines)-1,'| first:',lines[1][:160] if len(lines)>1 else 'NONE')
PY
done
market rows 110 status Counter({'FAILED': 66, 'FAILED-AFTER-3': 22, 'CAPTURED': 22})
market-new-chunk-00.csv rows 0 | header: "keypin","pins","year","township","address","finalmarketvalue"
  first: NONE
market-new-chunk-01.csv rows 0 | header: "keypin","pins","year","township","address","finalmarketvalue"
  first: NONE
--- gap ---
market-gap-chunk-00.csv rows 0 | first: NONE
[0m
[0m✗ [0mWrite  failed
[91m[1mError: [0mThe write tool was called with invalid arguments: SchemaError(Missing key
  at ["filePath"]).
Please rewrite the input so it satisfies the expected schema.
Market queries return HTTP 200 but 0 rows — likely a datatype/operator mismatch. Running logged diagnostics on the allowed host.
[0m
[0m← [0mWrite attribution/captures/value-panel-v1/fetch_vp1_diag.py
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python fetch_vp1_diag.py && echo "=== csik year datatype ===" && /home/greenknight/miniconda/bin/python -c "
import json
d=json.load(open('bulk/dc_csik_meta.bin'))
for c in d.get('columns',[]):
    if c.get('fieldName') in ('year','keypin','pins'):
        print(c.get('fieldName'), '|', c.get('name'), '|', c.get('dataTypeName'))
"
DC-CSIK-META -> {   "id" : "csik-bsws",   "name" : "Assessor - Commercial Valuation Data",   "assetType" : "dataset",   "attribution" : "Cook County Assessor's Office",   "averageRating" : 0,   "category" : "Property & Taxation",   "cre
MKT-DIAG-YNUM -> "count" "13378" 
MKT-DIAG-YSTR -> "count" "13378" 
MKT-DIAG-PIN -> "count" "5" 
MKT-DIAG-PINY -> "count" "0" 
=== csik year datatype ===
Traceback (most recent call last):
  File "<string>", line 3, in <module>
    d=json.load(open('bulk/dc_csik_meta.bin'))
                ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'bulk/dc_csik_meta.bin'
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python -c "
import json
d=json.load(open('bulk/dc-csik-meta.bin'))
for c in d.get('columns',[]):
    if c.get('fieldName') in ('year','keypin','pins'):
        print(c.get('fieldName'),'|',c.get('name'),'|',c.get('dataTypeName'))
" && echo "=== on-disk years for pin 1420104023 ===" && /home/greenknight/miniconda/bin/python -c "
import csv
ys=[r['year'] for r in csv.DictReader(open('/home/greenknight/ward44-model/attribution/captures/e14-commval-ward-universe.csv',newline='')) if r['keypin'].replace('-','')[:10]=='1420104023']
print(len(ys), ys)
" && echo "=== saved MKT-NEW url ===" && /home/greenknight/miniconda/bin/python -c "
import csv
r=[x for x in csv.DictReader(open('chunk-log.csv',newline='')) if x['fetch_id']=='MKT-NEW-C00' and x['status']=='CAPTURED'][-1]
print(r['url'][:600])
"
keypin | keypin | text
pins | pins | text
year | year | number
=== on-disk years for pin 1420104023 ===
5 ['2024', '2024', '2024', '2024', '2021']
=== saved MKT-NEW url ===
https://datacatalog.cookcountyil.gov/resource/csik-bsws.csv?$where=substring(replace(keypin,'-',''),1,10)%20IN%20('1420104001','1420104002','1420104003','1420104004','1420104005','1420104006','1420104007','1420104008','1420104009','1420104010','1420104011','1420104012','1420104013','1420104015','1420104016','1420104018','1420104019','1420104020','1420104021','1420104022','1420104023','1420104024','1420104025','1420108001','1420108003','1420108004','1420108005','1420108010','1420108011','1420108012','1420108013','1420108015','1420108016','1420108019','1420108020','1420108021','1420108022','1420
[0m
[0m← [0mWrite attribution/captures/value-panel-v1/fetch_vp1_diag2.py
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python fetch_vp1_diag2.py
MKT-D2-MULTI-STR -> "count" "41296" 
MKT-D2-MULTI-NUM -> "count" "41296" 
MKT-D2-PIN-Y2022 -> "count" "0" 
MKT-D2-PIN-ALL -> "count" "101" 
MKT-D2-PIN-Y2024 -> "count" "56"
[0m
[0m← [0mWrite attribution/captures/value-panel-v1/fetch_vp1_market_all.py
Wrote file successfully.
[0m
Diagnosis: source E14 has 2022–2025 rows only for non-axis pins; axis pins carry 2021/2024. Fetching all E14 source rows for the axis (11 chunks) to measure the exact axis window.
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python fetch_vp1_market_all.py
MKT-ALL-C00 rows 97 bytes 9760
MKT-ALL-C01 rows 105 bytes 10839
MKT-ALL-C02 rows 108 bytes 10257
MKT-ALL-C03 rows 96 bytes 9784
MKT-ALL-C04 rows 94 bytes 8798
MKT-ALL-C05 rows 129 bytes 12315
MKT-ALL-C06 rows 239 bytes 23119
MKT-ALL-C07 rows 262 bytes 24997
MKT-ALL-C08 rows 198 bytes 19967
MKT-ALL-C09 rows 109 bytes 11301
MKT-ALL-C10 rows 116 bytes 11018
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python - <<'PY'
import csv,glob,collections
years=collections.Counter(); pins=set(); rows=[]
for p in sorted(glob.glob('bulk/market-axis-chunk-*.csv')):
    for r in csv.DictReader(open(p,newline='')):
        rows.append(r); years[r['year']]+=1; pins.add(r['keypin'].replace('-','')[:10])
print('fetched E14 axis rows',len(rows),'pins',len(pins),'years',dict(years))
# compare with on-disk distinct (pin,year,fmv)
def key(r): return (r['keypin'].replace('-','')[:10], r['year'], r['finalmarketvalue'])
src={key(r) for r in rows}
disk=set()
for r in csv.DictReader(open('/home/greenknight/ward44-model/attribution/captures/e14-commval-ward-universe.csv',newline='')):
    disk.add(key(r))
print('src distinct',len(src),'disk distinct',len(disk))
print('src - disk',len(src-disk),'disk - src',len(disk-src))
print('sample src-disk',list(src-disk)[:5])
# certified coverage
crows=[]
for p in sorted(glob.glob('bulk/certified-chunk-*.csv')):
    crows.extend(csv.DictReader(open(p,newline='')))
cpins={r['pin'][:10] for r in crows}; cy=collections.Counter(r['year'] for r in crows)
print('cert rows',len(crows),'pins',len(cpins),'years',min(cy),max(cy),'distinct(pin,year)',len({(r['pin'][:10],r['year']) for r in crows}))
PY
fetched E14 axis rows 1553 pins 744 years {'2024': 792, '2021': 761}
src distinct 1518 disk distinct 1518
src - disk 0 disk - src 0
sample src-disk []
cert rows 457565 pins 5133 years 1999 2026 distinct(pin,year) 135194
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python - <<'PY'
import csv,glob,collections
rows=[]
for p in sorted(glob.glob('bulk/certified-chunk-*.csv')):
    rows.extend(csv.DictReader(open(p,newline='')))
print('rows',len(rows))
rid=collections.Counter(r['row_id'] for r in rows)
print('distinct row_id',len(rid),'dup row_ids',sum(v-1 for v in rid.values()))
py=collections.Counter((r['pin'],r['year']) for r in rows)
print('distinct (pin14,year)',len(py),'dup',sum(v-1 for v in py.values()))
blank=sum(1 for r in rows if not r['certified_tot'].strip())
print('certified_tot blank rows',blank)
pins14=set(r['pin'] for r in rows)
print('distinct pin14',len(pins14))
multi=collections.Counter(r['pin'][:10] for r in rows)
print('pin10 with >1 row',sum(1 for v in multi.values() if v>1),'max rows per pin10',max(multi.values()))
print('sample rows:')
for r in rows[:3]: print({k:r[k] for k in ['pin','year','township_name','certified_tot','row_id']})
PY
rows 457565
distinct row_id 457565 dup row_ids 0
distinct (pin14,year) 457565 dup 0
certified_tot blank rows 0
distinct pin14 18332
pin10 with >1 row 5129 max rows per pin10 18366
sample rows:
{'pin': '14201040080000', 'year': '2002', 'township_name': 'Lake View', 'certified_tot': '41891', 'row_id': '142010400800002002'}
{'pin': '14201090431002', 'year': '2002', 'township_name': 'Lake View', 'certified_tot': '31573', 'row_id': '142010904310022002'}
{'pin': '14201100401019', 'year': '2002', 'township_name': 'Lake View', 'certified_tot': '1527', 'row_id': '142011004010192002'}
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== E14 keypin grain ===" && /home/greenknight/miniconda/bin/python - <<'PY'
import csv,collections
r=list(csv.DictReader(open('attribution/captures/e14-commval-ward-universe.csv',newline='')))
k=collections.Counter((x['keypin'],x['year']) for x in r)
print('rows',len(r),'distinct (keypin,year)',len(k),'dup',sum(v-1 for v in k.values()))
print('distinct pin10-year',len({(x['keypin'].replace('-','')[:10],x['year']) for x in r}))
PY
echo "=== stage8 parcels? ===" && ls -l tables/w44_parcels_stage8.csv 2>/dev/null && head -1 tables/w44_parcels_stage8.csv 2>/dev/null
echo "=== axis classes ===" && /home/greenknight/miniconda/bin/python -c "
import csv,collections
r=list(csv.DictReader(l for l in open('attribution/analysis/n2-corridor/n2-corridor-axis.csv',newline='') if not l.startswith('#')))
print(collections.Counter(x['class'] for x in r))
"
=== E14 keypin grain ===
rows 1553 distinct (keypin,year) 1492 dup 61
distinct pin10-year 1437
=== stage8 parcels? ===
-rw-rw-r-- 1 greenknight greenknight 434844 Nov 23 15:19 tables/w44_parcels_stage8.csv
pid,pin14,pin10,ward_precinct,parceltype,property_class,assessed_value,unit_count,r6_class,lot_area_m2,pin_lot_area_m2,value_per_m2
=== axis classes ===
Counter({'OTHER': 2196, 'RESIDENTIAL-STREET': 2170, 'CORRIDOR-COMMERCIAL': 745, 'UNCLASSIFIABLE-ADDRESS': 22})
[0m
[0m$ [0mcd /home/greenknight/ward44-model && /home/greenknight/miniconda/bin/python - <<'PY'
import csv,collections
# axis
axis={r['pin10']:r['class'] for r in csv.DictReader(l for l in open('attribution/analysis/n2-corridor/n2-corridor-axis.csv',newline='') if not l.startswith('#'))}
# value union
e13=set(); e14=set()
for r in csv.DictReader(open('attribution/captures/e13-reschar-ward-universe.csv',newline='')): e13.add(r['pin'][:10])
for r in csv.DictReader(open('attribution/captures/e14-commval-ward-universe.csv',newline='')): e14.add(r['keypin'].replace('-','')[:10])
union=(e13|e14)&set(axis); gap=set(axis)-union
print('union',len(union),'gap',len(gap))
print('gap by corridor',dict(collections.Counter(axis[p] for p in gap)))
# precinct from stage8
prec={}
for r in csv.DictReader(open('tables/w44_parcels_stage8.csv',newline='')):
    prec[r['pin10']]=r['ward_precinct']
print('stage8 pins',len(prec),'gap with precinct',sum(1 for p in gap if p in prec))
pgap=collections.Counter(prec.get(p,'PRECINCT-UNKNOWN') for p in gap)
print('gap by precinct',dict(sorted(pgap.items())))
# deeds census
d=list(csv.DictReader(open('attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv',newline='')))
full=collections.Counter(tuple(sorted(r.items())) for r in d)
keep=[r for r in d if (r.get('consideration') or '').strip()]
keys={(r['pin10'],r['doc_number'],r['consideration']) for r in keep}
print('deeds rows',len(d),'distinct full',len(full),'dup full',sum(v-1 for v in full.values()))
print('consideration raw',len(keep),'blank',len(d)-len(keep),'distinct key',len(keys))
# full-key distinct among consideration-bearing
fullkey=collections.Counter(tuple(sorted(r.items())) for r in keep)
print('distinct full rows among cons-bearing',len(fullkey),'dup among cons-bearing',sum(v-1 for v in fullkey.values()))
PY
union 3589 gap 1544
gap by corridor {'RESIDENTIAL-STREET': 646, 'CORRIDOR-COMMERCIAL': 247, 'OTHER': 632, 'UNCLASSIFIABLE-ADDRESS': 19}
stage8 pins 5137 gap with precinct 1544
gap by precinct {'44001': 20, '44002': 69, '44003': 28, '44004': 27, '44005': 73, '44006': 62, '44007': 21, '44008': 33, '44009': 100, '44010': 148, '44011': 82, '44012': 29, '44013': 109, '44014': 131, '44015': 37, '44016': 74, '44017': 44, '44018': 121, '44019': 119, '44020': 102, '44021': 115}
deeds rows 841 distinct full 683 dup full 158
consideration raw 705 blank 136 distinct key 540
distinct full rows among cons-bearing 570 dup among cons-bearing 135
[0m
Crosscheck nuance found: 705 raw consideration rows → 570 distinct *full rows* but 540 distinct `(pin10,doc,consideration)` keys. I'll enumerate both, never absorb. Writing the close skeleton first (marker last), then the build harness.
[0m← [0mWrite attribution/captures/value-panel-v1/close-VP1-value-panel.md
Wrote file successfully.
[0m
[0m← [0mWrite attribution/captures/value-panel-v1/build_vp1.py
Wrote file successfully.
[0m
[0m← [0mEdit attribution/captures/value-panel-v1/build_vp1.py
Index: /home/greenknight/ward44-model/attribution/captures/value-panel-v1/build_vp1.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/value-panel-v1/build_vp1.py
+++ /home/greenknight/ward44-model/attribution/captures/value-panel-v1/build_vp1.py
@@ -90,10 +90,9 @@
     mrows.append((p10, yi(r["year"]), r["keypin"], r["township"], r["address"],
                   r["class_es"], r["finalmarketvalue"]))
 mrows.sort(key=lambda x: (x[0], x[1], x[2], x[5], x[6]))
 market = []
-for i, (p10, y, kp, tw, ad, cl, fmv) in enumerate(mrows):
-    ordinal = sum(1 for j in range(len(mrows)) if False)
+for p10, y, kp, tw, ad, cl, fmv in mrows:
     market.append((p10, str(y), kp, tw, ad, cl, fmv, "",
                    "MARKET-E14-2021-2024-DISK-CONFIRMED-BY-SOURCE-REFRESH"))
 # row ordinal within (pin10,year)
 seq = collections.defaultdict(int)

[0m
Now running the build, then an independent byte-identical rebuild to verify determinism.
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python build_vp1.py && echo "=== output shas ===" && sha256sum vp1-assessed-panel.csv vp1-market-panel.csv vp1-sales-panel.csv vp1-crosscheck.csv vp1-gap-census.csv && echo "=== row counts ===" && for f in vp1-assessed-panel.csv vp1-market-panel.csv vp1-sales-panel.csv vp1-crosscheck.csv vp1-gap-census.csv; do printf "%s %s\n" "$f" "$(wc -l < "$f")"; done
axis 5133
assessed_rows 457565
market_rows 1553
sales_rows 841
gap 1544
union 3589
cons_raw 705
cons_blank 136
cons_distinct_full 570
cons_distinct_key 540
=== output shas ===
2f22e869a6cca20beca63c90897b4b0e54cd2d7ad199315fd56ae6d6cc89c687  vp1-assessed-panel.csv
18f69b61254caab97e9217abec95fae8286318d60bc75cc6f04eb9a03fe38b69  vp1-market-panel.csv
5c48008ce42daf547b4bb07dc593b6c525c957aa9efcb03f99c2494575446bac  vp1-sales-panel.csv
d33e4ab9d0649e72eeb01c1e994c3e3508a52f871658e3862d83fb3a5a685842  vp1-crosscheck.csv
a35c306f0f865eff0f2f97a6cda75153beb7a7ae967a375cea6ee1df52286c6e  vp1-gap-census.csv
=== row counts ===
vp1-assessed-panel.csv 457566
vp1-market-panel.csv 1554
vp1-sales-panel.csv 842
vp1-crosscheck.csv 33
vp1-gap-census.csv 32
[0m
[0m← [0mWrite attribution/captures/value-panel-v1/verify_vp1.py
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && /home/greenknight/miniconda/bin/python verify_vp1.py
VERIFY PASS checks=parents7+details+probe+derived5+log+invariants
[0m
Verifier PASS. Measuring session cost and gathering final stats for the close.
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && echo "=== metering ===" && sqlite3 -readonly /home/greenknight/.local/share/opencode/opencode.db "SELECT id, cost, tokens_input, tokens_output, tokens_reasoning, tokens_cache_read, tokens_cache_write, model FROM session WHERE id='ses_de00cf216ffeoadGi0vFt8OClk';" && echo "=== chunk-log stats ===" && /home/greenknight/miniconda/bin/python - <<'PY'
import csv,collections,hashlib
rows=list(csv.DictReader(open('chunk-log.csv',newline='')))
print('rows',len(rows),'sha',hashlib.sha256(open('chunk-log.csv','rb').read()).hexdigest())
print('captured',sum(1 for r in rows if r['status']=='CAPTURED'),'failed',sum(1 for r in rows if r['status'].startswith('FAILED')))
print('bytes total',sum(int(r['bytes']) for r in rows if r['bytes']))
print('hosts',set(r['host'] for r in rows))
PY
echo "=== wall ===" && date -u '+%Y-%m-%dT%H:%M:%SZ'
=== metering ===
ses_de00cf216ffeoadGi0vFt8OClk|0.016710358|112379|26124|27147|3528345|0|{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}
=== chunk-log stats ===
rows 175 sha 875267a6255cf8aa5a5401be20c2e3d59e13804b3e9221289ba22f4960def5d3
captured 75 failed 100
bytes total 43342013
hosts {'crs.cookcountyclerkil.gov', 'datacatalog.cookcountyil.gov'}
=== wall ===
2026-11-28T02:35:49Z
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/value-panel-v1 && sha256sum vp1-source-probe.md chunk-log.csv vp1-assessed-panel.csv vp1-market-panel.csv vp1-sales-panel.csv vp1-crosscheck.csv vp1-gap-census.csv build_vp1.py verify_vp1.py fetch_vp1.py fetch_vp1_probe2.py fetch_vp1_bulk.py fetch_vp1_market.py fetch_vp1_market_all.py fetch_vp1_diag.py fetch_vp1_diag2.py && echo "=== manifest tail ===" && tail -n 3 /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv
9945550c94b00bb50c7feb804fb809a7c662ec64a0b9864f59e5c5a9d3ca779d  vp1-source-probe.md
875267a6255cf8aa5a5401be20c2e3d59e13804b3e9221289ba22f4960def5d3  chunk-log.csv
2f22e869a6cca20beca63c90897b4b0e54cd2d7ad199315fd56ae6d6cc89c687  vp1-assessed-panel.csv
18f69b61254caab97e9217abec95fae8286318d60bc75cc6f04eb9a03fe38b69  vp1-market-panel.csv
5c48008ce42daf547b4bb07dc593b6c525c957aa9efcb03f99c2494575446bac  vp1-sales-panel.csv
d33e4ab9d0649e72eeb01c1e994c3e3508a52f871658e3862d83fb3a5a685842  vp1-crosscheck.csv
a35c306f0f865eff0f2f97a6cda75153beb7a7ae967a375cea6ee1df52286c6e  vp1-gap-census.csv
ef11c9271adb449740b79fdad9ef279dab3a2655fd1a30360b48ca839ea84f47  build_vp1.py
a2159823febacf42d5d881ccb5bedd9047b46fcda698f8a8188eb4c3c9de914b  verify_vp1.py
833134d6715a3fa8c7a4cb17f0441a349bdbe62631072e8bd17d62ad3643140e  fetch_vp1.py
6f945f0c0d28486afae463706637889e269daef999849e43f45686cd95faf120  fetch_vp1_probe2.py
190825f51a72e0a0b30796fb21752adf5507a278e573c0e3964f26261501ce16  fetch_vp1_bulk.py
1d9cc4d032e5093545bb162b740b3c73247595946f724e6cf5b17b8c3a640e68  fetch_vp1_market.py
af87dabd930d44ffb4a6193efe482391e5629ee745996ca1c41333ebfc00b4df  fetch_vp1_market_all.py
c17045e068322072668b2c79e3affe83267bb4a1c3864d14051d68adb1ca1785  fetch_vp1_diag.py
a6459265784b7dcf196e54452feaf17ae5af7ebffce43c0798cf1e916c494456  fetch_vp1_diag2.py
=== manifest tail ===
D1-BUILD,ANALYSIS,ATTR-D1-DISTRICTS,,deterministic build harness,build_d1.py,1,2026-11-27,/home/greenknight/ward44-model/attribution/captures/district-boundaries-v1/build_d1.py,cc5c7f630d764761b187ef79bb2eeaa7fef0258e434a66b43c332c8bd994ef86,1
D1-VERIFY,ANALYSIS,ATTR-D1-DISTRICTS,,independent reconciliation verifier; 25/25 PASS,verify_d1.py,1,2026-11-27,/home/greenknight/ward44-model/attribution/captures/district-boundaries-v1/verify_d1.py,78f2461c8ab027df614a9984d42cdafe67dc996686faa1350877e1815f6eadfa,1
D1-CLOSE,CAPTURE,ATTR-D1-DISTRICTS,,"seat close (provenance, censuses, cross-check, acceptance, metering, marker DONE-D1)",,1,2026-11-27,/home/greenknight/ward44-model/attribution/captures/district-boundaries-v1/close-D1-districts.md,467ef1fa437afafb21a834db8229e19578e8d0fc677135b1ec6452b6d440b388,1
[0m
[0m← [0mWrite attribution/captures/value-panel-v1/close-VP1-value-panel.md
Wrote file successfully.
[0m
[0m← [0mEdit attribution/captures/value-panel-v1/close-VP1-value-panel.md
Index: /home/greenknight/ward44-model/attribution/captures/value-panel-v1/close-VP1-value-panel.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/value-panel-v1/close-VP1-value-panel.md
+++ /home/greenknight/ward44-model/attribution/captures/value-panel-v1/close-VP1-value-panel.md
@@ -194,4 +194,6 @@
 - Determinism: PASS — 5 derived CSV shas byte-identical on re-build.
 - Fetch discipline: PASS — 2 pinned hosts only; chunk-log one row per
   HTTP attempt with bounded retries; size gate declared/enforced; no
   chunk-log drift after write.
+
+DONE-VP1

[0m
Close written. Appending completion marker last, then ledger and manifest rows with final shas.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== final close sha ===" && sha256sum attribution/captures/value-panel-v1/close-VP1-value-panel.md && echo "=== marker tail ===" && tail -n 3 attribution/captures/value-panel-v1/close-VP1-value-panel.md && echo "=== manifest header ===" && head -1 attribution/analysis/wave-manifest.csv && echo "=== ledger tail line count ===" && wc -l ledger.md
=== final close sha ===
0e2df700642457a4c7d8de85f2f5981a6f42c1882a776a810bcbb3b62c504644  attribution/captures/value-panel-v1/close-VP1-value-panel.md
=== marker tail ===
  chunk-log drift after write.

DONE-VP1
=== manifest header ===
slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count
=== ledger tail line count ===
491 ledger.md
[0m
[0m$ [0mcd /home/greenknight/ward44-model && tail -n 2 ledger.md && echo "---MANIFEST LAST 1---" && tail -n 1 attribution/analysis/wave-manifest.csv
- FINDINGS (facts only): 5 SSA districts intersect ward 44 (SSA# 8, SSA#23, SSA#18, SSA#17-2025, SSA#27), 1 TIF (T-180 "Red and Purple Modernization Phase One Project"; ref T-180, approval_d 2016-11-30, expiration 2052-12-31); ward area 4,413,640.988527 m², SSA inward area sum 1,053,720.593021 m², TIF 2,832,378.790385 m². 5,133/5,133 axis pins have N4 geometry. Majority-area rule (>50% of parcel area in EPSG:6454): SSA 1,200 majority / 352 AMBIGUOUS-SLIVER / 3,581 no-district, 44 multi-district pins; TIF 4,255 majority / 35 sliver / 843 no-district. SSA#23 has 23 member pins but 0 majority — reported. SSA levy rate/year NOT-PUBLISHED-IN-LAYER, no levy computed. TIF bidirectional cross-check: PDF pin set EMPTY (0 rows; tif-pdfs-close.md: 0 PDF targets, 0 downloads, 0 PIN rows), polygon-derived 4,290 pins; MATCHED 0, PDF_ONLY 0, POLYGON_ONLY 4,290 enumerated — delta reported, never absorbed; PDF-pin capture a named OPEN. Corridor tags are N2 axis strings verbatim.
- ACCEPTANCE: all 5 charge falsifiers PASS; two full builds byte-identical (6 derived artifact shas, 0 drift); independent verify_d1.py 25/25 PASS, 0 count gaps; probe byte-stable 511aaafc…0059e8e; no duplicate district, no unassigned non-sliver pin; parent artifacts byte-unchanged; R-B3 facts only. Close: attribution/captures/district-boundaries-v1/close-D1-districts.md — DONE-D1.
---MANIFEST LAST 1---
D1-CLOSE,CAPTURE,ATTR-D1-DISTRICTS,,"seat close (provenance, censuses, cross-check, acceptance, metering, marker DONE-D1)",,1,2026-11-27,/home/greenknight/ward44-model/attribution/captures/district-boundaries-v1/close-D1-districts.md,467ef1fa437afafb21a834db8229e19578e8d0fc677135b1ec6452b6d440b388,1
[0m
[0m← [0mEdit ledger.md
Index: /home/greenknight/ward44-model/ledger.md
===================================================================
--- /home/greenknight/ward44-model/ledger.md
+++ /home/greenknight/ward44-model/ledger.md
@@ -488,4 +488,12 @@
 - DELIVERABLE: attribution/captures/district-boundaries-v1/ — d1-source-probe.md (sha 511aaafc0a44a5e55c2b2591b892fd08feddf3d64e2f0d77ce356ea4c0059e8e, written first, byte-stable), bulk/ssa-ward-bbox-source.geojson (5 rows, sha 252492b254e36b94d19c1cbb1c9c6ca47125534d61d528de98ede158de712dff), bulk/tif-ward-bbox-source.geojson (1 row, sha d9cec5d39d513e62b0df6c2297a2d8fa04e4c732f1b0c9c8c4d7df5bcf4789b3), d1-ssa-ward44.geojson (5 features, sha e74304fb21d590336a4248f2e75d19dae96a302c5acb30781a53fc6d1ee4c0c8), d1-tif-ward44.geojson (1 feature, sha 12e0f1712248fcf7980c74ce24f8b2133bcebfbc2257ca041cc02f81c90ce5cb), d1-district-parcels.csv (5,133 rows, sha 6fe4f1c2aa3c67af2ed22c1a6f8b52ea5dd4028e154de67c1e975bffdda9ef11), d1-district-census.csv (7 rows, sha 5aaf8bdd232bd258908c4199824766a487478196a9f1b6ec722fbd911b488310), d1-tif-crosscheck.csv (4,290 rows, sha a75515dade202c611e2170f1bf4791f013721bfeab92faa294b24371b4ccb156), d1-diagnostics.json (sha 66764cb9298eb37f26475a995ba5d5ca1f0124872151cfb45e63c563f59312d7), chunk-log.csv (18 rows, sha c28d0c756409e3e67ecddae81f2f5c711c12ba3fee20b45612db626949294f55), build_d1.py (sha cc5c7f630d764761b187ef79bb2eeaa7fef0258e434a66b43c332c8bd994ef86), verify_d1.py (sha 78f2461c8ab027df614a9984d42cdafe67dc996686faa1350877e1815f6eadfa), close (sha 467ef1fa437afafb21a834db8229e19578e8d0fc677135b1ec6452b6d440b388). 13 D1-* rows appended to wave-manifest.csv.
 - SOURCE: single allowed host data.cityofchicago.org; datasets cmr6-dn8c "Boundaries - Special Service Areas" (dataUpdatedAt 2025-12-08T19:38:21+0000) and eejr-xtfb "Boundaries - Tax Increment Financing Districts" (dataUpdatedAt 2026-09-29T17:35:43+0000); license SEE_TERMS_OF_USE / See Terms of Use / attribution City of Chicago / provenance official. Predicate intersects(the_geom, M4-bbox WKT) pinned after within_box containment diagnosis (SSA 1 vs 5, TIF 0 vs 1); local clip intersects M4; EPSG:6454 metres. 16 probe + 2 bulk fetches, all HTTP 200 on pinned host, 0 foreign hosts, 0 citywide rows, bounded retry 3. Chunk-log gate sha 54dcace6ccfca6b8e041b7c67a7e352485fd932edb759a76f22886ff92e0c35f (16 rows) = exact sha of first 17 lines of final 19-line file, 0 recorded-row drift.
 - FINDINGS (facts only): 5 SSA districts intersect ward 44 (SSA# 8, SSA#23, SSA#18, SSA#17-2025, SSA#27), 1 TIF (T-180 "Red and Purple Modernization Phase One Project"; ref T-180, approval_d 2016-11-30, expiration 2052-12-31); ward area 4,413,640.988527 m², SSA inward area sum 1,053,720.593021 m², TIF 2,832,378.790385 m². 5,133/5,133 axis pins have N4 geometry. Majority-area rule (>50% of parcel area in EPSG:6454): SSA 1,200 majority / 352 AMBIGUOUS-SLIVER / 3,581 no-district, 44 multi-district pins; TIF 4,255 majority / 35 sliver / 843 no-district. SSA#23 has 23 member pins but 0 majority — reported. SSA levy rate/year NOT-PUBLISHED-IN-LAYER, no levy computed. TIF bidirectional cross-check: PDF pin set EMPTY (0 rows; tif-pdfs-close.md: 0 PDF targets, 0 downloads, 0 PIN rows), polygon-derived 4,290 pins; MATCHED 0, PDF_ONLY 0, POLYGON_ONLY 4,290 enumerated — delta reported, never absorbed; PDF-pin capture a named OPEN. Corridor tags are N2 axis strings verbatim.
 - ACCEPTANCE: all 5 charge falsifiers PASS; two full builds byte-identical (6 derived artifact shas, 0 drift); independent verify_d1.py 25/25 PASS, 0 count gaps; probe byte-stable 511aaafc…0059e8e; no duplicate district, no unassigned non-sliver pin; parent artifacts byte-unchanged; R-B3 facts only. Close: attribution/captures/district-boundaries-v1/close-D1-districts.md — DONE-D1.
+
+## VP1 — 2026-11-28 (per-parcel value panel capture, ward 44 axis)
+- Seat VP1 — CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md; charge sha256 bbc3e95138dc27fa72c364fcc5ff7df536ebc924d94c0771676317c6fb96c194 (sha16 pin bbc3e95138dc27fa verified FIRST ACTION). 5 frozen inputs + T13R PINS charge ce477628…3d040a74 sha-verified at gate and re-measured at close: 0 drift; e6-details 318; parents 7/7 + container byte-unchanged.
+- Lane/billing (verbatim): cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de00cf216ffeoadGi0vFt8OClk persisted; usage.costUsd 0.016710358 measured (session.cost, opencode DB, close-authoring snapshot; tokens in 112,379 / out 26,124 / reasoning 27,147 / cache_read 3,528,345 / cache_write 0; DB model field tencent/hy4-flash / provider openrouter, brief lane line verbatim). Cap 150; flash tier. Write-first probe + close skeleton, marker last.
+- DELIVERABLE: attribution/captures/value-panel-v1/ — vp1-source-probe.md (9945550c…3ca779d, written first, byte-stable), vp1-assessed-panel.csv (457,565 rows, sha 2f22e869…cc89c687), vp1-market-panel.csv (1,553 rows, sha 18f69b61…fe38b69), vp1-sales-panel.csv (841 rows, sha 5c48008c…4575446bac), vp1-crosscheck.csv (32 rows, sha d33e4ab9…5a685842), vp1-gap-census.csv (31 rows, sha a35c306f…52286c6e), chunk-log.csv (175 fetch rows, sha 875267a6…4960def5d3), build/verify/fetch harnesses, close (sha 0e2df700…62c504644). 10 VP1-* rows appended to wave-manifest.csv.
+- SOURCE: only datacatalog.cookcountyil.gov + crs.cookcountyclerkil.gov. Certified leg RESOLVED: uzyt-m557 "Assessor - Assessed Values" (per-PIN certified_bldg/land/tot/hie, 1999–2026, pin14→pin10) — NOT e22 block-group, NOT market. Foreign-host certified candidate yeqp-u7bx on data.wcad.org (TX) NOT fetched, declared gate-FAIL. Market source csik-bsws: source-level 2021–2025 but axis-pin-level 2021/2024 only (2022/2023/2025 = 41,296 countywide rows, 0 in all 11 axis chunks); 11-chunk axis refresh = 1,553 rows identical to on-disk E14 (src−disk 0, disk−src 0) — reachable window 2021/2024, never widened. CRS route sample verified (pin14 6 hits); sales from frozen wave-1 (reuse-first). 75 CAPTURED + 100 FAILED rows (bounded 3 retries), 0 foreign hosts, 50,000-row/5 MB size gate enforced, 0 countywide bulk, 43,342,013 bytes.
+- FINDINGS (facts only): certified 457,565 rows / 5,133 axis pins / 18,332 pin14 / 135,194 pin10-year / 0 dup row_id / 0 blank certified_tot; grain (pin10,year,pin14,row_id), published rows carried verbatim with township-year basis, no aggregation. Market 744 pins / 1,437 pin10-year / 84 blank fmv kept blank; 61 duplicate (keypin,year) split-class rows carried with row_ordinal; E14 snapshots not a series. Sales 841 rows (all axis), 705 consideration-bearing / 136 blank kept blank, doc types WARRANTY 366 / QUIT CLAIM 148 / TRUSTEES 139 / DEED IN TRUST 93 / SPECIAL WARRANTY 43 / TRUST DEED 27 (+ 25 other published types), no arms-length flag. Cross-check raw 841/841 match, 683 distinct full rows / 158 dups, 570 distinct full rows among 705 bearing vs 540 distinct (pin10,doc,consideration) keys — BOTH reported, 135/165 deltas declared, never absorbed; charge's "570 distinct keys" discrepancy declared. Value-surface union 3,589 / 1,544 E13E14-no-value-row pins (corridor 646/632/247/19; 21-precinct census) — certified covers all 5,133, reported separately, never market-substituted.
+- ACCEPTANCE: all 6 charge falsifiers PASS; two full builds byte-identical (5 derived CSV shas, 0 drift); independent verify_vp1.py INDEPENDENT-PASS, 0 failures; probe byte-stable; reason-coded conservation; no blank coerced to 0; chunk-log append-only after write; parents unchanged; R-B3 facts only (no names emitted, no inference). Close: attribution/captures/value-panel-v1/close-VP1-value-panel.md — DONE-VP1.

[0m
[0m← [0mEdit attribution/analysis/wave-manifest.csv
Index: /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv
===================================================================
--- /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv
+++ /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv
@@ -199,4 +199,14 @@
 D1-DIAG,ANALYSIS,ATTR-D1-DISTRICTS,,deterministic build diagnostics,ward_area_m2;counts;membership maps,1,2026-11-27,/home/greenknight/ward44-model/attribution/captures/district-boundaries-v1/d1-diagnostics.json,66764cb9298eb37f26475a995ba5d5ca1f0124872151cfb45e63c563f59312d7,1
 D1-BUILD,ANALYSIS,ATTR-D1-DISTRICTS,,deterministic build harness,build_d1.py,1,2026-11-27,/home/greenknight/ward44-model/attribution/captures/district-boundaries-v1/build_d1.py,cc5c7f630d764761b187ef79bb2eeaa7fef0258e434a66b43c332c8bd994ef86,1
 D1-VERIFY,ANALYSIS,ATTR-D1-DISTRICTS,,independent reconciliation verifier; 25/25 PASS,verify_d1.py,1,2026-11-27,/home/greenknight/ward44-model/attribution/captures/district-boundaries-v1/verify_d1.py,78f2461c8ab027df614a9984d42cdafe67dc996686faa1350877e1815f6eadfa,1
 D1-CLOSE,CAPTURE,ATTR-D1-DISTRICTS,,"seat close (provenance, censuses, cross-check, acceptance, metering, marker DONE-D1)",,1,2026-11-27,/home/greenknight/ward44-model/attribution/captures/district-boundaries-v1/close-D1-districts.md,467ef1fa437afafb21a834db8229e19578e8d0fc677135b1ec6452b6d440b388,1
+VP1-PROBE,CAPTURE,ATTR-VP1-VALUE-PANEL,datacatalog.cookcountyil.gov,"source probe; certified/market/sales rungs resolved before bulk; byte-stable",,1,2026-11-28,/home/greenknight/ward44-model/attribution/captures/value-panel-v1/vp1-source-probe.md,9945550c94b00bb50c7feb804fb809a7c662ec64a0b9864f59e5c5a9d3ca779d,1
+VP1-ASSESSED,CAPTURE,ATTR-VP1-VALUE-PANEL,datacatalog.cookcountyil.gov,"$where=substring(pin,1,10) IN ({chunk_pins})&$select=pin,year,township_code,township_name,class,certified_bldg,certified_land,certified_tot,certified_hie,row_id&$limit=50000&$offset={offset}","pin10;year;pin14;township_code;township_name;class;certified_bldg;certified_land;certified_tot;certified_hie;row_id",15,2026-11-28,/home/greenknight/ward44-model/attribution/captures/value-panel-v1/vp1-assessed-panel.csv,2f22e869a6cca20beca63c90897b4b0e54cd2d7ad199315fd56ae6d6cc89c687,457565
+VP1-MARKET,CAPTURE,ATTR-VP1-VALUE-PANEL,datacatalog.cookcountyil.gov,"$where=substring(replace(keypin,'-',''),1,10) IN ({chunk_pins}) axis refresh; disk authoritative","pin10;year;keypin;township;address;class_es;finalmarketvalue;row_ordinal",11,2026-11-28,/home/greenknight/ward44-model/attribution/captures/value-panel-v1/vp1-market-panel.csv,18f69b61254caab97e9217abec95fae8286318d60bc75cc6f04eb9a03fe38b69,1553
+VP1-SALES,CAPTURE,ATTR-VP1-VALUE-PANEL,crs.cookcountyclerkil.gov,"reuse wave-1 CRS recorded-deeds surface; row-ordinal identity","row_ordinal;pin10;pin14;doc_number;recorded_date;execution_date;sale_price;doc_type_normalized;doc_type_result",1,2026-11-28,/home/greenknight/ward44-model/attribution/captures/value-panel-v1/vp1-sales-panel.csv,5c48008ce42daf547b4bb07dc593b6c525c957aa9efcb03f99c2494575446bac,841
+VP1-CROSSCHECK,CAPTURE,ATTR-VP1-VALUE-PANEL,,raw+distinct grains with dedup declaration,"grain;key_definition;side;metric;denominator;count;declaration",1,2026-11-28,/home/greenknight/ward44-model/attribution/captures/value-panel-v1/vp1-crosscheck.csv,d33e4ab9d0649e72eeb01c1e994c3e3508a52f871658e3862d83fb3a5a685842,32
+VP1-GAPCENSUS,CAPTURE,ATTR-VP1-VALUE-PANEL,,E13E14 no-value-row gap composition,"axis_kind;axis_value;pins;reason_code",1,2026-11-28,/home/greenknight/ward44-model/attribution/captures/value-panel-v1/vp1-gap-census.csv,a35c306f0f865eff0f2f97a6cda75153beb7a7ae967a375cea6ee1df52286c6e,31
+VP1-CHUNKLOG,CAPTURE,ATTR-VP1-VALUE-PANEL,datacatalog.cookcountyil.gov+crs.cookcountyclerkil.gov,"one row per HTTP attempt; bounded 3 retries","fetch_id;host;kind;url;attempt;http_status;bytes;sha256;status;reason_code;recorded_at",175,2026-11-28,/home/greenknight/ward44-model/attribution/captures/value-panel-v1/chunk-log.csv,875267a6255cf8aa5a5401be20c2e3d59e13804b3e9221289ba22f4960def5d3,175
+VP1-BUILD,ANALYSIS,ATTR-VP1-VALUE-PANEL,,deterministic derived-CSV builder,,1,2026-11-28,/home/greenknight/ward44-model/attribution/captures/value-panel-v1/build_vp1.py,ef11c9271adb449740b79fdad9ef279dab3a2655fd1a30360b48ca839ea84f47,1
+VP1-VERIFY,ANALYSIS,ATTR-VP1-VALUE-PANEL,,independent reconciliation verifier; INDEPENDENT-PASS 0 failures,,1,2026-11-28,/home/greenknight/ward44-model/attribution/captures/value-panel-v1/verify_vp1.py,a2159823febacf42d5d881ccb5bedd9047b46fcda698f8a8188eb4c3c9de914b,1
+VP1-CLOSE,CAPTURE,ATTR-VP1-VALUE-PANEL,,"seat close (provenance, censuses, cross-check, acceptance, metering, marker DONE-VP1)",,1,2026-11-28,/home/greenknight/ward44-model/attribution/captures/value-panel-v1/close-VP1-value-panel.md,0e2df700642457a4c7d8de85f2f5981a6f42c1882a776a810bcbb3b62c504644,1

[0m
[0m$ [0mcd /home/greenknight/ward44-model && /home/greenknight/miniconda/bin/python - <<'PY'
import csv
rows=list(csv.reader(open('attribution/analysis/wave-manifest.csv',newline='')))
vp1=[r for r in rows if r and r[0].startswith('VP1-')]
bad=[r[0] for r in vp1 if len(r)!=11]
print('VP1 manifest rows',len(vp1),'bad column counts',bad)
led=open('ledger.md').read()
print('ledger VP1 section:', '## VP1 — 2026-11-28' in led, '| DONE-VP1 line:', '- DONE-VP1.' in led.split('## VP1')[-1])
print('close marker last:', open('attribution/captures/value-panel-v1/close-VP1-value-panel.md').read().rstrip().splitlines()[-1])
PY
VP1 manifest rows 10 bad column counts []
ledger VP1 section: True | DONE-VP1 line: False
close marker last: DONE-VP1
[0m
[0m# [0mTodos
[✓] Verify charge + all frozen-input + PINS hashes FIRST
[✓] Read context: T13R PINS/R-B3, n2 axis, e6e7 manifest, e13/e14 CSVs, deeds wave1, ledger, wave-manifest, chunk-log conventions
[✓] Run source probe (only ladder hosts); write vp1-source-probe.md receipt FIRST, byte-stable
[✓] Build vp1-market-panel.csv and vp1-sales-panel.csv under conservation + determinism
[✓] Build vp1-crosscheck.csv with raw + distinct grains and dedup declaration
[✓] Determinism: re-derive CSVs to byte-identical sha; verify parent artifacts unchanged
[✓] Write close skeleton first, marker last; metering + usage.costUsd; ledger.md row; wave-manifest rows
[✓] Reply DONE-VP1 and stop
[0m
DONE-VP1
