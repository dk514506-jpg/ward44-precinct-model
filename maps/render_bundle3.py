#!/usr/bin/env python
"""Render Map Bundle 3 (10 candidate-support maps, transit overlay on all).

Run:  ~/miniconda/bin/python maps/render_bundle3.py
Each map calls maps/render_map.py; M1 (2023-2024) precinct geometry; all maps
carry the in-ward bus-stop / rail-station overlay.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path('/home/greenknight/ward44-model')
TABLE = ROOT / 'tables/w44_support_map3.csv'
TRANSIT = ROOT / 'tables/w44_transit_points.csv'
OUT = ROOT / 'maps'
ND = 'outside Subdistrict 4A'

MAPS = [
    # president contest (121), all 21 precincts
    dict(output='g1_biggs_tally.png', column='biggs_votes', cmap='YlOrRd',
         title='Biggs votes by precinct — Board President (UNOFFICIAL)',
         label='Biggs votes'),
    dict(output='g2_biggs_pct.png', column='biggs_pct', cmap='YlGnBu',
         title='Biggs share of contest-121 ballots (UNOFFICIAL)',
         label='Biggs % of contest-121 ballots'),
    dict(output='g3_dominguez_tally.png', column='dominguez_votes', cmap='YlOrRd',
         title='Dominguez votes by precinct — Board President (UNOFFICIAL)',
         label='Dominguez votes'),
    dict(output='g4_dominguez_pct.png', column='dominguez_pct', cmap='YlGnBu',
         title='Dominguez share of contest-121 ballots (UNOFFICIAL)',
         label='Dominguez % of contest-121 ballots'),
    # subdistrict 4A (contest 128), 18 of 21 precincts
    dict(output='g5_zaccor_tally.png', column='zaccor_votes', cmap='YlOrRd',
         title='Zaccor votes by precinct — Subdistrict 4A (UNOFFICIAL)',
         label='Zaccor votes', notdata=True),
    dict(output='g6_zaccor_pct.png', column='zaccor_pct', cmap='YlGnBu',
         title='Zaccor share of 4A ballots (UNOFFICIAL)',
         label='Zaccor % of Subdistrict 4A ballots', notdata=True),
    dict(output='g7_sherratt_tally.png', column='sherratt_votes', cmap='YlOrRd',
         title='Sherratt votes by precinct — Subdistrict 4A (UNOFFICIAL)',
         label='Sherratt votes', notdata=True),
    dict(output='g8_sherratt_pct.png', column='sherratt_pct', cmap='YlGnBu',
         title='Sherratt share of 4A ballots (UNOFFICIAL)',
         label='Sherratt % of Subdistrict 4A ballots', notdata=True),
    # bivariate, Zaccor-focused
    dict(output='g9_zaccor_vs_renter.png', column='zaccor_pct',
         bivariate_y='renter_share_est', annotate=True, notdata=True,
         x_label='Zaccor share of 4A ballots (%)',
         y_label='renter share of residents (estimate)',
         title='Zaccor share x renter share (Subdistrict 4A, UNOFFICIAL)'),
    dict(output='g10_zaccor_vs_income.png', column='zaccor_votes',
         bivariate_y='median_hh_income_est', annotate=True, notdata=True,
         x_label='Zaccor votes (tally)',
         y_label='median household income ($, estimate)',
         title='Zaccor votes x household income (Subdistrict 4A, UNOFFICIAL)'),
]


def main():
    only = sys.argv[1:] or None
    for spec in MAPS:
        if only and spec['output'] not in only:
            continue
        cmd = [sys.executable, str(ROOT / 'maps/render_map.py'),
               '--table', str(TABLE), '--column', spec['column'],
               '--geometry', 'M1',
               '--output', str(OUT / spec['output']),
               '--title', spec['title'],
               '--transit', '--transit-table', str(TRANSIT)]
        if spec.get('bivariate_y'):
            cmd += ['--bivariate-table', str(TABLE),
                    '--bivariate-y', spec['bivariate_y'],
                    '--x-label', spec['x_label'],
                    '--y-label', spec['y_label']]
        else:
            cmd += ['--cmap', spec['cmap'], '--label', spec['label']]
        if spec.get('annotate'):
            cmd.append('--annotate')
        if spec.get('notdata'):
            cmd += ['--notdata-label', ND, '--bivar-missing-color', '#c8c8c8']
        print('RUN', ' '.join(cmd), flush=True)
        subprocess.run(cmd, check=True)


if __name__ == '__main__':
    main()
