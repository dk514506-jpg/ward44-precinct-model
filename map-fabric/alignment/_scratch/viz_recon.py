import geopandas as gpd, numpy as np, glob
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from shapely.ops import unary_union

CRS=26916
def load(gen):
    shp=glob.glob(f'map-fabric/alignment/_scratch/{gen}/*.shp')[0]
    g=gpd.read_file(shp); g=g[g['ward']==44].to_crs(CRS); return g
M2=load('M2'); M3=load('M3')
p1=gpd.read_file('raw/stage-8/P1-parcels-2021-ward.geojson').to_crs(CRS)
osm=gpd.read_file('raw/stage-8/P2-osm-streets-ward.geojson').to_crs(CRS)

for pct in [4,8]:
    poly=M2[M2['precinct']==pct].geometry.iloc[0]
    minx,miny,maxx,maxy=poly.bounds
    pad=120
    bb=(minx-pad,miny-pad,maxx+pad,maxy+pad)
    from shapely.geometry import box
    bbox=box(*bb)
    pp=p1[p1.intersects(bbox)]
    oo=osm[osm.intersects(bbox)]
    m2near=M2[M2.intersects(bbox)]
    m3near=M3[M3.intersects(bbox)]
    fig,ax=plt.subplots(figsize=(16,16))
    pp.boundary.plot(ax=ax,color='#bbbbbb',lw=0.4)
    pp.plot(ax=ax,color='#e8e0d0',alpha=0.4)
    oo.plot(ax=ax,color='#3a7bd5',lw=0.8,alpha=0.7,label='OSM street')
    m3near.boundary.plot(ax=ax,color='#d62728',lw=1.6,label='M3 legacy (2013-22)')
    m2near.boundary.plot(ax=ax,color='#111111',lw=2.0,label='M2 (2025)')
    M2[M2['precinct']==pct].boundary.plot(ax=ax,color='#00aa00',lw=3.0,label=f'M2 pct{pct}')
    ax.set_xlim(bb[0],bb[2]); ax.set_ylim(bb[1],bb[3]); ax.set_aspect('equal')
    ax.set_title(f'Ward44 pct {pct}: M2(black/green) vs M3 legacy(red) vs parcels vs OSM')
    ax.legend(loc='lower left',fontsize=10)
    plt.tight_layout(); plt.savefig(f'map-fabric/alignment/_scratch/recon-pct{pct}.png',dpi=90); plt.close()
    print('wrote',pct,poly.bounds)
