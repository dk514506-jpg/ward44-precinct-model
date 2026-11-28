#!/usr/bin/env python3
"""X1 capture fetch helper: one chunk-log row per HTTP attempt; bounded retries (3).

Usage: python3 fetch_log.py <specs.json>
specs.json = list of {fetch_id, kind, url, save_path, [note]}
Allowed hosts are enforced against --allow-host list at call time.
"""
import csv
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from urllib.parse import urlparse

STAGE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(STAGE, "chunk-log.csv")
HEADER = ["fetch_id", "host", "kind", "url", "attempt", "http_status",
          "bytes", "sha256", "status", "reason_code", "recorded_at"]
MAX_RETRIES = 3


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def ensure_log():
    if not os.path.exists(LOG) or os.path.getsize(LOG) == 0:
        with open(LOG, "w", newline="") as f:
            csv.writer(f).writerow(HEADER)


def append_row(row):
    with open(LOG, "a", newline="") as f:
        csv.writer(f).writerow(row)


def fetch_one(spec, allowed):
    fid = spec["fetch_id"]
    kind = spec["kind"]
    url = spec["url"]
    save_path = spec.get("save_path", "")
    host = urlparse(url).netloc
    if allowed and host not in allowed:
        row = [fid, host, kind, url, 0, "", 0, "", "FAILED",
               "FOREIGN_HOST_GATE", now()]
        append_row(row)
        return {"fetch_id": fid, "status": "FAILED", "reason": "FOREIGN_HOST_GATE",
                "host": host, "bytes": 0, "sha256": ""}
    last = {}
    for attempt in range(1, MAX_RETRIES + 1):
        http_status = ""
        data = b""
        reason = ""
        ok = False
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ward44-x1-capture/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                http_status = r.getcode()
                data = r.read()
            ok = http_status == 200 and (not save_path or len(data) > 0)
            if not ok:
                reason = "HTTP_STATUS_OR_EMPTY"
        except urllib.error.HTTPError as e:
            http_status = e.code
            reason = "HTTP_%s" % e.code
        except Exception as e:  # noqa: BLE001 - record any transport failure
            reason = "HTTP_OR_URL_ERROR"
        sha = hashlib.sha256(data).hexdigest() if data else ""
        row = [fid, host, kind, url, attempt, http_status, len(data), sha,
               "CAPTURED" if ok else "FAILED", "" if ok else reason, now()]
        append_row(row)
        last = {"fetch_id": fid, "host": host, "http_status": http_status,
                "bytes": len(data), "sha256": sha,
                "status": "CAPTURED" if ok else "FAILED", "reason": reason}
        if ok:
            if save_path:
                full = save_path if os.path.isabs(save_path) else os.path.join(STAGE, save_path)
                os.makedirs(os.path.dirname(full), exist_ok=True)
                with open(full, "wb") as f:
                    f.write(data)
                last["file"] = save_path
            return last
        time.sleep(1)
    last["status"] = "FAILED_AFTER_3"
    return last


def main():
    specs_path = sys.argv[1]
    allowed = set(sys.argv[2:]) if len(sys.argv) > 2 else set()
    with open(specs_path) as f:
        specs = json.load(f)
    ensure_log()
    results = []
    for spec in specs:
        results.append(fetch_one(spec, allowed))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
