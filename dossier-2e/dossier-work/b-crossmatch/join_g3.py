#!/usr/bin/env python3
# SEAT B G3 join — exact-match roster entity strings against frozen DONOR-role captures.
# Charge: CHARGE-2E-DONOR-DOSSIER-v2 (G3). Dispatch: DISPATCH-2E-DONOR-DOSSIER-v1.
# NO fuzzy joining. Normalization = trim + collapse internal whitespace + uppercase.
import pandas as pd, re, json

BASE = "/home/greenknight/ward44-model/dossier-2e"
WORK = f"{BASE}/dossier-work/b-crossmatch"
ROSTER = f"{BASE}/dossier-work/a-census/tables/donor_entity_roster.csv"
PARCELS = "/home/greenknight/ward44-model/tables/w44_parcels_stage8.csv"

SLICES = [
    ("SLICE-A", "slice-a-parcel-sales.csv",
     ["pin", "sale_date", "sale_price", "doc_no", "deed_type", "seller_name", "buyer_name", "year", "row_id"],
     ["seller_name", "buyer_name"]),
    ("SLICE-B", "slice-b-parcel-addresses.csv",
     ["pin", "pin10", "year", "owner_address_name", "mail_address_name", "prop_address_full", "row_id"],
     ["owner_address_name", "mail_address_name"]),
    ("SLICE-C", "slice-c-ptax203.csv",
     ["line_1_primary_pin", "step_4_seller_name", "step_4_buyer_name", "line_11_full_consideration",
      "line_5_instrument_type", "date_recorded", "document_number", "line_1_county"],
     ["step_4_seller_name", "step_4_buyer_name"]),
    ("SLICE-J", "context/slice-j-tax-sale-buyers.csv",
     ["tax_sale_year", "pin", "classification", "township_name", "sold_at_sale", "tax_amount_offered",
      "penalty_amount_offered", "winning_bid_percent", "buyer_name", "location_1"],
     ["buyer_name"]),
]

def norm(s):
    return re.sub(r"\s+", " ", str(s).strip()).upper()

def pin14(p):
    return re.sub(r"\D", "", str(p))

def pin10_of(p):
    d = pin14(p)
    return d[:10] if len(d) >= 10 else d

# roster join authority — entity + observed variants (skip 'see ...' pointers)
roster = pd.read_csv(ROSTER, dtype=str, keep_default_na=False)
keys = {}
for _, row in roster.iterrows():
    for fld in ("entity", "variant"):
        v = row[fld]
        if v and not v.lower().startswith("see "):
            keys.setdefault(norm(v), (row["roster_id"], row["entity"], v))

# precinct geography: pin10 -> ward_precinct (flag multi-precinct sentinels)
par = pd.read_csv(PARCELS, dtype=str, keep_default_na=False, usecols=["pin10", "ward_precinct"])
prec = {}
for p10, g in par.groupby("pin10"):
    vals = sorted(set(g["ward_precinct"].tolist()))
    prec[p10] = vals[0] if len(vals) == 1 else "AMBIGUOUS:" + "|".join(vals)

def precinct(p10):
    return prec.get(p10, "")

records = {}   # (slice, source_row_key, entity_norm) -> dict
counts = {sid: {f: 0 for f in fields} for sid, _, _, fields in SLICES}
fname_map = {sid: fname for sid, fname, _, _ in SLICES}

for sid, fname, cols, name_fields in SLICES:
    path = f"{BASE}/slices/{fname}"
    for df in pd.read_csv(path, dtype=str, keep_default_na=False, usecols=cols, chunksize=100000):
        rowkey = df["row_id"] if "row_id" in cols else pd.Series(df.index.astype(str), index=df.index)
        for c in name_fields:
            n = df[c].map(norm)
            mask = n.isin(keys)
            counts[sid][c] += int(mask.sum())
            for i in df.index[mask]:
                ent = keys[n.at[i]]
                k = (sid, rowkey.at[i], norm(n.at[i]))
                r = records.setdefault(k, {"row": df.loc[i].to_dict(), "sid": sid, "ent": ent, "fields": []})
                if c not in r["fields"]:
                    r["fields"].append(c)

FIELD_LABEL = {
    ("SLICE-B", "owner_address_name"): "OWNER-ADDRESS RECORD",
    ("SLICE-B", "mail_address_name"): "MAIL-ADDRESS RECORD",
}

def build(sid, row, ent, fields):
    pin = row.get("pin", "") or row.get("line_1_primary_pin", "")
    p10 = row.get("pin10", "") if row.get("pin10", "") else pin10_of(pin)
    p14 = pin14(pin)
    if sid == "SLICE-A":
        doc_ref, doc_type = row.get("doc_no", ""), row.get("deed_type", "")
        rec_date, year, amount = row.get("sale_date", ""), row.get("year", ""), row.get("sale_price", "")
        prov = "PARCEL SALE"
    elif sid == "SLICE-B":
        doc_ref, doc_type = "", ""
        rec_date, year, amount = "", row.get("year", ""), ""
        labels = sorted({FIELD_LABEL[("SLICE-B", f)] for f in fields})
        prov = "PARCEL ADDRESS OWNER RECORD [" + "+".join(labels) + "]"
    elif sid == "SLICE-C":
        doc_ref, doc_type = row.get("document_number", ""), row.get("line_5_instrument_type", "")
        rec_date = row.get("date_recorded", "")
        year = rec_date[:4] if rec_date else ""
        amount = row.get("line_11_full_consideration", "")
        prov = "PTAX-203 TRANSFER"
    else:  # SLICE-J
        doc_ref, doc_type = "", "TAX-SALE LIEN PURCHASE"
        rec_date = year = row.get("tax_sale_year", "")
        amount = row.get("tax_amount_offered", "")
        prov = f"TAX-SALE LIEN PURCHASE {year} PIN {pin}"
    return {
        "roster_id": ent[0], "roster_entity": ent[1], "roster_match_string": ent[2],
        "matched_source_string": row[fields[0]], "match_field": "+".join(fields),
        "source_slice": sid, "source_file": fname_map[sid], "source_row_id": row.get("row_id", ""),
        "pin14": p14, "pin10": p10, "ward_precinct": precinct(p10),
        "property_address": row.get("prop_address_full", ""),
        "document_ref": doc_ref, "document_type": doc_type, "record_date": rec_date,
        "year": year, "amount": amount, "provenance_label": prov,
        "match_basis": "EXACT-CI(trim+ws-collapse)",
    }

rows = [build(r["sid"], r["row"], r["ent"], r["fields"]) for r in records.values()]
hits = pd.DataFrame(rows)
out_cols = ["roster_id", "roster_entity", "roster_match_string", "matched_source_string",
            "match_field", "source_slice", "source_file", "source_row_id", "pin14", "pin10",
            "ward_precinct", "property_address", "document_ref", "document_type", "record_date", "year", "amount",
            "provenance_label", "match_basis"]
hits = hits[out_cols].sort_values(["roster_entity", "source_slice", "pin10", "source_row_id"])
hits.to_csv(f"{WORK}/donor_property_hits.csv", index=False)

summary = {
    "per_source_field_counts": counts,
    "hits_rows": int(len(hits)),
    "distinct_roster_entities_with_hits": int(hits["roster_entity"].nunique()),
    "distinct_roster_ids_with_hits": int(hits["roster_id"].nunique()),
    "distinct_pin10": int(hits["pin10"].nunique()),
    "per_entity": {e: {"rows": int(len(g)), "distinct_pin10": int(g["pin10"].nunique()),
                        "precincts": sorted(set(g["ward_precinct"])),
                        "pins": sorted(set(g["pin10"]))}
                    for e, g in hits.groupby("roster_entity")},
}
print(json.dumps(summary, indent=2))
json.dump(summary, open(f"{WORK}/work/join_summary.json", "w"), indent=2)
print("\nWROTE", f"{WORK}/donor_property_hits.csv", len(hits), "rows")
