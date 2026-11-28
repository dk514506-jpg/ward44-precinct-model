#!/home/greenknight/miniconda/bin/python
"""Independent verifier for C1 outputs. Does not import the builder."""
import csv, hashlib, json
from collections import Counter, defaultdict
from shapely.geometry import Point, shape
from shapely.wkt import loads as wkt_loads
from shapely.strtree import STRtree
from shapely.prepared import prep

R = "/home/greenknight/ward44-model"
S = R + "/attribution/captures/crime-panel-v1"
PINS = {
    R + "/attribution/CHARGE-ATTR-C1-CRIME-PANEL-v1.md":
        "c10ea17714582284b5486c017c7e1c3d99b8109abaced49e73cc7af95462facb",
    R + "/verified/stage-1/M4-ward44-boundary.geojson":
        "cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56",
    R + "/attribution/analysis/n2-corridor/n2-corridor-axis.csv":
        "bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79",
    R + "/verified/stage-1/M5-census-blocks-2020.csv":
        "fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278",
}
GATE_CHUNKLOG_SHA = "235ad4ad4d2a51bdbd2a96d76d1f9ceb907315d8eefa88425b3f0fb67120d699"
PROBE_SHA = "cba2b4b2c56efe859648c3582f7706b15e7714e2788e6ff6e5b6ba126bbd9ae6"
URABLE = {"01A","01B","02A","02B","02C","03A","03B","03C",
          "04A","04B","04C","05","06","07","09"}

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def rows(p):
    with open(p, newline="") as f:
        return list(csv.DictReader(f))

def main():
    fails = []
    def ck(name, ok, detail=""):
        print(("PASS" if ok else "FAIL"), name, detail)
        if not ok: fails.append(name)

    # 1 frozen shas
    for p, h in PINS.items():
        ck("frozen-sha " + p.split("/")[-1], sha(p) == h)
    # 2 probe + chunk-log gate byte-stability (probe rows are prefix of close log)
    ck("probe byte-stable", sha(S + "/c1-source-probe.md") == PROBE_SHA)
    raw = open(S + "/chunk-log.csv", "rb").read()
    prefix = b"\n".join(raw.split(b"\n")[:11]) + b"\n"
    ck("chunk-log gate prefix", hashlib.sha256(prefix).hexdigest() == GATE_CHUNKLOG_SHA)
    clog = rows(S + "/chunk-log.csv")
    ck("chunk-log 14 rows", len(clog) == 14, str(len(clog)))
    ck("chunk-log single host", all(r["host"] == "data.cityofchicago.org" for r in clog))
    ck("chunk-log no retries", all(r["retry_count"] == "0" for r in clog))
    ck("chunk-log all CAPTURED", all(r["status"] == "CAPTURED" for r in clog))

    # 3 frozen M4/M5 geometry
    gj = json.load(open(R + "/verified/stage-1/M4-ward44-boundary.geojson"))
    gs = [shape(f["geometry"]) for f in gj["features"]]
    m4 = gs[0] if len(gs) == 1 else gs[0].union(*gs[1:])
    pm4 = prep(m4)
    blocks = []
    for r in rows(R + "/verified/stage-1/M5-census-blocks-2020.csv"):
        bf = r["block_full"].strip()
        blocks.append((bf, bf[:11], wkt_loads(r["the_geom"])))
    geoms = [b[2] for b in blocks]
    tree = STRtree(geoms)
    bmap = {b[0]: b[1] for b in blocks}
    universe = {b[1] for b in blocks if pm4.intersects(b[2])}

    # 4 independent full re-derivation of edge rule + assignment over bulk
    bulk = []
    for off in (0, 50000, 100000, 150000):
        bulk += rows(S + "/bulk/bulk-%d.csv" % off)
    ck("bulk = ceiling 150436", len(bulk) == 150436, str(len(bulk)))
    reinc = {}
    status = Counter()
    for r in bulk:
        try:
            pt = Point(float(r["longitude"]), float(r["latitude"]))
        except (TypeError, ValueError):
            status["OUT-M4-UNGEOCODABLE"] += 1
            continue
        if not pm4.intersects(pt):
            status["OUT-M4-BBOX"] += 1
            continue
        hit = [i for i in tree.query(pt) if geoms[i].intersects(pt)]
        if not hit:
            status["IN-M4-NOBLOCK"] += 1
            continue
        bf = min((blocks[i][0] for i in hit))
        t = bmap[bf]
        if t not in universe:
            status["IN-M4-TRACT-OUTSIDE-UNIVERSE"] += 1
            continue
        status["IN-M4-ASSIGNED"] += 1
        reinc[r["id"]] = (t, bf, "URABLE" if (r["fbi_code"] or "").strip() in URABLE else
                          ("NON-URABLE" if (r["fbi_code"] or "").strip() else "UNMAPPED"))
    print("INDEPENDENT STATUS", dict(status))

    # 5 output files
    inc = rows(S + "/c1-incidents-ward44.csv")
    uni = rows(S + "/c1-universe.csv")
    cmap = rows(S + "/c1-class-map.csv")
    ty = rows(S + "/c1-tract-year-counts.csv")
    inc_ids = [r["id"] for r in inc]
    ck("incident rows = independent IN", len(inc) == len(reinc))
    ck("incident ids = independent id set", set(inc_ids) == set(reinc))
    ck("incident ids unique", len(set(inc_ids)) == len(inc_ids))
    ck("incident tracts in universe", all(r["tract_fips"] in universe for r in inc))
    ck("incident assignment matches independent",
       all(reinc[r["id"]] == (r["tract_fips"], r["m5_block"], r["class_group"]) for r in inc))
    ck("universe rows = 35", len(uni) == 35, str(len(uni)))
    ck("universe geoids = independent universe",
       {r["tract_fips"] for r in uni} == universe)
    ck("universe 11-digit geoids", all(len(r["tract_fips"]) == 11 and r["tract_fips"].isdigit() for r in uni))
    expected_uni = Counter(r["tract_fips"] for r in inc)
    ck("universe reachability counts",
       all(int(r["n_incidents"]) == expected_uni.get(r["tract_fips"], 0) for r in uni))
    zero = sum(1 for r in uni if int(r["n_incidents"]) == 0)
    ck("zero-incident tracts carried", zero == 12, str(zero))
    ck("class-map coverage of in-ward rows",
       sum(int(r["n_in_ward"]) for r in cmap) == len(inc))
    ck("class-map groups", all(r["class_group"] in ("URABLE","NON-URABLE","UNMAPPED") for r in cmap))

    # 6 tract-year cell-by-cell independent reaggregation
    cell = Counter((r["year"], r["tract_fips"], r["class_group"]) for r in inc)
    ty_cell = {(r["year"], r["tract_fips"], r["class_group"]): int(r["n_incidents"]) for r in ty}
    ck("tract-year no duplicate cells", len(ty_cell) == len(ty))
    ck("tract-year = independent reaggregation",
       all(ty_cell.get(k, 0) == v for k, v in cell.items()) and
       all(v == 0 or ty_cell.get(k, 0) == v for k, v in ty_cell.items()))
    ck("tract-year sum = incident rows", sum(int(r["n_incidents"]) for r in ty) == len(inc))
    years = sorted({int(r["year"]) for r in inc})
    want_years = set(range(min(years), max(years) + 1))
    ck("tract-year full year cross product",
       {int(r["year"]) for r in ty} == want_years)
    ck("tract-year vintage label on every row",
       all("M5-2020" in r["vintage_label"] and "M4-2022" in r["vintage_label"] for r in ty))

    print("VERIFIER_FAILURES", fails)
    assert not fails, "INDEPENDENT VERIFY FAIL"
    print("INDEPENDENT-PASS CLEAN — 0 failures")

if __name__ == "__main__":
    main()
