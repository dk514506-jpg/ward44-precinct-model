import json, csv, os, re
WS = "/home/greenknight/ward44-model/dossier-2e/dossier-work/a-census"
census = json.load(open(os.path.join(WS, "work/census.json")))
TOKENS = ["developer","real estate","property management","landlord","reit","holdings",
          "construction","builder","apartments","properties"]
def has_tok(s):
    t=(s or "").lower()
    return any(tok in t for tok in TOKENS)
def is_org(name):
    n=name.strip()
    if re.search(r'\b(LLC|L\.L\.C|Inc|Corp|Corporation|Co\.|Company|Partnership|L\.P|LP|Trust|PAC|Fund|Group|Association|Committee|LLP|Ltd|Bank|Hospital|University|Real Estate|Properties|Development|Management|Builders|Construction|Holdings|Apartments)\b', n, re.I):
        return True
    return ("," not in n)

flagged=[c for c in census if c["real_estate_flag"]=="Y"]
# key by (donor, entity, variant, entity_type)
ent={}
def add(donor, entity, variant, etype, c):
    k=(donor, entity, variant, etype)
    if k not in ent:
        ent[k]={"donor":donor,"entity":entity,"variant":variant,"entity_type":etype,
                "evidence_ref":c["evidence_ref"],"evidence_period":c["report_period"],
                "occ":1,"all_refs":[c["evidence_ref"]]}
    else:
        ent[k]["occ"]+=1
        ent[k]["all_refs"].append(c["evidence_ref"])

NON_ORG = {"", "self", "not employed", "retired", "none", "n/a", "na", "unemployed", "homemaker", "student"}
def real_employer(e):
    return bool(e) and e.strip().lower() not in NON_ORG and len(e.strip()) > 1

for c in flagged:
    if c["source_kind"]=="LOBBYIST-GIFT":
        add(c["donor"], c["donor"], c["donor"], "LOBBYIST", c)
        continue
    if is_org(c["donor"]):
        add(c["donor"], c["donor"], c["donor"], "ORGANIZATION", c)
        if real_employer(c["employer"]):
            add(c["donor"], c["employer"], c["employer"], "EMPLOYER", c)
    else:
        # individual: record the person and the recorded employer entity (join surface)
        if real_employer(c["employer"]):
            add(c["donor"], c["employer"], c["employer"], "EMPLOYER", c)
        add(c["donor"], c["donor"], c["donor"], "PERSON", c)

rows=[]
rid=0
for k in sorted(ent, key=lambda x:(x[0],x[1])):
    e=ent[k]; rid+=1
    rows.append({"roster_id":f"R{rid:04d}","donor":e["donor"],"entity":e["entity"],"variant":e["variant"],
                 "entity_type":e["entity_type"],"resolution_status":"CONFIRMED",
                 "evidence_ref":e["evidence_ref"],"evidence_period":e["evidence_period"],
                 "occurrences":e["occ"],
                 "notes":("distinct filing lines: "+", ".join(sorted(set(e["all_refs"]))[:4]) if e["occ"]>1 else "")})

# explicit principal-named resolution rows
def find_rows(pat):
    return [c for c in census if re.search(pat, (c["donor"]+" "+c["employer"]).upper())]
peak_rows=[c for c in census if c["donor"].strip().upper()=="PEAK PROPERTIES"]
peak_ev=peak_rows[0]["evidence_ref"] if peak_rows else ""
rid+=1
rows.append({"roster_id":f"R{rid:04d}","donor":"Peak","entity":"Peak Properties","variant":"Peak Properties",
             "entity_type":"ORGANIZATION","resolution_status":"CONFIRMED","evidence_ref":peak_ev,
             "evidence_period":peak_rows[0]["report_period"] if peak_rows else "",
             "occurrences":len(peak_rows),
             "notes":"PRINCIPAL-NAMED. Exact donor string 'Peak Properties' present; only 'Peak' entity observed in census. CONFIRMED (donor row exists)."})
rid+=1
rows.append({"roster_id":f"R{rid:04d}","donor":"JBJ Properties","entity":"JBJ Properties","variant":"see jbj-resolution-trail.md",
             "entity_type":"ORGANIZATION","resolution_status":"ABSENT-DECLARED",
             "evidence_ref":"work/jbj-resolution-trail.md","evidence_period":"query date 2026-11-24",
             "occurrences":0,
             "notes":"PRINCIPAL-NAMED. No exact 'JBJ' string in any queried source. Near-miss 'BJB Properties, Inc.' (Q3 2024 $2,000) and employer 'JAB Real Estate' exist but are DIFFERENT exact strings — NOT attributed."})

cols=["roster_id","donor","entity","variant","entity_type","resolution_status","evidence_ref","evidence_period","occurrences","notes"]
out=os.path.join(WS,"tables/donor_entity_roster.csv")
with open(out,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader()
    for r in rows: w.writerow(r)

# coverage check: every flagged census row's donor string has a roster row
rdonors={r["donor"] for r in rows}
missing=[c["donor"] for c in flagged if c["donor"] not in rdonors]
print("roster rows:", len(rows), "distinct donors:", len(rdonors))
print("flagged census rows:", len(flagged), "uncovered donor strings:", len(set(missing)))
print("entity types:", __import__("collections").Counter(r["entity_type"] for r in rows))
print("resolution:", __import__("collections").Counter(r["resolution_status"] for r in rows))
json.dump(rows, open(os.path.join(WS,"work/roster.json"),"w"), indent=1)
