#!/usr/bin/env python3
# Re-check sentence presence against the captured bodies already on disk (no refetch),
# applying the corrected normalizer. The capture is the A5 record; this only re-tests containment.
import json, re, html as _html, unicodedata, os, sys
sys.path.insert(0, "/home/greenknight/ward44-model/dossier-2e/dossier-work/c-assembly")
BASE="/home/greenknight/ward44-model/dossier-2e/dossier-work/c-assembly"

def norm(s):
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = _html.unescape(_html.unescape(s))
    s = s.replace("\u2019","'").replace("\u2018","'").replace("\u201c",'"').replace("\u201d",'"')
    s = s.replace("\u2014","-").replace("\u2013","-").replace("\u00a0"," ")
    s = re.sub(r"\s+([,.;:])", r"\1", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()

res = json.load(open(f"{BASE}/news-verification.json"))
for r in res:
    p = os.path.join("/home/greenknight/ward44-model/dossier-2e", "dossier-work/c-assembly", r["raw"].split("c-assembly/",1)[-1]) if False else os.path.join(BASE, r["raw"].split("c-assembly/",1)[-1])
    body = open(p, encoding="utf-8", errors="replace").read() if os.path.exists(p) else ""
    present = norm(r["verbatim"]) in norm(body) if body else False
    ok = r["http"].startswith("2")
    r["sentence_present"] = present
    r["status"] = "VERIFIED" if (ok and present) else ("UNVERIFIED-RESOLUTION" if not ok else "SENTENCE-NOT-FOUND")
    print(r["tie_id"], r["http"], "present=",present, r["entity"], "->", r["status"])

json.dump(res, open(f"{BASE}/news-verification.json","w"), indent=1)
print("\nSUMMARY:", {s:sum(1 for r in res if r['status']==s) for s in set(r['status'] for r in res)})
