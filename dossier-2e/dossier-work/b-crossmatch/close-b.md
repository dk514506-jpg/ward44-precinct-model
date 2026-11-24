# close-b.md — SEAT B (G3 IN-WARD CROSS-MATCH + G3c CRS VERIFICATION TIER)

- Seat: **B** (cross-match). Charge: **CHARGE-2E-DONOR-DOSSIER-v2**
  (sha `8295b4984875ee725757301f9b15fe3feb3d1ada99af8b39c73bfa63411b02b9`; THE CHARGE WINS).
- Dispatch: **DISPATCH-2E-DONOR-DOSSIER-v1** (phase SEAT B; G3 + G3c).
- Date: 2026-11-24.
- Workspace (only writable scope): `/home/greenknight/ward44-model/dossier-2e/dossier-work/b-crossmatch/`.
  No git write operations; nothing deleted; no cost figures written (orchestrator reads the session ledger).
  Every durable deliverable and CRS capture is inside this workspace. Transient pre-manifest curl
  probe files (cookie jar, initial GET HTML) were placed in the system temp directory; they are not
  deliverables and no repository file outside the workspace was written.

---

## 0. FIRST ACTION — sha verification at disk (gate precondition)

Every sha256 in `slices/REFERENCE-MANIFEST-2e.csv` (11 objects) and in Seat A's handoff
block (`a-census/close-a.md` §8; 6 artifacts) was recomputed with `sha256sum` before any
other work. **All 17 reproduce exactly. No mismatch.** (A mismatch would have been a
STOP-and-report-NOT-DONE condition; it did not occur. Nothing was re-retrieved.)

| object | manifest/handoff sha | disk sha | verdict |
|---|---|---|---|
| slice-a-parcel-sales.csv | c8f0e7e3…d6427e8d | same | MATCH |
| slice-b-parcel-addresses.csv | 34ede6da…95332135 | same | MATCH |
| slice-c-ptax203.csv | 5387576d…78281f2e | same | MATCH |
| slice-c-additional-pins.csv | dff64b63…1371e082 | same | MATCH |
| historical/slice-historical-4f2q-h3b7.csv | ef0936db…3d816c | same | MATCH |
| context/slice-e-demolitions.csv | d91cae59…85e592e5 | same | MATCH |
| context/slice-g-traffic-crashes.csv | 57661a9a…5fa3462a5 | same | MATCH |
| context/slice-i-tif-boundaries.csv | abb89b94…10fc63 | same | MATCH |
| context/slice-i-tif-projects.csv | 3ce7a1e7…5727b7 | same | MATCH |
| context/slice-j-tax-sale-buyers.csv | c5e4d265…51667cf6 | same | MATCH |
| census/w44_context_census.csv | 92f3a17c…18168de2 | same | MATCH |
| a-census/source_manifest_a.csv | 71011fc5…70c2a056 | same | MATCH |
| a-census/tables/donor_census.csv | e205c25d…e4a5bd | same | MATCH |
| a-census/tables/donor_entity_roster.csv | b278f69b…83bd643 | same | MATCH |
| a-census/work/peak-resolution-trail.md | 734a1182…ac71bc20 | same | MATCH |
| a-census/work/jbj-resolution-trail.md | d6be4d26…ec037159 | same | MATCH |
| a-census/work/sos-attempts.md | 7d04acd5…213618 | same | MATCH |

Full 64-char values in the verification transcript: `work/sha_verify.txt`.

---

## 1. Per-goal status

| goal | status | artifact |
|---|---|---|
| **G3 IN-WARD PROPERTY CROSS-MATCH (exact joins)** | **DONE** | `donor_property_hits.csv` (137 rows) |
| G3 near-miss quarantine | DONE | `donor_tier2_unverified.csv` (45 rows) |
| G3 historical activity context on matched PINs | DONE | `matched_pin_history_context.csv` (25 rows) |
| **G3c CRS VERIFICATION TIER** | **DONE (counts/limits recorded)** | `source_manifest_b.csv` + `work/crs/` + §9 |

G0/G1/G2 belong to Seat A; G4/G5/G6 belong to Seat C. Not attempted here.

**Facts-only.** An automated scan of these deliverables against the charge's A6 editorial-stem
list returns **0 hits**. The tokens `capture` / `captures` / `capture_id` appear only in the
data-provenance sense (frozen data captures, CRS capture manifest), never as an editorial claim
or characterization.

---

## 2. Inputs used (frozen; paths + shas)

- Join authority: `a-census/tables/donor_entity_roster.csv` (95 rows, sha `b278f69b…`).
- DONOR-role captures: `slices/slice-a-parcel-sales.csv` (35,985), `slices/slice-b-parcel-addresses.csv`
  (457,565), `slices/slice-c-ptax203.csv` (19,765), `slices/slice-c-additional-pins.csv` (5,213, no name fields).
- Named exceptions: SLICE-J `slices/context/slice-j-tax-sale-buyers.csv` (209) — executed per
  principal ruling; dwt7-rycp additional-buyers via `declaration_id` — see §11 GAP-1 (unperformable).
- Geography: `/home/greenknight/ward44-model/tables/w44_parcels_stage8.csv` (5,230 rows;
  `pin10`,`ward_precinct`).
- HISTORICAL: `slices/historical/slice-historical-4f2q-h3b7.csv` — used ONLY as PIN-keyed
  activity context (§10); never name-joined.

---

## 3. Join definition (exact)

**Join authority strings.** The roster's `entity` and `variant` columns (the canonical variant
table), skipping the `variant` value on R0095 (`"see jbj-resolution-trail.md"`, a pointer, not a
name). This yields 93 distinct normalized name keys across 95 roster rows. `donor` is not a
separate join surface: for PERSON/ORGANIZATION/LOBBYIST rows `donor == entity`; every
EMPLOYER-row donor person also has a PERSON roster row whose `entity` is that person, so person
names are covered exactly once through `entity`.

**EXACT means** (normalization applied identically to roster string and source field):
`strip` + collapse internal whitespace runs to one space + `upper()`. **No** punctuation removal,
**no** token reordering, **no** edit-distance/similarity, **no** field correction. A source value
matches iff its normalized form equals a normalized roster `entity`/`variant` string.

Why normalization is required (recorded, not silent): the DONOR-role sources store names
uppercase (`PEAK PROPERTIES`, `DLG MANAGEMENT`), while the roster stores Title case
(`Peak Properties`). Strict byte-equality would produce **zero** matches and would fail the
charge's explicit expectation that Peak resolve. Case-folding + whitespace collapse preserve
string identity and do not merge distinct names. See AMBIGUITY 1.

**Fields joined.**
- SLICE-A: `seller_name`, `buyer_name`
- SLICE-B: `owner_address_name`, `mail_address_name`
- SLICE-C: `step_4_seller_name`, `step_4_buyer_name`
- SLICE-J: `buyer_name` (labeled TAX-SALE LIEN PURCHASE with year + PIN)
- SLICE-C-ADDL-PINS: no name field → not a join surface (PIN/declaration bridge only).
- HISTORICAL / CONTEXT-role objects: never name-joined (JOIN ROLE RULE).

**Grain and de-duplication.** One output row per (source row × roster entity). When the same
SLICE-B source row matches on both `owner_address_name` and `mail_address_name` for the same
entity, they are merged into one row with `match_field = owner_address_name+mail_address_name`.
Per-field occurrence counts are reported separately in §5.

**PIN normalization / precinct.** pin14 = digits only; pin10 = first 10 digits. Precinct from
`w44_parcels_stage8.csv` (pin10 → `ward_precinct`). Two sentinel pin10 values carry multiple
precincts in the parcels file (`1420999001` → 7, `1421999001` → 2); none of the 14 matched PINs
is affected. The rule would emit `AMBIGUOUS:<list>` if one were.

**declaration_id exception.** Cannot be executed on frozen material; see GAP-1 (§11) and AMBIGUITY 4.

---

## 4. Join code run (verbatim)

File: `dossier-work/b-crossmatch/join_g3.py` (sha256 `9198edc3…4219cb7` when this close was
drafted; recomputed in §12). Reproduced below exactly.

```python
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
```

Reproducibility: two consecutive runs produced byte-identical `donor_property_hits.csv`
(sha `599bbeb3…` both runs).

---

## 5. Match counts per source and field

Field-occurrence counts (a source row matching on both B fields counts once per field):

| slice | field | exact matches |
|---|---|---:|
| SLICE-A | seller_name | 1 |
| SLICE-A | buyer_name | 0 |
| SLICE-B | owner_address_name | 135 |
| SLICE-B | mail_address_name | 132 |
| SLICE-C | step_4_seller_name | 1 |
| SLICE-C | step_4_buyer_name | 0 |
| SLICE-J | buyer_name | 0 |
| **total field occurrences** | | **269** |

After row-level de-duplication (owner+mail on the same source row merged):
**137 hit rows**, **5 distinct roster entities**, **5 distinct roster_ids**, **14 distinct pin10**.

SLICE-B: 267 field occurrences collapse to 135 distinct source rows (132 mail matches were the
same rows as owner matches).

---

## 6. Confirmed in-ward activity (exact hits)

| roster_id | entity | rows | distinct pin10 | precincts | PINs (pin10) |
|---|---|---:|---:|---|---|
| R0074 (also R0094) | Peak Properties | 41 | 6 | 44002, 44009, 44010, 44016, 44019 | 1420110020, 1420121002, 1420327026, 1420421029, 1420424014, 1429215024 |
| R0024 | DLG Management | 79 | 5 | 44021, 44005 | 1420426032, 1420426033, 1420426039, 1420427031, 1421308036 |
| R0005 | GB Property Management | 12 | 1 | 44018 | 1428111050 |
| R0034 | Jennifer Koehler | 3 | 1 | 44019 | 1420215046 |
| R0038 | John Borovicka | 2 | 1 | 44011 | 1420412051 |

Addresses (SLICE-B owner records):
- Peak: 1230 W GRACE ST (44019), 3653 N GREENVIEW AVE HSE (44016), 1214 W MELROSE ST (44002),
  3238 N CLIFTON AVE (44010), 3221 N KENMORE AVE 1FRT (44010), 1105 W WELLINGTON AVE (44009).
  Owner-address years span 2000–2012 and 2016–2017.
- DLG: 3238 N CLARK ST 1, 3230 N CLARK ST 2, 916 W BELMONT AVE B, 802 W BELMONT AVE (44021),
  720 W BUCKINGHAM PL (44005). Years 2007–2026.
- GB: 2928 N BROADWAY ST (44018). Years 2015–2026.
- Jennifer Koehler: 1153 W GRACE ST 1N (44019). Years 2004–2006.
- John Borovicka: PIN 1420412051 (44011) — SELLER in a Warranty deed recorded 2016-02-16
  (SLICE-A doc 1605546070, $557,500) and the same transfer in SLICE-C PTAX-203
  (doc 1605546070D, recorded 2016-02-24, $557,500). Two independent captures corroborate one sale.

Note on field meaning: SLICE-B `owner_address_name`/`mail_address_name` are the owner/mailing name
recorded for the parcel address record for that year (D2-style caveat applies: this is the name of
record for that year, not an ownership adjudication). These are DONOR-role captures per the charge.

---

## 7. Named-entity property resolution (Peak / JBJ / BJB / JAB)

- **Peak Properties — CONFIRMED (exact).** `PEAK PROPERTIES` matches exactly on 6 in-ward PINs
  (41 source rows, SLICE-B), precincts 44002/44009/44010/44016/44019 (rows R0074/R0094).
  Independently, the near-miss `PEAK PROPERTIES LLC` is **quarantined, not joined**
  (143 SLICE-B field occurrences; see §8) — reported as UNVERIFIED only.
- **JBJ Properties — ABSENT in property captures.** The exact roster string `JBJ Properties`
  (R0095, ABSENT-DECLARED) has **zero** exact matches and **zero** token near-misses in
  SLICE-A/B/C/J. No JBJ property attribution exists in the frozen captures.
- **BJB Properties, Inc. — ABSENT in property captures.** The exact roster string
  `BJB Properties, Inc.` (R0003, a distinct donor, not JBJ) has zero exact matches and zero
  near-misses in the DONOR slices. (CRS full-text returned 4 county-wide documents but 0 exact
  grantor/grantee parties; see §9.)
- **JAB Real Estate / JAB Real Estate, Inc. — no exact hits.** The near-miss
  `JAB REAL ESTATE  OPPOR` (`JAB REAL ESTATE OPPORTUNITY…`, 8 SLICE-B occurrences) is quarantined
  in tier-2, not joined.

---

## 8. Tier-2 near-misses (`donor_tier2_unverified.csv`, 45 rows)

Mechanical, **non-joining** classifier over source names that are **not** exact matches:
tokenize (uppercase; treat `.` `,` `&` as separators), then class = `TOKEN-SET-EQUAL`
(same tokens, different order/punctuation), `SOURCE-SUPERSET` (source = roster name + extra
tokens), or `SOURCE-SUBSET` (source drops tokens). A shared token of length ≥ 3 is required.
Each row is a review-queue aggregate: roster entity, source name, class, field-occurrence count,
slices/fields, up to 5 sample pin10s, and the note "NEAR-MISS ONLY - NOT JOINED".

Counts: SOURCE-SUPERSET 25, TOKEN-SET-EQUAL 14, SOURCE-SUBSET 6.

Notable quarantined items: `PEAK PROPERTIES LLC` (143 occ), `ICM PROPERTIES INC` /
`ICM PROPERTIES` (619/184), `GEORGE LOUKAS` (331), `MANGAN BUILDERS` (145), `DAVID GASSMAN` (95),
`ARTHUR PARIS` (66), `WILLIAM SILVERSTEIN` (37), `JAB REAL ESTATE  OPPOR` (8),
`JOHN L BOROVICKA` (4), person token-reorders (e.g., `FRANCIS CAMPISE` ↔ `Campise, Francis`).

**Deliberate exclusions (documented, not silent):** single-token source names that are proper
subsets of a multi-token roster string are not treated as near-misses (a lone generic token is
not a name variant). Excluded: `CHICAGO`, `STREET`, ` LLC`, `KEVIN`, `PARIS`, `LOUKAS`
(mapped to their roster entities). They remain in the raw captures; they are simply not carried
as tier-2 rows. Abbreviation fuzzing (e.g., `CONST`≈`CONSTRUCTION`) is intentionally **not**
performed, so `O'NEILL & SONS CONST` is not captured (the exact `O'NEILL AND SONS CONSTRUCTION`
string does not occur in any source).

---

## 9. G3c CRS verification tier

**Method (per charge).** For each entity: GET `https://crs.cookcountyclerkil.gov/Search`
(cookie jar + `__RequestVerificationToken`), then POST `/Search?strAction=Search` with
`inputField=<entity>` + `submitButton=FullSearch`, follow the 302 to
`/Search/Result?id1=<entity>`, and parse the free index summary ("Total Documents", page count,
first-page rows). **Courtesy delay 3 s between search submissions.** Free index summaries only:
no document images opened, nothing added to the cart, no bulk download. Raw result HTML for every
query is preserved under `work/crs/` and pinned (sha256) in `source_manifest_b.csv`.

**Query set.** 93 distinct roster entity strings = 88 zero-frozen-hit entities + the 5
confirmed-hit entities (cross-verification sample). One string per entity (the exact roster
`entity` string). Exception: `O'Neill and Sons Construction` returned a server error page for the
apostrophe form; **one** polite retry used `ONEILL AND SONS CONSTRUCTION` (both strings recorded;
the retry returned 0 documents).

**Results: 93/93 queries returned HTTP 200 result/index pages — no block, no 403, no rate-limit.**
- 12 queries returned **0 documents** (incl. **JBJ Properties** → 0; **GRG Holdings**;
  Gibbons Properties Management; HNTB Holdings Ltd. PAC; LTF Properties; Landrosh Development LLC;
  Loukas, Dino; Mangan Builders Inc.; Mary Minaghan Dba Mkm Services; O'Neill and Sons Construction;
  The Inland Real Estate Group; Victorian Independent Properties LLC).
- 21 queries paginated beyond one page (>100 docs); for those, exact-party counts are over
  **page 1 only** (total document count is the full index count).
- 7 entities had at least one **exact grantor/grantee** row on page 1 (a county-wide recorder
  verification signal — NOT a ward property hit):

| roster_id | entity | CRS total docs | pages | exact grantor | exact grantee |
|---|---|---:|---|---:|---:|
| R0074 | Peak Properties | 58 | 1/1 | 4 | 2 |
| R0009 | Contemporary Concepts Inc | 17 | 1/1 | 7 | 6 |
| R0082 | Skender Construction LLc | 36 | 1/1 | 1 | 10 |
| R0080 | Beal Properties | 17 | 1/1 | 0 | 8 |
| R0001 | Aberdeen Construction | 101 | 1/2 | 0 | 5 |
| R0026 | George Loukas Real Estate | 2 | 1/1 | 0 | 1 |
| R0071 | Urban Markets Inc | 24 | 1/1 | 2 | 1 |

**Cross-verification of confirmed hits:** Peak Properties → 58 CRS documents with 4 exact-grantor
and 2 exact-grantee rows on page 1, corroborating Peak's presence in the recorder index.
DLG Management → 4 docs (0 exact parties p.1); GB Property Management → 5 (0); Jennifer Koehler
→ 25 (0); John Borovicka → 22 (0). Full-text recall returns mentions beyond exact parties, so a
non-zero total with 0 exact parties is not a party match.

**Named entities:** JBJ Properties → **0** CRS documents (independent support for ABSENT);
BJB Properties, Inc. → 4 documents, 0 exact grantor/grantee parties on page 1.

**Limits.** CRS search is county-wide full-text (not ward-scoped) and is used only as the
verification tier; its counts are **not** written to `donor_property_hits.csv` (acceptance A4
requires that file to contain only exact matches against the frozen captures). Multi-page totals
are index counts; exact-party tallies are page-1 only. Largest result sets were generic terms
(e.g. `Compass` 11,541 docs, `Joyce, Michael` 3,487, `Baird & Warner` 2,884) — expected for
surname/common-word strings. No capture was purchased; no image was requested.

**Full per-query record (all 93; mirrors `source_manifest_b.csv`).** `exact g/g` = exact
grantor/grantee rows on page 1 (blank meaning 0/0 is shown as `0/0`). `pages` = page 1 of N.

| # | entity | strings tried | CRS total docs | pages | exact g/g |
|---:|---|---|---:|---|---|
| 1 | Aberdeen Construction | Aberdeen Construction | 101 | 1/2 | 0/5 |
| 2 | Agnieszka Plecka | Agnieszka Plecka | 19 | 1/1 | 0/0 |
| 3 | BJB Properties, Inc. | BJB Properties, Inc. | 4 | 1/1 | 0/0 |
| 4 | Baird & Warner | Baird & Warner | 2884 | 1/29 | 0/0 |
| 5 | Beal Properties | Beal Properties | 17 | 1/1 | 0/8 |
| 6 | Berkowitz, Greg | Berkowitz, Greg | 79 | 1/1 | 0/0 |
| 7 | Blitz, David | Blitz, David | 21 | 1/1 | 0/0 |
| 8 | BlitzLake | BlitzLake | 14 | 1/1 | 0/0 |
| 9 | Breheny, Mike | Breheny, Mike | 12 | 1/1 | 0/0 |
| 10 | Broderick, William | Broderick, William | 205 | 1/3 | 0/0 |
| 11 | Bushman Construction | Bushman Construction | 1 | 1/1 | 0/0 |
| 12 | Bushman, Matt | Bushman, Matt | 50 | 1/1 | 0/0 |
| 13 | Campise, Francis | Campise, Francis | 124 | 1/2 | 0/0 |
| 14 | Castleview Construction | Castleview Construction | 26 | 1/1 | 0/0 |
| 15 | Chicago Hotel Collection | Chicago Hotel Collection | 3 | 1/1 | 0/0 |
| 16 | Cocagne, David | Cocagne, David | 16 | 1/1 | 0/0 |
| 17 | Compass | Compass | 11541 | 1/100 | 0/0 |
| 18 | Concord Capital | Concord Capital | 138 | 1/2 | 0/0 |
| 19 | Contemporary Concepts Inc | Contemporary Concepts Inc | 17 | 1/1 | 7/6 |
| 20 | Donna Pugh | Donna Pugh | 25 | 1/1 | 0/0 |
| 21 | Fifield Co | Fifield Co | 307 | 1/4 | 0/0 |
| 22 | Fifield, Chris | Fifield, Chris | 44 | 1/1 | 0/0 |
| 23 | Fred Lebed | Fred Lebed | 52 | 1/1 | 0/0 |
| 24 | GRG Holdings | GRG Holdings | 0 | 1/1 | 0/0 |
| 25 | Gabriela Manzanares Jule | Gabriela Manzanares Jule | 2 | 1/1 | 0/0 |
| 26 | Gassman, David | Gassman, David | 179 | 1/2 | 0/0 |
| 27 | George Loukas Real Estate | George Loukas Real Estate | 2 | 1/1 | 0/1 |
| 28 | Gibbons Properties Management | Gibbons Properties Management | 0 | 1/1 | 0/0 |
| 29 | Glascott, Kyle | Glascott, Kyle | 29 | 1/1 | 0/0 |
| 30 | Guy Chipparoni | Guy Chipparoni | 67 | 1/1 | 0/0 |
| 31 | HNTB Holdings Ltd. PAC | HNTB Holdings Ltd. PAC | 0 | 1/1 | 0/0 |
| 32 | Hubbard Street Group | Hubbard Street Group | 80 | 1/1 | 0/0 |
| 33 | ICM Properties, Inc | ICM Properties, Inc | 20 | 1/1 | 0/0 |
| 34 | JAB Real Estate | JAB Real Estate | 22 | 1/1 | 0/0 |
| 35 | JAB Real Estate, Inc. | JAB Real Estate, Inc. | 11 | 1/1 | 0/0 |
| 36 | JBJ Properties | JBJ Properties | 0 | 1/1 | 0/0 |
| 37 | Jann, James | Jann, James | 256 | 1/3 | 0/0 |
| 38 | Jennifer Kunde | Jennifer Kunde | 12 | 1/1 | 0/0 |
| 39 | Jerome Schain | Jerome Schain | 22 | 1/1 | 0/0 |
| 40 | Jerry Mickelson | Jerry Mickelson | 20 | 1/1 | 0/0 |
| 41 | John Daley | John Daley | 353 | 1/4 | 0/0 |
| 42 | John Doerrer | John Doerrer | 28 | 1/1 | 0/0 |
| 43 | John Dunn | John Dunn | 1199 | 1/12 | 0/0 |
| 44 | Jonathan Buckner | Jonathan Buckner | 3 | 1/1 | 0/0 |
| 45 | Joyce, Michael | Joyce, Michael | 3487 | 1/35 | 0/0 |
| 46 | Kevin Sherlock | Kevin Sherlock | 18 | 1/1 | 0/0 |
| 47 | LTF Properties | LTF Properties | 0 | 1/1 | 0/0 |
| 48 | Landrosh Development LLC | Landrosh Development LLC | 0 | 1/1 | 0/0 |
| 49 | Landrosh, Patrick | Landrosh, Patrick | 59 | 1/1 | 0/0 |
| 50 | Lara Dailey | Lara Dailey | 8 | 1/1 | 0/0 |
| 51 | Lissa Druss | Lissa Druss | 60 | 1/1 | 0/0 |
| 52 | Liz Butler | Liz Butler | 15 | 1/1 | 0/0 |
| 53 | Loukas Development | Loukas Development | 1 | 1/1 | 0/0 |
| 54 | Loukas, Aristithis | Loukas, Aristithis | 53 | 1/1 | 0/0 |
| 55 | Loukas, Dino | Loukas, Dino | 0 | 1/1 | 0/0 |
| 56 | Mangan Builders Inc. | Mangan Builders Inc. | 0 | 1/1 | 0/0 |
| 57 | Mangan Homes | Mangan Homes | 12 | 1/1 | 0/0 |
| 58 | Mangan, John W | Mangan, John W | 322 | 1/4 | 0/0 |
| 59 | Mangan, Robert | Mangan, Robert | 190 | 1/2 | 0/0 |
| 60 | Mary Minaghan Dba Mkm Services | Mary Minaghan Dba Mkm Services | 0 | 1/1 | 0/0 |
| 61 | McLinden, John | McLinden, John | 213 | 1/3 | 0/0 |
| 62 | Mendoza Family Holdings | Mendoza Family Holdings | 20 | 1/1 | 0/0 |
| 63 | Michael Alvarez | Michael Alvarez | 300 | 1/3 | 0/0 |
| 64 | Michael Daley | Michael Daley | 193 | 1/2 | 0/0 |
| 65 | Michael Ezgur | Michael Ezgur | 95 | 1/1 | 0/0 |
| 66 | Michael Ruemmler | Michael Ruemmler | 6 | 1/1 | 0/0 |
| 67 | Millard, Drew | Millard, Drew | 3 | 1/1 | 0/0 |
| 68 | North River Properties | North River Properties | 68 | 1/1 | 0/0 |
| 69 | O'Neill and Sons Construction | O'Neill and Sons Construction; ONEILL AND SONS CONSTRUCTION | 0 | 1/1 | 0/0 |
| 70 | Paris, Arthur | Paris, Arthur | 77 | 1/1 | 0/0 |
| 71 | Pat Doerr | Pat Doerr | 32 | 1/1 | 0/0 |
| 72 | Patrick Carey | Patrick Carey | 355 | 1/4 | 0/0 |
| 73 | Pizer, Jonathan | Pizer, Jonathan | 47 | 1/1 | 0/0 |
| 74 | Reyahd Kazmi | Reyahd Kazmi | 14 | 1/1 | 0/0 |
| 75 | Rolando Acosta | Rolando Acosta | 55 | 1/1 | 0/0 |
| 76 | Scott Weiner | Scott Weiner | 60 | 1/1 | 0/0 |
| 77 | Silverstein, William | Silverstein, William | 280 | 1/3 | 0/0 |
| 78 | Skender Construction LLc | Skender Construction LLc | 36 | 1/1 | 1/10 |
| 79 | The Inland Real Estate Group | The Inland Real Estate Group | 0 | 1/1 | 0/0 |
| 80 | Thomas Raines | Thomas Raines | 51 | 1/1 | 0/0 |
| 81 | Tiffany Sostrin | Tiffany Sostrin | 6 | 1/1 | 0/0 |
| 82 | Tyler Manic | Tyler Manic | 46 | 1/1 | 0/0 |
| 83 | Urban Markets Inc | Urban Markets Inc | 24 | 1/1 | 2/1 |
| 84 | Vermilion Development | Vermilion Development | 5 | 1/1 | 0/0 |
| 85 | Victorian Independent Properties LLC | Victorian Independent Properties LLC | 0 | 1/1 | 0/0 |
| 86 | Voshel, Anne | Voshel, Anne | 115 | 1/2 | 0/0 |
| 87 | Welch, Kit | Welch, Kit | 2 | 1/1 | 0/0 |
| 88 | Winick, Adam | Winick, Adam | 279 | 1/3 | 0/0 |
| 89 | DLG Management | DLG Management | 4 | 1/1 | 0/0 |
| 90 | GB Property Management | GB Property Management | 5 | 1/1 | 0/0 |
| 91 | Jennifer Koehler | Jennifer Koehler | 25 | 1/1 | 0/0 |
| 92 | John Borovicka | John Borovicka | 22 | 1/1 | 0/0 |
| 93 | Peak Properties | Peak Properties | 58 | 1/1 | 4/2 |

---

## 10. Historical activity context on matched PINs (`matched_pin_history_context.csv`, 25 rows)

SLICE-HISTORICAL was filtered to the 14 matched pin10 values and is reported **only** as
PIN-keyed activity context (never name-joined; HISTORICAL carries no party names). All 25 rows
fall in 2013–2015: MORTGAGE 19, QUIT CLAIM DEED 4, CORRECTED MORTGAGE 1, LIS PENDENS FORECLOSURE 1.
Examples: DLG PIN 1421308036 mortgage $2,100,000 (2014-11-26); Jennifer Koehler PIN 1420215046
multiple 2013 mortgages/quit-claims; Peak and GB PINs also carry 2013–2015 mortgages/quit-claims.
Granularity caveat: pin10 groups multiple 14-digit unit PINs, so context at pin10 includes all
units in the 10-digit block (see AMBIGUITY 9). File is supporting evidence for Seat C; it is not
a promoted dossier table and is NOT part of the exact-name hits file.

---

## 11. Declared gaps (named blockers)

- **GAP-1 (G3 exception (i), dwt7-rycp additional-buyers recovery) — NOT PERFORMABLE on frozen
  material.** The charge says dwt7-rycp buyer names join to the main PTAX capture via
  `declaration_id` "present in both captured files." At disk: (a) the frozen reference set
  contains **no dwt7-rycp capture** — the slices seat declared `SLICE-C-ADDL-BUYERS` (dwt7-rycp,
  schema `declaration_id,buyer_name`) **EMPTY**, named blocker "no PIN field; slicing would
  require an out-of-scope join" (`slices/close-report-slices.md` §5, `slices/census.md`);
  (b) `slice-c-ptax203.csv` (it54-y4c6) has **no `declaration_id` column** and no
  additional-buyer-name field. Moreover, the one PTAX companion that was captured
  (`slice-c-additional-pins.csv` = ay2h-5hx3) carries `declaration_id` → `pin` but **no buyer
  name**, so even that PIN/declaration bridge exposes no additional name-join surface. Therefore
  no dwt7-rycp buyer-name surface exists in the frozen inputs and the recovery cannot run without
  retrieval, which is forbidden. **Not fabricated; declared.**
- **GAP-2 — No permit/applicant name surface.** The verified permit table R3-permits.csv carries
  no applicant/owner names (charge front matter), so "permit ref" joins are impossible; property
  attribution rests on parcel sales, PTAX-203, and parcel-address owner captures. Charge-acknowledged.
- **GAP-3 — Roster variant completeness.** SOS registry was unreachable for Seat A, so roster
  variants are only the ISBE-observed strings (charge D3). Seat B does not re-attempt SOS.
- **GAP-4 — CRS is county-wide full-text, not ward-scoped.** CRS is a verification tier only;
  its counts are NOT property hits and are not written to `donor_property_hits.csv`. When a
  query returns >1 page, exact-party counts are over **page 1 only** (page size 100); the total
  document count is the full index count. See §9.
- **GAP-5 — pin10 granularity.** Historical/context linkage is at pin10 (the frozen slices' and
  the parcels file's grain); a 10-digit PIN can span several 14-digit unit PINs.

---

## 12. AMBIGUITIES (both readings + evidence + reading taken)

1. **"Exact match" vs case/spacing.** Strict byte-equality (roster Title case vs uppercase
   sources) would produce **0** matches, including Peak, contradicting the charge's explicit
   expectation that Peak resolve. Reading taken: exact identity after case-fold + trim +
   internal-whitespace collapse; **no** punctuation stripping, token reordering, or similarity.
   Strict-equality count is 0; normalized-exact count is 269 field occurrences / 137 rows.
2. **Roster "entity" vs "donor" as the join string.** Taken: `entity` + `variant` (the charge's
   "roster entity strings" and the roster's own canonical variant columns). `donor` adds no
   coverage because every employer-row donor person has a PERSON row whose `entity` equals the
   donor string (verified across all 24 employer rows).
3. **SLICE-B owner vs mail double-count.** Taken: merge both fields per source row (one hit row),
   report per-field counts separately. Alternative (two rows per record) rejected as double-counting.
4. **declaration_id exception premise.** Charge asserts `declaration_id` is "present in both
   captured files"; at disk it is present only in the additional-PINS file (which has no names),
   and absent from the main PTAX capture. Taken: declare unperformable (GAP-1); never re-retrieve.
5. **Single-token generic near-misses.** Taken: exclude lone generic tokens from the tier-2 file
   (documented list in §8); do not attribute.
6. **Precinct sentinel conflicts.** Parcels pin10 `1420999001` (7 precincts) and `1421999001`
   (2) are multi-valued. Taken: no matched PIN hits them; the code would emit `AMBIGUOUS:<list>`.
7. **SLICE-B multiple years per PIN.** Taken: row-level hits retain per-year source rows; distinct
   PIN counts reported alongside.
8. **SLICE-J zero result.** The principal-ruling join was executed in full; it yields **0** exact
   matches (no roster entity bought a ward tax lien in the frozen J slice). Reported as a true zero.
9. **Historical pin10 grouping.** Taken: context keyed at pin10 (matches frozen grain); noted that
   sub-parcel 14-digit units are thereby grouped.
10. **Historical physical vs logical rows.** The slice's multi-line `location` field yields 16,549
    physical lines / 6,980 logical rows (seat-declared); pandas parsed 6,980 logical rows; the
    25 matched-PIN rows are logical records.

---

## 13. HANDOFF (orchestrator gates shas before Seat C launches)

| artifact | path (relative to b-crossmatch) | sha256 | rows |
|---|---|---|---|
| donor property hits | `donor_property_hits.csv` | `599bbeb355d38af520707ebcc361ac65746b5fb38e8bde45ce990b1128989f60` | 137 |
| tier-2 unverified | `donor_tier2_unverified.csv` | `806d8aa1defa992d69763c7ac33338be2b7d881b5410f37878be0613a43f6163` | 45 |
| historical context (support) | `matched_pin_history_context.csv` | `3bfb550513158eeb70abda8e443507e97dfe0ee70949c74c1b8c5db9442c7078` | 25 |
| CRS capture manifest | `source_manifest_b.csv` | `aa28477eff4646e34a01da5c81ddc742e6c6f3a5149b8e0eca099ffb3e58a221` | 93 |
| close report | `close-b.md` | (this file) | — |

One-line goal status: **G3 DONE** (137 exact hits, 5 entities, 14 PINs; join code printed;
byte-reproducible). **G3c DONE** (93 polite per-entity CRS free-index queries; counts and
limitations in §9; no bulk/images/cart; no block encountered). No cost figures written.

Seat C inputs: `donor_property_hits.csv` (promote to `tables/`), `donor_tier2_unverified.csv`
(promote to `tables/`; render as UNVERIFIED only), and optionally
`matched_pin_history_context.csv` as labeled PIN-history context.
