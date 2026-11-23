#!/usr/bin/env python
"""Stage 8b Task 3: revised SINGLE-PANEL prototype statics.

Parcels are filled by translated BUCKET (class_translation.csv), not raw class
code. Eight buckets -> Okabe-Ito colorblind-safe palette; special_unclear,
institutional_exempt and NO-R5 share a neutral grey ramp so the "we don't know"
and "not taxable residential" cases never read as a real housing type.
No assessed-value panel: the value story lives in the interactive popups and in
maps/f8_value_per_m2.png.

Kept from Stage 8: class-weighted street centre-lines, signals/crossings, civic
anchors (schools, libraries, parks, worship, community centres), transit overlay
(f5f convention), precinct boundary, vintage footnote, no polling overlay.
Originals p8_*_static.png are left untouched for comparison.
"""
import os

import geopandas as gpd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

ROOT = '/home/greenknight/ward44-model'
RAW = f'{ROOT}/raw/stage-8'
MAPS = f'{ROOT}/maps'
PROTO = {44003: 'A', 44017: 'B', 44019: 'E', 44002: 'F'}
M4 = f'{ROOT}/verified/stage-1/M4-ward44-boundary.geojson'
M1 = f'zip://{ROOT}/verified/stage-1/M1-precincts-2023-2024.zip'

STREET_W = {'primary': 3.6, 'secondary': 2.9, 'tertiary': 2.2, 'residential': 1.6,
            'living_street': 1.2, 'service': 0.9, 'pedestrian': 1.1,
            'unclassified': 1.2}

# Okabe-Ito colorblind-safe palette (same family as render_f7.py).
BUCKET_COLOR = {
    'single_family':       '#0072B2',  # blue
    'flat_2_6':            '#009E73',  # bluish green
    'condominium':         '#CC79A7',  # reddish purple
    'multifamily_7plus':   '#D55E00',  # vermilion
    'commercial_mixed':    '#E69F00',  # orange
    'vacant_special':      '#F0E442',  # yellow
    'institutional_exempt': '#BDBDBD',  # grey (exempt)
    'special_unclear':     '#7A7A7A',  # darker grey (unknown)
    'NO-R5':               '#D9D9D9',  # light grey (no record)
}
BUCKET_ORDER = ['single_family', 'flat_2_6', 'condominium', 'multifamily_7plus',
                'commercial_mixed', 'vacant_special', 'institutional_exempt',
                'special_unclear', 'NO-R5']
BUCKET_EN = {
    'single_family': 'Single-family home',
    'flat_2_6': 'Flat / 2-6 unit apartment',
    'condominium': 'Condominium',
    'multifamily_7plus': 'Apartment building (7+ units)',
    'commercial_mixed': 'Commercial / mixed-use',
    'vacant_special': 'Vacant or special land',
    'institutional_exempt': 'Institutional / exempt',
    'special_unclear': 'Unclassified (doc unclear)',
    'NO-R5': 'No class record (join gap)',
}

FOOT = ('Vintages — parcels 2021; parks 2016; building class R5 rollup 2026 file '
        '(data year 2023), translated to buckets from the CCAO "Definitions for the '
        'Classifications of Real Property" (rev. 12/16/24); streets/POIs fetched '
        '2026-11-23.  No polling overlay (ruled out 2026-11-23).  '
        'Value story: no assessed-value panel by design — see interactive popups and '
        'f8_value_per_m2.png.')


def load():
    prec = gpd.read_file(M1)
    prec = prec[prec.ward == 44].copy()
    prec['ward_precinct'] = prec.ward_preci.astype(int)
    prec['geometry'] = prec.geometry.make_valid()

    par = gpd.read_file(f'{RAW}/P1-parcels-2021-ward.geojson')
    tab = pd.read_csv(f'{ROOT}/tables/w44_parcels_stage8.csv',
                      dtype={'pin10': str})
    tr = pd.read_csv(f'{ROOT}/tables/class_translation.csv')
    bmap = dict(zip(tr.code, tr.bucket))
    tab['bucket'] = tab.property_class.map(bmap).fillna('NO-R5')
    tab = tab[['pid', 'property_class', 'bucket']]
    par = par.merge(tab, on='pid', how='left', validate='one_to_one')
    par['bucket'] = par.bucket.fillna('NO-R5')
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
    return (prec, par, streets, signals, schools, libraries, parks, civic,
            transit, m4)


def draw_base(ax, st, cross, sigs, sch, lib, pk, civ, tr):
    if len(pk):
        pk.plot(ax=ax, facecolor='none', edgecolor='#2e7d32', linewidth=1.3,
                linestyle='--', zorder=4)
    for hw, grp in st.groupby('highway'):
        if len(grp):
            grp.plot(ax=ax, color='#474747', linewidth=STREET_W.get(hw, 0.9),
                     alpha=0.75, zorder=3)
    if len(cross):
        ax.scatter(cross.lon, cross.lat, s=1.2, c='#8a8a8a', alpha=0.45,
                   zorder=5, linewidths=0)
    if len(sigs):
        ax.scatter(sigs.lon, sigs.lat, s=17, marker='^', c='#d62728',
                   edgecolors='white', linewidths=0.35, zorder=7)
    if len(sch):
        ax.scatter(sch.lon, sch.lat, s=70, marker='s', c='#1565c0',
                   edgecolors='white', linewidths=0.7, zorder=8)
        for i, (_, r) in enumerate(sch.iterrows()):
            ax.annotate(r.short_name, (r.lon, r.lat), xytext=(4, 4 + (i % 2) * 7),
                        textcoords='offset points', fontsize=5.4, zorder=9,
                        bbox=dict(boxstyle='round,pad=0.12', fc='white',
                                  ec='none', alpha=0.78))
    if len(lib):
        ax.scatter(lib.lon, lib.lat, s=110, marker='*', c='#6a1b9a',
                   edgecolors='white', linewidths=0.6, zorder=8)
        for _, r in lib.iterrows():
            ax.annotate(f'Library: {r.branch_}', (r.lon, r.lat), xytext=(5, -9),
                        textcoords='offset points', fontsize=5.6, zorder=9,
                        bbox=dict(boxstyle='round,pad=0.12', fc='white',
                                  ec='none', alpha=0.8))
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
                        bbox=dict(boxstyle='round,pad=0.1', fc='white',
                                  ec='none', alpha=0.7))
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
    (prec, par, streets, signals, schools, libraries, parks, civic, transit,
     m4) = data
    boundary = prec[prec.ward_precinct == wp]
    geom = boundary.geometry.union_all()
    minx, miny, maxx, maxy = boundary.total_bounds
    padx, pady = (maxx - minx) * 0.04, (maxy - miny) * 0.04

    sub = par[par.ward_precinct == wp].copy()
    pk = parks[parks.intersects(geom)]

    def inside(df):
        return df[[geom.contains(gpd.points_from_xy([x], [y])[0])
                   for x, y in zip(df.lon, df.lat)]]

    sch, lib, civ = inside(schools), inside(libraries), inside(civic)
    st = streets[streets.intersects(geom)].copy()
    st['geometry'] = st.geometry.intersection(geom)
    st = st[~st.geometry.is_empty]
    sig = inside(signals)
    tr = inside(transit)
    cross, sigs = sig[sig.kind == 'crossing'], sig[sig.kind == 'traffic_signals']

    counts = sub.bucket.value_counts().to_dict()
    # NO-R5 is folded into special_unclear for the fixed bucket vocabulary, but
    # keep it a distinct light grey on the page so "no class record" (a join gap)
    # never reads as "class code the doc does not resolve".
    n_nor5 = int((sub.property_class == 'NO-R5').sum())
    n_unclear = int(counts.get('special_unclear', 0)) - n_nor5
    present = [b for b in BUCKET_ORDER
               if counts.get(b, 0) > 0 and b not in ('special_unclear', 'NO-R5')]
    if n_unclear > 0:
        present.append('special_unclear')
    if n_nor5 > 0:
        present.append('NO-R5')

    # Size the canvas to the precinct's DRAWN aspect so the panel fills the page:
    # geopandas draws geographic degrees with y:x = 1/cos(mean lat) ~= 1.345.
    import math
    lat = (miny + maxy) / 2
    yfac = 1.0 / math.cos(math.radians(lat))
    dx = (maxx - minx) + 2 * padx
    dy = (maxy - miny) + 2 * pady
    figw = 13.2
    map_w = figw - 0.95
    map_h = map_w * (dy * yfac) / dx
    import textwrap
    foot = '\n'.join(textwrap.wrap(FOOT, 150))
    nfoot = foot.count('\n') + 1
    legend_h, foot_h, title_h = 0.95, 0.20 + 0.155 * nfoot, 0.78
    figh = map_h + legend_h + foot_h + title_h
    fig = plt.figure(figsize=(figw, figh))
    ax = fig.add_axes([0.52 / figw, (foot_h + legend_h) / figh,
                       map_w / figw, map_h / figh])
    ax.set_aspect(yfac, adjustable='box')

    sub['fill'] = sub.bucket.map(BUCKET_COLOR).fillna(BUCKET_COLOR['NO-R5'])
    sub.loc[sub.property_class == 'NO-R5', 'fill'] = BUCKET_COLOR['NO-R5']
    sub.plot(ax=ax, color=sub.fill, edgecolor='white', linewidth=0.2, zorder=2)
    boundary.boundary.plot(ax=ax, color='#c62828', linewidth=2.8, zorder=11)
    draw_base(ax, st, cross, sigs, sch, lib, pk, civ, tr)
    ax.set_xlim(minx - padx, maxx + padx)
    ax.set_ylim(miny - pady, maxy + pady)
    ax.set_axis_off()
    ax.set_title(f'parcels by class bucket — {len(sub)} parcels in this precinct',
                 fontsize=12, pad=6)

    fig.suptitle(f'Ward 44 Precinct {wp} — Prototype {letter} — parcel detail',
                 fontsize=16, y=1 - 0.16 / figh)
    fig.text(0.5, 1 - 0.55 / figh,
             f'in-precinct anchors: schools {len(sch)} · libraries {len(lib)} · '
             f'worship/community {len(civ)} · parks {len(pk)}  |  '
             f'transit {len(tr)} · signals {len(sigs)} · crossings {len(cross)}',
             ha='center', fontsize=9.2, color='#444444')

    lcount = dict(counts)
    lcount['special_unclear'] = n_unclear
    lcount['NO-R5'] = n_nor5
    handles = [Patch(facecolor=BUCKET_COLOR[b], edgecolor='#666666',
                     label=f'{BUCKET_EN[b]} — {lcount.get(b, 0)}')
               for b in present]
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
        Line2D([], [], color='#c62828', lw=2.8, label='precinct boundary'),
    ]
    lax = fig.add_axes([0.01, foot_h / figh, 0.98, legend_h / figh])
    lax.axis('off')
    lax.legend(handles=handles, loc='center', ncol=7, fontsize=6.3,
               frameon=False, columnspacing=1.0, handletextpad=0.4,
               title='legend — bucket from CCAO class definitions (rev. 12/16/24)',
               title_fontsize=7.4)
    fig.text(0.012, 0.008, foot, fontsize=7.2, color='#333333', ha='left',
             va='bottom')
    out = f'{MAPS}/p8b_{wp}_static.png'
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f'WROTE {out} | parcels={len(sub)} buckets={len(present)} '
          f'schools={len(sch)} libs={len(lib)} parks={len(pk)} '
          f'worship/cc={len(civ)} signals={len(sigs)} crossings={len(cross)} '
          f'transit={len(tr)} | counts={counts}')
    return out, counts


def main():
    base = load()
    summary = {}
    for wp, letter in PROTO.items():
        out, counts = render(wp, letter, base)
        summary[wp] = counts
    print('RENDER-DONE')
    return summary


if __name__ == '__main__':
    main()
