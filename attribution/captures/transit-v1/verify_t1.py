import csv, hashlib, json, os
from collections import Counter

from pyproj import Transformer
from shapely.geometry import Point, shape
from shapely.ops import transform as shp_transform

STAGE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(STAGE, "..", "..", ".."))
TO6454 = Transformer.from_crs(4326, 6454, always_xy=True)
fails = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("  " + detail if detail else ""))
    if not cond:
        fails.append(name)


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    axis_path = os.path.join(ROOT, "attribution/analysis/n2-corridor/n2-corridor-axis.csv")
    axis = [r for i, r in enumerate(csv.DictReader((ln for j, ln in enumerate(open(axis_path, encoding="utf-8")) if j != 0))) if True]

    with open(os.path.join(STAGE, "t1-pin-station-distance.csv"), encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    data_lines = [ln for ln in lines if ln and not ln.startswith("#")]
    rdr = csv.DictReader(data_lines)
    rows = list(rdr)

    check("row_count_5133", len(rows) == 5133, str(len(rows)))
    p1 = [r["pin10"] for r in rows]
    check("unique_pins", len(set(p1)) == 5133)
    check("pin_set_equals_axis", set(p1) == set(r["pin10"] for r in axis))
    check("axis_equals_universe", len(axis) == 5133)

    bands = Counter(r["band"] for r in rows)
    check("band_set", set(bands) <= {"LE400", "400-800", "800-1600", "GT1600"}, str(dict(bands)))
    check("band_sum", sum(bands.values()) == 5133, str(dict(bands)))

    misband = []
    for r in rows:
        d = float(r["nearest_station_dist_m"])
        exp = "LE400" if d <= 400 else "400-800" if d <= 800 else "800-1600" if d <= 1600 else "GT1600"
        if exp != r["band"]:
            misband.append(r["pin10"])
    check("band_matches_distance", not misband, str(len(misband)))

    dvals = [float(r["nearest_station_dist_m"]) for r in rows]
    bvals = [float(r["nearest_brown_dist_m"]) for r in rows]
    check("metre_scale_not_degrees", max(dvals) > 100.0 and max(dvals) < 10000.0,
          "max %.3f min %.3f" % (max(dvals), min(dvals)))
    check("brown_distances_positive", all(v > 0 for v in bvals), "min %.3f" % min(bvals))

    st = json.load(open(os.path.join(STAGE, "t1-stations.geojson"), encoding="utf-8"))
    names = set(f["properties"]["longname"] for f in st["features"])
    brown_names = set(f["properties"]["longname"] for f in st["features"] if f["properties"]["brown_line"])
    check("nearest_names_in_set", all(r["nearest_station_name"] in names for r in rows))
    check("brown_names_in_set", all(r["nearest_brown_station_name"] in brown_names for r in rows))
    check("named_four_and_diversey", {"Addison-North Main", "Belmont-North Main", "Southport",
                                      "Wellington", "Diversey"} <= names,
          "radius set size %d" % len(names))
    check("paulina_and_brown_addison", {"Paulina", "Addison-Ravenswood"} <= names)

    unk = [r for r in rows if r["addr_flag"] == "ADDR-UNKNOWN"]
    check("addr_unknown_10", len(unk) == 10, str(len(unk)))
    check("addr_unknown_all_measure", all(r["nearest_station_dist_m"] and r["rep_x_6454_m"] for r in unk))
    check("addr_unknown_literal", all(r["address"] == "UNKNOWN" for r in unk))

    ln = json.load(open(os.path.join(STAGE, "t1-rail-lines.geojson"), encoding="utf-8"))
    brown_lines = [f for f in ln["features"] if f["properties"]["brown_line"]]
    check("brown_line_labeled", len(ln["features"]) > 0 and len(brown_lines) > 0,
          "%d line features, %d brown" % (len(ln["features"]), len(brown_lines)))

    src_st = json.load(open(os.path.join(STAGE, "bulk/stations-source.json"), encoding="utf-8"))
    src_ln = json.load(open(os.path.join(STAGE, "bulk/lines-source.json"), encoding="utf-8"))
    check("source_counts", len(src_st) == 145 and len(src_ln) == 153,
          "%d/%d" % (len(src_st), len(src_ln)))
    check("source_shas", sha(os.path.join(STAGE, "bulk/stations-source.json")) ==
          "cdbeb7438ca85f30301923e61e27bcbc338394e651189c753c5f6c1d9b8fc8e7" and
          sha(os.path.join(STAGE, "bulk/lines-source.json")) ==
          "c1502a651f916f4382a162c18f46c89644a919157c151c45ea49939470d87b89")

    with open(os.path.join(STAGE, "chunk-log.csv"), encoding="utf-8") as fh:
        log = list(csv.DictReader(fh))
    check("chunklog_all_pinned_host", all(
        r["url"].startswith("https://data.cityofchicago.org/") for r in log),
        "%d rows" % len(log))
    check("chunklog_no_failures", all("FAILED" not in r["status"] for r in log))

    frozen = [
        (os.path.join(ROOT, "verified/stage-1/M4-ward44-boundary.geojson"),
         "cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56"),
        (os.path.join(ROOT, "attribution/analysis/n2-corridor/n2-corridor-axis.csv"),
         "bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79"),
        (os.path.join(ROOT, "raw/stage-8/P1-parcels-2021-ward.geojson"),
         "ad5624e649e1cb885c48f391c5a5e5f3147ced291452f77d2e651498f5e69c74"),
    ]
    check("frozen_inputs_unchanged", all(sha(p) == s for p, s in frozen))
    check("probe_byte_stable", sha(os.path.join(STAGE, "t1-source-probe.md")) ==
          "ef00f31dcaf73b0ec237fc0b84142092155a7a4129ba6c7fd6578dbedf6134d9")

    ward = shape(json.load(open(os.path.join(ROOT, "verified/stage-1/M4-ward44-boundary.geojson"),
                                encoding="utf-8"))["features"][0]["geometry"])
    ward_m = shp_transform(lambda x, y, z=None: TO6454.transform(x, y), ward)
    t2 = json.load(open(os.path.join(ROOT, "raw/stage-7c/T2-rail-stations.json"), encoding="utf-8"))
    ref = {"Diversey": 7, "Sheridan": 132, "Fullerton": 828, "Wilson": 1148, "Lawrence": 1656}
    ok = True
    for e in t2["elements"]:
        n = e["tags"].get("name")
        if n in ref:
            d = Point(TO6454.transform(e["lon"], e["lat"])).distance(ward_m)
            if abs(d - ref[n]) > 1.5:
                ok = False
            print("  T2-REF", n, round(d, 1), "vs pin", ref[n])
    check("t2_distance_pipeline_reproduced", ok)

    print("GT1600 pins", [r["pin10"] for r in rows if r["band"] == "GT1600"])
    print("FINAL", "INDEPENDENT-PASS CLEAN" if not fails else "FAILURES:" + str(fails))
    return 0 if not fails else 1


if __name__ == "__main__":
    raise SystemExit(main())
