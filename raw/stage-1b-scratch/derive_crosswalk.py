#!/usr/bin/env python
"""Stage 1b: legacy -> current W44 precinct crosswalk, per manifests/stage-1b-manifest.md.

Deviation D1 (documented in census): the current (M1) destination layer is NOT
restricted to ward 44. The 2022 remap moved parts of legacy W44 (notably 44002,
100%) into wards 32/46/47, so a W44-only destination layer cannot satisfy the
manifest's acceptance criteria (41 legacy precincts; >=99% area assignment).
Legacy M3 IS restricted to ward 44 (full_text startswith '44', ward==44).
"""
import glob, json, os
import geopandas as gpd
import pandas as pd
from shapely import make_valid

BASE = "/home/greenknight/ward44-model"
SCRATCH = f"{BASE}/raw/stage-1b-scratch"
EQUAL_AREA = "EPSG:32616"
THRESH = 0.001

res = {}
m3 = gpd.read_file(glob.glob(f"{SCRATCH}/m3/*.shp")[0])
m1 = gpd.read_file(glob.glob(f"{SCRATCH}/m1/*.shp")[0])
res["m3_crs"] = str(m3.crs); res["m1_crs"] = str(m1.crs)
res["m3_n"], res["m1_n"] = len(m3), len(m1)
res["crs_note"] = ("CRS identical EPSG:4326; no reprojection for alignment"
                   if m3.crs == m1.crs else "M3 reprojected to M1 CRS")
if m3.crs != m1.crs:
    m3 = m3.to_crs(m1.crs)

leg = m3[(m3["ward"].astype(int) == 44) & (m3["full_text"].astype(str).str.startswith("44"))].copy()
cur = m1.copy()  # full citywide destination layer (deviation D1)
leg = leg[["full_text", "geometry"]].rename(columns={"full_text": "legacy_full_text"})
cur = cur[["ward_preci", "ward", "geometry"]].rename(columns={"ward_preci": "new_ward_precinct"})
res["legacy_n"], res["current_n"] = len(leg), len(cur)

inv_l = int((~leg.geometry.is_valid).sum()); inv_c = int((~cur.geometry.is_valid).sum())
leg.loc[~leg.geometry.is_valid, "geometry"] = leg.loc[~leg.geometry.is_valid, "geometry"].apply(make_valid)
cur.loc[~cur.geometry.is_valid, "geometry"] = cur.loc[~cur.geometry.is_valid, "geometry"].apply(make_valid)
res["invalid_repaired_legacy"], res["invalid_repaired_current"] = inv_l, inv_c

leg = leg.to_crs(EQUAL_AREA); cur = cur.to_crs(EQUAL_AREA)
leg["legacy_area_m2"] = leg.geometry.area
cur["ward"] = cur["ward"].astype(int)
area = leg.set_index("legacy_full_text").legacy_area_m2

# --- pairwise area intersections (legacy x full-city current) ------------
rows = []
for _, lr in leg.iterrows():
    lg = lr.geometry
    for cr in cur[cur.intersects(lg)].itertuples():
        a = lg.intersection(cr.geometry).area
        if a > 0:
            rows.append((lr.legacy_full_text, cr.new_ward_precinct, cr.ward, a))
raw = pd.DataFrame(rows, columns=["legacy_full_text", "new_ward_precinct", "dest_ward", "overlap_area_m2"])
raw["raw_weight"] = raw.overlap_area_m2 / raw.legacy_full_text.map(area)

kept = raw[raw.raw_weight > THRESH].copy()
dropped = raw[raw.raw_weight <= THRESH].copy()
res.update(threshold=THRESH, pairs_raw=len(raw), pairs_kept=len(kept), pairs_dropped=len(dropped))
res["dropped_overlap_area_m2"] = float(dropped.overlap_area_m2.sum())
res["dropped_frac_of_legacy_union"] = float(dropped.overlap_area_m2.sum() / leg.legacy_area_m2.sum())
res["pairs_dropped_at_zero_area"] = int((dropped.overlap_area_m2 < 1e-6).sum())

cov_pre = kept.groupby("legacy_full_text").overlap_area_m2.sum() / area
res["coverage_pre_norm_min"] = float(cov_pre.min())
res["coverage_pre_norm_max"] = float(cov_pre.max())
res["legacy_lt_99pct"] = {k: round(v, 6) for k, v in cov_pre[cov_pre < 0.99].items()}

kept["weight"] = kept.overlap_area_m2 / kept.legacy_full_text.map(area)
sums = kept.groupby("legacy_full_text").weight.sum()
res["max_dev_before_norm"] = float((sums - 1).abs().max())
kept["weight"] = kept.weight / kept.legacy_full_text.map(sums)
sums2 = kept.groupby("legacy_full_text").weight.sum()
res["max_dev_after_norm"] = float((sums2 - 1).abs().max())
res["legacy_precincts_in_output"] = int(kept.legacy_full_text.nunique())
res["non44_destination_pairs"] = int((kept.dest_ward != 44).sum())
res["non44_legacy_precincts"] = sorted(kept.loc[kept.dest_ward != 44, "legacy_full_text"].unique().tolist())

kept = kept.sort_values(["legacy_full_text", "weight"], ascending=[True, False])
kept["rank"] = kept.groupby("legacy_full_text").cumcount() + 1
out = kept[["legacy_full_text", "new_ward_precinct", "overlap_area_m2", "weight", "rank"]]
out = out.sort_values(["legacy_full_text", "rank"]).reset_index(drop=True)
os.makedirs(f"{BASE}/tables", exist_ok=True)
OUT = f"{BASE}/tables/crosswalk_legacy_to_2023.csv"
out.to_csv(OUT, index=False, float_format="%.12g")
res["output_rows"] = len(out)

# --- sanity (a) ----------------------------------------------------------
cov = kept.groupby("legacy_full_text").overlap_area_m2.sum() / area
res["a_all_ge_99"] = bool((cov >= 0.99).all())
res["a_min"] = float(cov.min()); res["a_n_fail"] = int((cov < 0.99).sum())
res["a_fail_detail"] = {k: round(v, 6) for k, v in cov[cov < 0.99].items()}
res["a_worst5"] = cov.sort_values().head(5).round(6).to_dict()

# --- sanity (b) ----------------------------------------------------------
recv = kept.groupby("new_ward_precinct").weight.sum()
recv_44 = set(recv.index[recv.index.astype(str).str.startswith("44")])
all_44 = set(cur.loc[cur.ward == 44, "new_ward_precinct"].astype(str))
res["b_receiving_total"] = int((recv > 0).sum())
res["b_receiving_ward44"] = len(recv_44)
res["b_ward44_total"] = len(all_44)
res["b_all_ward44_receive"] = bool(recv_44 == all_44)
res["b_ward44_missing"] = sorted(all_44 - recv_44)
res["b_non44_receiving"] = sorted(set(recv.index) - recv_44)

# --- sanity (c): M5 block cross-check -----------------------------------
blocks = pd.read_csv(f"{BASE}/verified/stage-1/M5-census-blocks-2020.csv")
blk = gpd.GeoDataFrame(blocks, geometry=gpd.GeoSeries.from_wkt(blocks["the_geom"]), crs="EPSG:4326")
b44 = blk[blk["ward"].astype(int) == 44].to_crs(EQUAL_AREA).copy()
pts = gpd.GeoDataFrame(b44[["block_full"]], geometry=b44.geometry.representative_point(), crs=EQUAL_AREA)
jl = gpd.sjoin(pts, leg[["legacy_full_text", "geometry"]], how="left", predicate="within")
jc = gpd.sjoin(pts, cur[["new_ward_precinct", "geometry"]], how="left", predicate="within")
b44["legacy_full_text"] = jl["legacy_full_text"].values
b44["new_ward_precinct"] = jc["new_ward_precinct"].values
res["c_blocks_total"] = len(b44)
res["c_unassigned_legacy"] = int(b44.legacy_full_text.isna().sum())
res["c_unassigned_current"] = int(b44.new_ward_precinct.isna().sum())
area_dom = (kept.sort_values(["legacy_full_text", "weight"], ascending=[True, False])
            .groupby("legacy_full_text").head(1).set_index("legacy_full_text").new_ward_precinct)
bc = (b44.dropna(subset=["legacy_full_text", "new_ward_precinct"])
      .groupby(["legacy_full_text", "new_ward_precinct"]).size().rename("n").reset_index())
blk_dom = (bc.sort_values(["legacy_full_text", "n"], ascending=[True, False])
           .groupby("legacy_full_text").head(1).set_index("legacy_full_text").new_ward_precinct)
cmpd = pd.DataFrame({"area_dom": area_dom, "block_dom": blk_dom}).dropna(subset=["area_dom"])
agree = cmpd["area_dom"].astype(str) == cmpd["block_dom"].astype(str)
res["c_compared"] = int(len(cmpd)); res["c_agree_n"] = int(agree.sum())
res["c_agree_pct"] = float(round(100 * agree.mean(), 2))
# block-level detail on disagreements incl margin
detail = []
for lp in cmpd.index[~agree]:
    w = kept[kept.legacy_full_text == lp].set_index("new_ward_precinct").weight
    bn = bc[bc.legacy_full_text == lp].set_index("new_ward_precinct").n
    detail.append({"legacy": lp, "area_dom": str(cmpd.loc[lp, "area_dom"]),
                   "block_dom": str(cmpd.loc[lp, "block_dom"]),
                   "area_dom_w": round(float(w.get(cmpd.loc[lp, "area_dom"], 0)), 4),
                   "block_dom_w": round(float(w.get(cmpd.loc[lp, "block_dom"], 0)), 4),
                   "area_dom_blocks": int(bn.get(cmpd.loc[lp, "area_dom"], 0)),
                   "block_dom_blocks": int(bn.get(cmpd.loc[lp, "block_dom"], 0))})
res["c_disagreements"] = detail
res["c_blocks_by_legacy"] = bc.groupby("legacy_full_text").n.sum().astype(int).to_dict()
res["c_legacy_with_no_blocks"] = sorted(set(area_dom.index) - set(bc.legacy_full_text))

with open(f"{SCRATCH}/results.json", "w") as f:
    json.dump(res, f, indent=2, default=str)
print(json.dumps(res, indent=2, default=str))
print("\nWROTE", OUT, os.path.getsize(OUT), "bytes")
