import geopandas as gpd, numpy as np, glob, shapely
from shapely.ops import unary_union, nearest_points

CRS=26916
from shapely.affinity import translate as _T
def load(gen):
    shp=glob.glob(f'map-fabric/alignment/_scratch/{gen}/*.shp')[0]
    g=gpd.read_file(shp); g=g[g['ward']==44].to_crs(CRS); return g
M2=load('M2'); M1=load('M1'); M3=load('M3')
b2=unary_union(M2.geometry.boundary.values)
b1=unary_union(M1.geometry.boundary.values)
b3=unary_union(M3.geometry.boundary.values)
p4b=M2[M2['precinct']==4].geometry.iloc[0].boundary
p8b=M2[M2['precinct']==8].geometry.iloc[0].boundary

p1=gpd.read_file('raw/stage-8/P1-parcels-2021-ward.geojson').to_crs(CRS)
pts=[]
for geom in p1.geometry:
    polys = geom.geoms if geom.geom_type=='MultiPolygon' else [geom]
    for poly in polys: pts.extend(list(poly.exterior.coords))
uniq=np.unique(np.round(np.array(pts),3),axis=0)
X,Y=uniq[:,0],uniq[:,1]; P=shapely.points(X,Y)
d2=shapely.distance(P,b2); d1=shapely.distance(P,b1); d3=shapely.distance(P,b3)
m=d2<=30
X,Y,P,d2,d1,d3=[a[m] for a in (X,Y,P,d2,d1,d3)]
dp4=shapely.distance(P,p4b); dp8=shapely.distance(P,p8b)

def meanvec(dist_fn, net):
    # vector from nearest boundary point to corner
    vx=[];vy=[]
    for i,(x,y) in enumerate(zip(X,Y)):
        np_=nearest_points(P[i], net)[1]
        vx.append(x-np_.x); vy.append(y-np_.y)
    vx=np.array(vx); vy=np.array(vy)
    return np.mean(vx),np.mean(vy),np.hypot(np.mean(vx),np.mean(vy))

# strata with EDGE_TOL=15
EDGE=15
recut = np.minimum(dp4,dp8)<=EDGE
nonrecut = (~recut)&(d2<=EDGE)
interior = (~recut)&(d2>EDGE)
print('n',len(d2),'recut',recut.sum(),'nonrecut',nonrecut.sum(),'interior',interior.sum())

for name,mask in [('ALL',np.ones(len(d2),bool)),('RECUT',recut),('NONRECUT',nonrecut),('INTERIOR',interior)]:
    mx,my,mag2=meanvec(b2,b2)
    print(f'\n[{name}] n={mask.sum()}')
    for gen,net,dg in [('M2',b2,d2),('M1',b1,d1),('M3',b3,d3)]:
        c=np.where(mask)[0]
        vx=[];vy=[]
        for i in c:
            np_=nearest_points(P[i],net)[0]
            vx.append(X[i]-np_.x); vy.append(Y[i]-np_.y)
        vx=np.array(vx);vy=np.array(vy)
        mv=np.hypot(vx.mean(),vy.mean()); md=dg[mask].mean()
        print(f'  {gen}: med {np.median(dg[mask]):.2f} p90 {np.percentile(dg[mask],90):.2f} max {dg[mask].max():.2f} | meanvec ({vx.mean():.2f},{vy.mean():.2f}) mag {mv:.3f} meandist {md:.2f} ratio {mv/md:.3f}')

# per precinct median d2
print('\n=== per-precinct median d2 (nearest containing polygon) ===')
polys=M2.geometry.values; ids=M2['precinct'].values
# assign nearest precinct by centroid distance to polygon (point-in-poly or nearest)
from shapely import STRtree
tree=STRtree(polys)
near_idx=tree.nearest(P)
for pid in sorted(set(ids)):
    j=np.where(ids==pid)[0][0]
    sel=near_idx==j
    if sel.sum(): print(f'  pct {int(pid):2d}: n={sel.sum():4d} med d2 {np.median(d2[sel]):6.2f} p90 {np.percentile(d2[sel],90):6.2f}')

# translation optimization diagnostic (supporting): shift parcels by t, minimize mean d2 over grid
print('\n=== translation-optimization (supporting H-B) ===')
best=(0,0,d2.mean())
for tx in np.arange(-8,8.1,1.0):
    for ty in np.arange(-8,8.1,1.0):
        Ps=_T(P,tx,ty)
        md=shapely.distance(Ps,b2).mean()
        if md<best[2]: best=(tx,ty,md)
print('best shift',best,'vs original',d2.mean())
