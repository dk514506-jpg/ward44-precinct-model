#!/usr/bin/env python3
# Seat C — traceability spot-check (charge A6: every fact traces to a table row).
# Picks 5 facts asserted in the dossier and resolves each to its source artifact.
import csv

BASE="/home/greenknight/ward44-model/dossier-2e/dossier-work"
hits=list(csv.DictReader(open(f"{BASE}/b-crossmatch/donor_property_hits.csv")))
census=list(csv.DictReader(open(f"{BASE}/a-census/tables/donor_census.csv")))
news=list(csv.DictReader(open(f"{BASE}/c-assembly/donor_news_ties.csv")))
hist=list(csv.DictReader(open(f"{BASE}/b-crossmatch/matched_pin_history_context.csv")))

checks=[]

# Fact 1: DLG 720 W Buckingham, precinct 44005
r=[x for x in hits if x["roster_entity"]=="DLG Management" and x["pin10"]=="1421308036"][0]
checks.append(("DLG 720 W Buckingham -> PIN 1421308036, prec 44005",
               r["property_address"]=="720 W BUCKINGHAM PL" and r["ward_precinct"]=="44005"))

# Fact 2: Peak donation $500 on 12/15/2022, census C0218
c=[x for x in census if x["census_id"]=="C0218"][0]
checks.append(("Peak donation C0218 $500 12/15/2022",
               c["amount"]=="500.00" and c["date"]=="12/15/2022" and c["donor"]=="Peak Properties"))

# Fact 3: Borovicka is SELLER on 2016 warranty deed, $557,500
b=[x for x in hits if x["roster_entity"]=="John Borovicka" and x["source_slice"]=="SLICE-A"][0]
checks.append(("Borovicka SLICE-A seller_name, $557500",
               "seller_name" in b["match_field"] and b["amount"]=="557500"))

# Fact 4: BJB has zero hits
checks.append(("BJB Properties, Inc. zero hits",
               len([x for x in hits if x["roster_entity"]=="BJB Properties, Inc."])==0))

# Fact 5: BJB donation $2000 on 7/17/2024
bj=[x for x in census if x["donor"]=="BJB Properties, Inc."][0]
checks.append(("BJB donation $2000 7/17/2024",
               bj["amount"]=="2000.00" and bj["date"]=="7/17/2024"))

# Fact 6: DLG historical mortgage $2,100,000 on 1421308036
hm=[x for x in hist if x["roster_entity"]=="DLG Management" and x["pin10"]=="1421308036"][0]
checks.append(("DLG historical MORTGAGE $2,100,000",
               hm["document_type"]=="MORTGAGE" and hm["consideration_amount"]=="2100000"))

# Fact 7: 15 verified news ties, 1 unverified
v=len([x for x in news if x["verification_status"]=="VERIFIED"])
u=len([x for x in news if x["verification_status"]!="VERIFIED"])
checks.append(("news: 15 VERIFIED + 1 UNVERIFIED", v==15 and u==1))

ok=0
for label,res in checks:
    print(("PASS " if res else "FAIL ")+label)
    ok+=res
print(f"\n{ok}/{len(checks)} facts trace to source rows")
