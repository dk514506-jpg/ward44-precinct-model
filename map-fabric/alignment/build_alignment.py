#!/usr/bin/env python3
"""CHARGE-ALIGN-CORNER-RESIDUAL-v1 build. Deterministic.
Working CRS EPSG:26916. No fetch. Disk only."""
import geopandas as gpd, numpy as np, glob, json, csv, sys, os, hashlib
import shapely
from shapely.ops import unary_union, nearest_points
from shapely.geometry import MultiPolygon, Polygon

OUT='map-fabric/alignment'
SCR=OUT+'/_scratch'
CRS=26916
EDGE_TOL=15.0          # declared edge corridor (m); half the 30 m collection buffer
COLLECT_TOL=30.0       # charge step 3 collection buffer (m)
RECUT_THR=10.0         # pct4/8 boundary vertices >10 m from M3 net = moved/recut
PANEL_PCTS=(4,8)

def load(gen):
    shp=glob.glob(f'{SCR}/{gen}/*.shp')[0]
    g=gpd.read_file(shp); g=g[g['ward']==44].to_crs(CRS)
    return g.sort_values('precinct').reset_index(drop=True)

M2=load('M2'); M1=load('M1'); M3=load('M3')
b2=unary_union(M2.geometry.boundary.values)
b1=unary_union(M1.geometry.boundary.values)
b3=unary_union(M3.geometry.boundary.values)

def poly_boundary(pct):
    return M2.loc[M2['precinct']==pct,'geometry'].iloc[0].boundary
p4b=poly_boundary(4); p8b=poly_boundary(8)

def moved_lines(bnd, thr=RECUT_THR):
    out=[]
    for ln in (bnd.geoms if bnd.geom_type=='MultiLineString' else [bnd]):
        c=np.array(ln.coords); dd=shapely.distance(shapely.points(c[:,0],c[:,1]),b3)
        for i in range(len(c)-1):
            if dd[i]>thr or dd[i+1]>thr:
                out.append(shapely.LineString([c[i],c[i+1]]))
    return out
recut_lines=moved_lines(p4b)+moved_lines(p8b)
recut_net=unary_union(recut_lines)

# ---- parcel corners + pin10 ----
p1=gpd.read_file('raw/stage-8/P1-parcels-2021-ward.geojson').to_crs(CRS)
pts=[]; pin_by_key={}
for _,row in p1.iterrows():
    geom=row.geometry; pin=str(row['pin10'])
    polys=geom.geoms if geom.geom_type=='MultiPolygon' else [geom]
    for poly in polys:
        for x,y in poly.exterior.coords:
            pts.append((x,y))
            k=(round(x,3),round(y,3))
            if k not in pin_by_key or pin<pin_by_key[k]: pin_by_key[k]=pin
uniq=np.unique(np.round(np.array(pts),3),axis=0)
print('raw vertices',len(pts),'unique',len(uniq))

# ---- collection: within 30 m of M2 net ----
X0,Y0=uniq[:,0],uniq[:,1]; P0=shapely.points(X0,Y0)
d2_0=shapely.distance(P0,b2)
keep=d2_0<=COLLECT_TOL
X=X0[keep]; Y=Y0[keep]; P=shapely.points(X,Y)
N=int(keep.sum()); print('corner set within 30m of M2 net:',N)
if N<1000:
    print('STOP: corner count < 1000'); sys.exit(2)

# ---- canonical order by (x,y) ----
order=np.lexsort((np.round(Y,3),np.round(X,3)))
X=X[order]; Y=Y[order]; P=P[order]
corner_id=np.array([f'C{i+1:05d}' for i in range(N)])
pin10=np.array([pin_by_key.get((round(float(x),3),round(float(y),3)),'') for x,y in zip(X,Y)])

# ---- residuals ----
d2=shapely.distance(P,b2); d1=shapely.distance(P,b1); d3=shapely.distance(P,b3)
dp4=shapely.distance(P,p4b); dp8=shapely.distance(P,p8b)
dseg=shapely.distance(P,recut_net)

# ---- nearest M2 precinct (containing or nearest) ----
from shapely import STRtree
tree=STRtree(M2.geometry.values)
nidx=tree.nearest(P)
pct_arr=M2['precinct'].values.astype(int)
nearest_precinct=pct_arr[nidx]

# ---- strata ----
recut = np.minimum(dp4,dp8)<=EDGE_TOL
nonrecut = (~recut)&(d2<=EDGE_TOL)
interior = (~recut)&(d2>EDGE_TOL)
assert (recut.sum()+nonrecut.sum()+interior.sum())==N
stratum=np.where(recut,'RECUT-EDGE',np.where(nonrecut,'NON-RECUT-EDGE','INTERIOR-AWAY'))

# ---- write corner table ----
hdr=['corner_id','pin10','x_26916','y_26916','residual_m_M2','residual_m_M1','residual_m_M3',
     'stratum','nearest_precinct','dist_recut_seg_m']
with open(f'{OUT}/corner-residuals.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n'); w.writerow(hdr)
    for i in range(N):
        w.writerow([corner_id[i],pin10[i],f'{X[i]:.3f}',f'{Y[i]:.3f}',
                    f'{d2[i]:.3f}',f'{d1[i]:.3f}',f'{d3[i]:.3f}',stratum[i],
                    int(nearest_precinct[i]),f'{dseg[i]:.3f}'])

# ---- stats ----
def q(a,p): return float(np.percentile(a,p))
GEN={'M2':b2,'M1':b1,'M3':b3}; DG={'M2':d2,'M1':d1,'M3':d3}
STATS=[]; meanvec={}
STRATA=[('RECUT-EDGE',recut),('NON-RECUT-EDGE',nonrecut),('INTERIOR-AWAY',interior),('ALL',np.ones(N,bool))]
for sname,mask in STRATA:
    idx=np.where(mask)[0]
    for gen in ['M2','M1','M3']:
        a=DG[gen][mask]
        vx=np.empty(len(idx)); vy=np.empty(len(idx))
        for j,i in enumerate(idx):
            q_=nearest_points(P[i],GEN[gen])[1]
            vx[j]=X[i]-q_.x; vy[j]=Y[i]-q_.y
        mx,my=float(vx.mean()),float(vy.mean()); mag=float(np.hypot(mx,my)); md=float(a.mean())
        ratio=mag/md if md>0 else 0.0
        meanvec[(sname,gen)]=(mx,my,mag,md,ratio)
        STATS.append([sname,gen,len(idx),f'{np.median(a):.3f}',f'{q(a,90):.3f}',f'{a.max():.3f}',
                      f'{mx:.3f}',f'{my:.3f}',f'{mag:.3f}',f'{md:.3f}',f'{ratio:.3f}'])

with open(f'{OUT}/residual-stats.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['stratum','generation','n','median_m','p90_m','max_m','meanvec_dx_m','meanvec_dy_m','meanvec_mag_m','mean_dist_m','ratio_mag_over_dist'])
    for r in STATS: w.writerow(r)

# ---- per-precinct median d2 ----
per_pct=[]
for pid in sorted(set(pct_arr.tolist())):
    sel=nearest_precinct==pid
    if sel.sum()==0: continue
    per_pct.append((int(pid),int(sel.sum()),float(np.median(d2[sel])),float(q(d2[sel],90))))

# ---- verdict rules ----
md2_rec=np.median(d2[recut]); md2_non=np.median(d2[nonrecut])
md3_rec=np.median(d3[recut]); md3_non=np.median(d3[nonrecut])
R_A=md2_rec/md2_non if md2_non>0 else float('inf')
A1 = R_A>=3.0
A2 = md3_rec < md2_rec
HA = A1 and A2
ratios={s:meanvec[(s,'M2')][4] for s in ['RECUT-EDGE','NON-RECUT-EDGE','INTERIOR-AWAY']}
HB = all(r>0.5 for r in ratios.values())
if HA and HB: verdict='BOTH'
elif HA: verdict='H-A'
elif HB: verdict='H-B'
else: verdict='NEITHER'

# ---- supporting (non-circular) corridor test: ALL corners near recut vs nonrecut corridors ----
# recut corridor = 30m buffer of recut segments; nonrecut = 30m buffer of non-recut M2 lines
b2_nonrecut=b2.difference(recut_net.buffer(5.0))
cr=shapely.distance(P0,recut_net)<30.0
cn=(shapely.distance(P0,b2_nonrecut)<30.0)&(~cr)
supp={}
for nm,msk in [('recut_corridor',cr),('nonrecut_corridor',cn)]:
    if msk.sum()==0: continue
    supp[nm]={'n':int(msk.sum()),
              'med_d2':float(np.median(d2_0[msk])),
              'med_d3':float(np.median(shapely.distance(P0[msk],b3)))}

# ---- OSM magnitude reference (no interpretation) ----
osm=gpd.read_file('raw/stage-8/P2-osm-streets-ward.geojson').to_crs(CRS)
bosm=unary_union(osm.geometry.values)
dosm=shapely.distance(P,bosm)
osm_med=float(np.median(dosm))

summary={
 'n_corner_set':N,'n_recut':int(recut.sum()),'n_nonrecut':int(nonrecut.sum()),'n_interior':int(interior.sum()),
 'edge_tol':EDGE_TOL,'collect_tol':COLLECT_TOL,'recut_net_len':float(recut_net.length),
 'median_d2_recut':float(md2_rec),'median_d2_nonrecut':float(md2_non),'R_A':float(R_A),
 'median_d3_recut':float(md3_rec),'median_d2_recut_x':float(md2_rec),'median_d3_nonrecut':float(md3_non),
 'A1':bool(A1),'A2':bool(A2),'HA':bool(HA),'HB':bool(HB),'ratios_M2':ratios,'verdict':verdict,
 'supporting_corridors':supp,'osm_median_dist':osm_med,'per_precinct':per_pct,
 'meanvec':{f'{k[0]}|{k[1]}':list(v) for k,v in meanvec.items()},
}
json.dump(summary,open(f'{OUT}/_scratch/summary.json','w'),indent=1)

print('\n=== STATS BLOCK (per stratum x generation) ===')
print('stratum,generation,n,median,p90,max,meanvec_dx,meanvec_dy,meanvec_mag,meandist,ratio')
for r in STATS: print(','.join(map(str,r)))
print('\nper-precinct median d2:')
for pid,nn,md,p90 in per_pct: print(f'  pct {pid:2d} n={nn:4d} med {md:.2f} p90 {p90:.2f}')
print('\nRECUT-NET length m',round(summary['recut_net_len'],1))
print('R_A (med d2 recut / med d2 nonrecut) =',round(R_A,3),' A1(>=3x)=',A1)
print('A2 (med d3 recut < med d2 recut):',round(md3_rec,2),'<',round(md2_rec,2),'=',A2)
print('H-B ratios M2:',{k:round(v,3) for k,v in ratios.items()},' HB=',HB)
print('supporting corridors:',supp)
print('OSM median corner dist (magnitude ref):',round(osm_med,2))
print('VERDICT:',verdict)
print('sha P1',hashlib.sha256(open('raw/stage-8/P1-parcels-2021-ward.geojson','rb').read()).hexdigest())
