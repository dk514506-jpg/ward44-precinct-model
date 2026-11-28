#!/usr/bin/env python3
"""VP1 bulk capture. Chunked axis-pin queries to the two allowed hosts only.
One chunk-log row per HTTP attempt; 3 bounded retries; 5 MB size gate."""
import csv
import hashlib
import os
import subprocess
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
BULK = os.path.join(ROOT, "bulk")
LOG = os.path.join(ROOT, "chunk-log.csv")
BASE = os.path.dirname(ROOT)  # attribution/captures
WORKSPACE = os.path.dirname(os.path.dirname(BASE))  # repo root
AXIS = os.path.join(WORKSPACE, "attribution", "analysis", "n2-corridor", "n2-corridor-axis.csv")
E14 = os.path.join(BASE, "e14-commval-ward-universe.csv")

DC = "https://datacatalog.cookcountyil.gov"
ALLOWED = ("datacatalog.cookcountyil.gov", "crs.cookcountyclerkil.gov")
Q = "$"
MAX_BYTES = 5 * 1024 * 1024
FIELDS = ["fetch_id", "host", "kind", "url", "attempt", "http_status", "bytes",
          "sha256", "status", "reason_code", "recorded_at"]

CERT_COLS = "pin,year,township_code,township_name,class,certified_bldg,certified_land,certified_tot,certified_hie,row_id"
MKT_COLS = "keypin,pins,year,township,address,finalmarketvalue,row_id"


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_axis():
    pins = set()
    with open(AXIS, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(l for l in f if not l.startswith("#")):
            pins.add(row["pin10"])
    return sorted(pins)


def load_e14_py():
    pairs = set()
    with open(E14, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            pairs.add((row["keypin"].replace("-", "")[:10], row["year"]))
    return pairs


def chunks(seq, n=11):
    size = (len(seq) + n - 1) // n
    return [seq[i:i + size] for i in range(0, len(seq), size)]


def fetch(fetch_id, kind, url, out_name, w, fh):
    host = url.split("/")[2]
    if host not in ALLOWED:
        raise SystemExit("FOREIGN HOST BLOCKED: " + host)
    path = os.path.join(BULK, out_name)
    for attempt in range(1, 4):
        p = subprocess.run(
            ["curl", "-4", "-sS", "-L", "-m", "90", "-o", path,
             "-w", "%{http_code}", url], capture_output=True, text=True)
        code = p.stdout.strip() or "000"
        if p.returncode != 0 or code not in ("200", "206"):
            w.writerow(dict(fetch_id=fetch_id, host=host, kind=kind, url=url,
                            attempt=attempt, http_status=code, bytes=0, sha256="",
                            status="FAILED", reason_code="HTTP_OR_CURL_ERROR",
                            recorded_at=now()))
            fh.flush()
            continue
        with open(path, "rb") as b:
            data = b.read()
        if len(data) > MAX_BYTES:
            w.writerow(dict(fetch_id=fetch_id, host=host, kind=kind, url=url,
                            attempt=attempt, http_status=code, bytes=len(data),
                            sha256="", status="FAILED", reason_code="SIZE_GATE_5MB",
                            recorded_at=now()))
            fh.flush()
            break
        w.writerow(dict(fetch_id=fetch_id, host=host, kind=kind, url=url,
                        attempt=attempt, http_status=code, bytes=len(data),
                        sha256=hashlib.sha256(data).hexdigest(), status="CAPTURED",
                        reason_code="", recorded_at=now()))
        fh.flush()
        return data
    w.writerow(dict(fetch_id=fetch_id, host=host, kind=kind, url=url,
                    attempt=3, http_status="", bytes=0, sha256="",
                    status="FAILED-AFTER-3", reason_code="BOUNDED-RETRY-EXHAUSTED",
                    recorded_at=now()))
    fh.flush()
    return None


def in_clause(pins):
    return ",".join("'" + p + "'" for p in pins)


def page_count(data):
    text = data.decode("utf-8", "replace")
    return max(0, text.count("\n") - 1) if text.strip() else 0


def run():
    os.makedirs(BULK, exist_ok=True)
    axis = load_axis()
    e14py = load_e14_py()
    have_21_24 = {p for (p, y) in e14py if y in ("2021", "2024")}
    need_gap = [p for p in axis if p not in have_21_24]
    cs = chunks(axis)
    with open(LOG, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        for i, pins in enumerate(cs):
            # CERTIFIED: full axis, 1999-2026
            offset = 0
            while True:
                url = (DC + "/resource/uzyt-m557.csv?" + Q +
                       "where=substring(pin,1,10)%20IN%20(" + in_clause(pins) + ")&" +
                       Q + "select=" + CERT_COLS + "&" + Q + "order=:id&" +
                       Q + "limit=50000&" + Q + "offset=" + str(offset))
                name = "certified-chunk-%02d-off%d.csv" % (i, offset)
                data = fetch("CERT-C%02d-O%d" % (i, offset), "bulk-certified", url,
                             name, w, fh)
                if data is None:
                    break
                n = page_count(data)
                if n < 50000:
                    break
                offset += 50000
        for i, pins in enumerate(cs):
            # MARKET: new years 2022/2023/2025 for every axis pin
            url = (DC + "/resource/csik-bsws.csv?" + Q +
                   "where=substring(replace(keypin,'-',''),1,10)%20IN%20(" +
                   in_clause(pins) + ")%20AND%20year%20IN%20('2022','2023','2025')&" +
                   Q + "select=" + MKT_COLS + "&" + Q + "order=:id&" + Q + "limit=50000")
            fetch("MKT-NEW-C%02d" % i, "bulk-market-new", url,
                  "market-new-chunk-%02d.csv" % i, w, fh)
        for i, pins in enumerate(cs):
            # MARKET: on-disk-gap years 2021/2024 for pins lacking them at disk
            sub = [p for p in pins if p in set(need_gap)]
            if not sub:
                continue
            url = (DC + "/resource/csik-bsws.csv?" + Q +
                   "where=substring(replace(keypin,'-',''),1,10)%20IN%20(" +
                   in_clause(sub) + ")%20AND%20year%20IN%20('2021','2024')&" +
                   Q + "select=" + MKT_COLS + "&" + Q + "order=:id&" + Q + "limit=50000")
            fetch("MKT-GAP-C%02d" % i, "bulk-market-gap", url,
                  "market-gap-chunk-%02d.csv" % i, w, fh)
    print("axis", len(axis), "chunks", len(cs), "market-gap pins", len(need_gap))


if __name__ == "__main__":
    run()
