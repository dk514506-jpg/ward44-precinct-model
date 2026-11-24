import requests, os, hashlib, json, datetime
WS = "/home/greenknight/ward44-model/dossier-2e/dossier-work/a-census"
s = requests.Session()
s.headers.update({"User-Agent": "Mozilla/5.0 (compatible; research-fetch/1.0)"})

def sha(p):
    h = hashlib.sha256(); h.update(open(p, "rb").read()); return h.hexdigest()

meta = json.load(open(os.path.join(WS, "work/capture_meta_isbe.json")))
now = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")

# Socrata
q = "https://data.cityofchicago.org/resource/p9p7-vfqc.csv?$where=upper(recipient)%20like%20%27%25LAWSON%25%27&$order=contribution_date"
r = s.get(q, timeout=60)
p = os.path.join(WS, "raw/socrata/p9p7_lawson.csv")
open(p, "wb").write(r.content)
nrows = sum(1 for _ in open(p)) - 1
meta["M-A-P9P7"] = {"file": "raw/socrata/p9p7_lawson.csv", "sha": sha(p), "rows": nrows, "ts": now()}
print("P9P7", r.status_code, len(r.content), "rows", nrows)

# chicagopolitics csv
r = s.get("https://www.chicagopolitics.org/money/bennett-r-lawson/data.csv", timeout=60)
p = os.path.join(WS, "raw/chicagopolitics/cp_lawson_topdonors.csv")
open(p, "wb").write(r.content)
meta["M-A-CP-CSV"] = {"file": "raw/chicagopolitics/cp_lawson_topdonors.csv", "sha": sha(p),
                      "rows": sum(1 for l in open(p) if l.strip() and not l.startswith("#")) - 1, "ts": now()}
print("CP-CSV", r.status_code, len(r.content))

# chicagopolitics html
r = s.get("https://www.chicagopolitics.org/money/bennett-r-lawson", timeout=60)
p = os.path.join(WS, "raw/chicagopolitics/cp_lawson_page.html")
open(p, "wb").write(r.content)
meta["M-A-CP-HTML"] = {"file": "raw/chicagopolitics/cp_lawson_page.html", "sha": sha(p), "rows": 1, "ts": now()}
print("CP-HTML", r.status_code, len(r.content))

json.dump(meta, open(os.path.join(WS, "work/capture_meta.json"), "w"), indent=1)
print("captures:", len(meta))
