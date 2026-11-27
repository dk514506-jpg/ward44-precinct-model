#!/usr/bin/env python3
import csv
import hashlib
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
CAP = BASE / "attribution/captures/crs-deeds-wrecking-v1"
CODES = {"TRUNCATION-SUSPECT", "SHARED-DOC", "ZERO-DOCS", "PAGE-SIZE-CAP", "OTHER"}
TERMINAL = {"CAPTURED", "FAILED", "ZERO-DOCS"}


def rows(path):
    with path.open(newline="", encoding="utf-8") as fh:
        yield from csv.DictReader(fh)


def main():
    findings = []
    wave = list(rows(CAP / "wave1-universe.csv"))
    wave_pins = {r["pin10"] for r in wave}
    wave_p14 = {r["pin10"]: r["pin14"] for r in wave}
    chunk = list(csv.reader((CAP / "chunk-log.csv").open(newline="")))[1:]

    planned = Counter((r[0], r[3]) for r in chunk if r[5] == "PLANNED")
    terminal = Counter((r[0], r[3]) for r in chunk if r[5] in TERMINAL)
    bad = [(k, planned[k], terminal[k]) for k in planned if planned[k] != 1 or terminal[k] != 1]
    findings.append(("chunk_planned_terminal", len(bad), "PLANNED rows without exactly one terminal", bad[:5]))
    orphan = [r for r in chunk if r[5] in TERMINAL and (r[0], r[3]) not in planned]
    findings.append(("chunk_orphan_terminal", len(orphan), "terminal rows without PLANNED", [(r[0], r[3], r[5]) for r in orphan[:5]]))

    delta_bad = []
    for r in chunk:
        if r[3] != "result-summary" or r[5] not in TERMINAL:
            continue
        ev = dict(x.split("=", 1) for x in r[12].split(";") if "=" in x)
        total = int(ev.get("result_total", "0") or 0)
        page = int(ev.get("rows", "0") or 0)
        deed = int(ev.get("deed", "0") or 0)
        near = int(ev.get("near", "0") or 0)
        if (total != page or deed + near == 0) and r[11] not in CODES:
            delta_bad.append((r[1], total, page, r[11]))
    findings.append(("two_source_delta_codes", len(delta_bad), "delta rows with blank/off-list code", delta_bad[:5]))

    out_of_wave = [r for r in chunk if r[1] not in wave_pins]
    findings.append(("out_of_wave_chunk", len(out_of_wave), "chunk rows outside Wave-1", [r[1] for r in out_of_wave[:5]]))

    parcels = list(rows(CAP / "deeds-parcels-wave1.csv"))
    bad_pin = sorted({r["pin10"] for r in parcels} - wave_pins)
    findings.append(("out_of_wave_parcels", len(bad_pin), "parcel rows outside Wave-1", bad_pin[:5]))
    bad_p14 = [r["pin10"] for r in parcels if wave_p14.get(r["pin10"]) != r["pin14"]]
    findings.append(("pin14_mismatch", len(set(bad_p14)), "parcel rows with wrong pin14", sorted(set(bad_p14))[:5]))

    trace_bad = []
    for r in parcels:
        path = CAP / f"crs-doc-{r['doc_number']}.txt"
        if not path.exists():
            trace_bad.append((r["pin10"], r["doc_number"], "missing text dump"))
            continue
        dump = path.read_text(encoding="utf-8")
        for field in ("grantors", "grantees"):
            for name in [x for x in r[field].split(";") if x]:
                if name not in dump:
                    trace_bad.append((r["pin10"], r["doc_number"], name))
    findings.append(("name_trace_all_rows", len(trace_bad), "grantor/grantee absent from source text", trace_bad[:5]))

    matches = list(rows(CAP / "deeds-owner-name-match.csv"))
    unflagged = [r for r in matches if not r["collision_flag"].strip() or r["lead_flag"] != "NAME-MATCH-LEAD-NOT-IDENTITY"]
    findings.append(("name_match_flags", len(unflagged), "unflagged lead rows", [(r["grantee_normalized"], r["universe"]) for r in unflagged[:5]]))

    latest = Counter(r["pin10"] for r in parcels if r["latest_deed_flag"] == "LATEST-DEED")
    dup_latest = [p for p, n in latest.items() if n != 1]
    findings.append(("latest_deed_uniqueness", len(dup_latest), "pins with !=1 LATEST-DEED", dup_latest[:5]))

    result_files = sorted(p for p in CAP.glob("[0-9]*.html"))
    result_logged = {r[7] for r in chunk if r[3] in ("result", "detail", "page") and r[5] == "CAPTURED"}
    findings.append(("saved_pages_logged", len(result_files), "saved result pages present", [p.name for p in result_files[:3]]))
    for name, n, desc, sample in findings:
        print(f"{name}: n={n} {desc} {sample if n else ''}")
    fails = [name for name, n, _, _ in findings if name != "saved_pages_logged" and n != 0]
    print("VERDICT", "PASS" if not fails else f"FAIL {fails}")


if __name__ == "__main__":
    main()
