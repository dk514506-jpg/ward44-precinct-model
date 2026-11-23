#!/usr/bin/env python
"""Stage 8b Task 3b: ward-wide assessed value per square metre.

Single-purpose map: parcel fill = assessed_value / lot_area_m2 (TY2025 board_tot
per PIN10 divided by the PIN10's total lot area), log ramp clipped at the 1st and
99th percentile of computable parcels. Non-computable parcels (value 0, no value,
or no area) are drawn light grey and counted. The value panel removed from the
precinct statics lives here instead.
"""
import os

import geopandas as gpd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from matplotlib.colors import LogNorm

ROOT = '/home/greenknight/ward44-model'
RAW = f'{ROOT}/raw/stage-8'
MAPS = f'{ROOT}/maps'
M1 = f'zip://{ROOT}/verified/stage-1/M1-precincts-2023-2024.zip'
M4 = f'{ROOT}/verified/stage-1/M4-ward44-boundary.geojson'


def main():
    prec = gpd.read_file(M1)
    prec = prec[prec.ward == 44].copy()
    prec['ward_precinct'] = prec.ward_preci.astype(int)
    prec['geometry'] = prec.geometry.make_valid()

    par = gpd.read_file(f'{RAW}/P1-parcels-2021-ward.geojson')
    tab = pd.read_csv(f'{ROOT}/tables/w44_parcels_stage8.csv', dtype={'pin10': str})
    par = par.merge(tab[['pid', 'value_per_m2', 'lot_area_m2']], on='pid',
                    how='left', validate='one_to_one')
    par['geometry'] = par.geometry.make_valid()

    st = gpd.read_file(f'{RAW}/P2-osm-streets-ward.geojson')
    m4 = gpd.read_file(M4)

    v = pd.to_numeric(par.value_per_m2, errors='coerce')
    ok = v.notna() & (v > 0)
    p1, p99 = float(v[ok].quantile(0.01)), float(v[ok].quantile(0.99))
    clipped = int(((v[ok] < p1) | (v[ok] > p99)).sum())
    print(f'computable={int(ok.sum())} p01={p1:.2f} p99={p99:.2f} '
          f'clipped={clipped} p50={v[ok].median():.2f}')

    minx, miny, maxx, maxy = prec.total_bounds
    import math
    yfac = 1 / math.cos(math.radians((miny + maxy) / 2))
    padx, pady = (maxx - minx) * 0.02, (maxy - miny) * 0.02
    dx = (maxx - minx) + 2 * padx
    dy = (maxy - miny) + 2 * pady
    figw = 12.0
    map_w = figw - 0.9
    map_h = map_w * (dy * yfac) / dx
    import textwrap
    foot = ('Value per m² = TY2025 assessed value (R6 board_tot, Board of Review '
            'final, summed over a PIN10\'s units) ÷ the PIN10\'s total lot area '
            '(parcel polygons, UTM 16N). Log ramp clipped at p1–p99 '
            f'(${p1:,.0f}–${p99:,.0f}/m²); {clipped} parcels beyond the clip are '
            'drawn at the end colour. Grey = value 0, no value, or no area. '
            'Vintages: parcels 2021; values TY2025; class R5 2026 file (data year 2023). '
            'No polling overlay (ruled out 2026-11-23).')
    foot = '\n'.join(textwrap.wrap(foot, 150))
    nfoot = foot.count('\n') + 1
    foot_h, title_h, cbar_h = 0.3 + 0.155 * nfoot, 0.85, 0.75
    figh = map_h + foot_h + title_h + cbar_h
    fig = plt.figure(figsize=(figw, figh))
    ax = fig.add_axes([0.5 / figw, (foot_h + cbar_h) / figh, map_w / figw,
                       map_h / figh])
    ax.set_aspect(yfac, adjustable='box')

    norm = LogNorm(vmin=p1, vmax=p99)
    par[ok].plot(ax=ax, column=v[ok].clip(p1, p99), cmap='viridis', norm=norm,
                 edgecolor='white', linewidth=0.12, zorder=2, legend=False)
    miss = par[~ok]
    if len(miss):
        miss.plot(ax=ax, color='#d9d9d9', edgecolor='white', linewidth=0.12,
                  zorder=2)
    st.plot(ax=ax, color='#4a4a4a', linewidth=0.45, alpha=0.5, zorder=3)
    prec.boundary.plot(ax=ax, color='#666666', linewidth=0.8, zorder=4)
    m4.boundary.plot(ax=ax, color='#c62828', linewidth=2.4, zorder=5)
    ax.set_xlim(minx - padx, maxx + padx)
    ax.set_ylim(miny - pady, maxy + pady)
    ax.set_axis_off()

    fig.suptitle('Ward 44 — assessed value per square metre of lot (TY2025)',
                 fontsize=15, y=1 - 0.18 / figh)
    fig.text(0.5, 1 - 0.52 / figh,
             f'parcel-level; {int(ok.sum()):,} computable of {len(par):,} parcels; '
             f'median ${v[ok].median():,.0f}/m²', ha='center', fontsize=9.5,
             color='#444444')

    cax = fig.add_axes([0.5 / figw + map_w * 0.18 / figw, (foot_h + 0.28) / figh,
                        map_w * 0.64 / figw, 0.15 / figh])
    sm = plt.cm.ScalarMappable(cmap='viridis', norm=norm)
    sm.set_array([])
    cb = fig.colorbar(sm, cax=cax, orientation='horizontal')
    cb.set_label(f'assessed value per m² of lot (log scale, clipped ${p1:,.0f}–'
                 f'${p99:,.0f})', fontsize=8.6, labelpad=2)
    from matplotlib.patches import Patch
    fig.legend(handles=[Patch(facecolor='#d9d9d9', edgecolor='white',
                              label=f'not computable — {len(miss)} parcels')],
               loc='lower right', bbox_to_anchor=(0.97, (foot_h + 0.30) / figh),
               fontsize=8, frameon=False)
    fig.text(0.008, 0.006, foot, fontsize=7.1, color='#333333', ha='left',
             va='bottom')
    out = f'{MAPS}/f8_value_per_m2.png'
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f'WROTE {out} ({os.path.getsize(out):,} bytes)')


if __name__ == '__main__':
    main()
