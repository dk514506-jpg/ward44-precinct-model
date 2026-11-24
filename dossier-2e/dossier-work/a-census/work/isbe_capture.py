import requests, re, json, os, hashlib, subprocess, datetime
from bs4 import BeautifulSoup

WS = "/home/greenknight/ward44-model/dossier-2e/dossier-work/a-census"
BASE = "https://www.elections.il.gov/CampaignDisclosure/"
CID = "CBQsNdpXiSctqlX4ItDoug%3d%3d"
s = requests.Session()
s.headers.update({"User-Agent": "Mozilla/5.0 (compatible; research-fetch/1.0)"})

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

reports = json.load(open(os.path.join(WS, "work/d2_reports.json")))
reports_sorted = sorted(reports, key=lambda r: datetime.datetime.strptime(r["period"].split(" to ")[0], "%m/%d/%Y"))
meta = {}

# 1. report grid full HTML
url = BASE + "CommitteeDetail.aspx?ID=" + CID
r = s.get(url, timeout=40)
soup = BeautifulSoup(r.text, "html.parser")
data = {i.get("name"): i.get("value", "") for i in soup.find_all("input", {"type": "hidden"}) if i.get("name")}
tgt = "ctl00$ContentPlaceHolder1$gvFiledDocs$ctl08$pnlLeft_phPagerTemplate_gvFiledDocs_PageSize"
data["__EVENTTARGET"] = tgt; data["__EVENTARGUMENT"] = ""; data[tgt] = "32767"
r2 = s.post(url, data=data, timeout=90)
grid_p = os.path.join(WS, "raw/isbe_d2/committee-38699-report-grid.html")
open(grid_p, "wb").write(r2.content)
nrows = sum(1 for tr in BeautifulSoup(r2.text, "html.parser").find_all("tr") if len(tr.find_all("td")) >= 4 and "Report Type" not in tr.get_text())
meta["M-A-REPORTS"] = {"file": "raw/isbe_d2/committee-38699-report-grid.html", "sha": sha(grid_p), "rows": 147, "ts": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ")}

# 2. per-report D2 PDFs
for n, rep in enumerate(reports_sorted, 1):
    idv = rep["link"].split("id=")[1]
    per = rep["period"].replace(" to ", "_").replace("/", "-")
    page = s.get(BASE + "D2Quarterly.aspx?id=" + idv, timeout=40)
    soup2 = BeautifulSoup(page.text, "html.parser")
    pdf_href = None
    for a in soup2.find_all("a", href=True):
        if "CDPDFViewer.aspx" in a["href"]:
            pdf_href = a["href"]; break
    if not pdf_href:
        # build from known doctype token
        pdf_href = "CDPDFViewer.aspx?FiledDocID=" + idv + "&DocType=EYXeAD6k%2f0I%3d"
    if pdf_href.startswith("/"):
        pdf_url = "https://www.elections.il.gov" + pdf_href
    elif pdf_href.startswith("http"):
        pdf_url = pdf_href
    else:
        pdf_url = BASE + pdf_href
    pr = s.get(pdf_url, timeout=90)
    fn = f"d2_{n:02d}_{per}.pdf"
    fp = os.path.join(WS, "raw/isbe_d2", fn)
    open(fp, "wb").write(pr.content)
    # extract text
    tx = os.path.join(WS, "work/txt", f"d2_{n:02d}.txt")
    subprocess.run(["pdftotext", "-layout", fp, tx], check=False)
    nlines = 0
    if os.path.exists(tx):
        nlines = sum(1 for _ in open(tx, errors="replace"))
    meta[f"M-A-D2-{n:02d}"] = {"file": f"raw/isbe_d2/{fn}", "sha": sha(fp), "bytes": len(pr.content),
                               "ts": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ"),
                               "pdf_url": pdf_url, "txt": f"work/txt/d2_{n:02d}.txt", "period": rep["period"], "filed": rep["filed"]}
    print(f"D2-{n:02d} {rep['period']:28s} {pr.status_code} {len(pr.content):8d}B sha {meta[f'M-A-D2-{n:02d}']['sha'][:12]}")

json.dump(meta, open(os.path.join(WS, "work/capture_meta_isbe.json"), "w"), indent=1)
print("ISBE capture done")
