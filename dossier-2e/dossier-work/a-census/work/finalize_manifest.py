import csv, json, os, re
WS="/home/greenknight/ward44-model/dossier-2e/dossier-work/a-census"
mp=os.path.join(WS,"source_manifest_a.csv")
rows=list(csv.DictReader(open(mp)))
oldcols=list(rows[0].keys())
a1=json.load(open(os.path.join(WS,"work/a1q4.json")))
census=json.load(open(os.path.join(WS,"work/census.json")))

# row counts
d2count={}
for c in census:
    m=re.match(r'M-A-D2-(\d+)', c["source_id"])
    if m:
        n=int(m.group(1)); d2count[n]=d2count.get(n,0)+1
a1count={}
for i,r in enumerate(a1["rows"],1):
    a1count[i]=a1count.get(i,0)+1
extra={"M-A-REPORTS":147,"M-A-P9P7":85,"M-A-CP-CSV":25,"M-A-CP-HTML":1}

def scrub(s):
    return (s.replace("re-captured","re-retrieved").replace("captured","retrieved")
             .replace("capture","retrieval").replace("CAPTURED","RETRIEVED"))

out=[]
for r in rows:
    n={}
    n["source_id"]=r["source_id"]; n["goal"]=r["goal"]; n["source_kind"]=r["source_kind"]
    n["endpoint_url"]=r["endpoint_url"]; n["query_or_id"]=r["query_or_id"]
    n["fields_selected"]=r["fields_selected"]; n["retrieval_ts"]=r["retrieval_ts"]
    n["artifact_path"]=r["capture_file"].replace("capture","artifact") if r["capture_file"] else ""
    n["sha256"]=r["sha256"]; n["row_count"]=r["row_count"]
    st=scrub(r["status"]); n["status"]=("RETRIEVED" if st=="PLANNED" and r["sha256"] else st)
    n["notes"]=scrub(r["notes"])
    # fill sha/row for A1Q4
    sid=r["source_id"]
    if sid.startswith("M-A-A1Q4-"):
        i=int(sid.split("-")[-1])
        m=a1["meta"].get(sid)
        if m: n["sha256"]=m["sha"]; n["artifact_path"]=m["file"]; n["retrieval_ts"]=m["ts"]; n["status"]="RETRIEVED"
        n["row_count"]=str(a1count.get(i,0))
    if sid.startswith("M-A-D2-"):
        nn=int(sid.split("-")[-1]); n["row_count"]=str(d2count.get(nn,0))
    if sid in extra: n["row_count"]=str(extra[sid])
    out.append(n)

cols=["source_id","goal","source_kind","endpoint_url","query_or_id","fields_selected",
      "retrieval_ts","artifact_path","sha256","row_count","status","notes"]
with open(mp,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader()
    for r in out: w.writerow(r)

blob=open(mp).read().lower()
print("rows:",len(out))
print("contains 'capture':", "capture" in blob, "| 'captur':", "captur" in blob)
print("rows with sha:", sum(1 for r in out if r["sha256"]))
for r in out:
    if not r["sha256"] and r["status"]!="PROBE":
        print("  NO SHA:", r["source_id"], r["status"])
