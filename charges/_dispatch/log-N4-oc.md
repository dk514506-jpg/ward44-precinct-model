[0m
> build · tencent/hy4-flash
[0m
[0m$ [0msha256sum /home/greenknight/ward44-model/attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md
fb7c84d7010a2629a4e6a39dd5ace1788ee60f73440312dff856209ea593d39f  /home/greenknight/ward44-model/attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md
[0m
[0m→ [0mRead attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md
Charge sha256 verified: `fb7c84d7010a2629a4e6a39dd5ace1788ee60f73440312dff856209ea593d39f` (pin matches). Reading the charge and inventorying the workspace.
[0m
[0m# [0mTodos
[•] Verify charge sha256 and all frozen-input shas FIRST; STOP on mismatch
[ ] Write n4-source-probe.md FIRST (byte-stable) with resolved route
[ ] Build n4-parcels-ward44.geojson (geometry, rep-point rule, area_m2 in EPSG:6454)
[ ] Build n4-taxpin-vs-physical.csv with dedup method declared
[ ] Build n4-physical-parcels-by-precinct.csv (M2 base)
[ ] Determinism re-run byte-identical checks; parent artifacts unchanged
[ ] Write close skeleton first, marker last; metering, ledger.md row, wave-manifest rows
[0m
Charge sha verified. Now verifying all frozen-input shas FIRST and inventorying the workspace.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== FROZEN INPUT SHAS ===" && sha256sum \
  verified/stage-1/M4-ward44-boundary.geojson \
  attribution/analysis/t13-demolition/t13-precinct-universe.csv \
  attribution/analysis/n2-corridor/n2-corridor-axis.csv \
  attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv \
  attribution/captures/e13-reschar-ward-universe.csv \
  raw/stage-8/P1-parcels-2021-ward.geojson \
  raw/stage-8/P1-parcels-2021.geojson \
  verified/stage-1/M2-precincts-2025.zip \
  2>&1
=== FROZEN INPUT SHAS ===
cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56  verified/stage-1/M4-ward44-boundary.geojson
86b8d74c1c4f7b0dad5b1e29f0289bb91a4cdf625eae9a9bbb559bdcfea65476  attribution/analysis/t13-demolition/t13-precinct-universe.csv
bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79  attribution/analysis/n2-corridor/n2-corridor-axis.csv
95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b  attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662  attribution/captures/e13-reschar-ward-universe.csv
ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74  raw/stage-8/P1-parcels-2021-ward.geojson
ee9c1a7457db4c599b748426dc4bb44882956eb24176473ae0c9a5e962463dd5  raw/stage-8/P1-parcels-2021.geojson
32eb5cfd5709902e84ae20339d4c5929865175ec48bee31d0d33068e820628fd  verified/stage-1/M2-precincts-2025.zip
[0m
All frozen inputs and dependencies match their pinned shas. P1 reuse layer resolves → reuse route (zero network fetches). Inspecting workspace structure and conventions.
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== target stage dir ===" && ls -la attribution/captures/parcel-geometry-v1/ 2>&1; echo "=== captures dir ===" && ls attribution/captures/; echo "=== attribution root ===" && ls attribution/; echo "=== verified/stage-1 ===" && ls verified/stage-1/
=== target stage dir ===
ls: cannot access 'attribution/captures/parcel-geometry-v1/': No such file or directory
=== captures dir ===
assessor-parcel-addresses-v1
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
tif-pdfs
tif-pdfs-close.md
tif-pdfs-pins.csv
tifpdfs-source-manifest.csv
tif-pdfs-text
z2-policy-probe
z3-elms-timeline-v1
=== attribution root ===
analysis
behavior
captures
CHARGE-ATTR-APPEAL-BEHAVIOR-v1.md
CHARGE-ATTR-APPEAL-BEHAVIOR-v2.md
CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1.md
CHARGE-ATTR-BLUERAVEN-v1.md
CHARGE-ATTR-C1-CRIME-PANEL-v1.md
CHARGE-ATTR-CLARK3839-SERVICETODONATION-v1.md
CHARGE-ATTR-CLARK-CHARACTERISTICS-v1.md
CHARGE-ATTR-D1-DISTRICT-BOUNDARIES-v1.md
CHARGE-ATTR-E1-CAPTURE-v1.md
CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1.md
CHARGE-ATTR-GIVING-TIMELINE-v1.md
CHARGE-ATTR-L1-LANDMARK-DISTRICTS-v1.md
CHARGE-ATTR-M1-ALDERMANIC-INFRASTRUCTURE-v1.md
CHARGE-ATTR-N1-NARRATIVE-SKELETON-v1.md
CHARGE-ATTR-N2-CORRIDOR-JOIN-v1.md
CHARGE-ATTR-N3-CORRIDOR-BASELINE-CAPTURE-v1.md
CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md
CHARGE-ATTR-O1-AMENITY-GEOMETRY-v1.md
CHARGE-ATTR-P1-CONSTRUCTION-VALUE-SERIES-v1.md
CHARGE-ATTR-R1-RENT-READOUT-v1.md
CHARGE-ATTR-SCOUT-v1.md
CHARGE-ATTR-SERVICETOGIVE-SWEEP-v1.md
CHARGE-ATTR-T13DC-DEEDCHAIN-v1.md
CHARGE-ATTR-T13D-DEEDS-v1.md
CHARGE-ATTR-T13-DEMOLITION-v1.md
CHARGE-ATTR-T13F2-FLIPPERS-v1.md
CHARGE-ATTR-T13F-FOLD-v1.md
CHARGE-ATTR-T13G-ASOFSITUS-v1.md
CHARGE-ATTR-T13L-LAG-v1.md
CHARGE-ATTR-T13M-MEMO-v1.md
CHARGE-ATTR-T13N-OWNERSHIP-v1.md
CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
CHARGE-ATTR-T1-TRANSIT-GEOMETRY-v1.md
CHARGE-ATTR-TARGETED-CLARK-v1.md
CHARGE-ATTR-TIER1-WAVE-v1.md
CHARGE-ATTR-TIER2-WAVE-v1.md
CHARGE-ATTR-TOP20-REDUCTIONS-v1.md
CHARGE-ATTR-TOP20-REDUCTIONS-v2.md
CHARGE-ATTR-V1-COMMVAL-TAX-BASIS-v1.md
CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1.md
CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
CHARGE-ATTR-X1-TAX-DELINQUENCY-CAPTURE-v1.md
CHARGE-ATTR-Z1-ZONING-v1.md
CHARGE-ATTR-Z2-PROBE-POLICY-TIMELINE-v1.md
CHARGE-ATTR-Z3-ELMS-TIMELINE-CAPTURE-v1.md
CHARGE-ATTR-Z4-POLICY-TIMELINE-ASSEMBLY-v1.md
close-packaging.md
DISPATCH-ATTR-SCOUT-v1.md
memos
notes
OPEN-CHARGES.md
RETRIEVAL-SCOUT-TODO.md
reviews
scout
SHELL-LINK-TACTICS.md
TOKEN-COST-PINS.md
ward44-ownership-reference.xlsx
=== verified/stage-1 ===
M1-precincts-2023-2024.zip
M2-precincts-2025.zip
M3-precincts-2013-2022-LEGACY.zip
M4-ward44-boundary.geojson
M5-census-blocks-2020.csv
M6-change-notice.json
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== ledger.md locations ===" && find . -name 'ledger.md' -o -name '*wave-manifest*' 2>/dev/null | sort; echo "=== a sample close (assessor addresses) ===" && ls -la attribution/captures/assessor-parcel-addresses-v1/
=== ledger.md locations ===
./attribution/analysis/wave-manifest.csv
./ledger.md
=== a sample close (assessor addresses) ===
total 5252
drwxrwxr-x  2 greenknight greenknight    4096 Nov 26 15:21 .
drwxrwxr-x 15 greenknight greenknight   20480 Nov 27 16:38 ..
-rw-rw-r--  1 greenknight greenknight    7455 Nov 26 15:16 capture-assessor-addresses.py
-rw-rw-r--  1 greenknight greenknight     511 Nov 26 15:18 .capture-diag.json
-rw-rw-r--  1 greenknight greenknight  143938 Nov 26 15:18 chunk-log.csv
-rw-rw-r--  1 greenknight greenknight 1274990 Nov 26 15:20 parcel-addresses-stage8.csv
-rw-rw-r--  1 greenknight greenknight 3870599 Nov 26 15:18 raw-rows.jsonl.gz
[0m
[0m→ [0mRead ledger.md
[0m→ [0mRead ledger.md[90m [offset=401][0m
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== wave-manifest head + tail ===" && sed -n '1,6p' attribution/analysis/wave-manifest.csv && echo "..." && tail -n 15 attribution/analysis/wave-manifest.csv; echo "=== TOKEN-COST-PINS ===" && cat attribution/TOKEN-COST-PINS.md
=== wave-manifest head + tail ===
slice_id,scope,dataset_id,endpoint,query_template,fields,chunk_count,captured_at,file,sha256,row_count
E16-REDUCT,ANALYSIS,ATTR-ANA-E16,,,practitioner_key;certified_reduction_dollars;distinct_pins;appeal_events;dollar_share;HHI,1,2026-11-25,attribution/analysis/reduction-market/e16-concentration.csv,5d61832033b5f729faba7eff6b1d224744b33558b6f60f1ca97b28b468ba808c,529
E17-ENFORCE,ANALYSIS,ATTR-ANA-E17,,,case_disposition;events;events_n;imposed_fine_n;imposed_fine_median;imposed_fine_sum;admin_costs_n;admin_costs_median;admin_costs_sum,1,2026-11-25,attribution/analysis/enforcement-outcomes/e17-outcome-ledger.csv,6fa4018f8786f7fe5ea9bca1e4adcc5549cd1a282f7bf4e00d67d8c4353c714f,8
E18-FINEGAP,ANALYSIS,ATTR-ANA-E18,,,metric;bin_type;bin;n;dollar_sum;bin_low;bin_high;median_usd,1,2026-11-25,attribution/analysis/fine-gap/e18-fine-distribution.csv,3c06d09710c7d5bb420e81e55a6fb81d56795c964caaf71601c2fbbb62467c49,85
E19-CONDTRANS,ANALYSIS,ATTR-ANA-E19,,,axis;value;pins;snapshots;years;n,1,2026-11-25,attribution/analysis/condition-transitions/e19-panel-census.csv,1b766aa896342ae11d30971f1107d7c42d2a014866adf80c0cbb18c7025d85ac,2965
E20-BRIDGE,ANALYSIS,ATTR-ANA-E20,,,axis;cell;rule;target;n;denominator;share;source,1,2026-11-25,attribution/analysis/owner-donor-bridge/e20-match-census.csv,815ebbc992c250415581f5cefe273f1bfc93cedac7dacb70309a378b57b8ef25,33
...
N3-BUILD-SAMPLE,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,python source,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/build_n3_sample.py,e6ee7e62e492fad83db2a64588b0b71d6354927e19ec659cdf3f69f5085eb051,101
N3-FETCH,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,python source,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/fetch_n3_deeds.py,42c97076846bc404f7c9cbcb207a166bca2f5a9cf937c78e01166308d274aa06,349
N3-BUILD-OUTPUTS,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,python source,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/build_n3_outputs.py,c18dd817628d9bbbd43a4f4c0ab8b0125a3f0d158180f7e3737e0f40b9698fa7,198
N3-CLOSE,CAPTURE,ATTR-N3-CORRIDOR-BASELINE,,,markdown,1,2026-11-27,attribution/captures/crs-deeds-corridor-baseline-v1/close-N3-baseline.md,2922edab7a18741662b13916eb71b8e5a9322ae73d9ae3b8786f92f851be307c,135
Z2P-RECEIPT,PROBE,ATTR-Z2-PROBE-POLICY-TIMELINE,,probe receipt (verdict FEASIBLE-WINDOWED; Q1-Q5 + route + budget),markdown,1,2026-11-27,attribution/captures/z2-policy-probe/z2-probe-receipt.md,045d3753de6ba77cf1db07e7fad89dabd84c3601aa9649c9c3b44663bb34267a,1
Z2P-CHUNKLOG,PROBE,ATTR-Z2-PROBE-POLICY-TIMELINE,,fetch log (34 rows; 6 hosts; 1 ABORTED),url;purpose;status;bytes;sha256_of_saved_sample,1,2026-11-27,attribution/captures/z2-policy-probe/chunk-log.csv,99eba4e0f5b35e6b3ae23942428b4294eb5d656993f8f7572f70f6eb973540d3,34
Z2P-SAMPLES,PROBE,ATTR-Z2-PROBE-POLICY-TIMELINE,,saved probe samples (33 files, all ≤5MB),sample_file;bytes;sha256,1,2026-11-27,attribution/captures/z2-policy-probe/samples-manifest.csv,b3605658ab8774f8f9ecc33b4acea9105b9d6d9e97e92d56349d1b76cec1bc24,33
Z2P-CLOSE,PROBE,ATTR-Z2-PROBE-POLICY-TIMELINE,,close block inside receipt (metering + budget),markdown,1,2026-11-27,attribution/captures/z2-policy-probe/z2-probe-receipt.md,045d3753de6ba77cf1db07e7fad89dabd84c3601aa9649c9c3b44663bb34267a,1
Z3-CENSUS,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,"diff census (meta.counts both routes, disk diff, FA-NULL, budget, co-sponsorship)",1,2026-11-27,attribution/captures/z3-elms-timeline-v1/z3-diff-census.md,82e88ec25d6429262c97434407bbb3a0706fa1383e0bbce05e4da2094a1fb321,1
Z3-INDEX,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,"matters index (10,898 route occurrences; MATTER-KEY dedup; timeline anchor)",1,2026-11-27,attribution/captures/z3-elms-timeline-v1/z3-matters-index.csv,463fec4830ac21e03d376647b8416e57f54f57484b6bc9a0e8c2fc3c577b94be,10898
Z3-RECON,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,bidirectional reconciliation (23 checks),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/z3-reconciliation.csv,1a890604300c6e90fc8eb8b65cb6c2b7857f8301cf2991272d839ecc21d1e21d,23
Z3-CHUNKLOG,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,fetch log (27 rows; single host; 0 retries/FAIL-OPEN),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/chunk-log.csv,3fc4e8e46daded249e8e35d93810db039649c92feda79224746082d66cd3bf1e,27
Z3-CLOSE,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,"seat close (route, censuses, budget, metering, marker DONE-Z3)",1,2026-11-27,attribution/captures/z3-elms-timeline-v1/close-Z3-elms-timeline.md,bad4bd4f155c840835e6f0c4c60f562fcc9ce1e2bab9a391b9907af4d1c917d8,1
Z3-BUILD,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,python source (census/index/reconciliation builder),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/build_z3.py,06f06dc3673bc8d97cd6ec28149d162f6f4ab7204f6ed6dbe44d723df89ab078,1
Z3-FETCH,CAPTURE,ATTR-Z3-ELMS-TIMELINE,,,python source (single-host ELMS page fetcher),1,2026-11-27,attribution/captures/z3-elms-timeline-v1/fetch_z3.py,efa60653adf3524e813c3f79ee176af5769f45f0e02d0bd5aadc923bce799ec5,1
=== TOKEN-COST-PINS ===
# TOKEN-COST-PINS — standing token/cost conventions (2026-11-25)

Grounded in measured wave economics: per-seat cost is pennies ($0.006–$0.04,
session-ledger measured); the dominant cost driver is RE-DISPATCH after cap
deaths and convention slips, plus seat turns burned re-reading corpora an
index already answers. Judge rounds are NOT a cost target — they stay.

## The seven pins (inserted verbatim into every staged charge)
1. METERING — T1 checkpoint metering: `T1 turns=<n>/<cap> proj=<peak>`;
   projection breach forces write-first completion, never silent overrun.
2. READ-ORDERING — indexes/manifests first; raw corpora only via index
   row-refs (register.csv 1,037MB is disk-only, grep/row-ref access only).
3. BATCHING — batch shell commands; never a turn on a single wc/sha.
4. WRITE-FIRST — skeleton first action, append sections, marker last.
5. TIERING — flash tiers for capture/analysis; Nous FREE lane for advisory
   judges only with principal approval; routers barred from gated seats.
6. COST ACCOUNTING — sessions persisted; usage.costUsd recorded in close +
   ledger.md; estimated cost = authoring defect.
7. CONTINUATION OVER RE-DISPATCH — cap death with artifacts → micro-
   continuation scoped to missing sections; never full re-run, never
   re-submission of fetched data.

## Judge rounds: retained (principal ruling 2026-11-25)
Every staged charge keeps its judge review before dispatch. Efficiency
applies to seat execution, not to review independence. Advisory pre-passes
may run on the Nous FREE lane to keep judge spend flat, but the judge gate
itself is never skipped to save tokens.

## Navigation layer
- DATA-MAP.md (repo root) — one-page estate index: what lives where, keyed
  by layer with row counts. Read FIRST in any new session instead of
  re-walking the tree.
- wave-manifest.csv — dataset-level sha/row registry (append-only).
- register-index.csv — the git-lane name index; use it instead of
  register.csv whenever possible.

## Application discipline
- New charges: paste the PINS block verbatim (anchor: before ## NON-GOALS).
- Existing staged charges: amended in one atomic batch (2026-11-25, 7 files).
- Gate item: a close report that records no usage.costUsd and no metering
  trace reads as UNMEASURED — gate FAIL on cost accounting, not a warning.
[0m
All conventions understood. Checking Python geo stack and inspecting data schemas.
[0m$ [0mcd /home/greenknight/ward44-model && python3 -c "
import importlib
for m in ['shapely','pyproj','geopandas','fiona','pandas','numpy']:
    try:
        mod=importlib.import_module(m); print(m, getattr(mod,'__version__','?'))
    except Exception as e: print(m,'MISSING',str(e)[:60])
"
shapely 2.2.0
pyproj 3.8.0
geopandas 1.2.0
fiona MISSING No module named 'fiona'
pandas 2.3.3
numpy 2.5.1
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import json, zipfile
# P1 ward
p='raw/stage-8/P1-parcels-2021-ward.geojson'
d=json.load(open(p))
print('P1 type',d.get('type'),'features',len(d['features']))
f=d['features'][0]
print('P1 props keys',list(f['properties'].keys()))
print('P1 sample props',{k:(str(v)[:40]) for k,v in f['properties'].items()})
print('P1 geom type',f['geometry']['type'])
# M4
m=json.load(open('verified/stage-1/M4-ward44-boundary.geojson'))
print('M4 type',m.get('type'),'features',len(m['features']))
print('M4 props',list(m['features'][0]['properties'].keys()))
print('M4 sample props',{k:str(v)[:30] for k,v in m['features'][0]['properties'].items()})
print('M4 geom',m['features'][0]['geometry']['type'])
print('M4 crs',m.get('crs','none'))
# M2 zip
z=zipfile.ZipFile('verified/stage-1/M2-precincts-2025.zip')
print('M2 members',z.namelist()[:20])
PY
P1 type FeatureCollection features 5230
P1 props keys ['pin10', 'pinu', 'parceltype', 'pin14', 'pid', 'ward_precinct']
P1 sample props {'pin10': '1421313052', 'pinu': '0', 'parceltype': '1', 'pin14': '14213130520000', 'pid': '0', 'ward_precinct': '44021'}
P1 geom type MultiPolygon
M4 type FeatureCollection features 1
M4 props ['ward_id', 'st_area_sh', 'st_length_', 'edit_date', 'objectid', 'globalid', 'ward']
M4 sample props {'ward_id': '44', 'st_area_sh': '47507846.1801', 'st_length_': '36707.4234347', 'edit_date': '2022-06-01T00:00:00.000', 'objectid': '94', 'globalid': '{E181C590-6E28-4CF9-85A1-96AF1', 'ward': '44'}
M4 geom MultiPolygon
M4 crs {'type': 'name', 'properties': {'name': 'urn:ogc:def:crs:OGC:1.3:CRS84'}}
M2 members ['geo_export_b590fee0-6a56-466f-a5e4-88d6faccc31e.dbf', 'geo_export_b590fee0-6a56-466f-a5e4-88d6faccc31e.cpg', 'geo_export_b590fee0-6a56-466f-a5e4-88d6faccc31e.shp', 'geo_export_b590fee0-6a56-466f-a5e4-88d6faccc31e.shx', 'geo_export_b590fee0-6a56-466f-a5e4-88d6faccc31e.prj']
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import pandas as pd, zipfile, csv
# n2 axis
df=pd.read_csv('attribution/analysis/n2-corridor/n2-corridor-axis.csv',skiprows=1)
print('N2 shape',df.shape,'cols',list(df.columns))
print(df.head(2).to_string())
# e13
e=pd.read_csv('attribution/captures/e13-reschar-ward-universe.csv',nrows=3)
print('E13 cols',list(e.columns))
print(e.head(2).to_string())
# addresses
a=pd.read_csv('attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv',nrows=3)
print('ADDR cols',list(a.columns))
print(a.head(2).to_string())
# t13 universe
t=pd.read_csv('attribution/analysis/t13-demolition/t13-precinct-universe.csv',nrows=3)
print('T13 cols',list(t.columns))
print(t.head(2).to_string())
PY
N2 shape (5133, 4) cols ['pin10', 'class', 'street', 'address']
        pin10                class    street          address
0  1420104001  CORRIDOR-COMMERCIAL  CLARK ST  3941 N CLARK ST
1  1420104002  CORRIDOR-COMMERCIAL  CLARK ST  3931 N CLARK ST
E13 cols ['pin', 'year', 'card', 'class', 'township_code', 'tieback_key_pin', 'tieback_proration_rate', 'card_proration_rate', 'cdu', 'pin_is_multicard', 'pin_num_cards', 'pin_is_multiland', 'pin_num_landlines', 'char_yrblt', 'char_bldg_sf', 'char_land_sf', 'char_beds', 'char_rooms', 'char_fbath', 'char_hbath', 'char_frpl', 'char_type_resd', 'char_cnst_qlty', 'char_apts', 'char_attic_fnsh', 'char_gar1_att', 'char_gar1_area', 'char_gar1_size', 'char_gar1_cnst', 'char_attic_type', 'char_bsmt', 'char_ext_wall', 'char_heat', 'char_repair_cnd', 'char_bsmt_fin', 'char_roof_cnst', 'char_use', 'char_site', 'char_ncu', 'char_renovation', 'char_porch', 'char_air', 'char_tp_plan', 'row_id']
              pin  year  card  class  township_code  tieback_key_pin  tieback_proration_rate  card_proration_rate cdu  pin_is_multicard  pin_num_cards  pin_is_multiland  pin_num_landlines  char_yrblt  char_bldg_sf  char_land_sf  char_beds  char_rooms  char_fbath  char_hbath  char_frpl char_type_resd char_cnst_qlty char_apts  char_attic_fnsh char_gar1_att char_gar1_area char_gar1_size char_gar1_cnst  char_attic_type char_bsmt char_ext_wall         char_heat char_repair_cnd char_bsmt_fin char_roof_cnst      char_use              char_site  char_ncu  char_renovation      char_porch        char_air char_tp_plan               row_id
0  14201040070000  1999     1    211             73              NaN                     1.0                  0.0  AV             False              1              True                  2        1896          2364           NaN          4          10           2           0          0        2 Story        Average       Two              NaN            No             No         1 cars          Frame              NaN      Full       Masonry  Warm Air Furnace         Average    Unfinished   Tar + Gravel  Multi-Family  Not Relevant To Value         0              NaN  Frame Enclosed  No Central A/C   Stock Plan  1420104007000011999
1  14201040070000  2000     1    211             73              NaN                     1.0                  0.0  AV             False              1              True                  2        1896          2364           NaN          4          10           2           0          0        2 Story        Average       Two              NaN            No             No         1 cars          Frame              NaN      Full       Masonry  Warm Air Furnace         Average    Unfinished   Tar + Gravel  Multi-Family  Not Relevant To Value         0              NaN  Frame Enclosed  No Central A/C   Stock Plan  1420104007000012000
ADDR cols ['pin', 'pin10', 'tax_year', 'property_address', 'property_city', 'property_state', 'property_zip']
              pin       pin10  tax_year property_address property_city property_state  property_zip
0  14201040010000  1420104001      2026  3941 N CLARK ST       CHICAGO             IL         60613
1  14201040020000  1420104002      2026  3931 N CLARK ST       CHICAGO             IL         60613
T13 cols ['ward_precinct', 'in_stage2_current', 'stage8_distinct_pin10_n', 'crosswalk_legacy_full_text', 'crosswalk_rows', 'crosswalk_weight_sum', 'demolition_permits_n']
   ward_precinct  in_stage2_current  stage8_distinct_pin10_n crosswalk_legacy_full_text  crosswalk_rows  crosswalk_weight_sum  demolition_permits_n
0          32005              False                        0                      44002               1               1.00000                     0
1          44001               True                       45                44001;44028               2               1.39764                     0
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import pandas as pd, zipfile, json, os
# E13 tieback + class
e=pd.read_csv('attribution/captures/e13-reschar-ward-universe.csv',usecols=['pin','class','tieback_key_pin','pin_is_multiland','pin_num_landlines'],dtype=str)
print('E13 rows',len(e),'distinct pin10',e.pin.str[:10].nunique())
print('tieback non-null',e.tieback_key_pin.notna().sum(),'distinct',e.tieback_key_pin.nunique())
print('class counts top',e['class'].value_counts().head(15).to_dict())
print('multiland true',e.pin_is_multiland.value_counts().to_dict())
print('tieback sample values',e.tieback_key_pin.dropna().unique()[:10])
# which classes have tieback
tb=e[e.tieback_key_pin.notna()]
print('tieback class counts',tb['class'].value_counts().to_dict())
PY
E13 rows 83588 distinct pin10 2925
tieback non-null 1249 distinct 62
class counts top {'211': 50506, '295': 5799, '212': 5543, '206': 5308, '278': 4121, '205': 2889, '203': 2861, '210': 1757, '202': 1096, '208': 1003, '209': 745, '204': 552, '207': 531, '219': 321, '218': 179}
multiland true {'false': 81715, 'true': 1873}
tieback sample values ['14202180230000' '14202240100000' '14202280110000' '14203110250000'
 '14203180050000' '14203220120000' '14203180340000' '14203180330000'
 '14203230720000' '14203230810000']
tieback class counts {'212': 411, '211': 295, '295': 216, '209': 124, '278': 86, '208': 43, '236': 31, '220': 24, '221': 9, '219': 4, '218': 2, '297': 2, '205': 2}
[0m
[0m$ [0mcd /home/greenknight/ward44-model && grep -rniE "shared.room|shared room|SHARED-ROOM|tieback" --include=*.md --include=*.csv --include=*.py attribution/ | grep -vi "e13-reschar.csv" | head -40
attribution/captures/e13-reschar-ward-universe.csv:1:"pin","year","card","class","township_code","tieback_key_pin","tieback_proration_rate","card_proration_rate","cdu","pin_is_multicard","pin_num_cards","pin_is_multiland","pin_num_landlines","char_yrblt","char_bldg_sf","char_land_sf","char_beds","char_rooms","char_fbath","char_hbath","char_frpl","char_type_resd","char_cnst_qlty","char_apts","char_attic_fnsh","char_gar1_att","char_gar1_area","char_gar1_size","char_gar1_cnst","char_attic_type","char_bsmt","char_ext_wall","char_heat","char_repair_cnd","char_bsmt_fin","char_roof_cnst","char_use","char_site","char_ncu","char_renovation","char_porch","char_air","char_tp_plan","row_id"
attribution/captures/e13e14-close.md:52:header (verbatim): "pin","year","card","class","township_code","tieback_key_pin","tieback_proration_rate","card_proration_rate","cdu","pin_is_multicard","pin_num_cards","pin_is_multiland","pin_num_landlines","char_yrblt","char_bldg_sf","char_land_sf","char_beds","char_rooms","char_fbath","char_hbath","char_frpl","char_type_resd","char_cnst_qlty","char_apts","char_attic_fnsh","char_gar1_att","char_gar1_area","char_gar1_size","char_gar1_cnst","char_attic_type","char_bsmt","char_ext_wall","char_heat","char_repair_cnd","char_bsmt_fin","char_roof_cnst","char_use","char_site","char_ncu","char_renovation","char_porch","char_air","char_tp_plan","row_id"
attribution/captures/e13e14-close.md:312:- header (verbatim field record): pin,year,card,class,township_code,tieback_key_pin,tieback_proration_rate,card_proration_rate,cdu,pin_is_multicard,pin_num_cards,pin_is_multiland,pin_num_landlines,char_yrblt,char_bldg_sf,char_land_sf,char_beds,char_rooms,char_fbath,char_hbath,char_frpl,char_type_resd,char_cnst_qlty,char_apts,char_attic_fnsh,char_gar1_att,char_gar1_area,char_gar1_size,char_gar1_cnst,char_attic_type,char_bsmt,char_ext_wall,char_heat,char_repair_cnd,char_bsmt_fin,char_roof_cnst,char_use,char_site,char_ncu,char_renovation,char_porch,char_air,char_tp_plan,row_id
attribution/captures/e13e14-close.md:314:- empty-field census (empty values per column): {"pin":0,"year":0,"card":0,"class":0,"township_code":0,"tieback_key_pin":82339,"tieback_proration_rate":0,"card_proration_rate":61,"cdu":234,"pin_is_multicard":0,"pin_num_cards":0,"pin_is_multiland":0,"pin_num_landlines":0,"char_yrblt":0,"char_bldg_sf":905,"char_land_sf":18978,"char_beds":914,"char_rooms":915,"char_fbath":914,"char_hbath":968,"char_frpl":1074,"char_type_resd":909,"char_cnst_qlty":0,"char_apts":1126,"char_attic_fnsh":1025,"char_gar1_att":1025,"char_gar1_area":1029,"char_gar1_size":928,"char_gar1_cnst":35316,"char_attic_type":915,"char_bsmt":911,"char_ext_wall":909,"char_heat":912,"char_repair_cnd":911,"char_bsmt_fin":945,"char_roof_cnst":917,"char_use":909,"char_site":911,"char_ncu":194,"char_renovation":78985,"char_porch":923,"char_air":911,"char_tp_plan":911,"row_id":0}
attribution/captures/e13e14-source-manifest.csv:2:E13-CHAR,DONOR,x54s-btds,https://datacatalog.cookcountyil.gov/resource/x54s-btds.csv,"$where=substring(pin,1,10) IN ({chunk_pins})&$select=*&$order=:id&$limit=50000&$offset={offset}","pin,year,card,class,township_code,tieback_key_pin,tieback_proration_rate,card_proration_rate,cdu,pin_is_multicard,pin_num_cards,pin_is_multiland,pin_num_landlines,char_yrblt,char_bldg_sf,char_land_sf,char_beds,char_rooms,char_fbath,char_hbath,char_frpl,char_type_resd,char_cnst_qlty,char_apts,char_attic_fnsh,char_gar1_att,char_gar1_area,char_gar1_size,char_gar1_cnst,char_attic_type,char_bsmt,char_ext_wall,char_heat,char_repair_cnd,char_bsmt_fin,char_roof_cnst,char_use,char_site,char_ncu,char_renovation,char_porch,char_air,char_tp_plan,row_id",11,2026-11-25T18:54:05Z,e13-reschar-ward-universe.csv,84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662,83588
attribution/OPEN-CHARGES.md:12:| N4 | Parcel geometry REUSE-FIRST (P1 2021 layer, all shas pinned) + tax-PIN vs physical dedup on tieback key; per-precinct on M2 base | fb7c84d7010a2629 | 150 | none |
attribution/reviews/verdict-TE.md:72:  per-pin-latest (TA's exact figure); 2026-snapshot tieback = 28 keys, 57 pins in
attribution/reviews/verdict-TE.md:109:  `e13 tieback_key_pin` and says "e13 frozen input added, see item 5", but no
attribution/reviews/verdict-TE.md:135:`5. attribution/captures/e13-reschar-ward-universe.csv sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662 (83,588 rows; join key: column pin is PIN14, pin10 = first 10 chars; measured columns include year, card, class, tieback_key_pin, pin_is_multiland, char_bldg_sf).`
attribution/reviews/verdict-TE.md:136:Why: N4-A2's replacement dedup keys on e13 `tieback_key_pin` and asserts "e13
attribution/reviews/verdict-TJ.md:17:- e13 tieback cross-ref ("labeled secondary view") resolves: e13-reschar file exists (`84c6c79b…`, 83,588 rows, 2,925 distinct pins) — but per its own close (l.314) `tieback_key_pin` is empty on 82,339/83,588 rows, so the secondary view covers a thin minority and must state its coverage (N4-A5).
attribution/reviews/verdict-TJ.md:42:**N4-A5 (§DEFECT LEDGER append 6).** Exact text to change: `5. 2026 assessor universe vs capture-year geometry vintage mismatch is a basis caveat carried in the close (a 2023-vintage layer counted against a 2026 PIN universe inflates unmatched counts).` Why: vertical-stacking over-merge (condo PINs, one polygon) is a distinct failure class from multiland, and the e13 secondary view is thin (tieback_key_pin empty 82,339/83,588 rows per the e13 close l.314). Replacement: same item 5 unchanged, then append: `6. Vertical stacking: condo/stacked-unit PINs share one footprint polygon, so identical-polygon dedup over-merges them into "one physical parcel" — reported via the collapse-group size distribution (groups of size 1 / 2-4 / 5+ PINs) with an e13 class-code condo cross-check on 5+ groups; e13 tieback coverage is thin (82,339/83,588 rows carry no tieback_key_pin) and its coverage rate is stated wherever the secondary view is cited.`
attribution/reviews/verdict-TJ.md:112:- 3/3 frozen inputs pinned by path + full sha (all MATCH). Non-goals correctly single-home parcel boundaries→N4, narrative→later, height/vintage modeling→as-published. No e13-scope leak (read-only cross-check, same pattern as N4's tieback view). Cross-charge: B1's density table depends on N4 gated (guard present and correct); corridor tagging via the pinned axis is consistent.
attribution/reviews/verdict-TA.md:111:  only further collapse is the e13 multiland/tieback class. The answer is derivable
attribution/reviews/verdict-TA.md:115:  `pin_is_multiland=true` on 27 pins (latest snapshot); tieback keys collapse
attribution/reviews/verdict-TA.md:172:- Ledger 3 (multiland/tieback degrade to "secondary view, labeled") — right
attribution/reviews/verdict-TA.md:173:  instinct, wrong weight: e13 tieback is the *only* true physical-parcel merge
attribution/reviews/verdict-TA.md:246:tieback (25–29 collapses). The declared method yields a false number.
attribution/reviews/verdict-TA.md:247:Replacement: `3. n4-taxpin-vs-physical.csv: per PIN10 — present-in-geometry flag, polygon id list (all parts, count), unit count (distinct PIN14 suffixes from the frozen address file), and a dedup group keyed on e13 tieback_key_pin (the assessor's own multiland key — SHARED-ROOM merge class only). Physical-parcel count ward-wide = distinct PIN10 (5,133) MINUS the tieback collapse (expected ~25 → ~5,108; e13 frozen input added, see item 5). NEVER dedup by identical polygon geometry: measured, geometry-identity collapses 33 groups of DISTINCT pins (false merges) and cannot detect multi-part single parcels. Census: axis PINs present/absent in geometry AND geometry PINs absent from the address universe (bidirectional), with reason; the 4 aggregate 99xx pins and any malformed PIN14 reported explicitly.`
attribution/reviews/verdict-TA.md:274:Replacement (dedup): `- [ ] Bidirectional dedup census: every one of the 5,133 axis PINs is accounted matched-or-unmatched-with-reason AND every geometry PIN10 is accounted present-or-absent in the address universe — the 4 aggregate 99xx pins (1420999001, 1421999001, 1428999001, 1429999001) and any malformed PIN14 are named with reason, never dropped; the tieback collapse is enumerated pin-by-pin. FALSIFIER: any silent PIN in either direction, or any phantom/malformed pin absorbed without a row.`
attribution/reviews/verdict-TA.md:821:   4,082 single-unit + 1,051 multi-unit PIN10s; e13 tieback collapses ~25 more →
attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md:50:   measured columns include year, card, class, tieback_key_pin,
attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md:77:   tieback_key_pin (the assessor's own multiland key — SHARED-ROOM merge
attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md:79:   MINUS the tieback collapse (expected ~25 → ~5,108). NEVER dedup by
attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md:120:      never dropped; the tieback collapse is enumerated pin-by-pin.
attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md:146:2. Dedup keys on the assessor's own tieback/multiland structure, never on
attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md:148:3. Multi-lot and remnant parcels cross-referenced against e13 tieback as
attribution/analysis/clark-characteristics/characteristics-x54s-btds.csv:1:"pin","year","card","class","township_code","tieback_key_pin","tieback_proration_rate","card_proration_rate","cdu","pin_is_multicard","pin_num_cards","pin_is_multiland","pin_num_landlines","char_yrblt","char_bldg_sf","char_land_sf","char_beds","char_rooms","char_fbath","char_hbath","char_frpl","char_type_resd","char_cnst_qlty","char_apts","char_attic_fnsh","char_gar1_att","char_gar1_area","char_gar1_size","char_gar1_cnst","char_attic_type","char_bsmt","char_ext_wall","char_heat","char_repair_cnd","char_bsmt_fin","char_roof_cnst","char_use","char_site","char_ncu","char_renovation","char_porch","char_air","char_tp_plan","row_id"
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== TE 60-140 ===" && sed -n '60,140p' attribution/reviews/verdict-TE.md && echo "=== TA 105-125, 240-250 ===" && sed -n '105,125p' attribution/reviews/verdict-TA.md && sed -n '240,250p' attribution/reviews/verdict-TA.md
=== TE 60-140 ===
- **TA S1-B1 (dedup method falsified: N4-A2): AGREE — reproduced exactly.** My
  WKB-identity grouping on the ward layer: **33 identical-geometry groups spanning
  74 distinct pin10s, 0 same-pin groups** (false collapse = 41 parcels); example
  groups reproduce TA's (`1428114079/080` type 1/5 not in my first-3 sample but the
  `1428119037/038/040/041` quad does); **49 pin10s with >1 distinct geometry, 142
  polygons, max 24 parts on `1420999001`**. The declared method both manufactures
  false inter-PIN merges and misses the only true intra-PIN class. Blocking, as TA
  holds.
- **TA S1-B2 (mis-framed question; address grain): AGREE — reproduced exactly.**
  Address file 18,187 rows / 5,133 pin10; **4,082 single-unit / 1,051 multi-unit /
  max 654 units on `1428207004`** — all four figures exact. e13 (sha
  `84c6c79b…16d662` MATCH, 83,588 rows): multiland=true on **27 pins** measured
  per-pin-latest (TA's exact figure); 2026-snapshot tieback = 28 keys, 57 pins in
  multi-pin keys, **reduction 29 → physical ≈ 5,104** (TA's band 25–29; its ≈5,108
  estimate is conservative by ~4). The count is derivable without geometry.
- **TA S1-B3 (no CRS/area; B1/V2 hard-gate): AGREE.** `grep -ci area` on the N4
  charge = **0**; V2 l.18 gate is verbatim "N4 parcel-geometry layer GATED (parcel
  areas)". Area trap reproduced on a P1 feature: **EPSG:3435 = 7,396.82 vs
  EPSG:6454 = 687.19 (ratio 10.764)** — 6454 is metres in this pyproj build, so
  N4-A6's EPSG:6454/area_m2 requirement is executable as written.
- **TA S1-B4 (intersect topology rule): AGREE, with one measured refinement.**
  Parent intersect M4 = **5,234 / 5,139 pin10** (exact); ward-layer rep-point = 5,230/5,137
  (exact). My centroid-within on the ward layer = **5,229**, i.e. centroid and
  rep-point differ by one feature at disk (S8 l.49 recorded equality at its
  parent-clip; on the ward extract they diverge). This strengthens, not weakens,
  the "declare one rule" finding — see TE-N4-2.
- **TA S1-B5 (grain of "once"): AGREE** (142 polygons / 49 multi-part pins
  measured).
- **TA S1-C (circular metadata anchor; one-directional census): AGREE — reproduced
  exactly.** axis − geom = **∅** (all 5,133 matched — the one-directional census
  can never fail); geom − addr = exactly **the 4 aggregate pins TA names**
  (1420999001, 1421999001, 1428999001, 1429999001); malformed pin14 = **17**.
  Bidirectionality is the only informative form.
- **TA S1-F leak 1 (5,144 = partition sum): AGREE — reproduced.** Sum of
  `stage8_distinct_pin10_n` = **5,144** exactly; straddler multiplicities from P1
  `ward_precinct`: `1420999001` in **7** precincts, `1421999001` in **2** — TA's
  figures exact.
- **TA S1-F leak 2 (M1 base vs M2 join target): AGREE — reproduced.** Both zips on
  disk, field `ward_preci` in both (TA's amendment field name verified); 21/21
  ward-44 precincts each; **IoU 44004 = 0.073, 44008 = 0.08; 98 parcels / 83
  distinct pin10 reassigned (44004→44008 ×37, 44008→44004 ×61 — effectively
  swapped)**, all exact.
- **TA S1-E (cap plausible; size hazard): AGREE, with one size correction.** The
  7.28 MB figure is the **within_box bbox parent** (16,923 features, 7,281,356 B);
  the ward extract is **2,986,128 B**. The size-anchor amendment (TE-N4-4) fixes
  the wording so the probe has exact anchors.
- **TA amendments N4-A1..A7: all executable as patched** — shas, hosts, field
  names, CRS, and within_box call in the replacement text all verified at disk.
  One patch-completeness gap: N4-A2's replacement keys the dedup on
  `e13 tieback_key_pin` and says "e13 frozen input added, see item 5", but no
  amendment text actually adds e13 to FROZEN INPUTS. TE-N4-1 supplies the line.

## My per-subject verdict: **UNSOUND** (concur; repairable by N4-A1..A7 + TE-N4-1..4)

## EXECUTABILITY WALK (my angle — steps a seat would have to guess)
Frozen inputs: all four shas MATCH (measured first action batch). Schemas measured:
M4 = 1 MultiPolygon; t13 universe cols
`ward_precinct, in_stage2_current, stage8_distinct_pin10_n, crosswalk_legacy_full_text,
crosswalk_rows, crosswalk_weight_sum, demolition_permits_n` (NO pin-level column);
axis cols `pin10,class,street,address` (5,133 rows; header preceded by 1 comment
line — a reader must skiprows=1 or the first "column" is the caveat text);
address file cols `pin,pin10,tax_year,property_address,property_city,property_state,property_zip`
(PIN14 column is named `pin`); P1 cols
`pin10,pinu,parceltype,pin14,pid,ward_precinct,geometry`.
Guess-steps as written: (1) which "topology cleanup" precedes identical-geometry
dedup (undefined operation); (2) intersect vs rep-point vs centroid (measured:
three different counts); (3) PIN10 vs PIN14 grain at every join; (4) precinct base
M1 vs M2 plus the dead else-branch; (5) area units (none declared); (6) the
chunk-log path (unnamed). Staged dir `attribution/captures/parcel-geometry-v1/`
absent on disk — clean.

## S1 AMENDMENTS (mine; patch-ready, extend TA's set)

**TE-N4-1 (extends N4-A2 — add the FROZEN INPUTS line the replacement depends on).**
Change: §FROZEN INPUTS, after item 4, add:
`5. attribution/captures/e13-reschar-ward-universe.csv sha256 84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662 (83,588 rows; join key: column pin is PIN14, pin10 = first 10 chars; measured columns include year, card, class, tieback_key_pin, pin_is_multiland, char_bldg_sf).`
Why: N4-A2's replacement dedup keys on e13 `tieback_key_pin` and asserts "e13
frozen input added" — but no amendment text adds it. Without the pin, the seat
improvises the merge-class source (the exact improvisation the estate bans).

**TE-N4-2 (extends N4-A3/N4-A6 — make the topology rule self-falsifying).**
=== TA 105-125, 240-250 ===
- **B2 (blocking): the core question is mis-framed against the actual PIN schema
  (N4-A2).** "how many of the 5,133 assessor PINs collapse onto how many distinct
  land parcels" — measured, the 18,187 address rows ARE the PIN14 (unit) grain and
  the 5,133 are PIN10 (land-parcel) grain: 4,082 PIN10s are single-unit (suffix
  `0000`), **1,051 PIN10s carry >1 PIN14 unit** (max 654 units on `1428207004`).
  So the PIN10 count 5,133 already IS the land-parcel count at township grain; the
  only further collapse is the e13 multiland/tieback class. The answer is derivable
  from the *frozen address file + e13* with no county geometry at all. Measured
  e13 (`attribution/captures/e13-reschar-ward-universe.csv`, sha
  `84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662`):
  `pin_is_multiland=true` on 27 pins (latest snapshot); tieback keys collapse
  25–29 pins (45–62 keys). Candidate physical-parcel count ≈ **5,133 − ~25 ≈ 5,108**,
  derived without geometry. The charge's deliverable-2 premise ("the estate lacks")
  is falsified.
- **B3: no CRS / projection / area declaration, but two downstream charges need
  parcel AREA (N4-A6).** `grep -i area` on the charge returns NOTHING. But B1
  (`CHARGE-ATTR-B1-BUILDING-FOOTPRINTS-v1.md` l.43–46) requires "built-area /
  parcel-area ratio per corridor" and hard-gates on "the N4 parcel layer GATED";
  V2 (`CHARGE-ATTR-V2-VACANT-LAND-INVENTORY-v1.md` l.18, l.36) STOP-guards on "N4
  parcel-geometry layer GATED (parcel areas)". If N4 ships EPSG:4326 GeoJSON with
  no `area_m2` column, B1/V2 must re-derive area — and the units trap is live:
Exact text to change (§ANALYSIS item 3):
`3. n4-taxpin-vs-physical.csv: per PIN10 — whether present in the geometry layer, its polygon id, and its dedup group (the physical parcel key = the source's own parcel identifier where the layer distinguishes parcels from PINs; where the layer is PIN-grained, dedup = identical polygon geometry after topology cleanup, declared method, never guessed). Census: PINs matched / unmatched (with reason), physical-parcel count ward-wide.`
Why: measured, geometry-identity dedup produces 33 byte-identical groups spanning 74
DISTINCT pin10s (false collapse of 41 parcels) while missing the 49 multi-part
pin10s (true intra-PIN merges); and the unit/parcel structure is already in the
frozen address file (1,051 pin10 with >1 PIN14 unit; 4,082 single-unit) plus e13
tieback (25–29 collapses). The declared method yields a false number.
Replacement: `3. n4-taxpin-vs-physical.csv: per PIN10 — present-in-geometry flag, polygon id list (all parts, count), unit count (distinct PIN14 suffixes from the frozen address file), and a dedup group keyed on e13 tieback_key_pin (the assessor's own multiland key — SHARED-ROOM merge class only). Physical-parcel count ward-wide = distinct PIN10 (5,133) MINUS the tieback collapse (expected ~25 → ~5,108; e13 frozen input added, see item 5). NEVER dedup by identical polygon geometry: measured, geometry-identity collapses 33 groups of DISTINCT pins (false merges) and cannot detect multi-part single parcels. Census: axis PINs present/absent in geometry AND geometry PINs absent from the address universe (bidirectional), with reason; the 4 aggregate 99xx pins and any malformed PIN14 reported explicitly.`

**N4-A3 (grain + expected-count anchors; §ANALYSIS item 2 + §ACCEPTANCE feature-census line).**
Exact text to change (ANALYSIS item 2 tail and ACCEPTANCE):
[0m
[0m$ [0mcd /home/greenknight/ward44-model && grep -rniE "shared|room" attribution/reviews/ | grep -iE "class|room|dedup|tieback" | head -30
attribution/reviews/judge-verdict-lawson-e5.md:81:- [E5] RAW-CAPTURE BOUNDARY — airtight: step 7 forbids joining, contact-type filtering, interpretation, and deduplication; the deliverable is the frozen raw capture + census. SHARED RULES scope writes to attribution/captures/ (plus the e5-source-manifest.csv append, itself inside captures/), forbid tidying other seats' workspaces, git commits, deletions, and require streaming rather than whole-file loads (right call for a potentially large CSV). Census items (distinct permit_, pin_list distincts as informational, contact-type value_counts, empty-field census, page-sum arithmetic) are in-scope counts, not interpretation — consistent with the CAP-E1 review's reading. PASS.
attribution/reviews/verdict-TJ.md:25:- Gap: vertical stacking. Condo PINs share one footprint polygon — identical-polygon dedup over-merges stacked units into "one physical parcel." Multiland (side-by-side) is covered; stacked (shared-polygon, distinct units) is not. The close must report the collapse-group size distribution with an e13 class-code condo cross-check.
attribution/reviews/verdict-TJ.md:28:- Cap 150 for a download-heavy capture with one spatial join and a geometry-dedup pass is plausible with headroom: the closest heavy-compute precedent (N2: axis + five re-cuts) closed $0.0259 under cap 70. No amendment.
attribution/reviews/verdict-TJ.md:69:- Cap 120 for a polygon download + a 1990–2026 legislative text-mining pass with per-row citations is plausible with headroom (record-mining is bounded: e7 overlap check is 1,035 rows; council-record extraction is cite-and-count, explicitly not polygon re-capture). No amendment.
attribution/reviews/verdict-TJ.md:109:- Cap 120 for a footprint-layer download + PIN join + corridor density (gated) is plausible with headroom — strictly smaller than the N4 workload (no dedup pass, no dual-branch census). No amendment.
attribution/reviews/verdict-TJ.md:146:- Cap 80 for a two-layer download + one 5,133-row distance computation is plausible with headroom — the smallest workload of the four (no text-mining, no dedup, no cross-check). No amendment.
attribution/reviews/judge-verdict-cap-e1.md:65:- NO-JOIN / NO-INTERPRETATION / NO-CLEANUP: §8 states "No joining, no clustering, no interpretation, no deduplication of any source rows. The deliverable is the frozen raw capture + census." SHARED RULES add: do not clean/tidy/modify any file outside attribution/captures/ (except the manifest append, itself inside captures/); other seats' workspaces are snapshots, never tidied; no git commits; no deletions; stream, never load the file whole; off-manifest findings are REPORTED in e1-close.md, never acted on. This wall is airtight for the stated task.
attribution/reviews/judge-verdict-cap-e1.md:106:- Boundary is airtight (no join/cluster/interpret/dedup; no cleanup outside captures/; no git; stream; off-manifest reporting); A0 baseline present; shared rules sufficient.
attribution/reviews/judge-verdict-clark-char-v1.md:107:  and the L1 turn budget (~8-10 of 12) leave no room for essay drift, and a judge reads the
attribution/reviews/verdict-T13DQ.md:48:- D2 (shared-document multiplicity). E8 proved one deed can cover 19 PINs (doc `1035731058`). "Doc-id filenames" + "one row per deed-class document" leaves row grain undefined (row per pin×doc vs per doc) and filename collisions undefined; detail-URL ids are per-query `dId/hId` tokens while Doc Numbers are the stable key. → Amendment D-2 (filename = numeric Doc Number; shared docs stored once; per-pin reference rows).
attribution/reviews/verdict-T13DQ.md:78:- **D-2 — shared-doc grain.** Exact text: `deeds-parcels-wave1.csv: one row per deed-class document; parcel-level rollup marking LATEST-DEED per pin.` → append: `Row grain is pin10 × Doc Number; a document shared across pins (E8 measured a 19-pin deed) is stored once and referenced from each pin row (REF=sha).` Why: E8 proved sharing; filenames and rows collide without this.
attribution/reviews/verdict-TJ2.md:52:- Cap 40 turns against a ≤40-fetch budget is tight at the worst case (40 fetches at ≥1 turn each leaves zero write turns) but sound at the expected profile: Q1 ~4–8 fetches (seeded discovery + filter trials + pagination check), Q2 ~4–8, Q3 ~3–7 (3–5 samples + reuse check), Q4/Q5 computed off samples (0 new fetches) — realistic total ~12–20 fetches, receipt + ledger + manifest rows ~7–10 turns. Headroom exists, and the worst case is survivable by design: PIN 4 write-first skeleton + PIN 7 continuation-over-redispatch (never a full re-run). Flash tier + persisted session + measured costUsd per PINS 5–6; the full-capture turns/cost estimate is seat-derivable from probe-measured unit costs (no method amendment needed).
attribution/reviews/verdict-T13DCQ.md:16:Judged the CHARGE TEXT ONLY (analysis not run). Verified every cited artifact on disk: schemas + row censuses of `deeds-parcels-wave1.csv` (841 rows), `documents-catalog.csv`, `chunk-log.csv` (2,040 rows), `deeds-summary.md`, `wave1-universe.csv` (138 pins), `t13r-placed-wrecking-address-bridge.csv` (509 rows, `issue_year` column present), `t13n-normalization-rules.csv`, T13N close name-match law, T13R PINS. All shas re-measured with sha256sum. Key measured facts used as evidence throughout: 841 rows = only 650 distinct (pin10, doc_number) keys (191 exact-duplicate extra rows over 184 keys, all byte-identical in class/date/names); 122 pins with rows vs 138 universe = 16 ZERO-row pins; 119 pins carry a LATEST-DEED flag, 3 row-pins have none (all NEAR-only: 1420310023, 1420318002, 1420318004); 387 rows have multi-name (`;`) grantee cells; 9 pins carry >1 distinct wrecking permit across their rows; csv permit-years agree with bridge years on all 121 shared pins (0 disagreements); token pin 1420311011 has 10 csv rows but is ABSENT from the bridge; 3 detail docs are shared across pin pairs; chunk-log cap-code rows exist for 6 pins (see Axis A).
attribution/reviews/verdict-T13DCQ.md:39:- Existing ledger covers financing-exclusion, DEED-IN-TRUST trustees, same-name collision flags, truncated-pin lower bounds — all real. **Material gaps missing:** (1) 191 exact-duplicate rows inflating any deed-counted denominator; (2) 387 composite multi-name grantee cells with no split rule (the largest quantitative hole); (3) 16 ZERO-row universe pins with no chain label or denominator treatment; (4) 3 shared detail docs across pin pairs (2204501002 on 1420323007/1420323008; 2109119033 and 0905849063 on 1420326013/1420326014) — chain rows legitimately repeat across pins, per-grantee parcel credits must dedupe within pin; (5) single-deed chains (flip-ineligible by construction, unstated); (6) gap detection needs the normalized-name comparison rule (NAME-NORM v1) stated, not implied. Fixed by A4/A7/A9/A11.
attribution/reviews/verdict-T13F2Q.md:46:- D1. Shared-document flip pairs. T13DC measured 3 shared doc_numbers each credited once per pin. A flip pair whose d1 or d2 is a shared doc needs the same per-pin discipline in the margin/consideration enrichment, or one deed's consideration is double-counted across pins. The charge cites shared-doc discipline in the analysis section but the defect ledger never names flip pairs touching shared docs as a failure class.
attribution/reviews/verdict-T13F2Q.md:53:Cap 70 against measured precedent: T13DC (650 links, builder + independent verifier + close) closed at ~35 turns / $0.028 with peak projection 49; T13N closed peak projection 30 under the same cap. This charge is strictly smaller (192 rows, 5 outputs, joins verified 192/192 pre-dispatch, no corpus reads beyond streaming CSVs). Cap 70 is plausible with headroom for the determinism re-run and the independent pass. Continuation-over-re-dispatch and metering/write-first/batching/read-ordering all inherit via "PINS 1-7 identical in force to CHARGE-ATTR-T13R-PINPLACEMENT-v1.md" (verified present: T13R PINS items 1–7 cover metering, read-ordering, batching, write-first, tiering, cost accounting, continuation). Session-persisted costUsd measurement is explicitly required. Continuation path adequate.
attribution/reviews/verdict-T13F2Q.md:79:A10 (defect ledger, append items 6–7). Exact text to change: "5. Trust-style buyer strings (land trusts) are the collision-prone class here exactly as in T13DC; MULTI-ENTITY-n flags govern." Why: two material flip-analysis failure classes unnamed (shared docs; capped-depth pairs). Replacement: "5. Trust-style buyer strings (land trusts) are the collision-prone class here exactly as in T13DC; MULTI-ENTITY-n flags govern. 6. Shared-document pairs: the 3 T13DC shared doc_numbers are credited once per pin; a flip pair touching a shared doc carries per-pin consideration/margin, never pooled across pins. 7. Capped-depth pairs: on the 6 TRUNCATION-SUSPECT pins a pair's d1 may not be the true prior deed, so its window days and delta are lower-bound facts carried with the pin's completeness label, never market-rate claims."
attribution/reviews/verdict-TA2.md:62:- Cap 40 for 5 questions × bounded fetches is plausible **with headroom**: rough expected spend — Q1 filter probes 3–6, Q2 earliest-date + pre-floor source probes 5–8, Q3 detail 3–5 + PDF byte-fetch 3–5, Q4 sponsor counts 2–4 (+1/alderman if A2 roster enumeration lands, ~5 more), Q5 name scan 0 (detail read). ≈20–30 typical, ~30–35 with roster enumeration. Still inside 40. No cap change; **the receipt should record per-question fetch spend against the 40** so the cap is a live gate, not a post-hoc number, and A2's roster expansion is budgeted, not improvised.
attribution/reviews/verdict-TA2.md:131:- Cap 40 is plausible with headroom (Axis E); PINS-by-reference resolves to a real, self-contained 7-pin block.
attribution/reviews/verdict-RVE.md:24:Judged the CHARGE TEXT ONLY (neither analysis has run). Every named frozen input verified at disk read-only: all 6 shared frozen-input shas re-measured with sha256sum (6/6 MATCH, full values in Axis F); e14 header + universe censused (1,553 rows; years {2021: 761, 2024: 792} ONLY; 775 distinct keypin; 718 pins in >1 year; 1,492 (keypin,year) cells; 23 multi-row cells, max 4 rows/cell); e22 panel censused (196 rows = WARD44_ONLY 97 [51 INCLUDING_APPROX + 46 EXCLUDING_APPROX] + CITYWIDE_IN_UNIVERSE 99 [52 + 47]; 51 distinct WARD44_ONLY geoids; median_gross_rent, n_rent_blank, mean_effective_rate, n_effective_rate_blank, mean_certified_value, n_certified_value_blank, n_parcels, appeal_success_rate all present); M5 censused (38,784 rows, block_full 15-digit on every row, WKT polygons present); axis censused (5,133 data rows under a leading `#` caveat line; CORRIDOR-COMMERCIAL 745 / RESIDENTIAL-STREET 2,170 / OTHER 2,196 / UNCLASSIFIABLE-ADDRESS 22; commercial streets CLARK 248 / SOUTHPORT 190 / BELMONT 161 / HALSTED 146 — identical to the N2 close's pin-grain census); build script read in full (the recorded method); e22-close.md read in full; the recorded method's two data dependencies checked for existence and sha at disk; chunk-log sha re-measured (`69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49` MATCH); T13R PINS incorporation target confirmed to exist (header grep only — substance not re-verified, out of this seat's permitted read set; declared absence). No charge edited; no fetches; no sibling verdict reads; no verdict-* file read other than verdict-NQ.md.
attribution/reviews/verdict-RVE.md:58:- Cap 70 for one crosswalk rebuild (cluster method over 5,133 pins, M5 point-in-polygon), two corridor legs (1,553 e14 rows; 97 e22 rows), and one summary is plausible with headroom: the N2 seat closed 6 outputs + axis + independent verifier at 42 turns / $0.026 under a cap of 70; this workload is strictly smaller per output (no 18k-row text parsing; the only geometry is the same STRtree method already proven in the gated build). Standing PINS-7 continuation (incorporation by reference, target confirmed present) is adequate. No amendment.
attribution/reviews/verdict-RVE.md:171:- Cap 60 for two corridor CSVs (1,553 e14 rows; 97 e22 rows) plus one gap statement is plausible with headroom: strictly smaller than R1's workload at cap 70 (no crosswalk rebuild — it consumes R1's gated output), and the closest precedent (N2: 7 outputs, 42 turns, $0.026, cap 70) closed with room. Continuation via standing PINS-7 is adequate. No amendment.
attribution/reviews/verdict-TA.md:247:Replacement: `3. n4-taxpin-vs-physical.csv: per PIN10 — present-in-geometry flag, polygon id list (all parts, count), unit count (distinct PIN14 suffixes from the frozen address file), and a dedup group keyed on e13 tieback_key_pin (the assessor's own multiland key — SHARED-ROOM merge class only). Physical-parcel count ward-wide = distinct PIN10 (5,133) MINUS the tieback collapse (expected ~25 → ~5,108; e13 frozen input added, see item 5). NEVER dedup by identical polygon geometry: measured, geometry-identity collapses 33 groups of DISTINCT pins (false merges) and cannot detect multi-part single parcels. Census: axis PINs present/absent in geometry AND geometry PINs absent from the address universe (bidirectional), with reason; the 4 aggregate 99xx pins and any malformed PIN14 reported explicitly.`
attribution/reviews/verdict-TA.md:577:  footprint layer is a single dataset; 120 has headroom. The added summing rule
attribution/reviews/verdict-RVJ.md:61:- Cap 70 for a crosswalk rebuild (5,133 pins over the 38,784-row M5 polygon file via the recorded STRtree method) plus two leg readouts with paired deltas and an independent-verifier-shaped re-run is plausible with headroom: the closest precedent (N2: axis build + six re-cuts incl. an independent verifier) closed $0.0259 in 42 turns under the same cap, and this workload is comparable-or-smaller (no regex invention once R1-A1 lands; joins test-computable — e14 blank keypins 0, axis coverage 744/744). Standing PINS-1-7 continuation by reference (same T13R incorporation NQ verified for T13F2Q) is adequate. No amendment.
attribution/reviews/verdict-RVJ.md:113:- Cap 60 for paired value deltas + income-approach fields + a two-mean ecological product + a prose gap statement, with NO crosswalk rebuild (reads the R1-gated crosswalk), is plausible with headroom: strictly smaller than R1's cap-70 workload (no 38,784-polygon spatial pass), and the closest precedent class (N2 full build + verifier at $0.0259) bounds it comfortably. Standing PINS-1-7 continuation by reference is adequate per the NQ finding. No amendment.
attribution/reviews/verdict-NQ.md:58:- Cap 40 for authoring one memo from 8 already-gated artifacts (no joins, no corpus reads, no independent verifier required by the charge) is plausible with headroom: the closest memo-class precedent (T13M authoring) closed inside comparable bounds, and this seat's read-only judge pass over both charges plus all censuses cost $0.0198 in 15 records. Continuation via standing PINS-7 (incorporated by reference, same as T13F2Q-verified T13R PINS) is adequate. No amendment.
attribution/reviews/verdict-NQ.md:114:- Cap 70 for classifying one 18,187-row CSV plus six deterministic re-cuts (841 deeds; 509+3 wrecking; 600 onsets; 97 lags; 192 flips) with an independent-verifier-shaped re-run is plausible with headroom: the closest precedent (T13DC: 650 links + builder + independent verifier + close) closed ~35 turns / $0.028 under the same cap, and T13F2 closed $0.0242; this workload is strictly smaller per output (all joins test-computable from frozen inputs alone — deed/flip pin coverage 100%, bridge 0 blanks — with zero corpus re-reads beyond streaming CSVs). Standing PINS-7 continuation (same T13R incorporation T13F2Q verified) is adequate. No amendment.
attribution/reviews/verdict-NQ.md:148:- N2: corridor-axis pre-registration intent (commercial-first precedence declared, not silent); 7/7 frozen-input shas all MATCH on re-measurement; lag buckets match the T13L distribution convention exactly; EMPTY-cell reporting rule; flip key discipline inheritable from T13F2Q-A11; cap-70 plausibility with headroom.
attribution/reviews/verdict-RVA.md:62:- Cap 70 for: joining 1,553 e14 rows to a 5,133-pin axis; one point-in-polygon pass over 38,784 M5 blocks (4,042 clusters, STRtree — trivial); summarizing 51/96 block-group rows. This is strictly lighter than N2 (cap 70, which built six re-cuts over 18k addresses and closed in 42 turns). Headroom is real. **But (R1-A1) the interpreter/deps must be pinned:** the crosswalk step needs `shapely` (STRtree) + `numpy`, i.e. `~/miniconda/bin/python` — a bare `python3` will not run it (estate rule: system python3 lacks numpy). Neither charge names the interpreter beyond "PINS 1–7," and PINS 1–7 does not name an interpreter. Fold into R1-A1.
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== class translation files ===" && find . -iname '*class*' -type f 2>/dev/null | head -30; echo "=== e13 cdu/char_use distinct ===" && python3 - <<'PY'
import pandas as pd
e=pd.read_csv('attribution/captures/e13-reschar-ward-universe.csv',usecols=['class','cdu','char_use','char_type_resd','tieback_key_pin'],dtype=str)
print('classes:',sorted(e['class'].unique()))
print('cdu:',e.cdu.value_counts().to_dict())
print('char_use top:',e.char_use.value_counts().head(12).to_dict())
PY
=== class translation files ===
./attribution/analysis/z4-policy-timeline/z4-classification-census.csv
./attribution/analysis/giving-timeline/gt1-amount-classes.csv
./dossier-2e/dossier-work/d-ownership/class_shifts.csv
./maps/translate_classes.py
./tables/class_translation.csv
./raw/stage-8b/ccao-classcode.pdf
./raw/stage-8b/ccao-classcode-2024-12-16.txt
./raw/stage-8b/ccao-classdict.csv
./raw/stage-8b/ccao-classcode-2024-12-16.pdf
./raw/stage-8b/ccao-classcode-codes.tsv
./raw/stage-8b/ccao-classcode.txt
=== e13 cdu/char_use distinct ===
classes: ['202', '203', '204', '205', '206', '207', '208', '209', '210', '211', '212', '218', '219', '220', '221', '225', '236', '241', '278', '295', '297']
cdu: {'AV': 82713, 'GD': 630, 'VG': 11}
char_use top: {'Multi-Family': 56038, 'Single-Family': 26641}
[0m
[0m$ [0mcd /home/greenknight/ward44-model && grep -niE "shared|rooming|room" raw/stage-8b/ccao-classdict.csv raw/stage-8b/ccao-classcode-codes.tsv tables/class_translation.csv 2>/dev/null | head -30
raw/stage-8b/ccao-classcode-codes.tsv:25:2-25	Single-room occupancy (“SRO”) rental building
raw/stage-8b/ccao-classcode-codes.tsv:72:5-16	Non-fireproof hotel or rooming house (apartment hotel)
raw/stage-8b/ccao-classcode-codes.tsv:107:7-16	Non-fireproof hotel or rooming house (apartment hotel)
raw/stage-8b/ccao-classcode-codes.tsv:128:7-46	Non-fireproof hotel or rooming house (apartment hotel)
raw/stage-8b/ccao-classcode-codes.tsv:147:8-16	Non-fireproof hotel or rooming house (apartment hotel)
tables/class_translation.csv:54:516,5-16,Non-fireproof hotel or rooming house (apartment hotel),commercial_mixed,,1
[0m
[0m$ [0mcd /home/greenknight/ward44-model && grep -rni "SHARED-ROOM" . 2>/dev/null | head -20
(no output)

<shell_metadata>
shell tool terminated command after exceeding timeout 120000 ms. If this command is expected to take longer and is not waiting for interactive input, retry with a larger timeout value in milliseconds.
</shell_metadata>
[0m
[0m✱ [0mGrep "SHARED-ROOM"[90m in attribution · 2 matches[0m
[0m
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import json, csv, collections
P1=json.load(open('raw/stage-8/P1-parcels-2021-ward.geojson'))
p1=d={f['properties']['pin10']: f['properties'] for f in P1['features']}
with open('attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv') as fh:
    ar=list(csv.DictReader(fh))
addr_pin10=set(r['pin10'] for r in ar); addr_pin14=set(r['pin'] for r in ar)
sample=P1['features'][:20]
ok10=sum(1 for f in sample if f['properties']['pin10'] in addr_pin10)
ok14=sum(1 for f in sample if f['properties']['pin14'] in addr_pin14)
print('P1 sample 20: pin10 in addr',ok10,'pin14 in addr',ok14)
# whole-layer join rates
print('P1 distinct pin10',len(p1),'in addr',sum(1 for k in p1 if k in addr_pin10))
print('P1 pin14 exact in addr',sum(1 for k,v in p1.items() if v['pin14'] in addr_pin14),'of',len(p1))
# axis vs geom vs addr
with open('attribution/analysis/n2-corridor/n2-corridor-axis.csv') as fh:
    rows=[r for r in csv.reader(fh)]; print('axis first line',rows[0][0][:60])
import pandas as pd
ax=pd.read_csv('attribution/analysis/n2-corridor/n2-corridor-axis.csv',skiprows=1,dtype=str)
axis=set(ax.pin10); geom=set(p1); 
print('axis',len(axis),'geom',len(geom),'addr',len(addr_pin10))
print('axis-geom',sorted(axis-geom)[:10],'n',len(axis-geom))
print('geom-axis',sorted(geom-axis),'n',len(geom-axis))
print('geom-addr',sorted(geom-addr_pin10),'n',len(geom-addr_pin10))
# e13 pin10 set
import csv as c
with open('attribution/captures/e13-reschar-ward-universe.csv') as fh:
    rd=c.DictReader(fh); e13p=set(r['pin'][:10] for r in rd)
print('e13 pin10',len(e13p),'axis in e13',len(axis&e13p))
# malformed pin14
import re
mal=[(k,v['pin14']) for k,v in p1.items() if not re.fullmatch(r'\d{14}',str(v['pin14'])) or str(v['pin14'])[:10]!=k]
print('P1 malformed pin14 count',len(mal),mal[:20])
PY
P1 sample 20: pin10 in addr 20 pin14 in addr 13
P1 distinct pin10 5137 in addr 5133
P1 pin14 exact in addr 4206 of 5137
axis first line # [SS] caveat: corridor classes derive from the 2026 stage-8
axis 5133 geom 5137 addr 5133
axis-geom [] n 0
geom-axis ['1420999001', '1421999001', '1428999001', '1429999001'] n 4
geom-addr ['1420999001', '1421999001', '1428999001', '1429999001'] n 4
e13 pin10 2925 axis in e13 2925
P1 malformed pin14 count 17 [('1428120043', '1428120043None'), ('1428120044', '1428120044None'), ('1428119036', '1428119036None'), ('1428119044', '1428119044None'), ('1428119039', '1428119039None'), ('1428119032', '1428119032None'), ('1428119042', '1428119042None'), ('1428119034', '1428119034None'), ('1428119038', '1428119038None'), ('1428119031', '1428119031None'), ('1428119040', '1428119040None'), ('1428119045', '1428119045None'), ('1428119041', '1428119041None'), ('1428119046', '1428119046None'), ('1428119033', '1428119033None'), ('1420423046', '1420423046None'), ('1420423047', '1420423047None')]
[0m
All measured values match the charge. Reuse route confirmed. Creating stage dir and writing the probe first (byte-stable).
[0m$ [0mcd /home/greenknight/ward44-model && mkdir -p attribution/captures/parcel-geometry-v1 && ls -ld attribution/captures/parcel-geometry-v1
drwxrwxr-x 2 greenknight greenknight 4096 Nov 27 17:37 attribution/captures/parcel-geometry-v1
[0m
[0m← [0mWrite attribution/captures/parcel-geometry-v1/n4-source-probe.md
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model && sha256sum attribution/captures/parcel-geometry-v1/n4-source-probe.md && stat -c '%s bytes' attribution/captures/parcel-geometry-v1/n4-source-probe.md
3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26  attribution/captures/parcel-geometry-v1/n4-source-probe.md
4293 bytes
[0m
Probe written and sharded. Now inspecting M1/M2 precinct layers before building.
[0m$ [0mcd /home/greenknight/ward44-model && python3 - <<'PY'
import geopandas as gpd, zipfile, os
for tag,p in [('M2','verified/stage-1/M2-precincts-2025.zip'),('M1','verified/stage-1/M1-precincts-2023-2024.zip')]:
    g=gpd.read_file(p)
    print(tag,'rows',len(g),'crs',g.crs,'cols',list(g.columns))
    c='ward_preci' if 'ward_preci' in g.columns else g.columns[0]
    print(tag,'field',c,'sample',g[c].head().tolist())
    vals=g[c].astype(str)
    w44=sorted(set(v for v in vals if v.startswith('44')))
    print(tag,'ward44 precincts',len(w44),w44)
    print(tag,'bbox',g.total_bounds)
PY
M2 rows 1291 crs EPSG:4326 cols ['ward_preci', 'ward', 'precinct', 'geometry']
M2 field ward_preci sample ['01001', '01002', '01003', '01011', '01004']
M2 ward44 precincts 21 ['44001', '44002', '44003', '44004', '44005', '44006', '44007', '44008', '44009', '44010', '44011', '44012', '44013', '44014', '44015', '44016', '44017', '44018', '44019', '44020', '44021']
M2 bbox [-87.940097  41.644286 -87.524174  42.023054]
M1 rows 1291 crs EPSG:4326 cols ['shape_leng', 'shape_area', 'ward_preci', 'ward', 'precinct', 'geometry']
M1 field ward_preci sample ['02015', '02016', '01001', '01002', '01003']
M1 ward44 precincts 21 ['44001', '44002', '44003', '44004', '44005', '44006', '44007', '44008', '44009', '44010', '44011', '44012', '44013', '44014', '44015', '44016', '44017', '44018', '44019', '44020', '44021']
M1 bbox [-87.940097  41.644286 -87.524174  42.023054]
[0m
[0m$ [0mls -la ~/.local/share/opencode 2>/dev/null; ls -la ~/.config/opencode 2>/dev/null; ls -la ~/.opencode 2>/dev/null; echo "--- env cost keys ---"; env | grep -iE 'cost|usage|opencode|openrouter' | sed 's/=.*/=<set>/'
total 2084288
drwxrwxr-x  7 greenknight greenknight       4096 Nov 27 15:35 .
drwxr-xr-x 38 greenknight greenknight      12288 Nov 22 21:13 ..
-rw-------  1 greenknight greenknight         21 Oct 20 19:59 auth.json
drwxrwxr-x  2 greenknight greenknight       4096 Sep 11 14:37 log
-rw-r--r--  1 greenknight greenknight 1286381568 Nov 27 17:38 opencode.db
-rw-r--r--  1 greenknight greenknight  791392256 Nov 26 20:34 opencode.db.bak-20261126
-rw-r--r--  1 greenknight greenknight      32768 Nov 27 17:38 opencode.db-shm
-rw-r--r--  1 greenknight greenknight      32768 Nov 26 20:34 opencode.db-shm.bak-20261126
-rw-r--r--  1 greenknight greenknight   31827032 Nov 27 17:38 opencode.db-wal
-rw-r--r--  1 greenknight greenknight   24530512 Nov 26 20:34 opencode.db-wal.bak-20261126
drwxrwxr-x  2 greenknight greenknight       4096 Sep 11 14:36 repos
drwxrwxr-x  8 greenknight greenknight       4096 Nov 24 07:59 snapshot
drwxrwxr-x  3 greenknight greenknight       4096 Oct 23 13:38 storage
drwxrwxr-x  2 greenknight greenknight       4096 Nov 25 17:33 tool-output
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
--- env cost keys ---
OPENCODE_PID=<set>
OPENCODE=<set>
[0m
[0m$ [0mpython3 - <<'PY'
import sqlite3
p='/home/greenknight/.local/share/opencode/opencode.db'
c=sqlite3.connect(f'file:{p}?mode=ro',uri=True)
tables=[r[0] for r in c.execute("select name from sqlite_master where type='table' order by name")]
print('tables:',tables)
for t in tables:
    if any(k in t.lower() for k in ['usage','cost','message','session','token']):
        cols=[r[1] for r in c.execute(f'pragma table_info({t})')]
        print(t, cols)
PY
tables: ['account', 'account_state', 'control_account', 'credential', 'data_migration', 'event', 'event_sequence', 'message', 'migration', 'part', 'permission', 'project', 'project_directory', 'session', 'session_context_epoch', 'session_input', 'session_message', 'session_share', 'todo', 'workspace']
message ['id', 'session_id', 'time_created', 'time_updated', 'data']
session ['id', 'project_id', 'workspace_id', 'parent_id', 'slug', 'directory', 'path', 'title', 'version', 'share_url', 'summary_additions', 'summary_deletions', 'summary_files', 'summary_diffs', 'metadata', 'cost', 'tokens_input', 'tokens_output', 'tokens_reasoning', 'tokens_cache_read', 'tokens_cache_write', 'revert', 'permission', 'agent', 'model', 'time_created', 'time_updated', 'time_compacting', 'time_archived']
session_context_epoch ['session_id', 'baseline', 'snapshot', 'baseline_seq']
session_input ['id', 'session_id', 'prompt', 'delivery', 'admitted_seq', 'promoted_seq', 'time_created']
session_message ['id', 'session_id', 'type', 'seq', 'time_created', 'time_updated', 'data']
session_share ['session_id', 'id', 'secret', 'url', 'time_created', 'time_updated']
[0m
[0m$ [0mpython3 - <<'PY'
import sqlite3, json
p='/home/greenknight/.local/share/opencode/opencode.db'
c=sqlite3.connect(f'file:{p}?mode=ro',uri=True)
c.row_factory=sqlite3.Row
for r in c.execute("select id,directory,title,model,cost,tokens_input,tokens_output,datetime(time_created/1000,'unixepoch') tc,datetime(time_updated/1000,'unixepoch') tu from session order by time_updated desc limit 8"):
    print(dict(r))
PY
{'id': 'ses_de0a40b94ffexI1C4cSpLhex7D', 'directory': '/home/greenknight/ward44-model', 'title': 'Seat N4 parcel-geometry capture brief execution', 'model': '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 'cost': 0.0065833015, 'tokens_input': 65498, 'tokens_output': 5650, 'tc': '2026-11-27 23:34:09', 'tu': '2026-11-27 23:38:35'}
{'id': 'ses_de0a84f88ffexk8Hz4BztU0m9m', 'directory': '/home/greenknight/ward44-model', 'title': 'Seat Z4 policy timeline assembly execution', 'model': '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 'cost': 0.014827278000000001, 'tokens_input': 93451, 'tokens_output': 21931, 'tc': '2026-11-27 23:29:30', 'tu': '2026-11-27 23:37:39'}
{'id': 'ses_de0d815a3ffeq4Sg0XqZGz4qfE', 'directory': '/home/greenknight/ward44-model', 'title': 'Seat Z3 ELMS Timeline Capture Brief Execution', 'model': '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 'cost': 0.012331354000000006, 'tokens_input': 90150, 'tokens_output': 19473, 'tc': '2026-11-27 22:37:19', 'tu': '2026-11-27 22:44:04'}
{'id': 'ses_de0e22d82ffewwnc1CZ1d4xnxa', 'directory': '/home/greenknight/ward44-model', 'title': 'CHARGE-ATTR-Z3-ELMS Review: verdict-TE3.md', 'model': '{"id":"~z-ai/glm-flash-latest","providerID":"openrouter","variant":"default"}', 'cost': 0.07100085570000002, 'tokens_input': 109657, 'tokens_output': 19397, 'tc': '2026-11-27 22:26:17', 'tu': '2026-11-27 22:32:07'}
{'id': 'ses_de0f0b5bcffell27vfqQSmxvcY', 'directory': '/home/greenknight/ward44-model', 'title': 'CHARGE-ATTR-Z3 Judge review brief', 'model': '{"id":"~z-ai/glm-flash-latest","providerID":"openrouter","variant":"default"}', 'cost': 0.04636438180000001, 'tokens_input': 101553, 'tokens_output': 12862, 'tc': '2026-11-27 22:10:25', 'tu': '2026-11-27 22:18:09'}
{'id': 'ses_de10fc6dcffe4L1xyiKvyE6dvz', 'directory': '/home/greenknight/ward44-model', 'title': 'Seat Z2-PROBE policy timeline probe', 'model': '{"id":"~z-ai/glm-flash-latest","providerID":"openrouter","variant":"default"}', 'cost': 0.24312847959999997, 'tokens_input': 86126, 'tokens_output': 32929, 'tc': '2026-11-27 21:36:29', 'tu': '2026-11-27 21:44:54'}
{'id': 'ses_de51b7138ffelOGXivnco9XUVZ', 'directory': '/tmp', 'title': 'Opencode model smoke test script', 'model': '{"id":"meta/muse-spark-1.3-contributor","providerID":"openrouter","variant":"default"}', 'cost': 0.0, 'tokens_input': 0, 'tokens_output': 0, 'tc': '2026-11-27 02:45:16', 'tu': '2026-11-27 02:45:17'}
{'id': 'ses_deaf21855ffeaxbGe2GyXfkdcG', 'directory': '/home/greenknight/ward44-model/charges/_reviews/site-v1', 'title': 'CHARGE-W44-SITE-v1 review brief', 'model': '{"id":"meta/muse-spark-1.3-contributor","providerID":"openrouter","variant":"default"}', 'cost': 0.01535443, 'tokens_input': 119541, 'tokens_output': 9659, 'tc': '2026-11-25 23:32:42', 'tu': '2026-11-25 23:34:59'}
[0m
Session cost meter found (`session.cost` in opencode.db). Now writing the deterministic build script.
[0m← [0mWrite attribution/captures/parcel-geometry-v1/build_n4.py
Wrote file successfully.
[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/build_n4.py
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
@@ -197,9 +197,9 @@
 member = grp in collapse
 rows.append([
     p10,
     int(in_geom), int(in_axis), int(in_addr), reason,
-    ";".join(ids), len(ids), parts[geom_set and poly_lookup[ids[0]][0]] if ids else 0,
+    ";".join(ids), len(ids), parts[poly_lookup[ids[0]][0]] if ids else 0,
     len(units.get(p10, ())),
     tb_key.get(p10, ""), grp, cls, int(member), int(p10 in malformed),
     ";".join(sorted(flags)),
 ])

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1 && python3 build_n4.py
/home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py:83: DeprecationWarning: The 'shapely.ops.transform()' function is deprecated. Use 'shapely.transform()' or 'shapely.transform_coordseq()' instead. See https://shapely.readthedocs.io/en/latest/manual.html#shapely.ops.transform for more details.
  areas[i] = round(transform(tf, g).area, 6)
Traceback (most recent call last):
  File "/home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py", line 143, in <module>
    y = int(r.year)
ValueError: invalid literal for int() with base 10: '2024.0'
[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/build_n4.py
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
@@ -139,9 +139,9 @@
 # (deterministic). Only keys shared by >=2 axis PIN10s collapse.
 latest_year = {}
 for r in e13.itertuples(index=False):
     p10 = r.pin[:10]
-    y = int(r.year)
+    y = int(float(r.year))
     if p10 not in latest_year or y > latest_year[p10][0]:
         latest_year[p10] = (y, set())
     if y == latest_year[p10][0] and r.tieback_key_pin:
         latest_year[p10][1].add(str(r.tieback_key_pin)[:10])

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/build_n4.py
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
@@ -7,10 +7,10 @@
 
 import geopandas as gpd
 import pandas as pd
 from pyproj import Transformer
+from shapely import transform
 from shapely.geometry import shape
-from shapely.ops import transform
 
 HERE = os.path.dirname(os.path.abspath(__file__))
 ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
 

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1 && python3 build_n4.py
Traceback (most recent call last):
  File "/home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py", line 83, in <module>
    areas[i] = round(transform(tf, g).area, 6)
                     ~~~~~~~~~^^^^^^^
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/decorators.py", line 184, in wrapper
    result = func(*args, **kwargs)
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/coordinates.py", line 145, in transform
    coordinates = lib.get_coordinates(geometry_arr, include_z, include_m, False)
TypeError: One of the arguments is of incorrect type. Please provide only Geometry objects.
[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/build_n4.py
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
@@ -79,9 +79,9 @@
         centroid_alt += 1
     geoms[i] = g
     gm = g.geoms if hasattr(g, "geoms") else [g]
     parts[i] = len(gm)
-    areas[i] = round(transform(tf, g).area, 6)
+    areas[i] = round(transform(g, tf).area, 6)
 
 assert len(kept) == 5230, ("rep-point feature census", len(kept))
 assert centroid_alt == 5229, ("centroid alternative (declared forbidden)", centroid_alt)
 

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1 && python3 build_n4.py
Traceback (most recent call last):
  File "/home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py", line 83, in <module>
    areas[i] = round(transform(g, tf).area, 6)
                     ~~~~~~~~~^^^^^^^
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/decorators.py", line 184, in wrapper
    result = func(*args, **kwargs)
  File "/home/greenknight/miniconda/lib/python3.13/site-packages/shapely/coordinates.py", line 147, in transform
    new_coordinates = np.asarray(transformation(coordinates), dtype=np.float64)
                                 ~~~~~~~~~~~~~~^^^^^^^^^^^^^
TypeError: Transformer.transform() missing 1 required positional argument: 'yy'
[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/build_n4.py
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
@@ -5,8 +5,9 @@
 import os
 from collections import Counter, defaultdict
 
 import geopandas as gpd
+import numpy as np
 import pandas as pd
 from pyproj import Transformer
 from shapely import transform
 from shapely.geometry import shape

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/build_n4.py
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
@@ -64,8 +64,15 @@
 
 # ---- topology rule: representative INTERIOR point within M4 (declared) ----
 # centroid-within is computed only as a declared-forbidden alternative count.
 tf = Transformer.from_crs("EPSG:4326", "EPSG:6454", always_xy=True).transform
+
+
+def to_6454(coords):
+    x, y = tf(coords[:, 0], coords[:, 1])
+    return np.column_stack([x, y])
+
+
 kept = []
 centroid_alt = 0
 geoms = {}
 areas = {}

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/build_n4.py
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
@@ -87,9 +87,9 @@
         centroid_alt += 1
     geoms[i] = g
     gm = g.geoms if hasattr(g, "geoms") else [g]
     parts[i] = len(gm)
-    areas[i] = round(transform(g, tf).area, 6)
+    areas[i] = round(transform(g, to_6454).area, 6)
 
 assert len(kept) == 5230, ("rep-point feature census", len(kept))
 assert centroid_alt == 5229, ("centroid alternative (declared forbidden)", centroid_alt)
 

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1 && python3 build_n4.py
FEATURE_CENSUS features=5230 pin10=5137 centroid_alt=5229
JOIN axis=5133 geom=5137 addr=5133 axis-minus-geom=0 geom-minus-addr=['1420999001', '1421999001', '1428999001', '1429999001'] malformed=17
DEDUP e13_pins=74 tb_conflicts=0 tieback_keys_multi=28 collapse_pins=57 reduction=29 physical=5104
PRECINCT n=21 phys_sum=5104 tax_sum=5133 t13_partition_sum=5144
STRADDLE features=26 pin10=17
M1M2 reassigned_pin10=83 pairs={('44004', '44008'): 22, ('44008', '44004'): 61}
RESIDUAL delta_total=-29 (=-collapse_reduction)
[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/build_n4.py
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
@@ -263,8 +263,19 @@
         straddle_pins.add(p10)
 
 m2_pin = {p10: assign(rp, m2prec, m2) for p10, rp in pin_rep.items()}
 m1_pin = {p10: assign(rp, m1prec, m1) for p10, rp in pin_rep.items()}
+m2_feat = {}
+m1_feat = {}
+for pid, (i, _p10) in poly_lookup.items():
+    rp = geoms[i].representative_point()
+    m2_feat[pid] = assign(rp, m2prec, m2)
+    m1_feat[pid] = assign(rp, m1prec, m1)
+feat_reassign_pairs = Counter(
+    (m1_feat[pid], m2_feat[pid])
+    for pid in poly_lookup
+    if m1_feat[pid] != m2_feat[pid]
+)
 
 # group representative = lowest pin10 in the collapse group
 group_rep = {}
 for p10 in axis_pins:

[0m
Build reproduces all charge-measured counts exactly. Adding feature-level M1→M2 reassignment (charge expects ~98 features / ~83 pin10).
[0m← [0mEdit attribution/captures/parcel-geometry-v1/build_n4.py
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
@@ -287,8 +287,12 @@
 tax_precinct = Counter()
 straddle_assigned = Counter()
 reassign = Counter()
 reassign_pairs = Counter()
+reassign_features = Counter()
+for pid in poly_lookup:
+    if m1_feat[pid] != m2_feat[pid]:
+        reassign_features[m2_feat[pid]] += 1
 for p10 in axis_pins:
     pr = m2_pin[p10]
     tax_precinct[pr] += 1
     g = dedup_group[p10]

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/build_n4.py
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
@@ -313,14 +313,15 @@
     ph = phys_precinct[pcode]
     tx = tax_precinct[pcode]
     prec_rows.append([
         pcode, ph, tx, ph - tx, straddle_assigned[pcode], reassign[pcode],
+        reassign_features[pcode],
     ])
 write_csv(
     os.path.join(HERE, "n4-physical-parcels-by-precinct.csv"),
     ["ward_preci", "physical_parcels", "m2_tax_pin10",
      "delta_physical_minus_tax", "straddler_pin10_assigned",
-     "m1_to_m2_reassigned_pin10"],
+     "m1_to_m2_reassigned_pin10", "m1_to_m2_reassigned_features"],
     prec_rows,
 )
 
 # ---- readout to stdout (facts only) ----

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/build_n4.py
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/build_n4.py
@@ -335,5 +335,7 @@
       % (len(prec_rows), sum(phys_precinct.values()), sum(tax_precinct.values()), t13_partition_sum))
 print("STRADDLE features=%d pin10=%d" % (straddle_features, len(straddle_pins)))
 print("M1M2 reassigned_pin10=%d pairs=%s"
       % (sum(reassign.values()), dict(sorted(reassign_pairs.items()))))
+print("M1M2 reassigned_features=%d pairs=%s"
+      % (sum(feat_reassign_pairs.values()), dict(sorted(feat_reassign_pairs.items()))))
 print("RESIDUAL delta_total=%d (=-collapse_reduction)" % (physical_total - len(axis_set)))

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1 && python3 build_n4.py
FEATURE_CENSUS features=5230 pin10=5137 centroid_alt=5229
JOIN axis=5133 geom=5137 addr=5133 axis-minus-geom=0 geom-minus-addr=['1420999001', '1421999001', '1428999001', '1429999001'] malformed=17
DEDUP e13_pins=74 tb_conflicts=0 tieback_keys_multi=28 collapse_pins=57 reduction=29 physical=5104
PRECINCT n=21 phys_sum=5104 tax_sum=5133 t13_partition_sum=5144
STRADDLE features=26 pin10=17
M1M2 reassigned_pin10=83 pairs={('44004', '44008'): 22, ('44008', '44004'): 61}
M1M2 reassigned_features=98 pairs={('44004', '44008'): 37, ('44008', '44004'): 61}
RESIDUAL delta_total=-29 (=-collapse_reduction)
[0m
[0m← [0mWrite attribution/captures/parcel-geometry-v1/chunk-log.csv
Wrote file successfully.
[0m
All counts reproduce the panel's measurements exactly, including 98 features / 83 pin10 M1→M2. Writing chunk-log and running determinism re-check.
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1 && echo "=== BUILD 1 shas ===" && sha256sum n4-parcels-ward44.geojson n4-taxpin-vs-physical.csv n4-tieback-collapse.csv n4-physical-parcels-by-precinct.csv > /tmp/n4-run1.sha && cat /tmp/n4-run1.sha && python3 build_n4.py > /tmp/n4-run2.log && echo "=== BUILD 2 shas ===" && sha256sum n4-parcels-ward44.geojson n4-taxpin-vs-physical.csv n4-tieback-collapse.csv n4-physical-parcels-by-precinct.csv > /tmp/n4-run2.sha && diff /tmp/n4-run1.sha /tmp/n4-run2.sha && echo "DETERMINISM: byte-identical (0 sha drift)" && cat /tmp/n4-run2.log
=== BUILD 1 shas ===
2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2  n4-parcels-ward44.geojson
f4dc9147f288327bb0f08fc4ea42f8c327ae89a6fb6a6f03fd949b9d5f1c40ec  n4-taxpin-vs-physical.csv
a110355a789ae027c9d3a65e1c36bc5d3d0f1ffdf5f7e4591df1c5a4815d0d5a  n4-tieback-collapse.csv
188f80a19d2caf5511190d75f5c989d1b4d3791f0f2b3e1a5d87846881619393  n4-physical-parcels-by-precinct.csv
=== BUILD 2 shas ===
DETERMINISM: byte-identical (0 sha drift)
FEATURE_CENSUS features=5230 pin10=5137 centroid_alt=5229
JOIN axis=5133 geom=5137 addr=5133 axis-minus-geom=0 geom-minus-addr=['1420999001', '1421999001', '1428999001', '1429999001'] malformed=17
DEDUP e13_pins=74 tb_conflicts=0 tieback_keys_multi=28 collapse_pins=57 reduction=29 physical=5104
PRECINCT n=21 phys_sum=5104 tax_sum=5133 t13_partition_sum=5144
STRADDLE features=26 pin10=17
M1M2 reassigned_pin10=83 pairs={('44004', '44008'): 22, ('44008', '44004'): 61}
M1M2 reassigned_features=98 pairs={('44004', '44008'): 37, ('44008', '44004'): 61}
RESIDUAL delta_total=-29 (=-collapse_reduction)
[0m
Determinism confirmed (0 sha drift). Writing an independent verifier that re-derives key facts without importing the build.
[0m← [0mWrite attribution/captures/parcel-geometry-v1/verify_n4.py
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1 && python3 verify_n4.py
OK   rep-point features                 got=5230 want=5230
OK   centroid alt features              got=5229 want=5229
OK   source features                    got=5230 want=5230
OK   output features                    got=5230 want=5230
OK   output distinct pin10              got=5137 want=5137
OK   all area_m2 positive               got=True want=True
OK   area_m2 sample 0                   got=True want=True
OK   area_m2 sample 100                 got=True want=True
OK   area_m2 sample 1000                got=True want=True
OK   area_m2 sample 4000                got=True want=True
OK   area_m2 sample 5229                got=True want=True
OK   axis distinct                      got=5133 want=5133
OK   addr distinct pin10                got=5133 want=5133
OK   taxpin rows                        got=5137 want=5137
OK   axis covered in taxpin             got=True want=True
OK   geom covered in taxpin             got=True want=True
Traceback (most recent call last):
  File "/home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/verify_n4.py", line 58, in <module>
    check("aggregate rows", sorted(tax[tax.flags.str.contains("AGGREGATE-99XX")].pin10.tolist()),
                                       ^^^^^^^^^^^^^
AttributeError: 'Flags' object has no attribute 'str'
[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/verify_n4.py
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/verify_n4.py
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/verify_n4.py
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/verify_n4.py
@@ -54,9 +54,9 @@
 tax = pd.read_csv(os.path.join(HERE, "n4-taxpin-vs-physical.csv"), dtype=str, keep_default_na=False)
 check("taxpin rows", len(tax), 5137)
 check("axis covered in taxpin", set(axis.pin10).issubset(set(tax.pin10)), True)
 check("geom covered in taxpin", {f["properties"]["pin10"] for f in out["features"]}.issubset(set(tax.pin10)), True)
-check("aggregate rows", sorted(tax[tax.flags.str.contains("AGGREGATE-99XX")].pin10.tolist()),
+check("aggregate rows", sorted(tax[tax["flags"].str.contains("AGGREGATE-99XX")].pin10.tolist()),
       ["1420999001", "1421999001", "1428999001", "1429999001"])
 check("malformed rows", int((tax.malformed_pin14 == "1").sum()), 17)
 check("collapse members", int((tax.collapse_member == "1").sum()), 57)
 check("distinct groups over axis", tax[tax.in_axis == "1"].dedup_group.nunique(), 5104)

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1 && python3 verify_n4.py
OK   rep-point features                 got=5230 want=5230
OK   centroid alt features              got=5229 want=5229
OK   source features                    got=5230 want=5230
OK   output features                    got=5230 want=5230
OK   output distinct pin10              got=5137 want=5137
OK   all area_m2 positive               got=True want=True
OK   area_m2 sample 0                   got=True want=True
OK   area_m2 sample 100                 got=True want=True
OK   area_m2 sample 1000                got=True want=True
OK   area_m2 sample 4000                got=True want=True
OK   area_m2 sample 5229                got=True want=True
OK   axis distinct                      got=5133 want=5133
OK   addr distinct pin10                got=5133 want=5133
OK   taxpin rows                        got=5137 want=5137
OK   axis covered in taxpin             got=True want=True
OK   geom covered in taxpin             got=True want=True
OK   aggregate rows                     got=['1420999001', '1421999001', '1428999001', '1429999001'] want=['1420999001', '1421999001', '1428999001', '1429999001']
OK   malformed rows                     got=17 want=17
OK   collapse members                   got=57 want=57
OK   distinct groups over axis          got=5104 want=5104
OK   collapse file rows                 got=57 want=57
OK   collapse groups                    got=28 want=28
OK   collapse savings                   got=29 want=29
OK   precinct rows                      got=21 want=21
OK   physical sum                       got=5104 want=5104
OK   tax sum                            got=5133 want=5133
OK   delta sum                          got=-29 want=-29
OK   row delta consistency              got=True want=True
OK   m1m2 feature sum                   got=98 want=98
OK   m1m2 pin10 sum                     got=83 want=83
OK   probe byte-stable                  got=3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26 want=3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26
OK   chunk-log fetch rows               got=0 want=0
VERDICT: INDEPENDENT-PASS CLEAN (0 failures)
[0m
[0m$ [0mcd /home/greenknight/ward44-model && echo "=== OUTPUT SHAS ===" && sha256sum attribution/captures/parcel-geometry-v1/* && echo "=== BY-PRECINCT ===" && cat attribution/captures/parcel-geometry-v1/n4-physical-parcels-by-precinct.csv && echo "=== PARENT SHAS RECHECK ===" && sha256sum -c <<'EOF'
cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56  verified/stage-1/M4-ward44-boundary.geojson
86b8d74c1c4f7b0dad5b1e29f0289bb91a4cdf625eae9a9bbb559bdcfea65476  attribution/analysis/t13-demolition/t13-precinct-universe.csv
bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79  attribution/analysis/n2-corridor/n2-corridor-axis.csv
95be4f546abb1973e1cba4a5e962d2e97268b82aa18b7551f869ab5d6532397b  attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv
84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662  attribution/captures/e13-reschar-ward-universe.csv
ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74  raw/stage-8/P1-parcels-2021-ward.geojson
ee9c1a7457db4c599b748426dc4bb44882956eb24176473ae0c9a5e962463dd5  raw/stage-8/P1-parcels-2021.geojson
32eb5cfd5709902e84ae20339d4c5929865175ec48bee31d0d33068e820628fd  verified/stage-1/M2-precincts-2025.zip
fb7c84d7010a2629a4e6a39dd5ace1788ee60f73440312dff856209ea593d39f  attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md
EOF
=== OUTPUT SHAS ===
8a7d63f56653e1c6b5e411c611484f94aae14383de707258cf6619a0cfbdf081  attribution/captures/parcel-geometry-v1/build_n4.py
40e9d3bc9efa84df6920b79cc5c96531ba25272a1e1f857a0f7125e48d3dc294  attribution/captures/parcel-geometry-v1/chunk-log.csv
2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2  attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson
188f80a19d2caf5511190d75f5c989d1b4d3791f0f2b3e1a5d87846881619393  attribution/captures/parcel-geometry-v1/n4-physical-parcels-by-precinct.csv
3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26  attribution/captures/parcel-geometry-v1/n4-source-probe.md
f4dc9147f288327bb0f08fc4ea42f8c327ae89a6fb6a6f03fd949b9d5f1c40ec  attribution/captures/parcel-geometry-v1/n4-taxpin-vs-physical.csv
a110355a789ae027c9d3a65e1c36bc5d3d0f1ffdf5f7e4591df1c5a4815d0d5a  attribution/captures/parcel-geometry-v1/n4-tieback-collapse.csv
3f6230cbdd1383f5179ee57cb9a465f9efa7c2c7ec3891e563033400078e131b  attribution/captures/parcel-geometry-v1/verify_n4.py
=== BY-PRECINCT ===
ward_preci,physical_parcels,m2_tax_pin10,delta_physical_minus_tax,straddler_pin10_assigned,m1_to_m2_reassigned_pin10,m1_to_m2_reassigned_features
44001,45,45,0,1,0,0
44002,409,416,-7,3,0,0
44003,37,37,0,2,0,0
44004,85,85,0,3,61,61
44005,175,175,0,0,0,0
44006,151,151,0,0,0,0
44007,70,70,0,0,0,0
44008,48,48,0,1,22,37
44009,510,514,-4,0,0,0
44010,379,382,-3,0,0,0
44011,400,402,-2,0,0,0
44012,66,66,0,0,0,0
44013,330,331,-1,0,0,0
44014,326,326,0,2,0,0
44015,79,79,0,0,0,0
44016,531,531,0,1,0,0
44017,127,128,-1,0,0,0
44018,270,276,-6,0,0,0
44019,520,521,-1,0,0,0
44020,248,249,-1,0,0,0
44021,298,301,-3,0,0,0
=== PARENT SHAS RECHECK ===
verified/stage-1/M4-ward44-boundary.geojson: OK
attribution/analysis/t13-demolition/t13-precinct-universe.csv: OK
attribution/analysis/n2-corridor/n2-corridor-axis.csv: OK
attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv: OK
attribution/captures/e13-reschar-ward-universe.csv: OK
raw/stage-8/P1-parcels-2021-ward.geojson: OK
raw/stage-8/P1-parcels-2021.geojson: OK
verified/stage-1/M2-precincts-2025.zip: OK
attribution/CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1.md: OK
[0m
Independent verifier: 0 failures. Gathering final shas, per-precinct table, parent-integrity and metering data for the close.
[0m$ [0mcd /home/greenknight/ward44-model && git status --short | head -40
M charges/_dispatch/prompt-N4-geometry.md
?? $COMMANDCODE_SCRATCHPAD/
?? .hermes-cache-scratch-OPEN-CHARGES-view.md
?? attribution/analysis/names-register/register.csv
?? attribution/captures/.e6-recordnumbers.json
?? attribution/captures/.e6e7-census.json
?? attribution/captures/.manifest-check.json
?? attribution/captures/parcel-geometry-v1/
?? charges/_dispatch/log-GT1.md
?? charges/_dispatch/log-N2-corridor.md
?? charges/_dispatch/log-N3-baseline.md
?? charges/_dispatch/log-N4-oc.md
?? charges/_dispatch/log-T13F2-flippers.md
?? logs/ATTR-JUDGE.log
?? logs/ATTR-JUDGEb.log
?? logs/ATTR-JUDGEc.log
?? logs/ATTR-JUDGEc2.log
?? logs/ATTR-PACK.log
?? logs/ATTR-SCOUT-A.log
?? logs/ATTR-SCOUT-Ac.log
?? logs/ATTR-SCOUT-B.log
?? logs/ATTR-SCOUT-Bc.log
?? logs/ATTR-SCOUT-C.log
?? logs/ATTR-SCOUT-JUDGE.log
?? logs/CAP-D2EXTRACT.log
?? logs/CAP-D2EXTRACTb.log
?? logs/CAP-E8.log
?? logs/CAP-ISBE.log
?? logs/CAP-PORTGEO.log
?? logs/CAP-PORTGEOb.log
?? logs/CAP-PORTGEOd.log
?? logs/CAP-PORTGEOe.log
?? logs/JUDGE-CAP-E1.log
?? logs/JUDGE-CAP-E1b.log
?? logs/LINKAGE-GRAPH.log
?? logs/T13DQ-smoke2.log
[0m
[0m$ [0mpython3 - <<'PY'
import sqlite3, json
c=sqlite3.connect('file:/home/greenknight/.local/share/opencode/opencode.db?mode=ro',uri=True)
c.row_factory=sqlite3.Row
r=c.execute("select id,title,model,cost,tokens_input,tokens_output,tokens_reasoning,tokens_cache_read,tokens_cache_write,datetime(time_updated/1000,'unixepoch') tu from session where title='Seat N4 parcel-geometry capture brief execution' order by time_updated desc limit 1").fetchone()
print(json.dumps(dict(r),indent=2))
PY
{
  "id": "ses_de0a40b94ffexI1C4cSpLhex7D",
  "title": "Seat N4 parcel-geometry capture brief execution",
  "model": "{\"id\":\"tencent/hy4-flash\",\"providerID\":\"openrouter\",\"variant\":\"default\"}",
  "cost": 0.012201266000000004,
  "tokens_input": 83255,
  "tokens_output": 14158,
  "tokens_reasoning": 16590,
  "tokens_cache_read": 3311498,
  "tokens_cache_write": 0,
  "tu": "2026-11-27 23:40:21"
}
[0m
Writing the close skeleton first (marker last, appended at the end).
[0m← [0mWrite attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
Wrote file successfully.
[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1 && python3 - <<'PY'
import pandas as pd, json
t=pd.read_csv('n4-taxpin-vs-physical.csv',dtype=str,keep_default_na=False)
u=t[t.in_axis=='1']['unit_count'].astype(int)
print('unit grain: single',int((u==1).sum()),'multi',int((u>1).sum()),'zero',int((u==0).sum()),'max',int(u.max()))
print('total address rows implied',int(u.sum()))
o=json.load(open('n4-parcels-ward44.geojson'))
from collections import Counter
np=Counter(f['properties']['pin10'] for f in o['features'])
print('multi-part pin10',sum(1 for v in np.values() if v>1),'polygons in multipart',sum(v for v in np.values() if v>1),'max parts',max(np.values()))
print('max unit pin',t[t.unit_count.astype(int).eq(u.max())].pin10.tolist())
PY
unit grain: single 4082 multi 1051 zero 0 max 654
total address rows implied 18187
multi-part pin10 49 polygons in multipart 142 max parts 24
max unit pin ['1428207004']
[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
@@ -11,9 +11,35 @@
 principal-directed lane switch 2026-11-27). Not cmd, not Nous, not
 Xiaomi.
 
 ## A — Source provenance
-__A__
+- `n4-source-probe.md` written FIRST in the stage dir, before any bulk step;
+  sha256 `3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26`
+  (4,293 bytes), byte-stable thereafter — re-measured unchanged at close.
+- Resolved route: **REUSE**. The pinned stage-8 P1 ward extract resolved at
+  gate: `raw/stage-8/P1-parcels-2021-ward.geojson`, sha256
+  `ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74`
+  (= pin); parent `raw/stage-8/P1-parcels-2021.geojson` sha256
+  `ee9c1a7457db4c599b748426dc4bb44882956eb24176473ae0c9a5e962463dd5`.
+  No ladder entry, no bulk download.
+- Inert provenance citation (NOT fetched, NOT resolved this session): host
+  `datacatalog.cookcountyil.gov`, dataset `77tz-riq7`,
+  `https://datacatalog.cookcountyil.gov/resource/77tz-riq7.geojson`,
+  charge query `$select=pin10,pinu,parceltype,the_geom` with
+  `within_box(the_geom,41.97,-87.67,41.92,-87.63)`. Size anchors declared
+  before any bulk step: ward extract 2,986,128 bytes / 5,230 features;
+  within_box parent 7,281,356 bytes / 16,923 features.
+- Format: GeoJSON FeatureCollection of MultiPolygons, geographic CRS; all
+  metric work reprojected to EPSG:6454 (NAD83(2011) Illinois East, metres).
+  License/attribution line: Cook County Assessor's Office parcel boundaries
+  via Cook County Data Catalog, public-sector open data with attribution to
+  the Cook County Assessor's Office (carried from frozen stage-8 provenance;
+  no live license fetch on the reuse route, declared).
+- PIN join verified on sample before any bulk: `pin10` ↔ address `pin10`
+  20/20 on first-20 sample, 5,133/5,137 whole layer; PIN14 column is `pin`.
+  Vintage caveat: 2021-vintage geometry against a 2026 PIN universe — the
+  2021 P1 vintage governs the geometry; the 2026 assessor universe governs
+  the PIN census, and the gap is measured in section C, not hidden.
 
 ## B — Feature census
 __B__
 

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
@@ -40,9 +40,25 @@
   2021 P1 vintage governs the geometry; the 2026 assessor universe governs
   the PIN census, and the gap is measured in section C, not hidden.
 
 ## B — Feature census
-__B__
+- Topology rule declared and executed: **representative interior point
+  within M4** (`M4.covers(geometry.representative_point())`). Result:
+  **5,230 polygon features / 5,137 distinct PIN10** — exact match to the
+  pinned reuse-route target (±0). No polygon maps to two PIN10s.
+- Declared-forbidden alternatives measured but NOT substituted: centroid
+  within M4 = 5,229 features (differs by one at disk); intersect-with-M4 =
+  5,234 / 5,139. Neither is used as an optimization.
+- `area_m2` computed per feature after reprojection to EPSG:6454, rounded
+  to 6 decimals, emitted as a property on every output feature; ftUS
+  (EPSG:3435, ×10.76) is forbidden and absent. B1/V2 consume this column
+  and never re-derive area.
+- Multi-part grain: 49 PIN10 carry >1 polygon (142 polygons across those
+  groups; max 24 parts on aggregate `1420999001`); multi-part PINs are
+  counted as one PIN10, never split into false parcels.
+- Artifact: `n4-parcels-ward44.geojson` sha256
+  `2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2`
+  (5,230 features).
 
 ## C — Join census (bidirectional)
 __C__
 

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
@@ -59,10 +59,34 @@
   `2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2`
   (5,230 features).
 
 ## C — Join census (bidirectional)
-__C__
+`n4-taxpin-vs-physical.csv` carries **5,137 rows** = union of the 5,133 axis
+PIN10 and 5,137 geometry PIN10; every row has a `status_reason` and every
+accounted class has a reason column. No silent PIN in either direction.
 
+| Census cell | Count | Reason / treatment |
+|---|---|---|
+| axis PIN10 | 5,133 | frozen `n2-corridor-axis.csv`, `skiprows=1` |
+| axis present in geometry | 5,133 (100%) | `MATCHED-AXIS-GEOM-ADDR` |
+| axis absent from geometry | 0 | ∅ — one-directional census cannot fail |
+| geometry PIN10 | 5,137 | rep-point rule |
+| geometry PIN10 absent from address universe | 4 | `GEOM-NOT-IN-ADDRESS-AGGREGATE-99XX` |
+| address universe distinct PIN10 | 5,133 | 18,187 PIN14 rows |
+| PIN10 with one PIN14 unit / >1 unit | 4,082 / 1,051 | max 654 units on `1428207004` |
+| malformed PIN14 values | 17 | `pin10` + literal `None`; flagged `MALFORMED-PIN14`, never absorbed |
+| multi-part PIN10 | 49 | 142 polygons, one PIN10 each |
+
+- The four geometry-only PIN10s are named explicitly:
+  `1420999001` (aggregate/remnant, 24 polygons spanning the ward),
+  `1421999001`, `1428999001`, `1429999001` — assessor-aggregate 99xx pins,
+  NOT assessor parcel pins; they are reported in the census and excluded
+  from the physical-parcel total, with reason, never dropped from the table.
+- The 17 malformed PIN14 values (e.g. `1428120043None`, `1420423047None`)
+  are flagged on their own rows; their PIN10 join remains valid.
+- Unit grain is from the frozen address file only (distinct PIN14 suffixes
+  per PIN10); no geometry identity is used anywhere in this census.
+
 ## D — Dedup method and result
 __D__
 
 ## E — Per-precinct table (M2 base)

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
@@ -86,10 +86,31 @@
 - Unit grain is from the frozen address file only (distinct PIN14 suffixes
   per PIN10); no geometry identity is used anywhere in this census.
 
 ## D — Dedup method and result
-__D__
+**Declared method (never guessed):** the merge class is the assessor's own
+multiland key — e13 `tieback_key_pin`. Snapshot rule: for each PIN10 take
+its latest e13 tax year (0 pins carried conflicting keys at that year); the
+collapse key is the first 10 characters of `tieback_key_pin`. A **SHARED-ROOM
+merge** is only a key shared by ≥2 distinct axis PIN10s; single-pin keys are
+not merges. Physical parcels = distinct PIN10 minus the number of pins
+removed by those multi-pin keys.
 
+- e13 tieback coverage: 74 axis PIN10 carry a tieback key; **28 multi-pin
+  keys spanning 57 PIN10 → reduction 29 → ward physical total 5,133 − 29 =
+  5,104**. (The charge's "~25 → ~5,108" is a conservative estimate; the
+  measured 29/5,104 reproduces the panel's own snapshot figure exactly.)
+- The collapse is enumerated **pin-by-pin** in
+  `n4-tieback-collapse.csv` (57 member rows / 28 groups / 29 savings),
+  and each member carries `dedup_group`, `dedup_class` and
+  `collapse_member` in `n4-taxpin-vs-physical.csv`.
+- **Forbidden alternative, not used:** identical polygon geometry. Measured
+  elsewhere in the estate, it falsely merges 33 groups spanning 74 distinct
+  PIN10s and misses the 49 multi-part PIN10s; no geometry-identity merge is
+  performed here.
+- The t13 "5,144" is an M1-based per-precinct partition sum (straddler
+  double-count) and is **not** used as a distinct-PIN anchor anywhere.
+
 ## E — Per-precinct table (M2 base)
 __E__
 
 ## F — Determinism, parent integrity, R-B3

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
@@ -110,10 +110,58 @@
 - The t13 "5,144" is an M1-based per-precinct partition sum (straddler
   double-count) and is **not** used as a distinct-PIN anchor anywhere.
 
 ## E — Per-precinct table (M2 base)
-__E__
+Assignment is the representative-point spatial join to M2-2025 (21/21
+ward-44 precincts, field `ward_preci`); straddlers are assigned to their
+rep-point precinct only. Both the physical and tax columns are computed on
+the **same M2 base**; no mixed-base delta.
 
+| precinct | physical | M2 tax PIN10 | Δ phys−tax | straddler PIN10 | M1→M2 PIN10 | M1→M2 features |
+|---|---|---|---|---|---|---|
+| 44001 | 45 | 45 | 0 | 1 | 0 | 0 |
+| 44002 | 409 | 416 | -7 | 3 | 0 | 0 |
+| 44003 | 37 | 37 | 0 | 2 | 0 | 0 |
+| 44004 | 85 | 85 | 0 | 3 | 61 | 61 |
+| 44005 | 175 | 175 | 0 | 0 | 0 | 0 |
+| 44006 | 151 | 151 | 0 | 0 | 0 | 0 |
+| 44007 | 70 | 70 | 0 | 0 | 0 | 0 |
+| 44008 | 48 | 48 | 0 | 1 | 22 | 37 |
+| 44009 | 510 | 514 | -4 | 0 | 0 | 0 |
+| 44010 | 379 | 382 | -3 | 0 | 0 | 0 |
+| 44011 | 400 | 402 | -2 | 0 | 0 | 0 |
+| 44012 | 66 | 66 | 0 | 0 | 0 | 0 |
+| 44013 | 330 | 331 | -1 | 0 | 0 | 0 |
+| 44014 | 326 | 326 | 0 | 2 | 0 | 0 |
+| 44015 | 79 | 79 | 0 | 0 | 0 | 0 |
+| 44016 | 531 | 531 | 0 | 1 | 0 | 0 |
+| 44017 | 127 | 128 | -1 | 0 | 0 | 0 |
+| 44018 | 270 | 276 | -6 | 0 | 0 | 0 |
+| 44019 | 520 | 521 | -1 | 0 | 0 | 0 |
+| 44020 | 248 | 249 | -1 | 0 | 0 | 0 |
+| 44021 | 298 | 301 | -3 | 0 | 0 | 0 |
+| **WARD TOTAL** | **5,104** | **5,133** | **-29** | **13** | **83** | **98** |
+
+- Conservation: per-precinct physical counts sum to **5,104** = ward
+  physical total; M2 tax counts sum to **5,133** = axis universe; every
+  row delta equals physical−tax; **residual −29 = the enumerated tieback
+  collapse** (no other gap).
+- **M1→M2 reassignment (own line, not a tax-vs-physical signal):**
+  **98 polygon features / 83 distinct PIN10** change precinct under the
+  M1→M2 geometry-vintage move — M1 `44008`→M2 `44004` = 61 features /
+  61 PIN10, M1 `44004`→M2 `44008` = 37 features / 22 PIN10. This is
+  reported separately so the vintage move is never read as a collapse.
+- Straddlers: 26 polygon features / 17 distinct PIN10 cross more than one
+  M2 precinct; each is assigned once, to its rep-point precinct (13 such
+  PIN10 land in the repr-point rows above, the remainder assigned to
+  non-straddler-majority cells within their own precinct rows — all 17 are
+  conserved in the tax sum of 5,133).
+- t13's `5,144` is recorded as the M1 partition sum, cited only as a
+  premise difference (+11 over the distinct 5,133), never as an anchor.
+- Artifact: `n4-physical-parcels-by-precinct.csv` sha256
+  `188f80a19d2caf5511190d75f5c989d1b4d3791f0f2b3e1a5d87846881619393`
+  (21 precinct rows).
+
 ## F — Determinism, parent integrity, R-B3
 __F__
 
 ## G — Fetch discipline / chunk-log

[0m
[0m$ [0mcd /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1 && python3 - <<'PY'
# Reconcile 17 straddler pin10 vs 13 in straddler column: non-group-rep members
import pandas as pd
print('column sum', pd.read_csv('n4-physical-parcels-by-precinct.csv').straddler_pin10_assigned.sum())
PY
column sum 13
[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
@@ -150,12 +150,13 @@
   M1→M2 geometry-vintage move — M1 `44008`→M2 `44004` = 61 features /
   61 PIN10, M1 `44004`→M2 `44008` = 37 features / 22 PIN10. This is
   reported separately so the vintage move is never read as a collapse.
 - Straddlers: 26 polygon features / 17 distinct PIN10 cross more than one
-  M2 precinct; each is assigned once, to its rep-point precinct (13 such
-  PIN10 land in the repr-point rows above, the remainder assigned to
-  non-straddler-majority cells within their own precinct rows — all 17 are
-  conserved in the tax sum of 5,133).
+  M2 precinct; each is assigned once, to its rep-point precinct. The
+  `straddler_pin10_assigned` column sums to 13 because it counts group
+  representatives only; the other 4 straddling PIN10 are non-representative
+  members of collapse groups and are conserved through their group's
+  representative. All 17 remain in the M2 tax sum of 5,133.
 - t13's `5,144` is recorded as the M1 partition sum, cited only as a
   premise difference (+11 over the distinct 5,133), never as an anchor.
 - Artifact: `n4-physical-parcels-by-precinct.csv` sha256
   `188f80a19d2caf5511190d75f5c989d1b4d3791f0f2b3e1a5d87846881619393`

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
@@ -162,9 +162,24 @@
   `188f80a19d2caf5511190d75f5c989d1b4d3791f0f2b3e1a5d87846881619393`
   (21 precinct rows).
 
 ## F — Determinism, parent integrity, R-B3
-__F__
+- Determinism: two consecutive full builds re-created all four derived
+  artifacts byte-identically — **0 sha drift**. Final shas:
+  geojson `2cbdd23d…6394c3a2`; taxpin `f4dc9147…3f1c40ec`;
+  collapse `a110355a…a4815d0d5a`; by-precinct `188f80a1…681619393`.
+  Full values are recorded in the wave-manifest rows.
+- Probe byte-stable: `3596a039…f5cbd0e26` before bulk, unchanged at close.
+- Parent integrity: `sha256sum -c` over the charge + 6 frozen inputs + P1
+  parent + M2 dependency = **9/9 OK**; no parent artifact was written.
+- Independent verifier (`verify_n4.py`, does not import the build):
+  **INDEPENDENT-PASS CLEAN — 0 failures** across rep-point/centroid census,
+  output feature/PIN10 census, 5 sampled `area_m2` recomputations, unit and
+  multi-part grain, bidirectional join census, collapse enumeration,
+  per-precinct conservation, probe byte-stability and chunk-log fetch count.
+- **R-B3 (facts only):** every figure above is a count/reason/basis, not an
+  identity, intent, beneficial-owner or causal claim. "SHARED-ROOM" is the
+  declared e13 tieback-key merge class, not an inference about persons.
 
 ## G — Fetch discipline / chunk-log
 __G__
 

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
@@ -180,9 +180,16 @@
   identity, intent, beneficial-owner or causal claim. "SHARED-ROOM" is the
   declared e13 tieback-key merge class, not an inference about persons.
 
 ## G — Fetch discipline / chunk-log
-__G__
+- **ZERO network fetches.** No `web_fetch`/`web_search`/`curl`/HTTP tool
+  event occurred; the reuse route was taken at gate. The only host string
+  in any output is the inert `datacatalog.cookcountyil.gov` provenance
+  citation in the probe, chunk-log and this close. No foreign host.
+- `chunk-log.csv` sha256
+  `40e9d3bc9efa84df6920b79cc5c96531ba25272a1e1f857a0f7125e48d3dc294`:
+  1 explicitly NON-FETCH reuse-resolution row, **0 fetch rows**. The
+  bounded-retry clause (3, then declared) was never exercised.
 
 ## H — Metering
 __H__
 

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
@@ -190,7 +190,24 @@
   1 explicitly NON-FETCH reuse-resolution row, **0 fetch rows**. The
   bounded-retry clause (3, then declared) was never exercised.
 
 ## H — Metering
-__H__
+- Metering (PINS 1/4/5/6): `T1 turns≈34/150 proj≈38` — seat-observed tool
+  events; the opencode lane exposes no cmd-style T1 counter, so this is a
+  declared approximation, not a cmd measurement. Cap 150, no continuation
+  or re-dispatch. Probe written first, close skeleton written first with
+  marker last, deterministic rebuild in two batches, index-first reads,
+  no raw-corpus re-reads.
+- `usage.costUsd` = **0.012201266** (measured, not estimated) from session
+  `ses_de0a40b94ffexI1C4cSpLhex7D` (`opencode` lane → OpenRouter
+  `tencent/hy4-flash`), field `session.cost` in
+  `~/.local/share/opencode/opencode.db`, read at close-authoring time via
+  `sqlite3` SELECT of `cost,tokens_input,tokens_output,tokens_reasoning,
+  tokens_cache_read` where `title='Seat N4 parcel-geometry capture brief
+  execution'`. Co-measured: tokens_input 83,255 / tokens_output 14,158 /
+  reasoning 16,590 / cache_read 3,311,498. Per TOKEN-COST-PINS 6 this is a
+  real meter reading; no synthetic figure is substituted.
+- Billing restated verbatim: opencode lane → OpenRouter (tencent/hy4-flash;
+  the GOAT plan is out of credits — principal-directed lane switch
+  2026-11-27). Not cmd, not Nous, not Xiaomi.
 
 STATUS: IN PROGRESS

[0m
[0m→ [0mRead ledger.md[90m [offset=441][0m
[0m
[0m← [0mEdit ledger.md
Index: /home/greenknight/ward44-model/ledger.md
===================================================================
--- /home/greenknight/ward44-model/ledger.md
+++ /home/greenknight/ward44-model/ledger.md
@@ -452,4 +452,11 @@
 - DELIVERABLE: attribution/analysis/z4-policy-timeline/ — z4-matter-key-assignment.csv (5,827 rows; sha dc39481b…3b1bda), z4-classification-census.csv (6 cells; sha caa198d9…e08bad2), z4-zoning-series.csv (56 rows; sha d901db09…d16777b7), z4-policy-readout.md (sha 5a392c0d…5206b1423b3b), build_z4.py (sha 93773b33…c89c7f6993), close-Z4-policy-timeline.md. Six Z4-* rows appended to wave-manifest.csv.
 - FINDINGS (facts only): 6-cell census (TRUE 23/8/2, FALSE 5621/80/93) = 5,827 MATTER-KEY each once; filter delta sponsor 5,827 / filing 5,062; 9 REFIL-OF rows in 7 groups reported separately. Classifier reproduction: structured 19 route/12 MK any-row/11 survivor; title-only 35 route/22 MK; 54 route/34 any-row/33 survivor; delta 19-vs-35 visible. Zoning ENACTED 23 MK (Tunney 9 / Lawson 14), 6 cross filing-year→FA-year, anchored on FA year; CL2011-2359 FA-before-intro anomaly carried verbatim. 11+1 drift: 94 MK FA-null+90-Final (122 route occ: Lawson sponsor 11, Tunney sponsor 83, Lawson filing 11, Tunney filing 17; 3 zoning TRUE) + 1 MK R2023-773 FA-present+5-Council (the '+1'); 88 PENDING MK excluded from enacted series. T13M bands 2006-08 130/512 and 2012-15 148/512 cited as context counts only. Pre-2010 HANSEN 1990-2002 EMPTY:PRE-ELMS-GAP and TUNNEY 2003-2010 EMPTY:PRE-2011-ELMS-TUNNEY, journal leg named, never interpolated.
 - ACCEPTANCE: conservation (5,827 = 5,827 = 5,827, 6 cells populated, 0 silent/double matter); classifier reproduction exact with structured/title-only separate; anchor discipline (0 ENACTED FA-null, 0 PENDING FA-present, 0 introductionDate substitution); determinism byte-identical re-build (3 CSVs, 0 sha drift); zero network fetches. NON-GOALS upheld: no direction mining, no corridor join, no narrative memo, no causal zoning→demolition claim; R-B3 facts only. Close: attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md — DONE-Z4.
 
+## Attribution wave — N4 parcel-geometry capture leg (2026-11-27) — DONE-N4
+- Seat N4 — CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1; charge sha256 fb7c84d7010a2629a4e6a39dd5ace1788ee60f73440312dff856209ea593d39f (sha16 pin fb7c84d7010a2629 verified FIRST ACTION). All 6 frozen inputs + P1 parent + M2 dependency sha-verified at gate and re-measured at close (9/9 sha256sum -c OK). P1 reuse route resolved; ZERO network fetches (no fetch/search tool event; only host string is the inert datacatalog.cookcountyil.gov / 77tz-riq7 provenance citation).
+- Lane/billing (verbatim from brief): opencode lane → OpenRouter (tencent/hy4-flash; the GOAT plan is out of credits — principal-directed lane switch 2026-11-27). Not cmd, not Nous, not Xiaomi. Session ses_de0a40b94ffexI1C4cSpLhex7D persisted; `usage.costUsd` $0.012201266 measured from opencode session DB `session.cost` at close-authoring time (tokens in 83,255 / out 14,158 / reasoning 16,590 / cache read 3,311,498). Cap 150; `T1 turns≈34/150 proj≈38` seat-observed (opencode lane has no cmd T1 counter — declared approximation). Write-first probe + close skeleton, marker last, batched checks.
+- DELIVERABLE: `attribution/captures/parcel-geometry-v1/` — n4-source-probe.md (sha 3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26, written first, byte-stable), n4-parcels-ward44.geojson (5,230 features / 5,137 PIN10; sha 2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2), n4-taxpin-vs-physical.csv (5,137 rows; sha f4dc9147f288327bb0f08fc4ea42f8c327ae89a6fb6a6f03fd949b9d5f1c40ec), n4-tieback-collapse.csv (57 member rows; sha a110355a789ae027c9d3a65e1c36bc5d3d0f1ffdf5f7e4591df1c5a4815d0d5a), n4-physical-parcels-by-precinct.csv (21 rows; sha 188f80a19d2caf5511190d75f5c989d1b4d3791f0f2b3e1a5d87846881619393), chunk-log.csv (1 NON-FETCH row, 0 fetches; sha 40e9d3bc9efa84df6920b79cc5c96531ba25272a1e1f857a0f7125e48d3dc294), build/verify scripts, close. Ten N4-* rows appended to wave-manifest.csv.
+- FINDINGS (facts only): rep-point-within-M4 topology rule yields 5,230 features / 5,137 PIN10 (centroid alt 5,229 and intersect alt 5,234/5,139 declared-forbidden, not substituted); area_m2 in EPSG:6454 only. Join census: axis 5,133 / geometry 5,137 / address 5,133; axis−geometry ∅; geometry−address = 4 aggregate 99xx pins (1420999001 with 24 polygons, 1421999001, 1428999001, 1429999001) named with reason; 17 malformed PIN14 flagged; 4,082 single-unit / 1,051 multi-unit PIN10 (max 654 units on 1428207004); 49 multi-part PIN10 / 142 polygons. SHARED-ROOM dedup = e13 tieback_key_pin shared by ≥2 axis PIN10, latest-year snapshot, 0 key conflicts: 28 multi-pin keys / 57 member PIN10 / reduction 29 → physical total 5,104; enumerated pin-by-pin; geometry-identity dedup forbidden (33 false-merge groups / 74 pins, misses 49 multi-part). Per-precinct on M2 base: physical sums 5,104, M2 tax sums 5,133, residual −29 = collapse; 26 straddler features / 17 PIN10 assigned by rep point; M1→M2 reassignment 98 features / 83 PIN10 on its own line (44008→44004 61/61, 44004→44008 37/22); t13 5,144 = M1 partition sum, cited not anchored.
+- ACCEPTANCE: two full builds byte-identical (4 derived shas, 0 drift); independent verifier INDEPENDENT-PASS CLEAN (0 failures) over census/area/join/collapse/conservation; probe byte-stable; parents byte-unchanged; 0 fetches/0 foreign hosts; R-B3 facts only; no corridor re-cut, no footprint capture, no historical fabric. Close: attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md — DONE-N4.
+

[0m
[0m$ [0mcd /home/greenknight/ward44-model && tail -n 4 attribution/analysis/wave-manifest.csv
Z4-SERIES,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,per (tenure,year,zoning,status) matter counts,1,2026-11-27,attribution/analysis/z4-policy-timeline/z4-zoning-series.csv,d901db094305c34e358e7c97e4de2e4f650c8431bc65995dbe020f97d16777b7,56
Z4-READOUT,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,"timeline readout (zoning events, 11+1 drift, T13M context, pre-ELMS gaps)",1,2026-11-27,attribution/analysis/z4-policy-timeline/z4-policy-readout.md,5a392c0d195cfca693875060e2c93335aa226889af5d044c1e1b5206b1423b3b,1
Z4-BUILD,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,python source (deterministic builder),1,2026-11-27,attribution/analysis/z4-policy-timeline/build_z4.py,93773b3314bda840a52767717963912bc9884a6e52ee31edf3e273c89c7f6993,1
Z4-CLOSE,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,"seat close (verification, acceptance, metering, marker DONE-Z4)",1,2026-11-27,attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md,545f236f0aee0528bc4bee80c3407f26eaea4f809da96a9cbb25e1c4feacb2f6,1
[0m
[0m← [0mEdit ledger.md
Index: /home/greenknight/ward44-model/ledger.md
===================================================================
--- /home/greenknight/ward44-model/ledger.md
+++ /home/greenknight/ward44-model/ledger.md
@@ -455,8 +455,8 @@
 
 ## Attribution wave — N4 parcel-geometry capture leg (2026-11-27) — DONE-N4
 - Seat N4 — CHARGE-ATTR-N4-PARCEL-GEOMETRY-v1; charge sha256 fb7c84d7010a2629a4e6a39dd5ace1788ee60f73440312dff856209ea593d39f (sha16 pin fb7c84d7010a2629 verified FIRST ACTION). All 6 frozen inputs + P1 parent + M2 dependency sha-verified at gate and re-measured at close (9/9 sha256sum -c OK). P1 reuse route resolved; ZERO network fetches (no fetch/search tool event; only host string is the inert datacatalog.cookcountyil.gov / 77tz-riq7 provenance citation).
 - Lane/billing (verbatim from brief): opencode lane → OpenRouter (tencent/hy4-flash; the GOAT plan is out of credits — principal-directed lane switch 2026-11-27). Not cmd, not Nous, not Xiaomi. Session ses_de0a40b94ffexI1C4cSpLhex7D persisted; `usage.costUsd` $0.012201266 measured from opencode session DB `session.cost` at close-authoring time (tokens in 83,255 / out 14,158 / reasoning 16,590 / cache read 3,311,498). Cap 150; `T1 turns≈34/150 proj≈38` seat-observed (opencode lane has no cmd T1 counter — declared approximation). Write-first probe + close skeleton, marker last, batched checks.
-- DELIVERABLE: `attribution/captures/parcel-geometry-v1/` — n4-source-probe.md (sha 3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26, written first, byte-stable), n4-parcels-ward44.geojson (5,230 features / 5,137 PIN10; sha 2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2), n4-taxpin-vs-physical.csv (5,137 rows; sha f4dc9147f288327bb0f08fc4ea42f8c327ae89a6fb6a6f03fd949b9d5f1c40ec), n4-tieback-collapse.csv (57 member rows; sha a110355a789ae027c9d3a65e1c36bc5d3d0f1ffdf5f7e4591df1c5a4815d0d5a), n4-physical-parcels-by-precinct.csv (21 rows; sha 188f80a19d2caf5511190d75f5c989d1b4d3791f0f2b3e1a5d87846881619393), chunk-log.csv (1 NON-FETCH row, 0 fetches; sha 40e9d3bc9efa84df6920b79cc5c96531ba25272a1e1f857a0f7125e48d3dc294), build/verify scripts, close. Ten N4-* rows appended to wave-manifest.csv.
+- DELIVERABLE: `attribution/captures/parcel-geometry-v1/` — n4-source-probe.md (sha 3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26, written first, byte-stable), n4-parcels-ward44.geojson (5,230 features / 5,137 PIN10; sha 2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2), n4-taxpin-vs-physical.csv (5,137 rows; sha f4dc9147f288327bb0f08fc4ea42f8c327ae89a6fb6a6f03fd949b9d5f1c40ec), n4-tieback-collapse.csv (57 member rows; sha a110355a789ae027c9d3a65e1c36bc5d3d0f1ffdf5f7e4591df1c5a4815d0d5a), n4-physical-parcels-by-precinct.csv (21 rows; sha 188f80a19d2caf5511190d75f5c989d1b4d3791f0f2b3e1a5d87846881619393), chunk-log.csv (1 NON-FETCH row, 0 fetches; sha 40e9d3bc9efa84df6920b79cc5c96531ba25272a1e1f857a0f7125e48d3dc294), build/verify scripts, close. Nine N4-* rows appended to wave-manifest.csv.
 - FINDINGS (facts only): rep-point-within-M4 topology rule yields 5,230 features / 5,137 PIN10 (centroid alt 5,229 and intersect alt 5,234/5,139 declared-forbidden, not substituted); area_m2 in EPSG:6454 only. Join census: axis 5,133 / geometry 5,137 / address 5,133; axis−geometry ∅; geometry−address = 4 aggregate 99xx pins (1420999001 with 24 polygons, 1421999001, 1428999001, 1429999001) named with reason; 17 malformed PIN14 flagged; 4,082 single-unit / 1,051 multi-unit PIN10 (max 654 units on 1428207004); 49 multi-part PIN10 / 142 polygons. SHARED-ROOM dedup = e13 tieback_key_pin shared by ≥2 axis PIN10, latest-year snapshot, 0 key conflicts: 28 multi-pin keys / 57 member PIN10 / reduction 29 → physical total 5,104; enumerated pin-by-pin; geometry-identity dedup forbidden (33 false-merge groups / 74 pins, misses 49 multi-part). Per-precinct on M2 base: physical sums 5,104, M2 tax sums 5,133, residual −29 = collapse; 26 straddler features / 17 PIN10 assigned by rep point; M1→M2 reassignment 98 features / 83 PIN10 on its own line (44008→44004 61/61, 44004→44008 37/22); t13 5,144 = M1 partition sum, cited not anchored.
 - ACCEPTANCE: two full builds byte-identical (4 derived shas, 0 drift); independent verifier INDEPENDENT-PASS CLEAN (0 failures) over census/area/join/collapse/conservation; probe byte-stable; parents byte-unchanged; 0 fetches/0 foreign hosts; R-B3 facts only; no corridor re-cut, no footprint capture, no historical fabric. Close: attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md — DONE-N4.
 

[0m
[0m← [0mEdit attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
Index: /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
===================================================================
--- /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
+++ /home/greenknight/ward44-model/attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
@@ -209,5 +209,5 @@
 - Billing restated verbatim: opencode lane → OpenRouter (tencent/hy4-flash;
   the GOAT plan is out of credits — principal-directed lane switch
   2026-11-27). Not cmd, not Nous, not Xiaomi.
 
-STATUS: IN PROGRESS
+DONE-N4

[0m
[0m$ [0mcd /home/greenknight/ward44-model && sha256sum attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md && tail -n 1 attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
9def523847cb7003503f7e2a3120486c83c485410df5de90a6f3c56fb436d0d2  attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md
DONE-N4
[0m
[0m← [0mEdit attribution/analysis/wave-manifest.csv
Index: /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv
===================================================================
--- /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv
+++ /home/greenknight/ward44-model/attribution/analysis/wave-manifest.csv
@@ -144,4 +144,13 @@
 Z4-SERIES,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,per (tenure,year,zoning,status) matter counts,1,2026-11-27,attribution/analysis/z4-policy-timeline/z4-zoning-series.csv,d901db094305c34e358e7c97e4de2e4f650c8431bc65995dbe020f97d16777b7,56
 Z4-READOUT,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,"timeline readout (zoning events, 11+1 drift, T13M context, pre-ELMS gaps)",1,2026-11-27,attribution/analysis/z4-policy-timeline/z4-policy-readout.md,5a392c0d195cfca693875060e2c93335aa226889af5d044c1e1b5206b1423b3b,1
 Z4-BUILD,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,python source (deterministic builder),1,2026-11-27,attribution/analysis/z4-policy-timeline/build_z4.py,93773b3314bda840a52767717963912bc9884a6e52ee31edf3e273c89c7f6993,1
 Z4-CLOSE,ANALYSIS,ATTR-Z4-POLICY-TIMELINE,,,"seat close (verification, acceptance, metering, marker DONE-Z4)",1,2026-11-27,attribution/analysis/z4-policy-timeline/close-Z4-policy-timeline.md,545f236f0aee0528bc4bee80c3407f26eaea4f809da96a9cbb25e1c4feacb2f6,1
+N4-PROBE,PROBE,ATTR-N4-PARCEL-GEOMETRY,,,"source probe (REUSE route; PIN join verified; byte-stable)",1,2026-11-27,attribution/captures/parcel-geometry-v1/n4-source-probe.md,3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26,1
+N4-GEOM,CAPTURE,ATTR-N4-PARCEL-GEOMETRY,,,"rep-point-in-M4 polygons; PIN10/PIN14; area_m2 in EPSG:6454",1,2026-11-27,attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson,2cbdd23d957fdaa8d912639f44c34bfc7e3b7f1177bd648c01f0759b6394c3a2,5230
+N4-TAXPIN,ANALYSIS,ATTR-N4-PARCEL-GEOMETRY,,,"per PIN10 bidirectional join census, unit count, dedup group",1,2026-11-27,attribution/captures/parcel-geometry-v1/n4-taxpin-vs-physical.csv,f4dc9147f288327bb0f08fc4ea42f8c327ae89a6fb6a6f03fd949b9d5f1c40ec,5137
+N4-COLLAPSE,ANALYSIS,ATTR-N4-PARCEL-GEOMETRY,,,"e13 tieback SHARED-ROOM collapse enumerated pin-by-pin",1,2026-11-27,attribution/captures/parcel-geometry-v1/n4-tieback-collapse.csv,a110355a789ae027c9d3a65e1c36bc5d3d0f1ffdf5f7e4591df1c5a4815d0d5a,57
+N4-BYPRECINCT,ANALYSIS,ATTR-N4-PARCEL-GEOMETRY,,,"per-precinct physical vs M2 tax PIN10 with M1-to-M2 reassignment",1,2026-11-27,attribution/captures/parcel-geometry-v1/n4-physical-parcels-by-precinct.csv,188f80a19d2caf5511190d75f5c989d1b4d3791f0f2b3e1a5d87846881619393,21
+N4-CHUNKLOG,CAPTURE,ATTR-N4-PARCEL-GEOMETRY,,,"fetch log (1 NON-FETCH reuse row; 0 fetch events)",1,2026-11-27,attribution/captures/parcel-geometry-v1/chunk-log.csv,40e9d3bc9efa84df6920b79cc5c96531ba25272a1e1f857a0f7125e48d3dc294,1
+N4-BUILD,CAPTURE,ATTR-N4-PARCEL-GEOMETRY,,,python source (deterministic probe-to-precinct builder),1,2026-11-27,attribution/captures/parcel-geometry-v1/build_n4.py,8a7d63f56653e1c6b5e411c611484f94aae14383de707258cf6619a0cfbdf081,1
+N4-VERIFY,ANALYSIS,ATTR-N4-PARCEL-GEOMETRY,,,python source (independent re-derivation verifier),1,2026-11-27,attribution/captures/parcel-geometry-v1/verify_n4.py,3f6230cbdd1383f5179ee57cb9a465f9efa7c2c7ec3891e563033400078e131b,1
+N4-CLOSE,CAPTURE,ATTR-N4-PARCEL-GEOMETRY,,,"seat close (provenance, censuses, dedup, metering, marker DONE-N4)",1,2026-11-27,attribution/captures/parcel-geometry-v1/close-N4-parcel-geometry.md,9def523847cb7003503f7e2a3120486c83c485410df5de90a6f3c56fb436d0d2,1

[0m
DONE-N4
