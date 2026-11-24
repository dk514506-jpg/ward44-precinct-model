import requests, csv, os, hashlib, re, json, datetime
from bs4 import BeautifulSoup
WS="/home/greenknight/ward44-model/dossier-2e/dossier-work/a-census"
BASE="https://www.elections.il.gov/CampaignDisclosure/"
s=requests.Session(); s.headers.update({"User-Agent":"Mozilla/5.0 (compatible; research-fetch/1.0)"})
now=lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
def sha(p):
    h=hashlib.sha256(); h.update(open(p,"rb").read()); return h.hexdigest()

links=[
("LLQwR%2bYtPUu5puBIfb9HNw%3d%3d","11/19/2026"),
("bRLbyLND7Rd0wEwmH0HyrA%3d%3d","11/12/2026"),
("bRLbyLND7RdVDwW8squFyw%3d%3d","10/29/2026"),
("3JXZsvtIYnyxoHHYWt2O5g%3d%3d","10/26/2026"),
("hlDCrs0%2bvQ%2fODEi1Va%2f9sA%3d%3d","10/20/2026"),
("hlDCrs0%2bvQ8W8kv9lWDi4g%3d%3d","10/19/2026"),
("A5gasTiGP3iiJmVqojSutg%3d%3d","10/15/2026"),
("AjgAqXETRkEASvpCN%2f2XWA%3d%3d","10/07/2026"),
("yjQzBcYIAdWcvM1FdZYvHA%3d%3d","10/05/2026"),
("74cDEvgMHr86xZlK0fjoaA%3d%3d","10/02/2026"),
]
os.makedirs(os.path.join(WS,"raw/isbe_a1q4"),exist_ok=True)

# 1) append planned manifest rows BEFORE captures
mp=os.path.join(WS,"source_manifest_a.csv")
rows=list(csv.DictReader(open(mp))); cols=list(rows[0].keys())
for i,(fid,filed) in enumerate(links,1):
    r={c:"" for c in cols}
    r.update({"source_id":f"M-A-A1Q4-{i:02d}","goal":"G1-CHECK","source_kind":"ISBE-A1-LIST",
      "endpoint_url":BASE+"A1List.aspx","query_or_id":f"FiledDocID={fid}","fields_selected":"A-1 contributed-by/address/amount/date/description",
      "capture_file":f"raw/isbe_a1q4/a1_{i:02d}_{filed.replace('/','-')}.html","status":"PLANNED",
      "notes":f"2026Q4 A-1 early report filed {filed} (no D-2 yet for period); delta cross-check"})
    rows.append(r)
with open(mp,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader()
    for r in rows: w.writerow(r)

# 2) capture + parse
allrows=[]
meta={}
for i,(fid,filed) in enumerate(links,1):
    u=BASE+f"A1List.aspx?FiledDocID={fid}&ContributionType=wOGh3QTPfKqV2YWjeRmjTeStk426RfVK&Archived=Gl5sibpnFrQ%3d"
    r=s.get(u,timeout=40)
    p=os.path.join(WS,"raw/isbe_a1q4",f"a1_{i:02d}_{filed.replace('/','-')}.html")
    open(p,"wb").write(r.content)
    meta[f"M-A-A1Q4-{i:02d}"]={"sha":sha(p),"file":os.path.relpath(p,WS),"ts":now()}
    soup=BeautifulSoup(r.text,"html.parser")
    # set pagesize all if select
    sel=soup.find("select")
    for tbl in soup.find_all("table"):
        if "Contributed By" not in tbl.get_text(): continue
        for tr in tbl.find_all("tr"):
            tds=tr.find_all("td")
            if len(tds)<5: continue
            name=tds[0].get_text(" ",strip=True)
            addr=tds[1].get_text(" ",strip=True)
            amtcell=tds[2].get_text(" ",strip=True)
            desc=tds[4].get_text(" ",strip=True)
            am=re.search(r'\$([\d,]+\.\d{2})',amtcell); dm=re.search(r'\d{1,2}/\d{1,2}/\d{4}',amtcell)
            if name and am:
                allrows.append({"filing":filed,"name":name,"address":addr,"amount":float(am.group(1).replace(',','')),
                                "date":dm.group(0) if dm else "","description":desc})
        break
tot=sum(x["amount"] for x in allrows)
print("A1Q4 rows:",len(allrows),"sum:",round(tot,2))
from collections import Counter
print(Counter(x["description"] for x in allrows))
for x in allrows: print(" ",x["filing"],"|",x["name"],"|",x["amount"],"|",x["description"])
json.dump({"rows":allrows,"sum":tot,"meta":meta},open(os.path.join(WS,"work/a1q4.json"),"w"),indent=1)
