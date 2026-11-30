import geopandas as gpd, numpy as np, glob
from shapely.ops import unary_union
from shapely.geometry import Point, MultiPoint

CRS=26916
def load(gen):
    shp=glob.glob(f'map-fabric/alignment/_scratch/{gen}/*.shp')[0]
    g=gpd.read_file(shp)
    g=g[g['ward']==44].to_crs(CRS)
    return g

M2=load('M2'); M1=load('M1'); M3=load('M3')
print('M2 pcts',len(M2),'M1',len(M1),'M3',len(M3))

# boundary line work of each generation (union of all polygon boundaries)
def boundary_net(g):
    return unary_union(g.geometry.boundary.values)

b2=boundary_net(M2); b1=boundary_net(M1); b3=boundary_net(M3)

# parcel corners, projected
p1=gpd.read_file('raw/stage-8/P1-parcels-2021-ward.geojson').to_crs(CRS)
pts=[]
for geom in p1.geometry:
    polys = geom.geoms if geom.geom_type=='MultiPolygon' else [geom]
    for poly in polys:
        for x,y in poly.exterior.coords:
            pts.append((x,y))
arr=np.array(pts)
# dedupe to 1e-3 m
key=np.round(arr,3)
uniq,cnt=np.unique(key,axis=0,return_counts=True)
print('raw vertices',len(arr),'unique',len(uniq))

# distance from each unique corner to M2 net (vectorized via STRtree-ish loop; use gpd sjoin-like)
from shapely import STRtree
tree2=STRtree([b2])
# distances in chunks using shapely distance
import shapely
mp=MultiPoint([Point(x,y) for x,y in uniq])  # not needed
d2=shapely.distance(shapely.points(uniq[:,0],uniq[:,1]), b2)
print('corners within 30m of M2 net:', int((d2<=30).sum()))
h=np.histogram(d2[d2<=30],bins=[0,2,5,10,15,20,25,30])
print('hist 0-2,2-5,5-10,10-15,15-20,20-25,25-30:',h[0])

# recut: pct4 and pct8 boundary displacement from M3 net
for pct in [4,8]:
    poly=M2[M2['precinct']==pct].geometry.iloc[0]
    bpoly=poly.boundary
    coords=[]
    for ln in (bpoly.geoms if bpoly.geom_type=='MultiLineString' else [bpoly]):
        coords.extend(list(ln.coords))
    c=np.array(coords)
    dd=shapely.distance(shapely.points(c[:,0],c[:,1]), b3)
    print(f'M2 pct{pct} boundary vertices {len(c)}, dist to M3 net: median {np.median(dd):.2f} p90 {np.percentile(dd,90):.2f} max {dd.max():.2f}, frac>10m {np.mean(dd>10):.2f}, frac>20m {np.mean(dd>20):.2f}')

# baseline comparison: other precincts
for pct in [1,2,3,5,6,7]:
    poly=M2[M2['precinct']==pct].geometry.iloc[0]
    bpoly=poly.boundary
    coords=[]
    for ln in (bpoly.geoms if bpoly.geom_type=='MultiLineString' else [bpoly]):
        coords.extend(list(ln.coords))
    c=np.array(coords)
    dd=shapely.distance(shapely.points(c[:,0],c[:,1]), b3)
    print(f'M2 pct{pct} boundary: dist to M3 median {np.median(dd):.2f} p90 {np.percentile(dd,90):.2f} frac>10m {np.mean(dd>10):.2f}')
