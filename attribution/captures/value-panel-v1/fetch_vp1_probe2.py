#!/usr/bin/env python3
"""VP1 probe phase 2: resolve certified-value dataset + year windows.
Appends to the same chunk-log. Same host allow-list, 3 bounded retries."""
import csv
import hashlib
import os
import subprocess
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
BULK = os.path.join(ROOT, "bulk")
LOG = os.path.join(ROOT, "chunk-log.csv")
DC = "https://datacatalog.cookcountyil.gov"
CRS = "https://crs.cookcountyclerkil.gov"
ALLOWED = ("datacatalog.cookcountyil.gov", "crs.cookcountyclerkil.gov")
Q = "$"

FETCHES = [
    ("DC-UZYT-META", "metadata", DC + "/api/views/uzyt-m557"),
    ("DC-UZYT-SAMPLE", "sample", DC + "/resource/uzyt-m557.csv?" + Q + "limit=5&" + Q + "order=:id"),
    ("DC-UZYT-YEARS", "years", DC + "/resource/uzyt-m557.csv?" + Q + "select=year&" + Q + "group=year&" + Q + "order=year"),
    ("DC-X54S-YEARS2", "years", DC + "/resource/x54s-btds.csv?" + Q + "select=year&" + Q + "group=year&" + Q + "order=year"),
    ("DC-CSIK-YEARS2", "years", DC + "/resource/csik-bsws.csv?" + Q + "select=year&" + Q + "group=year&" + Q + "order=year"),
    ("DC-TNES-META", "metadata", DC + "/api/views/tnes-dgyi"),
    ("DC-Y282-META", "metadata", DC + "/api/views/y282-6ig3"),
    ("DC-X54S-SAMPLE2", "sample", DC + "/resource/x54s-btds.csv?" + Q + "limit=5&" + Q + "order=:id"),
]

FIELDS = ["fetch_id", "host", "kind", "url", "attempt", "http_status", "bytes",
          "sha256", "status", "reason_code", "recorded_at"]


def host_of(u):
    return u.split("/")[2]


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def run():
    os.makedirs(BULK, exist_ok=True)
    with open(LOG, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        for fetch_id, kind, url in FETCHES:
            host = host_of(url)
            if host not in ALLOWED:
                raise SystemExit("FOREIGN HOST BLOCKED: " + host)
            body_path = os.path.join(BULK, fetch_id.lower().replace("-", "_") + ".bin")
            ok = False
            for attempt in range(1, 4):
                p = subprocess.run(
                    ["curl", "-4", "-sS", "-L", "-m", "60", "-o", body_path,
                     "-w", "%{http_code}", url], capture_output=True, text=True)
                code = p.stdout.strip() or "000"
                if p.returncode != 0 or code not in ("200", "206"):
                    w.writerow(dict(fetch_id=fetch_id, host=host, kind=kind, url=url,
                                    attempt=attempt, http_status=code, bytes=0, sha256="",
                                    status="FAILED", reason_code="HTTP_OR_CURL_ERROR",
                                    recorded_at=now()))
                    fh.flush()
                    continue
                with open(body_path, "rb") as b:
                    data = b.read()
                w.writerow(dict(fetch_id=fetch_id, host=host, kind=kind, url=url,
                                attempt=attempt, http_status=code, bytes=len(data),
                                sha256=hashlib.sha256(data).hexdigest(), status="CAPTURED",
                                reason_code="", recorded_at=now()))
                fh.flush()
                ok = True
                break
            if not ok:
                w.writerow(dict(fetch_id=fetch_id, host=host, kind=kind, url=url,
                                attempt=3, http_status="", bytes=0, sha256="",
                                status="FAILED-AFTER-3", reason_code="BOUNDED-RETRY-EXHAUSTED",
                                recorded_at=now()))
                fh.flush()
    print("probe2 appended")


if __name__ == "__main__":
    run()
