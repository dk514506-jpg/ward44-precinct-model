#!/usr/bin/env python3
import csv
import hashlib
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

CAP = Path("/home/greenknight/ward44-model/attribution/captures/crs-deeds-wrecking-v1")
SCRATCH = Path("/tmp/commandcode-1000/-home-greenknight-ward44-model/dfb1915f-7c9f-48d0-815f-5e62887c0ee5/scratchpad")
HOST = "https://crs.cookcountyclerkil.gov"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
CHUNK = CAP / "chunk-log.csv"
COLUMNS = ["AlphaDocNumber", "DateRecorfded", "DateExecuted", "DocTypeDescription"]
DIRECTIONS = ["asc", "desc"]


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def append(row):
    with CHUNK.open("a", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerow(row)
        fh.flush()
        import os
        os.fsync(fh.fileno())


def docnums(path):
    s = path.read_text(errors="replace")
    return set(re.findall(r'<td class="align-middle">\s*<span>(\d+)</span>', s))


def main():
    chunk = list(csv.reader(CHUNK.open(newline="")))[1:]
    wave = {r["pin10"]: r["pin14"] for r in csv.DictReader((CAP / "wave1-universe.csv").open(newline=""))}
    truncated = {}
    for r in chunk:
        if r[3] == "result-summary":
            ev = dict(x.split("=", 1) for x in r[12].split(";") if "=" in x)
            total, seen = int(ev.get("result_total", "0")), int(ev.get("rows", "0"))
            if total > seen:
                have = set(docnums(CAP / f"{r[1]}.html"))
                for p in CAP.glob(f"{r[1]}-page*.html"):
                    have |= docnums(p)
                truncated[r[1]] = (r[2], total, seen, have)
    last = 0.0
    for p10, (p14, total, seen, have) in sorted(truncated.items()):
        before = len(have)
        page_no = 1 + max([int(re.search(r"page(\d+)\.html", p.name).group(1))
                           for p in CAP.glob(f"{p10}-page*.html") if re.search(r"page(\d+)\.html", p.name)] or [1])
        for col in COLUMNS:
            for direction in DIRECTIONS:
                url = f"{HOST}/Search/SortResultByPin?id1={p14}&column={col}&direction={direction}"
                got = False
                for attempt in range(3):
                    if attempt:
                        time.sleep(15 if attempt == 1 else 60)
                    delay = 3.0 - (time.time() - last)
                    if delay > 0:
                        time.sleep(delay)
                    planned = now()
                    fid = f"{p10}:sort-repair:{col}:{direction}" + (f":retry{attempt}" if attempt else "")
                    append([fid, p10, p14, "sort-repair", planned, "PLANNED", url, "", "", "", "", "", ""])
                    last = time.time()
                    jar = SCRATCH / f"crs-jar-sort-{p10}"
                    out = SCRATCH / "crs-sort-body"
                    cmd = ["curl", "-sS", "--max-time", "45", "-c", str(jar), "-b", str(jar),
                           "-A", UA, "-o", str(out), "-w", "%{http_code} %{size_download}", url]
                    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
                    fields = proc.stdout.split()
                    status = int(fields[0]) if fields else 0
                    data = out.read_bytes() if status == 200 else b""
                    digest = hashlib.sha256(data).hexdigest()
                    parsed = len(docnums(out)) if data else 0
                    if status == 200 and parsed:
                        path = CAP / f"{p10}-page{page_no}.html"
                        path.write_bytes(data)
                        append([fid, p10, p14, "sort-repair", planned, "CAPTURED", url, status,
                                len(data), parsed, digest, "", f"{col}/{direction}; saved {path.name}"])
                        got = True
                        break
                    append([fid, p10, p14, "sort-repair", planned, "FAILED", url, status,
                            len(data), "", digest, "OTHER", f"{col}/{direction} attempt {attempt + 1}"])
                page_no += 1
        have = set()
        for p in [CAP / f"{p10}.html"] + sorted(CAP.glob(f"{p10}-page*.html")):
            have |= docnums(p)
        code = "PAGE-SIZE-CAP" if len(have) > before else "TRUNCATION-SUSPECT"
        fid = f"{p10}:sort-repair:reconcile"
        append([fid, p10, wave[p10], "sort-reconcile", now(), "COUNT", "", "", "", len(have), "", code,
                f"result_rows={seen};declared_total={total};unique_before={before};unique_after={len(have)};"
                f"new_distinct={len(have) - before};page_param_ignored=true"])
        print(p10, "rows", seen, "total", total, "unique", before, "->", len(have), "code", code)
    print("sort repair complete")


if __name__ == "__main__":
    main()
