import csv, json, os
WS = "/home/greenknight/ward44-model/dossier-2e/dossier-work/a-census"
mp = os.path.join(WS, "source_manifest_a.csv")
meta = json.load(open(os.path.join(WS, "work/capture_meta.json")))
rows = list(csv.DictReader(open(mp)))
cols = rows[0].keys()
for r in rows:
    m = meta.get(r["source_id"])
    if m:
        r["sha256"] = m["sha"]
        r["retrieval_ts"] = m["ts"]
        r["capture_file"] = m["file"]
        if r["status"] == "PLANNED":
            r["status"] = "CAPTURED"
with open(mp, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(cols)); w.writeheader()
    for r in rows: w.writerow(r)
print("updated rows:", sum(1 for r in rows if r["sha256"]))
for r in rows:
    if r["sha256"]:
        print(f"{r['source_id']:16s} {r['status']:10s} {r['sha256'][:12]} {r['capture_file']}")
