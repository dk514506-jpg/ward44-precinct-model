#!/usr/bin/env python3
"""VP1 logged fetch harness. Only hosts: datacatalog.cookcountyil.gov,
crs.cookcountyclerkil.gov. One chunk-log row per HTTP attempt, 3 tries max."""
import csv
import hashlib
import os
import subprocess
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
BULK = os.path.join(ROOT, "bulk")
LOG = os.path.join(ROOT, "chunk-log.csv")

DC = "https://datacatalog.cookcountyil.gov"
CRS = "https://crs.cookcountyclerkil.gov"
ALLOWED = ("datacatalog.cookcountyil.gov", "crs.cookcountyclerkil.gov")

Q = "$"

FETCHES = [
    ("DC-X54S-COUNT", "count", DC + "/resource/x54s-btds.csv?" + Q + "select=count(*)"),
    ("DC-X54S-YEARS", "years", DC + "/resource/x54s-btds.csv?" + Q + "select=year," + Q + "group=year&" + Q + "order=year"),
    ("DC-X54S-SAMPLE", "sample", DC + "/resource/x54s-btds.csv?" + Q + "where=substring(pin,1,10)%3D%271420104001%27&" + Q + "limit=5&" + Q + "order=:id"),
    ("DC-CSIK-COUNT", "count", DC + "/resource/csik-bsws.csv?" + Q + "select=count(*)"),
    ("DC-CSIK-YEARS", "years", DC + "/resource/csik-bsws.csv?" + Q + "select=year," + Q + "group=year&" + Q + "order=year"),
    ("DC-CSIK-SAMPLE", "sample", DC + "/resource/csik-bsws.csv?" + Q + "limit=5&" + Q + "order=:id"),
    ("DC-3723-COUNT", "count", DC + "/resource/3723-97qp.csv?" + Q + "select=count(*)"),
    ("DC-3723-SAMPLE", "sample", DC + "/resource/3723-97qp.csv?" + Q + "where=pin10%3D%271420104001%27&" + Q + "limit=5&" + Q + "order=:id"),
    ("DC-CERT-CATALOG", "discovery", DC + "/api/datasets.json?q=certified%20value&limit=20"),
    ("DC-CERT-CATALOG2", "discovery", DC + "/api/catalog/v1?q=certified%20assessed%20value&limit=20"),
    ("DC-77TZ-META", "metadata", DC + "/api/views/77tz-riq7"),
    ("CRS-RESULT-SAMPLE", "crs", CRS + "/Search/ResultByPin?id1=14201130030000"),
]

FIELDS = [
    "fetch_id", "host", "kind", "url", "attempt", "http_status", "bytes",
    "sha256", "status", "reason_code", "recorded_at",
]


def host_of(url):
    return url.split("/")[2]


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def run():
    os.makedirs(BULK, exist_ok=True)
    wrote_header = not os.path.exists(LOG) or os.path.getsize(LOG) == 0
    fh = open(LOG, "a", newline="")
    w = csv.DictWriter(fh, fieldnames=FIELDS)
    if wrote_header:
        w.writeheader()
    for fetch_id, kind, url in FETCHES:
        host = host_of(url)
        if host not in ALLOWED:
            fh.close()
            raise SystemExit("FOREIGN HOST BLOCKED: " + host)
        body_path = os.path.join(BULK, fetch_id.lower().replace("-", "_") + ".bin")
        ok = False
        for attempt in range(1, 4):
            proc = subprocess.run(
                ["curl", "-4", "-sS", "-L", "-m", "45", "-o", body_path,
                 "-w", "%{http_code}", url],
                capture_output=True, text=True,
            )
            code = proc.stdout.strip() or "000"
            if proc.returncode != 0 or code not in ("200", "206"):
                code = proc.stdout.strip() or "000"
                w.writerow(dict(fetch_id=fetch_id, host=host, kind=kind, url=url,
                                attempt=attempt, http_status=code, bytes=0,
                                sha256="", status="FAILED",
                                reason_code="HTTP_OR_CURL_ERROR", recorded_at=now()))
                fh.flush()
                continue
            with open(body_path, "rb") as b:
                data = b.read()
            sha = hashlib.sha256(data).hexdigest()
            w.writerow(dict(fetch_id=fetch_id, host=host, kind=kind, url=url,
                            attempt=attempt, http_status=code, bytes=len(data),
                            sha256=sha, status="CAPTURED", reason_code="",
                            recorded_at=now()))
            fh.flush()
            ok = True
            break
        if not ok:
            w.writerow(dict(fetch_id=fetch_id, host=host, kind=kind, url=url,
                            attempt=3, http_status="", bytes=0, sha256="",
                            status="FAILED-AFTER-3", reason_code="BOUNDED-RETRY-EXHAUSTED",
                            recorded_at=now()))
            fh.flush()
    fh.close()
    print("wrote", LOG)


if __name__ == "__main__":
    run()
