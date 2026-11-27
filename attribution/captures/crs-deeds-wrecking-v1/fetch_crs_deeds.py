#!/usr/bin/env python3
import base64
import csv
import hashlib
import html as htmlmod
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
CAP = BASE / "attribution/captures/crs-deeds-wrecking-v1"
SCRATCH = Path(os.environ.get("COMMANDCODE_SCRATCHPAD", "/tmp"))
HOST = "https://crs.cookcountyclerkil.gov"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
DELAY = 3.0
CHUNK = CAP / "chunk-log.csv"
STATE = CAP / ".fetch-state.json"
WAVE = CAP / "wave1-universe.csv"
CATALOG = CAP / "documents-catalog.csv"
DEED_CLASSES = [
    "DEED", "WARRANTY DEED", "QUIT CLAIM DEED", "TRUSTEE DEED",
    "SPECIAL WARRANTY DEED", "CORRECTION DEED",
    "EXECUTOR/ADMINISTRATOR DEED", "DEED IN TRUST",
]
BLOCKS = {"div", "tr", "th", "td", "table", "p", "br", "li", "h1", "h2", "h3", "h4", "section", "span", "label"}
SKIP = {"script", "style"}


class TextDump(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag in BLOCKS:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP and self.skip:
            self.skip -= 1
        elif tag in BLOCKS:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(re.sub(r"<[^>]+>", "", data))

    def text(self):
        lines = []
        for line in "".join(self.parts).splitlines():
            line = line.strip()
            if line:
                lines.append(line)
        return "\n".join(lines)


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def clean(fragment):
    parser = TextDump()
    parser.feed(fragment)
    return " ".join(parser.text().split())


def classify(doc_type):
    key = " ".join((doc_type or "").upper().split())
    for name in sorted(DEED_CLASSES, key=len, reverse=True):
        if key == name:
            return "DEED-CLASS", name
    if "DEED" in key:
        return "DEED-CLASS-NEAR", key
    return "EXCLUDED-CLASS", key


def wave_universe():
    bridge = list(csv.DictReader((BASE / "attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv").open(newline="")))
    parcels = list(csv.DictReader((BASE / "tables/w44_parcels_stage8.csv").open(newline="")))
    pin14 = {}
    precinct = {}
    for r in parcels:
        pin14.setdefault(r["pin10"], set()).add(r["pin14"])
        precinct.setdefault(r["pin10"], set()).add(r["ward_precinct"])
    wave = sorted({r["pin10"] for r in bridge if r["ward_precinct"] in {"44002", "44016"}} | {"1420311011"})
    assert len(wave) == 138, f"WAVE-1 pin count {len(wave)} != 138"
    for p in wave:
        assert len(pin14.get(p, ())) == 1, f"MULTI-PIN14 {p}"
        assert len(precinct.get(p, ())) == 1, f"MULTI-PRECINCT {p}"
    with WAVE.open("w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["pin10", "pin14", "ward_precinct", "basis"])
        for p in wave:
            basis = "TOKEN" if p == "1420311011" else "BRIDGE"
            w.writerow([p, next(iter(pin14[p])), next(iter(precinct[p])), basis])
    return list(csv.DictReader(WAVE.open(newline="")))


def load_state():
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {"finished": [], "last_request": 0.0, "catalog": {}, "rows": 0}


def save_state(state):
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, sort_keys=True))
    os.replace(tmp, STATE)


def append_chunk(fetch_id, pin10, pin14, kind, planned_at, status, url, http_status,
                 nbytes, doc_count, sha, reason_code, evidence):
    with CHUNK.open("a", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow([fetch_id, pin10, pin14, kind, planned_at, status, url,
                    http_status, nbytes, doc_count, sha, reason_code, evidence])
        fh.flush()
        os.fsync(fh.fileno())


def wait_turn(state):
    delta = DELAY - (time.time() - state["last_request"])
    if delta > 0:
        time.sleep(delta)
    state["last_request"] = time.time()
    save_state(state)


def request(url, pin10, pin14, kind, state):
    base_id = f"{pin10}:{kind}:{url.split('?', 1)[-1][:40]}"
    for attempt in range(3):
        fetch_id = base_id if attempt == 0 else f"{base_id}:retry{attempt}"
        if attempt:
            time.sleep(15 if attempt == 1 else 60)
        planned_at = now()
        append_chunk(fetch_id, pin10, pin14, kind, planned_at, "PLANNED", url, "", "", "", "", "", "")
        wait_turn(state)
        jar = SCRATCH / f"crs-jar-{pin10}-{kind}"
        out = SCRATCH / f"crs-body-{os.getpid()}"
        cmd = ["curl", "-sS", "--max-time", "45", "-c", str(jar), "-b", str(jar),
               "-A", UA, "-o", str(out), "-w", "%{http_code} %{size_download}", url]
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            fields = proc.stdout.split()
            status = int(fields[0]) if fields else 0
            nbytes = int(fields[1]) if len(fields) > 1 else 0
        except (subprocess.TimeoutExpired, ValueError):
            status, nbytes = 0, 0
        if status in (408, 429, 500, 502, 503, 504) or status == 0:
            append_chunk(fetch_id, pin10, pin14, kind, planned_at, "FAILED", url,
                         status, nbytes, "", "", "OTHER", f"retry-ladder attempt {attempt + 1}")
            continue
        data = out.read_bytes()
        digest = sha_bytes(data)
        text = data.decode("utf-8", "replace")
        if status != 200 or "Cook County Clerk" not in text:
            append_chunk(fetch_id, pin10, pin14, kind, planned_at, "FAILED", url,
                         status, nbytes, "", digest, "OTHER", "non-200 or page-shape drift")
            continue
        if re.search(r"(Access Denied|Are you a robot|captcha|bot.check)", text, re.I):
            raise RuntimeError("PRECONDITION-DRIFT: auth/robots/bot-wall")
        return data, digest, fetch_id, planned_at, status
    return None, None, None, None, None


def parse_result(data):
    text = data.decode("utf-8", "replace")
    if "No Document(s) found." in text:
        return 0, []
    m = re.search(r"Total Documents\s*:\s*<span[^>]*>\s*(\d+)\s*</span>", text)
    total = int(m.group(1)) if m else -1
    tbody = text[text.find("<tbody>"):text.find("</tbody>")]
    docs = []
    for row in re.findall(r"<tr\b.*?</tr>", tbody, re.S):
        cells = re.findall(r"<td\b.*?</td>", row, re.S)
        if len(cells) < 6:
            continue
        idm = re.search(r'name="(\d+)"', cells[0])
        href = re.search(r"/Document/Detail\?dId=([^&\"']+)&(?:amp;)?hId=([^\"']+)", cells[1])
        if not idm or not href:
            continue
        values = [clean(c) for c in cells[2:6]]
        did = base64.b64decode(href.group(1) + "==").decode("ascii", "replace")
        docs.append({
            "internal_id": idm.group(1), "dId": href.group(1),
            "hId": href.group(2), "doc_id": did,
            "doc_number": values[0], "recorded": values[1],
            "executed": values[2], "doc_type": values[3],
        })
    return total, docs


def detail_fields(data):
    text = data.decode("utf-8", "replace")
    labels = {}
    for label, value in re.findall(r"<th><label>([^<]+?):</label></th>\s*<td>(.*?)</td>", text, re.S):
        labels[clean(label).upper()] = clean(value)
    names = {}
    for section, stops in (("Grantors", ("Grantees",)), ("Grantees", ("Prior Documents", "Submit Correction"))):
        vals = []
        start = text.find(f">{section}<")
        if start >= 0:
            ends = [text.find(stop, start + 1) for stop in stops]
            ends = [e for e in ends if e > start]
            end = min(ends) if ends else len(text)
            block = text[start:end]
            for row in re.findall(r"<tr\b.*?</tr>", block, re.S):
                cells = re.findall(r"<td\b.*?</td>", row, re.S)
                if not cells:
                    continue
                parser = TextDump()
                parser.feed(cells[0])
                value = " ".join(parser.text().splitlines()).strip()
                if value and value not in vals:
                    vals.append(value)
        names[section] = vals
    legal = ""
    m = re.search(r"\b\d{2}-\d{2}-\d{3}-\d{3}-\d{4}\b", text)
    if m:
        legal = m.group(0)
    return {
        "document_number": labels.get("DOCUMENT NUMBER", ""),
        "document_type": labels.get("DOCUMENT TYPE", ""),
        "recorded_date": labels.get("DATE RECORDED", ""),
        "execution_date": labels.get("DATE EXECUTED", ""),
        "consideration": labels.get("CONSIDERATION AMOUNT", ""),
        "grantors": names["Grantors"], "grantees": names["Grantees"],
        "legal_reference": legal,
        "no_text_layer": not (labels or names["Grantors"] or names["Grantees"]),
    }


def main():
    CAP.mkdir(parents=True, exist_ok=True)
    wave = wave_universe()
    state = load_state()
    finished = set(state["finished"])
    log = open(SCRATCH / "T13D-fetch.log", "a", buffering=1)
    print(f"START pins={len(wave)} finished={len(finished)}", file=log)
    for pin in wave:
        p10, p14 = pin["pin10"], pin["pin14"]
        if p10 in finished:
            continue
        result_path = CAP / f"{p10}.html"
        if result_path.exists() and any(r[1] == p10 and r[5] == "CAPTURED" for r in csv.reader(CHUNK.open())):
            finished.add(p10)
            state["finished"] = sorted(finished)
            save_state(state)
            continue
        data, digest, fetch_id, planned_at, status = request(
            f"{HOST}/Search/ResultByPin?id1={p14}", p10, p14, "result", state)
        if data is None:
            append_chunk(fetch_id, p10, p14, "result", planned_at, "FAILED", "", status,
                         "", "", "", "OTHER", "retry ladder exhausted")
            finished.add(p10)
            state["finished"] = sorted(finished)
            save_state(state)
            continue
        result_path.write_bytes(data)
        append_chunk(fetch_id, p10, p14, "result", planned_at, "CAPTURED",
                     f"{HOST}/Search/ResultByPin?id1={p14}", status, len(data), -1,
                     digest, "", "parsed below")
        total, docs = parse_result(data)
        page_rows = len(docs)
        if page_rows < total and total > 0:
            page = 2
            while page_rows < total and page <= 20:
                url = f"{HOST}/Search/SortResultByPin?id1={p14}&column=AlphaDocNumber&direction=asc&page={page}"
                d2, s2, fid2, pa2, st2 = request(url, p10, p14, "page", state)
                if d2 is None:
                    break
                (CAP / f"{p10}-page{page}.html").write_bytes(d2)
                append_chunk(fid2, p10, p14, "page", pa2, "CAPTURED", url, st2, len(d2),
                             -1, s2, "OTHER", f"pagination page {page}")
                _, extra = parse_result(d2)
                old = {d["doc_number"] for d in docs}
                docs.extend(d for d in extra if d["doc_number"] not in old)
                page_rows = len(docs)
                page += 1
        in_scope = []
        near_count = 0
        excluded = {}
        for d in docs:
            d["class"], d["type_normalized"] = classify(d["doc_type"])
            if d["class"] == "DEED-CLASS":
                in_scope.append(d)
            elif d["class"] == "DEED-CLASS-NEAR":
                near_count += 1
                in_scope.append(d)
            else:
                excluded[d["type_normalized"]] = excluded.get(d["type_normalized"], 0) + 1
        for d in in_scope:
            docnum = d["doc_number"]
            detail_path = CAP / f"crs-doc-{docnum}.html"
            text_path = CAP / f"crs-doc-{docnum}.txt"
            if docnum in state["catalog"] and detail_path.exists() and text_path.exists():
                d["shared"] = "SHARED-DOC"
                continue
            url = f"{HOST}/Document/Detail?dId={d['dId']}&hId={d['hId']}"
            d2, s2, fid2, pa2, st2 = request(url, p10, p14, "detail", state)
            if d2 is None:
                append_chunk(fid2, p10, p14, "detail", pa2, "FAILED", url, st2, "", "", "",
                             "OTHER", "retry ladder exhausted")
                d["shared"] = "FAILED-DETAIL"
                continue
            detail_path.write_bytes(d2)
            dump = TextDump()
            dump.feed(d2.decode("utf-8", "replace"))
            text_path.write_text(dump.text(), encoding="utf-8")
            append_chunk(fid2, p10, p14, "detail", pa2, "CAPTURED", url, st2, len(d2), 1,
                         s2, "", f"doc_number={docnum}; text_dump=stdlib-HTMLParser")
            state["catalog"][docnum] = s2
            d["shared"] = ""
        append_chunk(fetch_id, p10, p14, "result-summary", planned_at, "ZERO-DOCS" if total == 0 else "CAPTURED",
                     "", "", "", len(in_scope), digest,
                     "ZERO-DOCS" if total == 0 else ("SHARED-DOC" if any(x["shared"] for x in in_scope) else ""),
                     f"result_total={total};rows={page_rows};deed={sum(x['class']=='DEED-CLASS' for x in in_scope)};"
                     f"near={near_count};excluded={sum(excluded.values())}")
        finished.add(p10)
        state["finished"] = sorted(finished)
        save_state(state)
        n = len(finished)
        print(f"CHECKPOINT pin {p10} {n}/{len(wave)} result_total={total} deed={sum(x['class']=='DEED-CLASS' for x in in_scope)} near={near_count} excluded={sum(excluded.values())}", file=log)
        if n % 10 == 0:
            print(f"CHECKPOINT-{n} pins={n}/{len(wave)} failed={sum(1 for r in csv.reader(CHUNK.open()) if r[5]=='FAILED')} zero={sum(1 for r in csv.reader(CHUNK.open()) if r[12]=='ZERO-DOCS')} docs={len(state['catalog'])} spend=pending", file=log)
    print(f"COMPLETE pins={len(finished)}/{len(wave)} catalog={len(state['catalog'])}", file=log)
    log.close()


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        with (SCRATCH / "T13D-fetch.log").open("a") as fh:
            print(f"ABORT {type(exc).__name__}: {exc}", file=fh)
        sys.exit(1)
