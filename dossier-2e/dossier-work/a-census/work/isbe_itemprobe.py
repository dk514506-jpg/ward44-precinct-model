import requests, re
from bs4 import BeautifulSoup

BASE = "https://www.elections.il.gov/CampaignDisclosure/"
s = requests.Session()
s.headers.update({"User-Agent": "Mozilla/5.0 (compatible; research-fetch/1.0)"})
url = BASE + "ItemizedContributions.aspx?FiledDocID=A5gasTiGP3iI3QY788pVfA%3d%3d&ContributionType=zE4UTaWYkl1RdymXPLZxQwzsAP9P4ghkZA2i6IaESd1kUdPzCJLwaPqANp%2f5Rc0Imd73yqYn8DQ%3d"
r = s.get(url, timeout=40)
print("GET itemized", r.status_code, len(r.text))
soup = BeautifulSoup(r.text, "html.parser")
print("--- text first 1200 ---")
print(soup.get_text("\n", strip=True)[:1200])
print("--- tables ---", len(soup.find_all("table")))
for i,tbl in enumerate(soup.find_all("table")):
    t=tbl.get_text(" ", strip=True)
    if len(t) > 30:
        print("TBL",i,"len",len(t),":",t[:300])
print("--- selects ---")
for sel in soup.find_all("select"):
    print("SELECT", sel.get("name"), [(o.get("value"), o.text.strip()) for o in sel.find_all("option")][:6])
print("--- export links ---")
for a in soup.find_all("a", href=True):
    if any(k in a["href"].lower() for k in ("export","csv","excel","download","print")):
        print(a["href"], "|", a.text.strip()[:40])
