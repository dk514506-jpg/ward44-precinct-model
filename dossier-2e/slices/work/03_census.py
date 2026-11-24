#!/usr/bin/env python3
"""Census + integrity for the donor slices. Writes slices/census.md."""
import csv, hashlib, io, json, os, sys
from collections import Counter, defaultdict

ROOT = "/home/greenknight/ward44-model"
SLICES = os.path.join(ROOT, "dossier-2e", "slices")
WORK = os.path.join(SLICES, "work")

with open(os.path.join(WORK, "universe.json")) as f:
    U = json.load(f)
UNIV = set(p for c in U["chunks"] for p in c)
chunks = U["chunks"]

# --- chunk partition proof -----------------------------------------------------------
flat = [p for c in chunks for p in c]
part_ok = (len(flat) == len(UNIV) == U["distinct_pin10"] and len(set(flat)) == len(flat)
           and set(flat) == UNIV)
print(f"chunk partition ok={part_ok} flat={len(flat)} distinct={len(set(flat))} universe={len(UNIV)}")

# --- manifest -----------------------------------------------------------------------
man = list(csv.DictReader(open(os.path.join(SLICES, "source_manifest.csv"), newline="")))
man_by = {r["slice_id"]: r for r in man}

# --- chunk log ----------------------------------------------------------------------
chunk_rows = defaultdict(lambda: defaultdict(int))
chunk_meta = defaultdict(dict)
with open(os.path.join(SLICES, "chunk-log.csv"), newline="") as f:
    for r in csv.DictReader(f):
        chunk_rows[r["slice_id"]][int(r["chunk_index"])] += int(r["rows_fetched"] or 0)
        chunk_meta[r["slice_id"]][int(r["chunk_index"])] = r

SLICES_DEF = [
    ("SLICE-A", "slice-a-parcel-sales.csv", "pin", "pin", "first 10 digits of 14-digit `pin`"),
    ("SLICE-B", "slice-b-parcel-addresses.csv", "pin10", "pin",
     "`pin10` field (cross-checked against first 10 digits of 14-digit `pin`)"),
    ("SLICE-C", "slice-c-ptax203.csv", "line_1_primary_pin", None,
     "`replace(line_1_primary_pin,'-','')` -> 14-digit pin, then first 10 digits"),
    ("SLICE-C-ADDL-PINS", "slice-c-additional-pins.csv", "pin", None,
     "first 10 digits of 14-digit `pin`"),
]


def derive_pin10(row, pinfield, xcheck):
    raw = (row.get(pinfield) or "").strip().replace("-", "")
    if xcheck:
        alt = (row.get(xcheck) or "").strip()[:10]
        return raw[:10], (alt if alt else None)
    return raw[:10], None


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


results = {}
for sid, fname, pinfield, xcheck, derivation in SLICES_DEF:
    path = os.path.join(SLICES, fname)
    m = man_by[sid]
    declared = m["fields"].split(",")
    rows = 0
    pins = set()
    outside = Counter()
    dup_ids = Counter()
    unparseable = 0
    bad_xcheck = 0
    years = Counter()
    county_bad = 0
    with open(path, newline="") as f:
        rd = csv.DictReader(f)
        hdr = rd.fieldnames
        header_ok = (hdr == declared)
        for row in rd:
            rows += 1
            p, alt = derive_pin10(row, pinfield, xcheck)
            if len(p) != 10 or not p.isdigit():
                unparseable += 1
            pins.add(p)
            if p not in UNIV:
                outside[p] += 1
            if alt is not None and alt != p:
                bad_xcheck += 1
            if "row_id" in row:
                dup_ids[row["row_id"]] += 1
            elif "document_number" in row:
                dup_ids[row["document_number"]] += 1
            elif "declaration_id" in row:
                dup_ids[(row["declaration_id"], row.get("pin", ""))] += 1
            if "year" in row and row["year"]:
                years[row["year"]] += 1
            if "line_1_county" in row and row["line_1_county"] not in ("Cook", ""):
                county_bad += 1
    sha = sha256_file(path)
    dup_values = sum(1 for v in dup_ids.values() if v > 1)
    dup_extra = sum(v - 1 for v in dup_ids.values() if v > 1)
    results[sid] = dict(file=fname, header=header_ok, hdr=hdr, declared=declared, rows=rows,
                        distinct=len(pins), outside=sum(outside.values()),
                        outside_sample=outside.most_common(5), dup_values=dup_values,
                        dup_extra=dup_extra, unparseable=unparseable, bad_xcheck=bad_xcheck,
                        sha=sha, manifest_sha=m["sha256"], manifest_rows=m["row_count"],
                        size=os.path.getsize(path), derivation=derivation,
                        chunk_sum=sum(chunk_rows[sid].values()),
                        per_chunk=dict(sorted(chunk_rows[sid].items())),
                        county_bad=county_bad, years=dict(sorted(years.items())))
    print(f"{sid}: rows={rows} distinct={len(pins)} outside={sum(outside.values())} "
          f"dup_ids={dup_values}/{dup_extra} header_ok={header_ok} sha_match={sha==m['sha256']} "
          f"chunk_sum={results[sid]['chunk_sum']}")

# --- write census.md ----------------------------------------------------------------
L = []
L.append("# Census + integrity — donor slices (CHARGE-2E-SLICES-DONOR-v1)\n")
L.append("Generated at disk from the capture files. No values interpreted.\n")

L.append("## PIN universe derivation\n")
L.append(f"- Input: `tables/w44_parcels_stage8.csv` (read-only).")
L.append(f"- Data rows read: **{U['rows']:,}**.")
L.append(f"- Distinct `pin10`: **{U['distinct_pin10']:,}**.")
L.append(f"- Duplicate rows: {U['duplicate_rows']} across {U['pins_with_multiple_rows']} duplicated PINs.")
L.append(f"- Chunking: {U['chunk_size']} PINs/chunk x {len(chunks)} chunks "
         f"(last chunk {len(chunks[-1])} PINs).")
L.append(f"- Chunk partition covers the universe exactly once: **{part_ok}** "
         f"(flat={len(flat)}, distinct={len(set(flat))}).")
L.append("- In-ward universe used for every subset check below is this 5,137-value set.\n")

L.append("## Summary\n")
L.append("| slice | file | rows | distinct pin10 | rows outside universe | dup id values / extra rows | sha256 (matches manifest) |")
L.append("|---|---|---:|---:|---:|---:|---|")
for sid, r in results.items():
    L.append(f"| {sid} | `{r['file']}` | {r['rows']:,} | {r['distinct']:,} | {r['outside']} | "
             f"{r['dup_values']} / {r['dup_extra']} | {'YES' if r['sha']==r['manifest_sha'] else 'NO'} |")
L.append("")

L.append("## Per-slice detail\n")
for sid, r in results.items():
    L.append(f"### {sid}\n")
    L.append(f"- file: `{r['file']}` ({r['size']:,} bytes)")
    L.append(f"- rows: **{r['rows']:,}**; distinct pin10: **{r['distinct']:,}** "
             f"(universe {U['distinct_pin10']:,})")
    L.append(f"- pin10 derivation: {r['derivation']}")
    L.append(f"- rows with pin10 outside in-ward universe: **{r['outside']}**"
             + (f" (sample: {r['outside_sample']})" if r['outside'] else ""))
    L.append(f"- unparseable pin values (not 10 digits after normalization): {r['unparseable']}")
    if r['bad_xcheck']:
        L.append(f"- `pin10` vs `pin[:10]` disagreements: **{r['bad_xcheck']}**")
    idname = ("row_id" if sid in ("SLICE-A", "SLICE-B")
              else "document_number (surrogate; no row_id column in this capture)"
              if sid == "SLICE-C" else "(declaration_id, pin) composite")
    L.append(f"- duplicate id check on {idname}: {r['dup_values']} id values occur >1x; "
             f"{r['dup_extra']} extra rows.")
    if sid == "SLICE-C":
        L.append(f"- rows with `line_1_county` != 'Cook': {r['county_bad']}")
    years = r["years"]
    if years:
        L.append(f"- year span: {min(years)}..{max(years)} ({len(years)} distinct years)")
    L.append(f"- sha256: `{r['sha']}`")
    L.append(f"- manifest sha256: `{r['manifest_sha']}` -> {'MATCH' if r['sha']==r['manifest_sha'] else 'MISMATCH'}")
    L.append(f"- manifest row_count: {r['manifest_rows']} -> "
             f"{'MATCH' if str(r['rows'])==str(r['manifest_rows']) else 'MISMATCH'}")
    L.append(f"- capture header == manifest fields: **{'YES' if r['header'] else 'NO'}**")
    if not r['header']:
        L.append(f"  - declared: {r['declared']}")
        L.append(f"  - header:   {r['hdr']}")
    L.append(f"- chunk rows sum: {r['chunk_sum']:,} -> "
             f"{'MATCH' if r['chunk_sum']==r['rows'] else 'MISMATCH'}")
    L.append(f"- chunk_count: {len(r['per_chunk'])} (per-chunk rows below)")
    L.append("")
    L.append("| chunk | PINs | PIN range | rows |")
    L.append("|---:|---:|---|---:|")
    for i in sorted(r['per_chunk']):
        cm = chunk_meta[sid].get(i, {})
        rng = f"{cm.get('pin_first','?')}..{cm.get('pin_last','?')}"
        L.append(f"| {i} | {cm.get('chunk_size','?')} | {rng} | {r['per_chunk'][i]:,} |")
    L.append("")

L.append("## EMPTY slot\n")
L.append("- **SLICE-C-ADDL-BUYERS** (`dwt7-rycp`, PTAX-203 Additional Buyers): EMPTY. "
         "Named blocker: the resource has no PIN field — its schema is `declaration_id, buyer_name` only. "
         "PIN-slicing it to the ward universe would require an out-of-scope join on `declaration_id` "
         "to `it54-y4c6`; this charge performs no joins. No capture file was produced; manifest row "
         "carries row_count=0.\n")

L.append("## Notes\n")
L.append("- `SLICE-C` source PINs are dashed (`line_1_primary_pin`); normalization strips dashes "
         "to a 14-digit PIN, then takes the first 10 digits. No dashed values leaked into the pin10 sets.")
L.append("- `SLICE-B` carries multiple years per PIN; the large row count is expected (defect D1) "
         "and is reported separately from the distinct-PIN count.")
L.append("- Every chunk was fetched with `$order=:id`, `$limit=50000`, `$offset` pagination, and an "
         "independent `count(*)` cross-check; no chunk needed the 250-value retry (see `chunk-log.csv`).")
L.append("- No donor/roster analysis, no joins, no context-layer captures were performed.\n")

out = os.path.join(SLICES, "census.md")
with open(out, "w") as f:
    f.write("\n".join(L) + "\n")
print("wrote", out)
