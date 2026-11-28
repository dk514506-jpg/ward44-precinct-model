import json
import urllib.parse as up
from fetch_b1 import fetch

BASE = "https://data.cityofchicago.org/resource/syp8-uezg.json"
WHERE = "within_box(the_geom,41.954451509,-87.666530197,41.932521591,-87.630423643)"

u_count = BASE + "?" + up.urlencode({"$select": "count(1)", "$where": WHERE})
u_samp = BASE + "?" + up.urlencode({"$where": WHERE, "$limit": "5"})

r1 = fetch(u_count, "probe/ward-count.json", "P4",
           "count(1) under ward bbox (size anchor)",
           "source-ladder host data.cityofchicago.org")
print("count", r1, open("probe/ward-count.json").read()[:200])

r2 = fetch(u_samp, "probe/ward-sample.json", "P5",
           "5-row ward-clipped sample (schema + join field check)",
           "source-ladder host data.cityofchicago.org")
sample = json.load(open("probe/ward-sample.json"))
print("sample rows", len(sample), "keys", list(sample[0].keys()) if sample else [])
print("first", json.dumps(sample[0])[:600] if sample else "EMPTY")
