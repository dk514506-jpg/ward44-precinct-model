import re, os, json, csv, datetime

WS = "/home/greenknight/ward44-model/dossier-2e/dossier-work/a-census"
TXT = os.path.join(WS, "work/txt")
meta = json.load(open(os.path.join(WS, "work/capture_meta.json")))

DATE_AMT = re.compile(r'^\s*(\d{1,2}/\d{1,2}/\d{4})\s+\$([\d,]+\.\d{2})\s+\$([\d,]+\.\d{2})\s*$')
BOILER_SUB = ["NAME OF POLITICAL COMMITTEE","Friends of Bennett Lawson","REPORTING PERIOD",
              "IDENTIFICATION NO","Candidate 38699","FOR OFFICE USE ONLY","SCHEDULE A",
              "ITEMIZED RECEIPTS","DATE","RECEIVED","EACH RECEIPT","AGGRAGATE","AGGREGATE",
              "FOR THIS REPORTING PERIOD","Filed Electronically"]
BOILER_RE = [re.compile(r'^PART [0-9]+'), re.compile(r'^\s*\d{1,3}\s*$'),
             re.compile(r'^\s*\d{1,2}:\d{2}:\d{2}\s*[AP]M\s*$'),
             re.compile(r'^\s*\d{1,2}/\d{1,2}/\d{4}\s*$')]

def is_boiler(line):
    s = line.strip()
    if not s: return True
    if any(b in line for b in BOILER_SUB): return True
    for r in BOILER_RE:
        if r.match(s): return True
    return False

def num(x): return float(x.replace(",", ""))

def parse_header(hdr):
    name=None; addr=[]; emp=None; occ=None
    for line in hdr:
        parts = re.split(r'\s{2,}', line.strip(), maxsplit=1)
        left = parts[0].strip(); right = parts[1].strip() if len(parts)>1 else ""
        if right:
            em = re.match(r'Employer:\s*(.*)', right); om = re.match(r'Occupation:\s*(.*)', right)
            if em: emp = em.group(1).strip()
            if om: occ = om.group(1).strip()
            if not re.match(r'(Employer|Occupation):', right):
                # unexpected right side; append to addr for safety
                addr.append(right)
        if re.match(r'Employer:', left):
            emp = re.match(r'Employer:\s*(.*)', left).group(1).strip(); continue
        if re.match(r'Occupation:', left):
            occ = re.match(r'Occupation:\s*(.*)', left).group(1).strip(); continue
        if left:
            if name is None: name = left
            else: addr.append(left)
    return {"name": name or "", "address": ", ".join(addr), "employer": emp or "", "occupation": occ or ""}

def parse_report(path):
    lines = open(path, errors="replace").read().splitlines()
    cur = None
    out = {"P1": [], "P2": []}
    totals = {}
    hdr = []
    curd = None
    for line in lines:
        s = line.strip()
        if "PART 1: INDIVIDUAL CONTRIBUTIONS" in line:
            cur = "P1"; hdr = []; curd = None; continue
        if "PART 2: TRANSFERS IN" in line:
            cur = "P2"; hdr = []; curd = None; continue
        if "PART 6" in line or "PART 8" in line or "PART 3" in line or "PART 4" in line or "PART 5" in line or "PART 7" in line or "PART 9" in line:
            cur = None; continue
        if "TOTAL FOR THIS PART" in line:
            if cur in ("P1","P2"):
                m = re.search(r'\$([\d,]+\.\d{2})', line)
                totals[cur] = num(m.group(1)) if m else None
            cur = None; hdr = []; curd = None; continue
        if cur is None:
            continue
        m = DATE_AMT.match(line)
        if m:
            date, amt, agg = m.group(1), m.group(2), m.group(3)
            if hdr:
                curd = parse_header(hdr); hdr = []
            if curd is None:
                continue
            row = dict(curd); row.update({"date": date, "amount": num(amt), "aggregate": num(agg), "part": cur})
            out[cur].append(row)
            continue
        if is_boiler(line): continue
        hdr.append(line)
    return out, totals

# map d2_NN -> period
period_by_nn = {}
for sid, m in meta.items():
    mm = re.match(r'M-A-D2-(\d+)', sid)
    if mm:
        period_by_nn[int(mm.group(1))] = m["period"]

all_rows = []
recon = []
for nn in sorted(period_by_nn):
    txt = os.path.join(TXT, f"d2_{nn:02d}.txt")
    parsed, totals = parse_report(txt)
    period = period_by_nn[nn]
    for part in ("P1","P2"):
        rows = parsed[part]
        s = round(sum(r["amount"] for r in rows), 2)
        rep = totals.get(part)
        diff = None if rep is None else round(s - rep, 2)
        recon.append({"report_nn": nn, "period": period, "part": part, "rows": len(rows),
                      "parsed_sum": s, "reported_total": rep, "diff": diff})
        for r in rows:
            all_rows.append({"report_nn": mn(nn) if False else nn, "period": period, "part": part, **r})

print(f"{'nn':>3} {'period':28s} {'part':3s} {'rows':>4} {'parsed_sum':>12} {'reported':>12} {'diff':>8}")
for x in recon:
    print(f"{x['report_nn']:>3} {x['period']:28s} {x['part']:3s} {x['rows']:>4} {x['parsed_sum']:>12,.2f} {str(x['reported_total']):>12} {str(x['diff']):>8}")
print("TOTAL P1 rows", sum(x['rows'] for x in recon if x['part']=='P1'),
      "sum", round(sum(x['parsed_sum'] for x in recon if x['part']=='P1'),2))
print("TOTAL P2 rows", sum(x['rows'] for x in recon if x['part']=='P2'),
      "sum", round(sum(x['parsed_sum'] for x in recon if x['part']=='P2'),2))

json.dump(all_rows, open(os.path.join(WS, "work/parsed_rows.json"), "w"), indent=1)
json.dump(recon, open(os.path.join(WS, "work/recon.json"), "w"), indent=1)
print("saved rows", len(all_rows))
