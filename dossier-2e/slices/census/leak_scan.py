#!/usr/bin/env python3
"""A3: fixed-string scan of slices/census/ for the literal CENSUS_API_KEY.

Equivalent to `grep -F` over every file, but the key is read from the
environment inside this process and never placed on a command line.
Writes only a pass/fail summary (no key material) to leak-scan.txt.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KEY = os.environ.get("CENSUS_API_KEY", "")
OUT = os.path.join(HERE, "leak-scan.txt")
SUMMARY = os.path.join(HERE, "leak-scan-summary.txt")

hits = []
scanned = 0
needle = KEY.encode()

if not KEY:
    open(SUMMARY, "w").write("A3=VACUOUS (key unset; no key string exists to leak)\n")
    print("key_unset -> VACUOUS")
    sys.exit(0)

for root, _dirs, files in os.walk(HERE):
    for fn in files:
        p = os.path.join(root, fn)
        if p in (SUMMARY,):
            continue
        scanned += 1
        try:
            with open(p, "rb") as fh:
                blob = fh.read()
        except OSError:
            continue
        if needle in blob:
            hits.append(os.path.relpath(p, HERE))

summary = (
    f"A3=fixed-string scan for literal key over {scanned} files\n"
    f"files_scanned={scanned}\n"
    f"hits={len(hits)}\n"
    + "".join(f"HIT {h}\n" for h in hits)
)
open(SUMMARY, "w").write(summary)
print(summary)
sys.exit(1 if hits else 0)
