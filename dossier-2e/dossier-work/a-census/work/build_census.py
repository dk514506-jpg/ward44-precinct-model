import json, csv, re, os
WS = "/home/greenknight/ward44-model/dossier-2e/dossier-work/a-census"
rows = json.load(open(os.path.join(WS, "work/parsed_rows.json")))
meta = json.load(open(os.path.join(WS, "work/capture_meta.json")))
a1 = json.load(open(os.path.join(WS, "work/a1q4.json")))

TOKENS = ["developer","real estate","property management","landlord","reit","holdings",
          "construction","builder","apartments","properties"]

def which_token(text):
    t = text.lower()
    for tok in TOKENS:
        if tok in t:
            return tok
    return None

def is_org(name):
    n = name.strip()
    if "," in n.split(" LLC")[0] and re.search(r',\s*[A-Z][a-z]+', n) and not re.search(r'\b(LLC|Inc|Corp|Partnership|LP|Trust|PAC|Fund|Group|Association|Committee)\b', n):
        # likely "Last, First"
        return False
    if re.search(r'\b(LLC|L\.L\.C|Inc|Corp|Corporation|Co\.|Company|Partnership|L\.P|LP|Trust|PAC|Fund|Group|Association|Committee|LLP|Ltd|Bank|Hospital|University|Real Estate|Properties|Development|Management|Builders|Construction|Holdings|Apartments)\b', n, re.I):
        return True
    return ("," not in n)

# report id -> source_id, doc id
d2id = {}
for sid, m in meta.items():
    mm = re.match(r'M-A-D2-(\d+)', sid)
    if mm:
        d2id[int(mm.group(1))] = (sid, m["period"], m.get("pdf_url",""))

census = []
cid = 0

def clean_a1_name(s):
    emp = re.search(r'Employer:\s*(.*)$', s)
    occ = re.search(r'Occupation:\s*(.*?)(?:Employer:|$)', s)
    name = re.split(r'\s*(?:Occupation:|Employer:)', s)[0].strip()
    return name, (emp.group(1).strip() if emp else ""), (occ.group(1).strip() if occ else "")

# 1. D-2 rows
for nn in sorted(d2id):
    sid, period, pdfurl = d2id[nn]
    docid = pdfurl.split("FiledDocID=")[1].split("&")[0] if pdfurl and "FiledDocID=" in pdfurl else ""
    kids = [r for r in rows if r.get("report_nn") == nn]
    for k, r in enumerate(kids, 1):
        cid += 1
        census.append({
            "census_id": f"C{cid:04d}", "donor": r["name"], "employer": r["employer"],
            "occupation": r["occupation"], "address": r["address"], "amount": f"{r['amount']:.2f}",
            "date": r["date"], "report_period": period, "part": r["part"],
            "source_kind": ("ISBE-D2-P1-INDIVIDUAL" if r["part"]=="P1" else "ISBE-D2-P2-TRANSFER"),
            "source_doc_id": docid, "source_id": sid,
            "source_file": f"raw/isbe_d2/d2_{nn:02d}_*.pdf",
            "evidence_ref": f"{sid}:{r['part']}:row{k}", "aggregate_amount": f"{r['aggregate']:.2f}",
            "census_basis": "PRIMARY", "notes": ""})

# 2. A-1 2026Q4 rows
filing_order=[]
for r in a1["rows"]:
    if r["filing"] not in filing_order:
        filing_order.append(r["filing"])
for k, r in enumerate(a1["rows"], 1):
    cid += 1
    name, emp, occ = clean_a1_name(r["name"])
    fidx = filing_order.index(r["filing"]) + 1
    census.append({
        "census_id": f"C{cid:04d}", "donor": name, "employer": emp, "occupation": occ,
        "address": r["address"], "amount": f"{r['amount']:.2f}", "date": r["date"],
        "report_period": f"2026Q4 A-1 (filed {r['filing']})", "part": "A1",
        "source_kind": "ISBE-A1-Q4-2026", "source_doc_id": r["filing"],
        "source_id": "M-A-A1Q4-%02d" % fidx, "source_file": f"raw/isbe_a1q4/a1_{fidx:02d}_*.html",
        "evidence_ref": f"M-A-A1Q4-{fidx:02d}:row", "aggregate_amount": "",
        "census_basis": "PRIMARY", "notes": "in-progress 2026Q4 period; A-1 early report only (no D-2 yet)"})

# 3. Socrata p9p7 lobbyist rows
p9 = list(csv.DictReader(open(os.path.join(WS, "raw/socrata/p9p7_lawson.csv"))))
for k, r in enumerate(p9, 1):
    cid += 1
    name = f"{r['lobbyist_first_name'].title()} {r['lobbyist_last_name'].title()}"
    census.append({
        "census_id": f"C{cid:04d}", "donor": name, "employer": "", "occupation": "",
        "address": "", "amount": f"{float(r['amount']):.2f}", "date": r["contribution_date"][:10],
        "report_period": f"lobbyist contribution period {r['period_start'][:10]}..{r['period_end'][:10]}",
        "part": "LOBBY", "source_kind": "LOBBYIST-GIFT", "source_doc_id": r["contribution_id"],
        "source_id": "M-A-P9P7", "source_file": "raw/socrata/p9p7_lawson.csv",
        "evidence_ref": f"M-A-P9P7:row{k}:contribution_id={r['contribution_id']}",
        "aggregate_amount": "", "census_basis": "PRIMARY",
        "notes": f"recipient={r['recipient']}"})

# 4. flag
for c in census:
    if c["source_kind"] == "LOBBYIST-GIFT":
        c["real_estate_flag"] = "Y"; c["flag_rule"] = "P3-LOBBYIST-GIFT"; c["flag_token"] = "LOBBYIST"
        continue
    org = is_org(c["donor"])
    if org:
        hay = " ".join([c["donor"], c["employer"], c["occupation"]])
        tok = which_token(hay)
        if tok:
            c["real_estate_flag"]="Y"; c["flag_rule"]="P1-ORG-NAME-TOKEN"; c["flag_token"]=tok
        else:
            c["real_estate_flag"]="N"; c["flag_rule"]=""; c["flag_token"]=""
    else:
        hay = " ".join([c["employer"], c["occupation"]])
        tok = which_token(hay)
        if tok:
            c["real_estate_flag"]="Y"; c["flag_rule"]="P1-INDIV-EMP-OCC-TOKEN"; c["flag_token"]=tok
        else:
            c["real_estate_flag"]="N"; c["flag_rule"]=""; c["flag_token"]=""

cols = ["census_id","donor","employer","occupation","address","amount","date","report_period","part",
        "source_kind","source_doc_id","source_id","source_file","evidence_ref","aggregate_amount",
        "census_basis","real_estate_flag","flag_rule","flag_token","notes"]
out = os.path.join(WS, "tables/donor_census.csv")
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
    for c in census: w.writerow(c)

flagY = [c for c in census if c["real_estate_flag"]=="Y"]
print("census rows:", len(census), "flagged:", len(flagY))
from collections import Counter
print("by source_kind:", Counter(c["source_kind"] for c in census))
print("flag_rule:", Counter(c["flag_rule"] for c in flagY))
print("distinct flagged donor strings:", len(set(c["donor"] for c in flagY)))
json.dump(census, open(os.path.join(WS,"work/census.json"),"w"), indent=1)
print("wrote", out, os.path.getsize(out))
