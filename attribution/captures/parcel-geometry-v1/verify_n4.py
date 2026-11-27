# Independent N4 verifier: re-derives facts from frozen inputs, does not import build_n4.py.
import csv
import json
import os

import pandas as pd
from pyproj import Transformer
from shapely import transform
from shapely.geometry import shape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))


def p(rel):
    return os.path.join(ROOT, rel)


fails = []


def check(name, got, want):
    ok = got == want
    print(("OK  " if ok else "FAIL") + " %-34s got=%s want=%s" % (name, got, want))
    if not ok:
        fails.append(name)


p1 = json.load(open(p("raw/stage-8/P1-parcels-2021-ward.geojson"), encoding="utf-8"))
m4 = shape(json.load(open(p("verified/stage-1/M4-ward44-boundary.geojson"), encoding="utf-8"))["features"][0]["geometry"])
rep = sum(1 for f in p1["features"] if m4.covers(shape(f["geometry"]).representative_point()))
cen = sum(1 for f in p1["features"] if m4.covers(shape(f["geometry"]).centroid))
check("rep-point features", rep, 5230)
check("centroid alt features", cen, 5229)
check("source features", len(p1["features"]), 5230)

out = json.load(open(os.path.join(HERE, "n4-parcels-ward44.geojson"), encoding="utf-8"))
check("output features", len(out["features"]), 5230)
check("output distinct pin10", len({f["properties"]["pin10"] for f in out["features"]}), 5137)
check("all area_m2 positive", all(f["properties"]["area_m2"] > 0 for f in out["features"]), True)

tf = Transformer.from_crs("EPSG:4326", "EPSG:6454", always_xy=True).transform
for idx in (0, 100, 1000, 4000, 5229):
    f = out["features"][idx]
    g = shape(p1["features"][int(f["properties"]["poly_id"][3:])]["geometry"])
    area = transform(g, lambda c: __import__("numpy").column_stack(tf(c[:, 0], c[:, 1]))).area
    check("area_m2 sample %d" % idx, abs(area - f["properties"]["area_m2"]) < 1e-4, True)

axis = pd.read_csv(p("attribution/analysis/n2-corridor/n2-corridor-axis.csv"), skiprows=1, dtype=str)
addr = pd.read_csv(p("attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv"), dtype=str, keep_default_na=False)
check("axis distinct", axis.pin10.nunique(), 5133)
check("addr distinct pin10", addr.pin10.nunique(), 5133)

tax = pd.read_csv(os.path.join(HERE, "n4-taxpin-vs-physical.csv"), dtype=str, keep_default_na=False)
check("taxpin rows", len(tax), 5137)
check("axis covered in taxpin", set(axis.pin10).issubset(set(tax.pin10)), True)
check("geom covered in taxpin", {f["properties"]["pin10"] for f in out["features"]}.issubset(set(tax.pin10)), True)
check("aggregate rows", sorted(tax[tax["flags"].str.contains("AGGREGATE-99XX")].pin10.tolist()),
      ["1420999001", "1421999001", "1428999001", "1429999001"])
check("malformed rows", int((tax.malformed_pin14 == "1").sum()), 17)
check("collapse members", int((tax.collapse_member == "1").sum()), 57)
check("distinct groups over axis", tax[tax.in_axis == "1"].dedup_group.nunique(), 5104)

col = pd.read_csv(os.path.join(HERE, "n4-tieback-collapse.csv"), dtype=str, keep_default_na=False)
check("collapse file rows", len(col), 57)
check("collapse groups", col.dedup_group.nunique(), 28)
check("collapse savings", int(col.collapse_saving.astype(int).sum()), 29)

prec = pd.read_csv(os.path.join(HERE, "n4-physical-parcels-by-precinct.csv"), dtype=str, keep_default_na=False)
check("precinct rows", len(prec), 21)
check("physical sum", int(prec.physical_parcels.astype(int).sum()), 5104)
check("tax sum", int(prec.m2_tax_pin10.astype(int).sum()), 5133)
check("delta sum", int(prec.delta_physical_minus_tax.astype(int).sum()), -29)
check("row delta consistency", all(
    int(r.delta_physical_minus_tax) == int(r.physical_parcels) - int(r.m2_tax_pin10)
    for r in prec.itertuples(index=False)), True)
check("m1m2 feature sum", int(prec.m1_to_m2_reassigned_features.astype(int).sum()), 98)
check("m1m2 pin10 sum", int(prec.m1_to_m2_reassigned_pin10.astype(int).sum()), 83)

probe_sha = __import__("hashlib").sha256(
    open(os.path.join(HERE, "n4-source-probe.md"), "rb").read()).hexdigest()
check("probe byte-stable", probe_sha, "3596a0399b7e28ad4ca9b2450ebca1c69dffec7ee6570a612f47b0ff5cbd0e26")

with open(os.path.join(HERE, "chunk-log.csv")) as fh:
    cl = list(csv.DictReader(fh))
check("chunk-log fetch rows", sum(1 for r in cl if "NON-FETCH" not in r["event"]), 0)

print("VERDICT: %s (%d failures)" % ("INDEPENDENT-PASS CLEAN" if not fails else "FAIL", len(fails)))
