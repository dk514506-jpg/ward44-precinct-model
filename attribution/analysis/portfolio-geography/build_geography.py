#!/usr/bin/env python3
"""Deterministic precinct/practitioner geography build for CHARGE-ATTR-PORTFOLIO-GEOGRAPHY-v1.

Facts-only. No network. Reads gated disk artifacts only.
Usage: build_geography.py --out <dir> [--phase pip|full]
Geometry source: verified/stage-1/M2-precincts-2025.zip (extracted read-only) and
M4-ward44-boundary.geojson. The zip is extracted to a scratch dir, never to the repo tree.
"""
import argparse, glob, hashlib, os, sys, zipfile, tempfile, shutil
import numpy as np
import pandas as pd
import geopandas as gpd
from shapely.strtree import STRtree
from shapely.ops import nearest_points

BASE = '/home/greenknight/ward44-model'
APPR_TOL_M = 10.0
RULING = ("APPROX-BOUNDARY(<=10.0m,EPSG:26916); assigned-to-containing-polygon and FLAGGED per A-CRS; "
          "ruling=NOT-projection-slip; rigid ~6.37m perpendicular point-to-boundary offset "
          "(919pts std 0.013m) = address-point vs street-centerline boundary geometry; see close-portfolio-geography.md")


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def load_precincts(geodir):
    zp = BASE + '/verified/stage-1/M2-precincts-2025.zip'
    os.makedirs(geodir, exist_ok=True)
    with zipfile.ZipFile(zp) as z:
        shp = [n for n in z.namelist() if n.endswith('.shp')][0]
        if not os.path.exists(os.path.join(geodir, shp)):
            z.extractall(geodir)
    g = gpd.read_file(os.path.join(geodir, shp))
    g['geometry'] = g.geometry.buffer(0)
    return g


def build_pip(outdir, geodir):
    prec = load_precincts(geodir)
    b = prec.total_bounds  # Chicago precinct extent = the Chicago/Cook bounding box
    lo0, la0, lo1, la1 = b[0], b[1], b[2], b[3]

    cp = pd.read_csv(BASE + '/attribution/analysis/cluster-portfolio/cluster_portfolio.csv',
                     dtype={'cluster_id': str})
    cache = pd.read_csv(BASE + '/attribution/captures/geocache-cluster-addresses.csv', dtype=str)
    cache['lon_f'] = pd.to_numeric(cache['lon'], errors='coerce')
    cache['lat_f'] = pd.to_numeric(cache['lat'], errors='coerce')

    # explicit axis-swap guard (Chicago: lon<0, lat>0; a swapped pair is lat<0)
    swap = ((cache['lon_f'].between(40, 43)) & (cache['lat_f'].between(-90, -85))).sum()

    prec26 = prec.to_crs(26916)
    geoms = list(prec26.geometry)
    pids = list(prec26['ward_preci'].astype(str))
    tree = STRtree(geoms)

    cin = cache.set_index('cluster_id')
    rows = []
    dists = []
    for cid in cp['cluster_id']:
        r = {'cluster_id': cid}
        if cid not in cin.index:
            r.update(match_status='NOT-GEOCODED', in_bbox='', precinct_id='', pip_status='NOT-ASSIGNED',
                     not_assigned_reason='NO-ADDRESS', distance_to_boundary_m='', approx_boundary='',
                     distance_ruling='', lon='', lat='')
            rows.append(r); continue
        c = cin.loc[cid]
        if isinstance(c, pd.DataFrame):  # safety, should not happen
            c = c.iloc[0]
        ms = c['match_status']
        lon = c['lon_f']; lat = c['lat_f']
        r.update(match_status=ms, lon=c['lon'], lat=c['lat'])
        if pd.isna(lon) or pd.isna(lat):
            r.update(in_bbox='', precinct_id='', pip_status='NOT-ASSIGNED',
                     not_assigned_reason='NO-GEOMATCH', distance_to_boundary_m='',
                     approx_boundary='', distance_ruling='')
            rows.append(r); continue
        inb = (lo0 <= lon <= lo1) and (la0 <= lat <= la1)
        r['in_bbox'] = 'TRUE' if inb else 'FALSE'
        if not inb:
            r.update(precinct_id='', pip_status='NOT-ASSIGNED', not_assigned_reason='OUT-OF-BBOX',
                     distance_to_boundary_m='', approx_boundary='', distance_ruling='')
            rows.append(r); continue
        pt = gpd.GeoSeries([gpd.points_from_xy([lon], [lat], crs=4326)[0]], crs=4326).to_crs(26916)[0]
        cand = tree.query(pt)
        cont = [j for j in cand if geoms[j].contains(pt)]
        if not cont:
            r.update(precinct_id='', pip_status='NOT-ASSIGNED', not_assigned_reason='OUTSIDE-ALL-PRECINCTS',
                     distance_to_boundary_m='', approx_boundary='', distance_ruling='')
            rows.append(r); continue
        j = min(cont, key=lambda k: geoms[k].area)
        d = float(geoms[j].boundary.distance(pt))
        dists.append(d)
        approx = d <= APPR_TOL_M
        r.update(precinct_id=pids[j],
                 pip_status='APPROX-BOUNDARY' if approx else 'ASSIGNED',
                 not_assigned_reason='',
                 distance_to_boundary_m=f'{d:.6f}',
                 approx_boundary='TRUE' if approx else 'FALSE',
                 distance_ruling=RULING if approx else '')
        rows.append(r)

    audit = pd.DataFrame(rows, columns=['cluster_id', 'match_status', 'in_bbox', 'precinct_id', 'pip_status',
                                        'not_assigned_reason', 'distance_to_boundary_m', 'approx_boundary',
                                        'distance_ruling', 'lon', 'lat'])
    audit = audit.sort_values('cluster_id', kind='mergesort').reset_index(drop=True)
    audit.to_csv(os.path.join(outdir, 'pip_audit.csv'), index=False)

    stats = {
        'bbox': [lo0, la0, lo1, la1],
        'axis_swap_suspect_rows': int(swap),
        'total_clusters': len(cp),
        'match_status': {k: int(v) for k, v in audit['match_status'].value_counts().items()},
        'in_bbox': {k: int(v) for k, v in audit['in_bbox'].value_counts().items()},
        'pip_status': {k: int(v) for k, v in audit['pip_status'].value_counts().items()},
        'not_assigned_reason': {k: int(v) for k, v in audit['not_assigned_reason'].value_counts().items()},
        'distance': None,
    }
    dd = pd.Series(dists, dtype=float)
    if len(dd):
        stats['distance'] = {
            'n_assigned': int(len(dd)),
            'min': round(float(dd.min()), 3),
            'deciles': {f'p{int(q*100)}': round(float(dd.quantile(q)), 3) for q in
                        [0, .1, .2, .3, .4, .5, .6, .7, .8, .9, .95, .99, 1.0]},
            'within_10m': int((dd <= APPR_TOL_M).sum()),
            'bins': {k: int(v) for k, v in pd.cut(dd, bins=[0, 1, 2, 5, 10, 20, 50, 100, 250, 500,
                                                            1000, np.inf],
                                                  labels=['<=1', '1-2', '2-5', '5-10', '10-20', '20-50',
                                                          '50-100', '100-250', '250-500', '500-1000', '>1000'],
                                                  include_lowest=True, right=True).value_counts().sort_index().items()},
        }
    return audit, stats


def build_rollup(outdir, audit):
    cp = pd.read_csv(BASE + '/attribution/analysis/cluster-portfolio/cluster_portfolio.csv', dtype=str)
    cp['pin10_count'] = cp['pin10_count'].astype(int)
    cp['dollars'] = cp['reduction_certified_dollars'].astype(float)

    a = audit[['cluster_id', 'precinct_id', 'pip_status']]
    a = a[a['precinct_id'] != '']
    m = cp.merge(a, on='cluster_id', how='inner')

    prec_all = load_precincts(os.environ.get('GEO_DIR', '/tmp/ppg_geo'))
    ward = gpd.read_file(BASE + '/verified/stage-1/M4-ward44-boundary.geojson').to_crs(26916)
    prec26 = prec_all.to_crs(26916)
    wind = ward.union_all() if hasattr(ward, 'union_all') else ward.unary_union
    inw = {}
    for pid, geom in zip(prec26['ward_preci'].astype(str), prec26.geometry):
        inw[pid] = 'TRUE' if geom.intersection(wind).area > 0 else 'FALSE'

    rows = []
    for pid in sorted(prec26['ward_preci'].astype(str)):
        sub = m[m['precinct_id'] == pid]
        owners = set()
        for s in sub['owner_names'].dropna():
            for o in str(s).split('; '):
                if o != '':
                    owners.add(o)
        rows.append({
            'precinct_id': pid,
            'pin10_count': int(sub['pin10_count'].sum()),
            'cluster_count': int(len(sub)),
            'reduction_certified_dollars': f"{sub['dollars'].sum():.2f}",
            'owner_string_count': int(len(owners)),
            'in_ward44': inw[pid],
            'data_status': 'DATA' if len(sub) else 'NO-DATA',
        })
    roll = pd.DataFrame(rows).sort_values('precinct_id', kind='mergesort').reset_index(drop=True)
    roll.to_csv(os.path.join(outdir, 'precinct_rollup.csv'), index=False)

    assigned_dollars = float(m['dollars'].sum())
    citywide = float(cp['dollars'].sum())
    stats = {
        'citywide_dollars': f'{citywide:.2f}',
        'assigned_dollars': f'{assigned_dollars:.2f}',
        'unassigned_dollars': f'{citywide - assigned_dollars:.2f}',
        'assigned_clusters': int(len(m)),
        'precincts_total': int(len(roll)),
        'precincts_data': int((roll['data_status'] == 'DATA').sum()),
        'precincts_nodata': int((roll['data_status'] == 'NO-DATA').sum()),
        'in_ward44_precincts': int((roll['in_ward44'] == 'TRUE').sum()),
        'sum_pin10_assigned': int(m['pin10_count'].sum()),
    }
    return roll, stats


def build_practitioner(outdir, audit):
    bo = pd.read_csv(BASE + '/attribution/behavior/practitioner_by_owner.csv', dtype=str)
    ov = pd.read_csv(BASE + '/attribution/behavior/practitioner_overlap.csv', dtype=str)
    cp = pd.read_csv(BASE + '/attribution/analysis/cluster-portfolio/cluster_portfolio.csv', dtype=str)
    pin = pd.read_csv(BASE + '/attribution/analysis/cluster-portfolio/pin10_cluster_map.csv', dtype=str)

    owner2clusters = {}
    for cid, s in zip(cp['cluster_id'], cp['owner_names'].fillna('')):
        for o in str(s).split('; '):
            if o != '':
                owner2clusters.setdefault(o, set()).add(cid)
    cluster2pins = {}
    for p, cid in zip(pin['pin10'], pin['cluster_id']):
        cluster2pins.setdefault(cid, set()).add(p)
    cl2prec = dict(zip(audit['cluster_id'], audit['precinct_id']))
    cl_assigned = dict(zip(audit['cluster_id'], audit['pip_status'] != 'NOT-ASSIGNED'))

    overlap_keys = set(ov['practitioner_key'])

    def joinuniq(series):
        vals = sorted(set(v for v in series if isinstance(v, str) and v != '' and v != 'nan'))
        return ' | '.join(vals)

    rows = []
    for key, g in bo.groupby('practitioner_key', sort=True):
        owners = set(g['owner_name'])
        clusters = set()
        for o in owners:
            clusters |= owner2clusters.get(o, set())
        pins = set()
        for c in clusters:
            pins |= cluster2pins.get(c, set())
        precs = set(cl2prec[c] for c in clusters if cl_assigned.get(c) and cl2prec.get(c))
        notass = sum(1 for c in clusters if not cl_assigned.get(c))
        notes = joinuniq(g['nonadditive_note'])
        rows.append({
            'practitioner_key': key,
            'cohort': 'IN-OVERLAP' if key in overlap_keys else 'BY-OWNER-ONLY',
            'attorney_lastname_as_filed': joinuniq(g['attorney_lastname_as_filed']),
            'attorney_firmname_as_filed': joinuniq(g['attorney_firmname_as_filed']),
            'agent_name_as_filed': joinuniq(g['agent_name_as_filed']),
            'role_class': joinuniq(g['role_class']),
            'distinct_owner_strings': len(owners),
            'distinct_pin10s': len(pins),
            'distinct_clusters': len(clusters),
            'distinct_clusters_not_assigned': notass,
            'distinct_precincts': len(precs),
            'owner_row_count': len(g),
            'decision_row_count_nonadditive': int(pd.to_numeric(g['decision_row_count'], errors='coerce').fillna(0).sum()),
            'win_count_nonadditive': int(pd.to_numeric(g['win_count'], errors='coerce').fillna(0).sum()),
            'flat_count_nonadditive': int(pd.to_numeric(g['flat_count'], errors='coerce').fillna(0).sum()),
            'loss_count_nonadditive': int(pd.to_numeric(g['loss_count'], errors='coerce').fillna(0).sum()),
            'nonadditive_note': notes,
        })
    pg = pd.DataFrame(rows).sort_values('practitioner_key', kind='mergesort').reset_index(drop=True)
    pg.to_csv(os.path.join(outdir, 'practitioner_geography.csv'), index=False)

    ge2 = pg[pg['distinct_precincts'] >= 2]
    pg['_dp'] = pd.to_numeric(pg['distinct_precincts'], errors='coerce')
    maxspread = int(pg['_dp'].max()) if len(pg) else 0
    top = pg[pg['_dp'] == maxspread]
    named = pg[pg['practitioner_key'].str.replace('|', '', regex=False).str.strip() != '']
    named_max = int(named['_dp'].max()) if len(named) else 0
    named_top = named[named['_dp'] == named_max]
    stats = {
        'practitioners_total': int(len(pg)),
        'cohort_in_overlap': int((pg['cohort'] == 'IN-OVERLAP').sum()),
        'cohort_by_owner_only': int((pg['cohort'] == 'BY-OWNER-ONLY').sum()),
        'practitioners_ge2_precincts': int(len(ge2)),
        'max_spread_overall': maxspread,
        'max_spread_overall_keys': top['practitioner_key'].tolist(),
        'max_spread_named': named_max,
        'max_spread_named_keys': named_top['practitioner_key'].tolist(),
    }
    # verbatim owner lists for the max-spread overall and max-spread named keys
    lines = []
    for label, frame in [('MAX-SPREAD-OVERALL', top), ('MAX-SPREAD-NAMED', named_top)]:
        for key in frame['practitioner_key']:
            owners = sorted(set(bo[bo['practitioner_key'] == key]['owner_name']))
            lines.append(f'# {label} | practitioner_key={key!r} | distinct_precincts={int(frame[frame["practitioner_key"]==key]["_dp"].iloc[0])} | owner_count={len(owners)}')
            lines.extend(owners)
            lines.append('')
    with open(os.path.join(outdir, 'maxspread_owner_list.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    return pg, stats, {}


def render_choropleth(outdir, roll, geodir):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.colors import Normalize

    prec = load_precincts(geodir)
    prec['ward_preci'] = prec['ward_preci'].astype(str)
    g = prec.merge(roll, left_on='ward_preci', right_on='precinct_id', how='left')

    def draw(col, fname, title, cbar_label):
        fig, ax = plt.subplots(figsize=(13, 13))
        nod = g[g['data_status'] == 'NO-DATA']
        if len(nod):
            nod.plot(ax=ax, color='#d9d9d9', edgecolor='#999999', linewidth=0.15, zorder=1)
        dat = g[g['data_status'] == 'DATA'].copy()
        dat[col] = dat[col].astype(float)
        dat.plot(ax=ax, column=col, cmap='YlOrRd', edgecolor='#666666', linewidth=0.12,
                 legend=True,
                 legend_kwds={'label': cbar_label, 'shrink': 0.55},
                 norm=Normalize(vmin=float(dat[col].min()), vmax=float(dat[col].max())), zorder=2)
        ax.set_title(title, fontsize=10)
        ax.set_axis_off()
        fig.savefig(os.path.join(outdir, fname), dpi=150, bbox_inches='tight',
                    metadata={'Software': None, 'Creation Time': None})
        plt.close(fig)

    assigned_dollars = pd.to_numeric(roll['reduction_certified_dollars'], errors='coerce').sum()
    n_data = int((roll['data_status'] == 'DATA').sum())
    n_nod = int((roll['data_status'] == 'NO-DATA').sum())
    draw('reduction_certified_dollars', 'precinct_choropleth_reduction.png',
         ('reduction_certified_dollars by owner MAILING-address precinct (2025 precincts, EPSG:4326 render)\n'
          f'denominator: assigned subset ${assigned_dollars:,.2f} across '
          f'{n_data} precincts; grey = NO-DATA ('
          f'{n_nod} precincts, 0 assigned owners)'),
         'reduction_certified_dollars ($)')
    draw('owner_string_count', 'precinct_choropleth_owner_count.png',
         ('distinct owner-strings by owner MAILING-address precinct (2025 precincts, EPSG:4326 render)\n'
          f'denominator: {int(roll["owner_string_count"].sum())} owner-string-per-precinct occurrences across '
          f'{n_data} precincts; grey = NO-DATA'),
         'distinct owner strings')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--phase', default='full', choices=['pip', 'full'])
    ap.add_argument('--geodir', default='/tmp/ppg_geo')
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    os.environ['GEO_DIR'] = args.geodir

    audit, stats = build_pip(args.out, args.geodir)
    print('PIP', stats)
    if args.phase == 'pip':
        return
    roll, rstats = build_rollup(args.out, audit)
    print('ROLLUP', rstats)
    pg, pstats, owner_lists = build_practitioner(args.out, audit)
    print('PRACT', pstats)
    for k, v in owner_lists.items():
        print('MAXSPREAD_OWNERS', repr(k), len(v), json_dump(v))
    render_choropleth(args.out, roll, args.geodir)
    print('DONE')


def json_dump(v):
    import json
    return json.dumps(v, ensure_ascii=False)


if __name__ == '__main__':
    main()
