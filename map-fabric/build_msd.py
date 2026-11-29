import csv
import json
import os
import re
import sqlite3
import collections
import datetime
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection, LineCollection
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from shapely.geometry import shape, Point
from shapely.strtree import STRtree
from shapely.ops import transform
from pyproj import Transformer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'map-fabric')
PLATES = os.path.join(OUT, 'exports', 'plates')
N4 = os.path.join(ROOT, 'attribution/captures/parcel-geometry-v1/n4-parcels-ward44.geojson')
B1 = os.path.join(ROOT, 'attribution/captures/building-footprints-v1/b1-footprints-ward44.geojson')
STREETS = os.path.join(OUT, 'streets-v1/streets.geojson')
STAGE8 = os.path.join(ROOT, 'tables/w44_parcels_stage8.csv')
E15 = os.path.join(ROOT, 'attribution/captures/e15-ordinance-violations-ward44.csv')
ADDR = os.path.join(ROOT, 'attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv')
INST = os.path.join(ROOT, 'tables/w44_institutions.csv')
CLASSES = os.path.join(ROOT, 'tables/class_translation.csv')
SCHOOLS = os.path.join(ROOT, 'raw/stage-8/P4-cps-schools-ward.csv')
DEEDS = [
    os.path.join(ROOT, 'attribution/captures/crs-deeds-corridor-baseline-v1/deeds-parcels-corridor-baseline.csv'),
    os.path.join(ROOT, 'attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv'),
]
BBOX = (-87.668216, 41.931295, -87.628660, 41.956046)
BANDS = ['single family', 'duplex', 'three-flat', '4-6', '7-12', '13-30', '31-50', '51+', 'UNKNOWN']
BAND_COLORS = {
    'single family': '#4e79a7', 'duplex': '#59a14f', 'three-flat': '#f28e2b',
    '4-6': '#e15759', '7-12': '#76b7b2', '13-30': '#b07aa1',
    '31-50': '#ff9da7', '51+': '#9c755f', 'UNKNOWN': '#bdbdbd',
}
OPEN_DISP = {'non-suit', 'default', '', 'continuance'}
SUFFIX = {
    'STREET': 'ST', 'AVENUE': 'AVE', 'PARKWAY': 'PKWY', 'BOULEVARD': 'BLVD',
    'DRIVE': 'DR', 'ROAD': 'RD', 'LANE': 'LN', 'COURT': 'CT', 'PLACE': 'PL',
    'TERRACE': 'TER', 'CIRCLE': 'CIR', 'HIGHWAY': 'HWY', 'ALLEY': 'ALY',
    'SQUARE': 'SQ', 'EXPRESSWAY': 'EXPY',
}
FOOTPRINT_VINTAGE = 'syp8-uezg ~2015; height column ABSENT'


def stream_geojson_features(path, chunk=65536):
    with open(path, encoding='utf-8') as fh:
        prefix = ''
        while True:
            piece = fh.read(chunk)
            if not piece:
                return
            prefix += piece
            pos = prefix.find('"features"')
            if pos >= 0:
                rest = prefix[pos:]
                break
        open_pos = rest.find('[')
        buf = rest[open_pos + 1:]
        depth = 0
        in_str = False
        esc = False
        start = None
        i = 0
        while True:
            if i >= len(buf):
                more = fh.read(chunk)
                if not more:
                    break
                if start is not None:
                    shift = start
                    i -= shift
                    buf = buf[shift:] + more
                    start = 0
                else:
                    buf = buf[i:] + more
                    i = 0
            ch = buf[i]
            if in_str:
                if esc:
                    esc = False
                elif ch == '\\':
                    esc = True
                elif ch == '"':
                    in_str = False
            else:
                if ch == '"':
                    in_str = True
                elif ch == '{':
                    if depth == 0:
                        start = i
                    depth += 1
                elif ch == '}':
                    depth -= 1
                    if depth == 0 and start is not None:
                        yield json.loads(buf[start:i + 1])
                        start = None
                elif ch == ']' and depth == 0:
                    break
            i += 1


def read_csv(path):
    with open(path, newline='', encoding='utf-8-sig') as fh:
        return list(csv.DictReader(fh))


def write_csv(path, rows, fields):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', newline='', encoding='utf-8') as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def norm_addr(value):
    text = (value or '').upper().strip()
    text = re.sub(r'[^A-Z0-9 ]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return ' '.join(SUFFIX.get(tok, tok) for tok in text.split())


def norm_name(value):
    return re.sub(r'[^A-Z0-9]', '', (value or '').upper())


def count_to_band(value):
    n = int(value)
    if n <= 1:
        return 'single family'
    if n == 2:
        return 'duplex'
    if n == 3:
        return 'three-flat'
    if n <= 6:
        return '4-6'
    if n <= 12:
        return '7-12'
    if n <= 30:
        return '13-30'
    if n <= 50:
        return '31-50'
    return '51+'


def stories_to_band(value):
    if value is None:
        return None
    n = int(value)
    if n < 1:
        return None
    if n == 1:
        return 'single family'
    if n == 2:
        return 'duplex'
    if n == 3:
        return 'three-flat'
    if n <= 6:
        return '4-6'
    return 'UNKNOWN'


def parse_money(value):
    if not value:
        return None
    m = re.search(r'-?\d[\d,]*\.?\d*', value.replace('$', ''))
    if not m:
        return None
    try:
        return float(m.group(0).replace(',', ''))
    except ValueError:
        return None


def parse_date(value):
    try:
        return datetime.datetime.strptime((value or '').strip(), '%m/%d/%Y')
    except ValueError:
        return None


def coordinate_audit(features, bbox):
    west, south, east, north = bbox
    outside = 0
    total = 0

    def walk(coords):
        nonlocal outside, total
        if coords and isinstance(coords[0], (int, float)):
            lon, lat = coords[0], coords[1]
            total += 1
            if not (west <= lon <= east and south <= lat <= north):
                outside += 1
        else:
            for item in coords:
                walk(item)

    for feature in features:
        walk(feature['geometry']['coordinates'])
    return {'coordinates': total, 'out_of_bbox': outside}


def build():
    audit = {}
    classes = read_csv(CLASSES)
    bucket = {row['code']: row['bucket'] for row in classes}
    ambiguous = {row['code']: row['ambiguous'].strip().upper() == 'YES' for row in classes}
    assert len(classes) == 54
    assert len(set(bucket.values())) == 8

    stage = read_csv(STAGE8)
    stage_by_pid = {row['pid']: row for row in stage}
    assert len(stage) == 5230

    n4 = list(stream_geojson_features(N4))
    b1 = list(stream_geojson_features(B1))
    streets = list(stream_geojson_features(STREETS))
    assert len(n4) == 5230
    assert len(b1) == 6917
    assert len(streets) == 767
    audit['n4_stream_features'] = len(n4)
    audit['b1_stream_features'] = len(b1)
    audit['streets_stream_features'] = len(streets)
    audit['n4_bbox'] = coordinate_audit(n4, BBOX)
    audit['b1_bbox'] = coordinate_audit(b1, BBOX)
    assert audit['n4_bbox']['out_of_bbox'] == 0
    assert audit['b1_bbox']['out_of_bbox'] == 0

    n4_by_pid = {str(feature['properties']['pid']): feature for feature in n4}
    assert set(stage_by_pid) == set(n4_by_pid)
    for pid, row in stage_by_pid.items():
        assert row['pin14'] == n4_by_pid[pid]['properties']['pin14']

    stories_by_pin = collections.defaultdict(list)
    footprint_area_by_pin = collections.defaultdict(float)
    footprint_count_by_pin = collections.Counter()
    for feature in b1:
        props = feature['properties']
        pin = str(props.get('cent_pin10') or '').strip()
        if not pin:
            continue
        try:
            stories = int(str(props.get('stories') or '0').strip())
        except ValueError:
            stories = 0
        if stories > 0:
            stories_by_pin[pin].append(stories)
        footprint_count_by_pin[pin] += 1
        try:
            footprint_area_by_pin[pin] += float(props.get('area_m2') or 0)
        except ValueError:
            pass
    max_stories = {pin: max(values) for pin, values in stories_by_pin.items()}
    audit['b1_pins_with_stories'] = len(max_stories)
    audit['b1_footprints_with_stories'] = sum(len(v) for v in stories_by_pin.values())

    addresses = read_csv(ADDR)
    addr_index = collections.defaultdict(set)
    for row in addresses:
        key = norm_addr(row['property_address'])
        if key:
            addr_index[key].add(row['pin10'])
    audit['assessor_address_rows'] = len(addresses)
    audit['distinct_normalized_addresses'] = len(addr_index)

    institutions = read_csv(INST)
    cps_row = next(row for row in institutions if row['org'].startswith('CPS:'))
    school_names = [part.strip() for part in cps_row['org'].split(':', 1)[1].split('/')]
    school_evidence = {}
    school_address_rows = read_csv(SCHOOLS)
    for row in school_address_rows:
        key = norm_addr(row['address'])
        matched = None
        for name in school_names:
            if norm_name(row['short_name']) == norm_name(name) or norm_name(name).startswith(norm_name(row['short_name'])):
                matched = name
                break
        if not matched:
            continue
        for pin in sorted(addr_index.get(key, set())):
            school_evidence[pin] = f"institution='{matched}'; school_address='{row['address']}'; assessor_norm='{key}'"
    audit['cps_names_from_institution_graph'] = school_names
    audit['cps_address_rows_on_disk'] = len(school_address_rows)
    audit['school_matched_pin10'] = len(school_evidence)

    deed_value = {}
    deed_count = collections.Counter()
    for path in DEEDS:
        for row in read_csv(path):
            pin = row['pin10']
            if not pin:
                continue
            deed_count[pin] += 1
            value = parse_money(row['consideration'])
            date = parse_date(row['recorded_date'])
            if value is None:
                continue
            prior = deed_value.get(pin)
            if prior is None or (date is not None and (prior[1] is None or date > prior[1])):
                deed_value[pin] = (value, date, os.path.basename(path))
    audit['deed_pins_with_consideration'] = len(deed_value)

    violations = read_csv(E15)
    assert len(violations) == 8713
    geocoded = sum(1 for row in violations if row['latitude'].strip() and row['longitude'].strip())
    assert geocoded == 8710
    audit['e15_rows'] = len(violations)
    audit['e15_geocoded'] = geocoded
    slice_2020 = [row for row in violations if row['violation_date'][:10] >= '2020-01-01']
    assert len(slice_2020) == 539
    nonzero_fine = sum(1 for row in slice_2020 if (parse_money(row['imposed_fine']) or 0) > 0 or (parse_money(row['admin_costs']) or 0) > 0)
    assert nonzero_fine == 191
    audit['e15_2020p_rows'] = len(slice_2020)
    audit['e15_2020p_nonzero_fine'] = nonzero_fine

    polygons = [shape(feature['geometry']) for feature in n4]
    poly_ids = [feature['properties']['poly_id'] for feature in n4]
    pin_of_poly = [feature['properties']['pin10'] for feature in n4]
    area_of_poly = [float(feature['properties'].get('area_m2') or 0) for feature in n4]
    polygon_tree = STRtree(polygons)

    violation_detail = []
    violation_agg = collections.defaultdict(lambda: {'count': 0, 'fine': 0.0, 'open': 0, 'methods': set()})
    join_counts = collections.Counter()
    pip_collisions = 0
    for row in slice_2020:
        candidates = addr_index.get(norm_addr(row['address']), set())
        method = 'unmatched'
        matched_pin = ''
        matched_poly = ''
        if len(candidates) == 1:
            method = 'address'
            matched_pin = next(iter(candidates))
        elif len(candidates) > 1 and row['latitude'].strip() and row['longitude'].strip():
            point = Point(float(row['longitude']), float(row['latitude']))
            hits = [int(i) for i in polygon_tree.query(point) if polygons[int(i)].contains(point) or polygons[int(i)].touches(point)]
            if hits:
                chosen = min(hits, key=lambda i: area_of_poly[i])
                method = 'pip'
                matched_pin = pin_of_poly[chosen]
                matched_poly = poly_ids[chosen]
                if len(hits) > 1:
                    pip_collisions += 1
        elif row['latitude'].strip() and row['longitude'].strip():
            point = Point(float(row['longitude']), float(row['latitude']))
            hits = [int(i) for i in polygon_tree.query(point) if polygons[int(i)].contains(point) or polygons[int(i)].touches(point)]
            if hits:
                chosen = min(hits, key=lambda i: area_of_poly[i])
                method = 'pip'
                matched_pin = pin_of_poly[chosen]
                matched_poly = poly_ids[chosen]
        join_counts[method] += 1
        imposed = parse_money(row['imposed_fine']) or 0.0
        admin = parse_money(row['admin_costs']) or 0.0
        disposition = row['case_disposition'].strip().lower()
        open_case = 1 if disposition in OPEN_DISP else 0
        violation_detail.append({
            'id': row['id'], 'docket_number': row['docket_number'], 'address': row['address'],
            'violation_date': row['violation_date'][:10], 'case_disposition': row['case_disposition'],
            'imposed_fine': imposed, 'admin_costs': admin, 'fine_total': imposed + admin,
            'open_case': open_case, 'join_method': method, 'matched_pin10': matched_pin,
            'matched_poly_id': matched_poly, 'address_candidates': len(candidates),
        })
        if matched_pin:
            agg = violation_agg[matched_pin]
            agg['count'] += 1
            agg['fine'] += imposed + admin
            agg['open'] = max(agg['open'], open_case)
            agg['methods'].add(method)
    audit['violation_join_methods'] = dict(join_counts)
    audit['violation_pip_collisions'] = pip_collisions
    audit['violation_matched_rows'] = join_counts['address'] + join_counts['pip']
    audit['violation_unmatched_rows'] = join_counts['unmatched']

    transformer = Transformer.from_crs('EPSG:4326', 'EPSG:32616', always_xy=True)
    to_metres = lambda x, y: transformer.transform(x, y)
    street_geoms = [transform(to_metres, shape(feature['geometry'])) for feature in streets]
    street_props = [feature['properties'] for feature in streets]
    street_tree = STRtree(street_geoms)
    nearest_name = []
    nearest_type = []
    nearest_dist = []
    for polygon in polygons:
        projected = transform(to_metres, polygon)
        nearest = int(list(street_tree.query_nearest(projected))[0])
        nearest_name.append(str(street_props[nearest].get('street_nam') or ''))
        nearest_type.append(str(street_props[nearest].get('street_typ') or ''))
        nearest_dist.append(round(projected.distance(street_geoms[nearest]), 1))

    columns = [
        'poly_id', 'pin10', 'pin14', 'pid', 'ward_precinct', 'parceltype', 'parceltype_meaning',
        'class_code', 'class_source_field', 'class_bucket', 'class_ambiguous', 'class_field_collision',
        'unit_count', 'unit_count_status', 'unit_band', 'band_source', 'band_rule', 'signal_collision',
        'footprint_n', 'footprint_area_m2_sum', 'footprint_stories_max', 'footprint_vintage', 'footprint_inferred',
        'business', 'school', 'school_evidence', 'condominium', 'institutional', 'special_flag',
        'assessed_value', 'assessment_unknown', 'value_per_m2', 'deed_consideration', 'deed_coverage',
        'viol_count_2020p', 'fine_total', 'viol_fine_total_2020p', 'open_case', 'viol_open_case', 'join_method',
        'nearest_street', 'nearest_street_type', 'nearest_street_distance_m',
        'area_m2', 'n_parts', 'geometry_valid', 'pin10_dup',
    ]
    master = []
    pin_polygons = collections.defaultdict(list)
    band_source_counts = collections.Counter()
    unit_status_counts = collections.Counter()
    parceltype_cross = collections.Counter()
    for i, feature in enumerate(n4):
        props = feature['properties']
        pid = str(props['pid'])
        row = stage_by_pid[pid]
        r6 = row['r6_class'].strip()
        property_class = row['property_class'].strip()
        class_source = 'r6_class' if r6 else 'property_class'
        code = r6 or property_class
        bkt = bucket.get(code, 'special_unclear')
        amb = ambiguous.get(code, False)
        class_collision = 1 if r6 and property_class and r6 != property_class else 0
        uc_raw = row['unit_count'].strip()
        uc = float(uc_raw) if uc_raw else None
        uc_status = 'blank' if uc_raw == '' else ('zero' if uc == 0 else 'positive')
        pin = props['pin10']
        st = max_stories.get(pin)
        inferred = 0
        vintage = ''
        if uc is not None and uc > 0:
            band = count_to_band(uc)
            source = 'count'
            rule = 'R3.1-count'
        elif amb:
            band = 'UNKNOWN'
            source = 'class'
            rule = 'R3.2-ambiguous-class'
        elif bkt == 'single_family':
            band = 'single family'
            source = 'class'
            rule = 'R2-single_family'
        elif bkt in ('flat_2_6', 'multifamily_7plus'):
            if st:
                band = stories_to_band(st) or 'UNKNOWN'
                if band == 'UNKNOWN':
                    source = 'UNKNOWN'
                    rule = 'R3.3-stories-unresolved'
                else:
                    source = 'footprint-inferred'
                    rule = 'R3.3-stories'
                    inferred = 1
                    vintage = FOOTPRINT_VINTAGE
            else:
                band = 'UNKNOWN'
                source = 'UNKNOWN'
                rule = 'R2-needs-count-no-signal'
        else:
            band = 'UNKNOWN'
            source = 'class'
            rule = 'R2-designation-or-special'
        collision_parts = []
        if uc is not None and uc > 0:
            band_from_count = count_to_band(uc)
            if bkt == 'single_family' and band_from_count != 'single family':
                collision_parts.append('count-vs-class:single_family')
            elif bkt in ('flat_2_6', 'multifamily_7plus', 'condominium', 'commercial_mixed', 'institutional_exempt', 'vacant_special', 'special_unclear'):
                collision_parts.append('count-vs-class:' + bkt)
        if r6 and property_class and r6 != property_class:
            collision_parts.append('class-field:r6!=property_class')
        assessed = row['assessed_value'].strip()
        assessment_unknown = 1 if (assessed == '' or float(assessed or 0) == 0) else 0
        agg = violation_agg.get(pin)
        if agg and agg['count']:
            methods = agg['methods']
            if len(methods) > 1:
                join_method = 'mixed(address+pip)'
            elif 'address' in methods:
                join_method = 'address'
            else:
                join_method = 'pip'
            viol_count = agg['count']
            fine_total = round(agg['fine'], 2)
            open_case = agg['open']
        else:
            join_method = 'none'
            viol_count = 0
            fine_total = 0.0
            open_case = 0
        evidence = school_evidence.get(pin, '')
        record = {
            'poly_id': props['poly_id'], 'pin10': pin, 'pin14': props['pin14'], 'pid': pid,
            'ward_precinct': props['ward_precinct'], 'parceltype': row['parceltype'],
            'parceltype_meaning': 'UNVERIFIED-NO-N4-TABLE', 'class_code': code,
            'class_source_field': class_source, 'class_bucket': bkt,
            'class_ambiguous': 1 if amb else 0, 'class_field_collision': class_collision,
            'unit_count': uc_raw, 'unit_count_status': uc_status, 'unit_band': band,
            'band_source': source, 'band_rule': rule, 'signal_collision': '|'.join(collision_parts),
            'footprint_n': footprint_count_by_pin.get(pin, 0),
            'footprint_area_m2_sum': round(footprint_area_by_pin.get(pin, 0.0), 3),
            'footprint_stories_max': st or 0, 'footprint_vintage': vintage, 'footprint_inferred': inferred,
            'business': 1 if bkt == 'commercial_mixed' else 0,
            'school': 1 if evidence else 0, 'school_evidence': evidence,
            'condominium': 1 if bkt == 'condominium' else 0,
            'institutional': 1 if bkt == 'institutional_exempt' else 0,
            'special_flag': 1 if bkt in ('vacant_special', 'special_unclear') else 0,
            'assessed_value': assessed, 'assessment_unknown': assessment_unknown,
            'value_per_m2': row['value_per_m2'],
            'deed_consideration': round(deed_value[pin][0], 2) if pin in deed_value else '',
            'deed_coverage': 1 if pin in deed_value else 0,
            'viol_count_2020p': viol_count, 'fine_total': fine_total,
            'viol_fine_total_2020p': fine_total, 'open_case': open_case,
            'viol_open_case': open_case, 'join_method': join_method,
            'nearest_street': nearest_name[i], 'nearest_street_type': nearest_type[i],
            'nearest_street_distance_m': nearest_dist[i],
            'area_m2': props['area_m2'], 'n_parts': props['n_parts'], 'geometry_valid': 1, 'pin10_dup': 0,
        }
        master.append(record)
        pin_polygons[pin].append(record)
        band_source_counts[(band, source)] += 1
        unit_status_counts[uc_status] += 1
        parceltype_cross[(row['parceltype'], bkt)] += 1
    assert len(master) == 5230
    assert len(set(record['poly_id'] for record in master)) == 5230

    collision_register = []
    for pin, records in sorted(pin_polygons.items()):
        if len(records) <= 1:
            continue
        for record in records:
            record['pin10_dup'] = 1
        collision_register.append({
            'pin10': pin, 'n_polygons': len(records), 'excess_polygons': len(records) - 1,
            'poly_ids': '|'.join(r['poly_id'] for r in records),
            'precincts': '|'.join(sorted(set(str(r['ward_precinct']) for r in records))),
            'unit_counts': '|'.join(r['unit_count'] for r in records),
            'bands': '|'.join(r['unit_band'] for r in records),
            'class_codes': '|'.join(r['class_code'] for r in records),
            'areas_m2': '|'.join(str(r['area_m2']) for r in records),
        })
    audit['duplicate_pin10'] = len(collision_register)
    audit['excess_polygons'] = sum(row['excess_polygons'] for row in collision_register)
    assert len(collision_register) == 49
    assert audit['excess_polygons'] == 93

    write_csv(os.path.join(OUT, 'parcel-master.csv'), master, columns)
    write_csv(os.path.join(OUT, 'pin10-collision-register.csv'), collision_register,
              ['pin10', 'n_polygons', 'excess_polygons', 'poly_ids', 'precincts', 'unit_counts', 'bands', 'class_codes', 'areas_m2'])
    unknown_rows = [{'unit_band': band, 'band_source': source, 'n_rows': count}
                    for (band, source), count in sorted(band_source_counts.items())]
    write_csv(os.path.join(OUT, 'unknown-by-band-source.csv'), unknown_rows, ['unit_band', 'band_source', 'n_rows'])
    write_csv(os.path.join(OUT, 'unit-count-census.csv'),
              [{'unit_count_status': status, 'n_rows': count} for status, count in sorted(unit_status_counts.items())],
              ['unit_count_status', 'n_rows'])
    write_csv(os.path.join(OUT, 'violations-join-detail-2020p.csv'), violation_detail,
              ['id', 'docket_number', 'address', 'violation_date', 'case_disposition', 'imposed_fine',
               'admin_costs', 'fine_total', 'open_case', 'join_method', 'matched_pin10', 'matched_poly_id', 'address_candidates'])
    unmatched = [row for row in violation_detail if row['join_method'] == 'unmatched']
    write_csv(os.path.join(OUT, 'violations-unmatched-2020p.csv'), unmatched,
              ['id', 'docket_number', 'address', 'violation_date', 'case_disposition', 'join_method', 'address_candidates'])
    write_csv(os.path.join(OUT, 'parceltype-cross-tab.csv'),
              [{'parceltype': code, 'class_bucket': bkt, 'n_rows': count} for (code, bkt), count in sorted(parceltype_cross.items())],
              ['parceltype', 'class_bucket', 'n_rows'])
    audit['parceltype_cross'] = {str(k): v for k, v in sorted(parceltype_cross.items())}
    audit['band_source_counts'] = {f'{k[0]}|{k[1]}': v for k, v in sorted(band_source_counts.items())}
    audit['unit_count_status'] = dict(unit_status_counts)
    audit['assessment_unknown'] = sum(row['assessment_unknown'] for row in master)
    audit['designation_counts'] = {
        'business': sum(row['business'] for row in master),
        'school': sum(row['school'] for row in master),
        'condominium': sum(row['condominium'] for row in master),
        'institutional': sum(row['institutional'] for row in master),
    }
    audit['footprint_inferred_bands'] = sum(row['footprint_inferred'] for row in master)
    audit['signal_collision_rows'] = sum(1 for row in master if row['signal_collision'])
    audit['class_field_collision_rows'] = sum(row['class_field_collision'] for row in master)
    audit['precinct_join_rate'] = sum(1 for row in master if str(row['ward_precinct']).startswith('440')) / len(master)
    audit['deed_coverage'] = sum(row['deed_coverage'] for row in master)
    audit['nearest_street_coverage'] = sum(1 for row in master if row['nearest_street']) / len(master)
    return master, polygons, audit


def render_plates(master, polygons, audit):
    os.makedirs(PLATES, exist_ok=True)
    west, south, east, north = BBOX
    segs = []
    seg_index = []
    for i, polygon in enumerate(polygons):
        parts = polygon.geoms if hasattr(polygon, 'geoms') else [polygon]
        for part in parts:
            segs.append(np.array(part.exterior.coords)[:, :2])
            seg_index.append(i)
    street_segs = []
    for feature in stream_geojson_features(STREETS):
        for line in shape(feature['geometry']).geoms:
            street_segs.append(np.array(line.coords)[:, :2])

    assessed = [float(row['assessed_value']) if row['assessed_value'] else 0.0 for row in master]
    positive = sorted(value for value, row in zip(assessed, master) if not row['assessment_unknown'] and value > 0)
    bins = [positive[int(len(positive) * k / 5)] for k in range(1, 5)] if positive else []
    assess_colors = ['#c6dbef', '#9ecae1', '#6baed6', '#3182bd', '#08519c']
    viol_colors = ['#e8e8e8', '#fee08b', '#fdae61', '#d7191c']
    designation_colors = {'business': '#ff7f0e', 'school': '#d62728', 'condominium': '#9467bd', 'institutional': '#2ca02c'}

    def draw(path, face_colors, title, subtitle, legend_handles, extra=None):
        fig, ax = plt.subplots(figsize=(18, 12), dpi=200)
        fig.patch.set_facecolor('white')
        ax.set_facecolor('#f7f7f7')
        pc = PolyCollection(segs, facecolors=[face_colors[i] for i in seg_index], edgecolors='none')
        ax.add_collection(pc)
        lc = LineCollection(street_segs, colors='#4d4d4d', linewidths=0.35, alpha=0.75)
        ax.add_collection(lc)
        ax.set_xlim(west - 0.0015, east + 0.0015)
        ax.set_ylim(south - 0.0015, north + 0.0015)
        ax.set_aspect('equal', adjustable='box')
        ax.axis('off')
        ax.set_title(title, fontsize=20, fontweight='bold', pad=14)
        ax.text(0.005, 0.012, subtitle, transform=ax.transAxes, fontsize=10, color='#333333',
                bbox=dict(facecolor='white', edgecolor='none', alpha=0.85, pad=4))
        if extra:
            extra(ax)
        ax.legend(handles=legend_handles, loc='upper left', bbox_to_anchor=(0.005, 0.97), fontsize=10,
                  framealpha=0.9, ncol=2)
        fig.savefig(path, dpi=200, facecolor='white')
        plt.close(fig)

    band_faces = [BAND_COLORS[row['unit_band']] for row in master]
    draw(os.path.join(PLATES, 'plate-unit-band.png'), band_faces,
         'Ward 44 — parcel unit bands',
         f"5,230 polygons | UNKNOWN band {sum(1 for r in master if r['unit_band']=='UNKNOWN'):,} | streets S1 pr57-gg9e | EPSG:4326, display extent padded bbox",
         [Patch(facecolor=BAND_COLORS[b], label=b) for b in BANDS])

    def assessment_face(row):
        if row['assessment_unknown']:
            return '#bdbdbd'
        value = float(row['assessed_value']) if row['assessed_value'] else 0.0
        for k, cut in enumerate(bins):
            if value <= cut:
                return assess_colors[k]
        return assess_colors[-1]

    assess_faces = [assessment_face(row) for row in master]
    draw(os.path.join(PLATES, 'plate-assessment.png'), assess_faces,
         'Ward 44 — tax assessment overlay',
         f"assessed_value quintiles | {audit['assessment_unknown']} assessment-UNKNOWN (gray, never imputed) | stage8 baseline",
         [Patch(facecolor=c, label=f'<= {int(cut):,}' if idx < len(bins) else f'> {int(bins[-1]):,}')
          for idx, (c, cut) in enumerate(zip(assess_colors, bins + [float('inf')]))]
         + [Patch(facecolor='#bdbdbd', label='UNKNOWN')])

    def violation_face(row):
        count = row['viol_count_2020p']
        return viol_colors[0] if count == 0 else (viol_colors[1] if count == 1 else (viol_colors[2] if count == 2 else viol_colors[3]))

    viol_faces = [violation_face(row) for row in master]
    draw(os.path.join(PLATES, 'plate-violations-2020p.png'), viol_faces,
         'Ward 44 — building-code violations since 2020-01-01',
         f"539 source rows | {audit['violation_join_methods']['address']} address / {audit['violation_join_methods']['pip']} point-in-polygon / {audit['violation_unmatched_rows']} unmatched | 191 nonzero-fine rows",
         [Patch(facecolor=viol_colors[0], label='0 violations'), Patch(facecolor=viol_colors[1], label='1'),
          Patch(facecolor=viol_colors[2], label='2'), Patch(facecolor=viol_colors[3], label='3+')])

    def designation_face(row):
        for key in ('business', 'school', 'condominium', 'institutional'):
            if row[key]:
                return designation_colors[key]
        return '#dfe6f0'

    desig_faces = [designation_face(row) for row in master]
    draw(os.path.join(PLATES, 'plate-designations.png'), desig_faces,
         'Ward 44 — designation overlays',
         f"business {audit['designation_counts']['business']:,} (dictionary bucket only) | condominium {audit['designation_counts']['condominium']:,} | institutional {audit['designation_counts']['institutional']:,} | school {audit['designation_counts']['school']} (address+name match)",
         [Patch(facecolor=designation_colors[k], label=k) for k in ('business', 'school', 'condominium', 'institutional')]
         + [Patch(facecolor='#dfe6f0', label='unflagged')])

    def combined_extra(ax):
        viol_segs = []
        school_x = []
        school_y = []
        for row, polygon in zip(master, polygons):
            if row['viol_count_2020p']:
                parts = polygon.geoms if hasattr(polygon, 'geoms') else [polygon]
                for part in parts:
                    viol_segs.append(np.array(part.exterior.coords)[:, :2])
            if row['school']:
                centroid = polygon.centroid
                school_x.append(centroid.x)
                school_y.append(centroid.y)
        if viol_segs:
            ax.add_collection(PolyCollection(viol_segs, facecolors='none', edgecolors='#d62728', linewidths=1.1, zorder=5))
        if school_x:
            ax.scatter(school_x, school_y, s=40, marker='*', color='#08306b',
                       edgecolors='white', linewidths=0.4, zorder=6)

    draw(os.path.join(PLATES, 'plate-combined.png'), band_faces,
         'Ward 44 — combined ward fabric plate',
         'unit bands + 2020+ violation outlines + school parcel markers + streets | assessment and designations on their own plates | sources: n4, b1, stage8, e15, assessor addresses, streets-v1 (S1)',
         [Patch(facecolor=BAND_COLORS[b], label=b) for b in BANDS]
         + [Line2D([0], [0], color='#d62728', lw=2, label='2020+ violation parcel (outline)'),
            Line2D([0], [0], marker='*', color='w', markerfacecolor='#08306b', markersize=9, label='school parcel')],
         extra=combined_extra)

    audit['plates'] = sorted(os.listdir(PLATES))


def meter():
    path = os.path.expanduser('~/.local/share/opencode/opencode.db')
    con = sqlite3.connect(path)
    rows = con.execute("select id, title, cost, tokens_input, tokens_output, tokens_reasoning, tokens_cache_read, tokens_cache_write, model from session where title='SEAT-MSD-or' order by time_created").fetchall()
    con.close()
    return rows


def main():
    master, polygons, audit = build()
    render_plates(master, polygons, audit)
    audit['metering_sessions'] = meter()
    with open(os.path.join(OUT, 'build-msd-log.json'), 'w', encoding='utf-8') as fh:
        json.dump(audit, fh, indent=2, default=str)
    print(json.dumps(audit, indent=2, default=str))


if __name__ == '__main__':
    main()
