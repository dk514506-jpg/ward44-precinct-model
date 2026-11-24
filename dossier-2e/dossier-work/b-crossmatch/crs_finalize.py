#!/usr/bin/env python3
# Finalize G3c: re-parse every saved CRS result page robustly, recompute counts,
# rewrite the transcript + source_manifest_b.csv deterministically, emit summary.
import os, re, json, hashlib

BASE = "/home/greenknight/ward44-model/dossier-2e"
WORK = f"{BASE}/dossier-work/b-crossmatch"
LOG = f"{WORK}/work/crs_transcript.jsonl"
MAN = f"{WORK}/source_manifest_b.csv"
ROOT = "https://crs.cookcountyclerkil.gov"

def norm(s):
    return re.sub(r"\s+", " ", str(s).strip()).upper()

def parse(html):
    total = None
    m = re.search(r'Total Documents\s*:\s*<span[^>]*>\s*([\d,]+)', html)
    if m:
        total = int(m.group(1).replace(",", ""))
    elif re.search(r"No Document\(s\) found", html, re.I):
        total = 0
    mp = re.search(r'Page\s+(\d+)\s+of\s+(\d+)', html)
    pages = [int(mp.group(1)), int(mp.group(2))] if mp else ([1, 1] if total == 0 else [None, None])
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

entries = [json.loads(l) for l in open(LOG)]
final = []
for e in entries:
    fn = e.get("file", "")
    html = open(fn, encoding="utf-8", errors="replace").read() if fn and os.path.exists(fn) else ""
    total, pages, rows = parse(html) if html else (None, [None, None], [])
    ne = norm(e["query_entity"])
    eg = sum(1 for r in rows if norm(r["grantor"]) == ne)
    ee = sum(1 for r in rows if norm(r["grantee"]) == ne)
    sha = hashlib.sha256(html.encode("utf-8", "replace")).hexdigest() if html else ""
    e2 = dict(e)
    e2.update({"total_documents": total, "pages": pages, "n_rows_parsed": len(rows),
               "exact_grantor_matches": eg, "exact_grantee_matches": ee,
               "sha256": sha, "status": e.get("status", "") if html else "MISSING"})
    final.append(e2)

with open(f"{WORK}/work/crs_transcript_final.jsonl", "w", encoding="utf-8") as f:
    for e in final:
        f.write(json.dumps(e) + "\n")

with open(MAN, "w", encoding="utf-8") as f:
    f.write("capture_id,query_entity,roster_id,strings_tried,endpoint,url,retrieved_at,http_status,total_documents,pages,exact_grantor_matches,exact_grantee_matches,page1_rows_parsed,file,sha256\n")
    for i, e in enumerate(final, 1):
        q = '"' + e["query_entity"].replace('"', '""') + '"'
        st = '"' + e["strings_tried"].replace('"', '""') + '"'
        pg = "/".join(str(x) for x in e["pages"])
        f.write(",".join([f"CRS-{i:03d}", q, e["roster_id"], st,
                          "crs.cookcountyclerkil.gov/Search?strAction=Search",
                          '"' + e["url"] + '"', e["retrieved_at"], e["status"],
                          str(e["total_documents"]), pg, str(e["exact_grantor_matches"]),
                          str(e["exact_grantee_matches"]), str(e["n_rows_parsed"]),
                          '"' + e["file"] + '"', e["sha256"]]) + "\n")

tot = [e["total_documents"] for e in final]
summary = {
    "queries": len(final),
    "status_counts": {},
    "parse_total_none": sum(1 for t in tot if t is None),
    "zero_documents": sum(1 for t in tot if t == 0),
    "paginated_multi_page": sum(1 for e in final if e["pages"] and e["pages"][1] and e["pages"][1] > 1),
    "entities_with_exact_party_match": [
        {"entity": e["query_entity"], "roster_id": e["roster_id"], "total_documents": e["total_documents"],
         "exact_grantor": e["exact_grantor_matches"], "exact_grantee": e["exact_grantee_matches"],
         "pages": e["pages"]}
        for e in final if e["exact_grantor_matches"] or e["exact_grantee_matches"]],
    "biggest_result_sets": sorted(
        [{"entity": e["query_entity"], "total": e["total_documents"], "pages": e["pages"]}
         for e in final if isinstance(e["total_documents"], int)],
        key=lambda d: d["total"], reverse=True)[:10],
}
for e in final:
    summary["status_counts"][e["status"]] = summary["status_counts"].get(e["status"], 0) + 1
json.dump(summary, open(f"{WORK}/work/crs_summary.json", "w"), indent=2)
print(json.dumps(summary, indent=2))
