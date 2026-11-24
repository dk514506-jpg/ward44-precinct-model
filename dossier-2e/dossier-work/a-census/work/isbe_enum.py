import requests, re, json
from bs4 import BeautifulSoup

BASE = "https://www.elections.il.gov/CampaignDisclosure/"
CID = "CBQsNdpXiSctqlX4ItDoug%3d%3d"
s = requests.Session()
s.headers.update({"User-Agent": "Mozilla/5.0 (compatible; research-fetch/1.0)"})
url = BASE + "CommitteeDetail.aspx?ID=" + CID

def hidden(soup):
    return {i.get("name"): i.get("value", "") for i in soup.find_all("input", {"type": "hidden"}) if i.get("name")}

r = s.get(url, timeout=40)
soup = BeautifulSoup(r.text, "html.parser")
data = hidden(soup)
tgt = "ctl00$ContentPlaceHolder1$gvFiledDocs$ctl08$pnlLeft_phPagerTemplate_gvFiledDocs_PageSize"
data["__EVENTTARGET"] = tgt
data["__EVENTARGUMENT"] = ""
data[tgt] = "32767"
r2 = s.post(url, data=data, timeout=90)
soup2 = BeautifulSoup(r2.text, "html.parser")
rows = []
for tbl in soup2.find_all("table"):
    if "Report Type" not in tbl.get_text(" ", strip=True):
        continue
    for tr in tbl.find_all("tr"):
        cells = tr.find_all("td")
        if len(cells) < 4:
            continue
        vals = [c.get_text(" ", strip=True) for c in cells]
        link = ""
        a = tr.find("a", href=True)
        if a:
            link = a["href"]
        rows.append({"rtype": vals[0], "period": vals[1], "filed": vals[2], "pages": vals[3], "link": link})
    break
d2 = [x for x in rows if x["rtype"].upper().startswith("D-2")]
print("TOTAL ROWS", len(rows), "D2 ROWS", len(d2))
for x in d2:
    print(x["period"], "|", x["filed"], "|", x["link"])
# doctype check across first two D2
for x in d2[:2]:
    idv = x["link"].split("id=")[1]
    pr = s.get(BASE + "D2Quarterly.aspx?id=" + idv, timeout=40)
    m = re.search(r"CDPDFViewer\.aspx\?FiledDocID=([^&]+)&DocType=([^\"']+)", pr.text)
    print("DOCTYPE", x["period"], "->", m.group(0) if m else "NONE")
with open("/home/greenknight/ward44-model/dossier-2e/dossier-work/a-census/work/d2_reports.json", "w") as f:
    json.dump(d2, f, indent=1)
print("saved", len(d2))
