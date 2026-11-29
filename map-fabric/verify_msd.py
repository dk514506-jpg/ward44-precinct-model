import csv
import json
import os
import collections
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'map-fabric')
checks = []


def check(name, condition, detail=''):
    checks.append((name, bool(condition), detail))


master = list(csv.DictReader(open(os.path.join(OUT, 'parcel-master.csv'))))
register = list(csv.DictReader(open(os.path.join(OUT, 'pin10-collision-register.csv'))))
unknown = list(csv.DictReader(open(os.path.join(OUT, 'unknown-by-band-source.csv'))))
detail = list(csv.DictReader(open(os.path.join(OUT, 'violations-join-detail-2020p.csv'))))
unmatched = list(csv.DictReader(open(os.path.join(OUT, 'violations-unmatched-2020p.csv'))))
stage = list(csv.DictReader(open(os.path.join(ROOT, 'tables/w44_parcels_stage8.csv'))))
classes = {r['code']: r['bucket'] for r in csv.DictReader(open(os.path.join(ROOT, 'tables/class_translation.csv')))}
audit = json.load(open(os.path.join(OUT, 'build-msd-log.json')))

check('master 5230 rows', len(master) == 5230, len(master))
check('poly_id unique', len(set(r['poly_id'] for r in master)) == 5230)
check('pid set equals stage8', set(r['pid'] for r in master) == set(r['pid'] for r in stage))
check('precinct join 100pct', all(r['ward_precinct'].startswith('44') for r in master))
check('collision register 49', len(register) == 49)
check('excess polygons 93', sum(int(r['excess_polygons']) for r in register) == 93)
check('dup flags consistent', sum(int(r['pin10_dup']) for r in master) == sum(int(r['n_polygons']) for r in register))
check('band/source always present', all(r['unit_band'] and r['band_source'] for r in master))
check('legal bands', set(r['unit_band'] for r in master) <= {'single family', 'duplex', 'three-flat', '4-6', '7-12', '13-30', '31-50', '51+', 'UNKNOWN'})
check('legal sources', set(r['band_source'] for r in master) <= {'count', 'class', 'footprint-inferred', 'UNKNOWN'})
check('class codes in dictionary', set(r['class_code'] for r in master) <= set(classes))
check('unknown table sums 5230', sum(int(r['n_rows']) for r in unknown) == 5230)
check('unit count census 4029/157/1044', audit['unit_count_status'] == {'zero': 4029, 'blank': 157, 'positive': 1044})
check('assessment unknown 395', sum(int(r['assessment_unknown']) for r in master) == 395)
check('vintage stamped on all inferred', all('syp8-uezg' in r['footprint_vintage'] for r in master if r['footprint_inferred'] == '1'))
check('e15 rows 8713 / geocoded 8710', audit['e15_rows'] == 8713 and audit['e15_geocoded'] == 8710)
check('2020 slice 539 / 191 fine', audit['e15_2020p_rows'] == 539 and audit['e15_2020p_nonzero_fine'] == 191)
check('join detail 539 ids', len(detail) == 539)
check('join methods 211/227/101', audit['violation_join_methods'] == {'address': 211, 'pip': 227, 'unmatched': 101})
check('unmatched list 101', len(unmatched) == 101)
matched_fine = round(sum(float(r['fine_total']) for r in detail if r['join_method'] != 'unmatched'), 2)
master_fine = round(sum(float(r['fine_total']) for r in master), 2)
check('fine reconciles', matched_fine == master_fine == 324130.0, f'{matched_fine} / {master_fine}')
check('count reconciles', sum(int(r['viol_count_2020p']) for r in master) == 438)
check('bbox audit 0 out', audit['n4_bbox']['out_of_bbox'] == 0 and audit['b1_bbox']['out_of_bbox'] == 0)
check('stream counts 5230/6917/767', [audit['n4_stream_features'], audit['b1_stream_features'], audit['streets_stream_features']] == [5230, 6917, 767])
check('nearest street coverage 100pct', all(r['nearest_street'] for r in master))
plates = sorted(os.listdir(os.path.join(OUT, 'exports/plates')))
check('five plates', len(plates) == 5, plates)
check('plates 3600x2400 at 200dpi', all(Image.open(os.path.join(OUT, 'exports/plates', p)).size == (3600, 2400) for p in plates))
check('open-case semantics', sum(int(r['open_case']) for r in detail) == 432)
check('no band without a rule id', all(r['band_rule'] for r in master))

for name, ok, extra in checks:
    print(('PASS ' if ok else 'FAIL ') + name + (('  ' + str(extra)) if extra else ''))
print(f"\n{sum(1 for _, ok, _ in checks if ok)}/{len(checks)} checks passed")
raise SystemExit(0 if all(ok for _, ok, _ in checks) else 1)
