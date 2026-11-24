import json, csv
from shapely.geometry import shape, mapping
from shapely.ops import transform

BASE = "/home/greenknight/ward44-model/raw/geography"

ward = json.load(open(f"{BASE}/ward44_boundary.geojson"))
ward_geom = shape(ward["features"][0]["geometry"])

bgs = json.load(open(f"{BASE}/blockgroups_tigerweb_bbox.geojson"))

# Project to a local equal-area-ish CRS approximation.
# Use Albers equal-area for Illinois via simple spherical formula is overkill;
# instead use UTM zone 16N (EPSG:32616) via pyproj if available, else planar approx.
try:
    from pyproj import Transformer
    tr = Transformer.from_crs("EPSG:4326", "EPSG:32616", always_xy=True)
    proj = lambda geom: transform(tr.transform, geom)
    have_proj = True
except Exception:
    proj = lambda geom: geom
    have_proj = False

ward_p = proj(ward_geom)
ward_area = ward_p.area
rows = []
for f in bgs["features"]:
    g = shape(f["geometry"])
    gp = proj(g)
    inter = gp.intersection(ward_p)
    if inter.is_empty or inter.area == 0:
        continue
    frac = inter.area / gp.area
    rows.append({
        "GEOID": f["properties"]["GEOID"],
        "NAME": f["properties"]["NAME"],
        "TRACT": f["properties"]["TRACT"],
        "BLKGRP": f["properties"]["BLKGRP"],
        "bg_area_m2": round(gp.area, 1),
        "inter_area_m2": round(inter.area, 1),
        "frac_in_ward": round(frac, 5),
    })

rows.sort(key=lambda r: r["GEOID"])
out = f"{BASE}/bg_ward44_crosswalk.csv"
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)

tot = sum(r["inter_area_m2"] for r in rows)
print("projected:", have_proj)
print("ward area m2:", round(ward_area, 1))
print("sum intersect area:", round(tot, 1))
print("block groups intersecting:", len(rows))
print("fully inside (frac>0.999):", sum(1 for r in rows if r["frac_in_ward"] > 0.999))
print("partial:", sum(1 for r in rows if r["frac_in_ward"] <= 0.999))
print("wrote", out)
for r in rows:
    print(r["GEOID"], r["frac_in_ward"])
