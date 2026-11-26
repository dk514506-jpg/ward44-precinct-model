#!/usr/bin/env python3
"""Independent pandas verification of T13R placement (separate implementation).

Reproduces the match-rate census and the placed-row set from the same pinned inputs
and asserts 0 mismatches vs the build outputs. Also independently replays the exact
normalized-address join for every placed row (falsifier: any placed row that fails an
exact-string replay).
"""
import re, sys
import pandas as pd
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
OUT = BASE / "attribution/analysis/t13r-pin-placement"
PERMITS = BASE / "attribution/captures/isbe-county-permits-v2/permits-ward44-v2.csv"
BRIDGE = BASE / "attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv"
PARCELS = BASE / "tables/w44_parcels_stage8.csv"

DIRECTIONAL = {"N":"NORTH","NORTH":"NORTH","S":"SOUTH","SOUTH":"SOUTH","E":"EAST","EAST":"EAST",
"W":"WEST","WEST":"WEST","NE":"NORTHEAST","NORTHEAST":"NORTHEAST","NW":"NORTHWEST","NORTHWEST":"NORTHWEST",
"SE":"SOUTHEAST","SOUTHEAST":"SOUTHEAST","SW":"SOUTHWEST","SOUTHWEST":"SOUTHWEST"}
SUFFIX = {"AVE":"AVE","AVENUE":"AVE","AV":"AVE","ST":"ST","STREET":"ST","PL":"PL","PLACE":"PL",
"PKWY":"PKWY","PARKWAY":"PKWY","PKY":"PKWY","RD":"RD","ROAD":"RD","DR":"DR","DRIVE":"DR",
"CT":"CT","COURT":"CT","BLVD":"BLVD","BOULEVARD":"BLVD","LN":"LN","LANE":"LN","TER":"TER",
"TERR":"TER","TERRACE":"TER","WAY":"WAY","CIR":"CIR","CIRCLE":"CIR"}
UNITS = {"#","APT","APARTMENT","UNIT","STE","SUITE","FL","FLOOR"}
UNIT_TOKEN = re.compile(r"^(?:\d+[A-Z]{0,2}|[A-Z]-?\d+[A-Z]{0,2}|[A-Z]\d+[A-Z]{0,2})$")
PIN10 = re.compile(r"\d{10}\Z")
KEYWORD = re.compile(r"demoli|wreck", re.I)
WRECK = "PERMIT - WRECKING/DEMOLITION"

def toks(s):
    s = str(s).upper().replace(","," ").replace("."," ").replace("#"," # ")
    raw = s.split()
    out=[]; i=0
    while i < len(raw):
        if raw[i] in UNITS:
            i+=2; continue
        out.append(raw[i]); i+=1
    return out

def key_from_parts(num, d, name):
    num=str(num).strip()
    if not num.isdigit(): return None
    d=str(d).strip().upper()
    if d and d not in DIRECTIONAL: return None
    dc=DIRECTIONAL.get(d,"")
    w=toks(name)
    if not w: return None
    if w[-1] in SUFFIX:
        return f"{num}|{dc}|{' '.join(w[:-1])}|{SUFFIX[w[-1]]}"
    return f"{num}|{dc}|{' '.join(w)}|"

def key_from_full(full):
    t=toks(full)
    if not t: return None
    num=t[0]
    if not num.isdigit(): return None
    i=1; dc=""
    if i<len(t) and t[i] in DIRECTIONAL:
        dc=DIRECTIONAL[t[i]]; i+=1
    found=False; words=[]; suf=""
    for j in range(i,len(t)):
        if t[j] in SUFFIX:
            words=t[i:j]; suf=SUFFIX[t[j]]; found=True; break
    if not found:
        words=t[i:]
        while len(words)>1 and UNIT_TOKEN.match(words[-1]):
            words=words[:-1]
    if not words: return None
    return f"{num}|{dc}|{' '.join(words)}|{suf}"

parcel = pd.read_csv(PARCELS, dtype={"pin10": str})
pin2prec = parcel.groupby("pin10")["ward_precinct"].agg(lambda s: sorted(set(str(x) for x in s)))
pin2prec = {k:v for k,v in pin2prec.items()}

bridge = pd.read_csv(BRIDGE, dtype={"pin10": str})
b = {}
bkeys = []
for _,r in bridge.iterrows():
    k = key_from_full(r["property_address"])
    bkeys.append(k)
    if k is None: continue
    b.setdefault(k,set()).add(r["pin10"])
bridge_multi = {k:v for k,v in b.items() if len(v)>1}

permits = pd.read_csv(PERMITS, dtype=str).fillna("")
placed = []
census = {"PLACED-ADDRESS-BRIDGE":0,"AMBIGUOUS-ADDRESS-MULTI-PIN10":0,
          "ADDRESS-NO-BRIDGE-HIT":0,"NO-ADDRESS-TOKEN":0,"NORMALIZATION-NOT-COVERED":0}
replay_fail = 0
wreck_tokenless = 0
for _,r in permits.iterrows():
    if r["permit_type"] != WRECK: continue
    tv = [t for t in re.split(r"[|\s]+", r["pin_list"]) if PIN10.fullmatch(t)]
    if tv: continue
    wreck_tokenless += 1
    if not r["street_number"].strip():
        census["NO-ADDRESS-TOKEN"]+=1; continue
    k = key_from_parts(r["street_number"], r["street_direction"], r["street_name"])
    if k is None:
        census["NORMALIZATION-NOT-COVERED"]+=1; continue
    hits = b.get(k)
    if not hits:
        census["ADDRESS-NO-BRIDGE-HIT"]+=1; continue
    if len(hits)>1:
        census["AMBIGUOUS-ADDRESS-MULTI-PIN10"]+=1; continue
    pin = list(hits)[0]
    precs = pin2prec.get(pin, [])
    if len(precs)!=1:
        census["AMBIGUOUS-ADDRESS-MULTI-PIN10"]+=1; continue
    # EXACT REPLAY: recompute independently
    kk = key_from_full(bridge.loc[bridge["pin10"]==pin, "property_address"].iloc[0])
    if kk != k:
        # try any bridge row for this pin
        if not any(key_from_full(x)==k for x in bridge.loc[bridge["pin10"]==pin,"property_address"]):
            replay_fail += 1
    placed.append((r["permit_"], pin, precs[0], k))
    census["PLACED-ADDRESS-BRIDGE"]+=1

print("wreck_tokenless", wreck_tokenless)
print("census", census)
print("sum", sum(census.values()))
print("replay_fail", replay_fail)

# Compare to build outputs
build_census = pd.read_csv(OUT/"t13r-match-census-wrecking-tokenless.csv")
bc = dict(zip(build_census["match_status"], build_census["n"]))
print("build census", bc)
assert sum(bc.values())==wreck_tokenless, "census total mismatch"

build_placed = pd.read_csv(OUT/"t13r-placed-wrecking-address-bridge.csv", dtype=str)
build_set = set(zip(build_placed["permit_"], build_placed["pin10"], build_placed["ward_precinct"]))
indep_set = set((p,pin,prec) for (p,pin,prec,k) in placed)
print("build placed", len(build_set), "indep placed", len(indep_set))
print("set mismatch", len(build_set ^ indep_set))

# per-key census equality
mismatch = 0
for st,n in census.items():
    if bc.get(st,0)!=n:
        print("CENSUS MISMATCH", st, bc.get(st,0), n); mismatch+=1

ok = (sum(bc.values())==wreck_tokenless and len(build_set^indep_set)==0 and mismatch==0 and replay_fail==0)
print("VERDICT", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
