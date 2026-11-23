#!/usr/bin/env python
"""Render F7 — Ward 44 Layer C factions x institution coverage (transit overlay).

Run: ~/miniconda/bin/python maps/render_f7.py

Precinct fills = the six Layer C factions (tables/w44_factions.csv, exported
verbatim from deliverables/layer-C-strawman.md §1.2). Overlaid:

  * institution coverage outlines for the five LIVE residential associations
    (ELVN, SELVN, CLVN, SNA, WLVN) — boundary of the union of each org's
    F4 mapped precincts; ESTIMATE(street-grid), not surveyed lines.
  * chambers (Northalsted, Lakeview East, Lakeview Roscoe Village) as stars at
    their commercial-corridor nodes.
  * transit overlay exactly per f5f / map bundle 3: in-ward bus stops (blue
    circles) + 4 labeled CTA rail stations (red squares).

Geometry M1 (2023-2024); ward outline M4.
"""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
import geopandas as gpd
import pandas as pd

ROOT = Path('/home/greenknight/ward44-model')
sys.path.insert(0, str(ROOT / 'maps'))
from render_map import load_geom, draw_outline, draw_transit, text_colour  # noqa: E402

FACTIONS_CSV = ROOT / 'tables/w44_factions.csv'
INSTITUTIONS_CSV = ROOT / 'tables/w44_institutions.csv'
TRANSIT_CSV = ROOT / 'tables/w44_transit_points.csv'
OUT = ROOT / 'maps/f7_faction_institutions.png'

# Okabe-Ito colorblind-safe qualitative palette (six distinct colours).
COLORS = {
    'A': '#0072B2',  # blue
    'B': '#009E73',  # bluish green
    'C': '#D55E00',  # vermilion
    'D': '#CC79A7',  # reddish purple
    'E': '#F0E442',  # yellow
    'F': '#56B4E9',  # sky blue
}

# Live residential associations only. Short name -> exact F4 org name.
LIVE = [
    ('ELVN', 'East Lake View Neighbors (ELVN)', '#4d2d7f'),
    ('SELVN', 'South East Lake View Neighbors (SELVN)', '#0b6e4f'),
    ('CLVN', 'Central Lake View Neighbors (CLVN)', '#7a4a12'),
    ('SNA', 'Southport Neighbors Association (SNA)', '#8e1c63'),
    ('WLVN', 'West Lakeview Neighbors (WLVN)', '#3f6b0a'),
]

# Chamber commercial-corridor nodes (ESTIMATE(street-grid corridor node)).
# (name, lat, lon, dx, dy, ha)
CHAMBERS = [
    ('Northalsted', 41.94370, -87.64945, 8, 6, 'left'),          # Halsted & Roscoe
    ('Lakeview East', 41.93990, -87.64431, 8, 6, 'left'),        # Broadway & Belmont
    ('Lakeview Roscoe Village', 41.94320, -87.66360, -10, -12, 'right'),  # Roscoe & Southport
]


def parse_ids(cell):
    return {int(x) for x in str(cell).split(';') if x.strip().isdigit()}


def main():
    fac = pd.read_csv(FACTIONS_CSV)
    assert len(fac) == 21, f'expected 21 faction rows, got {len(fac)}'
    assert set(fac.faction_id) == set('ABCDEF'), sorted(set(fac.faction_id))
    labels = dict(zip(fac.faction_id, fac.faction_label))
    fac['ward_precinct'] = fac.ward_precinct.astype(int)

    g = load_geom('M1')
    m = g.merge(fac, on='ward_precinct', how='left', validate='one_to_one')
    assert len(m) == 21, f'expected 21 W44 precincts, got {len(m)}'
    assert m.faction_id.notna().all(), 'unassigned precincts'
    m['fill'] = m.faction_id.map(COLORS)

    inst = pd.read_csv(INSTITUTIONS_CSV)
    inst_by_org = dict(zip(inst.org, inst.mapped_precincts))

    fig, ax = plt.subplots(figsize=(13.5, 10.5))
    fig.subplots_adjust(left=0.015, right=0.985, top=0.925, bottom=0.095)

    # precinct fills
    m.plot(ax=ax, color=m.fill, edgecolor='white', linewidth=0.6, zorder=1)

    # institution coverage outlines: union of mapped precincts, ESTIMATE street-grid
    drawn = []
    for short, org, color in LIVE:
        ids = parse_ids(inst_by_org[org])
        if not ids:
            sys.exit(f'STOP: no mapped precincts for {org}')
        sub = m[m.ward_precinct.isin(ids)]
        if not len(sub):
            sys.exit(f'STOP: mapped precincts for {org} do not intersect Ward 44')
        union = sub.geometry.union_all()
        gpd.GeoSeries([union], crs=m.crs).boundary.plot(
            ax=ax, color='white', linewidth=3.6, zorder=3.0)
        gpd.GeoSeries([union], crs=m.crs).boundary.plot(
            ax=ax, color=color, linewidth=2.1, linestyle=(0, (4, 2)), zorder=3.1)
        pt = union.representative_point()
        ax.annotate(short, (pt.x, pt.y), ha='center', va='center', fontsize=8.5,
                    fontweight='bold', color=color, zorder=8,
                    bbox=dict(boxstyle='round,pad=0.22', fc='white', ec=color,
                              lw=0.9, alpha=0.92))
        drawn.append((short, len(ids)))

    # ward outline
    m4 = draw_outline(ax)

    # ward_precinct labels
    for _, r in m.iterrows():
        if r.geometry.is_empty:
            continue
        pt = r.geometry.representative_point()
        ax.annotate(str(r.ward_precinct), (pt.x, pt.y), ha='center', va='center',
                    fontsize=5.6, color=text_colour(r.fill), zorder=4.5)

    # chambers: stars, distinct marker class from rail squares
    for name, lat, lon, dx, dy, ha in CHAMBERS:
        ax.scatter([lon], [lat], s=300, marker='*', c='#111111',
                   edgecolors='white', linewidths=0.8, zorder=7)
        ax.annotate(name, (lon, lat), xytext=(dx, dy), textcoords='offset points',
                    ha=ha, fontsize=7.2, color='#111111', zorder=8,
                    bbox=dict(boxstyle='round,pad=0.18', fc='white', ec='#111111',
                              lw=0.6, alpha=0.9))

    # transit overlay exactly per f5f convention. Rail markers/labels are lifted
    # above the institution label boxes (zorder 8) so all four squares stay visible;
    # Wellington is nudged clear of the adjacent 44014 precinct label.
    n_bus, n_rail = draw_transit(
        ax, str(TRANSIT_CSV), rail_zorder=8.4, rail_label_zorder=9,
        rail_label_offsets={'Wellington': (6, 10)})

    # faction legend
    fac_handles = [Patch(facecolor=COLORS[f], edgecolor='#444444',
                         label=f'{f} — {labels[f]}') for f in 'ABCDEF']
    leg1 = ax.legend(handles=fac_handles, title='Layer C faction (STRAWMAN)',
                     loc='upper left', fontsize=7.8, title_fontsize=8.6,
                     framealpha=0.92, borderpad=0.55, handlelength=1.5)
    ax.add_artist(leg1)

    # institution legend
    inst_handles = [Line2D([], [], color=c, linewidth=2.1, linestyle=(0, (4, 2)),
                           label=s) for s, _, c in LIVE]
    leg2 = ax.legend(handles=inst_handles,
                     title='institution coverage\nESTIMATE(street-grid)',
                     loc='lower left', bbox_to_anchor=(0.005, 0.12),
                     fontsize=7.6, title_fontsize=8.0,
                     framealpha=0.95, borderpad=0.55, handlelength=2.0)
    ax.add_artist(leg2)

    # chamber legend (star, distinct from rail)
    leg3 = ax.legend(handles=[Line2D([], [], marker='*', linestyle='',
                                     markersize=12, markerfacecolor='#111111',
                                     markeredgecolor='white',
                                     label='chambers (corridor node)')],
                     loc='upper right', fontsize=7.4, framealpha=0.92,
                     borderpad=0.45)
    ax.add_artist(leg3)

    ax.set_axis_off()
    minx, miny, maxx, maxy = m4.total_bounds
    ax.set_xlim(minx - 0.002, maxx + 0.002)
    ax.set_ylim(miny - 0.002, maxy + 0.002)

    fig.suptitle('Ward 44 — Layer C factions x institution coverage',
                 fontsize=15, y=0.972)
    fig.text(0.015, 0.045,
             'STRAWMAN faction labels are analytical, not a recommendation. '
             'Institution coverage outlines are ESTIMATE(street-grid) unions of F4 '
             'mapped precincts from verbatim street descriptions; they are not surveyed boundaries.\n'
             'Chambers are placed at commercial-corridor nodes (ESTIMATE). '
             '2026 data are UNOFFICIAL. Geometry: M1 2023–2024 precincts; '
             'transit: in-ward OSM bus stops + CTA rail.',
             fontsize=7.4, color='#333333', ha='left', va='bottom', linespacing=1.5)

    fig.savefig(str(OUT), dpi=150, bbox_inches='tight')
    plt.close(fig)

    from PIL import Image
    with Image.open(OUT) as im:
        im.verify()
    with Image.open(OUT) as im:
        size = im.size
        mode = im.mode

    print(f'WROTE {OUT}')
    print(f'  factions in legend: 6 (ABCDEF)')
    print(f'  institution outlines drawn: {len(drawn)} -> ' +
          ', '.join(f'{s}({n} pct)' for s, n in drawn))
    print(f'  chambers: {len(CHAMBERS)} -> ' + ', '.join(c[0] for c in CHAMBERS))
    print(f'  transit: {n_bus} in-ward bus stops + {n_rail} rail stations')
    print(f'  PIL OK: {size[0]}x{size[1]} {mode}')
    assert len(drawn) >= 4, 'need >=4 institution outlines'
    assert n_rail == 4, f'expected 4 in-ward rail stations, got {n_rail}'
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
