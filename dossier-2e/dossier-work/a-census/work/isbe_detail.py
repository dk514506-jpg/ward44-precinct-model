import requests, re
from bs4 import BeautifulSoup

BASE = "https://www.elections.il.gov/CampaignDisclosure/"
s = requests.Session()
s.headers.update({"User-Agent": "Mozilla/5.0 (compatible; research-fetch/1.0)"})

url = BASE + "CommitteeDetail.aspx?ID=CBQsNdpXiSctqlX4ItDoug%3d%3d"
r = s.get(url, timeout=40)
print("GET detail", r.status_code, len(r.text))
soup = BeautifulSoup(r.text, "html.parser")
txt = soup.get_text(" ", strip=True)
print("--- text (first 1500) ---")
print(txt[:1500])
print("--- links ---")
for a in soup.find_all("a", href=True):
    h = a["href"]
    if any(k in h for k in ("Report", "Contribution", "D2", "D-2", "Receipt", "Detail", "Expenditure")):
        print(h, "|", a.text.strip()[:60])
print("--- selects/inputs ---")
for sel in soup.find_all("select"):
    print("SELECT", sel.get("name"), [(o.get("value"), o.text.strip()) for o in sel.find_all("option")][:12])
for inp in soup.find_all("input"):
    if inp.get("type") in ("submit","text","hidden") and inp.get("name"):
        v = inp.get("value","")
        print("INPUT", inp.get("type"), inp.get("name"), (v[:30] if inp.get("type")=="hidden" else v))
