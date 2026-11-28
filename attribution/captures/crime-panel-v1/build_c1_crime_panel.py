#!/home/greenknight/miniconda/bin/python
"""Deterministic C1 crime-panel build. Frozen inputs + captured bulk -> derived CSVs."""
import csv, json, sys
from collections import Counter, defaultdict
from shapely.geometry import Point, shape
from shapely.wkt import loads as wkt_loads
from shapely.strtree import STRtree
from shapely.prepared import prep

ROOT = "/home/greenknight/ward44-model"
STAGE = ROOT + "/attribution/captures/crime-panel-v1"
M4 = ROOT + "/verified/stage-1/M4-ward44-boundary.geojson"
M5 = ROOT + "/verified/stage-1/M5-census-blocks-2020.csv"
BULK = [STAGE + "/bulk/bulk-%d.csv" % o for o in (0, 50000, 100000, 150000)]

URABLE = {"01A","01B","02A","02B","02C","03A","03B","03C",
          "04A","04B","04C","05","06","07","09"}
VINTAGE = "M5-2020-blocks | M4-2022-ward | fixed-geography (2001-2026)"
PUB = ["id","case_number","date","block","iucr","primary_type","description",
       "location_description","ward","fbi_code","year","latitude","longitude"]

def classify(code):
    c = (code or "").strip()
    if not c:
        return "UNMAPPED"
    if c in URABLE:
        return "URABLE"
    return "NON-URABLE"

def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)

def main():
    # --- frozen M4 boundary ---
    gj = json.load(open(M4))
    polys = [shape(f["geometry"]) for f in gj["features"]]
    m4 = polys[0] if len(polys) == 1 else polys[0].union(*polys[1:])
    pm4 = prep(m4)

    # --- frozen M5 blocks / tract universe ---
    blocks = []
    with open(M5, newline="") as f:
        for r in csv.DictReader(f):
            bf = r["block_full"].strip()
            tf = bf[:11]
            blocks.append((bf, tf, wkt_loads(r["the_geom"])))
    geoms = [b[2] for b in blocks]
    tree = STRtree(geoms)
    tract_blocks = Counter()
    for bf, tf, g in blocks:
        if pm4.intersects(g):
            tract_blocks[tf] += 1
    universe = sorted(tract_blocks)
    uset = set(universe)

    # --- captured bulk rows ---
    all_rows = []
    for p in BULK:
        with open(p, newline="") as f:
            for r in csv.DictReader(f):
                all_rows.append(r)

    # --- census of fbi_code vocabulary over all captured rows ---
    code_primary = defaultdict(set)
    code_cap = Counter()
    for r in all_rows:
        c = (r["fbi_code"] or "").strip()
        code_cap[c] += 1
        code_primary[c].add((r["primary_type"] or "").strip())

    # --- edge rule + geography assignment ---
    inc = []                      # IN-M4 rows
    status = Counter()
    inc_tract = Counter()
    inc_year = set()
    bad_year = 0
    for r in all_rows:
        try:
            lon = float(r["longitude"]); lat = float(r["latitude"])
        except (TypeError, ValueError):
            status["OUT-M4-UNGEOCODABLE"] += 1
            continue
        pt = Point(lon, lat)
        if not pm4.intersects(pt):          # boundary-touching = IN
            status["OUT-M4-BBOX"] += 1
            continue
        cand = [i for i in tree.query(pt) if geoms[i].intersects(pt)]
        if not cand:
            status["IN-M4-NOBLOCK"] += 1
            continue
        idx = min(cand, key=lambda i: blocks[i][0])   # deterministic tie: smallest block_full
        bf, tf, _ = blocks[idx]
        if tf not in uset:
            status["IN-M4-TRACT-OUTSIDE-UNIVERSE"] += 1
            continue
        yr = (r["year"] or "").strip()
        if not yr.isdigit():
            bad_year += 1
            yr = (r["date"] or "")[:4]
        if not yr.isdigit():
            status["IN-M4-BAD-YEAR"] += 1
            continue
        status["IN-M4-ASSIGNED"] += 1
        inc_tract[tf] += 1
        inc_year.add(int(yr))
        out = {k: (r[k] or "") for k in PUB}
        out["m5_block"] = bf
        out["tract_fips"] = tf
        out["class_group"] = classify(r["fbi_code"])
        out["_year"] = int(yr)
        inc.append(out)

    inc.sort(key=lambda x: (int(x["id"]) if x["id"].isdigit() else x["id"]))

    # --- c1-incidents-ward44.csv ---
    write_csv(STAGE + "/c1-incidents-ward44.csv",
              PUB + ["m5_block","tract_fips","class_group"],
              [[o[k] for k in PUB] + [o["m5_block"],o["tract_fips"],o["class_group"]] for o in inc])

    # --- c1-universe.csv (reachability census) ---
    write_csv(STAGE + "/c1-universe.csv",
              ["tract_fips","vintage_label","n_m5_blocks_in_ward","n_incidents"],
              [[t, VINTAGE, tract_blocks[t], inc_tract.get(t,0)] for t in universe])

    # --- c1-class-map.csv (versioned against published fbi_code vocabulary) ---
    cmap = []
    for c in sorted(code_cap):
        cmap.append([c or "(blank)", classify(c), "|".join(sorted(code_primary[c])),
                     code_cap[c], sum(1 for o in inc if (o["fbi_code"] or "").strip() == c)])
    write_csv(STAGE + "/c1-class-map.csv",
              ["fbi_code","class_group","primary_types","n_captured","n_in_ward"], cmap)

    # --- c1-tract-year-counts.csv (full cross product; zeros carried) ---
    classes = sorted({o["class_group"] for o in inc}) or ["URABLE","NON-URABLE"]
    if "NON-URABLE" not in classes: classes.append("NON-URABLE"); classes.sort()
    if "URABLE" not in classes: classes.append("URABLE"); classes.sort()
    cell = Counter((o["_year"], o["tract_fips"], o["class_group"]) for o in inc)
    years = list(range(min(inc_year), max(inc_year)+1)) if inc_year else []
    rows = [[VINTAGE, y, t, g, cell.get((y,t,g),0)]
            for y in years for t in universe for g in classes]
    write_csv(STAGE + "/c1-tract-year-counts.csv",
              ["vintage_label","year","tract_fips","class_group","n_incidents"], rows)

    # --- diagnostics / conservation ---
    print("BULK_ROWS", len(all_rows))
    print("STATUS", dict(status))
    print("UNIVERSE_TRACTS", len(universe), "M5_BLOCKS_IN_M4", sum(tract_blocks.values()))
    print("IN_ROWS", len(inc), "DISTINCT_ID", len({o["id"] for o in inc}))
    print("YEARS", (min(inc_year), max(inc_year)) if inc_year else None, "BAD_YEAR_REPAIRED", bad_year)
    print("CELL_SUM", sum(cell.values()), "CELL_ROWS", len(rows), "CLASSES", classes)
    print("ZERO_INCIDENT_TRACTS", sum(1 for t in universe if inc_tract.get(t,0)==0))
    print("CLASS_MAP_CODES", len(cmap), "UNMAPPED_CODES",
          [r[0] for r in cmap if r[1]=="UNMAPPED"])
    checks = {
        "bulk_eq_ceiling": len(all_rows)==150436,
        "status_partition": sum(status.values())==len(all_rows),
        "cell_eq_in": sum(cell.values())==len(inc),
        "universe_covered": all(inc_tract.get(t,0)>=0 for t in universe),
        "no_outside_universe": status.get("IN-M4-TRACT-OUTSIDE-UNIVERSE",0)==0,
        "no_noblock": status.get("IN-M4-NOBLOCK",0)==0,
        "id_unique": len({o["id"] for o in inc})==len(inc),
    }
    print("CHECKS", checks)
    assert all(checks.values()), "CONSERVATION FAIL"

if __name__ == "__main__":
    main()
