#!/usr/bin/env python3
"""G1 bulk fetch: ward-44 scoped only; one chunk-log row per attempt."""
import json
import os
from g1_fetch import fetch, BULK
from g1_spec import TRACT_SET, VARS, ACS_VINTAGES

for tract in TRACT_SET:
    code4 = tract[5:9]
    code6 = tract[5:11]
    jobs = [
        ("00sf1", "2000/dec/sf1", VARS["00sf1"],
         "tract:" + code4, "state:17 county:031", "00sf1-" + tract),
        ("00sf3", "2000/dec/sf3", VARS["00sf3"],
         "tract:" + code4, "state:17 county:031", "00sf3-" + tract),
        ("10sf1", "2010/dec/sf1", VARS["10sf1"],
         "block group:*", "state:17 county:031 tract:" + code6, "10sf1-" + tract),
        ("20pl", "2020/dec/pl", VARS["20pl"],
         "block group:*", "state:17 county:031 tract:" + code6, "20pl-" + tract),
    ]
    for era, ds in ACS_VINTAGES.items():
        jobs.append((era.lower(), ds, VARS["acs"], "block group:*",
                     "state:17 county:031 tract:" + code6, era + "-" + tract))
    for tag, ds, getvars, forclause, inclause, save in jobs:
        dest = os.path.join(BULK, save + ".json")
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            continue
        fetch("https://api.census.gov/data/" + ds, "BULK-" + tag + "-" + tract,
              "BULK", save_as=save + ".json",
              params={"get": getvars, "for": forclause, "in": inclause})

print("bulk pass complete; files:", len([f for f in os.listdir(BULK) if f.endswith(".json")]))
