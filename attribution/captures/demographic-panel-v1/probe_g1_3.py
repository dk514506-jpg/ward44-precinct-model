#!/usr/bin/env python3
"""G1 source probe round 3: 2000 query-form diagnosis + 1990 confirmation."""
from g1_fetch import fetch

VARIANTS = [
    ("00sf1-tractstar-county", "2000/dec/sf1",
     {"get": "P001001", "for": "tract:*", "in": "state:17 county:031"}),
    ("00sf1-tract-code-plus", "2000/dec/sf1",
     {"get": "P001001", "for": "tract:060400", "in": "state:17+county:031"}),
    ("00sf1-state-only", "2000/dec/sf1",
     {"get": "P001001", "for": "state:17"}),
    ("00sf3-tractstar-county", "2000/dec/sf3",
     {"get": "P001001", "for": "tract:*", "in": "state:17 county:031"}),
    ("90sf3-tractstar-state", "1990/dec/sf3",
     {"get": "P001001", "for": "tract:*", "in": "state:17"}),
]
for tag, ds, params in VARIANTS:
    body = fetch("https://api.census.gov/data/%s" % ds, "diag-%s" % tag,
                 "PROBE", save_as="diag-%s.txt" % tag, params=params)
    print(tag, "BYTES", len(body) if body else 0,
          "HEAD", body[:120].decode("utf-8", "replace") if body else "")
