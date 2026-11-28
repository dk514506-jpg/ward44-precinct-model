#!/usr/bin/env python3
"""Independent G1 verifier: structure, conservation, grain, basis, lineage."""
import csv
import hashlib
import os
import sys

from g1_spec import (ROOT, STAGE, TRACT_SET, BG_SET, METRICS, ERA, DEFLATOR_NAME)

PANEL = os.path.join(STAGE, "g1-demographic-panel.csv")
PROBE = os.path.join(STAGE, "g1-source-probe.md")
CHUNK = os.path.join(STAGE, "chunk-log.csv")
FROZEN = [
    (os.path.join(ROOT, "verified/stage-1/M4-ward44-boundary.geojson"),
     "cccea265973d05b54563200fbeb7984d1c1810e1effccdbc26bab8356029ff56"),
    (os.path.join(ROOT, "attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv"),
     "1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9"),
    (os.path.join(ROOT, "attribution/CHARGE-ATTR-G1-DEMOGRAPHIC-PANEL-v1.md"),
     "d6219dbf1a052b3abf6f79fccfef017581ce6db6591d4a3d9286018e345d5f91"),
]
PROBE_SHA = "f575c43b3fd28592222a206e6fb3a9f11d78f4119f90252aaeec35c7492accfc"

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" :: " + detail if detail else ""))
    if not ok:
        fails.append(name)


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


for path, expected in FROZEN:
    check("frozen sha " + os.path.basename(path), sha(path) == expected)

check("probe byte-stable", sha(PROBE) == PROBE_SHA, sha(PROBE)[:16])

rows = list(csv.DictReader(open(PANEL, newline="")))
expected = {(geo, era, m) for era, (level, _t) in ERA.items()
            for geo in (TRACT_SET if level == "TRACT" else BG_SET) for m in METRICS}
seen = [(r["geography"], "ACS" + r["year"] if r["year"] in ("2019", "2024") else r["year"], r["metric"])
        for r in rows]
check("cell universe count", len(rows) == len(expected), "%d/%d" % (len(rows), len(expected)))
check("no duplicate cell", len(seen) == len(set(seen)))
check("no missing cell", set(seen) == expected,
      "missing=%d extra=%d" % (len(expected - set(seen)), len(set(seen) - expected)))

bad_level = [r for r in rows if r["geography_level"] != ERA[
    "ACS" + r["year"] if r["year"] in ("2019", "2024") else r["year"]][0]]
check("grain matches era", not bad_level, "%d bad" % len(bad_level))

allowed = set(TRACT_SET) | set(BG_SET)
check("geography pinned", all(r["geography"] in allowed for r in rows))

inc = [r for r in rows if r["metric"] == "median_household_income"]
check("income dual basis", all(r["value_nominal_usd"] and r["value_real_2023_usd"]
                               and r["deflator_name"] == DEFLATOR_NAME
                               for r in inc if r["status"] == "OK"),
      "%d income rows" % len(inc))

acs_ok = [r for r in rows if r["year"] in ("2019", "2024") and r["status"] == "OK"]
check("ACS MOE carried", all(r["estimate_moe"] != "" for r in acs_ok),
      "%d ACS OK rows" % len(acs_ok))

empty = [r for r in rows if r["status"] == "EMPTY"]
check("every EMPTY reason-coded", all(r["reason"].startswith("EMPTY:") for r in empty),
      "%d empty" % len(empty))
check("no blank coerced to zero", all(r["reason"] or r["value"] != "" for r in rows))

ch = list(csv.DictReader(open(CHUNK, newline="")))
check("no foreign host", not any("FOREIGN" in r["result"] for r in ch))
check("chunk rows logged", len(ch) > 100, "%d rows" % len(ch))
check("bounded retries", all(int(r["attempt"]) <= 3 for r in ch if r["attempt"]))

print("VERIFY", "INDEPENDENT-PASS" if not fails else "FAIL " + str(fails))
sys.exit(1 if fails else 0)
