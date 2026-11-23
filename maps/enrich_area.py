#!/usr/bin/env python
"""Stage 8b Task 2: lot area + value per square metre.

Area is measured on the parcel polygon projected to UTM zone 16N (EPSG:32616),
the conformal projection covering Chicago; area distortion vs a WGS84 geodesic
computation is <0.08% (declared in the census). lot_area_m2 is the polygon's own
area. assessed_value is a PIN10-level building total repeated on every polygon of
a multi-part PIN, so value_per_m2 divides that value by the PIN10's TOTAL lot
area; for the 5,088 single-polygon PINs this is identical to value/polygon area.
value_per_m2 is only written where assessed_value > 0 and area > 0.
"""
import csv
import hashlib
import os

import geopandas as gpd
import pandas as pd

ROOT = '/home/greenknight/ward44-model'
GEO = f'{ROOT}/raw/stage-8/P1-parcels-2021-ward.geojson'
TAB = f'{ROOT}/tables/w44_parcels_stage8.csv'
CRS = 32616


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    g = gpd.read_file(GEO)
    g['geometry'] = g.geometry.make_valid()
    g['pin10'] = g.pin10.astype(str)
    g['lot_area_m2'] = g.to_crs(CRS).geometry.area
    pin_area = g.groupby('pin10').lot_area_m2.sum()
    g['pin_lot_area_m2'] = g.pin10.map(pin_area)

    tab = pd.read_csv(TAB, dtype={'pin10': str})
    assert len(tab) == len(g) and (tab.pid.values == g.pid.values).all()
    g = g[['pid', 'lot_area_m2', 'pin_lot_area_m2']]
    tab = tab.merge(g, on='pid', how='left', validate='one_to_one')

    val = pd.to_numeric(tab.assessed_value, errors='coerce')
    ok = (val > 0) & (tab.pin_lot_area_m2 > 0)
    tab['value_per_m2'] = pd.NA
    tab.loc[ok, 'value_per_m2'] = (val[ok] / tab.loc[ok, 'pin_lot_area_m2']).round(4)
    tab['lot_area_m2'] = tab.lot_area_m2.round(3)
    tab['pin_lot_area_m2'] = tab.pin_lot_area_m2.round(3)

    # column order: keep original columns, append derived ones
    cols = ['pid', 'pin14', 'pin10', 'ward_precinct', 'parceltype',
            'property_class', 'assessed_value', 'unit_count', 'r6_class',
            'lot_area_m2', 'pin_lot_area_m2', 'value_per_m2']
    tab = tab[cols]
    tab['ward_precinct'] = tab.ward_precinct.astype('Int64')
    tab.to_csv(TAB, index=False)

    n = len(tab)
    npin = tab.pin10.nunique()
    mp = tab.groupby('pin10').size()
    n_multi_pin = int((mp > 1).sum())
    n_multi_rows = int(mp[mp > 1].sum())
    nan_val = int(val.isna().sum())
    zero_val = int((val == 0).sum())
    neg_val = int((val < 0).sum())
    noncomp = int((~ok).sum())
    print(f'rows={n} distinct pin10={npin}')
    print(f'multi-part PINs={n_multi_pin} rows_in_multipart={n_multi_rows}')
    print(f'area min={tab.lot_area_m2.min():.2f} median={tab.lot_area_m2.median():.2f} '
          f'max={tab.lot_area_m2.max():.1f}')
    print(f'value NaN={nan_val} zero={zero_val} negative={neg_val} '
          f'non-computable value_per_m2={noncomp}')
    print(f'value_per_m2 computable={int(ok.sum())} '
          f'median={tab.value_per_m2.median():.2f} '
          f'p01={tab.value_per_m2.quantile(.01):.2f} '
          f'p99={tab.value_per_m2.quantile(.99):.2f}')
    print('by bucket non-computable:')
    tr = pd.read_csv(f'{ROOT}/tables/class_translation.csv')
    bmap = dict(zip(tr.code, tr.bucket))
    tab['bucket'] = tab.property_class.map(bmap)
    print(tab[~ok].groupby('bucket').size().to_dict())
    print(f'wrote {TAB} sha256={sha256(TAB)}')


if __name__ == '__main__':
    main()
