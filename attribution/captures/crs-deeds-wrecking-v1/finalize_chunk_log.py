#!/usr/bin/env python3
import csv
from pathlib import Path

CAP = Path("/home/greenknight/ward44-model/attribution/captures/crs-deeds-wrecking-v1")
path = CAP / "chunk-log.csv"
with path.open(newline="") as fh:
    reader = csv.reader(fh)
    header = next(reader)
    body = list(reader)
out = []
for r in body:
    if r[3] == "result-summary":
        if "result_total=" not in r[12]:
            continue
        if not r[0].endswith(":count"):
            r[0] += ":count"
        ev = dict(x.split("=", 1) for x in r[12].split(";") if "=" in x)
        zero = "result_total=0" in r[12]
        r[5] = "ZERO-DOCS" if zero else "CAPTURED"
        if not r[11] and int(ev.get("deed", "0")) + int(ev.get("near", "0")) == 0:
            r[11] = "OTHER"
            r[12] += ";no-deed-class-rows-in-result"
        planned = list(r)
        planned[5] = "PLANNED"
        planned[7:11] = ["", "", "", ""]
        planned[11] = ""
        planned[12] = "summary-count row"
        out.append(planned)
        out.append(r)
    elif r[3] == "sort-reconcile":
        if r[5] == "PLANNED":
            continue
        if r[5] == "COUNT":
            r[5] = "CAPTURED"
        planned = list(r)
        planned[5] = "PLANNED"
        planned[7:11] = ["", "", "", ""]
        planned[11] = ""
        planned[12] = "reconcile-count row"
        out.append(planned)
        out.append(r)
    else:
        out.append(r)
with path.open("w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(header)
    w.writerows(out)
print("chunk rows", len(out), "summary rows", sum(1 for r in out if r[3] == "result-summary" and r[5] in ("CAPTURED", "ZERO-DOCS")))
