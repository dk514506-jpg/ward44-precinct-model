import geopandas as gpd, numpy as np, glob, shapely
from shapely.ops import unary_union, linemerge
from shapely.geometry import Point, MultiPoint

CRS=26916
def load(gen):
    shp=glob.glob(f'map-fabric/alignment/_scratch/{gen}/*.shp')[0]
    g=gpd.read_file(shp); g=g[g['ward']==44].to_crs(CRS); return g

M2=load('M2'); M1=load('M1'); M3=load('M3')
b2=unary_union(M2.geometry.boundary.values)
b1=unary_union(M1.geometry.boundary.values)
b3=unary_union(M3.geometry.boundary.values)
p4b=M2[M2['precinct']==4].geometry.iloc[0].boundary
p8b=M2[M2['precinct']==8].geometry.iloc[0].boundary

# parcel unique corners
p1=gpd.read_file('raw/stage-8/P1-parcels-2021-ward.geojson').to_crs(CRS)
pts=[]
for geom in p1.geometry:
    polys = geom.geoms if geom.geom_type=='MultiPolygon' else [geom]
    for poly in polys:
        pts.extend(list(poly.exterior.coords))
arr=np.round(np.array(pts),3)
uniq=np.unique(arr,axis=0)
X,Y=uniq[:,0],uniq[:,1]
P=shapely.points(X,Y)
d2=shapely.distance(P,b2); d1=shapely.distance(P,b1); d3=shapely.distance(P,b3)
dp4=shapely.distance(P,p4b); dp8=shapely.distance(P,p8b)
m = d2<=30
print('corner set (<=30m M2):',int(m.sum()))
X,Y,P,d2,d1,d3,dp4,dp8=[a[m] for a in (X,Y,P,d2,d1,d3,dp4,dp8)]
n=len(d2)

# recut segments: pct4/8 boundary parts >10m from M3 net
seg4=[]
for ln in (p4b.geoms if p4b.geom_type=='MultiLineString' else [p4b]):
    c=np.array(ln.coords); dd=shapely.distance(shapely.points(c[:,0],c[:,1]),b3)
    for i,(x,y) in enumerate(c):
        if dd[i]>10: seg4.append(Point(x,y))
seg8=[]
for ln in (p8b.geoms if p8b.geom_type=='MultiLineString' else [p8b]):
    c=np.array(ln.coords); dd=shapely.distance(shapely.points(c[:,0],c[:,1]),b3)
    for i,(x,y) in enumerate(c):
        if dd[i]>10: seg8.append(Point(x,y))
recutpts = seg4+seg8
print('recut vertices pct4/8 (>10m from M3):',len(recutpts))
b_recut = unary_union([Point(*p.coords[0]).buffer(0.1) for p in recutpts]).convex_hull  # placeholder
# better: distance to the SET of recut vertices as multilinestring of adjacent moved verts
def moved_lines(bnd):
    out=[]
    for ln in (bnd.geoms if bnd.geom_type=='MultiLineString' else [bnd]):
        c=np.array(ln.coords); dd=shapely.distance(shapely.points(c[:,0],c[:,1]),b3)
        for i in range(len(c)-1):
            if dd[i]>10 or dd[i+1]>10:
                out.append(shapely.LineString([c[i],c[i+1]]))
    return out
recut_lines = moved_lines(p4b)+moved_lines(p8b)
b_recut = unary_union(recut_lines)
print('recut line segments:',len(recut_lines),'total length m:',round(b_recut.length,1))
drecut=shapely.distance(P,b_recut)

def stat(name, mask):
    if mask.sum()==0: print(f'  {name}: n=0'); return
    print(f'  {name}: n={int(mask.sum())}  d2(med {np.median(d2[mask]):.2f} p90 {np.percentile(d2[mask],90):.2f})  d1(med {np.median(d1[mask]):.2f})  d3(med {np.median(d3[mask]):.2f} p90 {np.percentile(d3[mask],90):.2f})')

print('\n=== Definition A: recut = within 30m of pct4/8 boundary ===')
recA = (np.minimum(dp4,dp8)<=30)
stat('RECUT',recA); stat('NONRECUT',~recA)

print('\n=== Definition B: edge tol 15m ===')
recB = (np.minimum(dp4,dp8)<=15)
nonB = (~recB)&(d2<=15)
intB = (~recB)&(d2>15)
stat('RECUT',recB); stat('NONRECUT',nonB); stat('INTERIOR',intB)

print('\n=== Definition C: recut = within 30m of RECUT SEGMENTS ===')
recC = drecut<=30
stat('RECUT',recC); stat('NONRECUT',~recC)

print('\n=== Definition D: nearest M2 boundary is pct4/8 (within 30) ===')
recD = (np.minimum(dp4,dp8)<=30) & (np.minimum(dp4,dp8)<=np.where(np.minimum(dp4,dp8)==d2,dp4,dp4))  # approx
# simpler: nearest boundary pct identity not directly avail; use dp4/dp8 <= d2+0.5
recD = (np.minimum(dp4,dp8)<=d2+0.5)&(d2<=30)
stat('RECUT',recD); stat('NONRECUT',~recD)

print('\n=== Definition E: recut = dist to recut segments <= dist to rest (within 30) ===')
# corners within 30 of M2 net AND closer to a recut segment than to a non-recut M2 line
# non-recut M2 = b2 minus recut buffer
b2_nonrecut = b2.difference(b_recut.buffer(5))
dnr=shapely.distance(P,b2_nonrecut)
recE = drecut<=dnr
stat('RECUT',recE); stat('NONRECUT',~recE)
