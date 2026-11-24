#!/usr/bin/env python3
# SEAT B GAP-1 closure — STEP 2b: apply staged rows to the canonical tables.
# - donor_property_hits.csv : append new exact-match rows (sorted, de-duplicated). 0 staged.
# - donor_tier2_unverified.csv : append new near-miss rows and re-sort (file invariant is
#   sort by near_miss_class, roster_entity, source_name). Existing rows are never altered.
import pandas as pd, hashlib, json, shutil

WORK = "/home/greenknight/ward44-model/dossier-2e/dossier-work/b-crossmatch"
HITS = f"{WORK}/donor_property_hits.csv"
T2 = f"{WORK}/donor_tier2_unverified.csv"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


hits_before, t2_before = sha(HITS), sha(T2)
hits = pd.read_csv(HITS, dtype=str, keep_default_na=False)
t2 = pd.read_csv(T2, dtype=str, keep_default_na=False)
n_hits0, n_t20 = len(hits), len(t2)

# ---- hits ----
new_hits = pd.read_csv(f"{WORK}/work/gap1_hits_new.csv", dtype=str, keep_default_na=False)
if len(new_hits):
    cols = list(hits.columns)
    assert list(new_hits.columns) == cols, "hit schema mismatch vs canonical file"
    combined = pd.concat([hits, new_hits], ignore_index=True)
    dupkey = ["roster_id", "roster_match_string", "source_slice", "source_row_id",
              "matched_source_string", "pin10"]
    before = len(combined)
    combined = combined.drop_duplicates(subset=dupkey, keep="first")
    dropped = before - len(combined)
    combined = combined.sort_values(["roster_entity", "source_slice", "pin10", "source_row_id"])
    combined.to_csv(HITS, index=False)
    print(f"HITS: {n_hits0} -> {len(combined)} (+{len(combined)-n_hits0}); dup-dropped {dropped}")
else:
    print(f"HITS: 0 new exact rows staged; file left byte-identical ({n_hits0} rows)")

# ---- tier-2 ----
new_t2 = pd.read_csv(f"{WORK}/work/gap1_tier2_new.csv", dtype=str, keep_default_na=False)
if len(new_t2):
    cols = list(t2.columns)
    assert list(new_t2.columns) == cols, "tier2 schema mismatch vs canonical file"
    combined2 = pd.concat([t2, new_t2], ignore_index=True)
    dupkey2 = ["roster_id", "roster_match_string", "source_name", "near_miss_class"]
    before2 = len(combined2)
    combined2 = combined2.drop_duplicates(subset=dupkey2, keep="first")
    dropped2 = before2 - len(combined2)
    combined2 = combined2.sort_values(["near_miss_class", "roster_entity", "source_name"])
    combined2.to_csv(T2, index=False)
    print(f"TIER2: {n_t20} -> {len(combined2)} (+{len(combined2)-n_t20}); dup-dropped {dropped2}")
else:
    print(f"TIER2: 0 new rows staged; file left byte-identical ({n_t20} rows)")

hits_after_df = pd.read_csv(HITS, dtype=str, keep_default_na=False)
t2_after_df = pd.read_csv(T2, dtype=str, keep_default_na=False)
assert len(hits_after_df) == n_hits0 + len(new_hits), "hit count invariant violated"
assert len(t2_after_df) == n_t20 + len(new_t2), "tier2 count invariant violated"

print("\nshas:")
print("  donor_property_hits.csv   before", hits_before)
print("  donor_property_hits.csv   after ", sha(HITS))
print("  donor_tier2_unverified.csv before", t2_before)
print("  donor_tier2_unverified.csv after ", sha(T2))
print(f"rows: hits {len(hits_after_df)}  tier2 {len(t2_after_df)}")
