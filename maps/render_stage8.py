#!/usr/bin/env python
"""Stage 8 static prototype maps: one 2-panel PNG per prototype precinct.

Left panel  = parcel fill by R5 building class (categorical legend).
Right panel = assessed value per lot (R6 tax-year-2025 board_tot, log scale).
Both share streets (class-weighted centerlines), signals/crossings, civic anchors,
transit (f5f convention), precinct boundary and vintage footnote.
"""
import os

import geopandas as gpd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LogNorm
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib import colormaps

ROOT = '/home/greenknight/ward44-model'
RAW = f'{ROOT}/raw/stage-8'
MAPS = f'{ROOT}/maps'
PROTO = {44003: 'A', 44017: 'B', 44019: 'E', 44002: 'F'}
M4 = f'{ROOT}/verified/stage-1/M4-ward44-boundary.geojson'
M1 = f'zip://{ROOT}/verified/stage-1/M1-precincts-2023-2024.zip'

STREET_W = {'primary': 3.6, 'secondary': 2.9, 'tertiary': 2.2, 'residential': 1.6,
            'living_street': 1.2, 'service': 0.9, 'pedestrian': 1.1,
            'unclassified': 1.2}
FOOT = ('Vintages — parcels 2021; parks 2016; assessed values tax year 2025 '
        '(R6 board_tot, Board of Review final); building class R5 rollup 2026 file '
        '(data year 2023); streets/POIs fetched 2026-11-23.  UNOFFICIAL 2026 n/a here.  '
        'No polling overlay (ruled out 2026-11-23).')


def load():
    prec = gpd.read_file(M1)
    prec = prec[prec.ward == 44].copy()
    prec['ward_precinct'] = prec.ward_preci.astype(int)
    prec['geometry'] = prec.geometry.make_valid()

    par = gpd.read_file(f'{RAW}/P1-parcels-2021-ward.geojson')
    tab = pd.read_csv(f'{ROOT}/tables/w44_parcels_stage8.csv')
    tab = tab[['pid', 'property_class', 'assessed_value', 'unit_count', 'r6_class']]
    par = par.merge(tab, on='pid', how='left', validate='one_to_one')
    par['geometry'] = par.geometry.make_valid()

    streets = gpd.read_file(f'{RAW}/P2-osm-streets-ward.geojson')
    signals = pd.read_csv(f'{RAW}/P3-osm-signals-crossings-ward.csv')
    schools = pd.read_csv(f'{RAW}/P4-cps-schools-ward.csv')
    libraries = pd.read_csv(f'{RAW}/P5-libraries-ward.csv')
    parks = gpd.read_file(f'{RAW}/P6-parks-2016-ward.geojson')
    civic = pd.read_csv(f'{RAW}/P7-osm-worship-community-ward.csv')
    transit = pd.read_csv(f'{ROOT}/tables/w44_transit_points.csv')
    transit = transit[transit.in_ward.astype(str).str.lower().isin(['true', '1', 'yes'])]
    m4 = gpd.read_file(M4)
    return prec, par, streets, signals, schools, libraries, parks, civic, transit, m4


def class_colours(par):
    classes = sorted(c for c in par.property_class.dropna().unique())
    pal = (list(colormaps['tab20'].colors) + list(colormaps['tab20b'].colors)
           + list(colormaps['tab20c'].colors))
    cmap = {c: pal[i % len(pal)] for i, c in enumerate(classes)}
    cmap['NO-R5'] = '#9e9e9e'
    return classes, cmap


def draw_base(ax, sub_streets, sub_cross, sub_sig, sch, lib, pk, civ, tr):
    if len(pk):
        pk.plot(ax=ax, facecolor='none', edgecolor='#2e7d32', linewidth=1.3,
                linestyle='--', zorder=4)
    for hw, grp in sub_streets.groupby('highway'):
        if len(grp):
            grp.plot(ax=ax, color='#474747',
                     linewidth=STREET_W.get(hw, 0.9), alpha=0.75,
                     zorder=3)
    if len(sub_cross):
        ax.scatter(sub_cross.lon, sub_cross.lat, s=1.2, c='#8a8a8a',
                   alpha=0.45, zorder=5, linewidths=0)
    if len(sub_sig):
        ax.scatter(sub_sig.lon, sub_sig.lat, s=17, marker='^', c='#d62728',
                   edgecolors='white', linewidths=0.35, zorder=7)
    if len(sch):
        ax.scatter(sch.lon, sch.lat, s=70, marker='s', c='#1565c0',
                   edgecolors='white', linewidths=0.7, zorder=8)
        for i, (_, r) in enumerate(sch.iterrows()):
            ax.annotate(r.short_name, (r.lon, r.lat), xytext=(4, 4 + (i % 2) * 7),
                        textcoords='offset points', fontsize=5.4, zorder=9,
                        bbox=dict(boxstyle='round,pad=0.12', fc='white', ec='none',
                                  alpha=0.78))
    if len(lib):
        ax.scatter(lib.lon, lib.lat, s=110, marker='*', c='#6a1b9a',
                   edgecolors='white', linewidths=0.6, zorder=8)
        for _, r in lib.iterrows():
            ax.annotate(f'Library: {r.branch_}', (r.lon, r.lat), xytext=(5, -9),
                        textcoords='offset points', fontsize=5.6, zorder=9,
                        bbox=dict(boxstyle='round,pad=0.12', fc='white', ec='none',
                                  alpha=0.8))
    if len(civ):
        for amen, marker, col in (('place_of_worship', '^', '#8d5524'),
                                  ('community_centre', 'D', '#ef6c00')):
            d = civ[civ.amenity == amen]
            if len(d):
                ax.scatter(d.lon, d.lat, s=34, marker=marker, c=col,
                           edgecolors='white', linewidths=0.4, zorder=7)
                for i, (_, r) in enumerate(d.iterrows()):
                    lab = r['name'] if isinstance(r['name'], str) else amen
                    ax.annotate(lab, (r.lon, r.lat),
                                xytext=(4, -8 - (i % 3) * 6),
                                textcoords='offset points', fontsize=4.9,
                                zorder=9, color='#3a2a18',
                                bbox=dict(boxstyle='round,pad=0.1', fc='white',
                                          ec='none', alpha=0.7))
    if len(pk):
        for _, r in pk.iterrows():
            pt = r.geometry.representative_point()
            ax.annotate(f'Park: {r.label}', (pt.x, pt.y), fontsize=5.2,
                        color='#1b5e20', ha='center', zorder=9, style='italic',
                        bbox=dict(boxstyle='round,pad=0.1', fc='white', ec='none',
                                  alpha=0.7))
    # transit per f5f convention
    bus, rail = tr[tr.type == 'bus'], tr[tr.type == 'rail']
    ax.scatter(bus.lon, bus.lat, s=9, marker='o', c='#1f6fe0',
               edgecolors='white', linewidths=0.25, zorder=6)
    ax.scatter(rail.lon, rail.lat, s=55, marker='s', c='#d62728',
               edgecolors='white', linewidths=0.6, zorder=10)
    for _, r in rail.iterrows():
        ax.annotate(r['name'], (r.lon, r.lat), xytext=(5, 4),
                    textcoords='offset points', fontsize=6, zorder=10,
                    bbox=dict(boxstyle='round,pad=0.14', fc='white', ec='none',
                              alpha=0.8))


def render(wp, letter, data):
    prec, par, streets, signals, schools, libraries, parks, civic, transit, m4, \
        classes, cmap = data
    boundary = prec[prec.ward_precinct == wp]
    geom = boundary.geometry.union_all()
    minx, miny, maxx, maxy = boundary.total_bounds
    padx, pady = (maxx - minx) * 0.04, (maxy - miny) * 0.04

    sub = par[par.ward_precinct == wp].copy()
    pk = parks[parks.intersects(geom)]
    sch = schools[[geom.contains(gpd.points_from_xy([x], [y])[0])
                   for x, y in zip(schools.lon, schools.lat)]]
    lib = libraries[[geom.contains(gpd.points_from_xy([x], [y])[0])
                     for x, y in zip(libraries.lon, libraries.lat)]]
    civ = civic[[geom.contains(gpd.points_from_xy([x], [y])[0])
                 for x, y in zip(civic.lon, civic.lat)]]
    st = streets[streets.intersects(geom)].copy()
    st['geometry'] = st.geometry.intersection(geom)
    st = st[~st.geometry.is_empty]
    sig = signals[[geom.contains(gpd.points_from_xy([x], [y])[0])
                   for x, y in zip(signals.lon, signals.lat)]]
    tr = transit[[geom.contains(gpd.points_from_xy([x], [y])[0])
                  for x, y in zip(transit.lon, transit.lat)]]
    cross = sig[sig.kind == 'crossing']
    sigs = sig[sig.kind == 'traffic_signals']

    fig = plt.figure(figsize=(18, 11.2))
    gs = fig.add_gridspec(2, 2, height_ratios=[10, 1.55], hspace=0.06,
                          wspace=0.04, left=0.02, right=0.975, top=0.885,
                          bottom=0.055)
    axc = fig.add_subplot(gs[0, 0])
    axv = fig.add_subplot(gs[0, 1])

    present = [c for c in classes if c in set(sub.property_class)]
    sub['fill'] = sub.property_class.map(cmap).fillna(cmap['NO-R5'])
    sub.plot(ax=axc, color=sub.fill, edgecolor='white', linewidth=0.18, zorder=2)
    boundary.boundary.plot(ax=axc, color='#c62828', linewidth=2.6, zorder=11)
    draw_base(axc, st, cross, sigs, sch, lib, pk, civ, tr)
    axc.set_xlim(minx - padx, maxx + padx)
    axc.set_ylim(miny - pady, maxy + pady)
    axc.set_axis_off()
    axc.set_title(f'building class (R5 property_class) — {len(sub)} parcels',
                  fontsize=11, pad=6)

    val = pd.to_numeric(sub.assessed_value, errors='coerce')
    pos = val[val > 0]
    if len(pos):
        norm = LogNorm(vmin=1e4, vmax=1e7)
        sub.plot(ax=axv, column='assessed_value', cmap='YlOrRd', norm=norm,
                 edgecolor='white', linewidth=0.18, zorder=2, legend=False)
        sm = plt.cm.ScalarMappable(cmap='YlOrRd', norm=norm)
        sm.set_array([])
        cb = fig.colorbar(sm, ax=axv, fraction=0.036, pad=0.02)
        cb.set_label('assessed value per lot ($, log scale; clipped $10k–$10M)', fontsize=9)
    miss = sub[val.isna() | (val <= 0)]
    if len(miss):
        miss.plot(ax=axv, color='#bdbdbd', edgecolor='white', linewidth=0.18,
                  zorder=2)
    boundary.boundary.plot(ax=axv, color='#c62828', linewidth=2.6, zorder=11)
    draw_base(axv, st, cross, sigs, sch, lib, pk, civ, tr)
    axv.set_xlim(minx - padx, maxx + padx)
    axv.set_ylim(miny - pady, maxy + pady)
    axv.set_axis_off()
    axv.set_title('assessed value per lot — R6 board_tot, tax year 2025',
                  fontsize=11, pad=6)

    fig.suptitle(f'Ward 44 Precinct {wp} — Prototype {letter} — parcel detail',
                 fontsize=16, y=0.972)
    fig.text(0.5, 0.938,
             f'in-precinct anchors: schools {len(sch)} · libraries {len(lib)} · '
             f'worship/community {len(civ)} · parks {len(pk)}  |  '
             f'transit {len(tr)} · signals {len(sigs)} · crossings {len(cross)}',
             ha='center', fontsize=9.2, color='#444444')

    handles = [Patch(facecolor=cmap[c], edgecolor='white', label=f'class {c}')
               for c in present]
    if 'NO-R5' in present:
        handles.append(Patch(facecolor=cmap['NO-R5'], edgecolor='white',
                             label='no R5 class'))
    handles += [
        Line2D([], [], color='#6b6b6b', lw=2.4, label='street (class-weighted)'),
        Line2D([], [], marker='^', ls='', mfc='#d62728', mec='white', ms=5,
               label='traffic signal'),
        Line2D([], [], marker='o', ls='', mfc='#8a8a8a', mec='none', ms=3,
               label='crossing'),
        Line2D([], [], marker='s', ls='', mfc='#1565c0', mec='white', ms=6,
               label='CPS school'),
        Line2D([], [], marker='*', ls='', mfc='#6a1b9a', mec='white', ms=9,
               label='library'),
        Line2D([], [], marker='^', ls='', mfc='#8d5524', mec='white', ms=5,
               label='worship'),
        Line2D([], [], marker='D', ls='', mfc='#ef6c00', mec='white', ms=5,
               label='community centre'),
        Line2D([], [], color='#2e7d32', lw=1.3, ls='--', label='park (2016)'),
        Line2D([], [], marker='o', ls='', mfc='#1f6fe0', mec='white', ms=4,
               label='bus stop'),
        Line2D([], [], marker='s', ls='', mfc='#d62728', mec='white', ms=6,
               label='rail station'),
        Line2D([], [], color='#c62828', lw=2.6, label='precinct boundary'),
        Patch(facecolor='#bdbdbd', edgecolor='white', label='no assessed value'),
    ]
    lax = fig.add_subplot(gs[1, :])
    lax.axis('off')
    lax.legend(handles=handles, loc='center', ncol=9, fontsize=6.1,
               frameon=False, columnspacing=1.0, handletextpad=0.4,
               title='legend — class codes are Cook County R5 property_class',
               title_fontsize=7.2)
    fig.text(0.02, 0.012, FOOT, fontsize=7.4, color='#333333', ha='left')
    out = f'{MAPS}/p8_{wp}_static.png'
    fig.savefig(out, dpi=150, bbox_inches='tight')
    plt.close(fig)
    print(f'WROTE {out} | parcels={len(sub)} classes={len(present)} '
          f'value>0={len(pos)} schools={len(sch)} libs={len(lib)} parks={len(pk)} '
          f'worship/cc={len(civ)} signals={len(sigs)} crossings={len(cross)} '
          f'transit={len(tr)}')


def main():
    base = load()
    classes, cmap = class_colours(base[1])
    for wp, letter in PROTO.items():
        render(wp, letter, base + (classes, cmap))
    print('RENDER-DONE')


if __name__ == '__main__':
    main()
