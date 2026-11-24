import requests, re, sys
from bs4 import BeautifulSoup

BASE = "https://www.elections.il.gov/CampaignDisclosure/"
s = requests.Session()
s.headers.update({"User-Agent": "Mozilla/5.0 (compatible; research-fetch/1.0)"})

def hidden(soup):
    d = {}
    for inp in soup.find_all("input", {"type": "hidden"}):
        n = inp.get("name")
        if n:
            d[n] = inp.get("value", "")
    return d

def get(url):
    r = s.get(url, timeout=40)
    return r, BeautifulSoup(r.text, "html.parser")

# 1. committee search
r, soup = get(BASE + "CommitteeSearch.aspx")
print("GET committee search", r.status_code, len(r.text))
data = hidden(soup)
# find form controls
for sel in soup.find_all("select"):
    n = sel.get("name")
    opts = [(o.get("value"), o.text.strip()) for o in sel.find_all("option")][:8]
    print("SELECT", n, opts)
for inp in soup.find_all("input"):
    t = inp.get("type")
    if t in ("submit", "text"):
        print("INPUT", t, inp.get("name"), inp.get("id"))

data["ctl00$ContentPlaceHolder1$txtName"] = "Lawson"
data["ctl00$ContentPlaceHolder1$ddlNameSearchType"] = "Contains"
# try to submit
btn = None
for inp in soup.find_all("input", {"type": "submit"}):
    if "Search" in (inp.get("value") or ""):
        btn = inp.get("name")
print("submit button:", btn)
if btn:
    data[btn] = "Search"
r2 = s.post(BASE + "CommitteeSearch.aspx", data=data, timeout=40)
print("POST search", r2.status_code, len(r2.text))
soup2 = BeautifulSoup(r2.text, "html.parser")
# print links containing CommitteeDetail
for a in soup2.find_all("a", href=True):
    if "ommittee" in a["href"] and ("Detail" in a["href"] or "View" in a["href"]):
        print("LINK", a["href"], "|", a.text.strip()[:60])
# fallback: dump visible text around 'Lawson'
txt = soup2.get_text(" ", strip=True)
for m in re.finditer(r".{80}Lawson.{120}", txt):
    print("TXT:", m.group(0))
