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


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def append(row):
    with CHUNK.open("a", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerow(row)
        fh.flush()
        import os
        os.fsync(fh.fileno())


def parse_rows(data):
    text = data.decode("utf-8", "replace")
    body = text[text.find("<tbody>"):text.find("</tbody>")] if "<tbody>" in text else text
    out = []
    for row in re.findall(r"<tr\b.*?</tr>", body, re.S):
        cells = re.findall(r"<td\b.*?</td>", row, re.S)
        if len(cells) < 6:
            continue
        out.append(cells)
    return out


def main():
    chunk = list(csv.reader(CHUNK.open(newline="")))[1:]
    pins = {}
    for r in chunk:
        if r[3] == "result-summary":
            ev = dict(x.split("=", 1) for x in r[12].split(";") if "=" in x)
            total, seen = int(ev.get("result_total", "0")), int(ev.get("rows", "0"))
            if total > seen:
                pins[r[1]] = (r[2], total, seen)
    wave = {r["pin10"]: r["pin14"] for r in csv.DictReader((CAP / "wave1-universe.csv").open(newline=""))}
    last = 0.0
    for p10, (p14, total, seen) in sorted(pins.items()):
        assert p10 in wave
        page = 2
        while seen < total and page <= 20:
            url = f"{HOST}/Search/SortResultByPin?id1={p14}&sr=&column=AlphaDocNumber&direction=asc&page={page}"
            succeeded = False
            for attempt in range(3):
                if attempt:
                    time.sleep(15 if attempt == 1 else 60)
                delay = 3.0 - (time.time() - last)
                if delay > 0:
                    time.sleep(delay)
                planned = now()
                fid = f"{p10}:page-repair:{page}" + (f":retry{attempt}" if attempt else "")
                append([fid, p10, p14, "page-repair", planned, "PLANNED", url, "", "", "", "", "", ""])
                last = time.time()
                jar = SCRATCH / f"crs-jar-repair-{p10}"
                out = SCRATCH / "crs-repair-body"
                cmd = ["curl", "-sS", "--max-time", "45", "-c", str(jar), "-b", str(jar),
                       "-A", UA, "-o", str(out), "-w", "%{http_code} %{size_download}", url]
                proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
                fields = proc.stdout.split()
                status = int(fields[0]) if fields else 0
                data = out.read_bytes() if status == 200 else b""
                digest = hashlib.sha256(data).hexdigest()
                parsed = len(parse_rows(data)) if data else 0
                if status == 200 and parsed:
                    path = CAP / f"{p10}-page{page}.html"
                    path.write_bytes(data)
                    append([fid, p10, p14, "page-repair", planned, "CAPTURED", url, status,
                            len(data), parsed, digest, "", f"sort-page {page}; rows={parsed}"])
                    seen += parsed
                    succeeded = True
                    print(p10, "page", page, "rows", parsed, "seen", seen, "of", total)
                    break
                append([fid, p10, p14, "page-repair", planned, "FAILED", url, status,
                        len(data), "", digest, "OTHER", f"sort-page {page} attempt {attempt + 1}"])
            if not succeeded:
                print(p10, "page", page, "FAILED ladder")
                break
            page += 1
    print("repair complete")


if __name__ == "__main__":
    main()
