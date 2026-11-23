#!/usr/bin/env python
"""Stage 8 retrieval: P1-P7, fetch once, save raw under raw/stage-8/.

Bbox for every query: (41.97,-87.67,41.92,-87.63) = N,W,S,E. Local spatial clip
to M4 happens in a second step (clip_stage8.py); this script only downloads.
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

ROOT = '/home/greenknight/ward44-model'
OUT = os.path.join(ROOT, 'raw', 'stage-8')
UA = 'ward44-model/1.0 (research)'
N, W, S, E = 41.97, -87.67, 41.92, -87.63
BBOX = f'{S},{W},{N},{E}'  # Overpass order: south,west,north,east


def get(url, params=None, attempts=4, binary=False):
    if params:
        url = url + '?' + urllib.parse.urlencode(params, safe="$:,()*' ")
    delays = [5, 15, 30, 60]
    last = None
    for i in range(attempts):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=180) as r:
                data = r.read()
            return data if binary else data.decode('utf-8')
        except Exception as e:  # noqa: BLE001
            last = e
            print(f'  attempt {i + 1} failed: {e}', file=sys.stderr)
            if i < attempts - 1:
                time.sleep(delays[i])
    raise RuntimeError(f'fetch failed: {url}: {last}')


def overpass(query, attempts=4):
    delays = [5, 15, 30, 60]
    last = None
    for i in range(attempts):
        try:
            data = urllib.parse.urlencode({'data': query}).encode()
            req = urllib.request.Request(
                'https://overpass-api.de/api/interpreter', data=data,
                headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=240) as r:
                return r.read().decode('utf-8')
        except Exception as e:  # noqa: BLE001
            last = e
            print(f'  overpass attempt {i + 1} failed: {e}', file=sys.stderr)
            if i < attempts - 1:
                time.sleep(delays[i])
    raise RuntimeError(f'overpass failed: {last}')


def save(name, text):
    p = os.path.join(OUT, name)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f'WROTE {p} ({os.path.getsize(p):,} bytes)')
    return p


def main():
    os.makedirs(OUT, exist_ok=True)
    bbox_where = f'within_box(the_geom,{N},{W},{S},{E})'

    print('P1 parcels 77tz-riq7')
    p1 = get('https://datacatalog.cookcountyil.gov/resource/77tz-riq7.geojson', {
        '$select': 'pin10,pinu,parceltype,the_geom',
        '$where': bbox_where,
        '$limit': '20000',
    })
    save('P1-parcels-2021.geojson', p1)

    print('P2/P3/P7 OSM one session')
    q = f'''[out:json][timeout:180];
(
  way[highway~"^(residential|primary|secondary|tertiary|living_street|service|pedestrian|unclassified)$"]({BBOX});
  node[highway=traffic_signals]({BBOX});
  node[highway=crossing]({BBOX});
  nwr[amenity=place_of_worship]({BBOX});
  nwr[amenity=community_centre]({BBOX});
);
out geom;'''
    osm = overpass(q)
    doc = json.loads(osm)
    els = doc.get('elements', [])
    streets = [e for e in els if e.get('type') == 'way'
               and 'highway' in e.get('tags', {})]
    sigcross = [e for e in els if e.get('type') == 'node'
                and 'highway' in e.get('tags', {})
                and e['tags']['highway'] in ('traffic_signals', 'crossing')]
    civic = [e for e in els if 'amenity' in e.get('tags', {})]
    save('P2-osm-streets.json', json.dumps(
        {'elements': streets}, separators=(',', ':')))
    save('P3-osm-signals-crossings.json', json.dumps(
        {'elements': sigcross}, separators=(',', ':')))
    save('P7-osm-worship-community.json', json.dumps(
        {'elements': civic}, separators=(',', ':')))
    print(f'  elements={len(els)} streets={len(streets)} '
          f'signals/crossings={len(sigcross)} civic={len(civic)}')

    print('P4 CPS schools pb6d-zzuh')
    p4 = get('https://data.cityofchicago.org/resource/pb6d-zzuh.csv', {
        '$where': bbox_where,
        '$limit': '50000',
    })
    save('P4-cps-schools-sy2526.csv', p4)

    print('P5 libraries x8fc-8rcq')
    p5 = get('https://data.cityofchicago.org/resource/x8fc-8rcq.csv', {
        '$where': f'within_box(location,{N},{W},{S},{E})',
        '$limit': '50000',
    })
    save('P5-libraries-2026.csv', p5)

    print('P6 parks CPD_Boundaries layer 2 (2016)')
    p6 = get(
        'https://services.arcgis.com/F7DSX1DSNSiWmOqh/arcgis/rest/services/'
        'CPD_Boundaries/FeatureServer/2/query', {
            'geometry': f'{W},{S},{E},{N}',
            'geometryType': 'esriGeometryEnvelope',
            'inSR': '4326',
            'outFields': '*',
            'returnGeometry': 'true',
            'f': 'geojson',
            'resultRecordCount': '2000',
        })
    save('P6-parks-2016.geojson', p6)

    print('FETCH-DONE')


if __name__ == '__main__':
    main()
