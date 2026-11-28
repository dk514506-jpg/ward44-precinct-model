import hashlib
import os
import sys
import time
import urllib.request
import urllib.error

STAGE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(STAGE, "chunk-log.csv")
ALLOWED_HOSTS = {"data.cityofchicago.org", "datacatalog.cookcountyil.gov"}


def host_of(url):
    from urllib.parse import urlparse
    return urlparse(url).hostname


def log_row(row_id, event, host, resource, purpose, status, http_code,
            nbytes, sha, retries, note):
    need_header = not os.path.exists(LOG) or os.path.getsize(LOG) == 0
    fields = [row_id, event, host, resource, purpose, status, str(http_code),
              str(nbytes), sha, str(retries), note]
    fields = ['"' + f.replace('"', '""') + '"' if any(c in f for c in ',"\n') else f
              for f in fields]
    with open(LOG, "a") as fh:
        if need_header:
            fh.write("row_id,event,host,resource,purpose,status,http_code,bytes,"
                     "source_sha256,retry_count,note\n")
        fh.write(",".join(fields) + "\n")


def fetch(url, out_path, row_id, purpose, note="", expect_status=200,
          max_retries=3):
    """GET url, persist raw bytes to out_path, log one chunk row. Enforces
    source-ladder host allow-list and bounded retries (3, then declared)."""
    host = host_of(url)
    if host not in ALLOWED_HOSTS:
        raise SystemExit("GATE FAIL: host %s not in source ladder %s" %
                         (host, sorted(ALLOWED_HOSTS)))
    last = None
    for attempt in range(1, max_retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ward44-b1/1.0",
                                                        "Accept": "*/*"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
                code = resp.getcode()
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            with open(out_path, "wb") as fh:
                fh.write(data)
            sha = hashlib.sha256(data).hexdigest()
            log_row(row_id, "FETCH", host, url, purpose, "CAPTURED", code,
                    len(data), sha, attempt - 1, note)
            return {"sha": sha, "bytes": len(data), "code": code,
                    "retries": attempt - 1, "path": out_path}
        except Exception as exc:  # bounded retry then declare
            last = exc
            time.sleep(1.5 * attempt)
    log_row(row_id, "FETCH", host, url, purpose, "FAILED", 0, 0, "",
            max_retries, "FAILED after %d retries: %s" % (max_retries, last))
    raise SystemExit("FETCH FAILED after %d retries: %s" % (max_retries, last))


if __name__ == "__main__":
    url, out_path, row_id, purpose = sys.argv[1:5]
    note = sys.argv[5] if len(sys.argv) > 5 else ""
    r = fetch(url, out_path, row_id, purpose, note)
    print(r)
