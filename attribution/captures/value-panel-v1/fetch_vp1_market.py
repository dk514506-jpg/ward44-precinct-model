#!/usr/bin/env python3
"""VP1 market refresh (corrected columns: csik-bsws has no row_id).
Appends to chunk-log; same host allow-list, 3 bounded retries, 5 MB gate."""
import csv
import hashlib
import os
import subprocess
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
BULK = os.path.join(ROOT, "bulk")
LOG = os.path.join(ROOT, "chunk-log.csv")
BASE = os.path.dirname(ROOT)
WORKSPACE = os.path.dirname(os.path.dirname(BASE))
AXIS = os.path.join(WORKSPACE, "attribution", "analysis", "n2-corridor", "n2-corridor-axis.csv")
E14 = os.path.join(BASE, "e14-commval-ward-universe.csv")
DC = "https://datacatalog.cookcountyil.gov"
ALLOWED = ("datacatalog.cookcountyil.gov", "crs.cookcountyclerkil.gov")
Q = "$"
MAX_BYTES = 5 * 1024 * 1024
MKT_COLS = "keypin,pins,year,township,address,finalmarketvalue"
FIELDS = ["fetch_id", "host", "kind", "url", "attempt", "http_status", "bytes",
          "sha256", "status", "reason_code", "recorded_at"]


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_axis():
    s = set()
    with open(AXIS, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(l for l in f if not l.startswith("#")):
            s.add(r["pin10"])
    return sorted(s)


def load_py():
    s = set()
    with open(E14, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            s.add((r["keypin"].replace("-", "")[:10], r["year"]))
    return s


def chunks(seq, n=11):
    size = (len(seq) + n - 1) // n
    return [seq[i:i + size] for i in range(0, len(seq), size)]


def fetch(fid, kind, url, name, w, fh):
    host = url.split("/")[2]
    if host not in ALLOWED:
        raise SystemExit("FOREIGN HOST BLOCKED")
    path = os.path.join(BULK, name)
    for attempt in range(1, 4):
        p = subprocess.run(["curl", "-4", "-sS", "-L", "-m", "90", "-o", path,
                            "-w", "%{http_code}", url], capture_output=True, text=True)
        code = p.stdout.strip() or "000"
        if p.returncode != 0 or code not in ("200", "206"):
            w.writerow(dict(fetch_id=fid, host=host, kind=kind, url=url, attempt=attempt,
                            http_status=code, bytes=0, sha256="", status="FAILED",
                            reason_code="HTTP_OR_CURL_ERROR", recorded_at=now()))
            fh.flush(); continue
        data = open(path, "rb").read()
        if len(data) > MAX_BYTES:
            w.writerow(dict(fetch_id=fid, host=host, kind=kind, url=url, attempt=attempt,
                            http_status=code, bytes=len(data), sha256="", status="FAILED",
                            reason_code="SIZE_GATE_5MB", recorded_at=now()))
            fh.flush(); break
        w.writerow(dict(fetch_id=fid, host=host, kind=kind, url=url, attempt=attempt,
                        http_status=code, bytes=len(data),
                        sha256=hashlib.sha256(data).hexdigest(), status="CAPTURED",
                        reason_code="", recorded_at=now()))
        fh.flush(); return data
    w.writerow(dict(fetch_id=fid, host=host, kind=kind, url=url, attempt=3,
                    http_status="", bytes=0, sha256="", status="FAILED-AFTER-3",
                    reason_code="BOUNDED-RETRY-EXHAUSTED", recorded_at=now()))
    fh.flush(); return None


def clause(pins):
    return ",".join("'" + p + "'" for p in pins)


def run():
    axis = load_axis(); e14py = load_py()
    have = {p for (p, y) in e14py if y in ("2021", "2024")}
    need_gap = [p for p in axis if p not in have]
    with open(LOG, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        for i, pins in enumerate(chunks(axis)):
            url = (DC + "/resource/csik-bsws.csv?" + Q +
                   "where=substring(replace(keypin,'-',''),1,10)%20IN%20(" + clause(pins) +
                   ")%20AND%20year%20IN%20('2022','2023','2025')&" + Q + "select=" +
                   MKT_COLS + "&" + Q + "order=:id&" + Q + "limit=50000")
            fetch("MKT-NEW-C%02d" % i, "bulk-market-new", url,
                  "market-new-chunk-%02d.csv" % i, w, fh)
        for i, pins in enumerate(chunks(axis)):
            sub = [p for p in pins if p in set(need_gap)]
            if not sub:
                continue
            url = (DC + "/resource/csik-bsws.csv?" + Q +
                   "where=substring(replace(keypin,'-',''),1,10)%20IN%20(" + clause(sub) +
                   ")%20AND%20year%20IN%20('2021','2024')&" + Q + "select=" +
                   MKT_COLS + "&" + Q + "order=:id&" + Q + "limit=50000")
            fetch("MKT-GAP-C%02d" % i, "bulk-market-gap", url,
                  "market-gap-chunk-%02d.csv" % i, w, fh)
    print("done")


if __name__ == "__main__":
    run()
