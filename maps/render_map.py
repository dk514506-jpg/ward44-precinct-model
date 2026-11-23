#!/usr/bin/env python
"""Reusable Ward 44 precinct choropleth renderer (headless).

Usage:
  ~/miniconda/bin/python maps/render_map.py \
      --table tables/w44_precinct_master.csv --column bch_2024_yes_pct \
      --geometry M1 --output maps/out.png --title "BCH Yes % (2024)" --cmap YlGnBu

Reads the pinned verified/stage-1 precinct zips directly (no unzip needed), merges the
requested table on ward_precinct, and draws the ward outline from M4. Missing values are
grey. Exit code 0 on a written PNG; PIL verification is a separate step.
"""
import argparse
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
import geopandas as gpd
import pandas as pd

ROOT = '/home/greenknight/ward44-model'
GEOM = {
    'M1': f'zip://{ROOT}/verified/stage-1/M1-precincts-2023-2024.zip',
    'M2': f'zip://{ROOT}/verified/stage-1/M2-precincts-2025.zip',
}


def load_geom(gen):
    g = gpd.read_file(GEOM[gen])
    g = g[g.ward == 44].copy()
    g['ward_precinct'] = g.ward_preci.astype(int)
    g['geometry'] = g.geometry.make_valid()
    return g[['ward_precinct', 'geometry']]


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
    args = ap.parse_args(argv)

    df = pd.read_csv(args.table, comment='#')
    if args.column not in df.columns:
        sys.exit(f'column {args.column!r} not in {args.table}')
    if 'ward_precinct' not in df.columns:
        sys.exit('table has no ward_precinct column')
    df = df[['ward_precinct', args.column]].copy()
    df['ward_precinct'] = df.ward_precinct.astype(int)
    df[args.column] = pd.to_numeric(df[args.column], errors='coerce')

    g = load_geom(args.geometry)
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
           edgecolor='white', linewidth=0.5,
           missing_kwds={'color': '#d9d9d9', 'edgecolor': 'white', 'label': 'missing'})
    m4 = gpd.read_file(f'{ROOT}/verified/stage-1/M4-ward44-boundary.geojson')
    m4.boundary.plot(ax=ax, color='black', linewidth=1.6)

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
