#!/usr/bin/env python3
# Seat C G5 — emit the per-entity dossier sections from gated data. Appends to the dossier.
import csv, json, collections

BASE="/home/greenknight/ward44-model/dossier-2e/dossier-work"
OUT=f"{BASE}/c-assembly"
DOSSIER=f"{OUT}/donor-development-dossier.md"

hits=list(csv.DictReader(open(f"{BASE}/b-crossmatch/donor_property_hits.csv")))
hist=list(csv.DictReader(open(f"{BASE}/b-crossmatch/matched_pin_history_context.csv")))
news=list(csv.DictReader(open(f"{OUT}/donor_news_ties.csv")))
census=list(csv.DictReader(open(f"{BASE}/a-census/tables/donor_census.csv")))
data=json.load(open(f"{OUT}/dossier-data.json"))
prec={r["ward_precinct"]:r for r in csv.DictReader(open("/home/greenknight/ward44-model/tables/w44_precinct_master.csv"))}

PREC_DESC={
 "44002":"Lakeview east of Halsted, south of Belmont",
 "44005":"Lincoln Park / south Lakeview, Buckingham-Belmont corridor",
 "44009":"Lakeview east, Wellington-Diversey corridor",
 "44010":"Lakeview core, Clifton-Kenmore between Belmont and Addison",
 "44011":"Lakeview west, Racine-Southport, south of Addison",
 "44016":"Lakeview north, Greenview between Grace and Waveland",
 "44018":"Lakeview north along Broadway, Grace-Waveland",
 "44019":"Lakeview north, Grace Street corridor",
 "44021":"Lakeview central, Clark Street / Belmont corridor",
}

def prec_line(p):
    r=prec.get(p)
    if not r: return f"Precinct {p} (not in precinct master)"
    return (f"Precinct {p} (Ward {r['ward']}, precinct {r['precinct']}; "
            f"2026 registration {r['reg_2026']}, 2026 ballots {r['ballots_2026']})")

def money(v):
    try: return f"${float(v):,.2f}"
    except: return v or ""

def daterow(c):
    return c["date"]

ENT=[("DLG Management","R0024"),("Peak Properties","R0074"),("GB Property Management","R0005"),
     ("Jennifer Koehler","R0034"),("John Borovicka","R0038")]

lines=[]
for ent,rid in ENT:
    sub=[r for r in hits if r["roster_entity"]==ent]
    blocks=collections.defaultdict(list)
    for r in sub: blocks[(r["pin10"],r["ward_precinct"],r["property_address"])].append(r)
    d=data["entities"][ent]
    lines.append(f"\n---\n\n## {ent}  (`{rid}`)\n")

    # donations
    lines.append("### Donations\n")
    lines.append("| Census ID | Donor of record | Employer (filing) | Amount | Date | Reporting period | Source kind | Evidence ref |")
    lines.append("|---|---|---|---:|---|---|---|---|")
    for c in d["donation_rows"]:
        lines.append(f"| {c['census_id']} | {c['donor']} | {c.get('employer') or '—'} | {money(c['amount'])} "
                     f"| {c['date']} | {c['report_period']} | {c['source_kind']} | `{c['evidence_ref']}` |")
    lines.append(f"\n**Total across {d['donation_n']} row(s): {money(d['donation_total'])}.**")
    if ent in ("DLG Management","GB Property Management"):
        lines.append(f"\n*Attribution note:* the filings name the individual donor; the entity "
                     f"`{ent}` is the employer-of-record on that row. The link is the filing's own "
                     f"employer field, verbatim — not an inferred relationship.")
    lines.append("")

    # property
    lines.append("### In-ward property\n")
    lines.append(f"{len(sub)} exact-match parcel row(s) across {len(blocks)} distinct PIN(s).\n")
    lines.append("| PIN-10 | Address | Precinct | Years on roll | Rows | Provenance |")
    lines.append("|---|---|---|---|---:|---|")
    for (pin,p,addr),rs in sorted(blocks.items()):
        yrs=sorted({int(r["year"]) for r in rs if r["year"].strip()})
        span=f"{yrs[0]}–{yrs[-1]} ({len(yrs)} yrs)" if yrs else "—"
        provs="; ".join(sorted({r["provenance_label"] for r in rs}))
        lines.append(f"| `{pin}` | {addr or '*(no address in source row)*'} | {p} | {span} | {len(rs)} | {provs} |")
    lines.append("\n**Precinct geography:**\n")
    for p in sorted({b[1] for b in blocks}):
        lines.append(f"- {prec_line(p)}. {PREC_DESC.get(p,'')}")
    # sale/transfer detail
    sale=[r for r in sub if r["source_slice"] in ("SLICE-A","SLICE-C")]
    if sale:
        lines.append("\n**Recorded transaction detail** (SLICE-A sale / SLICE-C PTAX-203):\n")
        for r in sale:
            amount=money(r["amount"]) if r["amount"].strip() else "—"
            lines.append(f"- `{r['pin10']}` · {r['document_type'] or '—'} · doc `{r['document_ref']}` · "
                         f"recorded {r['record_date'][:10] if r['record_date'] else '—'} · consideration {amount} · "
                         f"party field: `{r['match_field']}` · {r['provenance_label']}")
    # historical
    hs=[h for h in hist if h["roster_entity"]==ent]
    if hs:
        lines.append("\n**Historical recorder activity on matched PINs** — "
                     "*context only, not name-joined; the recorder slice carries no party names.*\n")
        lines.append("| PIN-10 | Document type | Document no. | Recorded | Consideration |")
        lines.append("|---|---|---|---|---:|")
        for h in hs:
            cons=money(h["consideration_amount"]) if h["consideration_amount"].strip() else "—"
            lines.append(f"| `{h['pin10']}` | {h['document_type']} | {h['document_number']} | {h['recorded_date'][:10]} | {cons} |")
    else:
        lines.append("\n**Historical recorder activity:** none in the matched-PIN history slice for this entity.")
    lines.append("")

    # news
    ns=[n for n in news if n["roster_entity"]==ent and n["verification_status"]=="VERIFIED"]
    nq=[n for n in news if n["roster_entity"]==ent and n["verification_status"]!="VERIFIED"]
    lines.append("### News ties\n")
    if ns:
        for n in ns:
            key=(f"Development precinct: {n['dev_precinct_key']}; "
                 f"coincides with a matched donor PIN: {n['coincides_with_matched_donor_pin']}.")
            lines.append(f"- **{n['publication']}**, {n['publication_date']} — {n['development_name']}  \n"
                         f"  URL: {n['url']}  \n"
                         f"  Verbatim: \u201c{n['verbatim_sentence']}\u201d  \n"
                         f"  {key}")
    else:
        lines.append("No verified news tie naming this entity in a development context was found in the sources searched. "
                     "Negative search record is in the close report (§AMBIUNITIES/declared gaps).")
    if nq:
        lines.append(f"\n*{len(nq)} candidate tie(s) for this entity failed verification (403/bot-block) and are "
                     f"rendered ONLY in the UNVERIFIED TIER-2 appendix (§12).*")

with open(DOSSIER,"a") as f:
    f.write("\n".join(lines)+"\n")
print("appended", len(lines), "lines to dossier")
