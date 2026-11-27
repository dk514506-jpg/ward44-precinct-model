import csv
import hashlib
import json
import os
import sys
import time
import urllib.parse
import urllib.request

HOST = "https://api.chicityclerkelms.chicago.gov"
STAGE = os.path.dirname(os.path.abspath(__file__))
SAMPLES = os.path.join(STAGE, "samples")
CHUNKLOG = os.path.join(STAGE, "chunk-log.csv")
SEL = ("recordNumber,fileYear,status,subStatus,filingSponsor,filingSponsorId,"
       "introductionDate,finalActionDate,shortTitle,title,matterCategory,"
       "controllingBody,type,legacyRecordNumber,filingOffice")
MAX_RETRIES = 2

TUNNEY_ID = "F4014176-F888-EC11-8D20-001DD804FD38"
LAWSON_ID = "1628D550-6CF3-ED11-A7C6-001DD804FC2B"


def build_url(flt, skip):
    q = urllib.parse.urlencode({"top": 500, "skip": skip, "$select": SEL, "filter": flt})
    return HOST + "/matter?" + q


def fetch(url, purpose, slug, skip):
    attempts = 0
    while attempts <= MAX_RETRIES:
        attempts += 1
        try:
            req = urllib.request.Request(url, headers={
                "Accept": "application/json", "User-Agent": "z3-capture/1.0"})
            with urllib.request.urlopen(req, timeout=90) as r:
                data = r.read()
                code = r.status
            os.makedirs(SAMPLES, exist_ok=True)
            path = os.path.join(SAMPLES, "%s_p%d.json" % (slug, skip // 500 + 1))
            with open(path, "wb") as f:
                f.write(data)
            sha = hashlib.sha256(data).hexdigest()
            row = {"url": url, "purpose": purpose, "status": "FETCHED",
                   "bytes": len(data), "sha256_of_saved_sample": sha}
            with open(CHUNKLOG, "a", newline="") as f:
                csv.DictWriter(f, fieldnames=list(row)).writerow(row)
            return {"ok": True, "attempts": attempts, "bytes": len(data),
                    "sha": sha, "path": path, "data": data}
        except Exception as e:
            with open(CHUNKLOG, "a", newline="") as f:
                csv.DictWriter(f, fieldnames=list(row)).writerow(
                    {"url": url, "purpose": purpose + " RETRY-%d" % attempts,
                     "status": "RETRY-ERROR", "bytes": 0,
                     "sha256_of_saved_sample": "EMPTY:fetch-error:" + type(e).__name__})
            time.sleep(1)
    return {"ok": False, "attempts": attempts}


JOBS = [
    {"slug": "tunney_sponsor", "purpose": "Z3-TUNNEY-SPONSOR-MEMBERSHIP-p1",
     "flt": "sponsors/any(s: s/sponsorName eq 'Tunney, Thomas') and introductionDate ge 2003-01-01T00:00:00Z and introductionDate le 2023-05-15T23:59:59Z"},
    {"slug": "lawson_filing", "purpose": "Z3-LAWSON-FILING-SPONSOR-p1",
     "flt": "filingSponsorId eq '%s' and introductionDate ge 2023-05-23T00:00:00Z and introductionDate le 2026-12-31T23:59:59Z" % LAWSON_ID},
    {"slug": "tunney_filing", "purpose": "Z3-TUNNEY-FILING-SPONSOR-p1",
     "flt": "filingSponsorId eq '%s' and introductionDate ge 2003-01-01T00:00:00Z and introductionDate le 2023-05-15T23:59:59Z" % TUNNEY_ID},
]


def main():
    for job in JOBS:
        skip = 0
        count = None
        while True:
            url = build_url(job["flt"], skip)
            purpose = job["purpose"] if skip == 0 else job["purpose"] + "-p%d" % (skip // 500 + 1)
            res = fetch(url, purpose, job["slug"], skip)
            print(job["slug"], "skip", skip, "ok", res["ok"], "attempts", res["attempts"],
                  "bytes", res.get("bytes"), "sha", res.get("sha"))
            if not res["ok"]:
                break
            doc = json.loads(res["data"])
            count = doc["meta"]["count"]
            rows = len(doc["data"])
            print("   meta.count", count, "rows", rows)
            skip += 500
            if skip >= count:
                break


if __name__ == "__main__":
    main()
