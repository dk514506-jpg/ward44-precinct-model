import csv
import hashlib
import os
import time
import urllib.error
import urllib.request

HOST = "data.cityofchicago.org"
STAGE = os.path.dirname(os.path.abspath(__file__))
CHUNKLOG = os.path.join(STAGE, "chunk-log.csv")
HEADER = ["row_id", "event", "host", "resource", "purpose", "status", "http_code", "bytes", "source_sha256", "retry_count", "note"]


def _ensure_log():
    if not os.path.exists(CHUNKLOG):
        with open(CHUNKLOG, "w", newline="") as fh:
            csv.writer(fh).writerow(HEADER)


def log_row(row):
    _ensure_log()
    with open(CHUNKLOG, "a", newline="") as fh:
        csv.writer(fh).writerow([row.get(k, "") for k in HEADER])


def fetch(row_id, url, dest_rel, purpose, resource, retries=3):
    _ensure_log()
    dest = os.path.join(STAGE, dest_rel)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    last = None
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ward44-D1-capture/1.0"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                body = resp.read()
                code = resp.getcode()
            with open(dest, "wb") as fh:
                fh.write(body)
            sha = hashlib.sha256(body).hexdigest()
            log_row({"row_id": row_id, "event": "FETCH", "host": HOST, "resource": resource,
                     "purpose": purpose, "status": "CAPTURED", "http_code": code,
                     "bytes": len(body), "source_sha256": sha, "retry_count": attempt - 1,
                     "note": dest_rel})
            print("CAPTURED", row_id, code, len(body), sha, dest_rel)
            return dest
        except urllib.error.HTTPError as exc:
            last = "HTTP %s" % exc.code
            code = exc.code
        except Exception as exc:
            last = "%s: %s" % (type(exc).__name__, exc)
            code = ""
        if attempt < retries:
            time.sleep(1.5 * attempt)
    log_row({"row_id": row_id, "event": "FETCH", "host": HOST, "resource": resource,
             "purpose": purpose, "status": "FAILED-AFTER-3", "http_code": code,
             "bytes": 0, "source_sha256": "", "retry_count": retries,
             "note": last or "unknown"})
    print("FAILED-AFTER-3", row_id, last)
    return None
