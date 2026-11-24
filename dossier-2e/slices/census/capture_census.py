#!/usr/bin/env python3
"""Census Data API capture for Ward 44 context leg.

Rules enforced here:
- CENSUS_API_KEY is read from os.environ only. It is never passed on a command
  line, never printed, and never written into any file. Any accidental
  occurrence of the key in a response/artifact is redacted before persistence.
- Manifest is written BEFORE the first HTTP request and updated after each
  capture with sha256 + row_count.
- Every response body is persisted under artifacts/ with the key redacted.
- Filtering to the 23 derived tract GEOIDs happens at load, never by editing
  the GEOID list.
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

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "artifacts")
GEOIDS_PATH = os.path.join(HERE, "geoids_tracts.csv")
MANIFEST = os.path.join(HERE, "source_manifest_census.csv")
OUT_CSV = os.path.join(HERE, "w44_context_census.csv")
BLOCKED_EVIDENCE = os.path.join(HERE, "blocked-key-evidence.txt")

KEY = os.environ.get("CENSUS_API_KEY", "")
if not KEY:
    print("KEY_ENV=UNSET")

os.makedirs(ART, exist_ok=True)

MANIFEST_COLS = [
    "request_id", "scope", "base_url", "vintage", "variables",
    "geoids_path", "captured_at", "file", "sha256", "row_count",
]


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def redact(text):
    """Remove the key string from text before it can reach disk or stdout."""
    if KEY and KEY in text:
        return text.replace(KEY, "[REDACTED-KEY]"), 1
    return text, 0


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


# ---------------------------------------------------------------- request plan
REQUESTS = [
    {
        "request_id": "CEN-2010SF1",
        "base_url": "https://api.census.gov/data/2010/dec/sf1",
        "vintage": "2010",
        "dataset": "dec/sf1",
        "variables": ["P001001", "H004001", "H004002", "H004003", "H004004"],
        "query": "get=P001001,H004001,H004002,H004003,H004004"
                 "&for=tract:*&in=state:17+county:031",
    },
    {
        "request_id": "CEN-2020PL",
        "base_url": "https://api.census.gov/data/2020/dec/pl",
        "vintage": "2020",
        "dataset": "dec/pl",
        "variables": ["P1_001N"],
        "query": "get=P1_001N&for=tract:*&in=state:17+county:031",
    },
    {
        "request_id": "CEN-2020DHC-H4",
        "base_url": "https://api.census.gov/data/2020/dec/dhc",
        "vintage": "2020",
        "dataset": "dec/dhc",
        "variables": ["H4_001N", "H4_002N", "H4_003N", "H4_004N"],
        "query": "get=H4_001N,H4_002N,H4_003N,H4_004N"
                 "&for=tract:*&in=state:17+county:031",
    },
    {
        "request_id": "CEN-ACS2014-5YR",
        "base_url": "https://api.census.gov/data/2014/acs/acs5",
        "vintage": "2010-2014",
        "dataset": "acs/acs5",
        "variables": ["B25064_001E", "B19013_001E", "B25003_001E", "B25003_003E"],
        "query": "get=B25064_001E,B19013_001E,B25003_001E,B25003_003E"
                 "&for=tract:*&in=state:17+county:031",
    },
    {
        "request_id": "CEN-ACS2024-5YR",
        "base_url": "https://api.census.gov/data/2024/acs/acs5",
        "vintage": "2020-2024",
        "dataset": "acs/acs5",
        "variables": ["B25064_001E", "B19013_001E", "B25003_001E", "B25003_003E"],
        "query": "get=B25064_001E,B19013_001E,B25003_001E,B25003_003E"
                 "&for=tract:*&in=state:17+county:031",
    },
]


def write_manifest(rows):
    with open(MANIFEST, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=MANIFEST_COLS)
        w.writeheader()
        for r in rows:
            w.writerow(r)


# Skeleton manifest is on disk before any network I/O happens.
manifest_rows = []
for r in REQUESTS:
    manifest_rows.append({
        "request_id": r["request_id"],
        "scope": "CENSUS",
        "base_url": r["base_url"],
        "vintage": r["vintage"],
        "variables": ";".join(r["variables"]),
        "geoids_path": GEOIDS_PATH,
        "captured_at": "PLANNED-" + now(),
        "file": "",
        "sha256": "",
        "row_count": "",
    })
write_manifest(manifest_rows)
print(f"manifest_written={MANIFEST} rows={len(manifest_rows)} (pre-call)")


def fetch(request_id, url, timeout=60):
    """Fetch a URL, persist the redacted body, return (status, text, blocked)."""
    blocked = False
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            status = resp.status
            raw = resp.read()
    except urllib.error.HTTPError as e:
        status = e.code
        raw = e.read()
    except Exception as e:  # network-level failure
        msg = f"{type(e).__name__}"
        print(f"{request_id} FETCH-ERROR {msg}")
        body = json.dumps({"error": msg}).encode()
        path = os.path.join(ART, f"{request_id}.error.json")
        with open(path, "wb") as fh:
            fh.write(body)
        return 0, json.dumps({"error": msg}), True, path

    text = raw.decode("utf-8", errors="replace")
    text, nred = redact(text)
    if nred:
        print(f"{request_id} REDACTED_KEY_OCCURRENCES={nred}")

    stripped = text.lstrip()
    head = stripped[:400]
    low = head.lower()
    if stripped.startswith("<") or "missing key" in low or "valid key" in low \
            or "key required" in low:
        blocked = True
        print(f"{request_id} BLOCKED-SIGNATURE status={status} head={head[:120]!r}")
        path = BLOCKED_EVIDENCE
        with open(path, "a") as fh:
            fh.write(f"== {request_id} {now()} status={status}\n")
            fh.write(head + "\n\n")
        return status, text, blocked, path

    path = os.path.join(ART, f"{request_id}.json")
    with open(path, "w") as fh:
        fh.write(text)
    return status, text, blocked, path


def parse_rows(text):
    try:
        data = json.loads(text)
    except Exception:
        return None
    if not isinstance(data, list) or not data:
        return None
    header = data[0]
    out = []
    for rec in data[1:]:
        out.append(dict(zip(header, rec)))
    return out


def geoid_of(d):
    st = d.get("state", "")
    co = d.get("county", "")
    tr = d.get("tract", "")
    if st and co and tr:
        return st + co + tr
    return ""


# --------------------------------------------------------------- load geoids
target = []
with open(GEOIDS_PATH, newline="") as fh:
    for row in csv.DictReader(fh):
        target.append(row["tract_geoid"].strip())
target_set = set(target)
assert len(target_set) == 23, f"expected 23 geoids, have {len(target_set)}"
print(f"target_geoids={len(target_set)}")

ANNOTATIONS = {-666666666, -999999999, -222222222, -333333333}


captured = {}
for i, r in enumerate(REQUESTS):
    url = f"{r['base_url']}?{r['query']}&key={KEY}"
    status, text, blocked, path = fetch(r["request_id"], url)
    if blocked:
        print("BLOCKED_KEY_UNAVAILABLE — stopping, no data rows written.")
        write_manifest(manifest_rows)
        sys.exit(2)

    rows = parse_rows(text)
    nrows = len(rows) if rows else 0
    print(f"{r['request_id']} status={status} json_rows={nrows} file={os.path.basename(path)}")
    captured[r["request_id"]] = {"spec": r, "rows": rows or [], "file": path,
                                 "status": status}

    with open(path, "rb") as fh:
        digest = sha256_bytes(fh.read())
    manifest_rows[i]["captured_at"] = now()
    manifest_rows[i]["file"] = os.path.relpath(path, HERE)
    manifest_rows[i]["sha256"] = digest
    manifest_rows[i]["row_count"] = nrows
    write_manifest(manifest_rows)
    time.sleep(0.5)

# ------------------------------------------------------------------- assemble
out_rows = []


def add(geoid, vintage, variable, value, dataset, reason=""):
    out_rows.append({
        "geoid": geoid,
        "vintage": vintage,
        "variable": variable,
        "value": value,
        "source_dataset": dataset,
        "reason": reason,
    })


for rid, cap in captured.items():
    spec = cap["spec"]
    rows = cap["rows"]
    by_geo = {}
    for d in rows:
        g = geoid_of(d)
        if g:
            by_geo[g] = d
    header_present = set(rows[0].keys()) if rows else set()

    for var in spec["variables"]:
        for g in target:
            if not rows:
                add(g, spec["vintage"], var, "", spec["dataset"],
                    f"request returned no parseable rows (status={cap['status']})")
                continue
            if var not in header_present:
                add(g, spec["vintage"], var, "", spec["dataset"],
                    f"variable {var} absent from {spec['dataset']} response header")
                continue
            d = by_geo.get(g)
            if d is None:
                add(g, spec["vintage"], var, "", spec["dataset"],
                    f"geoid {g} not returned by {spec['dataset']}")
                continue
            raw = d.get(var, "")
            if raw is None or raw == "":
                add(g, spec["vintage"], var, "", spec["dataset"],
                    "empty value in response")
                continue
            try:
                num = float(raw)
            except ValueError:
                add(g, spec["vintage"], var, "", spec["dataset"],
                    f"non-numeric value {raw!r}")
                continue
            if int(num) in ANNOTATIONS:
                add(g, spec["vintage"], var, "", spec["dataset"],
                    f"census annotation {int(num)} (no data / not applicable)")
                continue
            add(g, spec["vintage"], var, raw, spec["dataset"])

# derived renter share per ACS vintage
for rid, cap in captured.items():
    spec = cap["spec"]
    if spec["dataset"] != "acs/acs5":
        continue
    by_geo = {}
    for d in cap["rows"]:
        g = geoid_of(d)
        if g:
            by_geo[g] = d
    for g in target:
        d = by_geo.get(g)
        reason = ""
        val = ""
        if d is None:
            reason = f"geoid {g} not returned by {spec['dataset']}"
        else:
            tot = d.get("B25003_001E", "")
            ren = d.get("B25003_003E", "")
            try:
                totf = float(tot)
                renf = float(ren)
                if int(totf) in ANNOTATIONS or int(renf) in ANNOTATIONS:
                    reason = "annotation on B25003_001E/B25003_003E (no data)"
                elif totf == 0:
                    reason = "zero denominator B25003_001E"
                else:
                    val = f"{renf / totf:.6f}"
            except ValueError:
                reason = "non-numeric B25003_001E/B25003_003E"
        add(g, spec["vintage"], "renter_share", val, "derived", reason)

out_rows.sort(key=lambda x: (x["geoid"], x["vintage"], x["variable"]))

with open(OUT_CSV, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["geoid", "vintage", "variable",
                                       "value", "source_dataset", "reason"])
    w.writeheader()
    for row in out_rows:
        w.writerow(row)

distinct = sorted({r["geoid"] for r in out_rows})
print(f"out_rows={len(out_rows)} distinct_geoids={len(distinct)}")
print(f"wrote={OUT_CSV}")

# final leak check inside the same process
leak = 0
if KEY:
    for root, _dirs, files in os.walk(HERE):
        for fn in files:
            p = os.path.join(root, fn)
            try:
                with open(p, "rb") as fh:
                    if KEY.encode() in fh.read():
                        leak += 1
                        print(f"LEAK_FOUND={p}")
            except OSError:
                pass
print(f"key_leak_files={leak}")
