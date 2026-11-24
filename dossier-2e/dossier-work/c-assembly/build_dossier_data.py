#!/usr/bin/env python3
# Seat C G5 — build the facts-only tables that the dossier renders from.
# Every value is pulled from the gated Seat A / Seat B artifacts; nothing is typed from memory.
import csv, collections, json, os

BASE = "/home/greenknight/ward44-model/dossier-2e/dossier-work"
CENSUS = f"{BASE}/a-census/tables/donor_census.csv"
ROSTER = f"{BASE}/a-census/tables/donor_entity_roster.csv"
HITS   = f"{BASE}/b-crossmatch/donor_property_hits.csv"
TIER2  = f"{BASE}/b-crossmatch/donor_tier2_unverified.csv"
HIST   = f"{BASE}/b-crossmatch/matched_pin_history_context.csv"
PARCELS= "/home/greenknight/ward44-model/tables/w44_parcels_stage8.csv"
PREC   = "/home/greenknight/ward44-model/tables/w44_precinct_master.csv"
OUT    = "/home/greenknight/ward44-model/dossier-2e/dossier-work/c-assembly"

hits = list(csv.DictReader(open(HITS)))
roster = list(csv.DictReader(open(ROSTER)))
census = list(csv.DictReader(open(CENSUS)))
tier2 = list(csv.DictReader(open(TIER2)))
hist = list(csv.DictReader(open(HIST)))
prec = {r["ward_precinct"]: r for r in csv.DictReader(open(PREC))}

ENTITIES = ["DLG Management","Peak Properties","GB Property Management","Jennifer Koehler","John Borovicka"]
# roster_id -> entity
rid_of = {e: sorted({r["roster_id"] for r in hits if r["roster_entity"]==e})[0] for e in ENTITIES}

# --- donations: census rows whose donor or employer equals the entity, or the entity's donor person ---
# For EMPLOYER entities (DLG, GB) the donation is the person's; label the link.
donations = collections.defaultdict(list)
ENTITY_DONOR = {
 "DLG Management": ("Gassman, David", None),
 "Peak Properties": ("Peak Properties", None),
 "GB Property Management": ("Berkowitz, Greg", None),
 "Jennifer Koehler": ("Jennifer Koehler", None),
 "John Borovicka": ("John Borovicka", None),
 "BJB Properties, Inc.": ("BJB Properties, Inc.", None),
}
for e,(donor,_) in ENTITY_DONOR.items():
    for c in census:
        if c["donor"].strip().lower()==donor.lower():
            donations[e].append(c)

def money(x):
    try: return float(x)
    except: return 0.0

# --- property blocks per entity ---
def blocks(e):
    sub=[r for r in hits if r["roster_entity"]==e]
    g=collections.defaultdict(list)
    for r in sub: g[(r["pin10"],r["ward_precinct"],r["property_address"])].append(r)
    out=[]
    for (pin,pr,addr),rs in sorted(g.items()):
        yrs=sorted({int(r["year"]) for r in rs if r["year"].strip()})
        out.append(dict(pin10=pin,precinct=pr,address=addr,n=len(rs),
                        year_min=yrs[0] if yrs else None, year_max=yrs[-1] if yrs else None,
                        n_years=len(yrs), slices=sorted({r["source_slice"] for r in rs}),
                        provenance=sorted({r["provenance_label"] for r in rs}),
                        rows=rs))
    return out

summary={"entities":{}}
for e in ENTITIES:
    d=donations[e]
    summary["entities"][e]=dict(
        roster_id=rid_of[e],
        donation_rows=[{k:r[k] for k in ("census_id","donor","employer","occupation","amount","date","report_period","source_kind","evidence_ref")} for r in d],
        donation_total=round(sum(money(r["amount"]) for r in d),2),
        donation_n=len(d),
        property_blocks=[{k:v for k,v in b.items() if k!="rows"} for b in blocks(e)],
        hit_rows=len([r for r in hits if r["roster_entity"]==e]),
    )
summary["bjb"]=dict(
    roster_id="R0003",
    donation_rows=[{k:r[k] for k in ("census_id","donor","amount","date","report_period","source_kind","evidence_ref")} for r in donations["BJB Properties, Inc."]],
    donation_total=round(sum(money(r["amount"]) for r in donations["BJB Properties, Inc."]),2),
    hit_rows=len([r for r in hits if r["roster_entity"]=="BJB Properties, Inc."]),
)
json.dump(summary, open(f"{OUT}/dossier-data.json","w"), indent=1)
print(json.dumps({e:{"donations":summary["entities"][e]["donation_n"],"total":summary["entities"][e]["donation_total"],
                     "hits":summary["entities"][e]["hit_rows"],"blocks":len(summary["entities"][e]["property_blocks"])} for e in ENTITIES}, indent=1))
print("BJB:",summary["bjb"])
print("written:",f"{OUT}/dossier-data.json")
