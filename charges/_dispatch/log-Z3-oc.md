[0m
> build · tencent/hy4-flash
[0m
[0m→ [0mRead attribution/CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1.md
[0m
[0m$ [0msha256sum "/home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1.md"
602217668318be0eb37132f27c2e230bad61c620bfc53a429348a4efcd46acb8  /home/greenknight/ward44-model/attribution/CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1.md
[0m
[0m$ [0msha256sum attribution/captures/e6e7-source-manifest.csv attribution/captures/e7-persons.json attribution/captures/e7-matters-filed.csv attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md attribution/captures/z2-policy-probe/z2-probe-receipt.md 2>&1; echo "---e6 details count---"; ls attribution/captures/e6-details/*.json | wc -l
a94264ee20f7fc7603bdd846e042ae08447f67fa19ae2bc398708272faa4e2d6  attribution/captures/e6e7-source-manifest.csv
f351b75f04780f5b4114f8d859d2f4c00ce9d57973c9c8da602af1a2c5316ba4  attribution/captures/e7-persons.json
b65c7cefd6f0b06e8d03c9c926528ac0635265ba58e833084d6cecab34eecfba  attribution/captures/e7-matters-filed.csv
ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74  attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
beab63a2810ef6c715fd0f3fb8092ef50e08d85419da6709962be76fbe3d3edb  attribution/captures/z2-policy-probe/z2-probe-receipt.md
---e6 details count---
318
[0m
[0m# [0mTodos
[✓] Verify charge sha16/sha256 and frozen input shas (FIRST ACTION)
[•] Inspect frozen inputs, census map, disk surfaces, and stage skeleton conventions
[ ] Build z3-diff-census.md before detail fetches (list meta.counts both routes, net-new, FA-NULL, budget, co-sponsorship)
[ ] Fetch ELMS list pages under FETCH LAW, log chunks, build index + details
[ ] Write z3-matters-index.csv, z3-details/, z3-reconciliation.csv
[ ] Write close skeleton first, then chunk-log sha, metering/costUsd, marker last
[ ] Append ledger.md row and wave-manifest rows; verify determinism
[0m
[0m$ [0mecho "=== attribution dir ==="; ls -la attribution/; echo "=== captures dir ==="; ls -la attribution/captures/; echo "=== stage dir ==="; ls -la attribution/captures/z3-elms-timeline-v1/ 2>&1; echo "=== find ledger/manifest ==="; find attribution -maxdepth 3 -iname "*ledger*" -o -iname "*manifest*" 2>/dev/null | sort
=== attribution dir ===
total 5112
drwxrwxr-x  9 greenknight greenknight   16384 Nov 27 15:51 .
drwxrwxr-x 17 greenknight greenknight    4096 Nov 27 15:44 ..
drwxrwxr-x 32 greenknight greenknight   12288 Nov 27 09:59 analysis
drwxrwxr-x  2 greenknight greenknight    4096 Nov 24 17:57 behavior
drwxrwxr-x 14 greenknight greenknight   20480 Nov 27 15:38 captures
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
-rw-rw-r--  1 greenknight greenknight    3415 Nov 24 16:33 close-packaging.md
-rw-rw-r--  1 greenknight greenknight    1778 Nov 24 17:45 DISPATCH-ATTR-SCOUT-v1.md
drwxrwxr-x  2 greenknight greenknight    4096 Nov 27 09:58 memos
drwxrwxr-x  2 greenknight greenknight    4096 Nov 25 19:04 notes
-rw-rw-r--  1 greenknight greenknight    4740 Nov 27 16:33 OPEN-CHARGES.md
-rw-rw-r--  1 greenknight greenknight    4953 Nov 24 18:09 RETRIEVAL-SCOUT-TODO.md
drwxrwxr-x  2 greenknight greenknight   16384 Nov 27 16:33 reviews
drwxrwxr-x  3 greenknight greenknight    4096 Nov 25 12:53 scout
-rw-rw-r--  1 greenknight greenknight    8455 Nov 24 16:16 SHELL-LINK-TACTICS.md
-rw-rw-r--  1 greenknight greenknight    2337 Nov 25 20:25 TOKEN-COST-PINS.md
-rw-rw-r--  1 greenknight greenknight 4286959 Nov 24 16:31 ward44-ownership-reference.xlsx
=== captures dir ===
total 105492
drwxrwxr-x 14 greenknight greenknight    20480 Nov 27 15:38 .
drwxrwxr-x  9 greenknight greenknight    16384 Nov 27 15:51 ..
drwxrwxr-x  2 greenknight greenknight     4096 Nov 26 15:21 assessor-parcel-addresses-v1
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
drwxrwxr-x  2 greenknight greenknight     4096 Nov 25 10:44 tif-pdfs
-rw-rw-r--  1 greenknight greenknight     8190 Nov 25 10:44 tif-pdfs-close.md
-rw-rw-r--  1 greenknight greenknight       50 Nov 25 10:44 tif-pdfs-pins.csv
-rw-rw-r--  1 greenknight greenknight      661 Nov 25 10:44 tifpdfs-source-manifest.csv
drwxrwxr-x  2 greenknight greenknight     4096 Nov 25 10:44 tif-pdfs-text
drwxrwxr-x  3 greenknight greenknight     4096 Nov 27 15:44 z2-policy-probe
=== stage dir ===
ls: cannot access 'attribution/captures/z3-elms-timeline-v1/': No such file or directory
=== find ledger/manifest ===
attribution/analysis/clark3839/source-manifest-clark3839.csv
attribution/analysis/enforcement-outcomes/e17-outcome-ledger.csv
attribution/analysis/wave-manifest.csv
attribution/captures/crs-source-manifest.csv
attribution/captures/e11-source-manifest.csv
attribution/captures/e13e14-source-manifest.csv
attribution/captures/e15-source-manifest.csv
attribution/captures/e1-source-manifest.csv
attribution/captures/e2-source-manifest.csv
attribution/captures/e3-source-manifest.csv
attribution/captures/e5-source-manifest.csv
attribution/captures/e6e7-source-manifest.csv
attribution/captures/geocache-source-manifest.csv
attribution/captures/isbe-county-permits-v2/source-manifest-T13A.csv
attribution/captures/isbe-d2-receipts-v2/manifest.csv
attribution/captures/isbe-source-manifest.csv
attribution/captures/lob-clients-source-manifest.csv
attribution/captures/.manifest-check.json
attribution/captures/tifpdfs-source-manifest.csv
attribution/captures/z2-policy-probe/samples-manifest.csv
attribution/scout/manifest-candidates-A.md
attribution/scout/manifest-candidates-B.md
attribution/scout/manifest-candidates-C.md
attribution/scout/MANIFEST-CANDIDATES.md
attribution/scout/manifest-candidates-VIOL.md
[0m
[0m$ [0mecho "=== z2 probe dir ==="; ls -la attribution/captures/z2-policy-probe/; echo "=== ledger.md locations ==="; find /home/greenknight/ward44-model -name "ledger.md" 2>/dev/null; echo "=== wave-manifest head ==="; wc -l attribution/analysis/wave-manifest.csv
=== z2 probe dir ===
total 108
drwxrwxr-x  3 greenknight greenknight  4096 Nov 27 15:44 .
drwxrwxr-x 14 greenknight greenknight 20480 Nov 27 15:38 ..
-rw-rw-r--  1 greenknight greenknight  8595 Nov 27 15:41 chunk-log.csv
drwxrwxr-x  2 greenknight greenknight  4096 Nov 27 15:41 samples
-rw-rw-r--  1 greenknight greenknight  3007 Nov 27 15:44 samples-manifest.csv
-rw-rw-r--  1 greenknight greenknight 34279 Nov 27 15:45 z2-probe-receipt.md
=== ledger.md locations ===
/home/greenknight/ward44-model/ledger.md
=== wave-manifest head ===
134 attribution/analysis/wave-manifest.csv
[0m
[0m→ [0mRead attribution/captures/e6e7-source-manifest.csv
[0m→ [0mRead attribution/captures/z2-policy-probe/chunk-log.csv
[0m
[0m$ [0mecho "=== metering surfaces ==="; find /home/greenknight/ward44-model -iname "*meter*" -o -iname "*usage*" -o -iname "*cost*" 2>/dev/null | sort; echo "=== ledger tail ==="; tail -n 30 /home/greenknight/ward44-model/ledger.md; echo "=== wave-manifest head/tail ==="; head -n 5 /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv; echo "...TAIL..."; tail -n 15 /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv
=== metering surfaces ===
/home/greenknight/ward44-model/attribution/analysis/t13-demolition/t13-cost-distribution.csv
/home/greenknight/ward44-model/attribution/TOKEN-COST-PINS.md
/home/greenknight/ward44-model/dossier-2e/dossier-work/b-crossmatch/work/crs/Rolando_Acosta.html
=== ledger tail ===
## Attribution wave — N2 corridor axis + re-cut leg (2026-11-27)
- Seat N2 — CHARGE-ATTR-N2-CORRIDOR-JOIN-v1; charge sha256 6a1faa206288b278606eaf0d793fc04304cf4af519945c23aaafb2641369df8a (sha16 pin 6a1faa206288b278 verified FIRST ACTION). All 7 frozen inputs sha-verified before computation and re-measured after: 0 drift; chunk-log 69857ced…99a49 equal at gate and close; parent artifacts byte-unchanged. ZERO network fetches — cmd-lane session audit: 0 web_fetch/web_search/curl/HTTP tool events, tool set shell_command/read_file/read_directory/grep/write_file/edit_file only.
- Lane/billing: cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session 3cb4504c-1d70-4a1c-ad2b-450682a67b7d persisted; `usage.costUsd` 42 records, sum $0.025947308 measured at close-authoring time. Metering cap 70: `T1 turns=42/70 proj=46`; write-first skeleton, batched checks, index-first reads.
- DELIVERABLE: `attribution/analysis/n2-corridor/` — n2-corridor-axis.csv (5,133 pin-grain rows; sha bd462753…88a79), n2-deeds-by-corridor.csv (841; sha 662b2d16…5026), n2-wrecking-by-corridor.csv (509; sha 56ec6ad4…ca09), n2-onsets-by-corridor.csv (600; sha f900fb9d…54e982), n2-lag-by-corridor.csv (97; sha 9ef9e92e…e94), n2-flips-by-corridor.csv (192; sha 1852bbf7…e068ea), n2-summary.md (150 lines; sha 7e16fdc6…7cc3f), build/verify scripts and close. Ten N2-* rows appended to wave-manifest.csv.
- FINDINGS (facts only): strip rule reproduces charge measured counts — 13,344/18,187 post-suffix rows, 1,051 multi-row pins, 5,133 pins. Pin census CORRIDOR-COMMERCIAL 745 / RESIDENTIAL-STREET 2,170 / OTHER 2,196 / UNCLASSIFIABLE-ADDRESS 22; row-grain cross-check 2,022+7,358+8,741+66=18,187. Commercial-precedence wins on multi-row pins 106 (4 over a residential segment, 5 over OTHER), winning-street census BELMONT 161 / HALSTED 146 / CLARK 248 / SOUTHPORT 190. Deeds 841/841 conserved as (pin10,doc_number) multiset, 0 blank dates; wrecking 509/509 bridge identities on 509-BRIDGE-BASIS with T13M bands 130 (2006–08) and 148 (2012–15) re-read, 3-token 512-vs-509 delta minuted; onsets 403 first-snapshot + 197 observed = 600 (30 roll-up rows checksum only, never re-cut); lag 97/97 with LE0 51 / GT7 3 / NO-INTERSECTION 43; flips 192/192 against both frozen tables. Every corridor-empty cell declared EMPTY; [SS] caveat pinned in every output header; R-B3 facts only.
- ACCEPTANCE: independent verifier `INDEPENDENT-PASS CLEAN — 0 mismatches` on cell-by-cell axis rebuild and bidirectional re-cut key conservation; two builder passes byte-identical (0 sha drift); zero fetch/search events; chunk-log sha invariant. Close: attribution/analysis/n2-corridor/close-N2-corridor.md — DONE-N2.

## Attribution wave — N1 Lakeview narrative skeleton leg (2026-11-27)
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
=== wave-manifest head/tail ===
slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count
E16-REDUCT,ANALYSIS,ATTR-ANA-E16,,,practitioner_key;certified_reduction_dollars;distinct_pins;appeal_events;dollar_share;HHI,1,2026-11-25,attribution/analysis/reduction-market/e16-concentration.csv,5d61832033b5f729faba7eff6b1d224744b33558b6f60f1ca97b28b468ba808c,529
E17-ENFORCE,ANALYSIS,ATTR-ANA-E17,,,case_disposition;events;events_n;imposed_fine_n;imposed_fine_median;imposed_fine_sum;admin_costs_n;admin_costs_median;admin_costs_sum,1,2026-11-25,attribution/analysis/enforcement-outcomes/e17-outcome-ledger.csv,6fa4018f8786f7fe5ea9bca1e4adcc5549cd1a282f7bf4e00d67d8c4353c714f,8
E18-FINEGAP,ANALYSIS,ATTR-ANA-E18,,,metric;bin_type;bin;n;dollar_sum;bin_low;bin_high;median_usd,1,2026-11-25,attribution/analysis/fine-gap/e18-fine-distribution.csv,3c06d09710c7d5bb420e81e55a6fb81d56795c964caaf71601c2fbbb62467c49,85
E19-CONDTRANS,ANALYSIS,ATTR-ANA-E19,,,axis;value;pins;snapshots;years;n,1,2026-11-25,attribution/analysis/condition-transitions/e19-panel-census.csv,1b766aa896342ae11d30971f1107d7c42d2a014866adf80c0cbb18c7025d85ac,2965
...TAIL...
N2-CLOSE,ANALYSIS,ATTR-N2-CORRIDOR,,seat close with completion marker DONE-N2,markdown,1,2026-11-27,attribution/analysis/n2-corridor/close-N2-corridor.md,f4a8e95973c171f79f2bc24c739257adeb95c0418c634cc9a799254c3cd0be7e,74
N1-SKELETON,ANALYSIS,ATTR-N1-NARRATIVE-SKELETON,,Lakeview four-phase narrative spine with claim-trace OPEN list and binding caveats,markdown,1,2026-11-27,attribution/memos/MEMO-N1-lakeview-narrative-skeleton.md,03938966abee68c5dd6aa68936310ee69f2bfddebe15894bf1e4bf74400ceaca,87
N3-SAMPLE,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,street;address;pin10;pin14;selection_index,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/n3-sample-parcels.csv,227ffc18b781bb0ae2d06ddcaaae034c8250516192517d088ea16696ab46db78,128
N3-CHUNKLOG,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,fetch_id;pin10;pin14;kind;planned_at;status;url;http_status;bytes;doc_count;sha256;reason_code;evidence,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/chunk-log.csv,60ef4b96e7ace72ced3b190344342de48e11ec7134af629ded54ba8c8dcedcf2,1060
N3-OUTCOMES,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,pin10;pin14;street;outcome;result_total;page_rows;in_scope_rows;deed_class_rows;near_rows;excluded_rows;dedup_rows;capped;detail_failures;result_page_sha256;reason_code;evidence,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/fetch-outcomes.csv,d76063842980e1c9f4e472008e001fcec8d5740fa687a3dbcaac2a9ede2e4be3,128
N3-DEEDS,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,pin10;pin14;ward_precinct;basis;doc_number;internal_doc_id;doc_id;doc_type_result;doc_type_normalized;doc_class;document_type_detail;recorded_date;execution_date;consideration;grantors;grantees;legal_reference;latest_deed_flag;text_layer;result_total_docs;page_rows;result_page_sha256;detail_page_sha256;text_dump_sha256;wrecking_permits;sell_through_ordering;ss_caveat,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/deeds-parcels-corridor-baseline.csv,95af1e532cabcb5754b1517ea18d5e1813853cc9b657d0ec7ee174db02d821bb,324
N3-CATALOG,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,doc_number;doc_class;document_type;recorded_date;grantors;grantees;detail_sha256;text_sha256;text_layer,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/documents-catalog.csv,9acc45d674144330c9a26b8d5fcbb5cb0fb69ad9d887fac26077cc4f08f99468,323
N3-BUILD-SAMPLE,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,python source,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/build_n3_sample.py,e6ee7e62e492fad83db2a64588b0b71d6354927e19ec659cdf3f69f5085eb051,101
N3-FETCH,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,python source,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/fetch_n3_deeds.py,42c97076846bc404f7c9cbcb207a166bca2f5a9cf937c78e01166308d274aa06,349
N3-BUILD-OUTPUTS,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,python source,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/build_n3_outputs.py,c18dd817628d9bbbd43a4f4c0ab8b0125a3f0d158180f7e3737e0f40b9698fa7,198
N3-CLOSE,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,markdown,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/close-N3-baseline.md,2922edab7a18741662b13916eb71b8e5a9322ae73d9ae3b8786f92f851be307c,135
Z2P-RECEIPT,PROBE,ATTR-Z2-PROBE-POLICY-TIMELINE,,probe receipt (verdict FEASIBLE-WINDOWED; Q1-Q5 + route + budget),markdown,1,2026-11-27,attribution/captures/z2-policy-probe/z2-probe-receipt.md,045d3753de6ba77cf1db07e7fad89dabd84c3601aa9649c9c3b44663bb34267a,1
Z2P-CHUNKLOG,PROBE,ATTR-Z2-PROBE-POLICY-TIMELINE,,fetch log (34 rows; 6 hosts; 1 ABORTED),url;purpose;status;bytes;sha256_of_saved_sample,1,2026-11-27,attribution/captures/z2-policy-probe/chunk-log.csv,99eba4e0f5b35e6b3ae23942428b4294eb5d656993f8f7572f70f6eb973540d3,34
Z2P-SAMPLES,PROBE,ATTR-Z2-PROBE-POLICY-TIMELINE,,saved probe samples (33 files, all ≤5MB),sample_file;bytes;sha256,1,2026-11-27,attribution/captures/z2-policy-probe/samples-manifest.csv,b3605658ab8774f8f9ecc33b4acea9105b9d6d9e97e92d56349d1b76cec1bc24,33
Z2P-CLOSE,PROBE,ATTR-Z2-PROBE-POLICY-TIMELINE,,close block inside receipt (metering + budget),markdown,1,2026-11-27,attribution/captures/z2-policy-probe/z2-probe-receipt.md,045d3753de6ba77cf1db07e7fad89dabd84c3601aa9649c9c3b44663bb34267a,1
[0m
[0m→ [0mRead attribution/TOKEN-COST-PINS.md
[0m
[0m$ [0mecho "=== cost/usage env vars ==="; env 2>/dev/null | grep -iE 'cost|usage|token|session|lane|billing|model|trace' | sort; echo "=== .claude/.config metering ==="; find /home/greenknight -maxdepth 4 \( -iname '*usage*' -o -iname '*cost*' -o -iname '*meter*' -o -iname 'session*.json' \) 2>/dev/null | sort | head -50
=== cost/usage env vars ===
BROWSER_SESSION_TIMEOUT=300
DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus
DESKTOP_SESSION=cinnamon
GDMSESSION=cinnamon
GNOME_DESKTOP_SESSION_ID=this-is-deprecated
HERMES_CRON_SESSION=
HERMES_SESSION_CHAT_ID=1544910108654571590
HERMES_SESSION_CHAT_NAME=archie312
HERMES_SESSION_CHAT_TYPE=dm
HERMES_SESSION_ID=
HERMES_SESSION_KEY=agent:main:discord:dm:1544910108654571590
HERMES_SESSION_MESSAGE_ID=1576003961087983667
HERMES_SESSION_PARENT_CHAT_ID=
HERMES_SESSION_PLATFORM=discord
HERMES_SESSION_PROFILE=
HERMES_SESSION_SCOPE_ID=
HERMES_SESSION_SOURCE=
HERMES_SESSION_THREAD_ID=
HERMES_SESSION_USER_ID=127251882346414080
HERMES_SESSION_USER_ID_ALT=
HERMES_SESSION_USER_NAME=DallyBob
HERMES_TUI_SESSION_TTL_S=86400
HERMES_UI_SESSION_ID=
OLDPWD=/home/greenknight/ward44-model
PWD=/home/greenknight/ward44-model
SESSION_MANAGER=local/Locus:@/tmp/.ICE-unix/3565,unix/Locus:/tmp/.ICE-unix/3565
XDG_SESSION_CLASS=user
XDG_SESSION_DESKTOP=cinnamon
XDG_SESSION_PATH=/org/freedesktop/DisplayManager/Session0
XDG_SESSION_TYPE=x11
=== .claude/.config metering ===
/home/greenknight/.config/Claude/plan-usage-history.json
/home/greenknight/.config/Claude/sentry/session.json
/home/greenknight/Desktop/roof/charges/CHARGE-BENCH-COST-VALUE-V1-DRAFT-2026-11-02.md
/home/greenknight/Desktop/roof/charges/CHARGE-cost-instruments.md
/home/greenknight/Desktop/roof/charges/CHARGE-DEF11-USAGE-BRIDGE.md
/home/greenknight/Desktop/roof/instruments/gate_cost_instruments.py
/home/greenknight/Desktop/roof/ops/COST.md
/home/greenknight/Downloads/token_plan_usage_data_20260901_20260930_6894516113.xlsx
/home/greenknight/Downloads/token_plan_usage_data_20261001_20261031_6894516113.xlsx
/home/greenknight/Downloads/usage-day-summary-e8ba3447-2026-10-26 (1).csv
/home/greenknight/Downloads/usage-day-summary-e8ba3447-2026-10-26.csv
/home/greenknight/.hermes/cache/scratch/usage_ledger_per_request.jsonl
/home/greenknight/.hermes/cron/usage_audit.jsonl
/home/greenknight/.hermes/hermes-agent/agent/account_usage_cache.py
/home/greenknight/.hermes/hermes-agent/agent/account_usage.py
/home/greenknight/.hermes/hermes-agent/agent/billing_usage.py
/home/greenknight/.hermes/hermes-agent/agent/image_token_cost.py
/home/greenknight/.hermes/hermes-agent/agent/turn_usage.py
/home/greenknight/.hermes/hermes-agent/agent/usage_anchor.py
/home/greenknight/.hermes/hermes-agent/agent/usage_pricing.py
/home/greenknight/.hermes/hermes-agent/hermes_cli/model_cost_guard.py
/home/greenknight/.hermes/hermes-agent/hermes_state_usage.py
/home/greenknight/.hermes/hermes-agent/plugin-catalog/ai-usage-tracker.yaml
/home/greenknight/.hermes/hermes-agent/plugin-catalog/hermes-subscription-meter.yaml
/home/greenknight/.hermes/hermes-agent/plugin-catalog/iteration-budget-meter.yaml
/home/greenknight/.hermes/hermes-agent/plugin-catalog/model-usage-status.yaml
/home/greenknight/.hermes/hermes-agent/plugin-catalog/provider-usage.yaml
/home/greenknight/.hermes/hermes-agent/plugin-catalog/token-cost-meter.yaml
/home/greenknight/.hermes/hermes-agent/plugin-catalog/turn-usage.yaml
/home/greenknight/.hermes/hermes-agent/plugin-catalog/usage-flame.yaml
/home/greenknight/.hermes/hermes-agent/plugin-catalog/usage-ledger.yaml
/home/greenknight/.hermes/hermes-agent/plugin-catalog/usage-stats.yaml
/home/greenknight/.hermes/hermes-agent/__pycache__/hermes_state_usage.cpython-314.pyc
/home/greenknight/.hermes/hermes-agent/tests-js/desktop-mac-usage-descriptions.test.ts
/home/greenknight/.hermes/hermes-agent/tools/skill_usage.py
/home/greenknight/.hermes-retired-2026-10-21/cron/usage_audit.jsonl
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/agent/account_usage_cache.py
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/agent/account_usage.py
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/agent/billing_usage.py
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/agent/image_token_cost.py
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/agent/turn_usage.py
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/agent/usage_anchor.py
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/agent/usage_pricing.py
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/hermes_cli/model_cost_guard.py
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/hermes_state_usage.py
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/plugin-catalog/ai-usage-tracker.yaml
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/plugin-catalog/hermes-subscription-meter.yaml
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/plugin-catalog/iteration-budget-meter.yaml
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/plugin-catalog/model-usage-status.yaml
/home/greenknight/.hermes-retired-2026-10-21/hermes-agent/plugin-catalog/provider-usage.yaml
[0m
[0m$ [0mecho "=== usage_ledger_per_request.jsonl (tail) ==="; tail -n 5 /home/greenknight/.hermes/cache/scratch/usage_ledger_per_request.jsonl 2>/dev/null; echo "=== line count ==="; wc -l /home/greenknight/.hermes/cache/scratch/usage_ledger_per_request.jsonl /home/greenknight/.hermes/cron/usage_audit.jsonl 2>/dev/null; echo "=== usage_audit tail ==="; tail -n 5 /home/greenknight/.hermes/cron/usage_audit.jsonl 2>/dev/null
=== usage_ledger_per_request.jsonl (tail) ===
{"ts": "2026-11-27T22:34:36+00:00", "type": "request_usage", "session_id": "20261127_073434_7b24401f", "model": "~z-ai/glm-flash-latest", "provider": "nous", "base_url": "https://inference-api.nousresearch.com/v1", "response_id": "gen-1795818870-6DSSuMkqfbMoSqEfEbOn", "api_call_number": 4, "prompt_tokens": 426402, "input_tokens": 930, "output_tokens": 801, "cache_read_tokens": 425472, "cache_write_tokens": 0, "reasoning_tokens": 84, "total_tokens": 427203, "estimated_cost_usd": 0.0128625495, "cost_status": "estimated", "cost_source": "provider_models_api", "pricing_version": "openai-compatible-models-api", "api_duration_s": 8.239}
{"ts": "2026-11-27T22:34:45+00:00", "type": "request_usage", "session_id": "20261127_073434_7b24401f", "model": "~z-ai/glm-flash-latest", "provider": "nous", "base_url": "https://inference-api.nousresearch.com/v1", "response_id": "gen-1795818880-DEJvijsXsgHnQQnAe9Iy", "api_call_number": 5, "prompt_tokens": 427302, "input_tokens": 294, "output_tokens": 492, "cache_read_tokens": 427008, "cache_write_tokens": 0, "reasoning_tokens": 84, "total_tokens": 427794, "estimated_cost_usd": 0.0128608044, "cost_status": "estimated", "cost_source": "provider_models_api", "pricing_version": "openai-compatible-models-api", "api_duration_s": 6.733}
{"ts": "2026-11-27T22:37:09+00:00", "type": "request_usage", "session_id": "20261127_073434_7b24401f", "model": "~z-ai/glm-flash-latest", "provider": "nous", "base_url": "https://inference-api.nousresearch.com/v1", "response_id": "gen-1795819027-yXJzMkmkqwSNtRqfT6gl", "api_call_number": 29, "prompt_tokens": 395815, "input_tokens": 39, "output_tokens": 27, "cache_read_tokens": 395776, "cache_write_tokens": 0, "reasoning_tokens": 1, "total_tokens": 395842, "estimated_cost_usd": 0.0118768689, "cost_status": "estimated", "cost_source": "provider_models_api", "pricing_version": "openai-compatible-models-api", "api_duration_s": 2.724}
{"ts": "2026-11-27T22:37:15+00:00", "type": "request_usage", "session_id": "20261127_073434_7b24401f", "model": "~z-ai/glm-flash-latest", "provider": "nous", "base_url": "https://inference-api.nousresearch.com/v1", "response_id": "gen-1795819033-Mbtbk6m1b4Ozjrb2kwab", "api_call_number": 30, "prompt_tokens": 395931, "input_tokens": 155, "output_tokens": 141, "cache_read_tokens": 395776, "cache_write_tokens": 0, "reasoning_tokens": 32, "total_tokens": 396072, "estimated_cost_usd": 0.0118902895, "cost_status": "estimated", "cost_source": "provider_models_api", "pricing_version": "openai-compatible-models-api", "api_duration_s": 2.976}
{"ts": "2026-11-27T22:37:19+00:00", "type": "request_usage", "session_id": "20261127_073434_7b24401f", "model": "~z-ai/glm-flash-latest", "provider": "nous", "base_url": "https://inference-api.nousresearch.com/v1", "response_id": "gen-1795819037-GJUm3J6VZWy1LEyb01kF", "api_call_number": 31, "prompt_tokens": 396135, "input_tokens": 103, "output_tokens": 100, "cache_read_tokens": 396032, "cache_write_tokens": 0, "reasoning_tokens": 1, "total_tokens": 396235, "estimated_cost_usd": 0.0118927768, "cost_status": "estimated", "cost_source": "provider_models_api", "pricing_version": "openai-compatible-models-api", "api_duration_s": 2.466}
=== line count ===
   4101 /home/greenknight/.hermes/cache/scratch/usage_ledger_per_request.jsonl
      1 /home/greenknight/.hermes/cron/usage_audit.jsonl
   4102 total
=== usage_audit tail ===
{"ts": "2026-11-26T23:25:33.770Z", "job_id": "5f1e071c58db", "fire_id": "4a2f1c7964c54b21b1524dce6e8b2e2e", "prompt_tokens": 60283, "completion_tokens": 368, "total_tokens": 60651, "response_silent": false, "deliver_target": "origin", "model": "~z-ai/glm-flash-latest", "duration_ms": 18724, "error": null}
[0m
[0m$ [0mecho "=== hy4/openrouter in usage ledger ==="; grep -iE 'hy4|openrouter|tencent' /home/greenknight/.hermes/cache/scratch/usage_ledger_per_request.jsonl 2>/dev/null | tail -n 5; echo "=== distinct session/provider/model in ledger ==="; python3 -c "
import json,collections
p='/home/greenknight/.hermes/cache/scratch/usage_ledger_per_request.jsonl'
s=collections.Counter(); m=collections.Counter()
for l in open(p):
  try: d=json.loads(l)
  except: continue
  s[d.get('session_id')]+=1; m[(d.get('provider'),d.get('model'))]+=1
print('sessions',s.most_common(10))
print('models',m.most_common(10))
"; echo "=== opencode session/usage files ==="; find /home/greenknight -maxdepth 5 \( -iname '*opencode*usage*' -o -path '*opencode*' -iname '*.jsonl' \) 2>/dev/null | head -20
=== hy4/openrouter in usage ledger ===
{"ts": "2026-11-23T04:28:10+00:00", "type": "request_usage", "session_id": "20261122_131338_f27375", "model": "~z-ai/glm-flash-latest", "provider": "nous", "base_url": "https://inference-api.nousresearch.com/v1", "response_id": "gen-1795408078-npUQ2xQaLnqEhy4B4lnf", "api_call_number": 130, "prompt_tokens": 138616, "input_tokens": 138616, "output_tokens": 1168, "cache_read_tokens": 0, "cache_write_tokens": 0, "reasoning_tokens": 971, "total_tokens": 139784, "estimated_cost_usd": 0.0056223496, "cost_status": "estimated", "cost_source": "provider_models_api", "pricing_version": "openai-compatible-models-api", "api_duration_s": 12.601}
{"ts": "2026-11-24T23:35:19+00:00", "type": "request_usage", "session_id": "20261124_134331_712fdeee", "model": "~z-ai/glm-flash-latest", "provider": "nous", "base_url": "https://inference-api.nousresearch.com/v1", "response_id": "gen-1795563314-OuYDI5bZWsru9FbEGhy4", "api_call_number": 7, "prompt_tokens": 322968, "input_tokens": 11928, "output_tokens": 542, "cache_read_tokens": 311040, "cache_write_tokens": 0, "reasoning_tokens": 184, "total_tokens": 323510, "estimated_cost_usd": 0.0098000098, "cost_status": "estimated", "cost_source": "provider_models_api", "pricing_version": "openai-compatible-models-api", "api_duration_s": 7.711}
=== distinct session/provider/model in ledger ===
sessions [('20261125_073554_fc25c442', 892), ('20261127_073434_7b24401f', 554), ('20261124_072430_f9e73809', 490), ('20261124_134331_712fdeee', 380), ('20261123_074246_3b6729ae', 348), ('20261126_114531_706d1bcb', 331), ('20261125_164028_3112ee62', 303), ('20261123_161658_05d179d5', 289), ('20261124_192822_d6f13977', 223), ('20261122_131338_f27375', 159)]
models [(('nous', '~z-ai/glm-flash-latest'), 4101)]
=== opencode session/usage files ===
/home/greenknight/.local/state/opencode/prompt-history.jsonl
[0m
[0m$ [0mecho "=== opencode state tree ==="; find /home/greenknight/.local/state/opencode -maxdepth 2 -type f 2>/dev/null | sort; echo "=== grep cost/usage in opencode state ==="; grep -riE '"cost"|costUsd|usage' /home/greenknight/.local/state/opencode 2>/dev/null | head -20; echo "=== prompt-history tail ==="; tail -n 2 /home/greenknight/.local/state/opencode/prompt-history.jsonl 2>/dev/null
=== opencode state tree ===
/home/greenknight/.local/state/opencode/kv.json
/home/greenknight/.local/state/opencode/model.json
/home/greenknight/.local/state/opencode/prompt-history.jsonl
=== grep cost/usage in opencode state ===
=== prompt-history tail ===
{"input":"can you please make a project state note of our progress?","parts":[],"mode":"normal"}
{"input":"please commit; afterwards, feel free to closeout the todo list","parts":[],"mode":"normal"}
[0m
[0m$ [0mmkdir -p /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/z3-details && ls -ld /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/z3-details
drwxrwxr-x 3 greenknight greenknight 4096 Nov 27 16:38 /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1
drwxrwxr-x 2 greenknight greenknight 4096 Nov 27 16:38 /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/z3-details
[0m
I've verified the charge sha256 (`602217668318be0e…`) and all frozen inputs. Now I'll write the stage skeleton (write-first) with the host ledger, then begin the single-host capture.
[0m← [0mWrite attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md
Wrote file successfully.
[0m
Skeleton written. Now the first single-host fetch — Lawson sponsor-membership page 1 with the pinned `$select`, saved byte-for-byte andlogged.
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 && mkdir -p samples && python3 - <<'PY'
import urllib.request, urllib.parse, hashlib, json, sys, time
HOST="https://api.chicityclerkelms.chicago.gov"
SEL="recordNumber,fileYear,status,subStatus,filingSponsor,filingSponsorId,introductionDate,finalActionDate,shortTitle,title,matterCategory,controllingBody,type,legacyRecordNumber,filingOffice"
def build(filter_str, top=500, skip=0):
    q = urllib.parse.urlencode({"top":top,"skip":skip,"$select":SEL,"filter":filter_str})
    return HOST+"/matter?"+q
flt="sponsors/any(s: s/sponsorName eq 'Lawson, Bennett R.') and introductionDate ge 2023-05-23T00:00:00Z and introductionDate le 2026-12-31T23:59:59Z"
url=build(flt)
print("URL:",url)
req=urllib.request.Request(url, headers={"Accept":"application/json","User-Agent":"z3-capture/1.0"})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        data=r.read(); code=r.status
    print("STATUS",code,"BYTES",len(data),"SHA",hashlib.sha256(data).hexdigest())
    open("samples/lawson_sponsor_p1.json","wb").write(data)
    d=json.loads(data)
    print("META",d.get("meta"))
    print("ROWS",len(d.get("value",d.get("data",[]))))
except Exception as e:
    print("FETCH_ERROR",type(e).__name__,str(e))
    sys.exit(2)
PY
URL: https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=0&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Lawson%2C+Bennett+R.%27%29+and+introductionDate+ge+2023-05-23T00%3A00%3A00Z+and+introductionDate+le+2026-12-31T23%3A59%3A59Z
STATUS 200 BYTES 414818 SHA b3959042983d83bf3e3aea7d7627c06308930671572584f1c9ef66fa93506ce2
META {'skip': 0, 'top': 500, 'count': 367, 'pages': 1}
ROWS 367
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 && python3 - <<'PY'
import json
p=json.load(open("samples/lawson_sponsor_p1.json"))
print("KEYS",len(p["value"][0]),sorted(p["value"][0].keys()))
print("ROW0",json.dumps(p["value"][0],ensure_ascii=False)[:1200])
PY
echo "=== pinned personIds in e7-persons ==="
python3 - <<'PY'
import json
p=json.load(open("attribution/captures/e7-persons.json"))
rows=p["data"] if isinstance(p,dict) and "data" in p else p
for r in rows:
    if r.get("personId") in ("F4014176-F888-EC11-8D20-001DD804FD38","1628D550-6CF3-ED11-A7C6-001DD804FC2B"):
        print(json.dumps(r,ensure_ascii=False))
PY
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
KeyError: 'value'
=== pinned personIds in e7-persons ===
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'attribution/captures/e7-persons.json'
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import json
p=json.load(open("attribution/captures/z3-elms-timeline-v1/samples/lawson_sponsor_p1.json"))
print("TOP KEYS",list(p.keys()))
rows=p.get("data",p.get("value"))
print("NROWS",len(rows))
print("ROW0_KEYS",len(rows[0]),sorted(rows[0].keys()))
print("ROW0",json.dumps(rows[0],ensure_ascii=False)[:1400])
PY
TOP KEYS ['data', 'meta']
NROWS 367
ROW0_KEYS 35 ['actions', 'agreedCalendar', 'attachments', 'committeReferral', 'controllingBody', 'controllingBodyId', 'economicDisclosure', 'fileYear', 'filingOffice', 'filingSponsor', 'filingSponsorId', 'finalActionDate', 'introductionDate', 'introductionType', 'keyLegislation', 'lastPublicationDate', 'legacyRecordNumber', 'legacyStatus', 'matterCategory', 'matterId', 'nicknameAlias', 'originalRecordNumber', 'recordCreateDate', 'recordNumber', 'relations', 'routine', 'shortTitle', 'sponsors', 'status', 'statusDescription', 'subStatus', 'supersededBy', 'timeline', 'title', 'type']
ROW0 {"matterId": "AF9CDCEF-5EE7-F111-84E9-001DD803894A", "fileYear": 2026, "recordNumber": "O2026-0030367", "legacyRecordNumber": "", "status": "2-Submitted to Clerk", "legacyStatus": null, "subStatus": "Accepted", "statusDescription": "2-Submitted to Clerk", "filingOffice": "44", "filingSponsor": "Lawson, Bennett R.", "filingSponsorId": "1628D550-6CF3-ED11-A7C6-001DD804FC2B", "introductionDate": "2026-12-08T16:00:00+00:00", "finalActionDate": null, "shortTitle": null, "committeReferral": "Committee on Zoning, Landmarks and Building Standards", "routine": "NO", "introductionType": "Council Introduction", "controllingBody": "City Council", "controllingBodyId": null, "keyLegislation": "YES", "economicDisclosure": "NO", "title": "Amendment of Municipal Code Section 17-12-1105-B allowing approval for event-activated and static roof signs on certain Team Buildings contained within Wrigley Field Adjacent Special Sign District", "nicknameAlias": "", "recordCreateDate": "2026-11-23T16:57:24+00:00", "matterCategory": "MUNICIPAL CODE AMENDMENTS", "type": "Ordinance", "originalRecordNumber": null, "supersededBy": null, "actions": null, "sponsors": null, "attachments": null, "relations": null, "agreedCalendar": "NO", "timeline": null, "lastPublicationDate": "2026-11-24T16:00:03+00:00"}
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import json
p=json.load(open("attribution/captures/e7-persons.json"))
rows=p["data"] if isinstance(p,dict) and "data" in p else p
for r in rows:
    if r.get("personId") in ("F4014176-F888-EC11-8D20-001DD804FD38","1628D550-6CF3-ED11-A7C6-001DD804FC2B"):
        print(json.dumps({k:r.get(k) for k in ("personId","firstName","lastName","displayName","isActive","ward")},ensure_ascii=False))
PY
{"personId": "F4014176-F888-EC11-8D20-001DD804FD38", "firstName": null, "lastName": null, "displayName": "Tunney, Thomas ", "isActive": false, "ward": "44"}
{"personId": "1628D550-6CF3-ED11-A7C6-001DD804FC2B", "firstName": null, "lastName": null, "displayName": "Lawson, Bennett R.", "isActive": true, "ward": "44"}
[0m
[0m← [0mWrite attribution/captures/z3-elms-timeline-v1/fetch_z3.py
Wrote file successfully.
[0m
[0m← [0mWrite attribution/captures/z3-elms-timeline-v1/chunk-log.csv
Wrote file successfully.
[0m
[0m$ [0mpython3 fetch_z3.py
tunney_sponsor skip 0 ok True attempts 1 bytes 626553 sha 71bdcc7d4d0b2173c0a8d996caaf0f86adcf08424a4e96097a05cf4c272e48b1
   meta.count 5467 rows 500
tunney_sponsor skip 500 ok True attempts 1 bytes 621282 sha 3cdebcbbe7b40664262948d3787bb9a2eb1a3561976ed320f1c37d919715e998
   meta.count 5467 rows 500
tunney_sponsor skip 1000 ok True attempts 1 bytes 621842 sha e25805a63186f4eb666e5566d3301e4ea17c8770419d4eec9c4302d670197716
   meta.count 5467 rows 500
tunney_sponsor skip 1500 ok True attempts 1 bytes 622096 sha ad5b3efcd9c5624401b528cfe853473e8e28803c199f6665209d6f4466a842a2
   meta.count 5467 rows 500
tunney_sponsor skip 2000 ok True attempts 1 bytes 612168 sha ac4a6265a82b446ceb62742aba57044003f6ab1257e32a3042631db0c1147b73
   meta.count 5467 rows 500
tunney_sponsor skip 2500 ok True attempts 1 bytes 621654 sha dfc8f91715be928b8530a327e6febfac7270ee6ae9636e71d7dd9b6cd604ae50
   meta.count 5467 rows 500
tunney_sponsor skip 3000 ok True attempts 1 bytes 609387 sha db979ab7f8c80b33728e86f34088b223e31bc7a9392a7918a26f44b817aab58f
   meta.count 5467 rows 500
tunney_sponsor skip 3500 ok True attempts 1 bytes 614071 sha 61dad386074759464df5eac2f60f4e80eee783cb3ac930dee10a7a342905c7bf
   meta.count 5467 rows 500
tunney_sponsor skip 4000 ok True attempts 1 bytes 606276 sha 64461166ce4986a79931f9891dae9d48ad89037e53d6a358697b423437c737ae
   meta.count 5467 rows 500
tunney_sponsor skip 4500 ok True attempts 1 bytes 613454 sha 9cb853adf7b004db18fc81e8236b743cc820ec606b3a8e5652fd8cfce264e349
   meta.count 5467 rows 500
tunney_sponsor skip 5000 ok True attempts 1 bytes 576236 sha 9ed11cf086bbbe5958e8f7feb630f85c736157216e035816f02fe442924a73d4
   meta.count 5467 rows 467
lawson_filing skip 0 ok True attempts 1 bytes 146352 sha 9ceea15956917dbb88f4d5cde2266eb49ebcfdf0fe8553fa636942ed36955d15
   meta.count 130 rows 130
tunney_filing skip 0 ok True attempts 1 bytes 623371 sha 0d0cda5d7d8c8b046b12b5ebd94ecd3594dbe786ce8895f336db4f597e4f23b3
   meta.count 4934 rows 500
tunney_filing skip 500 ok True attempts 1 bytes 619169 sha 864149fa73f6973170bd18b68caf29bcd39c3823fd66989778559749d04abac8
   meta.count 4934 rows 500
tunney_filing skip 1000 ok True attempts 1 bytes 619956 sha c3b21f767712e8a9c1f8953c7150e48cc9a45df740bbea4f0a3788edea74d2bc
   meta.count 4934 rows 500
tunney_filing skip 1500 ok True attempts 1 bytes 615269 sha 03098a1c66527ab30237bea426a17ba8c449cf8e4af74eced5b714f347677210
   meta.count 4934 rows 500
tunney_filing skip 2000 ok True attempts 1 bytes 612738 sha f2342135a3433e94850bccc071ccffad3258777948c63df02160152e1206a7fe
   meta.count 4934 rows 500
tunney_filing skip 2500 ok True attempts 1 bytes 614095 sha 2519fb256f6ed488d1f10ae4ac058b47cdf8276e8ce13f6d91a9f0e4c4ddfbad
   meta.count 4934 rows 500
tunney_filing skip 3000 ok True attempts 1 bytes 610057 sha 86dc6344eb66397df57b5a144f61454fbb38d4b6ec8262e6620658cd6999f67d
   meta.count 4934 rows 500
tunney_filing skip 3500 ok True attempts 1 bytes 604669 sha 634a0e860de893dc12a7084f5adbe4739c5e2bd3d325ecaf5a35bd437fa8d7fd
   meta.count 4934 rows 500
tunney_filing skip 4000 ok True attempts 1 bytes 612457 sha 44b612d695c8d4f3042d4f143ccc9149190d7d589521e403a1e79855abaf30f3
   meta.count 4934 rows 500
tunney_filing skip 4500 ok True attempts 1 bytes 534997 sha 33f6ddbfb0680c339c00a2c7d82453a37cdc8242cef2dbec222a82429275cda9
   meta.count 4934 rows 434
[0m
List pages complete: 23 fetches (Lawson sponsor 1, Tunney sponsor 11, Lawson filing 1, Tunney filing 10). Let me compute the census numbers from the saved samples before writing deliverables.
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 && python3 - <<'PY'
import json,glob,os,collections
e6=set()
for f in glob.glob("/home/greenknight/ward44-model/attribution/captures/e6-details/*.json"):
    d=json.load(open(f)); r=d.get("recordNumber")
    if r: e6.add(r)
print("e6-details recordNumbers",len(e6))
jobs={"lawson_sponsor":1,"tunney_sponsor":11,"lawson_filing":1,"tunney_filing":10}
data={}
for slug,n in jobs.items():
    rows=[]
    for p in range(1,n+1):
        d=json.load(open("samples/%s_p%d.json"%(slug,p)))
        rows+=d["data"]
    data[slug]=rows
    fa_null=sum(1 for r in rows if not r.get("finalActionDate"))
    rn=set(r.get("recordNumber") for r in rows)
    print(slug,"rows",len(rows),"unique rn",len(rn),"FA-null",fa_null,"disk-overlap",len(rn&e6))
# co-sponsorship intersection sponsor-membership sets
a=set(r["recordNumber"] for r in data["lawson_sponsor"])
b=set(r["recordNumber"] for r in data["tunney_sponsor"])
print("cosponsor intersection",len(a&b),"sample",list(a&b)[:5])
# filingSponsorId distribution per route
for slug in jobs:
    c=collections.Counter(r.get("filingSponsorId") for r in data[slug])
    z=c.get("00000000-0000-0000-0000-000000000000",0)
    pinned = c.get("1628D550-6CF3-ED11-A7C6-001DD804FC2B",0) if slug.startswith("lawson") else c.get("F4014176-F888-EC11-8D20-001DD804FD38",0)
    print(slug,"filingSponsorId distinct",len(c),"zeroGUID",z,"pinned",pinned,"foreign",len(data[slug])-z-pinned)
# name/id divergence check lawson sponsor
lc=collections.Counter(r.get("filingSponsor") for r in data["lawson_sponsor"])
print("lawson_sponsor filingSponsor name 'Lawson, Bennett R.' count",lc.get("Lawson, Bennett R."))
PY
e6-details recordNumbers 318
lawson_sponsor rows 367 unique rn 367 FA-null 97 disk-overlap 0
tunney_sponsor rows 5467 unique rn 5467 FA-null 92 disk-overlap 0
lawson_filing rows 130 unique rn 130 FA-null 28 disk-overlap 0
tunney_filing rows 4934 unique rn 4934 FA-null 26 disk-overlap 0
cosponsor intersection 0 sample []
lawson_sponsor filingSponsorId distinct 43 zeroGUID 10 pinned 130 foreign 227
tunney_sponsor filingSponsorId distinct 75 zeroGUID 1 pinned 4934 foreign 532
lawson_filing filingSponsorId distinct 1 zeroGUID 0 pinned 130 foreign 0
tunney_filing filingSponsorId distinct 1 zeroGUID 0 pinned 4934 foreign 0
lawson_sponsor filingSponsor name 'Lawson, Bennett R.' count 137
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 && python3 - <<'PY'
import json,collections
d=json.load(open("samples/lawson_sponsor_p1.json"))["data"]
z=[r for r in d if r.get("filingSponsorId")=="00000000-0000-0000-0000-000000000000"]
print("zeroGUID rows",len(z))
for r in z: print(r["recordNumber"],"|",r.get("filingSponsor"),"|",r.get("introductionDate"),"|",r.get("status"))
print("--- name Lawson but id not pinned ---")
nl=[r for r in d if r.get("filingSponsor")=="Lawson, Bennett R."]
print("count",len(nl))
c=collections.Counter(r.get("filingSponsorId") for r in nl)
print(c)
PY
zeroGUID rows 10
O2023-2073 | Lawson, Bennett R. | 2023-05-24T10:00:00+00:00 | 5-Council Consideration
R2023-767 | Johnson, Brandon | 2023-05-24T10:00:00+00:00 | 90-Final
R2023-773 | Lawson, Bennett R. | 2023-05-24T10:00:00+00:00 | 5-Council Consideration
O2023-2074 | Lawson, Bennett R. | 2023-05-24T10:00:00+00:00 | 5-Council Consideration
O2023-2076 | Lawson, Bennett R. | 2023-05-24T10:00:00+00:00 | 3-Council Introduction
O2023-2071 | Lawson, Bennett R. | 2023-05-24T10:00:00+00:00 | 3-Council Introduction
O2023-2072 | Lawson, Bennett R. | 2023-05-24T10:00:00+00:00 | 5-Council Consideration
O2023-2075 | Lawson, Bennett R. | 2023-05-24T10:00:00+00:00 | 3-Council Introduction
R2023-764 | Johnson, Brandon | 2023-05-23T10:00:00+00:00 | 90-Final
R2023-765 | Johnson, Brandon | 2023-05-23T10:00:00+00:00 | 90-Final
--- name Lawson but id not pinned ---
count 137
Counter({'1628D550-6CF3-ED11-A7C6-001DD804FC2B': 130, '00000000-0000-0000-0000-000000000000': 7})
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 && python3 - <<'PY'
import json,collections
def load(slug,n):
    rows=[]
    for p in range(1,n+1): rows+=json.load(open("samples/%s_p%d.json"%(slug,p)))["data"]
    return rows
D={s:load(s,n) for s,n in {"lawson_sponsor":1,"tunney_sponsor":11,"lawson_filing":1,"tunney_filing":10}.items()}
# route overlap
Lsp={r["recordNumber"] for r in D["lawson_sponsor"]}; Lfi={r["recordNumber"] for r in D["lawson_filing"]}
Tsp={r["recordNumber"] for r in D["tunney_sponsor"]}; Tfi={r["recordNumber"] for r in D["tunney_filing"]}
print("Lawson filing subset of sponsor?",Lfi<=Lsp,"overlap",len(Lfi&Lsp),"filing-only",len(Lfi-Lsp))
print("Tunney filing subset of sponsor?",Tfi<=Tsp,"overlap",len(Tfi&Tsp),"filing-only",len(Tfi-Tsp))
allrows=[(s,r) for s,rs in D.items() for r in rs]
print("total route-row occurrences",len(allrows))
# MATTER-KEY groups
mk=collections.defaultdict(set)
for s,r in allrows:
    key=r.get("legacyRecordNumber") or r["recordNumber"]
    mk[key].add(r["recordNumber"])
multi={k:v for k,v in mk.items() if len(v)>1}
print("distinct MATTER-KEY",len(mk),"multi-record groups",len(multi))
for k,v in list(multi.items())[:10]: print("  ",k,"->",sorted(v))
# legacy pointers sample
legacy=[(r["recordNumber"],r.get("legacyRecordNumber")) for s,r in allrows if r.get("legacyRecordNumber")]
print("rows with legacyRecordNumber",len(legacy),"sample",legacy[:5])
# zoning classify
def cls(r):
    mc=r.get("matterCategory") or ""
    t=r.get("title") or ""
    if "| Title 17" in mc: return "STRUCTURED-TITLE-17",mc
    if "Title 17" in t or "Chapter 17-" in t or "Section 17-" in t: return "TITLE-ONLY",""
    return "FALSE",""
c=collections.Counter(cls(r)[0] for s,r in allrows)
print("zoning class",c)
PY
Lawson filing subset of sponsor? True overlap 130 filing-only 0
Tunney filing subset of sponsor? True overlap 4934 filing-only 0
total route-row occurrences 10898
distinct MATTER-KEY 5827 multi-record groups 7
   O2023-2071 -> ['O2023-0004206', 'O2023-2071']
   O2023-2073 -> ['O2023-0001692', 'O2023-2073']
   O2023-2072 -> ['O2023-0001691', 'O2023-2072']
   O2023-2074 -> ['O2023-0001690', 'O2023-2074']
   O2023-2075 -> ['O2023-2075', 'SO2024-0008918']
   O2022-2138 -> ['O2022-2138', 'O2023-0004776']
   O2021-1003 -> ['O2021-1003', 'O2023-0002569']
rows with legacyRecordNumber 17 sample [('O2023-0004206', 'O2023-2071'), ('O2023-0001692', 'O2023-2073'), ('O2023-0001197', 'O2023-2306'), ('O2023-0001691', 'O2023-2072'), ('O2023-0001213', 'O2023-2240')]
zoning class Counter({'FALSE': 10844, 'TITLE-ONLY': 35, 'STRUCTURED-TITLE-17': 19})
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 && python3 - <<'PY'
import csv
rows=list(csv.DictReader(open("chunk-log.csv")))
print("chunk-log data rows",len(rows))
for i,r in enumerate(rows,1): print(i, r["purpose"], r["bytes"], r["status"])
PY
chunk-log data rows 23
1 Z3-LAWSON-SPONSOR-MEMBERSHIP-p1 414818 FETCHED
2 Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1 626553 FETCHED
3 Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p2 621282 FETCHED
4 Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p3 621842 FETCHED
5 Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p4 622096 FETCHED
6 Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p5 612168 FETCHED
7 Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p6 621654 FETCHED
8 Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p7 609387 FETCHED
9 Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p8 614071 FETCHED
10 Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p9 606276 FETCHED
11 Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p10 613454 FETCHED
12 Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p11 576236 FETCHED
13 Z3-LAWSON-FILING-SPONSOR-p1 146352 FETCHED
14 Z3-TUNNEY-FILING-SPONSOR-p1 623371 FETCHED
15 Z3-TUNNEY-FILING-SPONSOR-p1-p2 619169 FETCHED
16 Z3-TUNNEY-FILING-SPONSOR-p1-p3 619956 FETCHED
17 Z3-TUNNEY-FILING-SPONSOR-p1-p4 615269 FETCHED
18 Z3-TUNNEY-FILING-SPONSOR-p1-p5 612738 FETCHED
19 Z3-TUNNEY-FILING-SPONSOR-p1-p6 614095 FETCHED
20 Z3-TUNNEY-FILING-SPONSOR-p1-p7 610057 FETCHED
21 Z3-TUNNEY-FILING-SPONSOR-p1-p8 604669 FETCHED
22 Z3-TUNNEY-FILING-SPONSOR-p1-p9 612457 FETCHED
23 Z3-TUNNEY-FILING-SPONSOR-p1-p10 534997 FETCHED
[0m
[0m← [0mWrite attribution/captures/z3-elms-timeline-v1/build_z3.py
Wrote file successfully.
[0m
[0m← [0mEdit attribution/captures/z3-elms-timeline-v1/build_z3.py
Index: /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/build_z3.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/build_z3.py
+++ /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/build_z3.py
@@ -63,9 +63,8 @@
                            and (r.get("status") or "").startswith("90-")),
     "overlap": len({r.get("recordNumber") for r in rows} & e6),
     "zero_guid": sum(1 for r in rows if r.get("filingSponsorId") == ZERO_GUID),
     "pinned_id": sum(1 for r in rows if r.get("filingSponsorId") == ROUTES[s]["personId"]),
-    "src": {p: (cnt, sha_of(pages[p - 1][2]) if False else "") for p, cnt, _ in pages},
 }
 stats[s]["net_new"] = stats[s]["unique_rn"] - stats[s]["overlap"]
 zc = collections.Counter(zone(r)[1] for r in rows)
 stats[s]["zone"] = zc

[0m
[0m← [0mEdit attribution/captures/z3-elms-timeline-v1/build_z3.py
Index: /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/build_z3.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/build_z3.py
+++ /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/build_z3.py
@@ -249,10 +249,6 @@
     print("reconciliation rows", len(rec))
     print("census lines", len(lines))
 
 
-def sha_of(rows):
-    return ""
-
-
 if __name__ == "__main__":
     main()

[0m
[0m$ [0mpython3 build_z3.py
index rows 10898
distinct MATTER-KEY 5827 refile groups 7
reconciliation rows 23
census lines 49
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 && echo "=== before ==="; sha256sum z3-diff-census.md z3-matters-index.csv z3-reconciliation.csv chunk-log.csv; python3 build_z3.py >/dev/null; echo "=== after rerun ==="; sha256sum z3-diff-census.md z3-matters-index.csv z3-reconciliation.csv chunk-log.csv; echo "=== census ==="; cat z3-diff-census.md
=== before ===
82e88ec25d6429262c97434407bbb3a0706fa1383e0bbce05e4da2094a1fb321  z3-diff-census.md
f3b069e631ed4a781356a8c70978a83aa6b88723d4ac3d1b4238db29cbdb80cf  z3-matters-index.csv
1a890604300c6e90fc8eb8b65cb6c2b7857f8301cf2991272d839ecc21d1e21d  z3-reconciliation.csv
423013b8bb9d35864e8a413a737e02a9bbb2cc8b9bff3c46b4042e75c206f468  chunk-log.csv
=== after rerun ===
82e88ec25d6429262c97434407bbb3a0706fa1383e0bbce05e4da2094a1fb321  z3-diff-census.md
f3b069e631ed4a781356a8c70978a83aa6b88723d4ac3d1b4238db29cbdb80cf  z3-matters-index.csv
1a890604300c6e90fc8eb8b65cb6c2b7857f8301cf2991272d839ecc21d1e21d  z3-reconciliation.csv
423013b8bb9d35864e8a413a737e02a9bbb2cc8b9bff3c46b4042e75c206f468  chunk-log.csv
=== census ===
# Z3 diff census — ELMS sponsor/date universe vs e6-details disk base

CAPTURE_TS: 2026-11-27T16:38:00Z (meta.count read at first-page fetch; census computed before any detail fetch; 0 detail fetches executed).
Inputs frozen and sha-verified: manifest a94264ee2d6, e7-persons f351b75fba4, e7-matters-filed b65c7cefd6f, e6-details 318 files, z2-probe-receipt beab63a2 (re-measured at gate).

## 1. List meta.counts (both filter routes)
| alderman | route | meta.count | pages fetched (top=500) | unique recordNumbers | FA-NULL | FA-NULL w/ 90-Final | disk overlap | net-new |
|---|---|---|---|---|---|---|---|---|
| Lawson, Bennett R. | SPONSOR-MEMBERSHIP | 367 | 1 | 367 | 97 | 11 | 0 | 367 |
| Tunney, Thomas | SPONSOR-MEMBERSHIP | 5467 | 11 | 5467 | 92 | 83 | 0 | 5467 |
| Lawson, Bennett R. | FILING-SPONSOR | 130 | 1 | 130 | 28 | 11 | 0 | 130 |
| Tunney, Thomas | FILING-SPONSOR | 4934 | 10 | 4934 | 26 | 17 | 0 | 4934 |

Name-string pin check (FROZEN INPUT 2): 'Tunney, Thomas' (no trailing space) returned meta.count 5467 — NOT a 0-count name-string defect. The e7-persons displayName 'Tunney, Thomas ' (trailing space) was not used.
FA-NULL measured 97/367 on Lawson sponsor-membership window (charge full-surface reference 98/367; 1-row delta is the introductionDate window 2023-05-23..2026-12-31, carried as measured). Detail-trigger keyed on FA-NULL, never status; 11 FA-null rows carry status 90-Final.

## 2. Disk diff and net-new
e6-details recordNumber set: 318 (all matterCategory 'AGREEMENTS | Redevelopment'). Overlap with each sponsor universe: 0/0/0/0. Net-new = unique recordNumbers − overlap = 367 + 5467 + 130 + 4934 route occurrences. Expected 100% net-new per EFFICIENCY 1's declared premise. No detail re-fetch of any e6-details recordNumber occurred.

## 3. Fetch budget arithmetic (cap 60 FIXED)
Pre-registered decomposition (EFFICIENCY 3), primary route: list pages = ceil(367/500) + ceil(5467/500) = 1 + 11 = 12. FA-NULL detail-trigger population = 97 (Lawson) + 92 (Tunney) = 189. Computed need = 12 + 189 = 201 > 60.
Both routes (as executed): list pages = 12 + ceil(130/500) + ceil(4934/500) = 12 + 1 + 10 = 23. Computed need with full FA-NULL trigger = 23 + (97+28+92+26) = 23 + 243 = 266 > 60.
DECLARATION: computed need EXCEEDS 60 — SPLIT/breach declared, never hidden. Narrowed scope is the DETAIL leg only: 0 detail fetches, because the index does not require per-action history or sponsors[] (both null on list rows; co-sponsorship structurally 0); FA-null rows lawfully carry EMPTY:FA-NULL-LIST-SIDE per EFFICIENCY 2. The LIST leg is carried in full (23 pages), never silently narrowed. Actual fetches = 23 <= 60.

## 4. Co-sponsorship (mechanical definition)
SPONSOR-MEMBERSHIP recordNumber sets: Lawson 367, Tunney 5467. Intersection = 0. Structural 0 (disjoint tenures: Tunney through 2023-05-15, Lawson from 2023-05-23); co-sponsorship BETWEEN the two pinned officeholders is unobservable from list rows (sponsors[] null on all fetched rows). Reported as structural 0 with reason, never a silent measurement.

## 5. filingSponsorId distribution (verbatim, zero-GUID never coerced)
| route | pinned-personId | foreign | zero-GUID |
|---|---|---|---|
| Lawson, Bennett R. / SPONSOR-MEMBERSHIP | 130 | 227 | 10 |
| Tunney, Thomas / SPONSOR-MEMBERSHIP | 4934 | 532 | 1 |
| Lawson, Bennett R. / FILING-SPONSOR | 130 | 0 | 0 |
| Tunney, Thomas / FILING-SPONSOR | 4934 | 0 | 0 |

Lawson sponsor-membership: filingSponsor 'Lawson, Bennett R.' occurs 137 times = 130 pinned-ID + 7 zero-GUID — exactly reconciles the 137-vs-130 name/id divergence. Surface zero-GUID total is 10: the 7 Lawson-named rows plus 3 co-sponsored rows filed by 'Johnson, Brandon' (R2023-764/765/767), all carried verbatim with NULL-FILING-ID.

## 6. ZONING-RELATED classification (DEFECT 4 precedence)
| route | structured '| Title 17' | title-limb only | FALSE/unclassified |
|---|---|---|---|
| Lawson, Bennett R. / SPONSOR-MEMBERSHIP | 2 | 21 | 344 |
| Tunney, Thomas / SPONSOR-MEMBERSHIP | 10 | 1 | 5456 |
| Lawson, Bennett R. / FILING-SPONSOR | 0 | 13 | 117 |
| Tunney, Thomas / FILING-SPONSOR | 7 | 0 | 4927 |

Total across route occurrences: structured 19, title-only 35, unclassified 10844. Structured count and title-only count reported separately; delta visible.

## 7. Re-filings / MATTER-KEY
MATTER-KEY = legacyRecordNumber when non-empty else recordNumber. Distinct MATTER-KEY across all route occurrences: 5827. Multi-record MATTER-KEY groups: 7 (e.g. O2023-0004776<-O2022-2138, O2023-0002569<-O2021-1003). Later recordNumber is SURVIVOR; superseded rows kept and marked REFIL-OF. Filing-sponsor rows are a full subset of sponsor-membership rows (Lawson 130/130, Tunney 4934/4934) and are retained as separate FILTER=FILING-SPONSOR occurrences for bidirectional reconciliation.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 && python3 - <<'PY'
import csv,collections
r=list(csv.DictReader(open("z3-matters-index.csv")))
print("rows",len(r))
print("cols",list(r[0].keys()))
print("FILTER counts",collections.Counter((x["sponsor_name"],x["FILTER"]) for x in r))
print("source",collections.Counter(x["source"] for x in r))
print("anchor empty",sum(1 for x in r if x["TIMELINE-ANCHOR"].startswith("EMPTY")),"populated",sum(1 for x in r if not x["TIMELINE-ANCHOR"].startswith("EMPTY")))
print("intro==anchor where anchor populated?",sum(1 for x in r if x["TIMELINE-ANCHOR"] and not x["TIMELINE-ANCHOR"].startswith("EMPTY") and x["TIMELINE-ANCHOR"]==x["introductionDate"]))
print("flags",collections.Counter(x["FLAGS"] for x in r))
print("REFIL-OF rows",sum(1 for x in r if x["REFIL-OF"]))
for x in r:
    if x["FLAGS"]=="NULL-FILING-ID" and x["recordNumber"].startswith("O2023-2071"):
        print("SAMPLE",{k:x[k] for k in ("recordNumber","sponsorId","personId","filingSponsor","finalActionDate","TIMELINE-ANCHOR","FILTER","CHUNK-LOG-ROW")}); break
for x in r:
    if x["REFIL-OF"]:
        print("REFIL SAMPLE",{k:x[k] for k in ("recordNumber","legacyRecordNumber","MATTER-KEY","REFIL-OF","FILTER")}); break
PY
rows 10898
cols ['recordNumber', 'legacyRecordNumber', 'MATTER-KEY', 'personId', 'sponsorId', 'sponsor_name', 'filingSponsor', 'title', 'introductionDate', 'finalActionDate', 'status', 'subStatus', 'fileYear', 'source', 'FILTER', 'filingOffice', 'TIMELINE-ANCHOR', 'ZONING-RELATED', 'ZONING-BASIS', 'REFIL-OF', 'FLAGS', 'CHUNK-LOG-ROW']
FILTER counts Counter({('Tunney, Thomas', 'SPONSOR-MEMBERSHIP'): 5467, ('Tunney, Thomas', 'FILING-SPONSOR'): 4934, ('Lawson, Bennett R.', 'SPONSOR-MEMBERSHIP'): 367, ('Lawson, Bennett R.', 'FILING-SPONSOR'): 130})
source Counter({'ELMS-LIST': 10898})
anchor empty 243 populated 10655
intro==anchor where anchor populated? 650
flags Counter({'': 10443, 'MALFORMED': 444, 'NULL-FILING-ID': 11})
REFIL-OF rows 9
SAMPLE {'recordNumber': 'O2023-2071', 'sponsorId': '00000000-0000-0000-0000-000000000000', 'personId': '1628D550-6CF3-ED11-A7C6-001DD804FC2B', 'filingSponsor': 'Lawson, Bennett R.', 'finalActionDate': '', 'TIMELINE-ANCHOR': 'EMPTY:FA-NULL-LIST-SIDE', 'FILTER': 'SPONSOR-MEMBERSHIP', 'CHUNK-LOG-ROW': 'CL-001'}
REFIL SAMPLE {'recordNumber': 'O2023-2071', 'legacyRecordNumber': '', 'MATTER-KEY': 'O2023-2071', 'REFIL-OF': 'O2023-0004206', 'FILTER': 'SPONSOR-MEMBERSHIP'}
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 && python3 - <<'PY'
import csv,re,collections
r=list(csv.DictReader(open("z3-matters-index.csv")))
bad=[x["recordNumber"] for x in r if x["FLAGS"]=="MALFORMED"]
print("malformed distinct",len(set(bad)),"sample",list(dict.fromkeys(bad))[:20])
print("patterns",collections.Counter(re.sub(r'\d','9',x) for x in set(bad)).most_common(10))
eq=[x for x in r if x["TIMELINE-ANCHOR"] and not x["TIMELINE-ANCHOR"].startswith("EMPTY") and x["TIMELINE-ANCHOR"]==x["introductionDate"]]
print("anchor==intro sample",[(x["recordNumber"],x["finalActionDate"],x["introductionDate"],x["status"]) for x in eq[:3]])
PY
malformed distinct 227 sample ['Or2024-0008870', 'Or2024-0008999', 'Or2024-0009006', 'Or2024-0009007', 'Or2024-0013692', 'Or2025-0016751', 'SOr2024-0007759', 'SOr2026-0023422', 'Or2010-1086', 'Or2010-1163', 'Or2011-100', 'Or2011-105', 'Or2011-106', 'Or2011-1106', 'Or2011-1139', 'Or2011-207', 'Or2011-222', 'Or2011-342', 'Or2011-343', 'Or2011-434']
patterns [('Or9999-999', 169), ('Or9999-99', 36), ('Or9999-9999999', 6), ('SOr9999-999', 5), ('Or9999-9999', 4), ('Or9999-9', 3), ('SOr9999-9999999', 2), ('SOr9999-99', 1), ('SOr9999-9999', 1)]
anchor==intro sample [('O2023-0001690', '2023-06-21T15:00:00+00:00', '2023-06-21T15:00:00+00:00', '90-Final'), ('O2023-0001691', '2023-06-21T15:00:00+00:00', '2023-06-21T15:00:00+00:00', '90-Final'), ('O2023-0001692', '2023-06-21T15:00:00+00:00', '2023-06-21T15:00:00+00:00', '90-Final')]
[0m
[0m← [0mEdit attribution/captures/z3-elms-timeline-v1/build_z3.py
Index: /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/build_z3.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/build_z3.py
+++ /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1/build_z3.py
@@ -98,9 +98,9 @@
 anchor = fa if fa else "EMPTY:FA-NULL-LIST-SIDE"
 flags = []
 if r.get("filingSponsorId") == ZERO_GUID:
     flags.append("NULL-FILING-ID")
-if not re.match(r"^[A-Z]+\d{4}-\d+$", r.get("recordNumber") or ""):
+if not re.match(r"^[A-Za-z]+\d{4}-\d+$", r.get("recordNumber") or ""):
     flags.append("MALFORMED")
 zr, zb = zone(r)
 ref = ""
 if key in survivor and r.get("recordNumber") != survivor[key]:

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 && python3 build_z3.py && python3 - <<'PY'
import csv,collections,re
r=list(csv.DictReader(open("z3-matters-index.csv")))
print("flags",collections.Counter(x["FLAGS"] for x in r))
bad=list(dict.fromkeys(x["recordNumber"] for x in r if x["FLAGS"]=="MALFORMED"))
print("malformed distinct",len(bad),bad[:20])
PY
echo "=== determinism recheck ==="; sha256sum z3-matters-index.csv; python3 build_z3.py >/dev/null; sha256sum z3-matters-index.csv
index rows 10898
distinct MATTER-KEY 5827 refile groups 7
reconciliation rows 23
census lines 49
flags Counter({'': 10887, 'NULL-FILING-ID': 11})
malformed distinct 0 []
=== determinism recheck ===
463fec4830ac21e03d376647b8416e57f54f57484b6bc9a0e8c2fc3c577b94be  z3-matters-index.csv
463fec4830ac21e03d376647b8416e57f54f57484b6bc9a0e8c2fc3c577b94be  z3-matters-index.csv
[0m
Now the required close-time meta.count drift re-read (4 first-page count fetches, logged; total will be 27/60).
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 && python3 - <<'PY'
import urllib.request,urllib.parse,json,hashlib,csv,os
HOST="https://api.chicityclerkelms.chicago.gov"
SEL="recordNumber,fileYear,status,subStatus,filingSponsor,filingSponsorId,introductionDate,finalActionDate,shortTitle,title,matterCategory,controllingBody,type,legacyRecordNumber,filingOffice"
T="F4014176-F888-EC11-8D20-001DD804FD38"; L="1628D550-6CF3-ED11-A7C6-001DD804FC2B"
jobs=[
 ("DRIFT-LAWSON-SPONSOR","sponsors/any(s: s/sponsorName eq 'Lawson, Bennett R.') and introductionDate ge 2023-05-23T00:00:00Z and introductionDate le 2026-12-31T23:59:59Z",367),
 ("DRIFT-TUNNEY-SPONSOR","sponsors/any(s: s/sponsorName eq 'Tunney, Thomas') and introductionDate ge 2003-01-01T00:00:00Z and introductionDate le 2023-05-15T23:59:59Z",5467),
 ("DRIFT-LAWSON-FILING","filingSponsorId eq '%s' and introductionDate ge 2023-05-23T00:00:00Z and introductionDate le 2026-12-31T23:59:59Z"%L,130),
 ("DRIFT-TUNNEY-FILING","filingSponsorId eq '%s' and introductionDate ge 2003-01-01T00:00:00Z and introductionDate le 2023-05-15T23:59:59Z"%T,4934),
]
out=[]
for purpose,flt,prior in jobs:
    q=urllib.parse.urlencode({"top":1,"skip":0,"$select":SEL,"filter":flt})
    url=HOST+"/matter?"+q
    req=urllib.request.Request(url,headers={"Accept":"application/json","User-Agent":"z3-capture/1.0"})
    with urllib.request.urlopen(req,timeout=90) as r: data=r.read(); code=r.status
    doc=json.loads(data); cnt=doc["meta"]["count"]
    out.append((purpose,cnt,prior,cnt-prior))
    with open("chunk-log.csv","a",newline="") as f:
        csv.DictWriter(f,fieldnames=["url","purpose","status","bytes","sha256_of_saved_sample"]).writerow(
            {"url":url,"purpose":"Z3-"+purpose,"status":"FETCHED","bytes":len(data),"sha256_of_saved_sample":hashlib.sha256(data).hexdigest()+" (count-only, not saved)"})
for x in out: print(x)
PY
('DRIFT-LAWSON-SPONSOR', 367, 367, 0)
('DRIFT-TUNNEY-SPONSOR', 5467, 5467, 0)
('DRIFT-LAWSON-FILING', 130, 130, 0)
('DRIFT-TUNNEY-FILING', 4934, 4934, 0)
[0m
[0m$ [0mecho "=== hermes scratch files ==="; ls -la /home/greenknight/.hermes/cache/scratch/ 2>/dev/null | head -40; echo "=== hermes state/session files ==="; find /home/greenknight/.hermes -maxdepth 3 -type f \( -name '*.json' -o -name '*.jsonl' \) 2>/dev/null | head -40; echo "=== opencode model/kv ==="; cat /home/greenknight/.local/state/opencode/model.json 2>/dev/null; echo; grep -iE 'cost|usage|session' /home/greenknight/.local/state/opencode/kv.json 2>/dev/null | head
=== hermes scratch files ===
total 30516
drwx------ 26 greenknight greenknight  122880 Nov 27 16:42 .
drwxrwxr-x 18 greenknight greenknight    4096 Nov 27 16:40 ..
-rw-r--r--  1 greenknight greenknight 5576816 Nov 26 20:45 .bcfbc7def4cfbafc-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 15:36 .bcfdc59fbea5b23e-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 16:26 .bcfdc75fbfedffac-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 16:10 .bcfdc77ffccfb6fe-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 16:37 .bcfdc7ffbffdff6c-00000000.so
drwxrwxr-x  3 greenknight greenknight    4096 Nov 23 08:25 commandcode
-rw-rw-r--  1 greenknight greenknight   14851 Nov 27 00:18 dcq_block.txt
drwx------  2 greenknight greenknight    4096 Nov 26 17:52 hermes-dm-1000
drwx------  2 greenknight greenknight    4096 Nov 27 14:24 hermes_kernel_q2s1wt79
srw-------  1 greenknight greenknight       0 Nov 27 14:24 hermes_rpc_a9805b5832644586a78499c4b0ea25ff.sock
-rw-rw-r--  1 greenknight greenknight       0 Nov 27 16:05 .last_prune
drwxrwxr-x  3 greenknight greenknight    4096 Nov 27 16:08 node-compile-cache
-rw-rw-r--  1 greenknight greenknight    3951 Nov 27 11:35 OPEN-CHARGES-view.md
drwxrwxr-x  2 greenknight greenknight    4096 Nov 26 20:10 opencode
-rw-rw-r--  1 greenknight greenknight    8908 Nov 27 09:23 orphan46.md
-rw-rw-r--  1 greenknight greenknight    9406 Nov 27 09:23 ref_full.md
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 18:44 s7-mut-0dfxjb9c
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 19:02 s7-mut-0gvdkir3
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 19:05 s7-mut-11_y3rb1
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 18:42 s7-mut-2exmah8e
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 19:04 s7-mut-32f2hezr
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 19:06 s7-mut-3k37598x
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 18:48 s7-mut-4n9s9hjb
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 18:49 s7-mut-7fe19wio
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 19:05 s7-mut-b0qrfr9f
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 18:46 s7-mut-bbc0exzk
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 18:52 s7-mut-dnxl8sgo
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 19:08 s7-mut-ivwz_b1d
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 19:07 s7-mut-nhdxt4jv
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 19:03 s7-mut-s19opjpw
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 18:47 s7-mut-v5h47rse
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 19:08 s7-mut-vnuwj_rp
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 18:51 s7-mut-wd3hc645
drwxrwxr-x  3 greenknight greenknight   16384 Oct 29 18:45 s7-mut-wteyxhu9
drwxrwxr-x  3 greenknight greenknight   16384 Oct 30 19:26 s7-mut-zzeeku3j
-rw-rw-r--  1 greenknight greenknight    9210 Nov 27 09:22 sec46.md
-rw-rw-r--  1 greenknight greenknight       7 Nov 26 23:41 t13dc.pid
=== hermes state/session files ===
/home/greenknight/.hermes/gateway/discord_command_sync_state.json
/home/greenknight/.hermes/gateway/restart_loop.json
/home/greenknight/.hermes/gateway/discord_nonconversational_messages.json
/home/greenknight/.hermes/plugins/needs-you/.hermes-catalog.json
/home/greenknight/.hermes/plugins/mnemosyne/.hermes-catalog.json
/home/greenknight/.hermes/plugins/hermes-workbench/package-lock.json
/home/greenknight/.hermes/plugins/hermes-workbench/package.json
/home/greenknight/.hermes/plugins/hermes-workbench/.hermes-catalog.json
/home/greenknight/.hermes/plugins/hermes-workbench/tsconfig.json
/home/greenknight/.hermes/plugins/memory-wiki/package-lock.json
/home/greenknight/.hermes/plugins/memory-wiki/package.json
/home/greenknight/.hermes/plugins/memory-wiki/.hermes-catalog.json
/home/greenknight/.hermes/plugins/home-dashboard/package-lock.json
/home/greenknight/.hermes/plugins/home-dashboard/package.json
/home/greenknight/.hermes/plugins/home-dashboard/layout.json
/home/greenknight/.hermes/plugins/home-dashboard/.hermes-catalog.json
/home/greenknight/.hermes/plugins/home-dashboard/tsconfig.json
/home/greenknight/.hermes/plugins/hermes-newswire/.hermes-catalog.json
/home/greenknight/.hermes/plugins/hermes-evolve/.hermes-catalog.json
/home/greenknight/.hermes/plugins/gods-eye-view/package-lock.json
/home/greenknight/.hermes/plugins/gods-eye-view/package.json
/home/greenknight/.hermes/plugins/gods-eye-view/.hermes-catalog.json
/home/greenknight/.hermes/plugins/homeassistant/.hermes-catalog.json
/home/greenknight/.hermes/plugins/agent-fix-lab/RELEASE.json
/home/greenknight/.hermes/plugins/quota/biome.json
/home/greenknight/.hermes/plugins/quota/.hermes-catalog.json
/home/greenknight/.hermes/plugins/boardstate/package-lock.json
/home/greenknight/.hermes/plugins/boardstate/package.json
/home/greenknight/.hermes/plugins/boardstate/.hermes-catalog.json
/home/greenknight/.hermes/plugins/hermes-rich-ui/package-lock.json
/home/greenknight/.hermes/plugins/hermes-rich-ui/package.json
/home/greenknight/.hermes/plugins/hermes-rich-ui/.hermes-catalog.json
/home/greenknight/.hermes/plugins/cron-bulletin/.hermes-catalog.json
/home/greenknight/.hermes/plugins/icarus/.hermes-catalog.json
/home/greenknight/.hermes/plugins/mnemosyne-dashboard/.hermes-catalog.json
/home/greenknight/.hermes/plugins/.install-metadata.json
/home/greenknight/.hermes/tools/agent-browser-0.26.0-linux-x64/package.json
/home/greenknight/.hermes/tools/skills-audit/skills_scored.json
/home/greenknight/.hermes/tools/skills-audit/skills_inventory.json
/home/greenknight/.hermes/tools/skills-audit/skills_bundles.json
=== opencode model/kv ===
{"recent":[{"providerID":"openrouter","modelID":"inception/mercury-3"},{"providerID":"nous","modelID":"poolside/laguna-s-2.1:free"},{"providerID":"opencode","modelID":"nemotron-3-ultra-free"},{"providerID":"opencode","modelID":"mimo-v2.6-flash-free"},{"providerID":"vercel","modelID":"poolside/laguna-s-2.1-free"},{"providerID":"openrouter","modelID":"minimax/minimax-m3.1-flash"},{"providerID":"opencode","modelID":"deepseek-v4.1-flash-free"},{"providerID":"opencode","modelID":"glm-5.3-flash-free"}],"favorite":[],"variant":{"openrouter/minimax/minimax-m3.1-flash:free":"default","opencode/glm-5.3-flash-free":"high","opencode/deepseek-v4.1-flash-free":"max","openrouter/minimax/minimax-m3.1-flash":"high","vercel/poolside/laguna-s-2.1-free":"high","opencode/mimo-v2.6-flash-free":"default","openrouter/inception/mercury-3":"medium"}}
[0m
[0m$ [0mecho "=== opencode scratch ==="; ls -la /home/greenknight/.hermes/cache/scratch/opencode/ 2>/dev/null | head -40; echo "=== commandcode scratch ==="; ls -la /home/greenknight/.hermes/cache/scratch/commandcode/ 2>/dev/null | head -20
=== opencode scratch ===
total 128
drwxrwxr-x  2 greenknight greenknight   4096 Nov 26 20:10 .
drwx------ 26 greenknight greenknight 122880 Nov 27 16:42 ..
=== commandcode scratch ===
total 140
drwxrwxr-x  3 greenknight greenknight   4096 Nov 23 08:25 .
drwx------ 26 greenknight greenknight 122880 Nov 27 16:42 ..
drwxrwxr-x  2 greenknight greenknight  12288 Nov 27 15:07 shellout
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/z3-elms-timeline-v1 && echo "=== artifact shas & counts ==="; sha256sum chunk-log.csv z3-diff-census.md z3-matters-index.csv z3-reconciliation.csv build_z3.py fetch_z3.py; echo "samples:"; sha256sum samples/*.json | wc -l; echo "z3-details files:"; ls z3-details/ | wc -l; echo "chunk rows:"; python3 -c "import csv; print(len(list(csv.DictReader(open('chunk-log.csv')))))"; echo "=== frozen inputs re-verify ==="; cd /home/greenknight/ward44-model && sha256sum attribution/captures/e6e7-source-manifest.csv attribution/captures/e7-persons.json attribution/captures/e7-matters-filed.csv attribution/captures/z2-policy-probe/z2-probe-receipt.md attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md attribution/CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1.md; echo "e6 details count:"; ls attribution/captures/e6-details/*.json | wc -l
=== artifact shas & counts ===
3fc4e8e46daded249e8e35d93810db039649c92feda79224746082d66cd3bf1e  chunk-log.csv
82e88ec25d6429262c97434407bbb3a0706fa1383e0bbce05e4da2094a1fb321  z3-diff-census.md
463fec4830ac21e03d376647b8416e57f54f57484b6bc9a0e8c2fc3c577b94be  z3-matters-index.csv
1a890604300c6e90fc8eb8b65cb6c2b7857f8301cf2991272d839ecc21d1e21d  z3-reconciliation.csv
06f06dc3673bc8d97cd6ec28149d162f6f4ab7204f6ed6dbe44d723df89ab078  build_z3.py
efa60653adf3524e813c3f79ee176af5769f45f0e02d0bd5aadc923bce799ec5  fetch_z3.py
samples:
23
z3-details files:
0
chunk rows:
27
=== frozen inputs re-verify ===
a94264ee20f7fc7603bdd846e042ae08447f67fa19ae2bc398708272faa4e2d6  attribution/captures/e6e7-source-manifest.csv
f351b75f04780f5b4114f8d859d2f4c00ce9d57973c9c8da602af1a2c5316ba4  attribution/captures/e7-persons.json
b65c7cefd6f0b06e8d03c9c926528ac0635265ba58e833084d6cecab34eecfba  attribution/captures/e7-matters-filed.csv
beab63a2810ef6c715fd0f3fb8092ef50e08d85419da6709962be76fbe3d3edb  attribution/captures/z2-policy-probe/z2-probe-receipt.md
ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74  attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
602217668318be0eb37132f27c2e230bad61c620bfc53a429348a4efcd46acb8  attribution/CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1.md
e6 details count:
318
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import json,hashlib,os
c=json.load(open("attribution/captures/.e6e7-census.json"))
print("top keys",list(c.keys()))
pf=c.get("per_file")
if isinstance(pf,dict):
    print("per_file entries",len(pf))
    sample=list(pf.items())[:2]
    print("sample",sample)
    ok=bad=0
    for rel,sha in pf.items():
        path=os.path.join("attribution/captures",rel) if not os.path.isabs(rel) else rel
        if not os.path.exists(path):
            path=os.path.join("attribution/captures/e6-details",os.path.basename(rel))
        if os.path.exists(path) and hashlib.sha256(open(path,'rb').read()).hexdigest()==sha: ok+=1
        else: bad+=1
    print("rehash MATCH",ok,"MISMATCH",bad)
PY
top keys ['summary', 'per_file']
per_file entries 318
sample [('O2010-6657.json', '8d3b1dea919caf2f7d12c51108a169e0d60e7fecbffe1b429d6907ee93110429'), ('O2010-6664.json', 'e956148ee4c76520f949ab313943a802aa98d63814b3834e9a3cf7d71ef352a4')]
rehash MATCH 318 MISMATCH 0
[0m
[0m← [0mWrite attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import hashlib,csv,os
stage="attribution/captures/z3-elms-timeline-v1"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
files={
 "Z3-CENSUS":"z3-diff-census.md","Z3-INDEX":"z3-matters-index.csv",
 "Z3-RECON":"z3-reconciliation.csv","Z3-CHUNKLOG":"chunk-log.csv",
 "Z3-CLOSE":"close-Z3-elms-timeline.md","Z3-BUILD":"build_z3.py","Z3-FETCH":"fetch_z3.py",
}
for k,v in files.items(): print(k,sha(os.path.join(stage,v)))

close_sha=sha(os.path.join(stage,"close-Z3-elms-timeline.md"))
# ledger row
ledger_row = (
"## Attribution wave — Z3 ELMS timeline capture leg (2026-11-27)\n"
"- Seat Z3 — CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1; charge sha256 602217668318be0eb37132f27c2e230bad61c620bfc53a429348a4efcd46acb8 (sha16 pin 602217668318be0e verified FIRST ACTION). All frozen inputs sha-verified before first fetch and re-measured at close: 0 drift; e6-details 318 files with per_file map 318/318 re-hash MATCH; T13R pin ce477628… verified. Single host api.chicityclerkelms.chicago.gov; 0 foreign hosts; 0 attachment bytes.\n"
"- Lane/billing (observed from session metadata; no dispatch note supplied): OpenRouter lane via opencode CLI; model tencent/hy4-flash; flash tier; cap 150. NOT cmd/Command Code, NOT Nous, NOT Xiaomi — boilerplate not transcribed. Metering surface checked (Hermes usage ledger 4,101 records all nous/GLM; opencode state has no cost field): no usage.costUsd record for this lane/session → UNMEASURED-NO-METER declared, no estimate fabricated (TOKEN-COST-PINS pin 6). T1 turns ≈ 40/150 proj ≈ 46.\n"
"- DELIVERABLE: attribution/captures/z3-elms-timeline-v1/ — z3-diff-census.md (49 lines; sha 82e88ec2…fb321), z3-matters-index.csv (10,898 rows; sha 463fec48…b94be), z3-reconciliation.csv (23 rows; sha 1a890604…e21d), chunk-log.csv (27 rows; sha 3fc4e8e4…bf1e), 23 saved list-page samples, z3-details/ EMPTY (trigger 0, declared), build/fetch scripts, close sha %s. Seven Z3-* rows appended to wave-manifest.csv.\n"
"- FINDINGS (facts only): meta.count Lawson sponsor 367 / Tunney sponsor 5467 / Lawson filing 130 / Tunney filing 4934 (name-string pin 'Tunney, Thomas' confirmed; trailing-space displayName not used). Disk overlap 0/318 on all four → 100%% net-new. FA-null 97/367, 92/5467, 28/130, 26/4934; 11 Lawson FA-null rows at 90-Final; file-sponsor sets are full subsets of sponsor-membership. Co-sponsorship 0 (structural, disjoint tenures). filingSponsorId: 130/227/10 (Lawson sponsor), 4934/532/1 (Tunney sponsor); 137-vs-130 name/id divergence = 7 Lawson-named zero-GUID + 3 Johnson-named zero-GUID carried verbatim. ZONING classification structured 19 / title-only 35 / unclassified 10844. MATTER-KEY 5,827 distinct; 7 re-filing groups (survivor later recordNumber, superseded marked REFIL-OF); 0 malformed recordNumbers.\n"
"- BUDGET: computed need 266 (23 pages + 243 FA-null detail triggers) > 60 FIXED — SPLIT/breach DECLARED and carried, never hidden, never silently narrowed. Detail leg narrowed to 0 lawful fetches (index needs no actions[]/sponsors[]; FA-null rows carry EMPTY:FA-NULL-LIST-SIDE); list leg carried in full. Actual 27/60 (23 list pages + 4 close-time drift checks), 0 retries, 0 FAIL-OPEN. Close-time meta.count drift 0 on all four routes.\n"
"- ACCEPTANCE: determinism byte-identical (census/index/recon re-run 0 sha drift); bidirectional per-route index counts == meta.counts; every index row sourced to CL-xxx; every chunk-log filter names a pinned sponsor; zero-GUID verbatim; timeline anchor verbatim (650 rows where finalActionDate==introductionDate as published, not a default). Close: attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md — DONE-Z3.\n\n"
) % close_sha
with open("ledger.md","a") as f: f.write(ledger_row)

# wave-manifest rows
desc={
 "Z3-CENSUS":"diff census (meta.counts both routes, disk diff, FA-NULL, budget, co-sponsorship)",
 "Z3-INDEX":"matters index (10,898 route occurrences; MATTER-KEY dedup; timeline anchor)",
 "Z3-RECON":"bidirectional reconciliation (23 checks)",
 "Z3-CHUNKLOG":"fetch log (27 rows; single host; 0 retries/FAIL-OPEN)",
 "Z3-CLOSE":"seat close (route, censuses, budget, metering, marker DONE-Z3)",
 "Z3-BUILD":"python source (census/index/reconciliation builder)",
 "Z3-FETCH":"python source (single-host ELMS page fetcher)",
}
COLS="slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count".split(",")
with open("attribution/analysis/wave-manifest.csv","a",newline="") as f:
    w=csv.DictWriter(f,fieldnames=COLS)
    for k,v in files.items():
        n=1 if k in ("Z3-CLOSE","Z3-CENSUS","Z3-BUILD","Z3-FETCH") else {
            "Z3-INDEX":10898,"Z3-RECON":23,"Z3-CHUNKLOG":27}[k]
        w.writerow({"slice_id":k,"scope":"CAPTURE","dataset_id":"ATTR-Z3-ELMS-TIMELINE",
                    "endpoint":"","query_template":"","fields":desc[k],"chunk_count":1,
                    "captured_at":"2026-11-27","file":os.path.join(stage,v),"sha256":sha(os.path.join(stage,v)),
                    "row_count":n})
print("appended ledger + 7 wave-manifest rows")
PY
Z3-CENSUS 82e88ec25d6429262c97434407bbb3a0706fa1383e0bbce05e4da2094a1fb321
Z3-INDEX 463fec4830ac21e03d376647b8416e57f54f57484b6bc9a0e8c2fc3c577b94be
Z3-RECON 1a890604300c6e90fc8eb8b65cb6c2b7857f8301cf2991272d839ecc21d1e21d
Z3-CHUNKLOG 3fc4e8e46daded249e8e35d93810db039649c92feda79224746082d66cd3bf1e
Z3-CLOSE bad4bd4f155c840835e6f0c4c60f562fcc9ce1e2bab9a391b9907af4d1c917d8
Z3-BUILD 06f06dc3673bc8d97cd6ec28149d162f6f4ab7204f6ed6dbe44d723df89ab078
Z3-FETCH efa60653adf3524e813c3f79ee176af5769f45f0e02d0bd5aadc923bce799ec5
appended ledger + 7 wave-manifest rows
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== close last line ==="; tail -n 1 attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md; echo "=== ledger Z3 tail ==="; tail -n 8 ledger.md; echo "=== wave Z3 rows ==="; grep '^Z3-' attribution/analysis/wave-manifest.csv; echo "=== final determinism gate ==="; cd attribution/captures/z3-elms-timeline-v1 && python3 build_z3.py >/dev/null && sha256sum z3-diff-census.md z3-matters-index.csv z3-reconciliation.csv chunk-log.csv close-Z3-elms-timeline.md
=== close last line ===
DONE-Z3
=== ledger Z3 tail ===
## Attribution wave — Z3 ELMS timeline capture leg (2026-11-27)
- Seat Z3 — CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1; charge sha256 602217668318be0eb37132f27c2e230bad61c620bfc53a429348a4efcd46acb8 (sha16 pin 602217668318be0e verified FIRST ACTION). All frozen inputs sha-verified before first fetch and re-measured at close: 0 drift; e6-details 318 files with per_file map 318/318 re-hash MATCH; T13R pin ce477628… verified. Single host api.chicityclerkelms.chicago.gov; 0 foreign hosts; 0 attachment bytes.
- Lane/billing (observed from session metadata; no dispatch note supplied): OpenRouter lane via opencode CLI; model tencent/hy4-flash; flash tier; cap 150. NOT cmd/Command Code, NOT Nous, NOT Xiaomi — boilerplate not transcribed. Metering surface checked (Hermes usage ledger 4,101 records all nous/GLM; opencode state has no cost field): no usage.costUsd record for this lane/session → UNMEASURED-NO-METER declared, no estimate fabricated (TOKEN-COST-PINS pin 6). T1 turns ≈ 40/150 proj ≈ 46.
- DELIVERABLE: attribution/captures/z3-elms-timeline-v1/ — z3-diff-census.md (49 lines; sha 82e88ec2…fb321), z3-matters-index.csv (10,898 rows; sha 463fec48…b94be), z3-reconciliation.csv (23 rows; sha 1a890604…e21d), chunk-log.csv (27 rows; sha 3fc4e8e4…bf1e), 23 saved list-page samples, z3-details/ EMPTY (trigger 0, declared), build/fetch scripts, close sha bad4bd4f155c840835e6f0c4c60f562fcc9ce1e2bab9a391b9907af4d1c917d8. Seven Z3-* rows appended to wave-manifest.csv.
- FINDINGS (facts only): meta.count Lawson sponsor 367 / Tunney sponsor 5467 / Lawson filing 130 / Tunney filing 4934 (name-string pin 'Tunney, Thomas' confirmed; trailing-space displayName not used). Disk overlap 0/318 on all four → 100% net-new. FA-null 97/367, 92/5467, 28/130, 26/4934; 11 Lawson FA-null rows at 90-Final; file-sponsor sets are full subsets of sponsor-membership. Co-sponsorship 0 (structural, disjoint tenures). filingSponsorId: 130/227/10 (Lawson sponsor), 4934/532/1 (Tunney sponsor); 137-vs-130 name/id divergence = 7 Lawson-named zero-GUID + 3 Johnson-named zero-GUID carried verbatim. ZONING classification structured 19 / title-only 35 / unclassified 10844. MATTER-KEY 5,827 distinct; 7 re-filing groups (survivor later recordNumber, superseded marked REFIL-OF); 0 malformed recordNumbers.
- BUDGET: computed need 266 (23 pages + 243 FA-null detail triggers) > 60 FIXED — SPLIT/breach DECLARED and carried, never hidden, never silently narrowed. Detail leg narrowed to 0 lawful fetches (index needs no actions[]/sponsors[]; FA-null rows carry EMPTY:FA-NULL-LIST-SIDE); list leg carried in full. Actual 27/60 (23 list pages + 4 close-time drift checks), 0 retries, 0 FAIL-OPEN. Close-time meta.count drift 0 on all four routes.
- ACCEPTANCE: determinism byte-identical (census/index/recon re-run 0 sha drift); bidirectional per-route index counts == meta.counts; every index row sourced to CL-xxx; every chunk-log filter names a pinned sponsor; zero-GUID verbatim; timeline anchor verbatim (650 rows where finalActionDate==introductionDate as published, not a default). Close: attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md — DONE-Z3.

=== wave Z3 rows ===
Z3-CENSUS,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,"diff census (meta.counts both routes, disk diff, FA-NULL, budget, co-sponsorship)",1,2026-11-27,attribution/captures/z3-elms-timeline-v1/z3-diff-census.md,82e88ec25d6429262c97434407bbb3a0706fa1383e0bbce05e4da2094a1fb321,1
Z3-INDEX,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,"matters index (10,898 route occurrences; MATTER-KEY dedup; timeline anchor)",1,2026-11-27,attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv,463fec4830ac21e03d376647b8416e57f54f57484b6bc9a0e8c2fc3c577b94be,10898
Z3-RECON,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,bidirectional reconciliation (23 checks),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/z3-reconciliation.csv,1a890604300c6e90fc8eb8b65cb6c2b7857f8301cf2991272d839ecc21d1e21d,23
Z3-CHUNKLOG,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,fetch log (27 rows; single host; 0 retries/FAIL-OPEN),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/chunk-log.csv,3fc4e8e46daded249e8e35d93810db039649c92feda79224746082d66cd3bf1e,27
Z3-CLOSE,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,"seat close (route, censuses, budget, metering, marker DONE-Z3)",1,2026-11-27,attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md,bad4bd4f155c840835e6f0c4c60f562fcc9ce1e2bab9a391b9907af4d1c917d8,1
Z3-BUILD,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,python source (census/index/reconciliation builder),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/build_z3.py,06f06dc3673bc8d97cd6ec28149d162f6f4ab7204f6ed6dbe44d723df89ab078,1
Z3-FETCH,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,python source (single-host ELMS page fetcher),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/fetch_z3.py,efa60653adf3524e813c3f79ee176af5769f45f0e02d0bd5aadc923bce799ec5,1
=== final determinism gate ===
82e88ec25d6429262c97434407bbb3a0706fa1383e0bbce05e4da2094a1fb321  z3-diff-census.md
463fec4830ac21e03d376647b8416e57f54f57484b6bc9a0e8c2fc3c577b94be  z3-matters-index.csv
1a890604300c6e90fc8eb8b65cb6c2b7857f8301cf2991272d839ecc21d1e21d  z3-reconciliation.csv
3fc4e8e46daded249e8e35d93810db039649c92feda79224746082d66cd3bf1e  chunk-log.csv
bad4bd4f155c840835e6f0c4c60f562fcc9ce1e2bab9a391b9907af4d1c917d8  close-Z3-elms-timeline.md
[0m
[0m# [0mTodos
[✓] Verify charge sha16/sha256 and frozen input shas (FIRST ACTION)
[✓] Inspect frozen inputs, census map, disk surfaces, and stage skeleton conventions
[✓] Build z3-diff-census.md before detail fetches (list meta.counts both routes, net-new, FA-NULL, budget, co-sponsorship)
[✓] Fetch ELMS list pages under FETCH LAW, log chunks, build index + details
[✓] Write z3-matters-index.csv, z3-details/, z3-reconciliation.csv
[✓] Write close skeleton first, then chunk-log sha, metering/costUsd, marker last
[✓] Append ledger.md row and wave-manifest rows; verify determinism
[0m
DONE-Z3
