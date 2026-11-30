import geopandas as gpd, numpy as np, glob, shapely, json
from shapely.ops import unary_union
CRS=26916
def load(gen):
    shp=glob.glob(f'map-fabric/alignment/_scratch/{gen}/*.shp')[0]
    g=gpd.read_file(shp); g=g[g['ward']==44].to_crs(CRS); return g
M2=load('M2'); b2=unary_union(M2.geometry.boundary.values)
p1=gpd.read_file('raw/stage-8/P1-parcels-2021-ward.geojson').to_crs(CRS)
pts=[]
for geom in p1.geometry:
    polys=geom.geoms if geom.geom_type=='MultiPolygon' else [geom]
    for poly in polys: pts.extend(list(poly.exterior.coords))
uniq=np.unique(np.round(np.array(pts),3),axis=0)
X,Y=uniq[:,0],uniq[:,1]
m=shapely.distance(shapely.points(X,Y),b2)<=30
X=X[m];Y=Y[m]
base=shapely.distance(shapely.points(X,Y),b2).mean()
best=(0,0,base)
for tx in np.arange(-10,10.01,0.5):
    for ty in np.arange(-10,10.01,0.5):
        md=shapely.distance(shapely.points(X+tx,Y+ty),b2).mean()
        if md<best[2]: best=(float(tx),float(ty),float(md))
print('base mean d2',round(base,3),'best shift',best,'improvement',round((base-best[2])/base*100,2),'%')
json.dump({'base_mean_d2':base,'best_shift':best,'improvement_pct':(base-best[2])/base*100},
          open('map-fabric/alignment/_scratch/translation_test.json','w'),indent=1)
