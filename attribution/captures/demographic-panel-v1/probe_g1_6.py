#!/usr/bin/env python3
"""G1 source probe round 6: full variable-set samples at pinned ward-44 grain."""
from g1_fetch import fetch

SETS = [
    ("00-sf1", "2000/dec/sf1",
     "P001001,P006002,P007002,P007003,P007005,P007008,H003001,H003003,H004002,H004003",
     "tract:0604", "state:17 county:031"),
    ("00-sf3", "2000/dec/sf3",
     "P053001,P037001,P037015,P037016,P037017,P037018,P037032,P037033,P037034,P037035",
     "tract:0604", "state:17 county:031"),
    ("10-sf1", "2010/dec/sf1",
     "P001001,P008003,P008004,P008006,P008009,P009002,H003001,H003003,H004002,H004003,H004004",
     "block group:*", "state:17 county:031 tract:060400"),
    ("20-pl", "2020/dec/pl",
     "P1_001N,P2_002N,P3_003N,P3_004N,P3_006N,P3_009N,H1_001N,H1_003N",
     "block group:*", "state:17 county:031 tract:060400"),
]
ACS = ["B01003_001", "B19013_001", "B02001_002", "B02001_003", "B02001_005",
       "B02001_008", "B03003_003", "B25003_001", "B25003_002", "B25003_003",
       "B25002_001", "B25002_003", "B15003_001", "B15003_022", "B15003_023",
       "B15003_024", "B15003_025"]
acs_vars = ",".join(x + s for x in ACS for s in ("E", "M"))
SETS.append(("acs23", "2023/acs/acs5", acs_vars, "block group:*",
             "state:17 county:031 tract:060400"))

for tag, ds, getvars, forclause, inclause in SETS:
    body = fetch("https://api.census.gov/data/%s" % ds,
                 "sample-full-%s" % tag, "PROBE",
                 save_as="sample-full-%s.json" % tag,
                 params={"get": getvars, "for": forclause, "in": inclause})
    print(tag, "BYTES", len(body) if body else 0,
          "HEAD", body[:140].decode("utf-8", "replace") if body else "")
