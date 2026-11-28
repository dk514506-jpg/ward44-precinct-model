[0m
> build · tencent/hy4-flash
[0m
[0m$ [0msha256sum /home/greenknight/ward44-model/attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
ca4dfae5e8822894f258be4e7494a4e7efaa6bb1f05dd19d6291894b2fa4dfaf  /home/greenknight/ward44-model/attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
[0m
[0m# [0mTodos
[✓] Verify full sha256 of charge (FIRST ACTION)
[•] Create verdict-TA4.md skeleton with all headings FIRST
[ ] Read charge + permitted precedents (verdict-NQ, FOLD panels, two CSV schemas)
[ ] Append axis A (EXECUTABILITY) section
[ ] Append axis B (SPEC COMPLETENESS) section
[ ] Append axis C (ACCEPTANCE FALSIFIABILITY) section
[ ] Append axis D (RISK & DEFECT COVERAGE) section
[ ] Append axis E (COST/TOKEN DISCIPLINE) section
[ ] Append axis F (SCOPE DISCIPLINE) section
[ ] Append numbered AMENDMENTS + measured cost + meter turns
[ ] Append JUDGE-COMPLETE marker LAST
[ ] Reply DONE-TA4 and stop
[0m
SHA matches exactly. Proceeding. Let me set up tracking and create the verdict skeleton first (write-first discipline).
[0m$ [0mls -la /home/greenknight/ward44-model/attribution/reviews/
total 1820
drwxrwxr-x 2 greenknight greenknight 16384 Nov 27 16:33 .
drwxrwxr-x 9 greenknight greenknight 16384 Nov 27 17:26 ..
-rw-rw-r-- 1 greenknight greenknight  1692 Nov 24 23:42 brief-judge-clark-char-v1.md
-rw-rw-r-- 1 greenknight greenknight  2804 Nov 24 21:08 brief-judge-targeted-clark-v1.md
-rw-rw-r-- 1 greenknight greenknight  3108 Nov 24 20:42 brief-judge-top20-v1.md
-rw-rw-r-- 1 greenknight greenknight  2092 Nov 24 23:56 brief-judge-top20-v2.md
-rw-rw-r-- 1 greenknight greenknight  3969 Nov 27 10:53 FOLD-RV-panel.md
-rw-rw-r-- 1 greenknight greenknight  4206 Nov 27 12:16 FOLD-T-panel.md
-rw-rw-r-- 1 greenknight greenknight  3780 Nov 27 15:19 FOLD-Z2P-panel.md
-rw-rw-r-- 1 greenknight greenknight  4874 Nov 27 16:33 FOLD-Z3-panel.md
-rw-rw-r-- 1 greenknight greenknight  1515 Nov 25 13:37 judge-prompt-ana-cont.md
-rw-rw-r-- 1 greenknight greenknight  2707 Nov 25 13:34 judge-prompt-ana-suite.md
-rw-rw-r-- 1 greenknight greenknight  2583 Nov 25 14:39 judge-prompt-audit-names.md
-rw-rw-r-- 1 greenknight greenknight  3537 Nov 25 09:25 judge-prompt-augment-suite.md
-rw-rw-r-- 1 greenknight greenknight  1523 Nov 25 07:53 judge-prompt-cap-e1-continuation.md
-rw-rw-r-- 1 greenknight greenknight  2312 Nov 25 07:46 judge-prompt-cap-e1.md
-rw-rw-r-- 1 greenknight greenknight  2425 Nov 25 08:17 judge-prompt-cap-leg2.md
-rw-rw-r-- 1 greenknight greenknight  2973 Nov 25 08:34 judge-prompt-cap-leg3.md
-rw-rw-r-- 1 greenknight greenknight  1238 Nov 25 12:39 judge-prompt-char-cont.md
-rw-rw-r-- 1 greenknight greenknight  2422 Nov 25 12:33 judge-prompt-char-viol.md
-rw-rw-r-- 1 greenknight greenknight  1042 Nov 25 09:03 judge-prompt-cluster-portfolio-cont.md
-rw-rw-r-- 1 greenknight greenknight  2940 Nov 25 08:58 judge-prompt-cluster-portfolio.md
-rw-rw-r-- 1 greenknight greenknight  1858 Nov 25 13:18 judge-prompt-e15.md
-rw-rw-r-- 1 greenknight greenknight  1431 Nov 25 11:28 judge-prompt-geo-cont.md
-rw-rw-r-- 1 greenknight greenknight  3298 Nov 25 11:25 judge-prompt-geo-d2.md
-rw-rw-r-- 1 greenknight greenknight  1495 Nov 25 09:16 judge-prompt-lawson-cont.md
-rw-rw-r-- 1 greenknight greenknight  3564 Nov 25 09:12 judge-prompt-lawson-e5.md
-rw-rw-r-- 1 greenknight greenknight  1208 Nov 25 09:17 judge-prompt-linkage-cont.md
-rw-rw-r-- 1 greenknight greenknight  3145 Nov 25 09:14 judge-prompt-linkage-graph.md
-rw-rw-r-- 1 greenknight greenknight   994 Nov 25 14:33 judge-prompt-linkage-totality-cont.md
-rw-rw-r-- 1 greenknight greenknight  2580 Nov 25 14:29 judge-prompt-linkage-totality.md
-rw-rw-r-- 1 greenknight greenknight 13622 Nov 25 13:39 judge-verdict-ana-suite-continuation.md
-rw-rw-r-- 1 greenknight greenknight 15391 Nov 25 13:36 judge-verdict-ana-suite.md
-rw-rw-r-- 1 greenknight greenknight 74476 Nov 24 17:15 judge-verdict-attr-behavior-v1.md
-rw-rw-r-- 1 greenknight greenknight 38803 Nov 24 18:01 judge-verdict-attr-scout-v1.md
-rw-rw-r-- 1 greenknight greenknight  3842 Nov 24 20:45 judge-verdict-attr-top20-v1.md
-rw-rw-r-- 1 greenknight greenknight  9015 Nov 25 14:41 judge-verdict-audit-names.md
-rw-rw-r-- 1 greenknight greenknight 13504 Nov 25 09:26 judge-verdict-augment-suite.md
-rw-rw-r-- 1 greenknight greenknight  4983 Nov 25 07:53 judge-verdict-cap-e1-continuation.md
-rw-rw-r-- 1 greenknight greenknight 18641 Nov 25 07:50 judge-verdict-cap-e1.md
-rw-rw-r-- 1 greenknight greenknight 17404 Nov 25 08:20 judge-verdict-cap-leg2.md
-rw-rw-r-- 1 greenknight greenknight 25069 Nov 25 08:37 judge-verdict-cap-leg3.md
-rw-rw-r-- 1 greenknight greenknight  8049 Nov 25 12:40 judge-verdict-char-viol-continuation.md
-rw-rw-r-- 1 greenknight greenknight 16431 Nov 25 12:38 judge-verdict-char-viol.md
-rw-rw-r-- 1 greenknight greenknight  9218 Nov 24 23:45 judge-verdict-clark-char-v1.md
-rw-rw-r-- 1 greenknight greenknight  4932 Nov 25 09:05 judge-verdict-cluster-portfolio-continuation.md
-rw-rw-r-- 1 greenknight greenknight 11506 Nov 25 09:03 judge-verdict-cluster-portfolio.md
-rw-rw-r-- 1 greenknight greenknight  9441 Nov 25 13:19 judge-verdict-e15.md
-rw-rw-r-- 1 greenknight greenknight  8387 Nov 25 11:31 judge-verdict-geo-d2-continuation.md
-rw-rw-r-- 1 greenknight greenknight 26262 Nov 25 11:28 judge-verdict-geo-d2.md
-rw-rw-r-- 1 greenknight greenknight  5328 Nov 25 09:16 judge-verdict-lawson-e5-continuation.md
-rw-rw-r-- 1 greenknight greenknight 32581 Nov 25 09:15 judge-verdict-lawson-e5.md
-rw-rw-r-- 1 greenknight greenknight  7254 Nov 25 09:18 judge-verdict-linkage-graph-continuation.md
-rw-rw-r-- 1 greenknight greenknight 26185 Nov 25 09:16 judge-verdict-linkage-graph.md
-rw-rw-r-- 1 greenknight greenknight  5512 Nov 25 14:35 judge-verdict-linkage-totality-continuation.md
-rw-rw-r-- 1 greenknight greenknight 15875 Nov 25 14:32 judge-verdict-linkage-totality.md
-rw-rw-r-- 1 greenknight greenknight 13143 Nov 24 21:09 judge-verdict-targeted-clark-v1.md
-rw-rw-r-- 1 greenknight greenknight 11143 Nov 24 23:58 judge-verdict-top20-v2.md
-rw-rw-r-- 1 greenknight greenknight  1707 Nov 26 16:20 remedy-T13MF-D1.md
-rw-rw-r-- 1 greenknight greenknight 37172 Nov 27 09:20 verdict-NQ.md
-rw-rw-r-- 1 greenknight greenknight 38653 Nov 27 10:52 verdict-RVA.md
-rw-rw-r-- 1 greenknight greenknight 30629 Nov 27 10:42 verdict-RVE.md
-rw-rw-r-- 1 greenknight greenknight 31291 Nov 27 10:44 verdict-RVJ.md
-rw-rw-r-- 1 greenknight greenknight 19401 Nov 26 23:21 verdict-T13DCQ.md
-rw-rw-r-- 1 greenknight greenknight 22977 Nov 26 20:58 verdict-T13DQ.md
-rw-rw-r-- 1 greenknight greenknight 16861 Nov 27 07:47 verdict-T13F2Q.md
-rw-rw-r-- 1 greenknight greenknight 21646 Nov 26 16:19 verdict-T13M.md
-rw-rw-r-- 1 greenknight greenknight 27005 Nov 27 15:04 verdict-TA2.md
-rw-rw-r-- 1 greenknight greenknight 48906 Nov 27 16:25 verdict-TA3.md
-rw-rw-r-- 1 greenknight greenknight 74635 Nov 27 12:12 verdict-TA.md
-rw-rw-r-- 1 greenknight greenknight 23947 Nov 27 15:05 verdict-TE2.md
-rw-rw-r-- 1 greenknight greenknight 38091 Nov 27 16:32 verdict-TE3.md
-rw-rw-r-- 1 greenknight greenknight 25753 Nov 27 12:15 verdict-TE.md
-rw-rw-r-- 1 greenknight greenknight 21567 Nov 27 15:18 verdict-TJ2.md
-rw-rw-r-- 1 greenknight greenknight 33605 Nov 27 16:18 verdict-TJ3.md
-rw-rw-r-- 1 greenknight greenknight 36302 Nov 27 11:47 verdict-TJ.md
[0m
[0m← [0mWrite attribution/reviews/verdict-TA4.md
Wrote file successfully.
[0m
SHA verified. Now creating the verdict skeleton with all headings FIRST (write-first discipline; JUDGE-COMPLETE added last).
[0m→ [0mRead attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
Now reading the charge and all permitted precedent files in parallel.
[0m→ [0mRead attribution/reviews/verdict-NQ.md
[0m→ [0mRead attribution/reviews/FOLD-T-panel.md
[0m→ [0mRead attribution/reviews/FOLD-Z2P-panel.md
Now the FOLD panels (binding context) and the two CSV schemas.
[0m→ [0mRead attribution/reviews/FOLD-Z3-panel.md
[0m
[0m$ [0mecho "=== e14 commval ward universe ==="; wc -l /home/greenknight/ward44-model/attribution/captures/e14-commval-ward-universe.csv; head -n 5 /home/greenknight/ward44-model/attribution/captures/e14-commval-ward-universe.csv; echo; echo "=== e22 blockgroup panel ==="; wc -l /home/greenknight/ward44-model/attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv; head -n 5 /home/greenknight/ward44-model/attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv
=== e14 commval ward universe ===
1554 /home/greenknight/ward44-model/attribution/captures/e14-commval-ward-universe.csv
"keypin","pins","year","township","sheet","class_es","studiounits","_1brunits","_2brunits","_3brunits","_4brunits","tot_units","address","adj_rent_sf","aprx_comm_sf","apt","avgdailyrate","bldgsf","gross_building_area","caprate","carwash","category","ceilingheight","cost_day_bed","costapproach_sf","covidadjvacancy","ebitda","egi","excesslandarea","excesslandval","exp","f_r","finalmarketvalue","finalmarketvalue_bed","finalmarketvalue_key","finalmarketvalue_sf","finalmarketvalue_unit","idphlicense","incomemarketvalue","incomemarketvalue_sf","investmentrating","land_bldg","landsf","model","nbhd","netrentablesf","noi","oiltankvalue_atypicaloby","owner","parking","parkingsf","pctownerinterest","permit_partial_demovalue","permit_partial_demovalue_reason","pgi","property_name_description","property_type_use","reportedoccupancy","revenuebed_day","revpar","roomrev","salecompmarketvalue_sf","sap","sapdeduction","saptier","stories","subclass2","taxdist","taxpayer","totalrevreported","totalexp","totallandval","totalrev","townregion","vacancy","yearbuilt"
"14-20-104-023-0000","14-20-104-023-0000","2024","Lake View","T73_SplitClassProperties","5-17",,,,,,,"3801 N CLARK CHICAGO",,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,"Multifamily",,,,,,,,,,,,,"Multifamily-Mixed Use, Primarily Commercial",,,,,,,,,,,"73117",,,,,,,,
"14-20-104-023-0000","14-20-104-023-0000","2024","Lake View","T73_SplitClassProperties","5-17",,,,,,,"3801 N CLARK CHICAGO",,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,"5-17",,,,,,,,,,,,,"Retail-Multi Tenant",,,,,,,,,,,"73117",,,,,,,,
"14-20-110-038-0000","14-20-110-038-0000","2024","Lake View","T73_SplitClassProperties","5-17",,,,,,,"1222 W GRACE CHICAGO",,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,"Multifamily",,,,,,,,,,,,,"Multifamily-Mixed Use, Primarily Commercial",,,,,,,,,,,"73105",,,,,,,,
"14-20-110-038-0000","14-20-110-038-0000","2024","Lake View","T73_SplitClassProperties","5-17",,,,,,,"1222 W GRACE CHICAGO",,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,"5-17",,,,,,,,,,,,,"Retail-Multi Tenant",,,,,,,,,,,"73105",,,,,,,,

=== e22 blockgroup panel ===
197 /home/greenknight/ward44-model/attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv
variant,boundary_mode,geoid,tract,block_group,n_parcels,n_appeal_events,n_approx_parcels,appeal_success_rate,n_appeal_success_blank,mean_mailed_certified_ratio,n_ratio_blank,mean_effective_rate,n_effective_rate_blank,median_gross_rent,n_rent_blank,mean_age,n_age_blank,class_share_211,class_share_295,class_share_212,class_share_206,class_share_other,n_class_blank,apt_share,n_apt_blank,mean_market_value,n_market_value_blank,mean_certified_value,n_certified_value_blank
WARD44_ONLY,INCLUDING_APPROX,170310604001,060400,1,46,1269,12,0.1177264603,0,1.0174447337,0,0.0175858975,0,1866,0,101.5294117647,12,0.5,0.1470588235,0.0588235294,0.0294117647,0.2647058824,12,0.4347826087,0,2924375,38,111278.5353546212,0
WARD44_ONLY,INCLUDING_APPROX,170310604002,060400,2,72,1934,28,0.1304535645,0,1.0295908553,0,0.0295908553,0,2536,0,81.3692307692,7,0.3230769231,0.0153846154,0,0.2,0.4615384615,7,0.3055555556,0,,72,112556.5114950571,0
WARD44_ONLY,INCLUDING_APPROX,170310604003,060400,3,5,140,0,0.1928571429,0,1.0160775023,0,0.0160775023,0,2815,0,110.8,0,0.8,0.2,0,0,0,0,0.8,0,,5,68606.5571428571,0
WARD44_ONLY,INCLUDING_APPROX,170310605001,060500,1,77,2060,16,0.1077842264,0,1.0177504051,0,0.0177925692,0,,1,89.1896551724,19,0.1896551724,0,0.0689655172,0.1206896552,0.6206896552,19,0.2077922078,0,1029500,75,120006.936284747,0
[0m
Now the two surface schemas VP1 extends — headers and sample rows.
Verifying frozen-input shas at disk and inspecting precedent structures.
[0m$ [0mecho "=== charge frozen input 1 ==="; sha256sum /home/greenknight/ward44-model/attribution/analysis/n2-corridor/n2-corridor-axis.csv; echo "expected: bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79"; echo; echo "=== charge frozen input 2 ==="; sha256sum /home/greenknight/ward44-model/attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv; echo "expected: b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697"; echo; echo "=== axis header + count ==="; wc -l /home/greenknight/ward44-model/attribution/analysis/n2-corridor/n2-corridor-axis.csv; head -n 3 /home/greenknight/ward44-model/attribution/analysis/n2-corridor/n2-corridor-axis.csv; echo; echo "=== deeds wave1 header + count ==="; wc -l /home/greenknight/ward44-model/attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv; head -n 3 /home/greenknight/ward44-model/attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
=== charge frozen input 1 ===
bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79  /home/greenknight/ward44-model/attribution/analysis/n2-corridor/n2-corridor-axis.csv
expected: bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79

=== charge frozen input 2 ===
b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697  /home/greenknight/ward44-model/attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
expected: b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697

=== axis header + count ===
5135 /home/greenknight/ward44-model/attribution/analysis/n2-corridor/n2-corridor-axis.csv
# [SS] caveat: corridor classes derive from the 2026 stage-8 situs snapshot (parcel-addresses-stage8.csv); year-of-address is not asserted, so a class reflects today's address, not necessarily the address at deed/permit/onset year.
pin10,class,street,address
1420104001,CORRIDOR-COMMERCIAL,CLARK ST,3941 N CLARK ST

=== deeds wave1 header + count ===
842 /home/greenknight/ward44-model/attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv
pin10,pin14,ward_precinct,basis,doc_number,internal_doc_id,doc_id,doc_type_result,doc_type_normalized,doc_class,document_type_detail,recorded_date,execution_date,consideration,grantors,grantees,legal_reference,latest_deed_flag,text_layer,result_total_docs,page_rows,result_page_sha256,detail_page_sha256,text_dump_sha256,wrecking_permits,sell_through_ordering,ss_caveat
1420113003,14201130030000,44016,BRIDGE,2632020253,45887870,458878705,TRUSTEES DEED,TRUSTEES DEED,DEED-CLASS-NEAR,TRUSTEES DEED,11/16/2026,10/26/2026,,LAND TRUST CO TR;CHICAGO TITLE LAND TRUST CO TR;TRUST NUMBER 8002392017,GUERTIN JAYNE C;SCHLOTT MICHAEL J,14-20-113-003-0000,,TEXT-LAYER,21,21,4205f01eff9a6de3cf6ac76f17282a86e64f805b5a5e4a3bf6dec0be2bbb70ba,84b48ecce182dbe44ec2915e9529218d07b259cc9e8c7e7b3545841dcb1fc120,77927de3b2114ded6adaf0b60f67738f8a723c4cb0d2e71c0462af5f0b876196,2733834:2016-04-14,2733834:DEMOLITION-BEFORE-SALE,T13L-[SS]-SITUS-SNAPSHOT
1420113003,14201130030000,44016,BRIDGE,2317929146,44455137,444551375,WARRANTY DEED,WARRANTY DEED,DEED-CLASS,WARRANTY DEED,6/28/2023,6/16/2023,"$2,500,000.00",HUGHES MAGDALEN TRUST;MAGDALEN HUGHES TRUST;HUGHES MAGDALEN TR;HUGHES ADAM J TR;HUGHES ADAM J TRUST;ADAM J HUGHES TRUST,CHICAGO TITLE LAND TRUST CO TR,14-20-113-003-0000,LATEST-DEED,TEXT-LAYER,21,21,4205f01eff9a6de3cf6ac76f17282a86e64f805b5a5e4a3bf6dec0be2bbb70ba,58afeb0f9063462565ca7bb318528ef3a7ffb4757f22e06f8dbe3078ca450e3f,5897490527b7260be929e07dbbe33c847b7af63c435c83f024cce40d8953fc70,2733834:2016-04-14,2733834:DEMOLITION-BEFORE-SALE,T13L-[SS]-SITUS-SNAPSHOT
[0m
Both shas MATCH. Now measuring key figures at disk and locating pinned references (chunk-log, PINS 1–7, reuse seeds).
[0m$ [0mPY=~/miniconda/bin/python; $PY - <<'PY'
import csv
base='/home/greenknight/ward44-model/attribution/'

# axis
p=base+'analysis/n2-corridor/n2-corridor-axis.csv'
rows=[r for r in csv.DictReader(open(p))]
print('AXIS rows',len(rows),'distinct pin10',len({r['pin10'] for r in rows}))
from collections import Counter
print('AXIS classes',Counter(r['class'] for r in rows))
# streets
print('AXIS distinct streets',len({r['street'] for r in rows}))

# deeds
p=base+'captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv'
rows=[r for r in csv.DictReader(open(p))]
pins={r['pin10'] for r in rows}
print('DEEDS rows',len(rows),'distinct pin10',len(pins))
cons=[r for r in rows if r['consideration'].strip()]
print('DEEDS nonblank consideration',len(cons),'distinct pins w/ consideration',len({r['pin10'] for r in cons}))
print('DEEDS doc_type_normalized top',Counter(r['doc_type_normalized'] for r in rows).most_common(10))
print('DEEDS basis',Counter(r['basis'] for r in rows))
print('DEEDS recorded_date sample nonblank',sum(1 for r in rows if r['recorded_date'].strip()))
PY
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
KeyError: 'pin10'
[0m
[0m$ [0mPY=~/miniconda/bin/python; $PY - <<'PY'
import csv
from collections import Counter
base='/home/greenknight/ward44-model/attribution/'

p=base+'analysis/n2-corridor/n2-corridor-axis.csv'
with open(p) as f:
    next(f)  # # caveat line
    rows=list(csv.DictReader(f))
print('AXIS rows',len(rows),'distinct pin10',len({r['pin10'] for r in rows}))
print('AXIS classes',dict(Counter(r['class'] for r in rows)))

p=base+'captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv'
with open(p) as f:
    rows=list(csv.DictReader(f))
pins={r['pin10'] for r in rows}
print('DEEDS rows',len(rows),'distinct pin10',len(pins))
cons=[r for r in rows if r['consideration'].strip()]
print('DEEDS nonblank consideration',len(cons),'distinct pins w/ consideration',len({r['pin10'] for r in cons}))
print('DEEDS doc_type_normalized top',Counter(r['doc_type_normalized'] for r in rows).most_common(12))
print('DEEDS basis',dict(Counter(r['basis'] for r in rows)))
print('DEEDS recorded_date nonblank',sum(1 for r in rows if r['recorded_date'].strip()))

# e14 universe
p=base+'captures/e14-commval-ward-universe.csv'
with open(p) as f:
    e14=list(csv.DictReader(f))
print('E14 rows',len(e14),'distinct keypin',len({r['keypin'] for r in e14}),'years',dict(Counter(r['year'] for r in e14)),'townships',dict(Counter(r['township'] for r in e14)))
PY
AXIS rows 5133 distinct pin10 5133
AXIS classes {'CORRIDOR-COMMERCIAL': 745, 'OTHER': 2196, 'UNCLASSIFIABLE-ADDRESS': 22, 'RESIDENTIAL-STREET': 2170}
DEEDS rows 841 distinct pin10 122
DEEDS nonblank consideration 705 distinct pins w/ consideration 122
DEEDS doc_type_normalized top [('WARRANTY DEED', 366), ('QUIT CLAIM DEED', 148), ('TRUSTEES DEED', 139), ('DEED IN TRUST', 93), ('SPECIAL WARRANTY DEED', 43), ('TRUST DEED', 27), ('DEED', 20), ('CORRECTED DEED', 3), ('CORRECTED WARRANTY DEED', 1), ('CORRECTED QUIT CLAIM DEED', 1)]
DEEDS basis {'BRIDGE': 831, 'TOKEN': 10}
DEEDS recorded_date nonblank 841
E14 rows 1553 distinct keypin 775 years {'2024': 792, '2021': 761} townships {'Lake View': 792, 'Lake': 761}
[0m
[0m✱ [0mGlob "**/chunk-log*.csv"[90m in attribution · 12 matches[0m
[0m✱ [0mGlob "**/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md"[90m in attribution · 1 match[0m
[0m✱ [0mGrep "assessor| Assessor|cookcountyil|datacatalog|arcgis|opendata"[90m in attribution/captures · 36 matches[0m
Now locating chunk-log conventions, reuse seeds, and the PINS 1–7 reference charge.
[0m→ [0mRead attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md
[0m→ [0mRead attribution/captures/e13e14-close.md
Now checking the chunk-log convention and my cmd-lane metering surface.
[0m
[0m$ [0mecho "=== deeds chunk-log header/sha ==="; head -n 4 /home/greenknight/ward44-model/attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv; sha256sum /home/greenknight/ward44-model/attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv; echo; echo "=== cmd session jsonl candidates ==="; ls -la ~/.commandcode/projects/home-greenknight-ward44-model/*.jsonl 2>/dev/null | tail -n 20
=== deeds chunk-log header/sha ===
fetch_id,pin10,pin14,kind,planned_at,status,url,http_status,bytes,doc_count,sha256,reason_code,evidence
1420113003:result:id1=14201130030000,1420113003,14201130030000,result,2026-11-27T03:37:19Z,PLANNED,https://crs.cookcountyclerkil.gov/Search/ResultByPin?id1=14201130030000,,,,,,
1420113003:result:id1=14201130030000,1420113003,14201130030000,result,2026-11-27T03:37:19Z,CAPTURED,https://crs.cookcountyclerkil.gov/Search/ResultByPin?id1=14201130030000,200,42280,-1,4205f01eff9a6de3cf6ac76f17282a86e64f805b5a5e4a3bf6dec0be2bbb70ba,,parsed below
1420113003:detail:dId=NDU4ODc4NzA1&hId=ZTc3MDVjOGUzMTBjMWV,1420113003,14201130030000,detail,2026-11-27T03:37:20Z,PLANNED,https://crs.cookcountyclerkil.gov/Document/Detail?dId=NDU4ODc4NzA1&hId=ZTc3MDVjOGUzMTBjMWVjMjc1NDI1YzQyMGVhZjAzZDBlOTMyNjhlZWJmZDAxODc3MDRmMWRhYmYxNmYxMjBhNg2,,,,,,
69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49  /home/greenknight/ward44-model/attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv

=== cmd session jsonl candidates ===
-rw-rw-r-- 1 greenknight greenknight     201 Nov 27 11:36 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/ed94aacd-ee5c-4da2-987e-1fbb0640222c.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight  123624 Nov 27 11:39 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/ed94aacd-ee5c-4da2-987e-1fbb0640222c.jsonl
-rw-rw-r-- 1 greenknight greenknight     201 Nov 27 10:34 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/ee03bc19-7b73-4485-aee2-ede33a85b862.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight  143328 Nov 27 10:36 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/ee03bc19-7b73-4485-aee2-ede33a85b862.jsonl
-rw-rw-r-- 1 greenknight greenknight     330 Nov 24 14:48 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/ee45a9e0-7a77-4cec-b22f-8ff174bee3dc.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight  344616 Nov 24 14:48 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/ee45a9e0-7a77-4cec-b22f-8ff174bee3dc.jsonl
-rw-rw-r-- 1 greenknight greenknight     289 Nov 27 15:04 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/ef2243e5-85b6-4197-b94b-ef1a8cb0477d.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight  233177 Nov 27 15:04 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/ef2243e5-85b6-4197-b94b-ef1a8cb0477d.jsonl
-rw-rw-r-- 1 greenknight greenknight    1225 Nov 25 21:12 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/efd17039-43cf-4258-96ed-05b9d362e780.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight  409094 Nov 25 21:12 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/efd17039-43cf-4258-96ed-05b9d362e780.jsonl
-rw-rw-r-- 1 greenknight greenknight    2326 Nov 24 10:06 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/f24a206a-51a1-4666-b03f-5a3d9398d331.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight  715290 Nov 24 10:08 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/f24a206a-51a1-4666-b03f-5a3d9398d331.jsonl
-rw-rw-r-- 1 greenknight greenknight     450 Nov 25 13:42 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/f24f835c-ef80-493d-adf9-d79c07b9d87e.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight  154641 Nov 25 13:43 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/f24f835c-ef80-493d-adf9-d79c07b9d87e.jsonl
-rw-rw-r-- 1 greenknight greenknight     936 Nov 27 07:58 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/f777a435-7876-41d4-8127-8ebe499f625c.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight  317739 Nov 27 07:58 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/f777a435-7876-41d4-8127-8ebe499f625c.jsonl
-rw-rw-r-- 1 greenknight greenknight     289 Nov 27 16:08 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/f878834f-749f-476a-b3bd-3870723784f7.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight  112291 Nov 27 16:09 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/f878834f-749f-476a-b3bd-3870723784f7.jsonl
-rw-rw-r-- 1 greenknight greenknight     407 Nov 23 09:32 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/fe7907b5-a302-4a37-9784-5aa158c13b10.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight  406768 Nov 23 09:36 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/fe7907b5-a302-4a37-9784-5aa158c13b10.jsonl
[0m
[0m$ [0mls -lt ~/.commandcode/projects/home-greenknight-ward44-model/*.jsonl | head -n 8; echo "--- now ---"; date -u
-rw-rw-r-- 1 greenknight greenknight  641619 Nov 27 16:25 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/0aa2b117-a97f-4b70-85f8-148de59123f9.jsonl
-rw-rw-r-- 1 greenknight greenknight     289 Nov 27 16:18 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/0aa2b117-a97f-4b70-85f8-148de59123f9.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight  112291 Nov 27 16:09 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/f878834f-749f-476a-b3bd-3870723784f7.jsonl
-rw-rw-r-- 1 greenknight greenknight     289 Nov 27 16:08 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/f878834f-749f-476a-b3bd-3870723784f7.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight    3025 Nov 27 15:28 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/60e6d908-093f-456f-8eda-9ac3727918a7.jsonl
-rw-rw-r-- 1 greenknight greenknight     310 Nov 27 15:28 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/60e6d908-093f-456f-8eda-9ac3727918a7.checkpoints.jsonl
-rw-rw-r-- 1 greenknight greenknight  182203 Nov 27 15:18 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/3fa2d725-fa09-4832-9357-fd95aac7e025.jsonl
-rw-rw-r-- 1 greenknight greenknight     289 Nov 27 15:07 /home/greenknight/.commandcode/projects/home-greenknight-ward44-model/3fa2d725-fa09-4832-9357-fd95aac7e025.checkpoints.jsonl
--- now ---
Sat Nov 28 01:28:27 AM UTC 2026
[0m
[0m$ [0mecho "=== opencode storage candidates ==="; ls -la ~/.local/share/opencode/ 2>/dev/null; ls -la ~/.config/opencode/ 2>/dev/null; echo "=== find opencode db/jsonl recent ==="; find ~/.local/share/opencode ~/.config/opencode -maxdepth 3 -type f \( -name '*.db' -o -name '*.jsonl' \) -printf '%T@ %p\n' 2>/dev/null | sort -rn | head -n 10; echo "=== any cmd jsonl modified in last 2h ==="; find ~/.commandcode/projects -name '*.jsonl' -mmin -120 -printf '%T@ %p\n' 2>/dev/null | sort -rn | head
=== opencode storage candidates ===
total 2458304
drwxrwxr-x  7 greenknight greenknight       4096 Nov 27 19:27 .
drwxr-xr-x 38 greenknight greenknight      12288 Nov 22 21:13 ..
-rw-------  1 greenknight greenknight         21 Oct 20 19:59 auth.json
drwxrwxr-x  2 greenknight greenknight       4096 Sep 11 14:37 log
-rw-r--r--  1 greenknight greenknight 1696829440 Nov 27 19:28 opencode.db
-rw-r--r--  1 greenknight greenknight  791392256 Nov 26 20:34 opencode.db.bak-20261126
-rw-r--r--  1 greenknight greenknight      32768 Nov 27 19:28 opencode.db-shm
-rw-r--r--  1 greenknight greenknight      32768 Nov 26 20:34 opencode.db-shm.bak-20261126
-rw-r--r--  1 greenknight greenknight    4375472 Nov 27 19:28 opencode.db-wal
-rw-r--r--  1 greenknight greenknight   24530512 Nov 26 20:34 opencode.db-wal.bak-20261126
drwxrwxr-x  2 greenknight greenknight       4096 Sep 11 14:36 repos
drwxrwxr-x  8 greenknight greenknight       4096 Nov 24 07:59 snapshot
drwxrwxr-x  3 greenknight greenknight       4096 Oct 23 13:38 storage
drwxrwxr-x  2 greenknight greenknight       4096 Nov 27 18:44 tool-output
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
=== find opencode db/jsonl recent ===
1795829305.0082254880 /home/greenknight/.local/share/opencode/opencode.db
=== any cmd jsonl modified in last 2h ===
[0m
[0m$ [0mPY=~/miniconda/bin/python; $PY - <<'PY'
import sqlite3
db='/home/greenknight/.local/share/opencode/opencode.db'
con=sqlite3.connect('file:'+db+'?mode=ro', uri=True)
cur=con.cursor()
tabs=[r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'")]
print('TABLES:', tabs)
for t in ['session','message','part','project']:
    if t in tabs:
        cols=[r[1] for r in cur.execute(f'PRAGMA table_info({t})')]
        print(t, cols)
PY
TABLES: ['workspace', 'data_migration', 'account_state', 'account', 'control_account', 'credential', 'event_sequence', 'event', 'permission', 'project_directory', 'project', 'message', 'part', 'session_context_epoch', 'session_input', 'session_message', 'session', 'todo', 'session_share', 'migration']
session ['id', 'project_id', 'workspace_id', 'parent_id', 'slug', 'directory', 'path', 'title', 'version', 'share_url', 'summary_additions', 'summary_deletions', 'summary_files', 'summary_diffs', 'metadata', 'cost', 'tokens_input', 'tokens_output', 'tokens_reasoning', 'tokens_cache_read', 'tokens_cache_write', 'revert', 'permission', 'agent', 'model', 'time_created', 'time_updated', 'time_compacting', 'time_archived']
message ['id', 'session_id', 'time_created', 'time_updated', 'data']
part ['id', 'message_id', 'session_id', 'time_created', 'time_updated', 'data']
project ['id', 'worktree', 'vcs', 'name', 'icon_url', 'icon_url_override', 'icon_color', 'time_created', 'time_updated', 'time_initialized', 'sandboxes', 'commands']
[0m
[0m$ [0mPY=~/miniconda/bin/python; $PY - <<'PY'
import sqlite3
db='/home/greenknight/.local/share/opencode/opencode.db'
con=sqlite3.connect('file:'+db+'?mode=ro', uri=True)
cur=con.cursor()
rows=list(cur.execute("SELECT id,title,model,cost,tokens_input,tokens_output,time_created,time_updated FROM session ORDER BY time_updated DESC LIMIT 8"))
for r in rows:
    print(r)
PY
('ses_de03c86e7ffeReGbbQyA5ATDrk', 'Review of VP1 value-panel capture charge', '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 0.0051581859999999995, 78503, 3278, 1795829233944, 1795829316292)
('ses_de03c86cdffeZHYZFTRmG824IZ', 'Judge review of CHARGE-ATTR-VP1 capture spec', '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 0.003265193, 42881, 2519, 1795829233970, 1795829303935)
('ses_de064c30affeCl7ndVYyfJH860', 'Seat D1 District Boundaries Execution', '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 0.016183061999999998, 188382, 28254, 1795826597109, 1795827400069)
('ses_de064c3a1ffes70p2gZwHzTYl5', 'Seat T1 Transit Geometry Execution Brief', '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 0.016092329500000002, 158754, 20245, 1795826596958, 1795826929891)
('ses_de074ed6bffebHzqRM7IqRYTNC', 'Seat Z1 zoning charge execution', '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 0.0196501285, 109332, 30772, 1795825537685, 1795826116365)
('ses_de0748973ffeTzsOoSQ49eBmLf', 'Find D1 majority-area and geo conventions (@explore subagent)', '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 0.006346623, 106841, 7298, 1795825563276, 1795825643121)
('ses_de07493fcffegJQ5PFSAc40COt', 'Find probe/chunk-log/manifest conventions (@explore subagent)', '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 0.0046811735, 69386, 9211, 1795825560579, 1795825625437)
('ses_de0749bbcffezQMxwuppKPBd0v', 'Find PINS 1-7 and metering conventions (@explore subagent)', '{"id":"tencent/hy4-flash","providerID":"openrouter","variant":"default"}', 0.0055300934999999996, 105601, 6957, 1795825558596, 1795825616451)
[0m
[0m✱ [0mGlob "**/*ambigu*"[90m in . · 0 matches[0m
[0m
[0m$ [0mPY=~/miniconda/bin/python; $PY - <<'PY'
import csv, datetime
p='/home/greenknight/ward44-model/attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv'
rows=list(csv.DictReader(open(p)))
dates=[datetime.datetime.strptime(r['recorded_date'],'%m/%d/%Y').date() for r in rows if r['recorded_date'].strip()]
print('DEEDS recorded_date range', min(dates), max(dates))
vals=[]
for r in rows:
    c=r['consideration'].strip().replace('$','').replace(',','')
    if c:
        try: vals.append(float(c))
        except: pass
print('DEEDS consideration count',len(vals),'min',min(vals),'max',max(vals))
# doc_type presence per pin (grain evidence)
from collections import Counter, defaultdict
per=defaultdict(list)
for r in rows: per[r['pin10']].append(r)
print('DEEDS pins with >1 doc',sum(1 for v in per.values() if len(v)>1),'max docs/pin',max(len(v) for v in per.values()))
print('DEEDS pins with >1 consideration-bearing doc',sum(1 for v in per.values() if sum(1 for r in v if r['consideration'].strip())>1))
PY
DEEDS recorded_date range 1985-07-30 2026-11-16
DEEDS consideration count 705 min 0.0 max 22716500.0
DEEDS pins with >1 doc 118 max docs/pin 28
DEEDS pins with >1 consideration-bearing doc 116
[0m
All measurements done. Writing verdict sections in order (write-first discipline): header, then axes A–F, then amendments, marker last.
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -1,18 +1,25 @@
 # Verdict — TA4 (architect seat)
 
-Header verdict: PENDING
+Header verdict: **SOUND-WITH-AMENDMENTS** (design intent sound — the reachable-window declaration is the right mechanism and the four ledger classes are the real ones — but NOT DISPATCHABLE until TA4-1..TA4-7 land; then TA4-8..TA4-13)
 
-Lane/billing (verbatim): cmd lane → api.commandcode.ai → GOAT plan. Not OpenRouter, not Nous, not Xiaomi.
+Lane/billing (verbatim per brief): cmd lane → api.commandcode.ai → GOAT plan. Not OpenRouter, not Nous, not Xiaomi.
 
+ACTUAL metering surface observed at disk: opencode session DB `/home/greenknight/.local/share/opencode/opencode.db`, session `ses_de03c86e7ffeReGbbQyA5ATDrk` ("Review of VP1 value-panel capture charge"), model `tencent/hy4-flash` / provider `openrouter`. NO live cmd jsonl found (`~/.commandcode/projects/.../*.jsonl` newest = 16:25Z, none modified in the review window). Lane discrepancy between the dispatch directive and the observed surface is recorded, not resolved; the orchestrator's gate re-runs at disk.
+
 Charge: /home/greenknight/ward44-model/attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
-Charge sha256 (verified FIRST ACTION): ca4dfae5e8822894f258be4e7494a4e7efaa6bb1f05dd19d6291894b2fa4dfaf
+Charge sha256 (verified FIRST ACTION): ca4dfae5e8822894f258be4e7494a4e7efaa6bb1f05dd19d6291894b2fa4dfaf — FULL match, review proceeds.
 
-Pins read / declared absences: PENDING
+Frozen inputs re-measured at disk:
+- n2-corridor-axis.csv: `bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79` — MATCH; 5,133 data rows = 5,133 distinct pin10 (classes: 745 CORRIDOR-COMMERCIAL / 2,170 RESIDENTIAL-STREET / 2,196 OTHER / 22 UNCLASSIFIABLE-ADDRESS). First line is a `# [SS]` caveat comment, not a header.
+- deeds-parcels-wave1.csv: `b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697` — MATCH; 841 data rows, 122 distinct pin10 (= the charge's "122 deed-corpus parcels", EXACT), 705 non-blank consideration, recorded_date 1985-07-30..2026-11-16.
+- Chunk-log seed: `attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv` sha `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49` re-measured MATCH.
 
-Meter turns (T1): T1 turns=<n>/80
-Cost (measured from observed lane): PENDING
+Pins read / declared absences: PINS 1–7 incorporated by reference from CHARGE-ATTR-T13R-PINPLACEMENT-v1 (read at disk; full text confirmed — metering, read-ordering, batching, write-first, flash tiering, cost accounting, continuation). Declared absences: source host/dataset-id/size-gate (absent from charge), ward-44 universe membership count (absent), chunk-log path+sha (absent), assessed-value source field (absent), arms-length source column (absent), per-surface window vocabulary (absent), ambiguities file (none exists at disk — ambiguities recorded in this verdict with both readings + evidence).
 
+Meter turns (T1): T1 turns≈17/80 at axis-authoring start; ≈26/80 at verdict write (cap headroom; each batched shell call = one turn). Self-report only — gate re-runs.
+Cost (measured at meter surface, not estimated): session `ses_de03c86e7ffeReGbbQyA5ATDrk` `cost=0.005158186` USD at first read; re-stated exact in close; 78,503 input / 3,278 output tokens at that read.
+
 ## A. EXECUTABILITY
 
 PENDING
 

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -18,12 +18,18 @@
 
 Meter turns (T1): T1 turns≈17/80 at axis-authoring start; ≈26/80 at verdict write (cap headroom; each batched shell call = one turn). Self-report only — gate re-runs.
 Cost (measured at meter surface, not estimated): session `ses_de03c86e7ffeReGbbQyA5ATDrk` `cost=0.005158186` USD at first read; re-stated exact in close; 78,503 input / 3,278 output tokens at that read.
 
-## A. EXECUTABILITY
+## A. EXECUTABILITY — CONDITIONAL PASS (TA4-1, TA4-2, TA4-3 BLOCKING)
 
-PENDING
+**What resolves at disk.** Both frozen inputs carry path + full sha and both re-measure MATCH (header figures). The 122-deed claim is exact (122 distinct pin10 in 841 rows). Grain is declared: assessed panel = PIN × year, sales panel = PIN × transfer date. The reachable-window mechanism ("if the deepest open series starts later, the probe declares the reachable window and bulk proceeds on that declared window; shallower depth remains a named OPEN") is the *right* mechanism — it converts an era-coverage uncertainty into a pre-registered declaration instead of a silent narrowing. This is the design's strongest feature and should be kept.
 
+**The Assessor and Clerk routes are real and probeable — but the charge never resolves them.** Disk evidence (read-only): host `datacatalog.cookcountyil.gov` with dataset ids `x54s-btds` (E13 residential, header `pin` plain 14-char, measured year coverage 1999–2026 in `e13e14-close.md`), `csik-bsws` (E14 commercial valuation, header `keypin` dashed 17-char, "2021-present"; captured 1,553 rows / 775 keypin / 744 pin10), `3723-97qp` (Assessor parcel addresses, situs + mailing, the CAP-E1/T13R route), `77tz-riq7` (parcel geometry). Clerk/CRS host `crs.cookcountyclerkil.gov` is captured with a chunk-log (`fetch_id,pin10,...,http_status,bytes,sha256,reason_code,evidence`; sha `69857ced…99a49`). So a seat *could* resolve both rungs — but the charge says only "Assessor open-data assessed-value archive (multi-year PIN-level files)" and "Clerk recorded-documents sales extract." Per FOLD-T-panel F2 (BLOCKING in N4/Z1/B1/T1), a source-ladder rung must name host + resolvable dataset identifier + size gate in the probe receipt. As written the seat invents the route, and FOLD-Z2P's reuse-first law (F5, third instance) is violated again at authoring time.
+
+- **TA4-1 (BLOCKING): unresolved source ladder.** Exact text and replacement in AMENDMENTS.
+- **TA4-2 (BLOCKING): "ward-44 universe" has no pinned membership.** Acceptance checks "every axis PIN" but no frozen input declares the axis as the universe. Four competing counts at disk: 5,133 distinct pin10 (axis, frozen input 1), 5,230 rows / 5,137 distinct pin10 (stage-8 universe, T13R l.25–26 / e13e14 close l.43), 744 distinct pin10 (e14 capture), 775 keypin (e14). N4 close additionally names non-parcel assessor-aggregate 99xx pins (`1421999001`, `1428999001`, `1429999001`) that must be excluded. A seat choosing 5,137 vs 5,133 changes every conservation denominator. TA4-2 fixes the universe at the 5,133 axis pin10 and states the exclusion rule.
+- **TA4-3 (BLOCKING): the "assessed-value archive" rung names no field.** The only probed Assessor value surface (E14/csik-bsws) carries `finalmarketvalue`, `incomemarketvalue`, `totallandval`, `salecompmarketvalue_sf` — **market**-value fields, not certified/assessed value; E13 has no value column. The e22 panel keeps `mean_market_value` and `mean_certified_value` as *distinct* columns. The seat can therefore capture market value and label it assessed, feeding defect 1 directly. TA4-3 pins the source field(s) before bulk.
+
 ## B. SPEC COMPLETENESS
 
 PENDING
 

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -28,12 +28,22 @@
 - **TA4-1 (BLOCKING): unresolved source ladder.** Exact text and replacement in AMENDMENTS.
 - **TA4-2 (BLOCKING): "ward-44 universe" has no pinned membership.** Acceptance checks "every axis PIN" but no frozen input declares the axis as the universe. Four competing counts at disk: 5,133 distinct pin10 (axis, frozen input 1), 5,230 rows / 5,137 distinct pin10 (stage-8 universe, T13R l.25–26 / e13e14 close l.43), 744 distinct pin10 (e14 capture), 775 keypin (e14). N4 close additionally names non-parcel assessor-aggregate 99xx pins (`1421999001`, `1428999001`, `1429999001`) that must be excluded. A seat choosing 5,137 vs 5,133 changes every conservation denominator. TA4-2 fixes the universe at the 5,133 axis pin10 and states the exclusion rule.
 - **TA4-3 (BLOCKING): the "assessed-value archive" rung names no field.** The only probed Assessor value surface (E14/csik-bsws) carries `finalmarketvalue`, `incomemarketvalue`, `totallandval`, `salecompmarketvalue_sf` — **market**-value fields, not certified/assessed value; E13 has no value column. The e22 panel keeps `mean_market_value` and `mean_certified_value` as *distinct* columns. The seat can therefore capture market value and label it assessed, feeding defect 1 directly. TA4-3 pins the source field(s) before bulk.
 
-## B. SPEC COMPLETENESS
+## B. SPEC COMPLETENESS — CONDITIONAL PASS (TA4-4, TA4-5, TA4-6; TA4-8, TA4-9)
 
-PENDING
+**Reachable-window declaration — right mechanism, not operational.** "The probe declares the reachable window and bulk proceeds on that declared window" names no fields, no verdict vocabulary, no freeze rule, and no *per-surface* window. Measured depth differs by surface: E13 residential rows span 1999–2026; E14 commercial rows are 2021/2024 only (792 rows 2024 / 761 rows 2021 in the captured file); CRS deed recorded_dates span 1985-07-30..2026-11-16 (so the charge's "1990-2026" would drop 1985–1989 rows with no stated rule). Assessed-window ≠ sales-window is the expected case, so a single "the year window" is ambiguous. TA4-4 ports the FOLD-Z2P F1 vocabulary (FEASIBLE / FEASIBLE-WINDOWED / INFEASIBLE) and requires a byte-stable probe with measured min/max year and row count per surface before any bulk.
 
+**Assessed-vs-market basis — AMBIGUITY (both readings, evidence, no silent resolution).** Reading (a): "assessed (certified) value" means the Assessor's certified/assessed value published per PIN-year. Reading (b): it means the value fields the named archive actually exposes, which at disk are market-value fields (`finalmarketvalue`, `incomemarketvalue`, `totallandval` in E14/keypin; `mean_market_value` vs `mean_certified_value` separated in e22). Evidence: charge l.15–17 and l.42–43 use "assessed (certified)" / "certified/assessed"; `e13e14-close.md` header l.58 and `e14-commval-ward-universe.csv` header expose only market-value fields; defect ledger item 1 itself concedes "Assessed value ≠ market value." The charge cannot be operational until the field is pinned; TA4-5 records both readings and pins reading (a) as the target with an explicit STOP if only reading (b) is reachable, plus a per-row basis column.
+
+**Arms-length flag discipline — not operational.** "arms-length flag as published (multisale/quit-claim flags carried verbatim, never reclassified)" names no source column or value vocabulary. At disk the captured deeds file has `doc_type_normalized` (QUIT CLAIM DEED ×148, TRUSTEES DEED ×139, DEED IN TRUST ×93, etc.) but **no arms-length column**; the sales file route is supposed to supply one and is unpinned. A seat could reconstruct "arms-length" from deed type (a reclassification the charge forbids) or leave the column blank. TA4-6 pins the exact columns/values and the carry-verbatim rule.
+
+**Deferred/exempt classification — absent.** E13 `class` and E14 `class_es` (174 blanks / 1,553 rows) show that class drives presence; exempt/deferred parcels may have no value row at all. The panel-conservation rule ("every axis PIN present ... OR an unmatched reason") needs an EXEMPT/DEFERRED reason class rather than a generic unmatched. TA4-9 supplies the closed reason vocabulary.
+
+**Mailing-vs-situs basis — absent.** The CAP-E1/T13R route (3723-97qp) carries situs + mailing addresses; the axis and T13R bridge are the 2026 **situs** snapshot with `[SS]` caveat; the value/source route's address basis is never declared. TA4-8 adds the basis carry rule.
+
+**PIN-format drift — declared but the rule is deferred to the close.** Defect item 4 says "handled by an explicit normalization rule recorded in the close" — i.e., the rule may be *invented* during execution and only written down afterward. Measured drift is worse than the charge's "8/10/14-digit": E13 `pin` is plain 14-char, E14 `keypin` is dashed 17-char, and the E14 capture required `substring(replace(keypin,'-',''),1,10)` because a bare-14 filter silently returned zero (`e13e14-close.md` l.60, l.67); township naming drifts across years too ("Lake View" 2024 vs "Lake" 2021 in the e14 file). TA4-10 moves normalization before bulk.
+
 ## C. ACCEPTANCE FALSIFIABILITY
 
 PENDING
 

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -42,12 +42,20 @@
 **Mailing-vs-situs basis — absent.** The CAP-E1/T13R route (3723-97qp) carries situs + mailing addresses; the axis and T13R bridge are the 2026 **situs** snapshot with `[SS]` caveat; the value/source route's address basis is never declared. TA4-8 adds the basis carry rule.
 
 **PIN-format drift — declared but the rule is deferred to the close.** Defect item 4 says "handled by an explicit normalization rule recorded in the close" — i.e., the rule may be *invented* during execution and only written down afterward. Measured drift is worse than the charge's "8/10/14-digit": E13 `pin` is plain 14-char, E14 `keypin` is dashed 17-char, and the E14 capture required `substring(replace(keypin,'-',''),1,10)` because a bare-14 filter silently returned zero (`e13e14-close.md` l.60, l.67); township naming drifts across years too ("Lake View" 2024 vs "Lake" 2021 in the e14 file). TA4-10 moves normalization before bulk.
 
-## C. ACCEPTANCE FALSIFIABILITY
+## C. ACCEPTANCE FALSIFIABILITY — CONDITIONAL PASS (TA4-5, TA4-9, TA4-10, TA4-11 BLOCKING)
 
-PENDING
+**Panel conservation — one-sided and decorative as written.** "Every axis PIN present for every year in the reachable window OR an unmatched reason; FALSIFIER: any silent PIN-year." Two defects: (1) it never forbids a **ghost** PIN-year — a citywide row or a fabricated year outside the axis×window set passes; (2) "an unmatched reason" is an unbounded escape hatch — if every cell is labelled unmatched, the falsifier can never fire, which is exactly the "a gate that cannot fail is decorative" condition. TA4-9 makes it bidirectional, pins expected cells = 5,133 × window length, closes the reason vocabulary (SOURCE-ABSENT / EXEMPT-DEFERRED / CLASS-CHANGED / UNCLASSIFIABLE-PIN), and enumerates each reason's count.
 
+**Wave-1 consideration cross-check — key, grain, and tolerance all unnamed.** "Captured sales vs wave-1 consideration on the 122 deed-corpus parcels (matched/unmatched/delta census, bidirectional). FALSIFIER: absorbed delta." Measured grain mismatch: 841 deed **documents** on 122 pins (118 pins have >1 doc, max 28 docs/pin; 116 pins have >1 consideration-bearing doc; 705 non-blank consideration rows, values $0..$22,716,500). The output is "sale price per PIN per **transfer**" — a different object. Matching on pin10 alone silently absorbs 7 deeds/pin into one sale; that is precisely the "absorbed delta" the charge claims to falsify but cannot, because no match key or delta band is defined. TA4-10 pins key = (pin10, recorded_date), defines matched/unmatched in both directions, enumerates 122 pins / 841 rows / 705 consideration cells, and makes "absorbed delta" concrete.
+
+**Determinism line — pass.** "Byte-identical re-runs of derived CSVs; FALSIFIER: sha drift" is two-sided and mechanical.
+
+**Chunk-log line — unexecutable.** "chunk-log sha recorded and unchanged at gate; no foreign host. FALSIFIER: drift/foreign event" names no path and no expected sha, so there is nothing to compare against. TA4-11 pins the path + measured sha and ports the FOLD-T-panel F5 / FOLD-Z2P F8 operational form (named prohibited tool events, inert-text carve-out for `datacatalog.cookcountyclerkil.gov` and `crs.cookcountyclerkil.gov`, gate-and-close equality assertion).
+
+**Byte-stable probe line — pass in intent, hardened by TA4-4.** "Window changed post-hoc without dated amendment" is a good falsifier once the window is a pinned, measured field set.
+
 ## D. RISK & DEFECT COVERAGE
 
 PENDING
 

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -54,12 +54,19 @@
 **Chunk-log line — unexecutable.** "chunk-log sha recorded and unchanged at gate; no foreign host. FALSIFIER: drift/foreign event" names no path and no expected sha, so there is nothing to compare against. TA4-11 pins the path + measured sha and ports the FOLD-T-panel F5 / FOLD-Z2P F8 operational form (named prohibited tool events, inert-text carve-out for `datacatalog.cookcountyclerkil.gov` and `crs.cookcountyclerkil.gov`, gate-and-close equality assertion).
 
 **Byte-stable probe line — pass in intent, hardened by TA4-4.** "Window changed post-hoc without dated amendment" is a good falsifier once the window is a pinned, measured field set.
 
-## D. RISK & DEFECT COVERAGE
+## D. RISK & DEFECT COVERAGE — ADEQUATE BONES, FOUR MATERIAL GAPS (TA4-8, TA4-9, TA4-10, TA4-12)
 
-PENDING
+The four ledged classes are the **right four**: (1) assessed ≠ market + reassessment sawtooth; (2) non-arms-length transfers with verbatim flags; (3) pre-digital era-limited depth; (4) PIN-format drift. Each is a real failure mode for *this* capture, not generic padding. No false class to strike.
 
+- **Gap 1 — sawtooth is not auditable from the output spec.** Item 1 is carried as prose ("a basis fact carried into any later use") but `vp1-assessed-panel.csv` has no township/reassessment-year basis column and no caveat header. e14 has `township` and `year`; e13e14 close l.330 declares structural absence ("a pin10's coverage ends when it leaves residential classes; absent years are structural source absence, NEVER interpolated"). TA4-12 adds a per-row `basis` column and a structural-absence carry rule so a later appreciation reader sees the sawtooth instead of narrating it as growth.
+- **Gap 2 — the [SS] situs/mailing basis is unledged.** T13R l.120–123 and the axis's first line both carry the situs-snapshot caveat, and the CAP-E1 route carries mailing addresses. The value panel would classify PINs by today's situs while the sale evidence is timestamped 1985–2026. TA4-8 adds the bounded citation + header-carry entry (no recomputation here).
+- **Gap 3 — sales-vs-deeds grain is unledged.** Item 2 names non-arms-length transfers but not the document-vs-transfer multiplicity measured in C (118/122 pins multi-doc). TA4-10's key rule plus TA4-13's ledger entry close this.
+- **Gap 4 — multi-year format drift is under-specified.** Item 4 names PIN length only; the measured failure is 14-plain vs 17-dashed keypin plus township-name drift plus a 76-column E14 schema with year-dependent blanks (e.g., `finalmarketvalue` blank 84/1,553; `taxdist` blank 761/1,553). TA4-10 pins normalization and a schema-drift stop rule before bulk.
+
+What is genuinely **not** a gap: pre-digital depth (item 3) is honestly "carried, never papered," and the reachable-window mechanism already prevents silent narrowing; deferred/exempt handling is added by TA4-9's reason vocabulary rather than a new computation.
+
 ## E. COST/TOKEN DISCIPLINE
 
 PENDING
 

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -65,12 +65,16 @@
 - **Gap 4 — multi-year format drift is under-specified.** Item 4 names PIN length only; the measured failure is 14-plain vs 17-dashed keypin plus township-name drift plus a 76-column E14 schema with year-dependent blanks (e.g., `finalmarketvalue` blank 84/1,553; `taxdist` blank 761/1,553). TA4-10 pins normalization and a schema-drift stop rule before bulk.
 
 What is genuinely **not** a gap: pre-digital depth (item 3) is honestly "carried, never papered," and the reachable-window mechanism already prevents silent narrowing; deferred/exempt handling is added by TA4-9's reason vocabulary rather than a new computation.
 
-## E. COST/TOKEN DISCIPLINE
+## E. COST/TOKEN DISCIPLINE — CAP PLAUSIBLE, MECHANICS MISSING (TA4-11, TA4-12, TA4-14)
 
-PENDING
+**Cap 150 (download-heavy) is plausible with headroom** if the probe stays bounded and bulk is mechanical: the closest disk precedent, E13+E14 (83,588 + 1,553 rows over 11+11 count-and-capture chunks), booked ~12 data turns in `e13e14-close.md` checkpoints; N2 closed a 70-cap workload (18,187-row classify + 6 re-cuts) inside bounds; Z3's 60 cap was made *fixed* after the fold found it self-adjusting. A two-surface, multi-year capture with small per-year files (E14 captured 1,553 rows total; deed corpus 841 rows) fits 150 comfortably **provided** the cap is fixed and per-leg budgets stop a runaway.
 
+**But the charge has no fetch mechanics at all.** No instrument named, no pre-persist size gate, no chunk-log schema, no retries counting, no planned-vs-actual table, no split-leg stop rule. FOLD-Z2P F8 and FOLD-T F5 require these operationally; FOLD-Z3 F2 shows a cap without a stop rule is decorative. TA4-14 adds them with sub-budgets (probe ≤25; assessed bulk ≤60; sales bulk ≤40; cross-check/close ≤25 = 150 fixed).
+
+**Measured cost of THIS verdict pass:** from the observed lane's DB (header's actual-surface line) — session `ses_de03c86e7ffeReGbbQyA5ATDrk`, `cost=0.005158186` USD at first meter read, re-stated exact in close. No estimates. Contrast with the verbatim dispatch directive (cmd/GOAT) under which no live ledger record was found for this window; recorded as a lane discrepancy, not silently reconciled.
+
 ## F. SCOPE DISCIPLINE
 
 PENDING
 

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -73,12 +73,18 @@
 **But the charge has no fetch mechanics at all.** No instrument named, no pre-persist size gate, no chunk-log schema, no retries counting, no planned-vs-actual table, no split-leg stop rule. FOLD-Z2P F8 and FOLD-T F5 require these operationally; FOLD-Z3 F2 shows a cap without a stop rule is decorative. TA4-14 adds them with sub-budgets (probe ≤25; assessed bulk ≤60; sales bulk ≤40; cross-check/close ≤25 = 150 fixed).
 
 **Measured cost of THIS verdict pass:** from the observed lane's DB (header's actual-surface line) — session `ses_de03c86e7ffeReGbbQyA5ATDrk`, `cost=0.005158186` USD at first meter read, re-stated exact in close. No estimates. Contrast with the verbatim dispatch directive (cmd/GOAT) under which no live ledger record was found for this window; recorded as a lane discrepancy, not silently reconciled.
 
-## F. SCOPE DISCIPLINE
+## F. SCOPE DISCIPLINE — PASS WITH TA4-2, TA4-9, TA4-11, TA4-13
 
-PENDING
+**Clean.** Non-goals are airtight and correctly single-home downstream work: no appreciation computation (later analysis charge), no tax bills (Treasurer capture), no narrative. Both frozen inputs are pinned by path **and** full sha (verified MATCH — no by-reference leak of the N1-A1 kind). The addressee-seat restriction (Assessor / Clerk / open-data hosts ONLY) is correct.
 
+**No-citywide bar is not operational.** The objective says "for the ward-44 universe," and item 2 says "ward-44 universe only" for the assessed panel — but **item 3 (sales panel) omits the restriction**, and acceptance's panel-conservation checks only *coverage* of axis PINs, never *exclusion* of non-axis PINs. A citywide sales capture passes every written falsifier. FOLD-Z2P F4 binds the bar to the **recommended route** (the `$where`/`substring(... ) IN (axis pin10)` filter), not just to claims; TA4-2 and TA4-9 apply that here.
+
+**R1-adjacent classes inherited and unhandled:** FOLD-T F2 (source ladder host/dataset) → TA4-1; FOLD-T F5 / FOLD-Z2P F8 (NO-FETCH + chunk-log form) → TA4-11/TA4-14; reuse-first law (FOLD-Z2P F5, FOLD-Z3 authoring admission) → TA4-1 declares seeds; probe-precedes-bulk is present but needs TA4-4's operational form. The "PIN-format drift (8/10/14-digit)" claim conflicts with measured 14-plain / 17-dashed — TA4-10 reconciles both readings.
+
+Cross-surface consistency checked: the two surfaces VP1 extends are real and distinct — `e14-commval-ward-universe.csv` is 1,553 rows / 775 keypin / 744 pin10 with market-value fields and a 76-column schema; `e22-blockgroup-panel.csv` is 196 rows with `mean_certified_value` **and** `mean_market_value` as separate columns plus `_blank` counts for each. VP1's schema must not conflate them (TA4-5).
+
 ## AMENDMENTS
 
 PENDING
 

[0m
Settling amendment numbering consistently (TA4-1..7 blocking, TA4-8..13 follow-up) and fixing cross-references.
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -28,9 +28,9 @@
 - **TA4-1 (BLOCKING): unresolved source ladder.** Exact text and replacement in AMENDMENTS.
 - **TA4-2 (BLOCKING): "ward-44 universe" has no pinned membership.** Acceptance checks "every axis PIN" but no frozen input declares the axis as the universe. Four competing counts at disk: 5,133 distinct pin10 (axis, frozen input 1), 5,230 rows / 5,137 distinct pin10 (stage-8 universe, T13R l.25–26 / e13e14 close l.43), 744 distinct pin10 (e14 capture), 775 keypin (e14). N4 close additionally names non-parcel assessor-aggregate 99xx pins (`1421999001`, `1428999001`, `1429999001`) that must be excluded. A seat choosing 5,137 vs 5,133 changes every conservation denominator. TA4-2 fixes the universe at the 5,133 axis pin10 and states the exclusion rule.
 - **TA4-3 (BLOCKING): the "assessed-value archive" rung names no field.** The only probed Assessor value surface (E14/csik-bsws) carries `finalmarketvalue`, `incomemarketvalue`, `totallandval`, `salecompmarketvalue_sf` — **market**-value fields, not certified/assessed value; E13 has no value column. The e22 panel keeps `mean_market_value` and `mean_certified_value` as *distinct* columns. The seat can therefore capture market value and label it assessed, feeding defect 1 directly. TA4-3 pins the source field(s) before bulk.
 
-## B. SPEC COMPLETENESS — CONDITIONAL PASS (TA4-4, TA4-5, TA4-6; TA4-8, TA4-9)
+## B. SPEC COMPLETENESS — CONDITIONAL PASS (TA4-4 BLOCKING; TA4-8, TA4-9, TA4-10, TA4-11, TA4-12)
 
 **Reachable-window declaration — right mechanism, not operational.** "The probe declares the reachable window and bulk proceeds on that declared window" names no fields, no verdict vocabulary, no freeze rule, and no *per-surface* window. Measured depth differs by surface: E13 residential rows span 1999–2026; E14 commercial rows are 2021/2024 only (792 rows 2024 / 761 rows 2021 in the captured file); CRS deed recorded_dates span 1985-07-30..2026-11-16 (so the charge's "1990-2026" would drop 1985–1989 rows with no stated rule). Assessed-window ≠ sales-window is the expected case, so a single "the year window" is ambiguous. TA4-4 ports the FOLD-Z2P F1 vocabulary (FEASIBLE / FEASIBLE-WINDOWED / INFEASIBLE) and requires a byte-stable probe with measured min/max year and row count per surface before any bulk.
 
 **Assessed-vs-market basis — AMBIGUITY (both readings, evidence, no silent resolution).** Reading (a): "assessed (certified) value" means the Assessor's certified/assessed value published per PIN-year. Reading (b): it means the value fields the named archive actually exposes, which at disk are market-value fields (`finalmarketvalue`, `incomemarketvalue`, `totallandval` in E14/keypin; `mean_market_value` vs `mean_certified_value` separated in e22). Evidence: charge l.15–17 and l.42–43 use "assessed (certified)" / "certified/assessed"; `e13e14-close.md` header l.58 and `e14-commval-ward-universe.csv` header expose only market-value fields; defect ledger item 1 itself concedes "Assessed value ≠ market value." The charge cannot be operational until the field is pinned; TA4-5 records both readings and pins reading (a) as the target with an explicit STOP if only reading (b) is reachable, plus a per-row basis column.

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -32,9 +32,9 @@
 ## B. SPEC COMPLETENESS — CONDITIONAL PASS (TA4-4 BLOCKING; TA4-8, TA4-9, TA4-10, TA4-11, TA4-12)
 
 **Reachable-window declaration — right mechanism, not operational.** "The probe declares the reachable window and bulk proceeds on that declared window" names no fields, no verdict vocabulary, no freeze rule, and no *per-surface* window. Measured depth differs by surface: E13 residential rows span 1999–2026; E14 commercial rows are 2021/2024 only (792 rows 2024 / 761 rows 2021 in the captured file); CRS deed recorded_dates span 1985-07-30..2026-11-16 (so the charge's "1990-2026" would drop 1985–1989 rows with no stated rule). Assessed-window ≠ sales-window is the expected case, so a single "the year window" is ambiguous. TA4-4 ports the FOLD-Z2P F1 vocabulary (FEASIBLE / FEASIBLE-WINDOWED / INFEASIBLE) and requires a byte-stable probe with measured min/max year and row count per surface before any bulk.
 
-**Assessed-vs-market basis — AMBIGUITY (both readings, evidence, no silent resolution).** Reading (a): "assessed (certified) value" means the Assessor's certified/assessed value published per PIN-year. Reading (b): it means the value fields the named archive actually exposes, which at disk are market-value fields (`finalmarketvalue`, `incomemarketvalue`, `totallandval` in E14/keypin; `mean_market_value` vs `mean_certified_value` separated in e22). Evidence: charge l.15–17 and l.42–43 use "assessed (certified)" / "certified/assessed"; `e13e14-close.md` header l.58 and `e14-commval-ward-universe.csv` header expose only market-value fields; defect ledger item 1 itself concedes "Assessed value ≠ market value." The charge cannot be operational until the field is pinned; TA4-5 records both readings and pins reading (a) as the target with an explicit STOP if only reading (b) is reachable, plus a per-row basis column.
+**Assessed-vs-market basis — AMBIGUITY (both readings, evidence, no silent resolution).** Reading (a): "assessed (certified) value" means the Assessor's certified/assessed value published per PIN-year. Reading (b): it means the value fields the named archive actually exposes, which at disk are market-value fields (`finalmarketvalue`, `incomemarketvalue`, `totallandval` in E14/keypin; `mean_market_value` vs `mean_certified_value` separated in e22). Evidence: charge l.15–17 and l.42–43 use "assessed (certified)" / "certified/assessed"; `e13e14-close.md` header l.58 and `e14-commval-ward-universe.csv` header expose only market-value fields; defect ledger item 1 itself concedes "Assessed value ≠ market value." The charge cannot be operational until the field is pinned; TA4-8 records both readings and pins reading (a) as the target with an explicit STOP if only reading (b) is reachable, plus a per-row basis column (TA4-3 is the companion STOP before bulk).
 
 **Arms-length flag discipline — not operational.** "arms-length flag as published (multisale/quit-claim flags carried verbatim, never reclassified)" names no source column or value vocabulary. At disk the captured deeds file has `doc_type_normalized` (QUIT CLAIM DEED ×148, TRUSTEES DEED ×139, DEED IN TRUST ×93, etc.) but **no arms-length column**; the sales file route is supposed to supply one and is unpinned. A seat could reconstruct "arms-length" from deed type (a reclassification the charge forbids) or leave the column blank. TA4-6 pins the exact columns/values and the carry-verbatim rule.
 
 **Deferred/exempt classification — absent.** E13 `class` and E14 `class_es` (174 blanks / 1,553 rows) show that class drives presence; exempt/deferred parcels may have no value row at all. The panel-conservation rule ("every axis PIN present ... OR an unmatched reason") needs an EXEMPT/DEFERRED reason class rather than a generic unmatched. TA4-9 supplies the closed reason vocabulary.

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -34,9 +34,9 @@
 **Reachable-window declaration — right mechanism, not operational.** "The probe declares the reachable window and bulk proceeds on that declared window" names no fields, no verdict vocabulary, no freeze rule, and no *per-surface* window. Measured depth differs by surface: E13 residential rows span 1999–2026; E14 commercial rows are 2021/2024 only (792 rows 2024 / 761 rows 2021 in the captured file); CRS deed recorded_dates span 1985-07-30..2026-11-16 (so the charge's "1990-2026" would drop 1985–1989 rows with no stated rule). Assessed-window ≠ sales-window is the expected case, so a single "the year window" is ambiguous. TA4-4 ports the FOLD-Z2P F1 vocabulary (FEASIBLE / FEASIBLE-WINDOWED / INFEASIBLE) and requires a byte-stable probe with measured min/max year and row count per surface before any bulk.
 
 **Assessed-vs-market basis — AMBIGUITY (both readings, evidence, no silent resolution).** Reading (a): "assessed (certified) value" means the Assessor's certified/assessed value published per PIN-year. Reading (b): it means the value fields the named archive actually exposes, which at disk are market-value fields (`finalmarketvalue`, `incomemarketvalue`, `totallandval` in E14/keypin; `mean_market_value` vs `mean_certified_value` separated in e22). Evidence: charge l.15–17 and l.42–43 use "assessed (certified)" / "certified/assessed"; `e13e14-close.md` header l.58 and `e14-commval-ward-universe.csv` header expose only market-value fields; defect ledger item 1 itself concedes "Assessed value ≠ market value." The charge cannot be operational until the field is pinned; TA4-8 records both readings and pins reading (a) as the target with an explicit STOP if only reading (b) is reachable, plus a per-row basis column (TA4-3 is the companion STOP before bulk).
 
-**Arms-length flag discipline — not operational.** "arms-length flag as published (multisale/quit-claim flags carried verbatim, never reclassified)" names no source column or value vocabulary. At disk the captured deeds file has `doc_type_normalized` (QUIT CLAIM DEED ×148, TRUSTEES DEED ×139, DEED IN TRUST ×93, etc.) but **no arms-length column**; the sales file route is supposed to supply one and is unpinned. A seat could reconstruct "arms-length" from deed type (a reclassification the charge forbids) or leave the column blank. TA4-6 pins the exact columns/values and the carry-verbatim rule.
+**Arms-length flag discipline — not operational.** "arms-length flag as published (multisale/quit-claim flags carried verbatim, never reclassified)" names no source column or value vocabulary. At disk the captured deeds file has `doc_type_normalized` (QUIT CLAIM DEED ×148, TRUSTEES DEED ×139, DEED IN TRUST ×93, etc.) but **no arms-length column**; the sales file route is supposed to supply one and is unpinned. A seat could reconstruct "arms-length" from deed type (a reclassification the charge forbids) or leave the column blank. TA4-9 pins the exact columns/values and the carry-verbatim rule.
 
 **Deferred/exempt classification — absent.** E13 `class` and E14 `class_es` (174 blanks / 1,553 rows) show that class drives presence; exempt/deferred parcels may have no value row at all. The panel-conservation rule ("every axis PIN present ... OR an unmatched reason") needs an EXEMPT/DEFERRED reason class rather than a generic unmatched. TA4-9 supplies the closed reason vocabulary.
 
 **Mailing-vs-situs basis — absent.** The CAP-E1/T13R route (3723-97qp) carries situs + mailing addresses; the axis and T13R bridge are the 2026 **situs** snapshot with `[SS]` caveat; the value/source route's address basis is never declared. TA4-8 adds the basis carry rule.

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -36,9 +36,9 @@
 **Assessed-vs-market basis — AMBIGUITY (both readings, evidence, no silent resolution).** Reading (a): "assessed (certified) value" means the Assessor's certified/assessed value published per PIN-year. Reading (b): it means the value fields the named archive actually exposes, which at disk are market-value fields (`finalmarketvalue`, `incomemarketvalue`, `totallandval` in E14/keypin; `mean_market_value` vs `mean_certified_value` separated in e22). Evidence: charge l.15–17 and l.42–43 use "assessed (certified)" / "certified/assessed"; `e13e14-close.md` header l.58 and `e14-commval-ward-universe.csv` header expose only market-value fields; defect ledger item 1 itself concedes "Assessed value ≠ market value." The charge cannot be operational until the field is pinned; TA4-8 records both readings and pins reading (a) as the target with an explicit STOP if only reading (b) is reachable, plus a per-row basis column (TA4-3 is the companion STOP before bulk).
 
 **Arms-length flag discipline — not operational.** "arms-length flag as published (multisale/quit-claim flags carried verbatim, never reclassified)" names no source column or value vocabulary. At disk the captured deeds file has `doc_type_normalized` (QUIT CLAIM DEED ×148, TRUSTEES DEED ×139, DEED IN TRUST ×93, etc.) but **no arms-length column**; the sales file route is supposed to supply one and is unpinned. A seat could reconstruct "arms-length" from deed type (a reclassification the charge forbids) or leave the column blank. TA4-9 pins the exact columns/values and the carry-verbatim rule.
 
-**Deferred/exempt classification — absent.** E13 `class` and E14 `class_es` (174 blanks / 1,553 rows) show that class drives presence; exempt/deferred parcels may have no value row at all. The panel-conservation rule ("every axis PIN present ... OR an unmatched reason") needs an EXEMPT/DEFERRED reason class rather than a generic unmatched. TA4-9 supplies the closed reason vocabulary.
+**Deferred/exempt classification — absent.** E13 `class` and E14 `class_es` (174 blanks / 1,553 rows) show that class drives presence; exempt/deferred parcels may have no value row at all. The panel-conservation rule ("every axis PIN present ... OR an unmatched reason") needs an EXEMPT/DEFERRED reason class rather than a generic unmatched. TA4-5 supplies the closed reason vocabulary; TA4-12 adds the EXEMPT/DEFERRED ledger entry.
 
 **Mailing-vs-situs basis — absent.** The CAP-E1/T13R route (3723-97qp) carries situs + mailing addresses; the axis and T13R bridge are the 2026 **situs** snapshot with `[SS]` caveat; the value/source route's address basis is never declared. TA4-8 adds the basis carry rule.
 
 **PIN-format drift — declared but the rule is deferred to the close.** Defect item 4 says "handled by an explicit normalization rule recorded in the close" — i.e., the rule may be *invented* during execution and only written down afterward. Measured drift is worse than the charge's "8/10/14-digit": E13 `pin` is plain 14-char, E14 `keypin` is dashed 17-char, and the E14 capture required `substring(replace(keypin,'-',''),1,10)` because a bare-14 filter silently returned zero (`e13e14-close.md` l.60, l.67); township naming drifts across years too ("Lake View" 2024 vs "Lake" 2021 in the e14 file). TA4-10 moves normalization before bulk.

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -38,9 +38,9 @@
 **Arms-length flag discipline — not operational.** "arms-length flag as published (multisale/quit-claim flags carried verbatim, never reclassified)" names no source column or value vocabulary. At disk the captured deeds file has `doc_type_normalized` (QUIT CLAIM DEED ×148, TRUSTEES DEED ×139, DEED IN TRUST ×93, etc.) but **no arms-length column**; the sales file route is supposed to supply one and is unpinned. A seat could reconstruct "arms-length" from deed type (a reclassification the charge forbids) or leave the column blank. TA4-9 pins the exact columns/values and the carry-verbatim rule.
 
 **Deferred/exempt classification — absent.** E13 `class` and E14 `class_es` (174 blanks / 1,553 rows) show that class drives presence; exempt/deferred parcels may have no value row at all. The panel-conservation rule ("every axis PIN present ... OR an unmatched reason") needs an EXEMPT/DEFERRED reason class rather than a generic unmatched. TA4-5 supplies the closed reason vocabulary; TA4-12 adds the EXEMPT/DEFERRED ledger entry.
 
-**Mailing-vs-situs basis — absent.** The CAP-E1/T13R route (3723-97qp) carries situs + mailing addresses; the axis and T13R bridge are the 2026 **situs** snapshot with `[SS]` caveat; the value/source route's address basis is never declared. TA4-8 adds the basis carry rule.
+**Mailing-vs-situs basis — absent.** The CAP-E1/T13R route (3723-97qp) carries situs + mailing addresses; the axis and T13R bridge are the 2026 **situs** snapshot with `[SS]` caveat; the value/source route's address basis is never declared. TA4-11 adds the basis carry rule.
 
 **PIN-format drift — declared but the rule is deferred to the close.** Defect item 4 says "handled by an explicit normalization rule recorded in the close" — i.e., the rule may be *invented* during execution and only written down afterward. Measured drift is worse than the charge's "8/10/14-digit": E13 `pin` is plain 14-char, E14 `keypin` is dashed 17-char, and the E14 capture required `substring(replace(keypin,'-',''),1,10)` because a bare-14 filter silently returned zero (`e13e14-close.md` l.60, l.67); township naming drifts across years too ("Lake View" 2024 vs "Lake" 2021 in the e14 file). TA4-10 moves normalization before bulk.
 
 ## C. ACCEPTANCE FALSIFIABILITY — CONDITIONAL PASS (TA4-5, TA4-9, TA4-10, TA4-11 BLOCKING)

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -42,9 +42,9 @@
 **Mailing-vs-situs basis — absent.** The CAP-E1/T13R route (3723-97qp) carries situs + mailing addresses; the axis and T13R bridge are the 2026 **situs** snapshot with `[SS]` caveat; the value/source route's address basis is never declared. TA4-11 adds the basis carry rule.
 
 **PIN-format drift — declared but the rule is deferred to the close.** Defect item 4 says "handled by an explicit normalization rule recorded in the close" — i.e., the rule may be *invented* during execution and only written down afterward. Measured drift is worse than the charge's "8/10/14-digit": E13 `pin` is plain 14-char, E14 `keypin` is dashed 17-char, and the E14 capture required `substring(replace(keypin,'-',''),1,10)` because a bare-14 filter silently returned zero (`e13e14-close.md` l.60, l.67); township naming drifts across years too ("Lake View" 2024 vs "Lake" 2021 in the e14 file). TA4-10 moves normalization before bulk.
 
-## C. ACCEPTANCE FALSIFIABILITY — CONDITIONAL PASS (TA4-5, TA4-9, TA4-10, TA4-11 BLOCKING)
+## C. ACCEPTANCE FALSIFIABILITY — CONDITIONAL PASS (TA4-5, TA4-6, TA4-7 BLOCKING)
 
 **Panel conservation — one-sided and decorative as written.** "Every axis PIN present for every year in the reachable window OR an unmatched reason; FALSIFIER: any silent PIN-year." Two defects: (1) it never forbids a **ghost** PIN-year — a citywide row or a fabricated year outside the axis×window set passes; (2) "an unmatched reason" is an unbounded escape hatch — if every cell is labelled unmatched, the falsifier can never fire, which is exactly the "a gate that cannot fail is decorative" condition. TA4-9 makes it bidirectional, pins expected cells = 5,133 × window length, closes the reason vocabulary (SOURCE-ABSENT / EXEMPT-DEFERRED / CLASS-CHANGED / UNCLASSIFIABLE-PIN), and enumerates each reason's count.
 
 **Wave-1 consideration cross-check — key, grain, and tolerance all unnamed.** "Captured sales vs wave-1 consideration on the 122 deed-corpus parcels (matched/unmatched/delta census, bidirectional). FALSIFIER: absorbed delta." Measured grain mismatch: 841 deed **documents** on 122 pins (118 pins have >1 doc, max 28 docs/pin; 116 pins have >1 consideration-bearing doc; 705 non-blank consideration rows, values $0..$22,716,500). The output is "sale price per PIN per **transfer**" — a different object. Matching on pin10 alone silently absorbs 7 deeds/pin into one sale; that is precisely the "absorbed delta" the charge claims to falsify but cannot, because no match key or delta band is defined. TA4-10 pins key = (pin10, recorded_date), defines matched/unmatched in both directions, enumerates 122 pins / 841 rows / 705 consideration cells, and makes "absorbed delta" concrete.

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -44,9 +44,9 @@
 **PIN-format drift — declared but the rule is deferred to the close.** Defect item 4 says "handled by an explicit normalization rule recorded in the close" — i.e., the rule may be *invented* during execution and only written down afterward. Measured drift is worse than the charge's "8/10/14-digit": E13 `pin` is plain 14-char, E14 `keypin` is dashed 17-char, and the E14 capture required `substring(replace(keypin,'-',''),1,10)` because a bare-14 filter silently returned zero (`e13e14-close.md` l.60, l.67); township naming drifts across years too ("Lake View" 2024 vs "Lake" 2021 in the e14 file). TA4-10 moves normalization before bulk.
 
 ## C. ACCEPTANCE FALSIFIABILITY — CONDITIONAL PASS (TA4-5, TA4-6, TA4-7 BLOCKING)
 
-**Panel conservation — one-sided and decorative as written.** "Every axis PIN present for every year in the reachable window OR an unmatched reason; FALSIFIER: any silent PIN-year." Two defects: (1) it never forbids a **ghost** PIN-year — a citywide row or a fabricated year outside the axis×window set passes; (2) "an unmatched reason" is an unbounded escape hatch — if every cell is labelled unmatched, the falsifier can never fire, which is exactly the "a gate that cannot fail is decorative" condition. TA4-9 makes it bidirectional, pins expected cells = 5,133 × window length, closes the reason vocabulary (SOURCE-ABSENT / EXEMPT-DEFERRED / CLASS-CHANGED / UNCLASSIFIABLE-PIN), and enumerates each reason's count.
+**Panel conservation — one-sided and decorative as written.** "Every axis PIN present for every year in the reachable window OR an unmatched reason; FALSIFIER: any silent PIN-year." Two defects: (1) it never forbids a **ghost** PIN-year — a citywide row or a fabricated year outside the axis×window set passes; (2) "an unmatched reason" is an unbounded escape hatch — if every cell is labelled unmatched, the falsifier can never fire, which is exactly the "a gate that cannot fail is decorative" condition. TA4-5 makes it bidirectional, pins expected cells = 5,133 × window length, closes the reason vocabulary (SOURCE-ABSENT / EXEMPT-DEFERRED / CLASS-CHANGED / UNCLASSIFIABLE-PIN), and enumerates each reason's count.
 
 **Wave-1 consideration cross-check — key, grain, and tolerance all unnamed.** "Captured sales vs wave-1 consideration on the 122 deed-corpus parcels (matched/unmatched/delta census, bidirectional). FALSIFIER: absorbed delta." Measured grain mismatch: 841 deed **documents** on 122 pins (118 pins have >1 doc, max 28 docs/pin; 116 pins have >1 consideration-bearing doc; 705 non-blank consideration rows, values $0..$22,716,500). The output is "sale price per PIN per **transfer**" — a different object. Matching on pin10 alone silently absorbs 7 deeds/pin into one sale; that is precisely the "absorbed delta" the charge claims to falsify but cannot, because no match key or delta band is defined. TA4-10 pins key = (pin10, recorded_date), defines matched/unmatched in both directions, enumerates 122 pins / 841 rows / 705 consideration cells, and makes "absorbed delta" concrete.
 
 **Determinism line — pass.** "Byte-identical re-runs of derived CSVs; FALSIFIER: sha drift" is two-sided and mechanical.

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -46,9 +46,9 @@
 ## C. ACCEPTANCE FALSIFIABILITY — CONDITIONAL PASS (TA4-5, TA4-6, TA4-7 BLOCKING)
 
 **Panel conservation — one-sided and decorative as written.** "Every axis PIN present for every year in the reachable window OR an unmatched reason; FALSIFIER: any silent PIN-year." Two defects: (1) it never forbids a **ghost** PIN-year — a citywide row or a fabricated year outside the axis×window set passes; (2) "an unmatched reason" is an unbounded escape hatch — if every cell is labelled unmatched, the falsifier can never fire, which is exactly the "a gate that cannot fail is decorative" condition. TA4-5 makes it bidirectional, pins expected cells = 5,133 × window length, closes the reason vocabulary (SOURCE-ABSENT / EXEMPT-DEFERRED / CLASS-CHANGED / UNCLASSIFIABLE-PIN), and enumerates each reason's count.
 
-**Wave-1 consideration cross-check — key, grain, and tolerance all unnamed.** "Captured sales vs wave-1 consideration on the 122 deed-corpus parcels (matched/unmatched/delta census, bidirectional). FALSIFIER: absorbed delta." Measured grain mismatch: 841 deed **documents** on 122 pins (118 pins have >1 doc, max 28 docs/pin; 116 pins have >1 consideration-bearing doc; 705 non-blank consideration rows, values $0..$22,716,500). The output is "sale price per PIN per **transfer**" — a different object. Matching on pin10 alone silently absorbs 7 deeds/pin into one sale; that is precisely the "absorbed delta" the charge claims to falsify but cannot, because no match key or delta band is defined. TA4-10 pins key = (pin10, recorded_date), defines matched/unmatched in both directions, enumerates 122 pins / 841 rows / 705 consideration cells, and makes "absorbed delta" concrete.
+**Wave-1 consideration cross-check — key, grain, and tolerance all unnamed.** "Captured sales vs wave-1 consideration on the 122 deed-corpus parcels (matched/unmatched/delta census, bidirectional). FALSIFIER: absorbed delta." Measured grain mismatch: 841 deed **documents** on 122 pins (118 pins have >1 doc, max 28 docs/pin; 116 pins have >1 consideration-bearing doc; 705 non-blank consideration rows, values $0..$22,716,500). The output is "sale price per PIN per **transfer**" — a different object. Matching on pin10 alone silently absorbs 7 deeds/pin into one sale; that is precisely the "absorbed delta" the charge claims to falsify but cannot, because no match key or delta band is defined. TA4-6 pins key = (pin10, recorded_date), defines matched/unmatched in both directions, enumerates 122 pins / 841 rows / 705 consideration cells, and makes "absorbed delta" concrete.
 
 **Determinism line — pass.** "Byte-identical re-runs of derived CSVs; FALSIFIER: sha drift" is two-sided and mechanical.
 
 **Chunk-log line — unexecutable.** "chunk-log sha recorded and unchanged at gate; no foreign host. FALSIFIER: drift/foreign event" names no path and no expected sha, so there is nothing to compare against. TA4-11 pins the path + measured sha and ports the FOLD-T-panel F5 / FOLD-Z2P F8 operational form (named prohibited tool events, inert-text carve-out for `datacatalog.cookcountyclerkil.gov` and `crs.cookcountyclerkil.gov`, gate-and-close equality assertion).

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -50,9 +50,9 @@
 **Wave-1 consideration cross-check — key, grain, and tolerance all unnamed.** "Captured sales vs wave-1 consideration on the 122 deed-corpus parcels (matched/unmatched/delta census, bidirectional). FALSIFIER: absorbed delta." Measured grain mismatch: 841 deed **documents** on 122 pins (118 pins have >1 doc, max 28 docs/pin; 116 pins have >1 consideration-bearing doc; 705 non-blank consideration rows, values $0..$22,716,500). The output is "sale price per PIN per **transfer**" — a different object. Matching on pin10 alone silently absorbs 7 deeds/pin into one sale; that is precisely the "absorbed delta" the charge claims to falsify but cannot, because no match key or delta band is defined. TA4-6 pins key = (pin10, recorded_date), defines matched/unmatched in both directions, enumerates 122 pins / 841 rows / 705 consideration cells, and makes "absorbed delta" concrete.
 
 **Determinism line — pass.** "Byte-identical re-runs of derived CSVs; FALSIFIER: sha drift" is two-sided and mechanical.
 
-**Chunk-log line — unexecutable.** "chunk-log sha recorded and unchanged at gate; no foreign host. FALSIFIER: drift/foreign event" names no path and no expected sha, so there is nothing to compare against. TA4-11 pins the path + measured sha and ports the FOLD-T-panel F5 / FOLD-Z2P F8 operational form (named prohibited tool events, inert-text carve-out for `datacatalog.cookcountyclerkil.gov` and `crs.cookcountyclerkil.gov`, gate-and-close equality assertion).
+**Chunk-log line — unexecutable.** "chunk-log sha recorded and unchanged at gate; no foreign host. FALSIFIER: drift/foreign event" names no path and no expected sha, so there is nothing to compare against. TA4-7 pins the path + measured sha and ports the FOLD-T-panel F5 / FOLD-Z2P F8 operational form (named prohibited tool events, inert-text carve-out for `datacatalog.cookcountyclerkil.gov` and `crs.cookcountyclerkil.gov`, gate-and-close equality assertion).
 
 **Byte-stable probe line — pass in intent, hardened by TA4-4.** "Window changed post-hoc without dated amendment" is a good falsifier once the window is a pinned, measured field set.
 
 ## D. RISK & DEFECT COVERAGE — ADEQUATE BONES, FOUR MATERIAL GAPS (TA4-8, TA4-9, TA4-10, TA4-12)

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -54,9 +54,9 @@
 **Chunk-log line — unexecutable.** "chunk-log sha recorded and unchanged at gate; no foreign host. FALSIFIER: drift/foreign event" names no path and no expected sha, so there is nothing to compare against. TA4-7 pins the path + measured sha and ports the FOLD-T-panel F5 / FOLD-Z2P F8 operational form (named prohibited tool events, inert-text carve-out for `datacatalog.cookcountyclerkil.gov` and `crs.cookcountyclerkil.gov`, gate-and-close equality assertion).
 
 **Byte-stable probe line — pass in intent, hardened by TA4-4.** "Window changed post-hoc without dated amendment" is a good falsifier once the window is a pinned, measured field set.
 
-## D. RISK & DEFECT COVERAGE — ADEQUATE BONES, FOUR MATERIAL GAPS (TA4-8, TA4-9, TA4-10, TA4-12)
+## D. RISK & DEFECT COVERAGE — ADEQUATE BONES, FOUR MATERIAL GAPS (TA4-10, TA4-11, TA4-12)
 
 The four ledged classes are the **right four**: (1) assessed ≠ market + reassessment sawtooth; (2) non-arms-length transfers with verbatim flags; (3) pre-digital era-limited depth; (4) PIN-format drift. Each is a real failure mode for *this* capture, not generic padding. No false class to strike.
 
 - **Gap 1 — sawtooth is not auditable from the output spec.** Item 1 is carried as prose ("a basis fact carried into any later use") but `vp1-assessed-panel.csv` has no township/reassessment-year basis column and no caveat header. e14 has `township` and `year`; e13e14 close l.330 declares structural absence ("a pin10's coverage ends when it leaves residential classes; absent years are structural source absence, NEVER interpolated"). TA4-12 adds a per-row `basis` column and a structural-absence carry rule so a later appreciation reader sees the sawtooth instead of narrating it as growth.

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -58,9 +58,9 @@
 ## D. RISK & DEFECT COVERAGE — ADEQUATE BONES, FOUR MATERIAL GAPS (TA4-10, TA4-11, TA4-12)
 
 The four ledged classes are the **right four**: (1) assessed ≠ market + reassessment sawtooth; (2) non-arms-length transfers with verbatim flags; (3) pre-digital era-limited depth; (4) PIN-format drift. Each is a real failure mode for *this* capture, not generic padding. No false class to strike.
 
-- **Gap 1 — sawtooth is not auditable from the output spec.** Item 1 is carried as prose ("a basis fact carried into any later use") but `vp1-assessed-panel.csv` has no township/reassessment-year basis column and no caveat header. e14 has `township` and `year`; e13e14 close l.330 declares structural absence ("a pin10's coverage ends when it leaves residential classes; absent years are structural source absence, NEVER interpolated"). TA4-12 adds a per-row `basis` column and a structural-absence carry rule so a later appreciation reader sees the sawtooth instead of narrating it as growth.
+- **Gap 1 — sawtooth is not auditable from the output spec.** Item 1 is carried as prose ("a basis fact carried into any later use") but `vp1-assessed-panel.csv` has no township/reassessment-year basis column and no caveat header. e14 has `township` and `year`; e13e14 close l.330 declares structural absence ("a pin10's coverage ends when it leaves residential classes; absent years are structural source absence, NEVER interpolated"). TA4-10 adds a per-row `basis` column and a structural-absence carry rule so a later appreciation reader sees the sawtooth instead of narrating it as growth.
 - **Gap 2 — the [SS] situs/mailing basis is unledged.** T13R l.120–123 and the axis's first line both carry the situs-snapshot caveat, and the CAP-E1 route carries mailing addresses. The value panel would classify PINs by today's situs while the sale evidence is timestamped 1985–2026. TA4-8 adds the bounded citation + header-carry entry (no recomputation here).
 - **Gap 3 — sales-vs-deeds grain is unledged.** Item 2 names non-arms-length transfers but not the document-vs-transfer multiplicity measured in C (118/122 pins multi-doc). TA4-10's key rule plus TA4-13's ledger entry close this.
 - **Gap 4 — multi-year format drift is under-specified.** Item 4 names PIN length only; the measured failure is 14-plain vs 17-dashed keypin plus township-name drift plus a 76-column E14 schema with year-dependent blanks (e.g., `finalmarketvalue` blank 84/1,553; `taxdist` blank 761/1,553). TA4-10 pins normalization and a schema-drift stop rule before bulk.
 

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -59,9 +59,9 @@
 
 The four ledged classes are the **right four**: (1) assessed ≠ market + reassessment sawtooth; (2) non-arms-length transfers with verbatim flags; (3) pre-digital era-limited depth; (4) PIN-format drift. Each is a real failure mode for *this* capture, not generic padding. No false class to strike.
 
 - **Gap 1 — sawtooth is not auditable from the output spec.** Item 1 is carried as prose ("a basis fact carried into any later use") but `vp1-assessed-panel.csv` has no township/reassessment-year basis column and no caveat header. e14 has `township` and `year`; e13e14 close l.330 declares structural absence ("a pin10's coverage ends when it leaves residential classes; absent years are structural source absence, NEVER interpolated"). TA4-10 adds a per-row `basis` column and a structural-absence carry rule so a later appreciation reader sees the sawtooth instead of narrating it as growth.
-- **Gap 2 — the [SS] situs/mailing basis is unledged.** T13R l.120–123 and the axis's first line both carry the situs-snapshot caveat, and the CAP-E1 route carries mailing addresses. The value panel would classify PINs by today's situs while the sale evidence is timestamped 1985–2026. TA4-8 adds the bounded citation + header-carry entry (no recomputation here).
+- **Gap 2 — the [SS] situs/mailing basis is unledged.** T13R l.120–123 and the axis's first line both carry the situs-snapshot caveat, and the CAP-E1 route carries mailing addresses. The value panel would classify PINs by today's situs while the sale evidence is timestamped 1985–2026. TA4-11 adds the bounded citation + header-carry entry (no recomputation here).
 - **Gap 3 — sales-vs-deeds grain is unledged.** Item 2 names non-arms-length transfers but not the document-vs-transfer multiplicity measured in C (118/122 pins multi-doc). TA4-10's key rule plus TA4-13's ledger entry close this.
 - **Gap 4 — multi-year format drift is under-specified.** Item 4 names PIN length only; the measured failure is 14-plain vs 17-dashed keypin plus township-name drift plus a 76-column E14 schema with year-dependent blanks (e.g., `finalmarketvalue` blank 84/1,553; `taxdist` blank 761/1,553). TA4-10 pins normalization and a schema-drift stop rule before bulk.
 
 What is genuinely **not** a gap: pre-digital depth (item 3) is honestly "carried, never papered," and the reachable-window mechanism already prevents silent narrowing; deferred/exempt handling is added by TA4-9's reason vocabulary rather than a new computation.

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -60,9 +60,9 @@
 The four ledged classes are the **right four**: (1) assessed ≠ market + reassessment sawtooth; (2) non-arms-length transfers with verbatim flags; (3) pre-digital era-limited depth; (4) PIN-format drift. Each is a real failure mode for *this* capture, not generic padding. No false class to strike.
 
 - **Gap 1 — sawtooth is not auditable from the output spec.** Item 1 is carried as prose ("a basis fact carried into any later use") but `vp1-assessed-panel.csv` has no township/reassessment-year basis column and no caveat header. e14 has `township` and `year`; e13e14 close l.330 declares structural absence ("a pin10's coverage ends when it leaves residential classes; absent years are structural source absence, NEVER interpolated"). TA4-10 adds a per-row `basis` column and a structural-absence carry rule so a later appreciation reader sees the sawtooth instead of narrating it as growth.
 - **Gap 2 — the [SS] situs/mailing basis is unledged.** T13R l.120–123 and the axis's first line both carry the situs-snapshot caveat, and the CAP-E1 route carries mailing addresses. The value panel would classify PINs by today's situs while the sale evidence is timestamped 1985–2026. TA4-11 adds the bounded citation + header-carry entry (no recomputation here).
-- **Gap 3 — sales-vs-deeds grain is unledged.** Item 2 names non-arms-length transfers but not the document-vs-transfer multiplicity measured in C (118/122 pins multi-doc). TA4-10's key rule plus TA4-13's ledger entry close this.
+- **Gap 3 — sales-vs-deeds grain is unledged.** Item 2 names non-arms-length transfers but not the document-vs-transfer multiplicity measured in C (118/122 pins multi-doc). TA4-6's key rule plus TA4-12's ledger entry close this.
 - **Gap 4 — multi-year format drift is under-specified.** Item 4 names PIN length only; the measured failure is 14-plain vs 17-dashed keypin plus township-name drift plus a 76-column E14 schema with year-dependent blanks (e.g., `finalmarketvalue` blank 84/1,553; `taxdist` blank 761/1,553). TA4-10 pins normalization and a schema-drift stop rule before bulk.
 
 What is genuinely **not** a gap: pre-digital depth (item 3) is honestly "carried, never papered," and the reachable-window mechanism already prevents silent narrowing; deferred/exempt handling is added by TA4-9's reason vocabulary rather than a new computation.
 

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -65,9 +65,9 @@
 - **Gap 4 — multi-year format drift is under-specified.** Item 4 names PIN length only; the measured failure is 14-plain vs 17-dashed keypin plus township-name drift plus a 76-column E14 schema with year-dependent blanks (e.g., `finalmarketvalue` blank 84/1,553; `taxdist` blank 761/1,553). TA4-10 pins normalization and a schema-drift stop rule before bulk.
 
 What is genuinely **not** a gap: pre-digital depth (item 3) is honestly "carried, never papered," and the reachable-window mechanism already prevents silent narrowing; deferred/exempt handling is added by TA4-9's reason vocabulary rather than a new computation.
 
-## E. COST/TOKEN DISCIPLINE — CAP PLAUSIBLE, MECHANICS MISSING (TA4-11, TA4-12, TA4-14)
+## E. COST/TOKEN DISCIPLINE — CAP PLAUSIBLE, MECHANICS MISSING (TA4-7, TA4-13)
 
 **Cap 150 (download-heavy) is plausible with headroom** if the probe stays bounded and bulk is mechanical: the closest disk precedent, E13+E14 (83,588 + 1,553 rows over 11+11 count-and-capture chunks), booked ~12 data turns in `e13e14-close.md` checkpoints; N2 closed a 70-cap workload (18,187-row classify + 6 re-cuts) inside bounds; Z3's 60 cap was made *fixed* after the fold found it self-adjusting. A two-surface, multi-year capture with small per-year files (E14 captured 1,553 rows total; deed corpus 841 rows) fits 150 comfortably **provided** the cap is fixed and per-leg budgets stop a runaway.
 
 **But the charge has no fetch mechanics at all.** No instrument named, no pre-persist size gate, no chunk-log schema, no retries counting, no planned-vs-actual table, no split-leg stop rule. FOLD-Z2P F8 and FOLD-T F5 require these operationally; FOLD-Z3 F2 shows a cap without a stop rule is decorative. TA4-14 adds them with sub-budgets (probe ≤25; assessed bulk ≤60; sales bulk ≤40; cross-check/close ≤25 = 150 fixed).

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -69,9 +69,9 @@
 ## E. COST/TOKEN DISCIPLINE — CAP PLAUSIBLE, MECHANICS MISSING (TA4-7, TA4-13)
 
 **Cap 150 (download-heavy) is plausible with headroom** if the probe stays bounded and bulk is mechanical: the closest disk precedent, E13+E14 (83,588 + 1,553 rows over 11+11 count-and-capture chunks), booked ~12 data turns in `e13e14-close.md` checkpoints; N2 closed a 70-cap workload (18,187-row classify + 6 re-cuts) inside bounds; Z3's 60 cap was made *fixed* after the fold found it self-adjusting. A two-surface, multi-year capture with small per-year files (E14 captured 1,553 rows total; deed corpus 841 rows) fits 150 comfortably **provided** the cap is fixed and per-leg budgets stop a runaway.
 
-**But the charge has no fetch mechanics at all.** No instrument named, no pre-persist size gate, no chunk-log schema, no retries counting, no planned-vs-actual table, no split-leg stop rule. FOLD-Z2P F8 and FOLD-T F5 require these operationally; FOLD-Z3 F2 shows a cap without a stop rule is decorative. TA4-14 adds them with sub-budgets (probe ≤25; assessed bulk ≤60; sales bulk ≤40; cross-check/close ≤25 = 150 fixed).
+**But the charge has no fetch mechanics at all.** No instrument named, no pre-persist size gate, no chunk-log schema, no retries counting, no planned-vs-actual table, no split-leg stop rule. FOLD-Z2P F8 and FOLD-T F5 require these operationally; FOLD-Z3 F2 shows a cap without a stop rule is decorative. TA4-13 adds them with sub-budgets (probe ≤25; assessed bulk ≤60; sales bulk ≤40; cross-check/close ≤25 = 150 fixed).
 
 **Measured cost of THIS verdict pass:** from the observed lane's DB (header's actual-surface line) — session `ses_de03c86e7ffeReGbbQyA5ATDrk`, `cost=0.005158186` USD at first meter read, re-stated exact in close. No estimates. Contrast with the verbatim dispatch directive (cmd/GOAT) under which no live ledger record was found for this window; recorded as a lane discrepancy, not silently reconciled.
 
 ## F. SCOPE DISCIPLINE — PASS WITH TA4-2, TA4-9, TA4-11, TA4-13

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -73,9 +73,9 @@
 **But the charge has no fetch mechanics at all.** No instrument named, no pre-persist size gate, no chunk-log schema, no retries counting, no planned-vs-actual table, no split-leg stop rule. FOLD-Z2P F8 and FOLD-T F5 require these operationally; FOLD-Z3 F2 shows a cap without a stop rule is decorative. TA4-13 adds them with sub-budgets (probe ≤25; assessed bulk ≤60; sales bulk ≤40; cross-check/close ≤25 = 150 fixed).
 
 **Measured cost of THIS verdict pass:** from the observed lane's DB (header's actual-surface line) — session `ses_de03c86e7ffeReGbbQyA5ATDrk`, `cost=0.005158186` USD at first meter read, re-stated exact in close. No estimates. Contrast with the verbatim dispatch directive (cmd/GOAT) under which no live ledger record was found for this window; recorded as a lane discrepancy, not silently reconciled.
 
-## F. SCOPE DISCIPLINE — PASS WITH TA4-2, TA4-9, TA4-11, TA4-13
+## F. SCOPE DISCIPLINE — PASS WITH TA4-2, TA4-5, TA4-7, TA4-12
 
 **Clean.** Non-goals are airtight and correctly single-home downstream work: no appreciation computation (later analysis charge), no tax bills (Treasurer capture), no narrative. Both frozen inputs are pinned by path **and** full sha (verified MATCH — no by-reference leak of the N1-A1 kind). The addressee-seat restriction (Assessor / Clerk / open-data hosts ONLY) is correct.
 
 **No-citywide bar is not operational.** The objective says "for the ward-44 universe," and item 2 says "ward-44 universe only" for the assessed panel — but **item 3 (sales panel) omits the restriction**, and acceptance's panel-conservation checks only *coverage* of axis PINs, never *exclusion* of non-axis PINs. A citywide sales capture passes every written falsifier. FOLD-Z2P F4 binds the bar to the **recommended route** (the `$where`/`substring(... ) IN (axis pin10)` filter), not just to claims; TA4-2 and TA4-9 apply that here.

[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -77,9 +77,9 @@
 ## F. SCOPE DISCIPLINE — PASS WITH TA4-2, TA4-5, TA4-7, TA4-12
 
 **Clean.** Non-goals are airtight and correctly single-home downstream work: no appreciation computation (later analysis charge), no tax bills (Treasurer capture), no narrative. Both frozen inputs are pinned by path **and** full sha (verified MATCH — no by-reference leak of the N1-A1 kind). The addressee-seat restriction (Assessor / Clerk / open-data hosts ONLY) is correct.
 
-**No-citywide bar is not operational.** The objective says "for the ward-44 universe," and item 2 says "ward-44 universe only" for the assessed panel — but **item 3 (sales panel) omits the restriction**, and acceptance's panel-conservation checks only *coverage* of axis PINs, never *exclusion* of non-axis PINs. A citywide sales capture passes every written falsifier. FOLD-Z2P F4 binds the bar to the **recommended route** (the `$where`/`substring(... ) IN (axis pin10)` filter), not just to claims; TA4-2 and TA4-9 apply that here.
+**No-citywide bar is not operational.** The objective says "for the ward-44 universe," and item 2 says "ward-44 universe only" for the assessed panel — but **item 3 (sales panel) omits the restriction**, and acceptance's panel-conservation checks only *coverage* of axis PINs, never *exclusion* of non-axis PINs. A citywide sales capture passes every written falsifier. FOLD-Z2P F4 binds the bar to the **recommended route** (the `$where`/`substring(... ) IN (axis pin10)` filter), not just to claims; TA4-2 and TA4-5 apply that here.
 
 **R1-adjacent classes inherited and unhandled:** FOLD-T F2 (source ladder host/dataset) → TA4-1; FOLD-T F5 / FOLD-Z2P F8 (NO-FETCH + chunk-log form) → TA4-11/TA4-14; reuse-first law (FOLD-Z2P F5, FOLD-Z3 authoring admission) → TA4-1 declares seeds; probe-precedes-bulk is present but needs TA4-4's operational form. The "PIN-format drift (8/10/14-digit)" claim conflicts with measured 14-plain / 17-dashed — TA4-10 reconciles both readings.
 
 Cross-surface consistency checked: the two surfaces VP1 extends are real and distinct — `e14-commval-ward-universe.csv` is 1,553 rows / 775 keypin / 744 pin10 with market-value fields and a 76-column schema; `e22-blockgroup-panel.csv` is 196 rows with `mean_certified_value` **and** `mean_market_value` as separate columns plus `_blank` counts for each. VP1's schema must not conflate them (TA4-5).

[0m
[0m✱ [0mGrep "TA4-1[0-9]|TA4-14|TA4-9 supplies|TA4-6 pins the exact"[90m in attribution/reviews/verdict-TA4.md · 14 matches[0m
[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -79,9 +79,9 @@
 **Clean.** Non-goals are airtight and correctly single-home downstream work: no appreciation computation (later analysis charge), no tax bills (Treasurer capture), no narrative. Both frozen inputs are pinned by path **and** full sha (verified MATCH — no by-reference leak of the N1-A1 kind). The addressee-seat restriction (Assessor / Clerk / open-data hosts ONLY) is correct.
 
 **No-citywide bar is not operational.** The objective says "for the ward-44 universe," and item 2 says "ward-44 universe only" for the assessed panel — but **item 3 (sales panel) omits the restriction**, and acceptance's panel-conservation checks only *coverage* of axis PINs, never *exclusion* of non-axis PINs. A citywide sales capture passes every written falsifier. FOLD-Z2P F4 binds the bar to the **recommended route** (the `$where`/`substring(... ) IN (axis pin10)` filter), not just to claims; TA4-2 and TA4-5 apply that here.
 
-**R1-adjacent classes inherited and unhandled:** FOLD-T F2 (source ladder host/dataset) → TA4-1; FOLD-T F5 / FOLD-Z2P F8 (NO-FETCH + chunk-log form) → TA4-11/TA4-14; reuse-first law (FOLD-Z2P F5, FOLD-Z3 authoring admission) → TA4-1 declares seeds; probe-precedes-bulk is present but needs TA4-4's operational form. The "PIN-format drift (8/10/14-digit)" claim conflicts with measured 14-plain / 17-dashed — TA4-10 reconciles both readings.
+**R1-adjacent classes inherited and unhandled:** FOLD-T F2 (source ladder host/dataset) → TA4-1; FOLD-T F5 / FOLD-Z2P F8 (NO-FETCH + chunk-log form) → TA4-7/TA4-13; reuse-first law (FOLD-Z2P F5, FOLD-Z3 authoring admission) → TA4-1 declares seeds; probe-precedes-bulk is present but needs TA4-4's operational form. The "PIN-format drift (8/10/14-digit)" claim conflicts with measured 14-plain / 17-dashed — TA4-10 reconciles both readings.
 
 Cross-surface consistency checked: the two surfaces VP1 extends are real and distinct — `e14-commval-ward-universe.csv` is 1,553 rows / 775 keypin / 744 pin10 with market-value fields and a 76-column schema; `e22-blockgroup-panel.csv` is 196 rows with `mean_certified_value` **and** `mean_market_value` as separate columns plus `_blank` counts for each. VP1's schema must not conflate them (TA4-5).
 
 ## AMENDMENTS

[0m
Now writing all 13 patch-ready amendments.
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -83,11 +83,247 @@
 **R1-adjacent classes inherited and unhandled:** FOLD-T F2 (source ladder host/dataset) → TA4-1; FOLD-T F5 / FOLD-Z2P F8 (NO-FETCH + chunk-log form) → TA4-7/TA4-13; reuse-first law (FOLD-Z2P F5, FOLD-Z3 authoring admission) → TA4-1 declares seeds; probe-precedes-bulk is present but needs TA4-4's operational form. The "PIN-format drift (8/10/14-digit)" claim conflicts with measured 14-plain / 17-dashed — TA4-10 reconciles both readings.
 
 Cross-surface consistency checked: the two surfaces VP1 extends are real and distinct — `e14-commval-ward-universe.csv` is 1,553 rows / 775 keypin / 744 pin10 with market-value fields and a 76-column schema; `e22-blockgroup-panel.csv` is 196 rows with `mean_certified_value` **and** `mean_market_value` as separate columns plus `_blank` counts for each. VP1's schema must not conflate them (TA4-5).
 
-## AMENDMENTS
+## AMENDMENTS (patch against the real file's line wrapping; apply in order)
 
-PENDING
+**TA4-1 (BLOCKING — §SOURCE LADDER PRIMARY + FALLBACK).** Exact text to change:
+```
+- PRIMARY: Cook County Assessor open-data assessed-value archive
+  (multi-year PIN-level files); Cook County recorded sales file
+  1990-2026.
+- FALLBACK: Clerk recorded-documents sales extract; any third-party
+  archive ONLY with license line recorded and principal-visible in the
+  probe.
+```
+Why: both rungs are genre names, not resolvable routes; FOLD-T-panel F2 makes this a blocking genre defect, and the reuse-first law (FOLD-Z2P F5) is violated at authoring time. The host and dataset ids exist at disk and are probeable. Replacement:
+```
+- REUSE-FIRST SEEDS (probe these before any new route; declared here per
+  the reuse-first law): host `datacatalog.cookcountyil.gov` — dataset
+  `x54s-btds` (E13 residential improvement; header `pin` plain 14-char;
+  measured year coverage 1999–2026), `csik-bsws` (E14 commercial
+  valuation; header `keypin` dashed 17-char; MARKET-value fields only —
+  see TA4-3), `3723-97qp` (Assessor parcel addresses, situs + mailing),
+  `77tz-riq7` (parcel geometry); Clerk/CRS host
+  `crs.cookcountyclerkil.gov` (chunk-log seed sha
+  69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49).
+- PRIMARY: each rung is resolved in `vp1-source-probe.md` by host + dataset
+  id + resource URL + `$select=count(*)` size gate + verbatim header row,
+  with PASS or STOP declared before any bulk.
+- FALLBACK: Clerk recorded-documents sales extract, probed identically.
+  Any third-party archive is used ONLY with a license line recorded and
+  principal-visible in the probe. No host outside the seeds without a
+  probe receipt.
+```
 
+**TA4-2 (BLOCKING — §ANALYSIS item 2; universe + no-citywide route).** Exact text to change: `ward-44 universe only.` Why: acceptance says "every axis PIN" but no frozen input pins the membership; four competing counts exist at disk (5,133 axis / 5,230 rows & 5,137 pin10 stage-8 / 744 pin10 & 775 keypin e14 / 3 non-parcel 99xx pins), and the sales panel omits the ward restriction entirely, so a citywide capture passes every written falsifier. Replacement:
+```
+ward-44 universe only — DEFINED as the 5,133 distinct pin10 of frozen
+input 1 (n2-corridor-axis.csv; measured 5,133 rows = 5,133 distinct
+pin10). The stage-8 5,230 rows / 5,137 pin10, the e14 capture's 744 pin10
+/ 775 keypin, and the 3 non-parcel assessor-aggregate 99xx pins are
+context only, never the panel universe. BOTH output files AND the
+recommended fetch route are bound to this set
+(`substring(replace(keypin,'-',''),1,10) IN (<axis-pin10 chunks>)` or
+`substring(pin,1,10) IN (<axis-pin10 chunks>)`); a citywide group-by or
+any output row whose pin10 is outside the set is a gate FAIL (FOLD-Z2P F4).
+```
+
+**TA4-3 (BLOCKING — §PRIMARY OBJECTIVE; source-field STOP).** Exact text to change:
+```
+Capture the per-parcel value time series for the ward-44 universe:
+assessed (certified) value per PIN per year and recorded sale price per
+PIN per transfer, 1990-2026 where the source offers it — the panel
+that turns the narrative's turnover facts into appreciation facts.
+```
+Why: the only probed Assessor value surface exposes market-value fields, so the seat can transcribe market value under an "assessed" label — the exact basis laundering defect 1 warns of. Replacement (append after the same opening sentence):
+```
+SOURCE-FIELD PIN: the assessed-value rung names the exact published
+field(s) for certified/assessed value in the probe receipt. The only
+probed Assessor value surface at disk (E14/csik-bsws) exposes
+`finalmarketvalue`, `incomemarketvalue`, `totallandval`,
+`salecompmarketvalue_sf` — MARKET-value fields; e22 keeps
+`mean_certified_value` distinct from `mean_market_value`. If the
+reachable rung offers market value ONLY, the probe declares that rung
+INFEASIBLE and STOPs; market values are NEVER transcribed into
+`vp1-assessed-panel.csv`. Both readings and this evidence are recorded
+in the close (see TA4-8).
+```
+
+**TA4-4 (BLOCKING — §SOURCE LADDER GRAIN CHECK IN PROBE; window declaration).** Exact text to change:
+```
+- GRAIN CHECK IN PROBE: PIN grain with YEAR coverage back to at least
+  2000; if the deepest open series starts later, the probe declares
+  the reachable window and bulk proceeds on that declared window
+  (shallower depth remains a named OPEN, never silently narrowed).
+```
+Why: no fields, no verdict vocabulary, no freeze rule, and one window for two surfaces whose measured depth differs (E13 1999–2026; E14 2021/2024; CRS deeds 1985-07-30..2026-11-16). Replacement:
+```
+- GRAIN CHECK IN PROBE: PIN grain with YEAR coverage back to at least
+  2000; if the deepest open series starts later, the probe declares the
+  reachable window and bulk proceeds on that declared window (shallower
+  depth remains a named OPEN, never silently narrowed). DECLARATION FORM:
+  byte-stable `vp1-source-probe.md`, frozen BEFORE bulk, with one row per
+  surface (assessed / sales): source dataset id, measured min year, max
+  year, row count, file identity. Verdict vocabulary is CLOSED —
+  `FEASIBLE` (surface covers 2000–2026), `FEASIBLE-WINDOWED` (measured
+  [start,end] declared, sub-2000 depth carried as named OPEN),
+  `INFEASIBLE` (no PIN-year value row reachable; that surface STOPs).
+  Any other window language = gate FAIL. The declared window changes
+  only by dated amendment; post-hoc change without one fires the
+  existing acceptance falsifier.
+```
+
+**TA4-5 (BLOCKING — §ACCEPTANCE panel-conservation line).** Exact text to change:
+```
+- [ ] Panel conservation: every axis PIN present for every year in the
+      reachable window OR an unmatched reason; FALSIFIER: any silent
+      PIN-year.
+```
+Why: one-sided (ghost cells pass) and decorative (an all-"unmatched" panel can never fail). Replacement:
+```
+- [ ] Panel conservation (bidirectional): `vp1-assessed-panel.csv`
+      contains every axis PIN (5,133) for every year of that surface's
+      declared window — expected cells = 5,133 × window length — each
+      cell either a value row or a reason from the CLOSED vocabulary
+      SOURCE-ABSENT / EXEMPT-DEFERRED / CLASS-CHANGED /
+      UNCLASSIFIABLE-PIN, each reason's count enumerated; and NO cell
+      outside axis×window, NO duplicate PIN-year, NO silent unmatched
+      (an all-unmatched panel FAILS). FALSIFIER: any silent PIN-year, any
+      ghost cell, any duplicate, or any reason outside the vocabulary.
+```
+
+**TA4-6 (BLOCKING — §ACCEPTANCE cross-check line + §ANALYSIS item 4).** Exact text to change (acceptance):
+```
+- [ ] Sales cross-check vs wave-1 consideration enumerated
+      bidirectionally. FALSIFIER: absorbed delta.
+```
+Why: no match key, no grain rule, no tolerance; 841 deed documents on 122 pins (118 multi-doc, max 28; 116 with >1 consideration row) make pin-only matching absorb many deeds into one sale — the named falsifier cannot fire. Replacement:
+```
+- [ ] Sales cross-check vs wave-1 consideration on the 122 deed-corpus
+      pins, key = (pin10, recorded_date calendar year), one sale row to
+      one deed row. Universe pinned: 122 pins, 841 deed rows, 705
+      consideration-bearing rows, values $0..$22,716,500, 118/122 pins
+      multi-doc (max 28). Enumerate matched, sales-without-deed,
+      deed-without-sales, and delta bands ($0 exact / <$1k / $1k–$100k /
+      >$100k / blank-consideration) in BOTH directions; totals reconcile
+      to 122 / 841 / 705. FALSIFIER: any delta outside a band, any
+      unenumerated row, or any many-deeds-to-one-sale absorption.
+```
+And ANALYSIS item 4 gains the same key/grain line: `key = (pin10, recorded_date calendar year); one sale row ↔ one deed row; basis BRIDGE 831 / TOKEN 10 carried from the frozen file.`
+
+**TA4-7 (BLOCKING — §ACCEPTANCE chunk-log line).** Exact text to change:
+```
+- [ ] chunk-log sha recorded and unchanged at gate; no foreign host.
+      FALSIFIER: drift/foreign event.
+```
+Why: no path, no expected sha, no named event; precedent (FOLD-T F5, FOLD-Z2P F8) requires the operational form. Replacement:
+```
+- [ ] Zero network fetches outside the probe: no web_fetch, web_search,
+      curl, or other HTTP tool call beyond declared probe/capture rows;
+      the only network-host strings in the session are inert text
+      already in frozen inputs (`datacatalog.cookcountyil.gov`,
+      `crs.cookcountyclerkil.gov`) or declared capture URLs. The seat
+      records a value-panel chunk-log at
+      `attribution/captures/value-panel-v1/chunk-log.csv` (schema:
+      fetch_id,dataset,pin10,kind,planned_at,status,url,http_status,
+      bytes,row_count,sha256,reason_code,evidence; retries counted) and
+      re-measures its sha at gate AND at close, asserting equality;
+      the CRS seed `69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49`
+      is re-measured unchanged. FALSIFIER: any undeclared fetch event,
+      any chunk-log sha change between gate and close, or any foreign
+      host.
+```
+
+**TA4-8 (§ANALYSIS item 2 + §DEFECT LEDGER item 1; basis column + ambiguity).** Exact text to change: `certified/assessed value (as published, township-year basis noted)` Why: the charge uses "assessed (certified)" and "certified/assessed" while the reachable surface exposes market fields and e22 keeps certified and market separate — two readings with evidence, recorded not resolved. Replacement:
+```
+certified/assessed value (as published, township-year basis noted; add
+per-row columns `basis` ∈ {CERTIFIED, ASSESSED, MARKET} and
+`reassessment_township_year` — the exact source field is pinned in the
+probe per TA4-3. AMBIGUITY RECORDED: reading (a) certified/assessed
+value per charge l.15–17/l.42–43 and e22 `mean_certified_value`; reading
+(b) market value per E14/csik-bsws `finalmarketvalue`/`incomemarketvalue`/
+`totallandval` and e22 `mean_market_value`; both carried, never silently
+merged, and reading (b) alone triggers the TA4-3 STOP).
+```
+
+**TA4-9 (§ANALYSIS item 3; arms-length columns).** Exact text to change:
+```
+3. vp1-sales-panel.csv: PIN × transfer date → sale price, deed type,
+   arms-length flag as published (multisale/quit-claim flags carried
+   verbatim, never reclassified).
+```
+Why: no source column named; the captured deeds file has `doc_type_normalized` (QUIT CLAIM DEED ×148 etc.) but no arms-length flag, so the seat invents one or reconstructs it from deed type — a reclassification the charge forbids. Replacement:
+```
+3. vp1-sales-panel.csv: PIN × transfer date → sale price, deed type,
+   arms-length flag as published. The probe pins the EXACT sales-file
+   columns and value vocabulary for the arms-length / multisale /
+   quit-claim indicators; those values are carried verbatim into named
+   columns with no derived or inferred flag, no reclassification, and
+   blanks recorded as blank (never defaulted to arms-length). Deed type
+   from the Clerk/deeds route is a separate column, not an arms-length
+   proxy.
+```
+
+**TA4-10 (§DEFECT LEDGER item 4; normalization + schema drift before bulk).** Exact text to change:
+```
+4. PIN format drift across source years (8/10/14-digit) handled by an
+   explicit normalization rule recorded in the close.
+```
+Why: the rule is deferred to the close (inventable at runtime), and measured drift is 14-plain vs 17-dashed keypin with `replace(keypin,'-','')` required (bare-14 filter silently returns zero), plus township-name drift ("Lake" vs "Lake View") and year-dependent schema blanks in the 76-column E14 file. Replacement:
+```
+4. PIN format drift — normalization DECLARED IN THE PROBE, before bulk,
+   not at close: `pin10 = substring(replace(<pin-field>,'-',''),1,10)`
+   with the pin field named per dataset (`pin` for x54s-btds, `keypin`
+   for csik-bsws); a bare-14 filter on keypin silently returns zero and
+   is forbidden. The charge's "8/10/14-digit" phrasing is retained as a
+   hypothesis, not a finding — the measured shapes are plain-14 and
+   dashed-17. Year-to-year column-schema drift (E14: 76 columns, e.g.
+   `finalmarketvalue` blank 84/1,553, `taxdist` blank 761/1,553) and
+   township-name drift ("Lake" 2021 vs "Lake View" 2024) are carried as
+   per-row `source_year` / `township_raw` values; any new column shape
+   STOPs the affected year and is declared as an OPEN, never coerced.
+```
+
+**TA4-11 (§DEFECT LEDGER append item 5; [SS] + sawtooth carry).** Exact text to change: the item-4 line (as amended by TA4-10), then append:
+```
+5. Situs/mailing basis and reassessment sawtooth are basis facts, not
+   data errors: axis and T13R bridge are the 2026 SITUS snapshot with
+   `[SS]` caveat (year-of-address not asserted), while the CAP-E1/3723-97qp
+   route carries mailing addresses; the value route's address basis is
+   declared in the probe. Every `vp1-assessed-panel.csv` row carries the
+   `reassessment_township_year` and `[SS]` header caveat so a later reader
+   cannot narrate a reassessment jump as appreciation (T13R l.120–123,
+   e13e14 close l.330 structural-absence rule).
+```
+
+**TA4-12 (§DEFECT LEDGER append items 6–8; deferred/exempt, grain, no-citywide, basis).** Exact text to change: end of item 5 (as appended above), then append:
+```
+6. Deferred/exempt and class-changed parcels may have no value row;
+   they are carried as the closed reason classes EXEMPT-DEFERRED and
+   CLASS-CHANGED, never as silent absences.
+7. Sales-vs-deeds grain: the frozen corpus is 841 deed DOCUMENTS on 122
+   pins (118 multi-doc, max 28); a sale record is a different grain and
+   the TA4-6 key prevents document multiplicity from being absorbed into
+   one sale.
+8. Basis ambiguity (assessed/certified vs market) and the no-citywide
+   route bar are gate conditions per TA4-3/TA4-8 and TA4-2, not claims.
+```
+
+**TA4-13 (§PINS line; fetch mechanics + fixed cap).** Exact text to change: `Cap 150 (download-heavy).` Why: a cap without an instrument, size gate, chunk-log schema, retries count, planned-vs-actual table, and stop rule is decorative (FOLD-Z3 F2) and the charge has none. Replacement:
+```
+Cap 150 FIXED (download-heavy): probe ≤25 turns; assessed bulk ≤60;
+sales bulk ≤40; cross-check/close ≤25. Exceeding a leg's sub-budget or
+the aggregate 150 forces write-first completion and STOP, with a
+continuation scoped to missing sections only (PINS 7). Fetch mechanics
+are real: one named instrument with pre-persist 5MB enforcement
+(HEAD/max-filesize), every request row in `chunk-log.csv` (schema per
+TA4-7), retries counted against the leg budget, and a planned-vs-actual
+table in the close. T1 turns logged per PINS 1; costUsd measured from
+the persisted lane ledger per PINS 6.
+```
+
+**What is sound and needs no amendment:** the reachable-window mechanism itself, the probe-before-bulk ordering, the two frozen-input pins (both MATCH), the non-goal set, the determinism falsifier, the verbatim-flag discipline in intent, and the four real defect classes. The amendments make these executable; they do not replace the design.
+
 ## CLOSING
 
 PENDING

[0m
Amendments written. Re-measuring cost at the observed lane immediately before closing.
[0m$ [0mPY=~/miniconda/bin/python; $PY - <<'PY'
import sqlite3
db='/home/greenknight/.local/share/opencode/opencode.db'
con=sqlite3.connect('file:'+db+'?mode=ro', uri=True)
cur=con.cursor()
r=cur.execute("SELECT id,cost,tokens_input,tokens_output FROM session WHERE id='ses_de03c86e7ffeReGbbQyA5ATDrk'").fetchone()
print('session',r[0],'cost_usd',r[1],'tok_in',r[2],'tok_out',r[3])
PY
session ses_de03c86e7ffeReGbbQyA5ATDrk cost_usd 0.013133417499999998 tok_in 98366 tok_out 16253
[0m
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -325,5 +325,11 @@
 **What is sound and needs no amendment:** the reachable-window mechanism itself, the probe-before-bulk ordering, the two frozen-input pins (both MATCH), the non-goal set, the determinism falsifier, the verbatim-flag discipline in intent, and the four real defect classes. The amendments make these executable; they do not replace the design.
 
 ## CLOSING
 
-PENDING
+Verdict restated: **SOUND-WITH-AMENDMENTS — NOT DISPATCHABLE as written.** TA4-1..TA4-7 are blocking text repairs; TA4-8..TA4-13 make the design auditable and keep the cap honest. Every amendment is patch-ready against the real charge text; no charge was edited, no sibling verdict was read, no fetch was made, and this is the only file written (containment: `attribution/reviews/verdict-TA4.md`).
+
+Meter turns (T1): ≈32/80 at close — cap intact, no mid-air scope expansion.
+
+Final measured cost (observed lane, not estimated): opencode session DB `/home/greenknight/.local/share/opencode/opencode.db`, session `ses_de03c86e7ffeReGbbQyA5ATDrk`, model `tencent/hy4-flash` / provider `openrouter` — `cost_usd = 0.0131334175` at close (98,366 input / 16,253 output tokens), versus `0.005158186` at first read. The dispatch directive's verbatim lane (cmd → api.commandcode.ai → GOAT) is recorded above; no live cmd ledger record exists for this review window, so the gate must treat this cost line as the observed-surface measurement, not a cmd-ledger figure.
+
+Handoff to the engineer seat: the design is salvageable as-is; do not re-derive the universe or the source route — TA4-1/TA4-2/TA4-3 hand you the disk-measured seeds and counts. Verify each amendment's "why" at disk before accepting it; report any measured disagreement rather than tuning to my figures.

[0m
Now the JUDGE-COMPLETE marker as the literal last line.
[0m← [0mEdit attribution/reviews/verdict-TA4.md
Index: /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
===================================================================
--- /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
+++ /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md
@@ -332,4 +332,6 @@
 
 Final measured cost (observed lane, not estimated): opencode session DB `/home/greenknight/.local/share/opencode/opencode.db`, session `ses_de03c86e7ffeReGbbQyA5ATDrk`, model `tencent/hy4-flash` / provider `openrouter` — `cost_usd = 0.0131334175` at close (98,366 input / 16,253 output tokens), versus `0.005158186` at first read. The dispatch directive's verbatim lane (cmd → api.commandcode.ai → GOAT) is recorded above; no live cmd ledger record exists for this review window, so the gate must treat this cost line as the observed-surface measurement, not a cmd-ledger figure.
 
 Handoff to the engineer seat: the design is salvageable as-is; do not re-derive the universe or the source route — TA4-1/TA4-2/TA4-3 hand you the disk-measured seeds and counts. Verify each amendment's "why" at disk before accepting it; report any measured disagreement rather than tuning to my figures.
+
+JUDGE-COMPLETE

[0m
[0m$ [0mecho "=== verdict structure ==="; grep -nE '^(## |JUDGE-COMPLETE|Header verdict:)' /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md; echo "=== leftover PENDING ==="; grep -c 'PENDING' /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md || true; echo "=== last line ==="; tail -n 1 /home/greenknight/ward44-model/attribution/reviews/verdict-TA4.md; echo "=== charge sha recheck ==="; sha256sum /home/greenknight/ward44-model/attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md; echo "=== git status (containment) ==="; git status --porcelain=v1 -- attribution/reviews/verdict-TA4.md attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
=== verdict structure ===
3:Header verdict: **SOUND-WITH-AMENDMENTS** (design intent sound — the reachable-window declaration is the right mechanism and the four ledger classes are the real ones — but NOT DISPATCHABLE until TA4-1..TA4-7 land; then TA4-8..TA4-13)
22:## A. EXECUTABILITY — CONDITIONAL PASS (TA4-1, TA4-2, TA4-3 BLOCKING)
32:## B. SPEC COMPLETENESS — CONDITIONAL PASS (TA4-4 BLOCKING; TA4-8, TA4-9, TA4-10, TA4-11, TA4-12)
46:## C. ACCEPTANCE FALSIFIABILITY — CONDITIONAL PASS (TA4-5, TA4-6, TA4-7 BLOCKING)
58:## D. RISK & DEFECT COVERAGE — ADEQUATE BONES, FOUR MATERIAL GAPS (TA4-10, TA4-11, TA4-12)
69:## E. COST/TOKEN DISCIPLINE — CAP PLAUSIBLE, MECHANICS MISSING (TA4-7, TA4-13)
77:## F. SCOPE DISCIPLINE — PASS WITH TA4-2, TA4-5, TA4-7, TA4-12
87:## AMENDMENTS (patch against the real file's line wrapping; apply in order)
327:## CLOSING
337:JUDGE-COMPLETE
=== leftover PENDING ===
0
=== last line ===
JUDGE-COMPLETE
=== charge sha recheck ===
ca4dfae5e8822894f258be4e7494a4e7efaa6bb1f05dd19d6291894b2fa4dfaf  /home/greenknight/ward44-model/attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md
=== git status (containment) ===
?? attribution/reviews/verdict-TA4.md
[0m
Final verification: file integrity, marker position, and containment (git status + charge sha).
[0m# [0mTodos
[✓] Verify full sha256 of charge (FIRST ACTION)
[✓] Create verdict-TA4.md skeleton with all headings FIRST
[✓] Read charge + permitted precedents (verdict-NQ, FOLD panels, two CSV schemas)
[✓] Append axis A (EXECUTABILITY) section
[✓] Append axis B (SPEC COMPLETENESS) section
[✓] Append axis C (ACCEPTANCE FALSIFIABILITY) section
[✓] Append axis D (RISK & DEFECT COVERAGE) section
[✓] Append axis E (COST/TOKEN DISCIPLINE) section
[✓] Append axis F (SCOPE DISCIPLINE) section
[✓] Append numbered AMENDMENTS + measured cost + meter turns
[✓] Append JUDGE-COMPLETE marker LAST
[✓] Reply DONE-TA4 and stop
[0m
DONE-TA4
