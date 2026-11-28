#!/usr/bin/env python3
"""G1 source probe round 4: 2000 ward-44 tract clause (no countywide pull)."""
from g1_fetch import fetch

VARIANTS = [
    ("00sf1-t-in-state", "2000/dec/sf1",
     {"get": "P001001", "for": "tract:060400", "in": "state:17"}),
    ("00sf1-t-list", "2000/dec/sf1",
     {"get": "P001001", "for": "tract:060400,060500", "in": "state:17 county:031"}),
    ("00sf1-tstar-in-tract", "2000/dec/sf1",
     {"get": "P001001", "for": "tract:*", "in": "state:17 county:031 tract:060400"}),
    ("00sf1-t-in-tract", "2000/dec/sf1",
     {"get": "P001001", "for": "tract:060400", "in": "state:17 county:031 tract:060400"}),
]
for tag, ds, params in VARIANTS:
    body = fetch("https://api.census.gov/data/%s" % ds, "diag-%s" % tag,
                 "PROBE", save_as="diag-%s.txt" % tag, params=params)
    print(tag, "BYTES", len(body) if body else 0,
          "HEAD", body[:200].decode("utf-8", "replace") if body else "")
