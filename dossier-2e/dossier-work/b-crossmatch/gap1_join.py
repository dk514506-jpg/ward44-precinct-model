#!/usr/bin/env python3
# SEAT B GAP-1 closure — STEP 2 join (staging pass; canonical files untouched).
# R2 buyer_name -> R1 line_1_primary_pin via declaration_id (EXACT), then EXACT roster
# entity/variant string match (identical normalization + variant table as join_g3.py).
# NO fuzzy matching; no field corrected. Same tier-2 classifier as tier2_g3.py.
import pandas as pd, re, json
from collections import defaultdict

BASE = "/home/greenknight/ward44-model/dossier-2e"
WORK = f"{BASE}/dossier-work/b-crossmatch"
ROSTER = f"{BASE}/dossier-work/a-census/tables/donor_entity_roster.csv"
PARCELS = "/home/greenknight/ward44-model/tables/w44_parcels_stage8.csv"
R1 = f"{WORK}/supplement-ptax-declarations.csv"
R2 = f"{WORK}/supplement-additional-buyers.csv"
SLICE_ID = "SLICE-C-ADDL-BUYERS-RECOVERED"
SRC_FILE = "supplement-additional-buyers.csv"


def norm(s):
    return re.sub(r"\s+", " ", str(s).strip()).upper()


def toks(s):
    s = re.sub(r"[.,&]", " ", norm(s))
    return frozenset(t for t in s.split() if t)


def pin14(p):
    return re.sub(r"\D", "", str(p))


def pin10_of(p):
    d = pin14(p)
    return d[:10] if len(d) >= 10 else d


# ---- roster join authority (identical to join_g3.py) ----
roster = pd.read_csv(ROSTER, dtype=str, keep_default_na=False)
keys = {}
for _, row in roster.iterrows():
    for fld in ("entity", "variant"):
        v = row[fld]
        if v and not v.lower().startswith("see "):
            keys.setdefault(norm(v), (row["roster_id"], row["entity"], v))

# ---- precinct geography ----
par = pd.read_csv(PARCELS, dtype=str, keep_default_na=False, usecols=["pin10", "ward_precinct"])
prec = {}
for p10, g in par.groupby("pin10"):
    vals = sorted(set(g["ward_precinct"].tolist()))
    prec[p10] = vals[0] if len(vals) == 1 else "AMBIGUOUS:" + "|".join(vals)


def precinct(p10):
    return prec.get(p10, "")


# ---- exact declaration_id join ----
r1 = pd.read_csv(R1, dtype=str, keep_default_na=False)
r2 = pd.read_csv(R2, dtype=str, keep_default_na=False)
assert r1["declaration_id"].is_unique, "R1 declaration_id not unique"
joined = r2.merge(r1, on="declaration_id", how="inner", validate="many_to_one")
print(f"R2 rows {len(r2)}; joined rows {len(joined)}; orphans {len(r2)-len(joined)}")

joined["pin14"] = joined["line_1_primary_pin"].map(pin14)
joined["pin10"] = joined["pin14"].map(lambda d: d[:10])
joined["ward_precinct"] = joined["pin10"].map(precinct)
joined["n"] = joined["buyer_name"].map(norm)

# ---- exact hits ----
hits = joined[joined["n"].isin(keys)].copy()
print(f"EXACT buyer-name matches: {len(hits)} rows, "
      f"{hits['n'].nunique()} distinct names")

out_cols = ["roster_id", "roster_entity", "roster_match_string", "matched_source_string",
            "match_field", "source_slice", "source_file", "source_row_id", "pin14", "pin10",
            "ward_precinct", "property_address", "document_ref", "document_type",
            "record_date", "year", "amount", "provenance_label", "match_basis"]
grows = []
for _, r in hits.iterrows():
    rid, ent, rms = keys[r["n"]]
    grows.append({
        "roster_id": rid, "roster_entity": ent, "roster_match_string": rms,
        "matched_source_string": r["buyer_name"], "match_field": "buyer_name",
        "source_slice": SLICE_ID, "source_file": SRC_FILE,
        "source_row_id": r["declaration_id"],
        "pin14": r["pin14"], "pin10": r["pin10"], "ward_precinct": r["ward_precinct"],
        "property_address": "", "document_ref": r["declaration_id"],
        "document_type": "", "record_date": "", "year": "", "amount": "",
        "provenance_label": "PTAX ADDITIONAL BUYER", "match_basis": "EXACT-CI(trim+ws-collapse)",
    })
new_hits = pd.DataFrame(grows, columns=out_cols)
new_hits = new_hits.drop_duplicates(subset=["roster_id", "roster_match_string", "source_row_id",
                                            "matched_source_string", "pin14"])
new_hits.to_csv(f"{WORK}/work/gap1_hits_new.csv", index=False)
print(f"staged hits rows: {len(new_hits)}")

# ---- near-misses (same classifier as tier2_g3.py) ----
tok_idx = defaultdict(list)
for k, (rid, ent, rms) in keys.items():
    for t in toks(k):
        tok_idx[t].append(k)


def classify(nt, kt):
    if kt == nt: return "TOKEN-SET-EQUAL"
    if kt < nt:  return "SOURCE-SUPERSET"
    if nt < kt:  return "SOURCE-SUBSET"
    return None


existing = pd.read_csv(f"{WORK}/donor_tier2_unverified.csv", dtype=str, keep_default_na=False)
existing_keys = {(r["roster_id"], norm(r["roster_match_string"]), norm(r["source_name"]),
                  r["near_miss_class"]) for _, r in existing.iterrows()}

near_map = {}
excluded_generic = []
for n in sorted(joined["n"].unique()):
    if not n or n in keys:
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
        rid, ent, rms = keys[k]
        if len(nt) < 2:
            excluded_generic.append((rid, ent, rms, n, kind))
            continue
        near_map.setdefault(n, []).append((rid, ent, k, kind))

agg = {}
for _, r in joined.iterrows():
    sn = r["n"]
    if sn not in near_map:
        continue
    for rid, ent, k, kind in near_map[sn]:
        key = (rid, k, sn, kind)
        a = agg.setdefault(key, {"entity": ent, "source_name": r["buyer_name"], "n": 0,
                                 "pins": []})
        a["n"] += 1
        if r["pin10"] and r["pin10"] not in a["pins"] and len(a["pins"]) < 5:
            a["pins"].append(r["pin10"])

rows, skipped_existing = [], 0
for (rid, k, sn, kind), a in agg.items():
    rid2, ent, rms = keys[k]
    if (rid2, norm(rms), sn, kind) in existing_keys:
        skipped_existing += 1
        continue
    rows.append({
        "roster_id": rid2, "roster_entity": a["entity"], "roster_match_string": rms,
        "source_name": a["source_name"], "near_miss_class": kind,
        "n_source_field_occurrences": a["n"], "slices": SLICE_ID, "fields": "buyer_name",
        "sample_pin10s": ";".join(a["pins"]),
        "note": "NEAR-MISS ONLY - NOT JOINED (exact match required)",
    })
new_t2 = pd.DataFrame(rows)
new_t2 = new_t2.sort_values(["near_miss_class", "roster_entity", "source_name"])
new_t2.to_csv(f"{WORK}/work/gap1_tier2_new.csv", index=False)
print(f"near-miss candidates: {len(agg)}; already in tier2: {skipped_existing}; "
      f"staged new: {len(new_t2)}")
print(f"excluded single-token generic collisions: {len(set(excluded_generic))}")
for x in sorted(set(excluded_generic)):
    print("   EXCL", x)

json.dump({"r2_rows": int(len(r2)), "joined_rows": int(len(joined)),
           "orphans": int(len(r2) - len(joined)),
           "exact_hit_rows": int(len(new_hits)),
           "exact_hit_entities": int(new_hits["roster_entity"].nunique()) if len(new_hits) else 0,
           "near_miss_candidates": len(agg), "near_miss_skipped_existing": skipped_existing,
           "near_miss_new": int(len(new_t2)),
           "excluded_generic": sorted({str(x) for x in set(excluded_generic)})},
          open(f"{WORK}/work/gap1_join_summary.json", "w"), indent=2)
print("STAGED -> work/gap1_hits_new.csv, work/gap1_tier2_new.csv")
