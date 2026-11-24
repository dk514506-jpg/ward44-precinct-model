import requests, re
from bs4 import BeautifulSoup

BASE = "https://www.elections.il.gov/CampaignDisclosure/"
s = requests.Session()
s.headers.update({"User-Agent": "Mozilla/5.0 (compatible; research-fetch/1.0)"})
url = BASE + "CommitteeDetail.aspx?ID=CBQsNdpXiSctqlX4ItDoug%3d%3d"

r = s.get(url, timeout=40)
soup = BeautifulSoup(r.text, "html.parser")

def hidden(soup):
    d = {}
    for inp in soup.find_all("input", {"type": "hidden"}):
        if inp.get("name"):
            d[inp.get("name")] = inp.get("value", "")
    return d

data = hidden(soup)
tgt = "ctl00$ContentPlaceHolder1$gvFiledDocs$ctl08$pnlLeft_phPagerTemplate_gvFiledDocs_PageSize"
data["__EVENTTARGET"] = tgt
data["__EVENTARGUMENT"] = ""
data[tgt] = "32767"
r2 = s.post(url, data=data, timeout=60)
print("POST all", r2.status_code, len(r2.text))
soup2 = BeautifulSoup(r2.text, "html.parser")

# find the grid table containing 'Report Type'
rows_out = []
for tbl in soup2.find_all("table"):
    hdr = tbl.get_text(" ", strip=True)[:40]
    if "Report Type" in tbl.get_text(" ", strip=True):
        for tr in tbl.find_all("tr"):
            cells = tr.find_all(["td", "th"])
            if not cells:
                continue
            vals = [c.get_text(" ", strip=True) for c in cells]
            link = ""
            a = tr.find("a", href=True)
            if a:
                link = a["href"]
            rows_out.append((vals, link))
        break
print("ROWS:", len(rows_out))
for v, l in rows_out:
    print(v, "|", l)
