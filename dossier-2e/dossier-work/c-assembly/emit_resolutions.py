#!/usr/bin/env python3
# Seat C G5 — RESOLUTIONS section + UNVERIFIED TIER-2 appendix (all 46 rows).
import csv, collections

BASE="/home/greenknight/ward44-model/dossier-2e/dossier-work"
OUT=f"{BASE}/c-assembly"
tier2=list(csv.DictReader(open(f"{BASE}/b-crossmatch/donor_tier2_unverified.csv")))
news=[n for n in csv.DictReader(open(f"{OUT}/donor_news_ties.csv")) if n["verification_status"]!="VERIFIED"]
roster=list(csv.DictReader(open(f"{BASE}/a-census/tables/donor_entity_roster.csv")))

L=[]
L.append("\n---\n")
L.append("## 9. RESOLUTIONS\n")
L.append("One paragraph per entity the principal named, plus every roster entity whose resolution is ")
L.append("ABSENT-DECLARED. Each paragraph states facts and the search trail only.\n")

L.append("### 9.1 Peak Properties — CONFIRMED\n")
L.append("**Donor.** \"Peak Properties\" is a donor of record: $500.00 received 12/15/2022, reporting ")
L.append("period 10/1/2022–12/31/2022, census row `C0218`, filing evidence `M-A-D2-02:P1:row119` ")
L.append("(Schedule A Part 1, Individual Contributions). The $500.00 is below the $1,000 A-1 threshold ")
L.append("and appears as an itemized Schedule A row.\n")
L.append("**In-ward property.** 41 exact-match parcel rows across 6 PINs, all from SLICE-B ")
L.append("(parcel address owner records): `1420421029` (3238 N Clifton Ave, precinct 44010, 2000–2012), ")
L.append("`1420424014` (3221 N Kenmore Ave, precinct 44010, 2000–2012), `1420327026` (1214 W Melrose St, ")
L.append("precinct 44002, 2000–2006), `1420121002` (3653 N Greenview Ave, precinct 44016, 2000–2002), ")
L.append("`1420110020` (1230 W Grace St, precinct 44019, 2016–2017), `1429215024` (1105 W Wellington Ave, ")
L.append("precinct 44009, 2000–2002). Three historical mortgage records on matched PINs are included as ")
L.append("context in the entity section (§ above).\n")
L.append("**Variants tried (case-insensitive exact substring):** \"Peak Properties\" — found; ")
L.append("\"Peak Properties LLC\", \"Peak Properties, Inc.\", \"Peak Property\", \"Peak\" — not found as ")
L.append("separate donor strings. The legal-form suffix \"LLC\" appears in public listings but not in the ")
L.append("filing; the roster evidence is the filing line (SOS registry unreachable — §6).\n")
L.append("**News.** Six verified ties (§ entity section), each keyed to its development and, where the ")
L.append("frozen ward-44 slice locates the address, to a precinct. No verified tie's development sits on ")
L.append("a matched Peak PIN.\n")

L.append("### 9.2 BJB Properties, Inc. — principal-ruled entity behind \"JBJ\"; CONFIRMED donor, ZERO in-ward hits in the frozen slices\n")
L.append("**Principal ruling.** By principal ruling of 2026-11-24, the entity intended by \"JBJ Properties\" ")
L.append("is **BJB Properties, Inc.** — the filings' exact string (\"JBJ\" is a transposition). The literal ")
L.append("string \"JBJ Properties\" remains on record as measured: ABSENT-DECLARED (§9.3).\n")
L.append("**Donor.** \"BJB Properties, Inc.\" is a donor of record: $2,000.00 received 7/17/2024, reporting ")
L.append("period 7/1/2024–9/30/2024, census row `C0507`, filing evidence `M-A-D2-09:P1:row9`. Roster row `R0003`.\n")
L.append("**In-ward property — ZERO hits.** The exact string \"BJB Properties, Inc.\" returns **no** match in ")
L.append("any frozen DONOR-role slice (SLICE-A seller/buyer names, SLICE-B owner/mail address names, ")
L.append("SLICE-C PTAX buyer/seller names, SLICE-J tax-sale buyers, dwt7-rycp additional buyers). The join ")
L.append("basis is exact-string only (trim + whitespace-collapse + uppercase; no fuzzy, no field correction); ")
L.append("a near-miss string **\"BJB Partners\"** and other variants were **not** joined. The zero is therefore ")
L.append("a measured exact-string zero on the frozen slices, not an unperformed step.\n")
L.append("**News.** Three verified ties naming BJB Properties (Astor House SRO conversion, Hotel Chateau at ")
L.append("3838 N Broadway, and the Abbott Hotel SRO context) plus one UNVERIFIED-RESOLUTION tie (a 2025 ")
L.append("six-property refinance story, 403-blocked) rendered only in the tier-2 appendix (§12). A separate ")
L.append("tie naming \"BJB Partners\" (151 N Michigan) was found but **not** attributed, because the strings ")
L.append("differ and no records check established identity.\n")

L.append("### 9.3 JBJ Properties (literal string) — ABSENT-DECLARED\n")
L.append("**Status.** No exact match for \"JBJ Properties\" (or an exact variant) exists in any queried source. ")
L.append("Recorded as an absence under the no-fuzzy rule; not converted into a near-miss.\n")
L.append("**Search trail.** Query date 2026-11-24. **5 distinct sources queried:** (1) 17 ISBE D-2 quarterly ")
L.append("reports (2022-08-26..2026-09-30) + 10 A-1 2026Q4 early reports; (2) City of Chicago lobbyist-")
L.append("contribution dataset `p9p7-vfqc` (85 rows naming LAWSON); (3) chicagopolitics.org aggregate; ")
L.append("(4) the frozen Cook County parcel slices (SLICE-A/B/C), read-only; (5) general web search. ")
L.append("**8 exact variants tried:** JBJ Properties; JBJ Property; JBJ Properties LLC; JBJ Properties, Inc.; ")
L.append("JBJ Properties Inc; JBJ Properties L.L.C.; J.B.J. Properties; JBJ. Result: 0 matches. Full trail: ")
L.append("`dossier-work/a-census/work/jbj-resolution-trail.md`.\n")
L.append("**Near-misses recorded, not attributed:** \"BJB Properties, Inc.\" ($2,000, 7/17/2024) and employer ")
L.append("strings \"JAB Real Estate\" / \"JAB Real Estate, Inc.\" are different exact strings.\n")

absent=[r for r in roster if r["resolution_status"]=="ABSENT-DECLARED" and r["roster_id"]!="R0095"]
if absent:
    L.append("\n### 9.4 Other ABSENT-DECLARED roster entities\n")
    for r in absent:
        L.append(f"- `{r['roster_id']}` {r['entity']} — {r['resolution_status']}; evidence {r['evidence_ref']}.")
else:
    L.append("\n### 9.4 Other ABSENT-DECLARED roster entities\n")
    L.append("None. The roster carries exactly one ABSENT-DECLARED row (R0095, the literal \"JBJ Properties\", §9.3). ")
    L.append("All other 94 roster rows are CONFIRMED donor rows.\n")

# --- Tier-2 appendix ---
L.append("\n---\n")
L.append("## 12. UNVERIFIED TIER-2 APPENDIX\n")
L.append(f"**Every row below is UNVERIFIED and is stated as NOT a fact.** These are near-miss string ")
L.append(f"occurrences that were deliberately **not** joined (exact match is required; no fuzzy matching), ")
L.append(f"plus the one 403-blocked news tie. {len(tier2)} tier-2 near-miss rows follow, one line each.\n")
L.append("### 12.1 Tier-2 near-miss rows (UNVERIFIED)\n")
L.append("| # | Roster ID | Roster entity | Near-miss source string | Class | Occurrences | Slices / fields | Sample PIN-10s |")
L.append("|---:|---|---|---|---|---:|---|---|")
for i,r in enumerate(tier2,1):
    pins=r["sample_pin10s"].replace(";",", ")[:60]
    L.append(f"| {i} | {r['roster_id']} | {r['roster_entity']} | {r['source_name']} | {r['near_miss_class']} "
             f"| {r['n_source_field_occurrences']} | {r['slices']} / {r['fields']} | {pins} |")

if news:
    L.append("\n### 12.2 UNVERIFIED-RESOLUTION news ties\n")
    L.append("Per charge A5, a URL that resolves 403/bot-block is **not** a pass. Each such tie is marked ")
    L.append("UNVERIFIED-RESOLUTION, its curl transcript is preserved, and it appears here only.\n")
    for n in news:
        L.append(f"- **UNVERIFIED** — {n['publication']}, {n['publication_date']}: {n['development_name']}  \n"
                 f"  URL: {n['url']}  \n"
                 f"  HTTP: {n['http_code']} (Cloudflare managed challenge). {n['fetch_note']}  \n"
                 f"  Candidate sentence (NOT verified against a 2xx body): \u201c{n['verbatim_sentence']}\u201d")
else:
    L.append("\n### 12.2 UNVERIFIED-RESOLUTION news ties\n")
    L.append("None.\n")

with open(f"{OUT}/donor-development-dossier.md","a") as f:
    f.write("\n".join(L)+"\n")
print("appended resolutions + tier2:",len(L),"lines; tier2 rows:",len(tier2))
