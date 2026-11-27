#!/usr/bin/env python3
import csv
import importlib.util
from pathlib import Path

CAP = Path("/home/greenknight/ward44-model/attribution/captures/crs-deeds-wrecking-v1")
spec = importlib.util.spec_from_file_location("f", CAP / "fetch_crs_deeds.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)


def main():
    state = F.load_state()
    pending = {}
    for pin in csv.DictReader((CAP / "wave1-universe.csv").open(newline="")):
        for page in [CAP / f"{pin['pin10']}.html"] + sorted(CAP.glob(f"{pin['pin10']}-page*.html")):
            if not page.exists():
                continue
            _, docs = F.parse_result(page.read_bytes())
            for d in docs:
                cls, _ = F.classify(d["doc_type"])
                if cls != "EXCLUDED-CLASS" and not (CAP / f"crs-doc-{d['doc_number']}.html").exists():
                    pending[d["doc_number"]] = (pin["pin10"], pin["pin14"], d)
    for docnum, (p10, p14, d) in sorted(pending.items()):
        url = f"{F.HOST}/Document/Detail?dId={d['dId']}&hId={d['hId']}"
        data, digest, fid, planned, status = F.request(url, p10, p14, "detail-backfill", state)
        if data is None:
            print("FAILED", docnum, status)
            continue
        detail = CAP / f"crs-doc-{docnum}.html"
        dump = F.TextDump()
        dump.feed(data.decode("utf-8", "replace"))
        detail.write_bytes(data)
        (CAP / f"crs-doc-{docnum}.txt").write_text(dump.text(), encoding="utf-8")
        F.append_chunk(fid, p10, p14, "detail-backfill", planned, "CAPTURED", url,
                       status, len(data), 1, digest, "", f"doc_number={docnum}; text_dump=stdlib-HTMLParser")
        print("CAPTURED", docnum, len(data), "for", p10)


if __name__ == "__main__":
    main()
