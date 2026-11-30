#!/usr/bin/env python3
import geopandas as gpd, numpy as np, glob, csv
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize
from shapely.ops import unary_union
from shapely.geometry import box, Point, LineString
import shapely

CRS=26916
def load(gen):
    s=glob.glob(f'map-fabric/alignment/_scratch/{gen}/*.shp')[0]
    g=gpd.read_file(s); g=g[g['ward']==44].to_crs(CRS); return g
M2=load('M2'); M3=load('M3')
osm=gpd.read_file('raw/stage-8/P2-osm-streets-ward.geojson').to_crs(CRS)
p1=gpd.read_file('raw/stage-8/P1-parcels-2021-ward.geojson').to_crs(CRS)
m4=gpd.read_file('verified/stage-1/M4-ward44-boundary.geojson').to_crs(CRS)

cx=[];cy=[];cd=[];c3=[];cs=[]
with open('map-fabric/alignment/corner-residuals.csv') as f:
    for row in csv.DictReader(f):
        cx.append(float(row['x_26916']));cy.append(float(row['y_26916']))
        cd.append(float(row['residual_m_M2']));c3.append(float(row['residual_m_M3']));cs.append(row['stratum'])
cx=np.array(cx);cy=np.array(cy);cd=np.array(cd);c3=np.array(c3);cs=np.array(cs)

b3=unary_union(M3.geometry.boundary.values)
def moved_lines(bnd,thr=10.0):
    out=[]
    for ln in (bnd.geoms if bnd.geom_type=='MultiLineString' else [bnd]):
        c=np.array(ln.coords); dd=np.array([b3.distance(Point(p_[0],p_[1])) for p_ in c])
        for i in range(len(c)-1):
            if dd[i]>thr or dd[i+1]>thr: out.append(LineString([c[i],c[i+1]]))
    return out
recut=gpd.GeoSeries(moved_lines(M2[M2['precinct']==4].geometry.iloc[0].boundary)+
                    moved_lines(M2[M2['precinct']==8].geometry.iloc[0].boundary),crs=CRS)

norm=Normalize(0,30); cmap='RdYlGn_r'  # 0=aligned(green) -> 30=m(misfit red)

def draw_base(ax,bb,show_osm=True):
    b=box(*bb)
    p1[p1.intersects(b)].plot(ax=ax,color='#efe9df',edgecolor='#b9b2a6',lw=0.3,alpha=0.9)
    if show_osm: osm[osm.intersects(b)].plot(ax=ax,color='#6aa0d8',lw=0.6,alpha=0.5)
    M3[M3.intersects(b)].boundary.plot(ax=ax,color='#d62728',lw=1.3,alpha=0.9)
    M2[M2.intersects(b)].boundary.plot(ax=ax,color='#111111',lw=1.8)

def pick_window(mask,W=460,H=320,step=40):
    X=cx[mask];Y=cy[mask]
    if len(X)==0: return None
    best=(-1,None)
    xs=np.arange(X.min(),X.max(),step); ys=np.arange(Y.min(),Y.max(),step)
    for x0 in xs:
        for y0 in ys:
            c=int(((X>=x0)&(X<=x0+W)&(Y>=y0)&(Y<=y0+H)).sum())
            if c>best[0]: best=(c,(x0,y0,x0+W,y0+H))
    return best

# recut window: densest genuine recut cluster (pct 8; M2 moved off M3)
rc = cs=='RECUT-EDGE'
bbA = (447293.0, 4642527.0, 447743.0, 4642827.0)
# non-recut window: densest non-recut corner cluster
nr = cs=='NON-RECUT-EDGE'
_, bbB = pick_window(nr, W=300, H=220, step=25)
print('bbA',tuple(round(v) for v in bbA),'bbB',tuple(round(v) for v in bbB))

fig=plt.figure(figsize=(18,12),dpi=200)
gs=fig.add_gridspec(2,3,height_ratios=[1,1.18],width_ratios=[1,1,0.045],
                    hspace=0.30,wspace=0.16)
axA=fig.add_subplot(gs[0,0]); axB=fig.add_subplot(gs[0,1]); axC=fig.add_subplot(gs[1,0:2]); cax=fig.add_subplot(gs[:,2])

def zoom(ax,bb,title,tag):
    draw_base(ax,bb)
    recut.plot(ax=ax,color='#ff7f0e',lw=3.0,alpha=0.95)
    mk=(cx>=bb[0])&(cx<=bb[2])&(cy>=bb[1])&(cy<=bb[3])
    ax.scatter(cx[mk],cy[mk],c=cd[mk],cmap=cmap,norm=norm,s=30,edgecolors='k',linewidths=0.4,zorder=6)
    ax.set_xlim(bb[0],bb[2]); ax.set_ylim(bb[1],bb[3]); ax.set_aspect('equal')
    ax.set_title(title,fontsize=12.5,loc='left')
    ax.set_xlabel('Easting m (EPSG:26916)',fontsize=9); ax.set_ylabel('Northing m',fontsize=9)
    ax.tick_params(labelsize=8)
    ax.text(0.012,0.02,f'{tag}  corners n={int(mk.sum())}  med resid M2 {np.median(cd[mk]):.1f} m / M3 {np.median(c3[mk]):.1f} m',
            transform=ax.transAxes,fontsize=9.5,bbox=dict(fc='white',alpha=0.85,ec='none'))

zoom(axA,bbA,'(a) RECUT EDGE — W44 pct 8 south recut (all-recut window; M2 moved >10 m off M3)','RECUT')
zoom(axB,bbB,'(b) NON-RECUT EDGE — densest stable-boundary cluster (M1 ≡ M2; M3 ~0.6 m)','NON-RECUT')

minx,miny,maxx,maxy=p1.total_bounds; pad=60; bbC=(minx-pad,miny-pad,maxx+pad,maxy+pad)
draw_base(axC,bbC,show_osm=False)
recut.plot(ax=axC,color='#ff7f0e',lw=2.0,alpha=0.9)
m4.boundary.plot(ax=axC,color='#0000aa',lw=2.2)
axC.scatter(cx,cy,c=cd,cmap=cmap,norm=norm,s=4,alpha=0.85,zorder=5)
axC.set_xlim(bbC[0],bbC[2]); axC.set_ylim(bbC[1],bbC[3]); axC.set_aspect('equal')
axC.set_title('(c) WARD 44 — all 4,907 parcel corners colored by residual to M2 precinct boundary (m)',
              fontsize=12.5,loc='left')
axC.set_xlabel('Easting m (EPSG:26916)',fontsize=9); axC.set_ylabel('Northing m',fontsize=9)
axC.tick_params(labelsize=8)
lh=[Line2D([0],[0],color='#111111',lw=1.8,label='M2 precincts (2025)'),
    Line2D([0],[0],color='#d62728',lw=1.3,label='M3 legacy precincts (2013-22)'),
    Line2D([0],[0],color='#ff7f0e',lw=3.0,label='recut segment (M2 moved >10 m off M3)'),
    Line2D([0],[0],color='#6aa0d8',lw=0.8,label='OSM street centerline'),
    Line2D([0],[0],color='#b9b2a6',lw=0.6,label='parcel (2021)'),
    Line2D([0],[0],color='#0000aa',lw=2.2,label='W44 ward boundary (M4)')]
axC.legend(handles=lh,loc='lower left',fontsize=8.5,framealpha=0.9)
cb=fig.colorbar(ScalarMappable(norm=norm,cmap=cmap),cax=cax)
cb.set_label('parcel-corner residual to nearest M2 boundary (m)',fontsize=10)
cb.ax.tick_params(labelsize=8)

fig.suptitle('CHARGE-ALIGN-CORNER-RESIDUAL-v1 — corner-residual alignment diagnosis (working CRS EPSG:26916)',
             fontsize=15,y=0.97)
fig.savefig('map-fabric/alignment/plate-alignment.png',dpi=200,metadata={'Software':None,'Creator':None})
print('wrote plate')
