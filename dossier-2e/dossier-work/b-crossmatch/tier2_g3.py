#!/usr/bin/env python3
# SEAT B G3 tier-2 near-miss builder. Mechanical token comparison ONLY — never a join.
# Excluded by rule (documented in close-b): single-token source names that are proper
# subsets of a multi-token roster string (generic collisions: CHICAGO, STREET, LLC,
# KEVIN, PARIS, LOUKAS). These are reported in close-b, not carried as rows.
import pandas as pd, re
from collections import defaultdict

BASE = "/home/greenknight/ward44-model/dossier-2e"
WORK = f"{BASE}/dossier-work/b-crossmatch"

def norm(s):
    return re.sub(r"\s+", " ", str(s).strip()).upper()

def toks(s):
    s = re.sub(r"[.,&]", " ", norm(s))
    return frozenset(t for t in s.split() if t)

def pin10_of(p):
    d = re.sub(r"\D", "", str(p))
    return d[:10] if len(d) >= 10 else d

roster = pd.read_csv(f"{BASE}/dossier-work/a-census/tables/donor_entity_roster.csv",
                     dtype=str, keep_default_na=False)
keys = {}
for _, row in roster.iterrows():
    for fld in ("entity", "variant"):
        v = row[fld]
        if v and not v.lower().startswith("see "):
            keys.setdefault(norm(v), (row["roster_id"], row["entity"], v))

# inverted token index
tok_idx = defaultdict(list)
for k, (rid, ent, rms) in keys.items():
    for t in toks(k):
        tok_idx[t].append(k)

SLICES = [
    ("SLICE-A", "slice-a-parcel-sales.csv", ["pin", "seller_name", "buyer_name"], ["seller_name", "buyer_name"]),
    ("SLICE-B", "slice-b-parcel-addresses.csv", ["pin", "pin10", "owner_address_name", "mail_address_name"], ["owner_address_name", "mail_address_name"]),
    ("SLICE-C", "slice-c-ptax203.csv", ["line_1_primary_pin", "step_4_seller_name", "step_4_buyer_name"], ["step_4_seller_name", "step_4_buyer_name"]),
    ("SLICE-J", "context/slice-j-tax-sale-buyers.csv", ["pin", "buyer_name"], ["buyer_name"]),
]

def classify(nt, kt):
    if kt == nt: return "TOKEN-SET-EQUAL"
    if kt < nt:  return "SOURCE-SUPERSET"
    if nt < kt:  return "SOURCE-SUBSET"
    return None

# collect unique source names and compute near-miss map
names = set()
for sid, fname, cols, fields in SLICES:
    for df in pd.read_csv(f"{BASE}/slices/{fname}", dtype=str, keep_default_na=False, usecols=cols, chunksize=100000):
        for c in fields:
            names.update(df[c].unique())
names = {n for n in names if n.strip()}

near_map = {}          # norm source name -> list of (rid, ent, roster_key, kind)
excluded_generic = []  # single-token subset collisions
for n in names:
    nk = norm(n)
    if nk in keys:
        continue
    nt = toks(n)
    if not nt:
        continue
    cand = set()
    for t in nt:
        cand.update(tok_idx.get(t, []))
    for k in cand:
        kt = toks(k)
        if not kt:
            continue
        kind = classify(nt, kt)
        if not kind:
            continue
        shared = kt & nt
        if not (shared and any(len(t) >= 3 for t in shared)):
            continue
        if len(nt) < 2:
            excluded_generic.append((keys[k][0], keys[k][1], k, n, kind))
            continue
        rid, ent, rms = keys[k]
        near_map.setdefault(nk, []).append((rid, ent, k, kind))

# stream to aggregate counts / samples
agg = {}   # (rid, roster_key, source_norm, kind) -> dict
for sid, fname, cols, fields in SLICES:
    for df in pd.read_csv(f"{BASE}/slices/{fname}", dtype=str, keep_default_na=False, usecols=cols, chunksize=100000):
        pins = df.apply(lambda r: r.get("pin10") or pin10_of(r.get("pin") or r.get("line_1_primary_pin", "")), axis=1)
        for c in fields:
            nn = df[c].map(norm)
            for i in df.index:
                sn = nn.at[i]
                if sn in near_map:
                    p10 = pins.at[i]
                    for rid, ent, k, kind in near_map[sn]:
                        key = (rid, k, sn, kind)
                        a = agg.setdefault(key, {"entity": ent, "source_name": df.at[i, c],
                                                 "n": 0, "slices": set(), "fields": set(), "pins": []})
                        a["n"] += 1
                        a["slices"].add(sid)
                        a["fields"].add(c)
                        if p10 and p10 not in a["pins"] and len(a["pins"]) < 5:
                            a["pins"].append(p10)

rows = []
for (rid, k, sn, kind), a in agg.items():
    rows.append({
        "roster_id": rid,
        "roster_entity": a["entity"],
        "roster_match_string": keys[k][2],
        "source_name": a["source_name"],
        "near_miss_class": kind,
        "n_source_field_occurrences": a["n"],
        "slices": "+".join(sorted(a["slices"])),
        "fields": "+".join(sorted(a["fields"])),
        "sample_pin10s": ";".join(a["pins"]),
        "note": "NEAR-MISS ONLY - NOT JOINED (exact match required)",
    })

t2 = pd.DataFrame(rows).sort_values(["near_miss_class", "roster_entity", "source_name"])
t2.to_csv(f"{WORK}/donor_tier2_unverified.csv", index=False)
print("near-miss aggregated rows:", len(t2))
print(t2["near_miss_class"].value_counts().to_string())
print("\n-- Peak / JAB / Borovicka near-misses --")
print(t2[t2.roster_entity.isin(["Peak Properties", "JAB Real Estate", "John Borovicka"])].to_string(index=False))
print("\n-- excluded single-token generic collisions (documented, not carried) --")
for x in sorted(set(excluded_generic)):
    print("  ", x)
print("\nWROTE", f"{WORK}/donor_tier2_unverified.csv")
