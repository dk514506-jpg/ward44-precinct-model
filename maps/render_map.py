#!/usr/bin/env python
"""Reusable Ward 44 precinct choropleth renderer (headless).

Univariate:
  ~/miniconda/bin/python maps/render_map.py \
      --table tables/w44_precinct_master.csv --column bch_2024_yes_pct \
      --geometry M1 --output maps/out.png --title "BCH Yes % (2024)" --cmap YlGnBu

Bivariate (3x3 joint classes):
  ~/miniconda/bin/python maps/render_map.py \
      --table tables/w44_signals_precincts.csv --column crime_rate_per_1000 \
      --bivariate-table tables/w44_acs_precincts.csv \
      --bivariate-y median_hh_income_est \
      --output maps/f6a_crime_income.png --title "Crime x Income" \
      --x-label "crime rate per 1,000 residents" \
      --y-label "median household income ($)" \
      --annotate

Reads the pinned verified/stage-1 precinct zips directly (no unzip needed), merges the
requested table on ward_precinct, and draws the ward outline from M4. Missing values are
grey. Exit code 0 on a written PNG; PIL verification is a separate step.

Bivariate mode classifies each variable into rank terciles (21 precincts -> 7 per class,
ties broken deterministically by value then ward_precinct) and fills each polygon with one
of nine joint-class colours on a fixed 3x3 palette. The legend is an inset matrix; the
tercile break values are printed under the map and summarised on stdout.
"""
import argparse
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from matplotlib.patches import Rectangle, Patch
from matplotlib.lines import Line2D
import geopandas as gpd
import pandas as pd

ROOT = '/home/greenknight/ward44-model'
GEOM = {
    'M1': f'zip://{ROOT}/verified/stage-1/M1-precincts-2023-2024.zip',
    'M2': f'zip://{ROOT}/verified/stage-1/M2-precincts-2025.zip',
}

# 3x3 bivariate palette, indexed [y_class][x_class] with class 0 = low.
# Rows run low->high y; columns run low->high x. Grey = both low, deep blue = both high.
BIVAR = [
    ['#e8e8e8', '#ace4e4', '#5ac8c8'],
    ['#dfb0d6', '#a5add3', '#5698b9'],
    ['#be64ac', '#8c62aa', '#3b4994'],
]
# Missing-data fill: hatched warm grey, deliberately outside the 9-colour ramp.
MISSING_FILL = '#c8b9a6'


def load_geom(gen):
    g = gpd.read_file(GEOM[gen])
    g = g[g.ward == 44].copy()
    g['ward_precinct'] = g.ward_preci.astype(int)
    g['geometry'] = g.geometry.make_valid()
    return g[['ward_precinct', 'geometry']]


def rank_terciles(s):
    """Assign 0/1/2 classes with 7 precincts each; ties broken by value then index."""
    s = pd.to_numeric(s, errors='coerce')
    valid = s.dropna()
    ranks = valid.rank(method='first')
    cls = pd.qcut(ranks, 3, labels=[0, 1, 2]).astype(int)
    out = pd.Series(pd.NA, index=s.index, dtype='Int64')
    out.loc[cls.index] = cls.values
    breaks = [float(valid[cls == k].min()) for k in (0, 1, 2)]
    return out, breaks


def text_colour(hexfill):
    r, g, b = (int(hexfill[i:i + 2], 16) for i in (1, 3, 5))
    return 'white' if (0.299 * r + 0.587 * g + 0.114 * b) < 140 else '#222222'


def draw_outline(ax):
    m4 = gpd.read_file(f'{ROOT}/verified/stage-1/M4-ward44-boundary.geojson')
    m4.boundary.plot(ax=ax, color='black', linewidth=1.6)
    return m4


def draw_transit(ax, path, rail_zorder=6, rail_label_zorder=7,
                 rail_label_offset=(5, 4), rail_label_offsets=None):
    """Overlay in-ward bus stops (blue circles) and rail stations (red squares).

    rail_label_offsets maps a station name to an (x, y) label offset in points,
    overriding rail_label_offset for that station.
    """
    t = pd.read_csv(path)
    t = t[t.in_ward.astype(str).str.lower().isin(['true', '1', 'yes'])]
    bus, rail = t[t.type == 'bus'], t[t.type == 'rail']
    ax.scatter(bus.lon, bus.lat, s=9, marker='o', c='#1f6fe0',
               edgecolors='white', linewidths=0.25, zorder=5)
    ax.scatter(rail.lon, rail.lat, s=52, marker='s', c='#d62728',
               edgecolors='white', linewidths=0.6, zorder=rail_zorder)
    overrides = rail_label_offsets or {}
    for _, r in rail.iterrows():
        ax.annotate(r['name'], (r.lon, r.lat),
                    xytext=overrides.get(r['name'], rail_label_offset),
                    textcoords='offset points', fontsize=6.3, color='#111111',
                    zorder=rail_label_zorder,
                    bbox=dict(boxstyle='round,pad=0.16', fc='white', ec='none',
                              alpha=0.75))
    handles = [
        Line2D([], [], marker='o', linestyle='', markersize=5,
               markerfacecolor='#1f6fe0', markeredgecolor='white',
               label='bus stops'),
        Line2D([], [], marker='s', linestyle='', markersize=6,
               markerfacecolor='#d62728', markeredgecolor='white', label='rail'),
    ]
    leg = ax.legend(handles=handles, title='transit', loc='lower left',
                    fontsize=7, title_fontsize=7.5, framealpha=0.85,
                    borderpad=0.5, handletextpad=0.5)
    ax.add_artist(leg)
    return len(bus), len(rail)


def annotate_notdata(ax, m, mask, label):
    """Write the not-data label on each selected polygon."""
    import textwrap
    wrapped = textwrap.fill(label, 15)
    for _, r in m[mask].iterrows():
        if r.geometry.is_empty:
            continue
        pt = r.geometry.representative_point()
        ax.annotate(wrapped, (pt.x, pt.y), xytext=(0, -9),
                    textcoords='offset points', ha='center', va='top',
                    fontsize=6.2, color='#3f3f3f', style='italic', zorder=8)


def notdata_legend(ax, label):
    handle = Patch(facecolor='#c8c8c8', edgecolor='#555555', hatch='///',
                   label=label)
    leg = ax.legend(handles=[handle], loc='lower right', fontsize=7,
                    framealpha=0.85)
    ax.add_artist(leg)
    return leg


def draw_bivariate_legend(lax, xlab, ylab):
    for yi in range(3):
        for xi in range(3):
            lax.add_patch(Rectangle((xi, yi), 1, 1,
                                    facecolor=BIVAR[yi][xi], edgecolor='white',
                                    linewidth=1.0))
    lax.set_xlim(0, 3)
    lax.set_ylim(0, 3)
    lax.set_xticks([0.5, 1.5, 2.5])
    lax.set_yticks([0.5, 1.5, 2.5])
    lax.set_xticklabels(['low', 'mid', 'high'], fontsize=8)
    lax.set_yticklabels(['low', 'mid', 'high'], fontsize=8)
    lax.set_xlabel(xlab, fontsize=8, labelpad=6, wrap=True)
    lax.set_ylabel(ylab, fontsize=8, labelpad=6, wrap=True)
    lax.tick_params(length=0)
    for sp in lax.spines.values():
        sp.set_visible(False)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--table', required=True)
    ap.add_argument('--column', required=True)
    ap.add_argument('--geometry', choices=['M1', 'M2'], default='M2')
    ap.add_argument('--output', required=True)
    ap.add_argument('--title', default='')
    ap.add_argument('--cmap', default='viridis')
    ap.add_argument('--label', default=None)
    ap.add_argument('--center', type=float, default=None,
                    help='center value for a diverging norm (e.g. 0 for swing)')
    ap.add_argument('--dpi', type=int, default=150)
    # bivariate options
    ap.add_argument('--bivariate-y', default=None,
                    help='column name for the second (y) variable; enables bivariate mode')
    ap.add_argument('--bivariate-table', default=None,
                    help='table holding --bivariate-y (defaults to --table)')
    ap.add_argument('--x-label', default=None)
    ap.add_argument('--y-label', default=None)
    ap.add_argument('--annotate', action='store_true',
                    help='label each polygon with its precinct number')
    # overlay / not-data options (bundle 3)
    ap.add_argument('--transit', action='store_true',
                    help='overlay in-ward bus stops and rail stations')
    ap.add_argument('--transit-table',
                    default=f'{ROOT}/tables/w44_transit_points.csv')
    ap.add_argument('--notdata-label', default=None,
                    help='label missing polygons and hatch them grey')
    ap.add_argument('--notdata-color', default='#c8c8c8')
    ap.add_argument('--bivar-missing-color', default=MISSING_FILL,
                    help='fill for unclassified precincts in bivariate mode')
    args = ap.parse_args(argv)

    df = pd.read_csv(args.table, comment='#')
    if args.column not in df.columns:
        sys.exit(f'column {args.column!r} not in {args.table}')
    if 'ward_precinct' not in df.columns:
        sys.exit('table has no ward_precinct column')
    df['ward_precinct'] = df.ward_precinct.astype(int)
    df[args.column] = pd.to_numeric(df[args.column], errors='coerce')

    g = load_geom(args.geometry)

    if args.bivariate_y:
        ytab = pd.read_csv(args.bivariate_table or args.table, comment='#')
        if args.bivariate_y not in ytab.columns:
            sys.exit(f'column {args.bivariate_y!r} not in {args.bivariate_table or args.table}')
        ytab = ytab[['ward_precinct', args.bivariate_y]].copy()
        ytab['ward_precinct'] = ytab.ward_precinct.astype(int)
        ytab[args.bivariate_y] = pd.to_numeric(ytab[args.bivariate_y], errors='coerce')

        d = df[['ward_precinct', args.column]].merge(
            ytab, on='ward_precinct', how='outer', validate='one_to_one')
        m = g.merge(d, on='ward_precinct', how='left', validate='one_to_one')
        assert len(m) == 21, f'expected 21 W44 precincts, got {len(m)}'

        m['xcls'], xbreaks = rank_terciles(m[args.column])
        m['ycls'], ybreaks = rank_terciles(m[args.bivariate_y])
        m['fill'] = [BIVAR[int(y)][int(x)] if pd.notna(x) and pd.notna(y)
                     else args.bivar_missing_color
                     for x, y in zip(m.xcls, m.ycls)]
        nmiss = int((m.xcls.isna() | m.ycls.isna()).sum())
        missmask = m.xcls.isna() | m.ycls.isna()

        fig = plt.figure(figsize=(12, 8.5))
        gs = fig.add_gridspec(1, 2, width_ratios=[1.55, 1], left=0.02, right=0.97,
                              bottom=0.13, top=0.93, wspace=0.05)
        ax = fig.add_subplot(gs[0, 0])
        lax = fig.add_subplot(gs[0, 1])

        m.plot(ax=ax, color=m.fill, edgecolor='white', linewidth=0.6, zorder=1)
        miss = m[missmask]
        if len(miss):
            miss.plot(ax=ax, color=args.bivar_missing_color, hatch='///',
                      edgecolor='white', linewidth=0.6, zorder=2)
        draw_outline(ax)
        if args.transit:
            draw_transit(ax, args.transit_table)
        if args.notdata_label and nmiss:
            annotate_notdata(ax, m, missmask, args.notdata_label)
            notdata_legend(ax, args.notdata_label)

        if args.annotate:
            for _, r in m.iterrows():
                if r.geometry.is_empty:
                    continue
                pt = r.geometry.representative_point()
                lab = f'{r.ward_precinct % 1000:02d}'
                ax.annotate(lab, (pt.x, pt.y), ha='center', va='center',
                            fontsize=6.5, color=text_colour(r.fill))

        ax.set_axis_off()
        m4 = gpd.read_file(f'{ROOT}/verified/stage-1/M4-ward44-boundary.geojson')
        minx, miny, maxx, maxy = m4.total_bounds
        ax.set_xlim(minx - 0.002, maxx + 0.002)
        ax.set_ylim(miny - 0.002, maxy + 0.002)
        fig.suptitle(args.title or f'{args.column} x {args.bivariate_y} ({args.geometry})',
                     fontsize=14, y=0.97)

        xf = lambda v: f'{v:,.0f}' if abs(v) >= 100 else f'{v:.2f}'
        yf = xf
        draw_bivariate_legend(lax, args.x_label or args.column,
                              args.y_label or args.bivariate_y)
        lax.set_position([0.62, 0.34, 0.20, 0.24])
        lax.set_title('joint class', fontsize=9, pad=6)

        miss_name = 'grey hatch = no data' if args.notdata_label else 'tan = no data'
        note = (f'{miss_name} ({nmiss} precincts)' if nmiss
                else 'all 21 precincts classified')
        lax.text(0.5, 1.30, note, transform=lax.transAxes, fontsize=7.5,
                 color='#333333', ha='center')

        fig.text(0.03, 0.055,
                 f'x = {args.x_label or args.column}  |  rank thirds: '
                 f'{xf(xbreaks[0])}–{xf(xbreaks[1])} / {xf(xbreaks[1])}–{xf(xbreaks[2])} / '
                 f'{xf(xbreaks[2])}+\n'
                 f'y = {args.y_label or args.bivariate_y}  |  rank thirds: '
                 f'{yf(ybreaks[0])}–{yf(ybreaks[1])} / {yf(ybreaks[1])}–{yf(ybreaks[2])} / '
                 f'{yf(ybreaks[2])}+',
                 fontsize=8, va='bottom', color='#333333', linespacing=1.6)

        fig.savefig(args.output, dpi=args.dpi, bbox_inches='tight')
        plt.close(fig)

        counts = (m.dropna(subset=['xcls', 'ycls'])
                    .groupby(['ycls', 'xcls']).size().to_dict())
        print(f'WROTE {args.output} | {args.geometry} | {args.column} x {args.bivariate_y} '
              f'| n={int((m.xcls.notna() & m.ycls.notna()).sum())} missing={nmiss} | classes={counts} '
              f'| xbreaks={xbreaks} ybreaks={ybreaks}')
        return 0

    df = df[['ward_precinct', args.column]].copy()
    m = g.merge(df, on='ward_precinct', how='left', validate='one_to_one')
    assert len(m) == 21, f'expected 21 W44 precincts, got {len(m)}'
    vals = m[args.column]

    norm = None
    if args.center is not None and vals.notna().any():
        vmin, vmax = float(vals.min()), float(vals.max())
        if vmin < args.center < vmax:
            norm = TwoSlopeNorm(vmin=vmin, vcenter=args.center, vmax=vmax)

    fig, ax = plt.subplots(figsize=(9, 8))
    m.plot(column=args.column, ax=ax, cmap=args.cmap, norm=norm, legend=False,
           edgecolor='white', linewidth=0.5, zorder=1)
    missmask = m[args.column].isna()
    if missmask.any():
        m[missmask].plot(ax=ax, color=args.notdata_color, hatch='///',
                         edgecolor='white', linewidth=0.5, zorder=2)
    m4 = draw_outline(ax)
    if args.transit:
        draw_transit(ax, args.transit_table)
    if args.notdata_label and missmask.any():
        annotate_notdata(ax, m, missmask, args.notdata_label)
        notdata_legend(ax, args.notdata_label)

    sm = plt.cm.ScalarMappable(
        cmap=plt.get_cmap(args.cmap),
        norm=norm if norm is not None else plt.Normalize(vmin=float(vals.min()),
                                                         vmax=float(vals.max())))
    sm.set_array([])
    cb = fig.colorbar(sm, ax=ax, fraction=0.035, pad=0.02)
    cb.set_label(args.label or args.column, fontsize=10)
    ax.set_title(args.title or f'{args.column} ({args.geometry})', fontsize=13)
    ax.set_axis_off()
    minx, miny, maxx, maxy = m4.total_bounds
    ax.set_xlim(minx - 0.002, maxx + 0.002)
    ax.set_ylim(miny - 0.002, maxy + 0.002)
    fig.tight_layout()
    fig.savefig(args.output, dpi=args.dpi, bbox_inches='tight')
    plt.close(fig)
    print(f'WROTE {args.output} | {args.geometry} | {args.column} | '
          f'n={vals.notna().sum()} min={vals.min():.4g} max={vals.max():.4g}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
