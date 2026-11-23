#!/usr/bin/env python
"""Stage 8 interactive prototype: ward-wide Folium map.

Layers: parcels (class fill, popups), streets, civic anchors, transit, precinct
boundaries. Clicking a precinct boundary toggles a highlight; the four prototype
precincts carry a permanent heavy outline.
"""
import json
import os

import folium
import geopandas as gpd
import pandas as pd
from folium.utilities import JsCode
from shapely.geometry import mapping
from matplotlib.colors import to_hex

ROOT = '/home/greenknight/ward44-model'
RAW = f'{ROOT}/raw/stage-8'
OUT = f'{ROOT}/maps/prototype_interactive.html'
M1 = f'zip://{ROOT}/verified/stage-1/M1-precincts-2023-2024.zip'
PROTO = {44003: 'A', 44017: 'B', 44019: 'E', 44002: 'F'}
GREEN = '#2e7d32'




def rnd(obj, nd=6):
    if isinstance(obj, float):
        return round(obj, nd)
    if isinstance(obj, list):
        return [rnd(x, nd) for x in obj]
    if isinstance(obj, tuple):
        return [rnd(x, nd) for x in obj]
    if isinstance(obj, dict):
        return {k: rnd(v, nd) for k, v in obj.items()}
    return obj


def feature(geom, props):
    return {'type': 'Feature', 'properties': props,
            'geometry': rnd(mapping(geom))}


def main():
    par = gpd.read_file(f'{RAW}/P1-parcels-2021-ward.geojson')
    tab = pd.read_csv(f'{ROOT}/tables/w44_parcels_stage8.csv')
    tab = tab[['pid', 'property_class', 'assessed_value', 'unit_count']]
    par = par.merge(tab, on='pid', how='left', validate='one_to_one')
    par['geometry'] = par.geometry.make_valid()

    classes = sorted(c for c in par.property_class.dropna().unique())
    from matplotlib import colormaps
    pal = (list(colormaps['tab20'].colors) + list(colormaps['tab20b'].colors)
           + list(colormaps['tab20c'].colors))
    cmap = {c: to_hex(pal[i % len(pal)]) for i, c in enumerate(classes)}
    cmap['NO-R5'] = '#9e9e9e'

    m = folium.Map(location=[41.9435, -87.6485], zoom_start=14,
                   tiles='OpenStreetMap', control_scale=True)

    # ---------------- parcels ------------------------------------------------
    feats = []
    for _, r in par.iterrows():
        g = r.geometry.simplify(0.00002, preserve_topology=True)
        if g.is_empty:
            g = r.geometry
        val = r.assessed_value
        if pd.isna(val) or val <= 0:
            vfmt = 'no assessed value'
        else:
            vfmt = f'${val:,.0f}'
        units = int(r.unit_count) if pd.notna(r.unit_count) else 0
        ufmt = f'{units} condo units' if units > 0 else '—'
        feats.append(feature(g, {
            'pin10': str(r.pin10),
            'property_class': str(r.property_class),
            'value_fmt': vfmt,
            'unit_fmt': ufmt,
            'precinct': int(r.ward_precinct) if pd.notna(r.ward_precinct) else -1,
        }))
    parcels = {'type': 'FeatureCollection', 'features': feats}

    def pstyle(f):
        c = cmap.get(f['properties']['property_class'], '#9e9e9e')
        return {'fillColor': c, 'color': '#ffffff', 'weight': 0.25,
                'fillOpacity': 0.8}

    pl = folium.GeoJson(
        parcels, name='parcels (class fill)', style_function=pstyle,
        highlight_function=lambda f: {'weight': 1.6, 'color': '#111111'},
        tooltip=folium.GeoJsonTooltip(fields=['pin10'], aliases=['PIN10']),
        smooth_factor=1.0).add_to(m)

    # ---------------- streets ------------------------------------------------
    st = gpd.read_file(f'{RAW}/P2-osm-streets-ward.geojson')
    sfeats = [feature(r.geometry, {'highway': r.highway or '',
                                   'name': r['name'] if isinstance(r['name'], str) else ''})
              for _, r in st.iterrows() if not r.geometry.is_empty]
    W = {'primary': 5.0, 'secondary': 4.0, 'tertiary': 3.2, 'residential': 2.4,
         'living_street': 2.0, 'service': 1.4, 'pedestrian': 1.8,
         'unclassified': 1.8}
    folium.GeoJson(
        {'type': 'FeatureCollection', 'features': sfeats}, name='streets',
        style_function=lambda f: {
            'color': '#555555', 'weight': W.get(f['properties']['highway'], 1.6),
            'opacity': 0.85},
        tooltip=folium.GeoJsonTooltip(fields=['highway', 'name'],
                                      aliases=['street class', 'name']),
    ).add_to(m)

    # ---------------- anchors ------------------------------------------------
    anchors = folium.FeatureGroup(name='anchors', show=True)

    sch = pd.read_csv(f'{RAW}/P4-cps-schools-ward.csv')
    for _, r in sch.iterrows():
        folium.Marker(
            [r.lat, r.lon], tooltip=f"CPS: {r.short_name}",
            popup=f"<b>{r.short_name}</b><br>{r.address}<br>{r.grade_cat}",
            icon=folium.Icon(color='blue', icon='graduation-cap', prefix='fa'),
        ).add_to(anchors)

    lib = pd.read_csv(f'{RAW}/P5-libraries-ward.csv')
    for _, r in lib.iterrows():
        folium.Marker(
            [r.lat, r.lon], tooltip=f"Library: {r.branch_}",
            popup=f"<b>{r.branch_} Library</b><br>{r.address}",
            icon=folium.Icon(color='purple', icon='book', prefix='fa'),
        ).add_to(anchors)

    pk = gpd.read_file(f'{RAW}/P6-parks-2016-ward.geojson')
    folium.GeoJson(
        {'type': 'FeatureCollection',
         'features': [feature(r.geometry, {'label': r.label or ''})
                      for _, r in pk.iterrows()]},
        style_function=lambda f: {'color': GREEN, 'weight': 2.0,
                                  'fillColor': GREEN, 'fillOpacity': 0.12,
                                  'dashArray': '5,4'},
        tooltip=folium.GeoJsonTooltip(fields=['label'], aliases=['park (2016)']),
    ).add_to(anchors)
    for _, r in pk.iterrows():
        pt = r.geometry.representative_point()
        folium.Marker(
            [pt.y, pt.x], tooltip=f"Park: {r.label}",
            popup=f"<b>{r.label}</b><br>CPD boundary (2016 vintage)",
            icon=folium.Icon(color='green', icon='tree', prefix='fa'),
        ).add_to(anchors)

    civ = pd.read_csv(f'{RAW}/P7-osm-worship-community-ward.csv')
    for _, r in civ.iterrows():
        if r.amenity == 'place_of_worship':
            col, icon = 'darkred', 'place-of-worship'
        else:
            col, icon = 'orange', 'users'
        name = r['name'] if isinstance(r['name'], str) else r.amenity
        folium.Marker(
            [r.lat, r.lon], tooltip=name,
            popup=f"<b>{name}</b><br>{r.amenity}",
            icon=folium.Icon(color=col, icon=icon, prefix='fa'),
        ).add_to(anchors)
    anchors.add_to(m)

    # ---------------- transit ------------------------------------------------
    tr = pd.read_csv(f'{ROOT}/tables/w44_transit_points.csv')
    tr = tr[tr.in_ward.astype(str).str.lower().isin(['true', '1', 'yes'])]
    transit = folium.FeatureGroup(name='transit')
    for _, r in tr[tr.type == 'bus'].iterrows():
        folium.CircleMarker(
            [r.lat, r.lon], radius=2.4, color='#1f6fe0', weight=0.6,
            fill=True, fill_opacity=0.9,
            tooltip=f"bus: {r['name'] if isinstance(r['name'], str) else ''}",
        ).add_to(transit)
    for _, r in tr[tr.type == 'rail'].iterrows():
        folium.Marker(
            [r.lat, r.lon], tooltip=f"rail: {r['name']}",
            popup=f"<b>{r['name']}</b><br>CTA station",
            icon=folium.Icon(color='red', icon='train', prefix='fa'),
        ).add_to(transit)
    transit.add_to(m)

    # ---------------- precinct boundaries -----------------------------------
    prec = gpd.read_file(M1)
    prec = prec[prec.ward == 44].copy()
    prec['wp'] = prec.ward_preci.astype(int)
    pfeats = []
    for _, r in prec.iterrows():
        proto = PROTO.get(int(r.wp), '')
        pfeats.append(feature(r.geometry, {
            'wp': int(r.wp), 'proto': proto,
            'basecolor': '#c62828' if proto else '#666666',
            'baseweight': 4 if proto else 1.2,
        }))
    folium.GeoJson(
        {'type': 'FeatureCollection', 'features': pfeats},
        name='precinct boundaries (click to highlight)',
        style_function=lambda f: {
            'color': f['properties']['basecolor'],
            'weight': f['properties']['baseweight'],
            'fillColor': '#c62828' if f['properties']['proto'] else '#666666',
            'fillOpacity': 0.03 if f['properties']['proto'] else 0.0,
        },
    ).add_to(m)

    folium.LayerControl(collapsed=False).add_to(m)
    m.fit_bounds([[41.9320, -87.6670], [41.9550, -87.6300]])

    # ---------------- legend + footnote -------------------------------------
    items = ''.join(
        f"<div><span style='display:inline-block;width:11px;height:11px;"
        f"background:{cmap[c]};border:1px solid #999;margin-right:4px'></span>"
        f"class {c}</div>" for c in classes)
    items += (f"<div><span style='display:inline-block;width:11px;height:11px;"
              f"background:{cmap['NO-R5']};border:1px solid #999;margin-right:4px'>"
              f"</span>no R5 class</div>")
    legend = f"""
    <div style="position:fixed;bottom:24px;right:12px;z-index:9999;background:#fff;
      border:1px solid #888;border-radius:4px;padding:6px 8px;font:10px/1.25 sans-serif;
      max-height:300px;overflow:auto;width:210px">
      <b>building class (Cook Co. R5)</b><br>{items}
    </div>
    <div style="position:fixed;bottom:6px;left:8px;z-index:9999;background:rgba(255,255,255,.92);
      padding:4px 6px;font:10px/1.3 sans-serif;max-width:900px;border-radius:3px">
      Vintages — parcels 2021; parks 2016; assessed values tax year 2025 (R6 board_tot,
      Board of Review final); building class R5 rollup 2026 file (data year 2023);
      streets/POIs fetched 2026-11-23. UNOFFICIAL 2026 n/a here.
      No polling overlay (ruled out 2026-11-23). Prototypes: A=44003, B=44017,
      E=44019, F=44002; click a boundary to highlight.
    </div>
    <div style="position:fixed;top:8px;left:58px;z-index:9999;background:rgba(255,255,255,.92);
      padding:5px 9px;font:13px/1.3 sans-serif;border-radius:3px">
      <b>Ward 44 parcel-detail prototype</b> — 5,230 parcels / 21 precincts
    </div>"""
    m.get_root().html.add_child(folium.Element(legend))
    m.save(OUT)

    html = open(OUT, encoding='utf-8').read()
    import re
    gvars = re.findall(r'var (geo_json_[a-f0-9]+) = L\.geoJson\(', html)
    if not gvars:
        raise RuntimeError('could not locate precinct GeoJson variable')
    pv = gvars[-1]
    pv_parcel = gvars[0]
    bind_parcels = f'''
            (function () {{
              var pl = {pv_parcel};
              pl.eachLayer(function (sub) {{
                var p = sub.feature.properties;
                var html = '<div class="foliumpopup"><table>' +
                  '<tr><th>PIN10</th><td>' + p.pin10 + '</td></tr>' +
                  '<tr><th>Property class</th><td>' + p.property_class + '</td></tr>' +
                  '<tr><th>Assessed value (TY2025)</th><td>' + p.value_fmt + '</td></tr>' +
                  '<tr><th>Condo units</th><td>' + p.unit_fmt + '</td></tr>' +
                  '</table></div>';
                sub.bindPopup(html);
              }});
            }})();
            '''
    bind = f'''
            (function () {{
              var pl = {pv};
              pl.eachLayer(function (sub) {{
                var p = sub.feature.properties;
                var base = {{color: p.basecolor, weight: p.baseweight,
                             fillColor: p.basecolor,
                             fillOpacity: p.proto ? 0.03 : 0.0}};
                sub.bindTooltip('Precinct ' + p.wp +
                  (p.proto ? ' — PROTOTYPE ' + p.proto : ''), {{sticky: true}});
                sub.on('click', function () {{
                  if (sub._hl) {{ sub.setStyle(base); sub._hl = false; }}
                  else {{
                    sub.setStyle({{color: '#ffd600', weight: 9, fillOpacity: 0.22}});
                    sub._hl = true;
                    if (sub.bringToFront) {{ sub.bringToFront(); }}
                  }}
                }});
              }});
            }})();
            '''
    html = html.replace('            var layer_control_', bind_parcels + bind + '            var layer_control_', 1)
    open(OUT, 'w', encoding='utf-8').write(html)
    size = os.path.getsize(OUT)
    print(f'WROTE {OUT} ({size:,} bytes) | parcels={len(feats)} streets={len(sfeats)} '
          f'anchors={len(sch) + len(lib) + len(pk) + len(civ)} transit={len(tr)} '
          f'precincts={len(pfeats)} classes={len(classes)}')


if __name__ == '__main__':
    main()
