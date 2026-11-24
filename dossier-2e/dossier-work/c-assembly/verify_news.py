#!/usr/bin/env python3
# Seat C G4 — independent verification of every news tie (charge A5).
# Fetch each URL, require 2xx, then require the verbatim sentence in the fetched text
# after unicode/whitespace normalization. Records the curl transcript to news-raw/.
import json, re, subprocess, unicodedata, sys, os, hashlib

BASE = "/home/greenknight/ward44-model/dossier-2e/dossier-work/c-assembly"
RAW = os.path.join(BASE, "news-raw")

CANDIDATES = [
 # tie_id, roster_id, entity, development, publication, pub_date, url, verbatim
 ("T001","R0074","Peak Properties","3108-3116 N Milwaukee Ave (Avondale, 34-unit)","Block Club Chicago","2019-05-14",
  "https://blockclubchicago.org/2019/05/14/tenants-protest-eviction-from-avondale-apartment-building-but-management-says-its-time-for-market-rates/",
  "But Mike Zucker, CEO of that company, Peak Properties, defended the move, saying the tenants are \u201cunder paying\u201d for rent."),
 ("T002","R0074","Peak Properties","3108-3116 N Milwaukee Ave (Avondale, 34-unit)","Block Club Chicago","2019-06-18",
  "https://blockclubchicago.org/2019/06/18/with-their-backs-against-the-wall-avondale-tenants-facing-eviction-sue-management/",
  "Mike Zucker, CEO of the property management company Peak Properties, one of the defendants named in the lawsuit, disputes the allegations."),
 ("T003","R0074","Peak Properties","3100 block N Milwaukee Ave (Milwaukee-Haussen Tenants Union)","Chicago Sun-Times","2019-04-22",
  "https://chicago.suntimes.com/news/2019/4/22/18623331/tenants-of-logan-square-building-organize-call-in-protest-against-landlords",
  "The building\u2019s landlords are Herb Linn, a real estate lawyer at Pedersen & Houpt, and Mike Zucker, chief executive of Peak Properties, a real estate management company."),
 ("T004","R0074","Peak Properties","Cross Street / Peak merger (9,000-unit portfolio)","The Real Deal Chicago","2026-03-03",
  "https://therealdeal.com/chicago/2026/03/03/cross-street-folds-peak-properties-into-residential-business/",
  "Peak, which manages more than 9,000 units across Chicago neighborhoods, will continue operating locally under its own name."),
 ("T005","R0074","Peak Properties","Stewart School Lofts, 4525 N Kenmore (Uptown, 64 units)","REBusinessOnline","2024-11-19",
  "https://rebusinessonline.com/peak-properties-completes-64-unit-residential-conversion-of-historic-school-in-chicago/",
  "CHICAGO \u2014 Peak Properties has added Stewart School Lofts in Chicago\u2019s Uptown neighborhood to its management portfolio."),
 ("T006","R0074","Peak Properties","3121 N Sheridan Rd (Lake View, 296 units)","Chicago YIMBY","2026-02-25",
  "https://chicagoyimby.com/2026/02/apartment-conversion-revealed-for-former-senior-living-in-lake-view.html",
  "The completed project will be managed by Peak Properties and leased by Cross Street."),
 ("T007","R0024","DLG Management","The Phoenix, 3611 N Halsted St (Lakeview, 188 units)","Block Club Chicago","2026-02-19",
  "https://blockclubchicago.org/2026/02/19/northalsted-apartment-project-with-188-units-heads-to-planning-commission/",
  "Chicago-based DLG Management is behind the proposal to build a 10-story mixed-use building with ground-floor retail and about 70 parking spaces."),
 ("T008","R0024","DLG Management","The Phoenix, 3611 N Halsted St (Lakeview, 188 units)","Block Club Chicago","2026-02-19",
  "https://blockclubchicago.org/2026/02/19/northalsted-apartment-project-with-188-units-heads-to-planning-commission/",
  "David Gassman, owner of DLG Management, is calling the apartment building The Phoenix, named after Phoenix Electrical Manufacturing, which was at the site until the building was demolished in 2024."),
 ("T009","R0024","DLG Management","The Phoenix, 3611 N Halsted St (Lakeview, 188 units)","Chicago Tribune","2026-02-19",
  "https://www.chicagotribune.com/2026/02/19/chicago-plan-commission-approves-lakeview-tower-and-hundreds-of-fulton-market-apartments/",
  "Builder DLG Development plans to create 188 units, including 38 affordable apartments, at 3611 N. Halsted St., and transform an adjacent alley into a public park."),
 ("T010","R0024","DLG Management","1740 W North Shore Ave (Rogers Park, DLG->Casey Capital sale)","Block Club Chicago","2024-08-15",
  "https://blockclubchicago.org/2024/08/15/rogers-park-tenants-forced-out-by-big-rent-hike-as-area-faces-affordability-crisis-its-heartbreaking/",
  "This spring, Bastin and her neighbors received a notice from building owner DLG Management that the complex had been purchased by Casey Capital, a real estate company founded in 2020."),
 ("T011","R0024","DLG Management","5035 N Sheridan Rd (Uptown, 77 units)","Block Club Chicago","2023-03-14",
  "https://blockclubchicago.org/2023/03/14/uptown-retail-building-to-be-replaced-with-77-apartments-ground-floor-commercial-space/",
  "Development firm DLG Management is behind the project."),
 ("T012","R0024","DLG Management","1710 W Lunt Ave (Rogers Park, scrapped 20-unit rezoning)","Block Club Chicago","2022-04-19",
  "https://blockclubchicago.org/2022/04/19/rogers-park-development-scrapped-after-developer-alderwoman-cant-agree-on-plan-to-coexist-with-hare-krishna-temple-next-door/",
  "Instead of building a 13-unit addition onto the apartment building at 1710 W. Lunt Ave., developer David Gassman will rehab the structure into eight units, Ald. Maria Hadden (49th) said in an email newsletter."),
 ("T013","R0003","BJB Properties, Inc.","Six-property Fannie Mae refinance (244 E Pearson, 1036 N Dearborn, 320 N Michigan, 1246 W Pratt, 11 W Division, 1939 N Lincoln)","Connect CRE","2025-02-21",
  "https://www.connectcre.com/stories/lument-provides-111m-to-refi-chicago-mf-portfolio/",
  "The transaction refinances existing bank debt for the sponsor BJB Properties, a Chicago-based owner-operator focused on long-term holds that currently owns and manages over 70 communities."),
 ("T014","R0003","BJB Properties, Inc.","Astor House, Rogers Park (SRO -> market-rate conversion)","The Chicago Reporter","2013-01",
  "https://www.chicagoreporter.com/door-closes-astor-house-activist-born/",
  "Astor House was sold to a new owner in October 2012, and its units are now offered as rentals by BJB Properties, a North Side realtor known for turning single-room occupancy hotels into upscale high-rises."),
 ("T015","R0003","BJB Properties, Inc.","Hotel Chateau, 3838 N Broadway (Uptown SRO gut-rehab)","Uptown Update","2013-04-23",
  "https://www.uptownupdate.com/2013/04/chateau-hotel-update.html",
  "Ald. Cappleman recently convened a meeting with the Dept. of Family & Support Services, BJB Properties (the manager of 3838 N. Broadway, Ltd), Catholic Charities, and other social services to assist with the coordination of moving the residents in the 45 remaining units to safer and affordable housing."),
 ("T016","R0003","BJB Properties, Inc.","Abbott Hotel and four other Lake View SRO renovations","Uptown Update","2013-02-04",
  "https://www.uptownupdate.com/2013/02/patch-30-day-lease-termination-notices.html",
  "Behind five of those SRO building renovations, including Lake View\u2019s Abbott Hotel, is BJB Properties LLC Principal Jamie Purcell."),
]

def norm(s):
    import html as _html
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = _html.unescape(_html.unescape(s))
    s = s.replace("\u2019","'").replace("\u2018","'").replace("\u201c",'"').replace("\u201d",'"')
    s = s.replace("\u2014","-").replace("\u2013","-").replace("\u00a0"," ")
    s = re.sub(r"\s+([,.;:])", r"\1", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()

import time
UAS = [
 "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
 "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
]

def fetch(url, path, hdr, attempt_ua=0):
    code = subprocess.run(
        ["curl","-sSL","-m","60","-A",UAS[attempt_ua % len(UAS)],
         "-H","Accept-Language: en-US,en;q=0.9",
         "-o", path, "-w","%{http_code}","-D",hdr, url],
        capture_output=True, text=True).stdout.strip()
    body = open(path, encoding="utf-8", errors="replace").read() if os.path.exists(path) else ""
    return code, body

results = []
for (tid, rid, ent, dev, pub, date, url, sent) in CANDIDATES:
    slug = re.sub(r"[^a-zA-Z0-9]+","-", tid+" "+url)[:90]
    path = os.path.join(RAW, slug + ".html")
    hdr = os.path.join(RAW, slug + ".headers.txt")
    # Retry ladder for 429/403/5xx: 0,8,20,45 s backoff, rotating UA.
    delays = [0, 8, 20, 45, 90]
    code, body = "", ""
    for i, d in enumerate(delays):
        if d:
            time.sleep(d)
        code, body = fetch(url, path, hdr, i)
        if code.startswith("2") and len(body) > 5000:
            break
        print(f"   {tid} attempt {i+1} http={code} bytes={len(body)} -- retrying")
    ok_code = code.startswith("2")
    present = norm(sent) in norm(body) if body else False
    status = "VERIFIED" if (ok_code and present) else ("UNVERIFIED-RESOLUTION" if not ok_code else "SENTENCE-NOT-FOUND")
    results.append(dict(tie_id=tid, roster_id=rid, entity=ent, development=dev, publication=pub,
                        pub_date=date, url=url, verbatim=sent, http=code, bytes=len(body),
                        sentence_present=present, status=status, raw=os.path.relpath(path, BASE),
                        sha256=hashlib.sha256(open(path,'rb').read()).hexdigest() if os.path.exists(path) else ""))
    print(f"{tid} {code} present={present} bytes={len(body)} {ent} -> {status}")
    time.sleep(3)

json.dump(results, open(os.path.join(BASE,"news-verification.json"),"w"), indent=1)
print("\nSUMMARY:", {s:sum(1 for r in results if r['status']==s) for s in set(r['status'] for r in results)})
