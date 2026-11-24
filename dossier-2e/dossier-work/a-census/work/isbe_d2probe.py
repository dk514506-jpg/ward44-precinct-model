import requests, re
from bs4 import BeautifulSoup

BASE = "https://www.elections.il.gov/CampaignDisclosure/"
s = requests.Session()
s.headers.update({"User-Agent": "Mozilla/5.0 (compatible; research-fetch/1.0)"})
url = BASE + "D2Quarterly.aspx?id=A5gasTiGP3iI3QY788pVfA%3d%3d"
r = s.get(url, timeout=40)
print("GET D2", r.status_code, len(r.text))
soup = BeautifulSoup(r.text, "html.parser")
txt = soup.get_text("\n", strip=True)
print("--- first 2500 chars text ---")
print(txt[:2500])
print("--- links containing Schedule/Contribution/Report/A1/List ---")
seen=set()
for a in soup.find_all("a", href=True):
    h=a["href"]
    if any(k in h for k in ("Schedule","List","Contribution","A1","Report","Detail","Export","csv","Excel")) and h not in seen:
        seen.add(h); print(h, "|", a.text.strip()[:50])
print("--- forms/selects ---")
for sel in soup.find_all("select"):
    print("SELECT", sel.get("name"), [(o.get("value"), o.text.strip()) for o in sel.find_all("option")][:8])
for inp in soup.find_all("input"):
    if inp.get("type") in ("submit","text") and inp.get("name"):
        print("INPUT", inp.get("type"), inp.get("name"), inp.get("value"))
print("--- tables count ---", len(soup.find_all("table")))
for i,tbl in enumerate(soup.find_all("table")):
    t=tbl.get_text(" ", strip=True)[:120]
    if any(k in t for k in ("Contribution","Receipt","Name","Amount","Schedule","Total")):
        print("TBL",i,":",t)
