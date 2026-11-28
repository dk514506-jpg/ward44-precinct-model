import hashlib
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

STAGE = Path(__file__).resolve().parent
ALLOWED_HOST = "data.cityofchicago.org"
DATASET = "dj47-wfun"
BBOX = "41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358"
url = ("https://" + ALLOWED_HOST + "/resource/" + DATASET + ".geojson"
       + "?$where=within_box(the_geom," + BBOX + ")&$limit=1000&$order=objectid")
dest = STAGE / "bulk" / "zoning-ward-bbox-source.geojson"
if urllib.parse.urlparse(url).hostname != ALLOWED_HOST:
    raise SystemExit("HOST GATE FAIL")
retries = 0
for attempt in range(3):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ward44-z1/1.0"})
        with urllib.request.urlopen(req, timeout=180) as r:
            raw = r.read()
            code = r.status
            final = r.geturl()
        if urllib.parse.urlparse(final).hostname != ALLOWED_HOST:
            raise SystemExit("REDIRECT HOST GATE FAIL: " + final)
        dest.write_bytes(raw)
        event = {"row_id": "B1", "event": "FETCH", "host": ALLOWED_HOST, "resource": url,
                 "purpose": "ward-clipped bulk current zoning polygons (all 408 pinned bbox rows)",
                 "status": "CAPTURED", "http_code": code, "bytes": len(raw),
                 "source_sha256": hashlib.sha256(raw).hexdigest(), "retry_count": retries,
                 "file": str(dest.relative_to(STAGE))}
        break
    except Exception as exc:
        retries += 1
        if retries == 3:
            event = {"row_id": "B1", "event": "FETCH", "host": ALLOWED_HOST, "resource": url,
                     "purpose": "ward-clipped bulk current zoning polygons",
                     "status": "FAILED-AFTER-3", "http_code": "", "bytes": 0,
                     "source_sha256": "", "retry_count": retries, "error": repr(exc), "file": ""}
        else:
            time.sleep(2 * retries)
Path(STAGE / "bulk" / "bulk-event.json").write_text(json.dumps(event, indent=2))
print(json.dumps(event, indent=2))
if event["status"] == "CAPTURED":
    d = json.loads(raw)
    print("features:", len(d.get("features", [])), "crs:", d.get("crs"))
