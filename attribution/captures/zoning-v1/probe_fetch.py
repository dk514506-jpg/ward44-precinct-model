import csv
import hashlib
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

STAGE = Path(__file__).resolve().parent
PROBE = STAGE / "probe"
ALLOWED_HOST = "data.cityofchicago.org"
DATASET = "7cve-jgbp"
BBOX = "41.954451508803714,-87.66653019704539,41.932521590563546,-87.63042364347358"


def fetch(row_id, url, dest, purpose):
    parsed = urllib.parse.urlparse(url)
    if parsed.hostname != ALLOWED_HOST:
        raise SystemExit("HOST GATE FAIL: " + parsed.hostname)
    retries = 0
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ward44-z1/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read()
                code = r.status
                final = r.geturl()
            if urllib.parse.urlparse(final).hostname != ALLOWED_HOST:
                raise SystemExit("REDIRECT HOST GATE FAIL: " + final)
            dest.write_bytes(raw)
            return {
                "row_id": row_id,
                "event": "FETCH",
                "host": ALLOWED_HOST,
                "resource": url,
                "purpose": purpose,
                "status": "CAPTURED",
                "http_code": code,
                "bytes": len(raw),
                "source_sha256": hashlib.sha256(raw).hexdigest(),
                "retry_count": retries,
                "file": str(dest.relative_to(STAGE)),
            }
        except Exception as exc:
            last = exc
            retries += 1
            if retries < 3:
                time.sleep(2 * retries)
    return {
        "row_id": row_id,
        "event": "FETCH",
        "host": ALLOWED_HOST,
        "resource": url,
        "purpose": purpose,
        "status": "FAILED-AFTER-3",
        "http_code": "",
        "bytes": 0,
        "source_sha256": "",
        "retry_count": retries,
        "error": repr(last),
        "file": "",
    }


base = "https://" + ALLOWED_HOST
jobs = [
    ("P1", base + "/api/catalog/v1?q=zoning%20districts&limit=20", PROBE / "catalog-search.json", "catalog search: confirm current zoning district dataset id"),
    ("P2", base + "/api/views/" + DATASET + ".json", PROBE / "view-metadata.json", "dataset view metadata: name, rowsUpdatedAt, owner"),
    ("P3", base + "/api/views/metadata/v1/" + DATASET + ".json", PROBE / "column-metadata.json", "column metadata: license/attribution and field list"),
    ("P4", base + "/resource/" + DATASET + ".json?$select=count(1)&$where=within_box(the_geom," + BBOX + ")", PROBE / "ward-bbox-count.json", "ward-bbox feature count (layer's own count, pinned before bulk)"),
    ("P5", base + "/resource/" + DATASET + ".geojson?$where=within_box(the_geom," + BBOX + ")&$limit=5", PROBE / "ward-sample.geojson", "5-row sample: verify district-class join field and geometry shape"),
]

events = [fetch(*job) for job in jobs]
with (PROBE / "events.json").open("w") as fh:
    json.dump(events, fh, indent=2)
for e in events:
    print(e["row_id"], e["status"], e["http_code"], e["bytes"], e["source_sha256"][:16], e["retry_count"], e["file"])
