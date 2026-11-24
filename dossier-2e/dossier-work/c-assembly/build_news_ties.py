#!/usr/bin/env python3
# Seat C G4 output — donor_news_ties.csv.
# One row per verified news tie. Precinct is keyed ONLY where the frozen ward-44 slice
# locates the development address; otherwise the row says so explicitly. A tie is flagged
# whether the development address coincides with a matched donor PIN.
import json, csv, collections

BASE="/home/greenknight/ward44-model/dossier-2e/dossier-work/c-assembly"
SLC="/home/greenknight/ward44-model/dossier-2e/slices/slice-b-parcel-addresses.csv"
PARCELS="/home/greenknight/ward44-model/tables/w44_parcels_stage8.csv"
HITS="/home/greenknight/ward44-model/dossier-2e/dossier-work/b-crossmatch/donor_property_hits.csv"

res=json.load(open(f"{BASE}/news-verification.json"))

# development address fragments to probe the frozen slice
DEV_ADDR = {
 "T001":"3108 N MILWAUKEE","T002":"3108 N MILWAUKEE","T003":"3100 N MILWAUKEE",
 "T004":"",            # merger story, no single address
 "T005":"4525 N KENMORE","T006":"3121 N SHERIDAN",
 "T007":"3611 N HALSTED","T008":"3611 N HALSTED","T009":"3611 N HALSTED",
 "T010":"1740 W NORTH SHORE","T011":"5035 N SHERIDAN","T012":"1710 W LUNT",
 "T013":"244 E PEARSON",  # portfolio; 6 addresses, probe first
 "T014":"",            # Astor House, Rogers Park (address not in fragment set)
 "T015":"3838 N BROADWAY","T016":"3838 N BROADWAY",
}

pm=collections.defaultdict(set)
for r in csv.DictReader(open(PARCELS)):
    pm[r["pin10"]].add(r["ward_precinct"])

loc=collections.defaultdict(lambda: {"pins":set(),"precincts":set()})
for row in csv.DictReader(open(SLC)):
    pa=(row.get("prop_address_full") or "").upper()
    for tid,frag in DEV_ADDR.items():
        if frag and frag in pa:
            loc[tid]["pins"].add(row["pin10"])
            loc[tid]["precincts"].update(pm.get(row["pin10"],{"NOT-IN-PARCELS"}))

hitpins={r["pin10"] for r in csv.DictReader(open(HITS))}
hitaddrs={r["property_address"].upper() for r in csv.DictReader(open(HITS)) if r["property_address"]}

cols=["tie_id","roster_id","roster_entity","development_name","publication","publication_date",
      "url","verbatim_sentence","verification_status","http_code","fetch_note",
      "dev_precinct_key","dev_pin10s","coincides_with_matched_donor_pin","raw_fetch_sha256"]
out=[]
for r in res:
    tid=r["tie_id"]
    l=loc.get(tid,{"pins":set(),"precincts":set()})
    prec = ";".join(sorted(l["precincts"])) if l["precincts"] else "NOT-LOCATED-IN-WARD44-SLICE"
    pins = ";".join(sorted(l["pins"])) if l["pins"] else ""
    coin = "YES" if (l["pins"] & hitpins) else ("NO" if l["pins"] else "NA-OUTSIDE-SLICE")
    if r["status"]=="VERIFIED":
        note=(f"2xx and verbatim sentence present in fetched text "
              f"({r['bytes']} bytes fetched; sha of the fetched file recorded).")
    else:
        note=(f"403 Cloudflare managed challenge (cf-mitigated: challenge) on 5 retries; "
              f"transcript in news-raw/. Per charge A5 this tie is UNVERIFIED-RESOLUTION "
              f"and is rendered ONLY in the tier-2 appendix, never as fact.")
    out.append(dict(tie_id=tid,roster_id=r["roster_id"],roster_entity=r["entity"],
        development_name=r["development"],publication=r["publication"],publication_date=r["pub_date"],
        url=r["url"],verbatim_sentence=r["verbatim"],verification_status=r["status"],
        http_code=r["http"],fetch_note=note,dev_precinct_key=prec,dev_pin10s=pins,
        coincides_with_matched_donor_pin=coin,raw_fetch_sha256=r["sha256"]))

with open(f"{BASE}/donor_news_ties.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); w.writerows(out)

print(f"wrote {len(out)} news ties")
for o in out:
    print(o["tie_id"],o["roster_entity"],o["verification_status"],o["dev_precinct_key"],o["coincides_with_matched_donor_pin"])
