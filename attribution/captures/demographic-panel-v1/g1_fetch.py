#!/usr/bin/env python3
"""G1 fetch gate: every HTTP attempt is appended to chunk-log.csv.

Allowed hosts are the source-ladder hosts pinned by the charge. Any other
host is a gate FAIL (FOREIGN-HOST) and the attempt is aborted before network.
"""
import csv
import hashlib
import os
from urllib.parse import urlparse, urlencode

STAGE = os.path.dirname(os.path.abspath(__file__))
BULK = os.path.join(STAGE, "bulk")
CHUNK = os.path.join(STAGE, "chunk-log.csv")
ALLOWED_HOSTS = {"api.census.gov", "www2.census.gov"}
FIELDS = ["seq", "phase", "host", "endpoint", "purpose", "attempt",
          "http_status", "bytes", "sha256", "result", "note"]

os.makedirs(BULK, exist_ok=True)
if not os.path.exists(CHUNK):
    with open(CHUNK, "w", newline="") as fh:
        csv.DictWriter(fh, fieldnames=FIELDS).writeheader()


def _next_seq():
    with open(CHUNK, newline="") as fh:
        return sum(1 for _ in fh)


def _append(row):
    with open(CHUNK, "a", newline="") as fh:
        csv.DictWriter(fh, fieldnames=FIELDS).writerow(row)


def _census_key():
    path = os.path.expanduser("~/.census_api_key")
    if os.path.exists(path):
        with open(path) as fh:
            return fh.read().strip()
    return ""


def fetch(url, purpose, phase, save_as=None, params=None, timeout=60):
    """Fetch url (or url+params), log one row per attempt, retry <=3.

    The Census key is read at call time from ~/.census_api_key, passed only
    as a query parameter, never logged and never written to any repo file.
    """
    if params is None:
        params = {}
    if urlparse(url).hostname == "api.census.gov" and "/data/" in url and "/data.json" not in url and not url.endswith(".json"):
        key = _census_key()
        if key:
            params = dict(params)
            params["key"] = key
    if params:
        sep = "&" if "?" in url else "?"
        url = url + sep + urlencode(params)
    host = urlparse(url).hostname or ""
    path = urlparse(url).path or "/"
    seq = _next_seq()
    if host not in ALLOWED_HOSTS:
        _append(dict(seq=seq, phase=phase, host=host, endpoint=path,
                     purpose=purpose, attempt=0, http_status="", bytes=0,
                     sha256="", result="FOREIGN-HOST-GATE-FAIL",
                     note="host not in pinned source ladder"))
        raise RuntimeError("FOREIGN-HOST-GATE-FAIL: " + host)
    last = ""
    for attempt in range(1, 4):
        status = ""
        body = b""
        try:
            import urllib.request
            req = urllib.request.Request(url, headers={"User-Agent": "G1-capture/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                status = resp.status
                body = resp.read()
            if b"Missing Key" in body[:4000] or b"Invalid Key" in body[:4000]:
                raise RuntimeError("Census API returned a key-error HTML body")
            result = "EMPTY-204" if not body else "CAPTURED"
            note = "HTTP 204 no content" if not body else ""
        except Exception as exc:  # noqa: BLE001 - log the failure verbatim
            last = type(exc).__name__ + ": " + str(exc)[:160]
            status = getattr(exc, "code", "")
            result = "FAILED"
            note = last
        _append(dict(seq=seq, phase=phase, host=host, endpoint=path,
                     purpose=purpose, attempt=attempt, http_status=status,
                     bytes=len(body), sha256=hashlib.sha256(body).hexdigest() if body else "",
                     result=result, note=note))
        if result == "CAPTURED":
            if save_as:
                with open(os.path.join(BULK, save_as), "wb") as fh:
                    fh.write(body)
            return body
    _append(dict(seq=seq, phase=phase, host=host, endpoint=path,
                 purpose=purpose, attempt=3, http_status="", bytes=0,
                 sha256="", result="FAILED-AFTER-3", note=last))
    return None
