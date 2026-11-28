#!/usr/bin/env python3
"""G1 source probe round 2: keyed data samples + variable dictionaries."""
import json
from g1_fetch import fetch

VARIABLES = [
    ("2000/dec/sf1", "vars-00-sf1"),
    ("2000/dec/sf3", "vars-00-sf3"),
    ("2010/dec/sf1", "vars-10-sf1"),
    ("2020/dec/pl", "vars-20-pl"),
    ("2023/acs/acs5", "vars-acs23"),
]
for ds, tag in VARIABLES:
    body = fetch("https://api.census.gov/data/%s/variables.json" % ds,
                 "variables-%s" % tag, "PROBE", save_as="%s.json" % tag)
    if body:
        v = json.loads(body).get("variables", {})
        print(tag, "vars", len(v))
    else:
        print(tag, "UNREACHABLE")

SAMPLES = [
    ("90-sf3-tract-keyed", "1990/dec/sf3", "NAME", "tract:060400"),
    ("00-sf1-tract-keyed", "2000/dec/sf1", "NAME", "tract:060400"),
    ("00-sf3-tract-keyed", "2000/dec/sf3", "NAME", "tract:060400"),
    ("10-sf1-bg-keyed", "2010/dec/sf1", "NAME", "block group:*"),
    ("20-pl-bg-keyed", "2020/dec/pl", "NAME", "block group:*"),
    ("acs23-bg-keyed", "2023/acs/acs5", "NAME", "block group:*"),
]
for tag, ds, getvars, forclause in SAMPLES:
    params = {"get": getvars, "for": forclause,
              "in": "state:17 county:031 tract:060400"}
    body = fetch("https://api.census.gov/data/%s" % ds,
                 "sample-%s" % tag, "PROBE", save_as="sample-%s.json" % tag,
                 params=params)
    print(tag, "BYTES", len(body) if body else 0,
          "HEAD", (body[:90].decode("utf-8", "replace") if body else ""))
