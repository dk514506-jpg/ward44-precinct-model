import json, csv, os, datetime

WS = "/home/greenknight/ward44-model/dossier-2e/dossier-work/a-census"
for d in ["raw/isbe_d2", "raw/socrata", "raw/chicagopolitics", "raw/sos", "work/txt", "tables", "logs"]:
    os.makedirs(os.path.join(WS, d), exist_ok=True)

reports = json.load(open(os.path.join(WS, "work/d2_reports.json")))
# chronological order oldest -> newest
def keyf(r):
    return r["period"]
reports_sorted = sorted(reports, key=lambda r: datetime.datetime.strptime(r["period"].split(" to ")[0], "%m/%d/%Y"))

cols = ["source_id","goal","source_kind","endpoint_url","query_or_id","fields_selected",
        "retrieval_ts","capture_file","sha256","row_count","status","notes"]

rows = []

def add(**kw):
    r = {c: "" for c in cols}
    r.update(kw)
    rows.append(r)

# --- PRE-LOCK-PROBE rows (transparency; performed before lock) ---
add(source_id="P-A01", goal="G0", source_kind="PRE-LOCK-PROBE",
    endpoint_url="https://data.cityofchicago.org/resource/p9p7-vfqc.json",
    query_or_id="$limit=2", fields_selected="field names only",
    retrieval_ts="2026-11-24T15:54Z", capture_file="(none; stdout probe)",
    status="PROBE", notes="Socrata p9p7-vfqc header/field probe, 2 rows, no capture.")
add(source_id="P-A02", goal="G0", source_kind="PRE-LOCK-PROBE",
    endpoint_url="https://www.elections.il.gov/CampaignDisclosure/CommitteeSearch.aspx",
    query_or_id="POST name=Lawson, ddlNameSearchType=Contains",
    fields_selected="committee name/id result rows",
    retrieval_ts="2026-11-24T15:57Z", capture_file="(none; stdout probe)",
    status="PROBE", notes="ISBE committee search; identified CommitteeID 38699 Friends of Bennett Lawson.")
add(source_id="P-A03", goal="G0", source_kind="PRE-LOCK-PROBE",
    endpoint_url="https://www.elections.il.gov/CampaignDisclosure/CommitteeDetail.aspx?ID=CBQsNdpXiSctqlX4ItDoug%3d%3d",
    query_or_id="CommitteeID 38699", fields_selected="report grid structure/pager",
    retrieval_ts="2026-11-24T15:58Z", capture_file="(none; stdout probe)",
    status="PROBE", notes="Report list structure + pager mechanism probe.")
add(source_id="P-A04", goal="G0", source_kind="PRE-LOCK-PROBE",
    endpoint_url="https://www.elections.il.gov/CampaignDisclosure/CDPDFViewer.aspx",
    query_or_id="FiledDocID=A5gasTiGP3iI3QY788pVfA== period 7/1/2026-9/30/2026",
    fields_selected="Section A totals + Schedule A Parts 1-2",
    retrieval_ts="2026-11-24T16:00Z", capture_file="work/d2_test.pdf",
    status="PROBE", notes="Single-report PDF fetched during parser development; DECLARED DEVIATION (one full report, not bulk); re-captured authoritatively under M-A-D2-17.")
add(source_id="P-A05", goal="G0", source_kind="PRE-LOCK-PROBE",
    endpoint_url="https://www.chicagopolitics.org/money/bennett-r-lawson/data.csv",
    query_or_id="GET top-donor CSV", fields_selected="top donor rows + published totals",
    retrieval_ts="2026-11-24T15:55Z", capture_file="(none; /tmp probe)",
    status="PROBE", notes="Fallback aggregate top-donor CSV probe (26 rows).")
add(source_id="P-A06", goal="G0", source_kind="PRE-LOCK-PROBE",
    endpoint_url="https://apps.ilsos.gov/corporatellc/",
    query_or_id="GET", fields_selected="reachability",
    retrieval_ts="2026-11-24T16:00Z", capture_file="(none)",
    status="PROBE", notes="SOS entity search reachability probe: 403 / HTTP2 stream error / timeout.")

# --- Substantive captures (planned; sha filled after capture) ---
add(source_id="M-A-REPORTS", goal="G0/G1", source_kind="ISBE-REPORT-GRID",
    endpoint_url="https://www.elections.il.gov/CampaignDisclosure/CommitteeDetail.aspx?ID=CBQsNdpXiSctqlX4ItDoug%3d%3d",
    query_or_id="CommitteeID 38699; page size=All (32767)",
    fields_selected="report type, reporting period, filed, pages, doc link",
    capture_file="raw/isbe_d2/committee-38699-report-grid.html",
    status="PLANNED", notes="Full filing index for committee 38699.")

n = 0
for r in reports_sorted:
    n += 1
    per = r["period"].replace(" to ", "_").replace("/", "-")
    add(source_id=f"M-A-D2-{n:02d}", goal="G1", source_kind="ISBE-D2-PDF",
        endpoint_url="https://www.elections.il.gov/CampaignDisclosure/CDPDFViewer.aspx",
        query_or_id=f"FiledDocID={r['link'].split('id=')[1]}",
        fields_selected="Section A totals; Schedule A Part 1 (individual itemized: name/address/employer/occupation/date/amount); Part 2 (transfers in)",
        capture_file=f"raw/isbe_d2/d2_{n:02d}_{per}.pdf",
        status="PLANNED", notes=f"period {r['period']}; filed {r['filed']}")

add(source_id="M-A-P9P7", goal="G1", source_kind="SOCRATA-P9P7",
    endpoint_url="https://data.cityofchicago.org/resource/p9p7-vfqc.csv",
    query_or_id="$where=upper(recipient) like '%LAWSON%'",
    fields_selected="contribution_id,period_start,period_end,contribution_date,recipient,amount,lobbyist_id,lobbyist_first_name,lobbyist_last_name,created_date",
    capture_file="raw/socrata/p9p7_lawson.csv", status="PLANNED",
    notes="All rows whose recipient string contains LAWSON (10 recipient variants).")
add(source_id="M-A-CP-CSV", goal="G1", source_kind="FALLBACK-CHICAGOPOLITICS",
    endpoint_url="https://www.chicagopolitics.org/money/bennett-r-lawson/data.csv",
    query_or_id="GET", fields_selected="top-donor aggregate rows + header note",
    capture_file="raw/chicagopolitics/cp_lawson_topdonors.csv", status="PLANNED",
    notes="Named fallback aggregate; used as CHECK/cross-reconciliation, not census_basis primary.")
add(source_id="M-A-CP-HTML", goal="G1", source_kind="FALLBACK-CHICAGOPOLITICS",
    endpoint_url="https://www.chicagopolitics.org/money/bennett-r-lawson",
    query_or_id="GET", fields_selected="published aggregates ($819,867 / 947 itemized since 2019; $58,450 / 85 lobbyist)",
    capture_file="raw/chicagopolitics/cp_lawson_page.html", status="PLANNED",
    notes="Published aggregate totals for reconciliation of the fallback source.")

p = os.path.join(WS, "source_manifest_a.csv")
with open(p, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in rows:
        w.writerow(r)
print("manifest rows:", len(rows), "->", p, "size", os.path.getsize(p))
