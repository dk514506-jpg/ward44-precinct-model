#!/usr/bin/env python3
"""G1 source probe round 1: dataset metadata + ward-44 grain reachability."""
import json
from g1_fetch import fetch

CANDIDATES = [
    ("1990/dec/sf1", "90-sf1"),
    ("1990/dec/sf3", "90-sf3"),
    ("2000/dec/sf1", "00-sf1"),
    ("2000/dec/sf3", "00-sf3"),
    ("2010/dec/sf1", "10-sf1"),
    ("2020/dec/pl", "20-pl"),
]

for ds, tag in CANDIDATES:
    body = fetch("https://api.census.gov/data/%s.json" % ds,
                 "metadata-%s" % tag, "PROBE", save_as="meta-%s.json" % tag)
    if body:
        meta = json.loads(body)
        names = sorted(meta.get("variables", {}).keys())
        print(tag, "OK variables", len(names))
    else:
        print(tag, "UNREACHABLE")

for tag in ("2023/acs/acs5", "2024/acs/acs5", "2019/acs/acs5"):
    safe = tag.replace("/", "-")
    body = fetch("https://api.census.gov/data/%s.json" % tag,
                 "metadata-%s" % safe, "PROBE", save_as="meta-%s.json" % safe)
    print(safe, "OK" if body else "UNREACHABLE")

SAMPLES = [
    ("90-sf3-tract", "1990/dec/sf3", ["NAME"], "tract:060400"),
    ("00-sf1-tract", "2000/dec/sf1", ["NAME"], "tract:060400"),
    ("10-sf1-bg", "2010/dec/sf1", ["NAME"], "block group:*"),
    ("20-pl-bg", "2020/dec/pl", ["NAME"], "block group:*"),
    ("acs23-bg", "2023/acs/acs5", ["NAME"], "block group:*"),
]
for tag, ds, getvars, forclause in SAMPLES:
    params = {"get": ",".join(getvars), "for": forclause,
              "in": "state:17 county:031 tract:060400"}
    body = fetch("https://api.census.gov/data/%s" % ds,
                 "sample-%s" % tag, "PROBE", save_as="sample-%s.json" % tag,
                 params=params)
    print(tag, "SAMPLE-BYTES", len(body) if body else 0)
