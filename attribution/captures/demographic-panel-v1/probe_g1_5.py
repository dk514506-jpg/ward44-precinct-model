#!/usr/bin/env python3
"""G1 source probe round 5: 2000 scoped-predicate search."""
from g1_fetch import fetch

VARIANTS = [
    ("00sf1-wild", "2000/dec/sf1",
     {"get": "P001001", "for": "tract:0604*", "in": "state:17 county:031"}),
    ("00sf1-ucgid", "2000/dec/sf1",
     {"get": "P001001", "ucgid": "0500000US17031060400"}),
    ("00sf1-county-nz", "2000/dec/sf1",
     {"get": "P001001", "for": "tract:060400", "in": "state:17 county:31"}),
    ("00sf1-in-wild", "2000/dec/sf1",
     {"get": "P001001", "for": "tract:*", "in": "state:17 county:031 tract:0604*"}),
    ("00sf1-t-only", "2000/dec/sf1",
     {"get": "P001001", "for": "tract:060400"}),
]
for tag, ds, params in VARIANTS:
    body = fetch("https://api.census.gov/data/%s" % ds, "diag-%s" % tag,
                 "PROBE", save_as="diag-%s.txt" % tag, params=params)
    print(tag, "BYTES", len(body) if body else 0,
          "HEAD", body[:160].decode("utf-8", "replace") if body else "")
