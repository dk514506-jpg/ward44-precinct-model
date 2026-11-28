import json
import os
import urllib.parse as up
from fetch_b1 import fetch

BASE = "https://data.cityofchicago.org/resource/syp8-uezg.json"
WHERE = "within_box(the_geom,41.954451509,-87.666530197,41.932521591,-87.630423643)"
LIMIT = 2000
EXPECTED = 9675

all_rows = []
for k, offset in enumerate(range(0, EXPECTED, LIMIT), start=1):
    params = {"$where": WHERE, "$order": ":id", "$limit": str(LIMIT),
              "$offset": str(offset)}
    url = BASE + "?" + up.urlencode(params)
    path = "bulk/chunk-%02d.json" % k
    r = fetch(url, path, "B%d" % k,
              "ward-bbox bulk chunk %d offset %d" % (k, offset),
              "source-ladder host data.cityofchicago.org; post-probe bulk")
    rows = json.load(open(path))
    print("B%d" % k, r["bytes"], len(rows), r["sha"])
    all_rows.extend(rows)

print("TOTAL rows fetched:", len(all_rows), "expected", EXPECTED)
ids = [str(r.get("bldg_id")) for r in all_rows]
print("distinct bldg_id:", len(set(ids)))
os.makedirs("bulk", exist_ok=True)
with open("bulk/footprints-ward44-source.json", "w") as fh:
    json.dump(all_rows, fh, sort_keys=True, separators=(",", ":"))
import hashlib
raw = open("bulk/footprints-ward44-source.json", "rb").read()
print("consolidated source sha256", hashlib.sha256(raw).hexdigest(), len(raw), "bytes")
