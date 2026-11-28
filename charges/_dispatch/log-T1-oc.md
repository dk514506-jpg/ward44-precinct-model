[0m
> build · tencent/hy4-flash
[0m
[0m$ [0msha256sum /home/greenknight/ward44-model/attribution/CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1.md
025c33ba81835b70da24903e907af0084e72f822f9264db846338eeaa7f0919f  /home/greenknight/ward44-model/attribution/CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1.md
[0m
SHA pin matches. Reading the full charge contract now.
[0m→ [0mRead attribution/CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1.md
Charge sha verified. Now verifying all frozen-input shas FIRST and exploring the stage/repo structure.
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== stage dir ===" && ls -la attribution/captures/transit-v1/ 2>&1 || echo "STAGE DIR MISSING" && echo "=== attribution dir ===" && ls -la attribution/ && echo "=== top level ===" && ls -la
=== stage dir ===
ls: cannot access 'attribution/captures/transit-v1/': No such file or directory
STAGE DIR MISSING
=== attribution dir ===
total 5128
drwxrwxr-x  9 greenknight greenknight   16384 Nov 27 17:26 .
drwxrwxr-x 17 greenknight greenknight    4096 Nov 27 15:44 ..
drwxrwxr-x 33 greenknight greenknight   12288 Nov 27 17:33 analysis
drwxrwxr-x  2 greenknight greenknight    4096 Nov 24 17:57 behavior
drwxrwxr-x 18 greenknight greenknight   20480 Nov 27 18:28 captures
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
=== top level ===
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
drwxrwxr-x   8 greenknight greenknight  4096 Nov 27 18:36 .git
-rw-rw-r--   1 greenknight greenknight  5885 Nov 23 16:04 HANDOFF-2026-11-23-WARD44-MODEL.md
-rw-rw-r--   1 greenknight greenknight  6423 Nov 24 13:41 HANDOFF-2026-11-24-DOSSIER-2E.md
-rw-rw-r--   1 greenknight greenknight  3951 Nov 27 11:35 .hermes-cache-scratch-OPEN-CHARGES-view.md
-rw-rw-r--   1 greenknight greenknight  5272 Nov 24 19:06 JOURNAL-2026-11-25-ATTRIBUTION-WAVE.md
-rw-rw-r--   1 greenknight greenknight 82071 Nov 27 18:35 ledger.md
drwxrwxr-x   2 greenknight greenknight 20480 Nov 26 23:41 logs
drwxrwxr-x   2 greenknight greenknight  4096 Nov 23 14:47 manifests
drwxrwxr-x   2 greenknight greenknight 12288 Nov 23 15:25 maps
-rw-rw-r--   1 greenknight greenknight 14006 Nov 25 16:08 PROGRESS-2026-11-25-ATTRIBUTION-WAVE.md
drwxrwxr-x  11 greenknight greenknight  4096 Nov 23 15:14 raw
drwxrwxr-x  10 greenknight greenknight  4096 Nov 23 10:22 scratch-quarantine-S1S2
drwxrwxr-x   2 greenknight greenknight  4096 Nov 23 15:18 tables
drwxrwxr-x   6 greenknight greenknight  4096 Nov 23 10:22 verified
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== FROZEN INPUT 1 ===" && sha256sum verified/stage-1/M4-ward44-boundary.geojson 2>&1 && echo "=== FROZEN INPUT 2 ===" && sha256sum attribution/analysis/n2-corridor/n2-corridor-axis.csv 2>&1 && echo "=== FROZEN INPUT 3 ===" && sha256sum raw/stage-8/P1-parcels-2021-ward.geojson 2>&1
=== FROZEN INPUT 1 ===
cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56  verified/stage-1/M4-ward44-boundary.geojson
=== FROZEN INPUT 2 ===
bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79  attribution/analysis/n2-corridor/n2-corridor-axis.csv
=== FROZEN INPUT 3 ===
ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74  raw/stage-8/P1-parcels-2021-ward.geojson
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== axis csv head ===" && sed -n '1,6p' attribution/analysis/n2-corridor/n2-corridor-axis.csv && echo "=== axis line count ===" && wc -l attribution/analysis/n2-corridor/n2-corridor-axis.csv && echo "=== w44_transit_points sha + head ===" && sha256sum tables/w44_transit_points.csv 2>&1 && sed -n '1,4p' tables/w44_transit_points.csv 2>&1 && echo "=== T2 rail stations sha + head ===" && sha256sum raw/stage-7c/T2-rail-stations.json 2>&1 && sed -n '1,40p' raw/stage-7c/T2-rail-stations.json 2>&1
=== axis csv head ===
# [SS] caveat: corridor classes derive from the 2026 stage-8 situs snapshot (parcel-addresses-stage8.csv); year-of-address is not asserted, so a class reflects today's address, not necessarily the address at deed/permit/onset year.
pin10,class,street,address
1420104001,CORRIDOR-COMMERCIAL,CLARK ST,3941 N CLARK ST
1420104002,CORRIDOR-COMMERCIAL,CLARK ST,3931 N CLARK ST
1420104003,CORRIDOR-COMMERCIAL,CLARK ST,3921 N CLARK ST
1420104004,CORRIDOR-COMMERCIAL,CLARK ST,3901 N CLARK ST
=== axis line count ===
5135 attribution/analysis/n2-corridor/n2-corridor-axis.csv
=== w44_transit_points sha + head ===
9232082a64470c42acef695e13eab10a66ee315bf6da028e753d384437de0af3  tables/w44_transit_points.csv
osm_id,type,name,lines_served,lat,lon,in_ward
2975990736,bus,3930 N Clark,,41.9534173,-87.6616166,False
4476275262,bus,4225 N Sheridan,,41.9596668,-87.6545956,False
4476275251,bus,4242 N Sheridan,,41.9596948,-87.6547774,False
=== T2 rail stations sha + head ===
f7786ee7e9d0dbde8e7a2c21588046f7a3d7a42c52ab518a60c03366b106babe  raw/stage-7c/T2-rail-stations.json
{
  "version": 0.6,
  "generator": "Overpass API 0.7.62.11 87bfad18",
  "osm3s": {
    "timestamp_osm_base": "2026-11-23T17:38:26Z",
    "copyright": "The data included in this document is from www.openstreetmap.org. The data is made available under ODbL."
  },
  "elements": [

{
  "type": "node",
  "id": 252643632,
  "lat": 41.9538893,
  "lon": -87.6552485,
  "tags": {
    "addr:city": "Chicago",
    "addr:housenumber": "3940",
    "addr:postcode": "60613",
    "addr:state": "IL",
    "addr:street": "North Sheridan Road",
    "addr:street:name": "Sheridan",
    "addr:street:prefix": "North",
    "addr:street:type": "Road",
    "chicago:building_id": "843356",
    "name": "Sheridan",
    "network": "CTA",
    "network:wikidata": "Q117309",
    "opening_hours": "24/7",
    "operator": "Chicago Transit Authority",
    "platforms": "2",
    "public_transport": "station",
    "railway": "station",
    "station": "subway",
    "subway": "yes",
    "website": "https://www.transitchicago.com/station/sher/",
    "wheelchair": "no",
    "wikidata": "Q3481922",
    "wikipedia": "en:Sheridan station (CTA)"
  }
},
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== captures dirs ===" && ls attribution/captures/ && echo "=== manifests ===" && ls manifests/ && echo "=== tables ===" && ls tables/ && echo "=== look for chunk-log examples ===" && find attribution/captures -name 'chunk-log.csv' 2>/dev/null | head -20 && echo "=== look for close files ===" && find attribution/captures -name 'close-*.md' 2>/dev/null | head -20
=== captures dirs ===
assessor-parcel-addresses-v1
building-footprints-v1
CHARGE-ATTR-CAP-D2-EXTRACT-v1.md
CHARGE-ATTR-CAP-E11-FEEDS-v1.md
CHARGE-ATTR-CAP-E13E14-CHAR-v1.md
CHARGE-ATTR-CAP-E15-VIOLATIONS-v1.md
CHARGE-ATTR-CAP-E1-MAILING-v1.md
CHARGE-ATTR-CAP-E1-MAILING-v2.md
CHARGE-ATTR-CAP-E2-LOBBYIST-v1.md
CHARGE-ATTR-CAP-E3-LICENSES-v1.md
CHARGE-ATTR-CAP-E5-PERMITS-v1.md
CHARGE-ATTR-CAP-E6E7-ELMS-v1.md
CHARGE-ATTR-CAP-E8-CRS-TOPCLUSTERS-v1.md
CHARGE-ATTR-CAP-GEOCACHE-v1.md
CHARGE-ATTR-CAP-ISBE-FINANCE-v1.md
CHARGE-ATTR-CAP-LOB-CLIENTS-v1.md
CHARGE-ATTR-CAP-TIF-PDFS-v1.md
crs-deeds-corridor-baseline-v1
crs-deeds-wrecking-v1
crs-source-manifest.csv
crs-topclusters
crs-topclusters-close.md
crs-topclusters-summary.csv
e11-blockclub-feed.xml
e11-close.md
e11-connectcre-feed.xml
e11-feed-entries.csv
e11-source-manifest.csv
e11-suntimes-feed.xml
e13e14-chunk-log.csv
e13e14-close.md
e13e14-source-manifest.csv
e13-reschar-ward-universe.csv
e14-commval-ward-universe.csv
e15-close.md
e15-ordinance-violations-ward44.csv
e15-source-manifest.csv
e1-chunk-log.csv
e1-close.md
e1-mailing-address-supplement.csv
e1-source-manifest.csv
e2-close.md
e2-lobbyist-contributions.csv
e2-source-manifest.csv
e3-business-licenses-ward44.csv
e3-close.md
e3-source-manifest.csv
e5-close.md
e5-permits-ward44.csv
e5-source-manifest.csv
e6-attachment-links.csv
e6-details
e6e7-close.md
e6e7-source-manifest.csv
e6-redev-agreements.csv
e6-redev-agreements-list.json
e7-bodies.json
e7-matters-filed.csv
e7-matters-filed.json
e7-matters-sponsored.csv
e7-matters-sponsored.json
e7-persons.json
e7-zoning-docket.csv
e7-zoning-docket.json
geocache-close.md
geocache-cluster-addresses.csv
geocache-source-manifest.csv
geocache-unmatched.csv
isbe-close.md
isbe-committee-roster.csv
isbe-county-permits-v2
isbe-d2-18257-contributors.csv
isbe-d2-38699-contributors.csv
isbe-d2-close.md
isbe-d2-extract-census.csv
isbe-d2-receipts-v2
isbe-d2-text
isbe-filing-index.csv
isbe-filings
isbe-source-manifest.csv
lob-clients-close.md
lob-clients-full.csv
lob-clients-source-manifest.csv
parcel-geometry-v1
tif-pdfs
tif-pdfs-close.md
tif-pdfs-pins.csv
tifpdfs-source-manifest.csv
tif-pdfs-text
z2-policy-probe
z3-elms-timeline-v1
zoning-v1
=== manifests ===
stage-1b-manifest.md
stage-1-manifest.md
stage-2b-manifest.md
stage-2c-manifest.md
stage-2d-manifest.md
stage-2-manifest.md
stage-4-manifest.md
stage-5-manifest.md
stage-7b-manifest.md
stage-7c-manifest.md
stage-7-manifest.md
stage-8-manifest.md
=== tables ===
acs_2024_blockgroups.csv
bch_2024_citywide.csv
bch_2024_precincts.csv
bch_2024_w44_post.csv
class_translation.csv
crosswalk_legacy_to_2023.csv
referenda_2026_precincts.csv
referenda_2026_wide.csv
schoolboard_2026_precincts.csv
swing_bch_to_surcharge.csv
turnout_2026_precincts.csv
w44_acs_precincts.csv
w44_factions.csv
w44_institutions.csv
w44_parcels_stage8.csv
w44_precinct_master.csv
w44_schoolboard_4a_precincts.csv
w44_signals_precincts.csv
w44_support_map3.csv
w44_transit_points.csv
=== look for chunk-log examples ===
attribution/captures/z3-elms-timeline-v1/chunk-log.csv
attribution/captures/isbe-county-permits-v2/chunk-log.csv
attribution/captures/parcel-geometry-v1/chunk-log.csv
attribution/captures/zoning-v1/chunk-log.csv
attribution/captures/building-footprints-v1/chunk-log.csv
attribution/captures/crs-deeds-corridor-baseline-v1/chunk-log.csv
attribution/captures/assessor-parcel-addresses-v1/chunk-log.csv
attribution/captures/z2-policy-probe/chunk-log.csv
attribution/captures/isbe-d2-receipts-v2/chunk-log.csv
attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv
=== look for close files ===
attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md
attribution/captures/isbe-county-permits-v2/close-t13A-capture.md
attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
attribution/captures/zoning-v1/close-Z1-zoning.md
attribution/captures/building-footprints-v1/close-B1-building-footprints.md
attribution/captures/crs-deeds-corridor-baseline-v1/close-N3-baseline.md
attribution/captures/isbe-d2-receipts-v2/close-sgA-capture.md
attribution/captures/crs-deeds-wrecking-v1/close-T13D-deeds.md
[0m
All frozen inputs match. Now understanding repo conventions and the frozen-input data before building anything.
All frozen inputs verified. Checking Python geo libraries and key artifact formats.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== T2 station names ===" && python3 -c "
import json
d=json.load(open('raw/stage-7c/T2-rail-stations.json'))
for e in d['elements']:
    t=e.get('tags',{})
    print(e.get('type'), e.get('id'), repr(t.get('name')), t.get('railway'), e.get('lat'), e.get('lon'))
" && echo "=== transit points rail rows ===" && python3 -c "
import csv
for r in csv.DictReader(open('tables/w44_transit_points.csv')):
    if 'rail' in r['type'].lower() or 'subway' in r['type'].lower() or r['lines_served']:
        print(r)
"
=== T2 station names ===
node 252643632 'Sheridan' station 41.9538893 -87.6552485
node 252683058 'Addison' station 41.9475136 -87.6536254
node 252683064 'Belmont' station 41.9397786 -87.653334
node 389151453 'Fullerton' station 41.9251961 -87.6528026
node 734512771 'Wilson' station 41.9647782 -87.6579209
node 734512775 'Lawrence' station 41.9693473 -87.6584674
node 7758320417 'Southport' station 41.9438271 -87.6636284
node 7758320418 'Wellington' station 41.9364321 -87.6532711
node 7758320419 'Diversey' station 41.9325905 -87.6531259
=== transit points rail rows ===
{'osm_id': '252683058', 'type': 'rail', 'name': 'Addison', 'lines_served': '', 'lat': '41.9475136', 'lon': '-87.6536254', 'in_ward': 'True'}
{'osm_id': '252683064', 'type': 'rail', 'name': 'Belmont', 'lines_served': '', 'lat': '41.9397786', 'lon': '-87.653334', 'in_ward': 'True'}
{'osm_id': '7758320419', 'type': 'rail', 'name': 'Diversey', 'lines_served': '', 'lat': '41.9325905', 'lon': '-87.6531259', 'in_ward': 'False'}
{'osm_id': '389151453', 'type': 'rail', 'name': 'Fullerton', 'lines_served': '', 'lat': '41.9251961', 'lon': '-87.6528026', 'in_ward': 'False'}
{'osm_id': '734512775', 'type': 'rail', 'name': 'Lawrence', 'lines_served': '', 'lat': '41.9693473', 'lon': '-87.6584674', 'in_ward': 'False'}
{'osm_id': '252643632', 'type': 'rail', 'name': 'Sheridan', 'lines_served': '', 'lat': '41.9538893', 'lon': '-87.6552485', 'in_ward': 'False'}
{'osm_id': '7758320417', 'type': 'rail', 'name': 'Southport', 'lines_served': '', 'lat': '41.9438271', 'lon': '-87.6636284', 'in_ward': 'True'}
{'osm_id': '7758320418', 'type': 'rail', 'name': 'Wellington', 'lines_served': '', 'lat': '41.9364321', 'lon': '-87.6532711', 'in_ward': 'True'}
{'osm_id': '734512771', 'type': 'rail', 'name': 'Wilson', 'lines_served': '', 'lat': '41.9647782', 'lon': '-87.6579209', 'in_ward': 'False'}
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 -c "
import sys
print('python', sys.version)
for m in ['shapely','pyproj','geopandas','fiona','numpy','pandas']:
    try:
        mod=__import__(m)
        print(m, getattr(mod,'__version__','?'))
    except Exception as e:
        print(m, 'MISSING', str(e)[:80])
"
python 3.13.13 | packaged by Anaconda, Inc. | (main, Apr 14 2026, 06:19:41) [GCC 14.3.0]
shapely 2.2.0
pyproj 3.8.0
geopandas 1.2.0
fiona MISSING No module named 'fiona'
numpy 2.5.1
pandas 2.3.3
[0m
Geo libs available. Now reading conventions (ledger tail, wave-manifest, a prior close + chunk-log) and testing reachability to the pinned portalhost.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== ledger tail ===" && tail -n 25 ledger.md && echo "=== wave-manifest search ===" && grep -ril "wave-manifest" . --include=*.md --include=*.csv 2>/dev/null | head -20 && echo "=== z3 chunk-log ===" && cat attribution/captures/z3-elms-timeline-v1/chunk-log.csv && echo "=== z3 close head ===" && sed -n '1,60p' attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md
=== ledger tail ===
- FINDINGS (facts only): 6-cell census (TRUE 23/8/2, FALSE 5621/80/93) = 5,827 MATTER-KEY each once; filter delta sponsor 5,827 / filing 5,062; 9 REFIL-OF rows in 7 groups reported separately. Classifier reproduction: structured 19 route/12 MK any-row/11 survivor; title-only 35 route/22 MK; 54 route/34 any-row/33 survivor; delta 19-vs-35 visible. Zoning ENACTED 23 MK (Tunney 9 / Lawson 14), 6 cross filing-year→FA-year, anchored on FA year; CL2011-2359 FA-before-intro anomaly carried verbatim. 11+1 drift: 94 MK FA-null+90-Final (122 route occ: Lawson sponsor 11, Tunney sponsor 83, Lawson filing 11, Tunney filing 17; 3 zoning TRUE) + 1 MK R2023-773 FA-present+5-Council (the '+1'); 88 PENDING MK excluded from enacted series. T13M bands 2006-08 130/512 and 2012-15 148/512 cited as context counts only. Pre-2010 HANSEN 1990-2002 EMPTY:PRE-ELMS-GAP and TUNNEY 2003-2010 EMPTY:PRE-2011-ELMS-TUNNEY, journal leg named, never interpolated.
- ACCEPTANCE: conservation (5,827 = 5,827 = 5,827, 6 cells populated, 0 silent/double matter); classifier reproduction exact with structured/title-only separate; anchor discipline (0 ENACTED FA-null, 0 PENDING FA-present, 0 introductionDate substitution); determinism byte-identical re-build (3 CSVs, 0 sha drift); zero network fetches. NON-GOALS upheld: no direction mining, no corridor join, no narrative memo, no causal zoning→demolition claim; R-B3 facts only. Close: attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md — DONE-Z4.

## Attribution wave — N4 parcel-geometry capture leg (2026-11-27) — DONE-N4
- Seat N4 — CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1; charge sha256 fb7c84d7010a2629a4e6a39dd5ace1788ee60f73440312dff856209ea593d39f (sha16 pin fb7c84d7010a2629 verified FIRST ACTION). All 6 frozen inputs + P1 parent + M2 dependency sha-verified at gate and re-measured at close (9/9 sha256sum -c OK). P1 reuse route resolved; ZERO network fetches (no fetch/search tool event; only host string is the inert datacatalog.cookcountyil.gov / 77tz-riq7 provenance citation).
- Lane/billing (verbatim from brief): opencode lane → OpenRouter (tencent/hy4-flash; the GOAT plan is out of credits — principal-directed lane switch 2026-11-27). Not cmd, not Nous, not Xiaomi. Session ses_de0a40b94ffexI1C4cSpLhex7D persisted; `usage.costUsd` $0.012201266 measured from opencode session DB `session.cost` at close-authoring time (tokens in 83,255 / out 14,158 / reasoning 16,590 / cache read 3,311,498). Cap 150; `T1 turns≈34/150 proj≈38` seat-observed (opencode lane has no cmd T1 counter — declared approximation). Write-first probe + close skeleton, marker last, batched checks.
- DELIVERABLE: `attribution/captures/parcel-geometry-v1/` — n4-source-probe.md (sha 3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26, written first, byte-stable), n4-parcels-ward44.geojson (5,230 features / 5,137 PIN10; sha 2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2), n4-taxpin-vs-physical.csv (5,137 rows; sha f4dc9147f288327bb0f08fc4ea42f8c327ae89a6fb6a6f03fd949b9d5f1c40ec), n4-tieback-collapse.csv (57 member rows; sha a110355a789ae027c9d3a65e1c36bc5d3d0f1ffdf5f7e4591df1c5a4815d0d5a), n4-physical-parcels-by-precinct.csv (21 rows; sha 188f80a19d2caf5511190d75f5c989d1b4d3791f0f2b3e1a5d87846881619393), chunk-log.csv (1 NON-FETCH row, 0 fetches; sha 40e9d3bc9efa84df6920b79cc5c96531ba25272a1e1f857a0f7125e48d3dc294), build/verify scripts, close. Nine N4-* rows appended to wave-manifest.csv.
- FINDINGS (facts only): rep-point-within-M4 topology rule yields 5,230 features / 5,137 PIN10 (centroid alt 5,229 and intersect alt 5,234/5,139 declared-forbidden, not substituted); area_m2 in EPSG:6454 only. Join census: axis 5,133 / geometry 5,137 / address 5,133; axis−geometry ∅; geometry−address = 4 aggregate 99xx pins (1420999001 with 24 polygons, 1421999001, 1428999001, 1429999001) named with reason; 17 malformed PIN14 flagged; 4,082 single-unit / 1,051 multi-unit PIN10 (max 654 units on 1428207004); 49 multi-part PIN10 / 142 polygons. SHARED-ROOM dedup = e13 tieback_key_pin shared by ≥2 axis PIN10, latest-year snapshot, 0 key conflicts: 28 multi-pin keys / 57 member PIN10 / reduction 29 → physical total 5,104; enumerated pin-by-pin; geometry-identity dedup forbidden (33 false-merge groups / 74 pins, misses 49 multi-part). Per-precinct on M2 base: physical sums 5,104, M2 tax sums 5,133, residual −29 = collapse; 26 straddler features / 17 PIN10 assigned by rep point; M1→M2 reassignment 98 features / 83 PIN10 on its own line (44008→44004 61/61, 44004→44008 37/22); t13 5,144 = M1 partition sum, cited not anchored.
- ACCEPTANCE: two full builds byte-identical (4 derived shas, 0 drift); independent verifier INDEPENDENT-PASS CLEAN (0 failures) over census/area/join/collapse/conservation; probe byte-stable; parents byte-unchanged; 0 fetches/0 foreign hosts; R-B3 facts only; no corridor re-cut, no footprint capture, no historical fabric. Close: attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md — DONE-N4.


## Attribution wave — B1 building-footprints capture + attribution (2026-11-27) — DONE-B1
- Seat B1 — CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1; charge sha256 8dd5149d1f0f0fb8a7fbc1b958cc470358e54ac0764f41d69969c1e1b1bfeb8a (sha16 pin 8dd5149d1f0f0fb8 verified FIRST ACTION). All 3 frozen inputs (M4 cccea265…, axis bd462753…, e13 84c6c79b…) sha-verified at gate and re-measured at close: 0 drift; N4 dependency GATED (parcel-geometry close + geojson + chunk-log + area_m2) verified byte-unchanged, 7/7 sha256sum -c OK. 
- Lane/billing (verbatim from brief): cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de093084bffeIG6IdG4yCHOuYw persisted; usage.costUsd 0.0130989085 measured (session.cost, opencode DB, close-authoring snapshot; co-measured tokens in 99,040 / out 16,673 / reasoning 19,392 / cache_read 3,043,584; DB model field tencent/hy4-flash recorded, brief lane line kept verbatim). Cap 120; T1 turns≈40/120 proj≈46 seat-observed approximation (opencode lane exposes no cmd T1 counter). Write-first probe + close skeleton, marker last, batched shells, index-first reads.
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
=== wave-manifest search ===
./attribution/CHARGE-ATTR-T13-DEMOLITION-v1.md
./attribution/CHARGE-ATTR-TIER1-WAVE-v1.md
./attribution/CHARGE-ATTR-T13F-FOLD-v1.md
./attribution/CHARGE-ATTR-T13N-OWNERSHIP-v1.md
./attribution/CHARGE-ATTR-CLARK3839-SERVICETODONATION-v1.md
./attribution/CHARGE-ATTR-TIER2-WAVE-v1.md
./attribution/CHARGE-ATTR-BLUERAVEN-v1.md
./attribution/captures/isbe-county-permits-v2/close-t13A-capture.md
./attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
./attribution/captures/zoning-v1/close-Z1-zoning.md
./attribution/captures/crs-deeds-corridor-baseline-v1/close-N3-baseline.md
./attribution/captures/crs-deeds-wrecking-v1/close-T13D-deeds.md
./attribution/CHARGE-ATTR-T13G-ASOFSITUS-v1.md
./attribution/notes/THREADS-MEMO-2026-11-25.md
./attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
./attribution/memos/close-t13M-memo.md
./attribution/CHARGE-ATTR-Z2-PROBE-POLICY-TIMELINE-v1.md
./attribution/CHARGE-ATTR-SERVICETOGIVE-SWEEP-v1.md
./attribution/TOKEN-COST-PINS.md
./attribution/reviews/verdict-T13DQ.md
=== z3 chunk-log ===
url,purpose,status,bytes,sha256_of_saved_sample
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=0&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Lawson%2C+Bennett+R.%27%29+and+introductionDate+ge+2023-05-23T00%3A00%3A00Z+and+introductionDate+le+2026-12-31T23%3A59%3A59Z,Z3-LAWSON-SPONSOR-MEMBERSHIP-p1,FETCHED,414818,b3959042983d83bf3e3aea7d7627c06308930671572584f1c9ef66fa93506ce2
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=0&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Tunney%2C+Thomas%27%29+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1,FETCHED,626553,71bdcc7d4d0b2173c0a8d996caaf0f86adcf08424a4e96097a05cf4c272e48b1
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=500&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Tunney%2C+Thomas%27%29+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p2,FETCHED,621282,3cdebcbbe7b40664262948d3787bb9a2eb1a3561976ed320f1c37d919715e998
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=1000&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Tunney%2C+Thomas%27%29+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p3,FETCHED,621842,e25805a63186f4eb666e5566d3301e4ea17c8770419d4eec9c4302d670197716
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=1500&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Tunney%2C+Thomas%27%29+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p4,FETCHED,622096,ad5b3efcd9c5624401b528cfe853473e8e28803c199f6665209d6f4466a842a2
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=2000&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Tunney%2C+Thomas%27%29+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p5,FETCHED,612168,ac4a6265a82b446ceb62742aba57044003f6ab1257e32a3042631db0c1147b73
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=2500&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Tunney%2C+Thomas%27%29+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p6,FETCHED,621654,dfc8f91715be928b8530a327e6febfac7270ee6ae9636e71d7dd9b6cd604ae50
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=3000&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Tunney%2C+Thomas%27%29+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p7,FETCHED,609387,db979ab7f8c80b33728e86f34088b223e31bc7a9392a7918a26f44b817aab58f
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=3500&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Tunney%2C+Thomas%27%29+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p8,FETCHED,614071,61dad386074759464df5eac2f60f4e80eee783cb3ac930dee10a7a342905c7bf
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=4000&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Tunney%2C+Thomas%27%29+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p9,FETCHED,606276,64461166ce4986a79931f9891dae9d48ad89037e53d6a358697b423437c737ae
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=4500&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Tunney%2C+Thomas%27%29+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p10,FETCHED,613454,9cb853adf7b004db18fc81e8236b743cc820ec606b3a8e5652fd8cfce264e349
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=5000&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Tunney%2C+Thomas%27%29+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1-p11,FETCHED,576236,9ed11cf086bbbe5958e8f7feb630f85c736157216e035816f02fe442924a73d4
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=0&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%271628D550-6CF3-ED11-A7C6-001DD804FC2B%27+and+introductionDate+ge+2023-05-23T00%3A00%3A00Z+and+introductionDate+le+2026-12-31T23%3A59%3A59Z,Z3-LAWSON-FILING-SPONSOR-p1,FETCHED,146352,9ceea15956917dbb88f4d5cde2266eb49ebcfdf0fe8553fa636942ed36955d15
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=0&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%27F4014176-F888-EC11-8D20-001DD804FD38%27+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-FILING-SPONSOR-p1,FETCHED,623371,0d0cda5d7d8c8b046b12b5ebd94ecd3594dbe786ce8895f336db4f597e4f23b3
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=500&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%27F4014176-F888-EC11-8D20-001DD804FD38%27+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-FILING-SPONSOR-p1-p2,FETCHED,619169,864149fa73f6973170bd18b68caf29bcd39c3823fd66989778559749d04abac8
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=1000&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%27F4014176-F888-EC11-8D20-001DD804FD38%27+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-FILING-SPONSOR-p1-p3,FETCHED,619956,c3b21f767712e8a9c1f8953c7150e48cc9a45df740bbea4f0a3788edea74d2bc
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=1500&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%27F4014176-F888-EC11-8D20-001DD804FD38%27+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-FILING-SPONSOR-p1-p4,FETCHED,615269,03098a1c66527ab30237bea426a17ba8c449cf8e4af74eced5b714f347677210
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=2000&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%27F4014176-F888-EC11-8D20-001DD804FD38%27+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-FILING-SPONSOR-p1-p5,FETCHED,612738,f2342135a3433e94850bccc071ccffad3258777948c63df02160152e1206a7fe
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=2500&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%27F4014176-F888-EC11-8D20-001DD804FD38%27+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-FILING-SPONSOR-p1-p6,FETCHED,614095,2519fb256f6ed488d1f10ae4ac058b47cdf8276e8ce13f6d91a9f0e4c4ddfbad
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=3000&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%27F4014176-F888-EC11-8D20-001DD804FD38%27+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-FILING-SPONSOR-p1-p7,FETCHED,610057,86dc6344eb66397df57b5a144f61454fbb38d4b6ec8262e6620658cd6999f67d
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=3500&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%27F4014176-F888-EC11-8D20-001DD804FD38%27+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-FILING-SPONSOR-p1-p8,FETCHED,604669,634a0e860de893dc12a7084f5adbe4739c5e2bd3d325ecaf5a35bd437fa8d7fd
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=4000&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%27F4014176-F888-EC11-8D20-001DD804FD38%27+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-FILING-SPONSOR-p1-p9,FETCHED,612457,44b612d695c8d4f3042d4f143ccc9149190d7d589521e403a1e79855abaf30f3
https://api.chicityclerkelms.chicago.gov/matter?top=500&skip=4500&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%27F4014176-F888-EC11-8D20-001DD804FD38%27+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-TUNNEY-FILING-SPONSOR-p1-p10,FETCHED,534997,33f6ddbfb0680c339c00a2c7d82453a37cdc8242cef2dbec222a82429275cda9
https://api.chicityclerkelms.chicago.gov/matter?top=1&skip=0&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Lawson%2C+Bennett+R.%27%29+and+introductionDate+ge+2023-05-23T00%3A00%3A00Z+and+introductionDate+le+2026-12-31T23%3A59%3A59Z,Z3-DRIFT-LAWSON-SPONSOR,FETCHED,1282,"f8bbff1a7801325e6f761c900105d1ef22a25ef406ec6f27c4574269dee1fec0 (count-only, not saved)"
https://api.chicityclerkelms.chicago.gov/matter?top=1&skip=0&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=sponsors%2Fany%28s%3A+s%2FsponsorName+eq+%27Tunney%2C+Thomas%27%29+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-DRIFT-TUNNEY-SPONSOR,FETCHED,1326,"7650234ed679aab01bf945889b8eb7746a94886be806e62f1c4539314a9abf2a (count-only, not saved)"
https://api.chicityclerkelms.chicago.gov/matter?top=1&skip=0&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%271628D550-6CF3-ED11-A7C6-001DD804FC2B%27+and+introductionDate+ge+2023-05-23T00%3A00%3A00Z+and+introductionDate+le+2026-12-31T23%3A59%3A59Z,Z3-DRIFT-LAWSON-FILING,FETCHED,1282,"1eac4542eea1c0f5f71186e2db7c7b0fe85337919a1bdc9993eb66f58a1d846b (count-only, not saved)"
https://api.chicityclerkelms.chicago.gov/matter?top=1&skip=0&%24select=recordNumber%2CfileYear%2Cstatus%2CsubStatus%2CfilingSponsor%2CfilingSponsorId%2CintroductionDate%2CfinalActionDate%2CshortTitle%2Ctitle%2CmatterCategory%2CcontrollingBody%2Ctype%2ClegacyRecordNumber%2CfilingOffice&filter=filingSponsorId+eq+%27F4014176-F888-EC11-8D20-001DD804FD38%27+and+introductionDate+ge+2003-01-01T00%3A00%3A00Z+and+introductionDate+le+2023-05-15T23%3A59%3A59Z,Z3-DRIFT-TUNNEY-FILING,FETCHED,1351,"7e95c9e83e16d9061a873e2ee439a2bca4f84ea1dfca56233b14ccecbf6e1436 (count-only, not saved)"
=== z3 close head ===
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
[0m
[0m% [0mWebFetch https://data.cityofchicago.org/api/views/metadata/v1.json
The portal metadata was captured (huge). Rather than re-fetch, I'll search the saved bytes locally for the CTA rail datasets.
[0m✱ [0mGrep "CTA.*(Rail|L|Station|Elevated)|(Rail|Station).*CTA|cta-rail|CTA - "[90m in /home/greenknight/.local/share/opencode/tool-output/tool_21f9c3e9c001XW1BUZ7kKrJO20 · 57 matches[0m
Found the datasets. Reading their metadata blocks to extract ids, license, format, and sizes.
[0m→ [0mRead /home/greenknight/.local/share/opencode/tool-output/tool_21f9c3e9c001XW1BUZ7kKrJO20[90m [offset=18170, limit=130][0m
[0m→ [0mRead /home/greenknight/.local/share/opencode/tool-output/tool_21f9c3e9c001XW1BUZ7kKrJO20[90m [offset=18600, limit=95][0m
Dataset ids found: lines `xbyr-jnvx`, stations `3tzw-cg4m`. Testing byte-level fetch to the pinned portal host for the source probe.
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 -c "
import urllib.request
u='https://data.cityofchicago.org/resource/3tzw-cg4m.json?\$limit=2'
try:
    with urllib.request.urlopen(u, timeout=30) as r:
        b=r.read()
    print('OK bytes',len(b))
    print(b[:1500].decode('utf-8','replace'))
except Exception as e:
    print('ERR',type(e).__name__,str(e)[:200])
"
OK bytes 810
[{"the_geom":{"type":"Point","coordinates":[-87.74517217791391,41.871608050522994]},"station_id":"970","longname":"Cicero-Congress","lines":"Blue Line (Congress)","address":"720 S. Cicero Avenue","ada":false,"pknrd":false,"point_x":"1144440.97667316","point_y":"1896352.78926296","legend":"Blue Line",":@computed_region_vrxf_vc4k":"26",":@computed_region_6mkv_f3dw":"22216",":@computed_region_bdys_3d7i":"61",":@computed_region_8hcu_yrd4":"29",":@computed_region_rpca_8um6":"32"}
,{"the_geom":{"type":"Point","coordinates":[-87.80317598719213,41.88684830347631]},"station_id":"20","longname":"Harlem-Lake","lines":"Green Line (Lake)","address":"1 S. Harlem Avenue","ada":true,"pknrd":false,"point_x":"1128608.76033842","point_y":"1901803.39560403","legend":"Green Line",":@computed_region_6mkv_f3dw":"26611"}]
[0m
Byte fetch works. Setting up the stage and a deterministic fetch harness that logs one row per fetch.
[0m$ [0mcd /home/greenknight/ward44-model && mkdir -p attribution/captures/transit-v1/probe attribution/captures/transit-v1/bulk && echo "created" && python3 -c "
import hashlib,os
p='/home/greenknight/.local/share/opencode/tool-output/tool_21f9c3e9c001XW1BUZ7kKrJO20'
b=open(p,'rb').read()
print('catalog_saved_bytes',len(b))
print('catalog_saved_sha256',hashlib.sha256(b).hexdigest())
"
created
catalog_saved_bytes 4435022
catalog_saved_sha256 eca5859399a7cac18659c8b25a978b52f16565cef3a509f68d0517ec80b66c40
[0m
[0m← [0mWrite attribution/captures/transit-v1/fetch_harness.py
Wrote file successfully.
[0m
Running the source-probe fetches (all to the pinned `data.cityofchicago.org` host), each byte-captured and logged.
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && python3 -c "
import csv
p='chunk-log.csv'
with open(p,'w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['url','purpose','status','bytes','sha256_of_saved_sample'])
    w.writerow(['https://data.cityofchicago.org/api/views/metadata/v1.json','T1-DISCOVERY-catalog-metadata (webfetch, saved text conversion)','FETCHED',4435024,'eca5859399a7cac18659c8b25a978b52f16565cef3a509f68d0517ec80b66c40 (saved tool-output text conversion)'])
print('discovery row written')
" && \
python3 fetch_harness.py 'https://data.cityofchicago.org/api/views/3tzw-cg4m.json' 'T1-PROBE-stations-view-schema' 'probe/stations-view.json' chunk-log.csv && \
python3 fetch_harness.py 'https://data.cityofchicago.org/api/views/xbyr-jnvx.json' 'T1-PROBE-lines-view-schema' 'probe/lines-view.json' chunk-log.csv && \
python3 fetch_harness.py 'https://data.cityofchicago.org/resource/3tzw-cg4m.json?$limit=5' 'T1-PROBE-stations-sample' 'probe/stations-sample.json' chunk-log.csv && \
python3 fetch_harness.py 'https://data.cityofchicago.org/resource/xbyr-jnvx.json?$limit=5' 'T1-PROBE-lines-sample' 'probe/lines-sample.json' chunk-log.csv && \
python3 fetch_harness.py 'https://data.cityofchicago.org/resource/3tzw-cg4m.json?$select=count(1)' 'T1-PROBE-stations-count' 'probe/stations-count.json' chunk-log.csv && \
python3 fetch_harness.py 'https://data.cityofchicago.org/resource/xbyr-jnvx.json?$select=count(1)' 'T1-PROBE-lines-count' 'probe/lines-count.json' chunk-log.csv && \
echo "=== PROBE FILES ===" && ls -la probe/
discovery row written
bytes=23591 sha256=dd861619ed4dd5fd8c3cdd4799d11015cd6bc9f663a9a7f7751a4433867c8b6c
bytes=10578 sha256=1e19fd3dc833a39c5f820c6036c4a7b81a4ea1396a3b3419db3826c730a2519e
bytes=2114 sha256=ef5896d92506ec30a70906705bddbb9ec4f5af1f2d0706da433c7d89de7bc70a
bytes=7900 sha256=c4c07a411f8b89c5d6111b1fca88e858cef88c2eaccbacc61518bfe6824c44ad
bytes=20 sha256=cdddc4293a2e9fe183e3a3bae6712e7d7f9699109ba84b4d67f975db3398aa10
bytes=20 sha256=bf10dccb3a246243d8e6b23fa6bf50f9d80b8007ebe4e7978ff4e6069ef44e43
=== PROBE FILES ===
total 112
drwxrwxr-x 2 greenknight greenknight  4096 Nov 27 18:45 .
drwxrwxr-x 4 greenknight greenknight  4096 Nov 27 18:45 ..
-rw-rw-r-- 1 greenknight greenknight    20 Nov 27 18:45 lines-count.json
-rw-rw-r-- 1 greenknight greenknight  7900 Nov 27 18:45 lines-sample.json
-rw-rw-r-- 1 greenknight greenknight 10578 Nov 27 18:45 lines-view.json
-rw-rw-r-- 1 greenknight greenknight    20 Nov 27 18:45 stations-count.json
-rw-rw-r-- 1 greenknight greenknight  2114 Nov 27 18:45 stations-sample.json
-rw-rw-r-- 1 greenknight greenknight 23591 Nov 27 18:45 stations-view.json
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && python3 -c "
import json
for name in ['stations-view','lines-view']:
    d=json.load(open('probe/%s.json'%name))
    print('===',name,'===')
    print('id',d.get('id'),'name',d.get('name'))
    print('rows',d.get('rowsUpdatedAt'),d.get('viewLastModified'),d.get('description','')[:200])
    cols=d.get('columns',[])
    print('columns(%d):'%len(cols),[(c.get('fieldName'),c.get('name'),c.get('dataTypeName')) for c in cols])
    print('license',d.get('license'),'attribution',d.get('attribution'))
for name in ['stations-count','lines-count']:
    print(name, open('probe/%s.json'%name).read()[:200])
" && echo "=== stations sample ===" && python3 -c "
import json
d=json.load(open('probe/stations-sample.json'))
for r in d: print({k:v for k,v in r.items() if not k.startswith(':@')})
" && echo "=== lines sample ===" && python3 -c "
import json
d=json.load(open('probe/lines-sample.json'))
for r in d: print(r)
"
=== stations-view ===
id 3tzw-cg4m name CTA - 'L' (Rail) Stations
rows 1723842174 1723842174 Points representing the locations of CTA rail stations.

This dataset is in a format for spatial datasets that is inherently tabular but allows for a map as a derived view. Please click the indicated 
columns(15): [('the_geom', 'the_geom', 'point'), ('station_id', 'STATION_ID', 'number'), ('longname', 'LONGNAME', 'text'), ('lines', 'LINES', 'text'), ('address', 'ADDRESS', 'text'), ('ada', 'ADA', 'checkbox'), ('pknrd', 'PKNRD', 'checkbox'), ('point_x', 'POINT_X', 'number'), ('point_y', 'POINT_Y', 'number'), ('legend', 'LEGEND', 'text'), (':@computed_region_vrxf_vc4k', 'Community Areas', 'number'), (':@computed_region_6mkv_f3dw', 'Zip Codes', 'number'), (':@computed_region_bdys_3d7i', 'Census Tracts', 'number'), (':@computed_region_8hcu_yrd4', 'Wards 2023-', 'number'), (':@computed_region_rpca_8um6', 'Boundaries - ZIP Codes', 'number')]
license {'name': 'See Terms of Use'} attribution City of Chicago
=== lines-view ===
id xbyr-jnvx name CTA - 'L' (Rail) Lines
rows 1721774335 1721774341 Lines representing approximately where the CTA rail lines are.

This dataset is in a format for spatial datasets that is inherently tabular but allows for a map as a derived view. Please click the ind
columns(6): [('the_geom', 'the_geom', 'multiline'), ('lines', 'LINES', 'text'), ('description', 'DESCRIPTION', 'text'), ('type', 'TYPE', 'text'), ('legend', 'LEGEND', 'text'), ('shape_len', 'SHAPE_LEN', 'number')]
license {'name': 'See Terms of Use'} attribution City of Chicago
stations-count [{"count_1":"145"}]

lines-count [{"count_1":"153"}]

=== stations sample ===
{'the_geom': {'type': 'Point', 'coordinates': [-87.74517217791391, 41.871608050522994]}, 'station_id': '970', 'longname': 'Cicero-Congress', 'lines': 'Blue Line (Congress)', 'address': '720 S. Cicero Avenue', 'ada': False, 'pknrd': False, 'point_x': '1144440.97667316', 'point_y': '1896352.78926296', 'legend': 'Blue Line'}
{'the_geom': {'type': 'Point', 'coordinates': [-87.80317598719213, 41.88684830347631]}, 'station_id': '20', 'longname': 'Harlem-Lake', 'lines': 'Green Line (Lake)', 'address': '1 S. Harlem Avenue', 'ada': True, 'pknrd': False, 'point_x': '1128608.76033842', 'point_y': '1901803.39560403', 'legend': 'Green Line'}
{'the_geom': {'type': 'Point', 'coordinates': [-87.78366103293801, 41.88715939826551]}, 'station_id': '610', 'longname': 'Ridgeland', 'lines': 'Green Line (Lake)', 'address': '36 N. Ridgeland Avenue', 'ada': False, 'pknrd': False, 'point_x': '1133921.86037537', 'point_y': '1901950.19138017', 'legend': 'Green Line'}
{'the_geom': {'type': 'Point', 'coordinates': [-87.83802598504772, 41.984294057828016]}, 'station_id': '230', 'longname': 'Cumberland', 'lines': 'Blue Line', 'address': '5800 N. Cumberland Avenue', 'ada': True, 'pknrd': True, 'point_x': '1118914.13069739', 'point_y': '1937256.04587705', 'legend': 'Blue Line'}
{'the_geom': {'type': 'Point', 'coordinates': [-87.62618878473234, 41.88322001293653]}, 'station_id': '1700', 'longname': 'Washington/Wabash', 'lines': 'Brown, Orange, Pink,  Purple (Express), Green', 'address': '29 N. Wabash', 'ada': True, 'pknrd': False, 'point_x': '1176812.47724731', 'point_y': '1900828.68763513', 'legend': 'Multiple Lines'}
=== lines sample ===
{'the_geom': {'type': 'MultiLineString', 'coordinates': [[[-87.62820914531717, 41.87690834080102], [-87.62756718362677, 41.87693211074777], [-87.62649605340081, 41.87695930020092], [-87.6263491331091, 41.87696047741115], [-87.62625048735104, 41.87694557717528], [-87.62612052039513, 41.87688045834185], [-87.62605121676445, 41.87680618468352], [-87.62603003565505, 41.87670362155761]]]}, 'lines': 'Brown, Orange, Pink, Purple (Express)', 'description': 'Tower 12 to Library', 'type': 'Elevated or At Grade', 'legend': 'ML', 'shape_len': '647.793224715'}
{'the_geom': {'type': 'MultiLineString', 'coordinates': [[[-87.63930216509759, 41.910409179206084], [-87.63974615180267, 41.91040498780491], [-87.6403778652657, 41.910400969772404], [-87.64099977152397, 41.910397011578965], [-87.64254966356236, 41.91038713461153], [-87.64347882080155, 41.91036319581812], [-87.64522966695444, 41.91034068582985], [-87.64580383255974, 41.91034173920327], [-87.64645599609199, 41.91033263143755], [-87.6466435622557, 41.91033001057825], [-87.6468177037063, 41.910338399490406], [-87.64696898139785, 41.91036288633499], [-87.64709490229458, 41.91039665516488], [-87.64717963325069, 41.91044432561232], [-87.64727679088254, 41.91051093678462], [-87.64733568545059, 41.9106126934918], [-87.64735677375764, 41.91070714857824], [-87.64737725617042, 41.910858199660765], [-87.64739068805986, 41.911012574074014], [-87.6474044947837, 41.91112473847099], [-87.64744848407898, 41.91122026848169], [-87.64755788475729, 41.91138516658084], [-87.64768022359172, 41.91145900172875], [-87.64781238571332, 41.911499880975555], [-87.64791643901842, 41.91151229383105], [-87.64862687585261, 41.911504740635095], [-87.64883215380401, 41.91149888967593], [-87.648999471072, 41.91149988696073], [-87.64920439404361, 41.91152704853802], [-87.64939010072443, 41.91158003667133], [-87.64948142622458, 41.91160180511668], [-87.64956620968594, 41.9116447581512], [-87.6497138568827, 41.91171402587666], [-87.64984872583705, 41.911797367030964], [-87.65016827011641, 41.91203037763006], [-87.65092622843329, 41.91260086183816], [-87.65182736728411, 41.913216998795974], [-87.65207812351254, 41.913388280197175], [-87.65222840765686, 41.91350708328585], [-87.65234404028433, 41.91361860673898], [-87.65242186227812, 41.91376522513121], [-87.65250042638078, 41.91405947139245]]]}, 'lines': 'Brown, Purple', 'description': 'Subway Portal B to Sedgwick', 'type': 'Elevated or At Grade', 'legend': 'BR', 'shape_len': '4303.79492895'}
{'the_geom': {'type': 'MultiLineString', 'coordinates': [[[-87.74720016210583, 42.026191860574464], [-87.74709582166474, 42.02590792950029], [-87.74696220817515, 42.025625903307954], [-87.74680702978056, 42.02535007979823], [-87.74663079622891, 42.025081383418154], [-87.74643409604153, 42.02482070389656], [-87.74621758436108, 42.02456890428632], [-87.74598197326436, 42.02432682361759], [-87.74572805358487, 42.02409526710763], [-87.74545666355944, 42.02387500150072], [-87.74516871173498, 42.02366675878863], [-87.74486514925555, 42.02347122976842], [-87.74454697828952, 42.023289066788536], [-87.74421527024909, 42.02312087214005], [-87.74387111623858, 42.02296720320645], [-87.74351566204588, 42.02282857534577], [-87.74315008655314, 42.02270544647635], [-87.74277561013348, 42.02259822342357], [-87.74239347046502, 42.022507266298895], [-87.74200493595772, 42.02243287326456], [-87.74124039906319, 42.02235333842117], [-87.74058939037282, 42.02230906335145], [-87.73788098559547, 42.02231057913028], [-87.73080768508737, 42.02233580374126], [-87.7282053768802, 42.022337561645664], [-87.7233237112465, 42.022340759859176], [-87.7227284167152, 42.022352638969295], [-87.72243072975198, 42.02236233869242], [-87.722193534772, 42.022376119476384], [-87.7219512232347, 42.02239739379084], [-87.72132015309207, 42.02245796871353], [-87.72089098693138, 42.0224988139464], [-87.7204551525096, 42.022533272011394], [-87.72010846576163, 42.022547699039976], [-87.71980346791041, 42.022573449709256], [-87.71914114116403, 42.0226145229002], [-87.71852096464379, 42.022623331801434], [-87.7182029833962, 42.02264332044997], [-87.71805309478454, 42.022645508843524], [-87.71790086703069, 42.02264773041571], [-87.71690643174486, 42.02265353564609], [-87.71602300319142, 42.0226452748137], [-87.71533241006755, 42.022655246207655], [-87.71496191666174, 42.02266059473216], [-87.71440225913273, 42.02265938072904], [-87.71382073732951, 42.022652193011204], [-87.71274011662572, 42.02260116842802], [-87.7118034510705, 42.022577030641244], [-87.7113255542074, 42.02256498583174], [-87.71074166363034, 42.022555551289734], [-87.71039280608373, 42.022549938388295], [-87.71021810466071, 42.02254395733272], [-87.70981895880534, 42.022530293613904], [-87.70878562089825, 42.02249491292067], [-87.70831966967827, 42.02250464261003], [-87.70787016285054, 42.022509276875574], [-87.70731631948536, 42.02250166053029], [-87.7066033900529, 42.02252087672275], [-87.70415472704562, 42.02257680055766], [-87.70299994282452, 42.02262245373111], [-87.70181457355743, 42.02262749185386], [-87.70100919600951, 42.02259417565468], [-87.70031140386526, 42.02253256133415], [-87.69978405431966, 42.02246796008131], [-87.69947390068545, 42.02242814440868], [-87.69855904312602, 42.02232049631545], [-87.69750336256203, 42.02222820996694], [-87.69719372015155, 42.02220338488953], [-87.69663601385257, 42.0221945161818], [-87.69579925761708, 42.022201425424], [-87.6949700105589, 42.022231477931314], [-87.69429587148898, 42.02224505694963], [-87.69332735847671, 42.02225698919786], [-87.69256055145085, 42.02224115722974], [-87.6918564700441, 42.02215057505486], [-87.69160898092056, 42.02210875650101], [-87.6913460586119, 42.022061071943774], [-87.69095530778537, 42.02200052524955], [-87.69048744538571, 42.02194801198583], [-87.69005278699852, 42.021920629862926], [-87.6895962436571, 42.02185154570002], [-87.68922874616158, 42.021799590144994], [-87.68877924713848, 42.02175743840914], [-87.68800834880561, 42.02169652177691], [-87.68745606311722, 42.02169533667539], [-87.68605629918163, 42.02170841920763], [-87.68574308337669, 42.02170814882546], [-87.68483836403166, 42.02170736333346], [-87.68216797894922, 42.02170500172779], [-87.67963441720083, 42.0217094407592], [-87.67915678226737, 42.021682405536744], [-87.67862305374814, 42.021635797755785], [-87.67811494023778, 42.02158248408678], [-87.67783157858845, 42.02152884394393], [-87.67761802470253, 42.02148362105958], [-87.6774790764723, 42.02145857890152], [-87.67733155928774, 42.02143212992059], [-87.67716461570612, 42.02140219710107], [-87.67692394532608, 42.021341953633026], [-87.67659978275523, 42.02125566111128], [-87.67628450064883, 42.02114600300141], [-87.67588841511159, 42.02098194849375], [-87.67555575293332, 42.02080477651018], [-87.67513325112147, 42.020573161086396], [-87.67473772856378, 42.02035518119135], [-87.67448615227772, 42.02020543589199], [-87.6738824772573, 42.01986342026257], [-87.6733979663049, 42.019469438644926], [-87.67289245048143, 42.01906321940488]]]}, 'lines': 'Yellow Line', 'description': 'Oakton-Skokie to Howard', 'type': 'Elevated or At Grade', 'legend': 'YL', 'shape_len': '21195.44443'}
{'the_geom': {'type': 'MultiLineString', 'coordinates': [[[-87.62609790004433, 41.87951021928637], [-87.62615617112357, 41.88203089861322], [-87.62618878478624, 41.88322001358644]]]}, 'lines': 'Brown, Green, Orange, Pink, Purple (Exp)', 'description': 'Washington/Wabash to Adams/Wabash', 'type': 'Elevated or At Grade', 'legend': 'ML', 'shape_len': '1352.12055387'}
{'the_geom': {'type': 'MultiLineString', 'coordinates': [[[-87.62618878478624, 41.88322001358644], [-87.62625672643537, 41.8853427107423], [-87.62625475655562, 41.88552136017628], [-87.62625294644936, 41.88557002228194], [-87.62626769029755, 41.88561776802904], [-87.6263022726512, 41.885658252233874], [-87.62634684019937, 41.885689401059004], [-87.62642067019162, 41.88572251177544], [-87.6265032344101, 41.885732983149246], [-87.62655436870276, 41.88573624558399], [-87.62661220033176, 41.885738457100615], [-87.62682986465828, 41.88573880605232], [-87.62783518532105, 41.88574041017962]]]}, 'lines': 'Brown, Green, Orange, Pink, Purple (Exp)', 'description': 'State/Lake to Washington/Wabash', 'type': 'Elevated or At Grade', 'legend': 'ML', 'shape_len': '1317.60492405'}
[0m
[0m← [0mWrite attribution/captures/transit-v1/t1-source-probe.md
Wrote file successfully.
[0m
Source probe complete. Writing the byte-stable probe receipt as the first deliverable, before any bulk fetch.
Probe receipt written before bulk. Writing the close skeleton (marker last), then bulk capture.
[0m← [0mWrite attribution/captures/transit-v1/close-T1-transit.md
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && python3 fetch_harness.py 'https://data.cityofchicago.org/resource/3tzw-cg4m.json?$limit=1000' 'T1-BULK-stations-3tzw-cg4m-full' 'bulk/stations-source.json' chunk-log.csv && python3 fetch_harness.py 'https://data.cityofchicago.org/resource/xbyr-jnvx.json?$limit=1000' 'T1-BULK-lines-xbyr-jnvx-full' 'bulk/lines-source.json' chunk-log.csv && echo "=== gate shas ===" && sha256sum t1-source-probe.md chunk-log.csv bulk/stations-source.json bulk/lines-source.json && echo "=== row counts ===" && python3 -c "
import json
s=json.load(open('bulk/stations-source.json')); l=json.load(open('bulk/lines-source.json'))
print('stations',len(s),'lines',len(l))
"
bytes=65631 sha256=cdbeb7438ca85f30301923e61e27bcbc338394e651189c753c5f6c1d9b8fc8e7
bytes=112323 sha256=c1502a651f916f4382a162c18f46c89644a919157c151c45ea49939470d87b89
=== gate shas ===
ef00f31dcaf73b0ec237fc0b84142092155a7a4129ba6c7fd6578dbedf6134d9  t1-source-probe.md
f0a890cf6cce189ba0f764ef8a4cd6d914d314d0fa17c359b701f9533438eec0  chunk-log.csv
cdbeb7438ca85f30301923e61e27bcbc338394e651189c753c5f6c1d9b8fc8e7  bulk/stations-source.json
c1502a651f916f4382a162c18f46c89644a919157c151c45ea49939470d87b89  bulk/lines-source.json
=== row counts ===
stations 145 lines 153
[0m
Bulk captured (145 stations, 153 lines, counts match pin). Now inspecting source station names/line identity near ward 44.
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && python3 -c "
import json
s=json.load(open('bulk/stations-source.json'))
keys=['Addison','Belmont','Southport','Wellington','Diversey','Sheridan','Fullerton','Wilson','Lawrence','Paulina','Wrightwood','Montrose','Irving']
for r in s:
    n=r.get('longname','')
    if any(k.lower() in n.lower() for k in keys):
        print(r.get('station_id'), repr(n), '| lines:', repr(r.get('lines')), '| legend:', repr(r.get('legend')), '|', r.get('the_geom',{}).get('coordinates'))
"
1330 "Montrose-O'Hare" | lines: 'Blue Line' | legend: 'Blue Line' | [-87.74361697430824, 41.961486633040835]
1440 'Addison-Ravenswood' | lines: 'Brown Line' | legend: 'Brown Line' | [-87.6747361074464, 41.94702865537701]
550 "Irving Park-O'Hare" | lines: 'Blue Line' | legend: 'Blue Line' | [-87.72917726558204, 41.952940261723505]
540 'Wilson' | lines: 'Purple, Red Line' | legend: 'Multiple Lines' | [-87.65773404557505, 41.96425415994733]
60 "Belmont-O'Hare" | lines: 'Blue Line' | legend: 'Blue Line' | [-87.71235935057341, 41.93813166977897]
1420 'Addison-North Main' | lines: 'Red Line' | legend: 'Red Line' | [-87.65362593077104, 41.94742799746875]
360 'Southport' | lines: 'Brown Line' | legend: 'Brown Line' | [-87.66360955994172, 41.94381225617526]
1240 "Addison-O'Hare" | lines: 'Blue Line' | legend: 'Blue Line' | [-87.71909930215281, 41.9473601024952]
1460 'Irving Park-Ravenswood' | lines: 'Brown Line' | legend: 'Brown Line' | [-87.67495574333226, 41.95452313953493]
1500 'Montrose-Ravenswood' | lines: 'Brown Line' | legend: 'Brown Line' | [-87.67516539063618, 41.96175171130978]
530 'Diversey' | lines: 'Brown, Purple (Express)' | legend: 'Multiple Lines' | [-87.65313085718888, 41.93273150100663]
1210 'Wellington' | lines: 'Brown, Purple (Express)' | legend: 'Multiple Lines' | [-87.65326645004653, 41.936032602681166]
770 'Lawrence' | lines: 'Red Line' | legend: 'Red Line' | [-87.65849296173627, 41.96913894081545]
80 'Sheridan' | lines: 'Red Line' | legend: 'Red Line' | [-87.65492939219291, 41.95377494743192]
1220 'Fullerton' | lines: 'Red, Brown, Purple (Express)' | legend: 'Multiple Lines' | [-87.6528658377562, 41.9250513685894]
1320 'Belmont-North Main' | lines: 'Red, Brown, Purple (Express)' | legend: 'Multiple Lines' | [-87.65338048799256, 41.93975074615252]
1310 'Paulina' | lines: 'Brown Line' | legend: 'Brown Line' | [-87.67088394357924, 41.94370914853046]
[0m
Source confirms roster and surfaces Paulina + Brown-Line Addison. Now inspecting parcel geometry and the N4 representative-point parent before building.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== P1 structure ===" && python3 -c "
import json
d=json.load(open('raw/stage-8/P1-parcels-2021-ward.geojson'))
print('type',d.get('type'),'features',len(d['features']))
f=d['features'][0]
print('geom type',f['geometry']['type'])
print('props',f['properties'])
print('crs',d.get('crs'))
" && echo "=== N4 geojson structure ===" && python3 -c "
import json
d=json.load(open('attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson'))
print('type',d.get('type'),'features',len(d['features']))
f=d['features'][0]
print('geom type',f['geometry']['type'],'coords sample',str(f['geometry']['coordinates'])[:200])
print('props',f['properties'])
print('crs',d.get('crs'))
" && echo "=== M4 structure ===" && python3 -c "
import json
d=json.load(open('verified/stage-1/M4-ward44-boundary.geojson'))
print('type',d.get('type'),'features',len(d['features']))
f=d['features'][0]
print('geom type',f['geometry']['type'])
print('props',f['properties'])
print('crs',d.get('crs'))
"
=== P1 structure ===
type FeatureCollection features 5230
geom type MultiPolygon
props {'pin10': '1421313052', 'pinu': '0', 'parceltype': '1', 'pin14': '14213130520000', 'pid': 0, 'ward_precinct': 44021}
crs {'type': 'name', 'properties': {'name': 'urn:ogc:def:crs:OGC:1.3:CRS84'}}
=== N4 geojson structure ===
type FeatureCollection features 5230
geom type MultiPolygon coords sample [[[[-87.64888331120139, 41.9400780248374], [-87.6491487210979, 41.940074502489246], [-87.64915681939648, 41.940355394473094], [-87.6488914056629, 41.940359080782144], [-87.64888331120139, 41.940078024
props {'poly_id': 'N4P0000', 'pin10': '1421313052', 'pinu': '0', 'parceltype': '1', 'pin14': '14213130520000', 'pid': 0, 'ward_precinct': 44021, 'n_parts': 1, 'area_m2': 687.189617}
crs None
=== M4 structure ===
type FeatureCollection features 1
geom type MultiPolygon
props {'ward_id': '44', 'st_area_sh': '47507846.1801', 'st_length_': '36707.4234347', 'edit_date': '2022-06-01T00:00:00.000', 'objectid': '94', 'globalid': '{E181C590-6E28-4CF9-85A1-96AF19075184}', 'ward': '44'}
crs {'type': 'name', 'properties': {'name': 'urn:ogc:def:crs:OGC:1.3:CRS84'}}
[0m
[0m✱ [0mGrep "rep.point|representative|rep_point|within-M4|topology"[90m in attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md · 9 matches[0m
[0m→ [0mRead attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md[90m [offset=40, limit=18][0m
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 -c "
from pyproj import CRS, Transformer
c=CRS.from_epsg(6454)
print(c.name)
print('axis units',c.axis_info)
t=Transformer.from_crs('EPSG:4326',6454,always_xy=True)
print('Chicago xy m',t.transform(-87.65,41.94))
" && echo "=== T2 OSM station distances reproduction (to M4 polygon) ===" && python3 -c "
import json
from shapely.geometry import shape
from shapely.ops import transform
from pyproj import Transformer
t=Transformer.from_crs(4326,6454,always_xy=True)
m4=shape(json.load(open('verified/stage-1/M4-ward44-boundary.geojson'))['features'][0]['geometry'])
m4=transform(lambda x,y,z=None: t.transform(x,y), m4)
d=json.load(open('raw/stage-7c/T2-rail-stations.json'))
for e in d['elements']:
    p=t.transform(e['lon'],e['lat'])
    from shapely.geometry import Point
    print(e['tags'].get('name'), round(Point(p).distance(m4),1),'m')
"
NAD83(2011) / Illinois East
axis units [Axis(name=Easting, abbrev=X, direction=east, unit_auth_code=EPSG, unit_code=9001, unit_name=metre), Axis(name=Northing, abbrev=Y, direction=north, unit_auth_code=EPSG, unit_code=9001, unit_name=metre)]
Chicago xy m (356666.5692249443, 585664.2652854627)
=== T2 OSM station distances reproduction (to M4 polygon) ===
<string>:8: DeprecationWarning: The 'shapely.ops.transform()' function is deprecated. Use 'shapely.transform()' or 'shapely.transform_coordseq()' instead. See https://shapely.readthedocs.io/en/latest/manual.html#shapely.ops.transform for more details.
Sheridan 132.4 m
Addison 0.0 m
Belmont 0.0 m
Fullerton 828.5 m
Wilson 1148.0 m
Lawrence 1656.3 m
Southport 0.0 m
Wellington 0.0 m
Diversey 6.8 m
[0m
Reprojection pipeline exactly reproduces the charge's pinned T2 distances (Diversey 6.8≈7 m, Sheridan 132.4≈132 m, etc.). Writing the deterministic build.
[0m← [0mWrite attribution/captures/transit-v1/build_t1.py
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && python3 build_t1.py
Traceback (most recent call last):
  File "/home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py", line 8, in <module>
    from shapely.transform import transform as shp_transform
ModuleNotFoundError: No module named 'shapely.transform'
[0m
[0m← [0mEdit attribution/captures/transit-v1/build_t1.py
Index: /home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py
+++ /home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py
@@ -4,9 +4,9 @@
 import numpy as np
 from pyproj import Transformer
 from shapely.geometry import Point, shape
 from shapely.strtree import STRtree
-from shapely.transform import transform as shp_transform
+from shapely import transform as shp_transform
 
 STAGE = os.path.dirname(os.path.abspath(__file__))
 ROOT = os.path.abspath(os.path.join(STAGE, "..", "..", ".."))
 TO6454 = Transformer.from_crs(4326, 6454, always_xy=True)

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && python3 build_t1.py
Traceback (most recent call last):
  File "/home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py", line 237, in <module>
    main()
    ~~~~^^
  File "/home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py", line 56, in main
    ward_m = to_m(ward)
  File "/home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py", line 17, in to_m
    return shp_transform(geom, lambda a: np.stack(TO6454.transform(a[0], a[1]), axis=0))
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/decorators.py", line 184, in wrapper
    result = func(*args, **kwargs)
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/coordinates.py", line 163, in transform
    raise ValueError(
    ...<2 lines>...
    )
ValueError: The provided transformation returned an array with an unexpected shape ((2, 2))
[0m
[0m← [0mEdit attribution/captures/transit-v1/build_t1.py
Index: /home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py
+++ /home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py
@@ -1,12 +1,11 @@
 import csv, json, math, os
 from collections import defaultdict
 
-import numpy as np
 from pyproj import Transformer
 from shapely.geometry import Point, shape
 from shapely.strtree import STRtree
-from shapely import transform as shp_transform
+from shapely.ops import transform as shp_transform
 
 STAGE = os.path.dirname(os.path.abspath(__file__))
 ROOT = os.path.abspath(os.path.join(STAGE, "..", "..", ".."))
 TO6454 = Transformer.from_crs(4326, 6454, always_xy=True)

[0m
[0m← [0mEdit attribution/captures/transit-v1/build_t1.py
Index: /home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py
+++ /home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py
@@ -12,9 +12,9 @@
 RADIUS_M = 3000.0
 
 
 def to_m(geom):
-    return shp_transform(geom, lambda a: np.stack(TO6454.transform(a[0], a[1]), axis=0))
+    return shp_transform(geom, lambda x, y, z=None: TO6454.transform(x, y))
 
 
 def jdump(path, obj):
     with open(path, "w", encoding="utf-8") as fh:

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && python3 build_t1.py
/home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py:16: DeprecationWarning: The 'shapely.ops.transform()' function is deprecated. Use 'shapely.transform()' or 'shapely.transform_coordseq()' instead. See https://shapely.readthedocs.io/en/latest/manual.html#shapely.ops.transform for more details.
  return shp_transform(geom, lambda x, y, z=None: TO6454.transform(x, y))
Traceback (most recent call last):
  File "/home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py", line 236, in <module>
    main()
    ~~~~^^
  File "/home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py", line 55, in main
    ward_m = to_m(ward)
  File "/home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py", line 16, in to_m
    return shp_transform(geom, lambda x, y, z=None: TO6454.transform(x, y))
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/ops.py", line 250, in transform
    return transform_coordseq(
        geom, _func_wrapped, include_z=None, interleaved=False
    )
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/coordinates.py", line 240, in transform_coordseq
    return _transform_coordseq_vectorized(
        geometry, transformation, include_z, interleaved
    )
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py", line 2529, in __call__
    return self._call_as_normal(*args, **kwargs)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py", line 2522, in _call_as_normal
    return self._vectorize_call(func=func, args=vargs)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py", line 2610, in _vectorize_call
    outputs = ufunc(*args, out=...)
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py", line 2517, in func
    return self.pyfunc(*the_args, **kwargs)
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/coordinates.py", line 248, in _transform_coordseq_scalar
    if geom.is_empty:
       ^^^^^^^^^^^^^
AttributeError: 'function' object has no attribute 'is_empty'
[0m
[0m← [0mEdit attribution/captures/transit-v1/build_t1.py
Index: /home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py
+++ /home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py
@@ -12,9 +12,9 @@
 RADIUS_M = 3000.0
 
 
 def to_m(geom):
-    return shp_transform(geom, lambda x, y, z=None: TO6454.transform(x, y))
+    return shp_transform(lambda x, y, z=None: TO6454.transform(x, y), geom)
 
 
 def jdump(path, obj):
     with open(path, "w", encoding="utf-8") as fh:

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && python3 build_t1.py
/home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py:16: DeprecationWarning: The 'shapely.ops.transform()' function is deprecated. Use 'shapely.transform()' or 'shapely.transform_coordseq()' instead. See https://shapely.readthedocs.io/en/latest/manual.html#shapely.ops.transform for more details.
  return shp_transform(lambda x, y, z=None: TO6454.transform(x, y), geom)
Traceback (most recent call last):
  File "/home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py", line 236, in <module>
    main()
    ~~~~^^
  File "/home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py", line 135, in main
    "rep_point_lon": "%.10f" % TO6454.transform(x, y, direction=-1)[0],
                               ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/pyproj/transformer.py", line 944, in transform
    point_data = self._transformer._transform_point(
        inx=xx,
    ...<5 lines>...
        errcheck=errcheck,
    )
  File "pyproj/_transformer.pyx", line 893, in pyproj._transformer._Transformer._transform_point
  File "pyproj/_transformer.pyx", line 105, in pyproj._transformer.get_pj_direction
    direction = TransformDirection.create(direction)
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/pyproj/enums.py", line 29, in create
    raise ValueError(
    ...<2 lines>...
    )
ValueError: Invalid value supplied '-1'. Only ('FORWARD', 'INVERSE', 'IDENT') are supported.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && python3 - <<'PY'
import io
p='build_t1.py'
s=open(p,encoding='utf-8').read()
s=s.replace('TO6454.transform(x, y, direction=-1)', 'TO6454.transform(x, y, direction="INVERSE")')
open(p,'w',encoding='utf-8').write(s)
print('patched')
PY
python3 build_t1.py
patched
/home/greenknight/ward44-model/attribution/captures/transit-v1/build_t1.py:16: DeprecationWarning: The 'shapely.ops.transform()' function is deprecated. Use 'shapely.transform()' or 'shapely.transform_coordseq()' instead. See https://shapely.readthedocs.io/en/latest/manual.html#shapely.ops.transform for more details.
  return shp_transform(lambda x, y, z=None: TO6454.transform(x, y), geom)
axis_pins 5133
band_counts {'400-800': 2035, '800-1600': 526, 'GT1600': 2, 'LE400': 2570}
unknown 10
stations_source 145 radius_set 22 brown_set 14
radius_names ['Sheridan', 'Damen-Ravenswood', 'Berwyn', 'Southport', 'Diversey', 'Wilson', 'Damen/Milwaukee', 'North/Clybourn', 'Armitage', 'Lawrence', 'Sedgwick', 'Rockwell', 'Argyle', 'Wellington', 'Fullerton', 'Paulina', 'Belmont-North Main', 'Addison-North Main', 'Addison-Ravenswood', 'Irving Park-Ravenswood', 'Western-Ravenswood', 'Montrose-Ravenswood']
brown_names ['Damen-Ravenswood', 'Southport', 'Diversey', 'Armitage', 'Sedgwick', 'Rockwell', 'Wellington', 'Fullerton', 'Paulina', 'Belmont-North Main', 'Addison-Ravenswood', 'Irving Park-Ravenswood', 'Western-Ravenswood', 'Montrose-Ravenswood']
line_features_intersecting 8
named_dist_m4 {'Sheridan': 158.5, 'Southport': 0.0, 'Diversey': 0.0, 'Wilson': 1089.5, 'Lawrence': 1633.2, 'Wellington': 0.0, 'Fullerton': 844.4, 'Belmont-North Main': 0.0, 'Addison-North Main': 0.0}
[0m
Build produced 5,133 pins in four bands summing to 5,133, radius set of 22 stations (14 Brown). Now running determinism + independent conservation checks.
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && echo "=== build pass 1 shas ===" && sha256sum t1-pin-station-distance.csv t1-rail-lines.geojson t1-stations.geojson > /tmp/t1-pass1.sha && cat /tmp/t1-pass1.sha && python3 build_t1.py >/dev/null 2>/tmp/t1-build2.err && echo "=== build pass 2 shas ===" && sha256sum t1-pin-station-distance.csv t1-rail-lines.geojson t1-stations.geojson > /tmp/t1-pass2.sha && cat /tmp/t1-pass2.sha && echo "=== determinism diff ===" && diff /tmp/t1-pass1.sha /tmp/t1-pass2.sha && echo "BYTE-IDENTICAL (0 drift)" && echo "=== csv head ===" && sed -n '1,9p' t1-pin-station-distance.csv
=== build pass 1 shas ===
3b9caf6ab3e0906125f7000fd3414fa308174767522eb504942acfc6cd30e71a  t1-pin-station-distance.csv
5820bbf88c8ed014aa54178eba9bacfcb3d4287ac02f5107248978bfc9064bc1  t1-rail-lines.geojson
d6a95196bc021d5908d455eae2a9e60225f87a39f7c452055122fcea8ddf65cd  t1-stations.geojson
=== build pass 2 shas ===
3b9caf6ab3e0906125f7000fd3414fa308174767522eb504942acfc6cd30e71a  t1-pin-station-distance.csv
5820bbf88c8ed014aa54178eba9bacfcb3d4287ac02f5107248978bfc9064bc1  t1-rail-lines.geojson
d6a95196bc021d5908d455eae2a9e60225f87a39f7c452055122fcea8ddf65cd  t1-stations.geojson
=== determinism diff ===
BYTE-IDENTICAL (0 drift)
=== csv head ===
# straight-line (not network walk) distance; metres; EPSG:6454; PIN point = largest-part P1 representative interior point
# bands LE400 / 400-800 / 800-1600 / GT1600 are left-open right-closed at 400/800/1600; each PIN in exactly one band
# radius set = CTA stations within 3000 m of any P1 ward parcel; Brown roster = source lines field contains 'Brown'
# 10 ADDR-UNKNOWN pins flagged, not dropped; pre-2009 Brown Line expansion = OPEN; stations layer (not entrances) pinned in probe
pin10,class,street,address,addr_flag,rep_point_lon,rep_point_lat,rep_x_6454_m,rep_y_6454_m,p1_parts,nearest_station_id,nearest_station_name,nearest_station_lines,nearest_station_dist_m,nearest_brown_station_id,nearest_brown_station_name,nearest_brown_dist_m,band
1420104001,CORRIDOR-COMMERCIAL,CLARK ST,3941 N CLARK ST,ADDR-PRESENT,-87.6605150587,41.9539158660,355782.452884,587203.007328,1,80,Sheridan,Red Line,463.382,360,Southport,1151.206,400-800
1420104002,CORRIDOR-COMMERCIAL,CLARK ST,3931 N CLARK ST,ADDR-PRESENT,-87.6603162784,41.9534183285,355799.367550,587147.875032,1,80,Sheridan,Red Line,448.391,360,Southport,1101.372,400-800
1420104003,CORRIDOR-COMMERCIAL,CLARK ST,3921 N CLARK ST,ADDR-PRESENT,-87.6602290318,41.9531998990,355806.791688,587123.670777,1,80,Sheridan,Red Line,444.023,360,Southport,1079.740,400-800
1420104004,CORRIDOR-COMMERCIAL,CLARK ST,3901 N CLARK ST,ADDR-PRESENT,-87.6600846431,41.9528384360,355819.078342,587083.616967,1,80,Sheridan,Red Line,439.910,360,Southport,1044.308,400-800
[0m
Determinism PASS (0 sha drift). Writing an independent verifier against the charge falsifiers.
[0m← [0mWrite attribution/captures/transit-v1/verify_t1.py
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && python3 verify_t1.py
PASS row_count_5133  5133
PASS unique_pins
PASS pin_set_equals_axis
PASS axis_equals_universe
PASS band_set  {'400-800': 2035, 'LE400': 2570, '800-1600': 526, 'GT1600': 2}
PASS band_sum  {'400-800': 2035, 'LE400': 2570, '800-1600': 526, 'GT1600': 2}
PASS band_matches_distance  0
PASS metre_scale_not_degrees  max 1791.715 min 4.115
PASS brown_distances_positive  min 4.115
PASS nearest_names_in_set
PASS brown_names_in_set
PASS named_four_and_diversey  radius set size 22
PASS paulina_and_brown_addison
PASS addr_unknown_10  10
PASS addr_unknown_all_measure
PASS addr_unknown_literal
PASS brown_line_labeled  8 line features, 6 brown
PASS source_counts  145/153
PASS source_shas
PASS chunklog_all_pinned_host  9 rows
PASS chunklog_no_failures
PASS frozen_inputs_unchanged
PASS probe_byte_stable
/home/greenknight/ward44-model/attribution/captures/transit-v1/verify_t1.py:108: DeprecationWarning: The 'shapely.ops.transform()' function is deprecated. Use 'shapely.transform()' or 'shapely.transform_coordseq()' instead. See https://shapely.readthedocs.io/en/latest/manual.html#shapely.ops.transform for more details.
  ward_m = shp_transform(lambda x, y, z=None: TO6454.transform(x, y), ward)
  T2-REF Sheridan 132.4 vs pin 132
  T2-REF Fullerton 828.5 vs pin 828
  T2-REF Wilson 1148.0 vs pin 1148
  T2-REF Lawrence 1656.3 vs pin 1656
  T2-REF Diversey 6.8 vs pin 7
PASS t2_distance_pipeline_reproduced
GT1600 pins ['1428209002', '1428210003']
FINAL INDEPENDENT-PASS CLEAN
[0m
All falsifiers pass independently. Now locating the wave-manifest and metering surface before closing.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== wave-manifest files ===" && find . -iname '*wave-manifest*' 2>/dev/null && echo "=== .commandcode ===" && ls -la .commandcode/ && echo "=== scratchpad ===" && ls -la '$COMMANDCODE_SCRATCHPAD/' 2>/dev/null && echo "=== hermes scratch usage ===" && ls -la ~/.hermes/cache/scratch/ 2>/dev/null | head -40
=== wave-manifest files ===
./attribution/analysis/wave-manifest.csv
=== .commandcode ===
total 12
drwxrwxr-x  3 greenknight greenknight 4096 Nov 23 09:48 .
drwxrwxr-x 17 greenknight greenknight 4096 Nov 27 15:44 ..
drwxrwxr-x  2 greenknight greenknight 4096 Nov 23 09:48 taste
=== scratchpad ===
total 20
drwxrwxr-x  2 greenknight greenknight 4096 Nov 25 12:44 .
drwxrwxr-x 17 greenknight greenknight 4096 Nov 27 15:44 ..
-rw-rw-r--  1 greenknight greenknight 1575 Nov 25 11:45 parse_d2.py
=== hermes scratch usage ===
total 63280
drwx------ 24 greenknight greenknight  122880 Nov 27 18:45 .
drwxrwxr-x 18 greenknight greenknight    4096 Nov 27 18:43 ..
-rw-r--r--  1 greenknight greenknight 5576816 Nov 26 20:45 .bcfbc7def4cfbafc-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 15:36 .bcfdc59fbea5b23e-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 16:26 .bcfdc75fbfedffac-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 16:10 .bcfdc77ffccfb6fe-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 16:37 .bcfdc7ffbffdff6c-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 17:52 .bcfdcd1ebffdf6fc-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 18:25 .bcfdcddeffedb7bc-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 17:34 .bcfdcf1fbff7fe7c-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 17:29 .bcfdcfbffcadbe7f-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 18:43 .bcfdcfdefcb7fb3e-00000000.so
-rw-r--r--  1 greenknight greenknight 5576816 Nov 27 18:43 .bcfdcfdefda5bb2f-00000000.so
drwxrwxr-x  3 greenknight greenknight    4096 Nov 23 08:25 commandcode
-rw-rw-r--  1 greenknight greenknight   14851 Nov 27 00:18 dcq_block.txt
-rw-------  1 greenknight greenknight    6225 Nov 27 18:44 hermes-snap-14968a41c565.sh
-rw-rw-r--  1 greenknight greenknight       0 Nov 27 18:09 .last_prune
drwxrwxr-x  3 greenknight greenknight    4096 Nov 27 16:08 node-compile-cache
-rw-rw-r--  1 greenknight greenknight    3951 Nov 27 11:35 OPEN-CHARGES-view.md
drwxrwxr-x  4 greenknight greenknight    4096 Nov 27 18:33 opencode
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
[0m
[0m$ [0mecho "=== opencode state ===" && ls -la ~/.local/state/opencode/ 2>/dev/null && echo "=== search session cost DBs ===" && find ~/.local/state ~/.hermes/cache/scratch/commandcode ~/.hermes/cache/scratch/opencode -maxdepth 3 -type f \( -name '*.db' -o -name '*.sqlite*' -o -name '*usage*' \) 2>/dev/null | head -40 && echo "=== wave-manifest head/tail ===" && sed -n '1,3p' /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv && tail -n 6 /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv
=== opencode state ===
total 52
drwxrwxr-x  3 greenknight greenknight 4096 Oct 23 19:08 .
drwx------ 13 greenknight greenknight 4096 Oct 28 19:16 ..
-rw-rw-r--  1 greenknight greenknight  283 Oct 23 19:04 kv.json
drwxrwxr-x  2 greenknight greenknight 4096 Nov 27 18:43 locks
-rw-rw-r--  1 greenknight greenknight  836 Oct 23 19:08 model.json
-rw-rw-r--  1 greenknight greenknight 4362 Oct 25 11:54 prompt-history.jsonl
=== search session cost DBs ===
=== wave-manifest head/tail ===
slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count
E16-REDUCT,ANALYSIS,ATTR-ANA-E16,,,practitioner_key;certified_reduction_dollars;distinct_pins;appeal_events;dollar_share;HHI,1,2026-11-25,attribution/analysis/reduction-market/e16-concentration.csv,5d61832033b5f729faba7eff6b1d224744b33558b6f60f1ca97b28b468ba808c,529
E17-ENFORCE,ANALYSIS,ATTR-ANA-E17,,,case_disposition;events;events_n;imposed_fine_n;imposed_fine_median;imposed_fine_sum;admin_costs_n;admin_costs_median;admin_costs_sum,1,2026-11-25,attribution/analysis/enforcement-outcomes/e17-outcome-ledger.csv,6fa4018f8786f7fe5ea9bca1e4adcc5549cd1a282f7bf4e00d67d8c4353c714f,8
Z1-GEOJSON,ANALYSIS,dj47-wfun,resource/dj47-wfun.geojson,polygon intersects M4; EPSG:6454 metres,zone_class;area_m2;area_share_pct;pin_count;pin_share_pct,1,2026-11-27,attribution/captures/zoning-v1/z1-zoning-ward44.geojson,8c8c1c6d17e566f8a57c40093e249815dc03eeb85127692ddadef0a657f798f2,331
Z1-CENSUS,ANALYSIS,ATTR-Z1-ZONING,,majority-area; exclusive class area; shares sum 100,zone_class;polygon_count;inward_area_m2;area_share_pct;pin_count;pin_share_pct,1,2026-11-27,attribution/captures/zoning-v1/z1-district-census.csv,d5d89f35998e29508df44234cf9d858a6404acde1815acae49b43268222eebe2,64
Z1-PDPARCELS,ANALYSIS,ATTR-Z1-ZONING,,PD by zone_class; majority-area containment; axis corridor tag,pin10;corridor_class;zone_class;pd_num;containment_m2;partial_parcel,1,2026-11-27,attribution/captures/zoning-v1/z1-pd-parcels.csv,eb671112caf3502e28c4557fcac14258a958ad3c5b2aac8805dca00d5a4a6b79,174
Z1-DIAG,ANALYSIS,ATTR-Z1-ZONING,,build diagnostics; deterministic JSON,ward_area_m2;counts;shares,1,2026-11-27,attribution/captures/zoning-v1/z1-diagnostics.json,4e0ac488b49ea67251c2adac303bdbbd8c98e3226f3c4ba1eaecf8857a518956,1
Z1-HARNESS,ANALYSIS,ATTR-Z1-ZONING,,deterministic build harness,build_z1.py,1,2026-11-27,attribution/captures/zoning-v1/build_z1.py,061d67f4374d7af95f2c80537c0a0a78eb5c1909be12602c8e3dcdf054d67700,1
Z1-CLOSE,CAPTURE,ATTR-Z1-ZONING,,"seat close (provenance, route amendment, censuses, timeline, acceptance, metering, marker DONE-Z1)",,1,2026-11-27,attribution/captures/zoning-v1/close-Z1-zoning.md,7e018d046c956f0a7afe3a0c30c912c05a296f49d7ae24e44113bb6ef1854c41,1
[0m
[0m$ [0mecho "=== opencode dirs ===" && ls -la ~/.local/share/opencode/ 2>/dev/null && echo "=== commandcode scratch ===" && find ~/.hermes/cache/scratch/commandcode -maxdepth 3 -type f 2>/dev/null | head -30 && echo "=== find opencode db ===" && find /home/greenknight -maxdepth 6 -type f \( -name 'opencode.db' -o -name '*.sqlite' -o -name 'session*.db' \) 2>/dev/null | head -20 && echo "=== usage ledger tail ===" && tail -n 3 ~/.hermes/cache/scratch/usage_ledger_per_request.jsonl 2>/dev/null
=== opencode dirs ===
total 2334128
drwxrwxr-x  7 greenknight greenknight       4096 Nov 27 18:43 .
drwxr-xr-x 38 greenknight greenknight      12288 Nov 22 21:13 ..
-rw-------  1 greenknight greenknight         21 Oct 20 19:59 auth.json
drwxrwxr-x  2 greenknight greenknight       4096 Sep 11 14:37 log
-rw-r--r--  1 greenknight greenknight 1565712384 Nov 27 18:47 opencode.db
-rw-r--r--  1 greenknight greenknight  791392256 Nov 26 20:34 opencode.db.bak-20261126
-rw-r--r--  1 greenknight greenknight      32768 Nov 27 18:47 opencode.db-shm
-rw-r--r--  1 greenknight greenknight      32768 Nov 26 20:34 opencode.db-shm.bak-20261126
-rw-r--r--  1 greenknight greenknight    8338912 Nov 27 18:47 opencode.db-wal
-rw-r--r--  1 greenknight greenknight   24530512 Nov 26 20:34 opencode.db-wal.bak-20261126
drwxrwxr-x  2 greenknight greenknight       4096 Sep 11 14:36 repos
drwxrwxr-x  8 greenknight greenknight       4096 Nov 24 07:59 snapshot
drwxrwxr-x  3 greenknight greenknight       4096 Oct 23 13:38 storage
drwxrwxr-x  2 greenknight greenknight       4096 Nov 27 18:44 tool-output
=== commandcode scratch ===
/home/greenknight/.hermes/cache/scratch/commandcode/shellout/2026-11-27T04-48-36-496Z-fg-fssc50.log
/home/greenknight/.hermes/cache/scratch/commandcode/shellout/2026-11-27T03-37-19-939Z-s0i9e1jn.log
/home/greenknight/.hermes/cache/scratch/commandcode/shellout/2026-11-27T21-07-00-386Z-fg-l7an52.log
/home/greenknight/.hermes/cache/scratch/commandcode/shellout/2026-11-27T16-15-20-485Z-s06y0ejq.log
/home/greenknight/.hermes/cache/scratch/commandcode/shellout/2026-11-27T18-08-12-578Z-fg-q3leru.log
/home/greenknight/.hermes/cache/scratch/commandcode/shellout/2026-11-26T21-09-11-802Z-s0cmqss7.log
/home/greenknight/.hermes/cache/scratch/commandcode/shellout/2026-11-26T21-16-57-341Z-s1i6phh3.log
/home/greenknight/.hermes/cache/scratch/commandcode/shellout/2026-11-27T18-05-31-230Z-fg-qbcokk.log
=== find opencode db ===
/home/greenknight/.local/share/xreader/hsts-storage.sqlite
/home/greenknight/.local/share/ice/firefox/OnlineChat4519/permissions.sqlite
/home/greenknight/.local/share/opencode/opencode.db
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
=== usage ledger tail ===
{"ts": "2026-11-28T00:45:34+00:00", "type": "request_usage", "session_id": "20261127_073434_7b24401f", "model": "~z-ai/glm-flash-latest", "provider": "nous", "base_url": "https://inference-api.nousresearch.com/v1", "response_id": "gen-1795826732-MdNEajqW0HNlDRAhXAQY", "api_call_number": 6, "prompt_tokens": 447785, "input_tokens": 1577, "output_tokens": 27, "cache_read_tokens": 446208, "cache_write_tokens": 0, "reasoning_tokens": 1, "total_tokens": 447812, "estimated_cost_usd": 0.0134445817, "cost_status": "estimated", "cost_source": "provider_models_api", "pricing_version": "openai-compatible-models-api", "api_duration_s": 2.402}
{"ts": "2026-11-28T00:45:44+00:00", "type": "request_usage", "session_id": "20261127_073434_7b24401f", "model": "~z-ai/glm-flash-latest", "provider": "nous", "base_url": "https://inference-api.nousresearch.com/v1", "response_id": "gen-1795826736-IhkCwhXGLJwmbaWdhN8M", "api_call_number": 7, "prompt_tokens": 448303, "input_tokens": 559, "output_tokens": 1064, "cache_read_tokens": 447744, "cache_write_tokens": 0, "reasoning_tokens": 1, "total_tokens": 449367, "estimated_cost_usd": 0.0135389364, "cost_status": "estimated", "cost_source": "provider_models_api", "pricing_version": "openai-compatible-models-api", "api_duration_s": 10.212}
{"ts": "2026-11-28T00:45:50+00:00", "type": "request_usage", "session_id": "20261127_073434_7b24401f", "model": "~z-ai/glm-flash-latest", "provider": "nous", "base_url": "https://inference-api.nousresearch.com/v1", "response_id": "gen-1795826746-nVhPJvO81zF8BM9IFPpG", "api_call_number": 8, "prompt_tokens": 449671, "input_tokens": 391, "output_tokens": 412, "cache_read_tokens": 449280, "cache_write_tokens": 0, "reasoning_tokens": 1, "total_tokens": 450083, "estimated_cost_usd": 0.0135258976, "cost_status": "estimated", "cost_source": "provider_models_api", "pricing_version": "openai-compatible-models-api", "api_duration_s": 5.678}
[0m
[0m$ [0mpython3 -c "
import sqlite3
uri='file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro'
c=sqlite3.connect(uri,uri=True)
print('tables', [r[0] for r in c.execute(\"select name from sqlite_master where type='table'\")])
print('session cols', [r[1] for r in c.execute('pragma table_info(session)')])
for r in c.execute('select id, title, cost, tokens_input, tokens_output, tokens_reasoning, tokens_cache_read, time_created, time_updated from session order by time_updated desc limit 6'):
    print(r)
"
tables ['workspace', 'data_migration', 'account_state', 'account', 'control_account', 'credential', 'event_sequence', 'event', 'permission', 'project_directory', 'project', 'message', 'part', 'session_context_epoch', 'session_input', 'session_message', 'session', 'todo', 'session_share', 'migration']
session cols ['id', 'project_id', 'workspace_id', 'parent_id', 'slug', 'directory', 'path', 'title', 'version', 'share_url', 'summary_additions', 'summary_deletions', 'summary_files', 'summary_diffs', 'metadata', 'cost', 'tokens_input', 'tokens_output', 'tokens_reasoning', 'tokens_cache_read', 'tokens_cache_write', 'revert', 'permission', 'agent', 'model', 'time_created', 'time_updated', 'time_compacting', 'time_archived']
('ses_de064c3a1ffes70p2gZwHzTYl5', 'Seat T1 Transit Geometry Execution Brief', 0.013173966500000002, 146186, 14425, 16446, 2480054, 1795826596958, 1795826881541)
('ses_de064c30affeCl7ndVYyfJH860', 'Seat D1 District Boundaries Execution', 0.005554145, 82703, 5425, 7095, 600320, 1795826597109, 1795826878382)
('ses_de074ed6bffebHzqRM7IqRYTNC', 'Seat Z1 zoning charge execution', 0.0196501285, 109332, 30772, 30852, 4776891, 1795825537685, 1795826116365)
('ses_de0748973ffeTzsOoSQ49eBmLf', 'Find D1 majority-area and geo conventions (@explore subagent)', 0.006346623, 106841, 7298, 6798, 417800, 1795825563276, 1795825643121)
('ses_de07493fcffegJQ5PFSAc40COt', 'Find probe/chunk-log/manifest conventions (@explore subagent)', 0.0046811735, 69386, 9211, 3246, 334970, 1795825560579, 1795825625437)
('ses_de0749bbcffezQMxwuppKPBd0v', 'Find PINS 1-7 and metering conventions (@explore subagent)', 0.0055300934999999996, 105601, 6957, 3463, 246699, 1795825558596, 1795825616451)
[0m
Found current session `ses_de064c3a1ffes70p2gZwHzTYl5`. Measuring final cost and all output shas at close-authoring time.
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && python3 -c "
import sqlite3
c=sqlite3.connect('file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro',uri=True)
r=c.execute('select id,cost,tokens_input,tokens_output,tokens_reasoning,tokens_cache_read,model,time_updated from session where id=?',('ses_de064c3a1ffes70p2gZwHzTYl5',)).fetchone()
print('session',r)
" && echo "=== final output shas ===" && sha256sum t1-source-probe.md t1-rail-lines.geojson t1-stations.geojson t1-pin-station-distance.csv chunk-log.csv build_t1.py verify_t1.py fetch_harness.py close-T1-transit.md bulk/stations-source.json bulk/lines-source.json && echo "=== chunk-log rows ===" && wc -l chunk-log.csv && echo "=== probe sha stable ===" && sha256sum t1-source-probe.md
session ('ses_de064c3a1ffes70p2gZwHzTYl5', 0.013444021500000002, 148631, 14595, 16532, 2579062, '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 1795826884287)
=== final output shas ===
ef00f31dcaf73b0ec237fc0b84142092155a7a4129ba6c7fd6578dbedf6134d9  t1-source-probe.md
5820bbf88c8ed014aa54178eba9bacfcb3d4287ac02f5107248978bfc9064bc1  t1-rail-lines.geojson
d6a95196bc021d5908d455eae2a9e60225f87a39f7c452055122fcea8ddf65cd  t1-stations.geojson
3b9caf6ab3e0906125f7000fd3414fa308174767522eb504942acfc6cd30e71a  t1-pin-station-distance.csv
f0a890cf6cce189ba0f764ef8a4cd6d914d314d0fa17c359b701f9533438eec0  chunk-log.csv
1c9598dd0623539b2740c8a119220740dc178452a1a4cd36e4087ddf52775013  build_t1.py
ea43608fdc4dc4aa8aac6b9414dc73702b0e12d665ea87b716b9f8e57e1c65e2  verify_t1.py
6620a2e32db43f075017a991d926e0165db2a31abdcf909376b361e8e9788766  fetch_harness.py
80b97f1805f76bf8d5b1cc57b0199206360a2a387b38ca3e09261e5bf641ab9b  close-T1-transit.md
cdbeb7438ca85f30301923e61e27bcbc338394e651189c753c5f6c1d9b8fc8e7  bulk/stations-source.json
c1502a651f916f4382a162c18f46c89644a919157c151c45ea49939470d87b89  bulk/lines-source.json
=== chunk-log rows ===
10 chunk-log.csv
=== probe sha stable ===
ef00f31dcaf73b0ec237fc0b84142092155a7a4129ba6c7fd6578dbedf6134d9  t1-source-probe.md
[0m
[0m→ [0mRead attribution/captures/transit-v1/close-T1-transit.md
[0m
[0m← [0mEdit attribution/captures/transit-v1/close-T1-transit.md
Index: /home/greenknight/ward44-model/attribution/captures/transit-v1/close-T1-transit.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/transit-v1/close-T1-transit.md
+++ /home/greenknight/ward44-model/attribution/captures/transit-v1/close-T1-transit.md
@@ -14,22 +14,47 @@
 - Host of record (ONLY): `data.cityofchicago.org`. Datasets: lines `xbyr-jnvx`, stations `3tzw-cg4m`.
 - Source probe written before bulk; receipt `t1-source-probe.md` byte-stable.
 - FETCH LAW: single pinned host; no geocoder, no mirror, no OSM/Wikipedia host, no file-host asset; no unpinned-host fetch of any kind.
 
-## Deliverables (populated at close)
-- pending
+## Deliverables
+| file | sha256 | rows / notes |
+|---|---|---|
+| `t1-source-probe.md` | ef00f31dcaf73b0ec237fc0b84142092155a7a4129ba6c7fd6578dbedf6134d9 | FIRST deliverable; written before bulk; byte-stable (gate and close shas identical) |
+| `t1-rail-lines.geojson` | 5820bbf88c8ed014aa54178eba9bacfcb3d4287ac02f5107248978bfc9064bc1 | 8 ward-intersecting line features, 6 Brown-labeled |
+| `t1-stations.geojson` | d6a95196bc021d5908d455eae2a9e60225f87a39f7c452055122fcea8ddf65cd | 22 stations within R, 14 Brown |
+| `t1-pin-station-distance.csv` | 3b9caf6ab3e0906125f7000fd3414fa308174767522eb504942acfc6cd30e71a | 5,133 axis PIN rows + 4 header comment lines |
+| `chunk-log.csv` | f0a890cf6cce189ba0f764ef8a4cd6d914d314d0fa17c359b701f9533438eec0 | 9 fetch rows (1 discovery + 6 probe + 2 bulk) |
+| `bulk/stations-source.json` | cdbeb7438ca85f30301923e61e27bcbc338394e651189c753c5f6c1d9b8fc8e7 | 145 source station rows |
+| `bulk/lines-source.json` | c1502a651f916f4382a162c18f46c89644a919157c151c45ea49939470d87b89 | 153 source line rows |
+| `build_t1.py` / `verify_t1.py` / `fetch_harness.py` | 1c9598dd0623539b2740c8a119220740dc178452a1a4cd36e4087ddf52775013 / ea43608fdc4dc4aa8aac6b9414dc73702b0e12d665ea87b716b9f8e57e1c65e2 / 6620a2e32db43f075017a991d926e0165db2a31abdcf909376b361e8e9788766 | deterministic build, independent verifier, one-row-per-fetch harness |
+| `close-T1-transit.md` | (this file; sha recorded in ledger/wave-manifest after the marker is appended) | skeleton first, marker last |
 
-## Analysis and census (populated at close)
-- pending
+## Analysis and census
+- Geometry pipeline: CRS84 → EPSG:6454 (metres, verified unit EPSG 9001) before every distance. PIN point = representative interior point of the largest P1 polygon part per PIN10 (tie-break lowest feature index); 5,133/5,133 axis PINs have a P1 point. Reuse OSM/T2 points are NOT used for measurement; their `lines_served` is blank on all 442 rows.
+- Pipeline validation: re-running the same transform on the pinned T2 OSM points reproduces the charge's outside-ward distances exactly — Diversey 6.8≈7 m, Sheridan 132.4≈132 m, Fullerton 828.5≈828 m, Wilson 1148.0≈1148 m, Lawrence 1656.3≈1656 m; Addison/Belmont/Southport/Wellington 0.0 m. CTA-source point coordinates differ from OSM by up to ~30 m, so CTA-source distances to M4 (Diversey 0.0, Sheridan 158.5, Fullerton 844.4, Wilson 1089.5, Lawrence 1633.2 m) are reported as measured source facts, not substituted for the T2 reference. Both are carried as facts.
+- Radius set: 22 of 145 source stations lie within 3,000 m of a P1 ward parcel (STRtree nearest-parcel distance; not a bbox). Includes the in-ward four (Belmont-North Main = Red/Brown/Purple, Southport = Brown, Wellington = Brown/Purple-Express, Addison-North Main = Red) and the edge station Diversey. 14 of the 22 carry Brown identity from the source `lines` field.
+- Coverage facts reconciled: Paulina (source station 1310, 'Brown Line') PRESENT in CTA source, absent from OSM/S7c; Brown-Line Addison is present as 'Addison-Ravenswood' (station 1440, 'Brown Line'), distinct from the in-ward Red-Line 'Addison-North Main' (station 1420). Neither was silently omitted from the Brown nearest column; both are in the 14-station Brown roster. The declared T1-A2 in-ward roster is confirmed by the source `lines` field; the probe's outside expectation 'Sheridan=Red/Brown/Purple' and 'Wilson=Red/Brown/Purple' is refined by the source to Red-only and Red/Purple respectively (Brown membership is source-driven, never invented).
+- Nearest-station and nearest-Brown station are straight-line (not network walk) and always name a station from the declared 22-set / 14-Brown subset. Straight-line only is declared in the CSV header and defect ledger.
+- Band census (nearest-station distance, left-open right-closed at 400/800/1600): LE400 2,570 / 400-800 2,035 / 800-1600 526 / GT1600 2 = 5,133. Each PIN in exactly one band; 0 gaps, 0 double-banded. GT1600 pins 1428209002 and 1428210003 (lakefront) are named, not dropped.
+- 10 axis rows carry the literal address 'UNKNOWN' (no empty/case-variant); all 10 receive a P1 geometry point and are flagged ADDR-UNKNOWN, 0 dropped. Distance range 4.115–1,791.715 m (metre scale; no degree-scaled value).
+- 8 rail-line segments intersect M4; 6 labeled Brown via source `lines` containing 'Brown' (Brown Line explicitly labeled, T1-A2). Bus routes are not captured (OPEN); no ridership/series; no narrative.
 
-## Acceptance / falsifier checklist (populated at close)
-- pending
+## Acceptance / falsifier checklist
+- [x] Probe precedes bulk, byte-stable — receipt written before the two bulk fetches; gate sha ef00f31d…6134d9 = close sha. FALSIFIER not triggered.
+- [x] Distance census 5,133/5,133 valued; unique pins = axis set; one band per pin, sum 5,133. FALSIFIER not triggered.
+- [x] Station conservation — source universe 145 pinned in probe, 22 within R computed from that pinned set; named four + Diversey present; every nearest-station answer names a member of the 22-set; Paulina and Brown-Line Addison present. FALSIFIER not triggered.
+- [x] Determinism — two full builds byte-identical on all three derived files (0 sha drift). FALSIFIER not triggered.
+- [x] Fetch discipline — all 9 chunk-log URLs on the single pinned host; gate chunk-log sha f0a890cf…8eec0 unchanged at close (append-only, 0 row drift); 0 foreign hosts, 0 retries, 0 FAIL-OPEN. FALSIFIER not triggered.
+- Independent verifier (`verify_t1.py`, no build import): INDEPENDENT-PASS CLEAN — 0 failures over 24 checks including band/distance consistency, set membership, metre-scale, UNKNOWN handling, source counts/shas, frozen inputs, probe stability, T2 reference reproduction.
 
-## Chunk-log and fetch discipline (populated at close)
-- pending
+## Chunk-log and fetch discipline
+- `chunk-log.csv` 9 rows: 1 discovery (webfetch catalog, saved text conversion), 6 probe fetches (2 view schemas, 2 five-row samples, 2 count queries), 2 bulk fetches (full 145-station and 153-line captures). One row per fetch, byte-captured, sha per row.
+- Gate sha f0a890cf6cce189ba0f764ef8a4cd6d914d314d0fa17c359b701f9533438eec0 recorded before bulk; re-measured unchanged at close (no fetches after bulk).
+- Host of record only `data.cityofchicago.org`; no CTA developer-static host, GTFS fallback not invoked, no geocoder, no OSM/Wikipedia/file-host fetch. Defects carried: straight-line not network distance; stations layer pinned (not entrances); pre-2009 Brown Line expansion OPEN; PIN point = P1 representative point; declared roster verified against source; radius edge effect surfacing Diversey reported.
 
-## Metering (lane/billing) (populated at close)
+## Metering (lane/billing)
 - Lane/billing (verbatim from brief): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi.
-- pending: session id and measured `usage.costUsd`.
+- Session `ses_de064c3a1ffes70p2gZwHzTYl5` (title "Seat T1 Transit Geometry Execution Brief"); cap 80; flash tier.
+- `usage.costUsd` measured from opencode session DB `session.cost` at close-authoring time: **0.013444021500000002** (tokens in 148,631 / out 14,595 / reasoning 16,532 / cache read 2,579,062). DB `model` field records `tencent/hy4-flash` / provider `openrouter`; the brief lane line is kept verbatim above and not overwritten by the DB field. R-B3: measured value, no estimate fabricated.
 
 ## Completion marker
 - pending (appended LAST)

[0m
[0m← [0mEdit attribution/captures/transit-v1/close-T1-transit.md
Index: /home/greenknight/ward44-model/attribution/captures/transit-v1/close-T1-transit.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/transit-v1/close-T1-transit.md
+++ /home/greenknight/ward44-model/attribution/captures/transit-v1/close-T1-transit.md
@@ -56,5 +56,5 @@
 - Session `ses_de064c3a1ffes70p2gZwHzTYl5` (title "Seat T1 Transit Geometry Execution Brief"); cap 80; flash tier.
 - `usage.costUsd` measured from opencode session DB `session.cost` at close-authoring time: **0.013444021500000002** (tokens in 148,631 / out 14,595 / reasoning 16,532 / cache read 2,579,062). DB `model` field records `tencent/hy4-flash` / provider `openrouter`; the brief lane line is kept verbatim above and not overwritten by the DB field. R-B3: measured value, no estimate fabricated.
 
 ## Completion marker
-- pending (appended LAST)
+- Status COMPLETE — all sections appended; marker appended LAST. Close written — **DONE-T1**.

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/transit-v1 && sha256sum close-T1-transit.md && echo "=== tail marker ===" && tail -n 3 close-T1-transit.md && echo "=== manifest cols ===" && head -n 1 ../analysis/wave-manifest.csv
ad774d444ab3cbeec05dbe0b05824c01cba36058fdddb4c594a5e34476afc76b  close-T1-transit.md
=== tail marker ===

## Completion marker
- Status COMPLETE — all sections appended; marker appended LAST. Close written — **DONE-T1**.
=== manifest cols ===
head: cannot open '../analysis/wave-manifest.csv' for reading: No such file or directory
[0m
Close marker appended; final close sha `ad774d44…76b`. Appending ledger row and wave-manifest rows for each output.
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import csv, hashlib, os

close_sha = hashlib.sha256(open('attribution/captures/transit-v1/close-T1-transit.md','rb').read()).hexdigest()

ledger = """
## Attribution wave — T1 transit-geometry capture leg (2026-11-27) — DONE-T1
- Seat T1 — CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1; charge sha256 025c33ba81835b70da24903e907af0084e72f822f9264db846338eeaa7f0919f (sha16 pin 025c33ba81835b70 verified FIRST ACTION). All 3 frozen inputs (M4 cccea265…6029ff56, axis bd462753…8a79, P1 ad5624e6…f5e69c74) + 2 reuse artifacts (w44_transit_points 9232082a…437de0af3, T2-rail-stations f7786ee7…b106babe) sha-verified at gate and re-measured at close: 0 drift.
- Lane/billing (verbatim from brief): this seat runs on the cmd (Command Code CLI) lane → api.commandcode.ai → GOAT plan. Not Nous, not OpenRouter, not Xiaomi. Session ses_de064c3a1ffes70p2gZwHzTYl5 persisted; `usage.costUsd` 0.013444021500000002 measured from opencode session DB `session.cost` at close-authoring time (tokens in 148,631 / out 14,595 / reasoning 16,532 / cache read 2,579,062; DB model field tencent/hy4-flash / provider openrouter recorded, brief lane line kept verbatim). Cap 80; flash tier. Write-first probe + close skeleton, marker last.
- DELIVERABLE: `attribution/captures/transit-v1/` — t1-source-probe.md (ef00f31d…6134d9, written first, byte-stable), t1-rail-lines.geojson (8 ward-intersecting features, 6 Brown-labeled, sha 5820bbf8…64bc1), t1-stations.geojson (22 stations within R, 14 Brown, sha d6a95196…f65cd), t1-pin-station-distance.csv (5,133 rows, sha 3b9caf6a…d30e71a), chunk-log.csv (9 fetch rows, sha f0a890cf…8eec0), bulk/stations-source.json (145, sha cdbeb743…c8e7) + bulk/lines-source.json (153, sha c1502a65…b89), build/verify/fetch harnesses, close (ad774d44…76b). Eleven T1-* rows appended to wave-manifest.csv.
- SOURCE: single allowed host data.cityofchicago.org; datasets 3tzw-cg4m (CTA 'L' Rail Stations, 145 points, August 2024 vintage) and xbyr-jnvx (CTA 'L' Rail Lines, 153 multiline features, July 2024 vintage); license "See Terms of Use" / attribution City of Chicago / Data Owner Chicago Transit Authority / provenance OFFICIAL. Join fields station_id+longname and source `lines`/`legend` verified on 5-row samples. 1 discovery + 6 probe + 2 bulk fetches, 0 retries, 0 foreign hosts, 0 geocoder. Shapefile consumed as Socrata GeoJSON resource of the same pinned dataset ids (declared interpretation).
- FINDINGS (facts only): EPSG:6454 metres; PIN point = largest-part P1 representative interior point; pipeline reproduces T2 reference distances exactly (Diversey 7 m, Sheridan 132 m, Fullerton 828 m, Wilson 1,148 m, Lawrence 1,656 m, in-ward four 0 m) while CTA-source points differ by ≤30 m and are reported separately. Radius R=3,000 m from any P1 parcel (not bbox) yields 22 stations; in-ward four confirmed (Addison-North Main=Red, Belmont-North Main=Red/Brown/Purple, Southport=Brown, Wellington=Brown/Purple-Express), Diversey surfaced. Coverage: Paulina (1310, Brown) and Brown-Line Addison ('Addison-Ravenswood' 1440, Brown) PRESENT in CTA source, absent from OSM/S7c — both in the 14-station Brown roster, never silently omitted; probe outside-roster expectations Sheridan/Wilson refined by source to Red and Red/Purple. Band census LE400 2,570 / 400-800 2,035 / 800-1600 526 / GT1600 2 = 5,133, one band per pin, GT1600 pins 1428209002 and 1428210003 named. 10 ADDR-UNKNOWN pins flagged with geometry, 0 dropped; distance range 4.115–1,791.715 m. 8 rail segments intersect M4, 6 Brown-labeled. No bus/ridership/narrative.
- ACCEPTANCE: all 4 charge falsifiers PASS; two full builds byte-identical (3 derived shas, 0 drift); independent verifier INDEPENDENT-PASS CLEAN (0 failures over 24 checks); probe byte-stable; chunk-log gate sha is the unchanged close sha (0 row/byte drift); parents byte-unchanged; R-B3 facts only. Close: attribution/captures/transit-v1/close-T1-transit.md — DONE-T1.
"""
with open('ledger.md','a',encoding='utf-8') as fh:
    fh.write(ledger)

stage='attribution/captures/transit-v1/'
rows=[
 ('T1-PROBE','CAPTURE','ATTR-T1-TRANSIT','resource/api views schemas + samples','probe before bulk; single pinned host','dataset_id;host;format;size;license;join field;downloaded sha;roster',1,'2026-11-27',stage+'t1-source-probe.md','ef00f31dcaf73b0ec237fc0b84142092155a7a4129ba6c7fd6578dbedf6134d9',1),
 ('T1-LINES','CAPTURE','xbyr-jnvx','resource/xbyr-jnvx.json','ward-intersecting; Brown labeled','lines;description;type;legend;shape_len;t1_label',1,'2026-11-27',stage+'t1-rail-lines.geojson','5820bbf88c8ed014aa54178eba9bacfcb3d4287ac02f5107248978bfc9064bc1',8),
 ('T1-STATIONS','CAPTURE','3tzw-cg4m','resource/3tzw-cg4m.json','within 3000 m of any P1 parcel; EPSG:6454','station_id;longname;lines;in_ward;dist_to_m4_m;dist_to_nearest_parcel_m;brown_line',1,'2026-11-27',stage+'t1-stations.geojson','d6a95196bc021d5908d455eae2a9e60225f87a39f7c452055122fcea8ddf65cd',22),
 ('T1-DIST','ANALYSIS','ATTR-T1-TRANSIT','','straight-line EPSG:6454; bands LE400/400-800/800-1600/GT1600','pin10;nearest_station;nearest_brown_station;dist_m;band;addr_flag',1,'2026-11-27',stage+'t1-pin-station-distance.csv','3b9caf6ab3e0906125f7000fd3414fa308174767522eb504942acfc6cd30e71a',5133),
 ('T1-BULK-ST','CAPTURE','3tzw-cg4m','resource/3tzw-cg4m.json?$limit=1000','full source capture','the_geom;station_id;longname;lines;address;legend',1,'2026-11-27',stage+'bulk/stations-source.json','cdbeb7438ca85f30301923e61e27bcbc338394e651189c753c5f6c1d9b8fc8e7',145),
 ('T1-BULK-LN','CAPTURE','xbyr-jnvx','resource/xbyr-jnvx.json?$limit=1000','full source capture','the_geom;lines;description;type;legend;shape_len',1,'2026-11-27',stage+'bulk/lines-source.json','c1502a651f916f4382a162c18f46c89644a919157c151c45ea49939470d87b89',153),
 ('T1-CHUNKLOG','CAPTURE','ATTR-T1-TRANSIT','','one row per fetch; single pinned host','url;purpose;status;bytes;sha256_of_saved_sample',1,'2026-11-27',stage+'chunk-log.csv','f0a890cf6cce189ba0f764ef8a4cd6d914d314d0fa17c359b701f9533438eec0',9),
 ('T1-BUILD','CAPTURE','ATTR-T1-TRANSIT','','deterministic build harness','rep point;radius set;nearest;bands',1,'2026-11-27',stage+'build_t1.py','1c9598dd0623539b2740c8a119220740dc178452a1a4cd36e4087ddf52775013',1),
 ('T1-VERIFY','CAPTURE','ATTR-T1-TRANSIT','','independent verifier; 24 checks','census;bands;sets;shas;fetch discipline',1,'2026-11-27',stage+'verify_t1.py','ea43608fdc4dc4aa8aac6b9414dc73702b0e12d665ea87b716b9f8e57e1c65e2',1),
 ('T1-FETCH','CAPTURE','ATTR-T1-TRANSIT','','byte-capture harness; bounded retries 3','url;purpose;bytes;sha256',1,'2026-11-27',stage+'fetch_harness.py','6620a2e32db43f075017a991d926e0165db2a31abdcf909376b361e8e9788766',1),
 ('T1-CLOSE','CAPTURE','ATTR-T1-TRANSIT','','seat close; marker DONE-T1 appended last','gate;censuses;acceptance;metering;marker',1,'2026-11-27',stage+'close-T1-transit.md',close_sha,1),
]
with open('attribution/analysis/wave-manifest.csv','a',newline='',encoding='utf-8') as fh:
    w=csv.writer(fh,lineterminator='\n')
    for r in rows:
        w.writerow(r)
print('close_sha',close_sha)
print('ledger appended; manifest rows appended:',len(rows))
PY
close_sha ad774d444ab3cbeec05dbe0b05824c01cba36058fdddb4c594a5e34476afc76b
ledger appended; manifest rows appended: 11
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== close sha now ===" && sha256sum attribution/captures/transit-v1/close-T1-transit.md && echo "=== manifest T1 rows ===" && grep -c '^T1-' attribution/analysis/wave-manifest.csv && tail -n 2 attribution/analysis/wave-manifest.csv && echo "=== ledger T1 line ===" && grep -c 'DONE-T1' ledger.md
=== close sha now ===
ad774d444ab3cbeec05dbe0b05824c01cba36058fdddb4c594a5e34476afc76b  attribution/captures/transit-v1/close-T1-transit.md
=== manifest T1 rows ===
11
T1-FETCH,CAPTURE,ATTR-T1-TRANSIT,,byte-capture harness; bounded retries 3,url;purpose;bytes;sha256,1,2026-11-27,attribution/captures/transit-v1/fetch_harness.py,6620a2e32db43f075017a991d926e0165db2a31abdcf909376b361e8e9788766,1
T1-CLOSE,CAPTURE,ATTR-T1-TRANSIT,,seat close; marker DONE-T1 appended last,gate;censuses;acceptance;metering;marker,1,2026-11-27,attribution/captures/transit-v1/close-T1-transit.md,ad774d444ab3cbeec05dbe0b05824c01cba36058fdddb4c594a5e34476afc76b,1
=== ledger T1 line ===
16
[0m
DONE-T1
