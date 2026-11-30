import geopandas as gpd, numpy as np, glob
import shapely
from shapely.ops import unary_union, nearest_points
from shapely.affinity import translate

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

def moved_lines(bnd, thr=10.0):
    out=[]
    for ln in (bnd.geoms if bnd.geom_type=='MultiLineString' else [bnd]):
        c=np.array(ln.coords); dd=shapely.distance(shapely.points(c[:,0],c[:,1]),b3)
        for i in range(len(c)-1):
            if dd[i]>thr or dd[i+1]>thr:
                out.append(shapely.LineString([c[i],c[i+1]]))
    return out
recut_net=unary_union(moved_lines(p4b)+moved_lines(p8b))
print('recut net length',round(recut_net.length,1))

p1=gpd.read_file('raw/stage-8/P1-parcels-2021-ward.geojson').to_crs(CRS)
pts=[]
for geom in p1.geometry:
    polys = geom.geoms if geom.geom_type=='MultiPolygon' else [geom]
    for poly in polys: pts.extend(list(poly.exterior.coords))
uniq=np.unique(np.round(np.array(pts),3),axis=0)
X,Y=uniq[:,0],uniq[:,1]; P=shapely.points(X,Y)
d2=shapely.distance(P,b2); d3=shapely.distance(P,b3)
m=d2<=30
X,Y,P,d2,d3=d2 and None,None,None,None,None  # placeholder
