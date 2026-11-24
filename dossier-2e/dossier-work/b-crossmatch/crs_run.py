#!/usr/bin/env python3
# SEAT B G3c CRS verification tier. Per-entity free-index queries only; no images,
# no cart, no bulk. >=3s courtesy delay between search submissions. Resumable.
import os, re, json, time, hashlib, urllib.parse, subprocess, sys

BASE = "/home/greenknight/ward44-model/dossier-2e"
WORK = f"{BASE}/dossier-work/b-crossmatch"
OUT = f"{WORK}/work/crs"
os.makedirs(OUT, exist_ok=True)
LOG = f"{WORK}/work/crs_transcript.jsonl"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
ROOT = "https://crs.cookcountyclerkil.gov"
JAR = f"{WORK}/work/crs_cookies.txt"

def norm(s):
    return re.sub(r"\s+", " ", str(s).strip()).upper()

def slug(s):
    return re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")[:80]

def curl(args, timeout=45):
    r = subprocess.run(["curl", "-sS", "--max-time", str(timeout), "-A", UA] + args,
                       capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr

def get_token():
    rc, body, err = curl(["-c", JAR, "-b", JAR, f"{ROOT}/Search"])
    m = re.search(r'name="__RequestVerificationToken"[^>]*value="([^"]+)"', body)
    return (m.group(1) if m else None), body

def parse(html):
    mt = re.search(r'Total Documents\s*:\s*<span[^>]*>\s*([\d,]+)\s*</span>', html)
    total = int(mt.group(1).replace(",", "")) if mt else None
    mp = re.search(r'Page\s+(\d+)\s+of\s+(\d+)', html)
    pages = (int(mp.group(1)), int(mp.group(2))) if mp else (None, None)
    tb = html.lower().find("<tbody"); te = html.lower().find("</tbody>")
    rows = []
    if tb >= 0 and te > tb:
        for r in re.findall(r"<tr[^>]*>(.*?)</tr>", html[tb:te], re.S):
            cs = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", c)).strip()
                  for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
            if len(cs) >= 10:
                rows.append({"doc": cs[2], "recorded": cs[3], "executed": cs[4],
                             "doc_type": cs[5], "grantor": cs[6], "grantee": cs[7],
                             "pin_addr": cs[9]})
    return total, pages, rows

def main():
    roster = []
    import csv
    with open(f"{BASE}/dossier-work/a-census/tables/donor_entity_roster.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            roster.append(row)
    # distinct entity strings; keep first roster_id
    entities = {}
    for row in roster:
        e = row["entity"]
        if e and not e.lower().startswith("see "):
            entities.setdefault(e, row["roster_id"])
    hits = {norm(x) for x in ["DLG Management", "GB Property Management", "Jennifer Koehler",
                              "John Borovicka", "Peak Properties"]}
    # query set: zero-hit entities + the confirmed-hit entities (cross-verification sample)
    qlist = sorted(entities.items(), key=lambda kv: (norm(kv[0]) in hits, kv[0]))
    done = set()
    if os.path.exists(LOG):
        for line in open(LOG):
            try:
                d = json.loads(line); done.add(d["query_entity"])
            except Exception:
                pass
    manifest = f"{WORK}/source_manifest_b.csv"
    if not os.path.exists(manifest):
        with open(manifest, "w", encoding="utf-8") as f:
            f.write("capture_id,query_entity,roster_id,strings_tried,endpoint,url,retrieved_at,http_status,total_documents,pages,exact_grantor_matches,exact_grantee_matches,file,sha256\n")
    print(f"query set: {len(qlist)} entities; already done: {len(done)}", flush=True)
    for i, (ent, rid) in enumerate(qlist):
        if ent in done:
            continue
        tok, _ = get_token()
        if not tok:
            print("STOP: could not obtain antiforgery token", flush=True); break
        time.sleep(3)  # courtesy delay between search submissions
        url = f"{ROOT}/Search?strAction=Search"
        rc, body, err = curl(["-D", f"{OUT}/.hdr", "-b", JAR, "-c", JAR, "-X", "POST", url,
                              "--data-urlencode", f"__RequestVerificationToken={tok}",
                              "--data-urlencode", f"inputField={ent}",
                              "--data-urlencode", "submitButton=FullSearch"])
        loc = ""
        try:
            for ln in open(f"{OUT}/.hdr"):
                if ln.lower().startswith("location:"):
                    loc = ln.split(":", 1)[1].strip()
        except Exception:
            pass
        html = ""
        status = "NO-REDIRECT"
        if loc:
            furl = ROOT + loc
            rc2, html, err2 = curl(["-b", JAR, "-c", JAR, furl])
            status = "200" if html else "EMPTY"
        total, pages, rows = parse(html) if html else (None, (None, None), [])
        ne = norm(ent)
        eg = sum(1 for r in rows if norm(r["grantor"]) == ne)
        ee = sum(1 for r in rows if norm(r["grantee"]) == ne)
        fn = f"{OUT}/{slug(ent)}.html"
        if html:
            open(fn, "w", encoding="utf-8").write(html)
            sha = hashlib.sha256(html.encode("utf-8", "replace")).hexdigest()
        else:
            fn = ""; sha = ""
        rec = {"query_entity": ent, "roster_id": rid, "strings_tried": ent,
               "url": ROOT + loc if loc else url, "status": status,
               "total_documents": total, "pages": pages,
               "exact_grantor_matches": eg, "exact_grantee_matches": ee,
               "n_rows_parsed": len(rows), "file": fn, "sha256": sha,
               "retrieved_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
        with open(manifest, "a", encoding="utf-8") as f:
            f.write(",".join([
                f"CRS-{len(done)+i+1:03d}",
                '"' + ent.replace('"', '""') + '"', rid, '"' + ent.replace('"', '""') + '"',
                "crs.cookcountyclerkil.gov/Search?strAction=Search",
                '"' + (ROOT + loc if loc else url) + '"', rec["retrieved_at"], status,
                str(total), f"{pages[0]}/{pages[1]}", str(eg), str(ee),
                '"' + fn + '"', sha]) + "\n")
        print(f"[{i+1}/{len(qlist)}] {ent!r}: total={total} pages={pages} exact(g/g)={eg}/{ee}", flush=True)

if __name__ == "__main__":
    main()
