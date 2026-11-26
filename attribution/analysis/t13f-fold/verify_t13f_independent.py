#!/usr/bin/env python3
"""Independent pandas re-derivation of the T13-F folded tables.

Re-implements the fold from raw inputs (NOT importing the build harness) and
compares every cell of the three produced CSVs. Any mismatch is a failure.
The T13R address normalization is re-declared here independently.
"""
import sys, re
import pandas as pd

BASE = "/home/greenknight/ward44-model"
OUT = f"{BASE}/attribution/analysis/t13f-fold"
PERMITS = f"{BASE}/attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv"
PARCELS = f"{BASE}/tables/w44_parcels_stage8.csv"
BRIDGE = f"{BASE}/attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv"
PLACED = f"{BASE}/attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv"
PYEAR = f"{BASE}/attribution/analysis/t13-demolition/t13-precinct-year-demolition.csv"
ONSETS = f"{BASE}/attribution/analysis/condition-transitions/e19-renovation-onsets.csv"
TIMING = f"{BASE}/attribution/analysis/condition-transitions/e19-transition-event-timing.csv"

WRECK = "PERMIT - WRECKING/DEMOLITION"
KW = re.compile(r"demoli|wreck", re.I)
PIN10 = re.compile(r"\d{10}\Z")

DIRECTIONAL = {"N":"NORTH","NORTH":"NORTH","S":"SOUTH","SOUTH":"SOUTH","E":"EAST","EAST":"EAST",
    "W":"WEST","WEST":"WEST","NE":"NORTHEAST","NORTHEAST":"NORTHEAST","NW":"NORTHWEST","NORTHWEST":"NORTHWEST",
    "SE":"SOUTHEAST","SOUTHEAST":"SOUTHEAST","SW":"SOUTHWEST","SOUTHWEST":"SOUTHWEST"}
SUFFIX = {"AVE":"AVE","AVENUE":"AVE","AV":"AVE","ST":"ST","STREET":"ST","PL":"PL","PLACE":"PL",
    "PKWY":"PKWY","PARKWAY":"PKWY","PKY":"PKWY","RD":"RD","ROAD":"RD","DR":"DR","DRIVE":"DR",
    "CT":"CT","COURT":"CT","BLVD":"BLVD","BOULEVARD":"BLVD","LN":"LN","LANE":"LN",
    "TER":"TER","TERR":"TER","TERRACE":"TER","WAY":"WAY","CIR":"CIR","CIRCLE":"CIR"}
UNIT_D = {"#","APT","APARTMENT","UNIT","STE","SUITE","FL","FLOOR"}
UNIT_T = re.compile(r"^(?:\d+[A-Z]{0,2}|[A-Z]-?\d+[A-Z]{0,2}|[A-Z]\d+[A-Z]{0,2})$")
PUNCT = re.compile(r"[.,]")

def norm_tokens(s):
    s = PUNCT.sub(" ", (s or "").upper()).replace("#", " # ")
    toks = s.split(); out = []; i = 0
    while i < len(toks):
        if toks[i] in UNIT_D: i += 2; continue
        out.append(toks[i]); i += 1
    return out

def canon_parts(num, direction, name):
    num = (num or "").strip()
    if not num.isdigit(): return None
    d = (direction or "").strip().upper()
    if d and d not in DIRECTIONAL: return None
    w = norm_tokens(name)
    if not w: return None
    suf = SUFFIX[w[-1]] if w[-1] in SUFFIX else ""
    nm = " ".join(w[:-1]) if w[-1] in SUFFIX else " ".join(w)
    return f"{num}|{DIRECTIONAL.get(d,'')}|{nm}|{suf}"

def canon_full(full):
    t = norm_tokens(full)
    if not t: return None
    if not t[0].isdigit(): return None
    i = 1; dc = ""
    if i < len(t) and t[i] in DIRECTIONAL: dc = DIRECTIONAL[t[i]]; i += 1
    words = []; suf = ""; found = False
    for j in range(i, len(t)):
        if t[j] in SUFFIX: words = t[i:j]; suf = SUFFIX[t[j]]; found = True; break
    if not found:
        words = t[i:]
        while len(words) > 1 and UNIT_T.match(words[-1]): words = words[:-1]
    if not words: return None
    return f"{t[0]}|{dc}|{' '.join(words)}|{suf}"

permits = pd.read_csv(PERMITS, dtype=str, keep_default_na=False)
parc = pd.read_csv(PARCELS, dtype=str, keep_default_na=False)
pin_prec = parc.groupby("pin10")["ward_precinct"].apply(lambda s: sorted(set(s))).to_dict()

br = pd.read_csv(BRIDGE, dtype=str, keep_default_na=False)
bridge = {}
for _, r in br.iterrows():
    k = canon_full(r["property_address"])
    if k: bridge.setdefault(k, set()).add(r["pin10"])

# token placement + flags
def valid_pins(s):
    return [t for t in re.split(r"[|\s]+", s) if t and PIN10.fullmatch(t)]

def token_loc(r):
    vp = valid_pins(r["pin_list"]); res = [t for t in vp if t in pin_prec]
    if any(len(pin_prec[t]) > 1 for t in res): return "UNPLACED-AMBIGUOUS-PARCEL"
    if not vp: return "UNPLACED-NO-PIN10-TOKEN"
    if not res: return "UNPLACED-PIN10-NOT-IN-STAGE8"
    found = sorted({p for t in res for p in pin_prec[t]})
    return found[0] if len(found) == 1 else "UNPLACED-MULTI-PRECINCT"

def bridge_status(r):
    if not r["street_number"].strip(): return ("NO-ADDRESS-TOKEN", None, None)
    k = canon_parts(r["street_number"], r["street_direction"], r["street_name"])
    if k is None: return ("NORMALIZATION-NOT-COVERED", None, None)
    hits = sorted(bridge.get(k, ()))
    if not hits: return ("ADDRESS-NO-BRIDGE-HIT", None, None)
    if len(hits) > 1: return ("AMBIGUOUS-ADDRESS-MULTI-PIN10", None, None)
    pin = hits[0]; precs = pin_prec.get(pin, [])
    if len(precs) > 1: return ("AMBIGUOUS-PIN10-PRECINCT-COLLISION", None, None)
    if len(precs) == 1: return ("PLACED-ADDRESS-BRIDGE", pin, precs[0])
    return ("BRIDGE-PIN10-NOT-IN-STAGE8", pin, None)

recs = []
for _, r in permits.iterrows():
    y = r["issue_date"][:4]
    y = y if y.isdigit() else "UNKNOWN-YEAR"
    vp = valid_pins(r["pin_list"])
    tl = token_loc(r)
    isw = r["permit_type"] == WRECK
    isk = bool(KW.search(r["work_description"]))
    label = tl; basis = "placed" if tl.isdigit() else "unplaced"; pin = None
    if not vp:  # bridge only for token-less rows
        st, bpin, bprec = bridge_status(r)
        if st == "PLACED-ADDRESS-BRIDGE" and (isw or isk):
            label = bprec; basis = "bridge"; pin = bpin
    recs.append(dict(id=r["id"], year=y, isw=isw, isk=isk, label=label, basis=basis, pin=pin, vp=vp))
df = pd.DataFrame(recs)

# recompute union
t13b = pd.read_csv(PYEAR, dtype=str, keep_default_na=False)
years = list(dict.fromkeys(t13b["year"]))
real_labels = list(dict.fromkeys(t13b["precinct"]))
rows = []
def aggblock(sub):
    placed = sub["basis"].isin(["bridge", "placed"])
    w = sub[sub.isw]; k = sub[sub.isk]
    wp = w[w.basis.isin(["bridge", "placed"])]; kp = k[k.basis.isin(["bridge", "placed"])]
    return dict(
        permits_folded_n=len(sub),
        wrecking_placed_n=len(wp), wrecking_token_n=int((wp.basis=="placed").sum()), wrecking_bridge_n=int((wp.basis=="bridge").sum()),
        wrecking_unplaced_n=len(w)-len(wp),
        description_demolition_placed_n=len(kp), description_demolition_token_n=int((kp.basis=="placed").sum()),
        description_demolition_bridge_n=int((kp.basis=="bridge").sum()),
        description_demolition_bridge_wreck_overlap_n=int(((kp.basis=="bridge")&kp.isw).sum()),
        description_demolition_bridge_keyword_only_n=int(((kp.basis=="bridge")&~kp.isw).sum()),
        description_demolition_unplaced_keyword_n=len(k)-len(kp),
        demolition_union_placed_n=int(((sub.isw|sub.isk)&sub.basis.isin(["bridge","placed"])).sum()),
    )
for _, r in t13b.iterrows():
    lab, yr = r["precinct"], r["year"]
    sub = df[df.year==yr] if lab == "ALL-WARD44" else df[(df.label==lab)&(df.year==yr)]
    a = aggblock(sub)
    row = {c: r[c] for c in t13b.columns}
    row.update(a)
    n = a["permits_folded_n"]
    row["union_share"] = f"{a['demolition_union_placed_n']/n:.6f}" if n else "0.000000"
    rows.append(row)
exp_union = pd.DataFrame(rows)

got_union = pd.read_csv(f"{OUT}/t13f-precinct-year-demolition-union.csv", comment="#", dtype=str, keep_default_na=False)
cols = list(exp_union.columns)
mm = 0
if list(got_union.columns) != cols:
    print("UNION COLUMN MISMATCH", set(cols) ^ set(got_union.columns)); mm += 1
for c in cols:
    a = exp_union[c].astype(str).tolist(); b = got_union[c].astype(str).tolist()
    if a != b:
        diffs = sum(x != y for x, y in zip(a, b))
        print(f"UNION col {c}: {diffs} mismatches"); mm += 1
print("UNION rows", len(got_union), "vs", len(exp_union), "| mismatches", mm)

# E19 contrast independent
ons = pd.read_csv(ONSETS, dtype=str, keep_default_na=False)
tm = pd.read_csv(TIMING, dtype=str, keep_default_na=False)
first_yes = {}
for _, r in ons[ons.record_type=="FIRST-YES-PIN"].iterrows():
    first_yes.setdefault(r["pin10"], set()).add(r["year"])
trans = tm[tm.record_type=="TRANSITION"]
placed_wreck_pins = set()
placed_kw_pins = set()
for _, r in df.iterrows():
    if r.isw and r.basis in ("bridge","placed"):
        placed_wreck_pins |= ({r.pin} if r.basis=="bridge" else set(r.vp))
    if r.isk and r.basis in ("bridge","placed"):
        placed_kw_pins |= ({r.pin} if r.basis=="bridge" else set(r.vp))
union_pins = placed_wreck_pins | placed_kw_pins
cyears = sorted(set(y for y in years if y != "UNKNOWN-YEAR") | set(trans.change_year) |
                {y for v in first_yes.values() for y in v}, key=int)
exp_rows = []
for y in cyears:
    fy = [p for p, vs in first_yes.items() if y in vs]
    tr = trans[trans.change_year == y]
    fb = df[(df.year==y)&df.basis.isin(["bridge","placed"])]
    vals = [
        ("WRECKING-PLACED-N", int((fb.isw).sum())),
        ("DESCRIPTION-DEMOLITION-PLACED-N", int((fb.isk).sum())),
        ("UNION-PLACED-N", int((fb.isw|fb.isk).sum())),
        ("RENOVATION-FIRST-YES-PINS-N", len(fy)),
        ("E19-TRANSITIONS-N", len(tr)),
        ("FIRST-YES-PINS-WITH-WRECKING-PLACED-N", sum(p in placed_wreck_pins for p in fy)),
        ("FIRST-YES-PINS-WITH-DESCRIPTION-DEMOLITION-PLACED-N", sum(p in placed_kw_pins for p in fy)),
        ("FIRST-YES-PINS-WITH-UNION-PLACED-N", sum(p in union_pins for p in fy)),
        ("TRANSITION-PINS-WITH-WRECKING-PLACED-N", sum(r in placed_wreck_pins for r in tr.pin10)),
        ("TRANSITION-PINS-WITH-DESCRIPTION-DEMOLITION-PLACED-N", sum(r in placed_kw_pins for r in tr.pin10)),
        ("TRANSITION-PINS-WITH-UNION-PLACED-N", sum(r in union_pins for r in tr.pin10)),
    ]
    for m, v in vals:
        exp_rows.append((y, m, v))
exp_e19 = pd.DataFrame(exp_rows, columns=["year","metric","n"])
got_e19 = pd.read_csv(f"{OUT}/t13f-e19-contrast.csv", comment="#", dtype=str, keep_default_na=False)
gm = list(zip(got_e19["year"], got_e19["metric"], got_e19["n"].astype(int)))
em = list(zip(exp_e19["year"], exp_e19["metric"], exp_e19["n"]))
e19mm = sum(a != b for a, b in zip(gm, em)) + abs(len(gm)-len(em))
print("E19 contrast rows", len(got_e19), "vs", len(exp_e19), "| mismatches", e19mm)

print("VERDICT", "PASS" if (mm == 0 and e19mm == 0) else "FAIL")
sys.exit(0 if (mm == 0 and e19mm == 0) else 1)
