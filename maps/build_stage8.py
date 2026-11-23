#!/usr/bin/env python
"""Stage 8 clip + join: bbox raws -> M4 in-ward layers + parcel attribute rollup.

Vintage discipline: parcels 2021 polygons; parks 2016; R5 class roll (2026 file,
ward_chicago_data_year 2023); R6 assessed values = tax year 2025 board_tot (the
newest year with Board-of-Review finals; 2026 is all-null).
"""
import json
import os
import sys

import geopandas as gpd
import pandas as pd
from shapely.geometry import LineString, Point, shape

ROOT = '/home/greenknight/ward44-model'
RAW = os.path.join(ROOT, 'raw', 'stage-8')
TABLES = os.path.join(ROOT, 'tables')
M4 = os.path.join(ROOT, 'verified', 'stage-1', 'M4-ward44-boundary.geojson')
M1 = f'zip://{ROOT}/verified/stage-1/M1-precincts-2023-2024.zip'
VALUE_YEAR = 2025


def log(*a):
    print(*a, flush=True)


def load_m4():
    g = gpd.read_file(M4)
    g['geometry'] = g.geometry.make_valid()
    return g, g.geometry.union_all()


def load_precincts():
    g = gpd.read_file(M1)
    g = g[g.ward == 44].copy()
    g['ward_precinct'] = g.ward_preci.astype(int)
    g['geometry'] = g.geometry.make_valid()
    return g[['ward_precinct', 'geometry']]


def parse_points_csv(df, latcol, loncol):
    out = df.copy()
    out['lat'] = pd.to_numeric(out[latcol], errors='coerce')
    out['lon'] = pd.to_numeric(out[loncol], errors='coerce')
    return out.dropna(subset=['lat', 'lon'])


def to_points(df):
    return gpd.GeoDataFrame(
        df, geometry=[Point(xy) for xy in zip(df.lon, df.lat)], crs=4326)


def osm_geom(el):
    if el.get('type') == 'node' and 'lat' in el:
        return Point(el['lon'], el['lat'])
    g = el.get('geometry')
    if g and len(g) >= 2:
        return LineString([(p['lon'], p['lat']) for p in g])
    c = el.get('center')
    if c:
        return Point(c['lon'], c['lat'])
    return None


def main():
    m4, m4u = load_m4()
    prec = load_precincts()

    # ---------------- P1 parcels: centroid-in-M4, precinct by centroid ----------
    p1 = gpd.read_file(os.path.join(RAW, 'P1-parcels-2021.geojson'))
    p1['pin14'] = p1.pin10.astype(str) + p1.pinu.astype(str).str.zfill(4)
    p1 = p1[p1.geometry.notna() & ~p1.geometry.is_empty].copy()
    p1['geometry'] = p1.geometry.make_valid()
    cent = p1.geometry.representative_point()
    p1 = p1[cent.within(m4u)].copy().reset_index(drop=True)
    p1['pid'] = p1.index
    p1['plon'] = p1.geometry.representative_point().x
    p1['plat'] = p1.geometry.representative_point().y
    pts = gpd.GeoDataFrame(p1[['pid', 'pin14', 'pin10', 'pinu', 'parceltype']].copy(),
                           geometry=gpd.points_from_xy(p1.plon, p1.plat), crs=4326)
    j = gpd.sjoin(pts, prec, predicate='within', how='left')
    j = j.drop(columns=['index_right'])
    p1 = p1.merge(j[['pid', 'ward_precinct']], on='pid', how='left',
                  validate='one_to_one')
    log(f'P1 in-ward parcels: {len(p1)} | distinct pin10 {p1.pin10.nunique()} | '
        f'precincts {sorted(p1.ward_precinct.dropna().astype(int).unique())}')
    p1.drop(columns=['plon', 'plat']).to_file(
        os.path.join(RAW, 'P1-parcels-2021-ward.geojson'), driver='GeoJSON')

    # ---------------- R5 class rollup + R6 assessed values --------------------
    r5 = pd.read_csv(os.path.join(ROOT, 'raw/stage-5/R5-parcel-universe.csv'),
                     dtype={'pin': str})
    r5['pin10'] = r5.pin.str[:10]
    r5['pinu'] = r5.pin.str[10:]
    base = (r5[r5.pinu == '0000'][['pin10', 'class']]
            .drop_duplicates('pin10').set_index('pin10')['class'])
    modal = (r5.groupby('pin10')['class']
             .agg(lambda s: s.value_counts().idxmax()))
    cls = modal.copy()
    cls.loc[base.index] = base
    unit_count = r5[r5.pinu != '0000'].groupby('pin10').size()

    r6 = pd.read_csv(os.path.join(ROOT, 'raw/stage-5/R6-assessed-values.csv'),
                     dtype={'pin': str})
    r6['pin10'] = r6.pin.str[:10]
    r6['pinu'] = r6.pin.str[10:]
    r6 = r6[r6.year == VALUE_YEAR].copy()
    val = r6.groupby('pin10').board_tot.sum(min_count=1)
    rc = r6.groupby('pin10')['class'].agg(lambda s: s.value_counts().idxmax())

    attr = pd.DataFrame({'pin10': cls.index})
    attr['property_class'] = cls.values
    attr['assessed_value'] = attr.pin10.map(val)
    attr['unit_count'] = attr.pin10.map(unit_count).fillna(0).astype(int)
    attr['r6_class'] = attr.pin10.map(rc)

    parcels = p1.merge(attr, on='pin10', how='left', validate='many_to_one')
    parcels['assessed_value'] = pd.to_numeric(parcels.assessed_value,
                                              errors='coerce')
    parcels['property_class'] = parcels.property_class.fillna('NO-R5')
    log(f'join: {parcels.assessed_value.notna().sum()}/{len(parcels)} parcels '
        f'with {VALUE_YEAR} board_tot; {parcels.property_class.eq("NO-R5").sum()} '
        f'without R5 class; condo unit rows {int((parcels.unit_count > 0).sum())}')
    tab = parcels[['pid', 'pin14', 'pin10', 'ward_precinct', 'parceltype',
                   'property_class', 'assessed_value', 'unit_count', 'r6_class']]
    tab['ward_precinct'] = tab.ward_precinct.astype('Int64')
    tab.to_csv(os.path.join(TABLES, 'w44_parcels_stage8.csv'), index=False)
    log('per-precinct parcels:',
        tab.ward_precinct.value_counts().sort_index().to_dict())

    # ---------------- P2 streets ---------------------------------------------
    els = json.load(open(os.path.join(RAW, 'P2-osm-streets.json')))['elements']
    rows = []
    for e in els:
        geom = osm_geom(e)
        if geom is None:
            continue
        rows.append({'osm_id': e['id'], 'highway': e.get('tags', {}).get('highway'),
                     'name': e.get('tags', {}).get('name'), 'geometry': geom})
    st = gpd.GeoDataFrame(rows, crs=4326)
    st = st[st.intersects(m4u)].copy()
    st['geometry'] = st.geometry.intersection(m4u)
    st = st[~st.geometry.is_empty]
    st.to_file(os.path.join(RAW, 'P2-osm-streets-ward.geojson'), driver='GeoJSON')
    log(f'P2 in-ward streets: {len(st)} | {st.highway.value_counts().to_dict()}')

    # ---------------- P3 signals + crossings ---------------------------------
    els = json.load(open(os.path.join(RAW, 'P3-osm-signals-crossings.json')))['elements']
    rows = [{'osm_id': e['id'], 'kind': e['tags']['highway'],
             'lat': e['lat'], 'lon': e['lon']} for e in els if 'lat' in e]
    sc = to_points(pd.DataFrame(rows))
    sc = gpd.sjoin(sc, m4[['geometry']], predicate='within', how='inner')
    sc = sc.drop(columns=['index_right'])
    sc[['osm_id', 'kind', 'lat', 'lon']].to_csv(
        os.path.join(RAW, 'P3-osm-signals-crossings-ward.csv'), index=False)
    log(f'P3 in-ward signals/crossings: {len(sc)} | {sc.kind.value_counts().to_dict()}')

    # ---------------- P4 CPS schools ----------------------------------------
    p4 = parse_points_csv(pd.read_csv(os.path.join(RAW, 'P4-cps-schools-sy2526.csv')),
                          'lat', 'long')
    sch = gpd.sjoin(to_points(p4), m4[['geometry']], predicate='within', how='inner')
    sch = sch.drop(columns=['index_right'])
    sch[['school_id', 'short_name', 'address', 'grade_cat', 'lat', 'lon']].to_csv(
        os.path.join(RAW, 'P4-cps-schools-ward.csv'), index=False)
    log(f'P4 in-ward schools: {len(sch)}')

    # ---------------- P5 libraries ------------------------------------------
    p5 = pd.read_csv(os.path.join(RAW, 'P5-libraries-2026.csv'))
    coords = p5.location.str.extract(r'\(\s*([-\d.]+)\s*,\s*([-\d.]+)\s*\)')
    p5['lat'] = pd.to_numeric(coords[0], errors='coerce')
    p5['lon'] = pd.to_numeric(coords[1], errors='coerce')
    p5 = p5.dropna(subset=['lat', 'lon'])
    lib = gpd.sjoin(to_points(p5), m4[['geometry']], predicate='within', how='inner')
    lib = lib.drop(columns=['index_right'])
    lib[['branch_', 'address', 'lat', 'lon']].to_csv(
        os.path.join(RAW, 'P5-libraries-ward.csv'), index=False)
    log(f'P5 in-ward libraries: {len(lib)}')

    # ---------------- P6 parks ----------------------------------------------
    p6 = gpd.read_file(os.path.join(RAW, 'P6-parks-2016.geojson'))
    p6['geometry'] = p6.geometry.make_valid()
    p6 = p6[p6.intersects(m4u)].copy()
    p6['geometry'] = p6.geometry.intersection(m4u)
    p6 = p6[~p6.geometry.is_empty]
    p6.to_file(os.path.join(RAW, 'P6-parks-2016-ward.geojson'), driver='GeoJSON')
    log(f'P6 in-ward parks: {len(p6)} | {p6.label.tolist()}')

    # ---------------- P7 worship + community centres ------------------------
    els = json.load(open(os.path.join(RAW, 'P7-osm-worship-community.json')))['elements']
    rows = []
    for e in els:
        geom = osm_geom(e)
        if geom is None:
            continue
        pt = geom if geom.geom_type == 'Point' else geom.centroid
        t = e.get('tags', {})
        rows.append({'osm_id': e['id'], 'osm_type': e['type'],
                     'amenity': t.get('amenity'), 'name': t.get('name'),
                     'denomination': t.get('denomination'),
                     'lat': pt.y, 'lon': pt.x})
    civ = gpd.sjoin(to_points(pd.DataFrame(rows)), m4[['geometry']],
                    predicate='within', how='inner').drop(columns=['index_right'])
    civ[['osm_id', 'osm_type', 'amenity', 'name', 'denomination', 'lat', 'lon']].to_csv(
        os.path.join(RAW, 'P7-osm-worship-community-ward.csv'), index=False)
    log(f'P7 in-ward civic: {len(civ)} | {civ.amenity.value_counts().to_dict()}')

    log('CLIP-JOIN-DONE')


if __name__ == '__main__':
    main()
