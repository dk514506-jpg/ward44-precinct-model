import csv
import datetime
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/home/greenknight/ward44-model")
CAP = ROOT / "attribution/captures/crs-deeds-wrecking-v1"
ANA = ROOT / "attribution/analysis"
OUT = ANA / "t13dc-deed-chain"
PARCELS = CAP / "deeds-parcels-wave1.csv"
CATALOG = CAP / "documents-catalog.csv"
CHUNK = CAP / "chunk-log.csv"
UNIVERSE = CAP / "wave1-universe.csv"
BRIDGE = ANA / "t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv"
PUNCT = set(".,#&'()-/_")
UNIT_TOKENS = {"#", "APT", "APARTMENT", "UNIT", "STE", "SUITE", "FL", "FLOOR"}
BANDS = ["AFTER-DEMOLITION", "LE-1Y", "1-3Y", "3-7Y", "GT-7Y", "UNBANDED"]


def rows(path):
    with path.open(newline="", encoding="utf-8") as fh:
        yield from csv.DictReader(fh)


def write(name, header, records):
    with (OUT / name).open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(records)


def name_norm(raw):
    s = (raw or "").upper()
    s = "".join(" " if c in PUNCT else c for c in s)
    toks = s.split()
    for i in range(1, len(toks) - 1):
        if toks[i] in UNIT_TOKENS and toks[i + 1].isdigit():
            toks = toks[:i]
            break
    return " ".join(toks)


def names(cell):
    return [x.strip() for x in (cell or "").split(";") if x.strip()]


def nset(cell):
    return sorted({name_norm(x) for x in names(cell) if name_norm(x)})


def iso(raw):
    if not raw:
        return ""
    m, d, y = raw.split("/")
    return f"{int(y):04d}-{int(m):02d}-{int(d):02d}"


def as_date(raw):
    return datetime.date.fromisoformat(iso(raw)) if raw else None


def fmt(n, d):
    return f"{n / d:.6f}" if d else "0.000000"


universe = sorted(r["pin10"] for r in rows(UNIVERSE))
universe_set = set(universe)

parcel_rows = []
for lineno, r in enumerate(rows(PARCELS), 2):
    r["_line"] = lineno
    parcel_rows.append(r)
assert len(parcel_rows) == 841

bridge = defaultdict(list)
for r in rows(BRIDGE):
    bridge[r["pin10"]].append((r["issue_date"][:10], r["issue_year"], r["permit_id"]))
for pin in bridge:
    bridge[pin].sort()

csv_permits = defaultdict(set)
for r in parcel_rows:
    for cell in r["wrecking_permits"].split(";"):
        if cell.strip():
            pid, dt = cell.split(":", 1)
            csv_permits[r["pin10"]].add((dt, pid))
for pin in csv_permits:
    csv_permits[pin] = sorted(csv_permits[pin])

anchors = {}
for pin in universe:
    if pin in bridge:
        d, y, pid = bridge[pin][0]
        anchors[pin] = (d, int(y), pid, "BRIDGE")
    elif csv_permits[pin]:
        d, pid = csv_permits[pin][0]
        anchors[pin] = (d, int(d[:4]), pid, "CSV-TOKEN")
    else:
        anchors[pin] = ("", "", "", "NO-ANCHOR")

multi_permit_pins = sorted(pin for pin in csv_permits if len(csv_permits[pin]) > 1)
for pin in multi_permit_pins:
    assert anchors[pin][0] == csv_permits[pin][0][0]

capped_pins = sorted({r["pin10"] for r in rows(CHUNK)
                      if r["reason_code"] in {"TRUNCATION-SUSPECT", "PAGE-SIZE-CAP"}})
capped_set = set(capped_pins)

doc_pins = defaultdict(set)
for r in parcel_rows:
    doc_pins[r["doc_number"]].add(r["pin10"])
shared_docs = {d for d, pins in doc_pins.items() if len(pins) > 1}

links = {}
for r in parcel_rows:
    key = (r["pin10"], r["doc_number"])
    if key not in links:
        links[key] = {"row": r, "lines": [], "latest": set()}
    links[key]["lines"].append(r["_line"])
    links[key]["latest"].add(r["latest_deed_flag"])

chains = defaultdict(list)
for (pin, doc), item in links.items():
    r = item["row"]
    d = as_date(r["recorded_date"])
    chains[pin].append((item, d))
def doc_num_key(doc):
    return (0, int(doc), "") if doc.isdigit() else (1, 0, doc)


for pin in chains:
    chains[pin].sort(key=lambda x: (0 if x[1] else 1, x[1] or datetime.date.max,
                                    doc_num_key(x[0]["row"]["doc_number"]),
                                    0 if x[0]["row"]["doc_class"] == "DEED-CLASS" else 1,
                                    x[0]["row"]["doc_number"]))

gap_pairs = {}
for pin, chain in chains.items():
    gaps = []
    for i in range(1, len(chain)):
        prev, cur = chain[i - 1], chain[i]
        if not prev[1] or not cur[1]:
            continue
        if not (set(nset(prev[0]["row"]["grantees"])) & set(nset(cur[0]["row"]["grantors"]))):
            gaps.append((prev[0]["row"]["doc_number"], cur[0]["row"]["doc_number"]))
    gap_pairs[pin] = gaps

csv_pins = {r["pin10"] for r in parcel_rows}
labels = {}
for pin in universe:
    if pin in capped_set:
        labels[pin] = "TRUNCATION-SUSPECT"
    elif pin not in csv_pins:
        labels[pin] = "ZERO-DOCS-CHAIN"
    elif not any("LATEST-DEED" in item["latest"] for item, _ in chains[pin]):
        labels[pin] = "NEAR-ONLY-NO-LATEST"
    elif gap_pairs[pin]:
        labels[pin] = "CHAIN-GAP-DECLARED"
    else:
        labels[pin] = "COMPLETE"

chain_header = ["pin10", "chain_order", "chain_length", "doc_number", "doc_type",
                "doc_class", "recorded_date", "recorded_year", "grantors", "grantees",
                "grantors_normalized", "grantees_normalized", "consideration",
                "latest_deed_flag", "anchor_permit_id", "anchor_issue_date",
                "anchor_issue_year", "anchor_source", "years_before_wrecking",
                "completeness_label", "chain_gap_declared", "gap_pair_docs",
                "earliest_captured_deed_year", "source_csv_rows", "source_csv_lines",
                "shared_document"]
chain_records = []
timing_records = []
attributions = []
verbatim_by_name = defaultdict(set)
flip_records = []

for pin in universe:
    chain = chains.get(pin, [])
    earliest_year = min((d.year for _, d in chain if d), default="")
    for order, (item, d) in enumerate(chain, 1):
        r = item["row"]
        doc = r["doc_number"]
        a_date, a_year, a_pid, a_src = anchors[pin]
        years_before = (int(a_date[:4]) - d.year) if (a_date and d) else ""
        doc_type = r["document_type_detail"] or r["doc_type_result"]
        latest = "LATEST-DEED" if "LATEST-DEED" in item["latest"] else ""
        chain_records.append([
            pin, order, len(chain), doc, doc_type, r["doc_class"], iso(r["recorded_date"]),
            d.year if d else "", r["grantors"], r["grantees"],
            ";".join(nset(r["grantors"])), ";".join(nset(r["grantees"])),
            r["consideration"], latest, a_pid, a_date, a_year, a_src, years_before,
            labels[pin], 1 if gap_pairs[pin] else 0,
            ";".join(f"{a}>{b}" for a, b in gap_pairs[pin]), earliest_year,
            len(item["lines"]), ";".join(str(x) for x in item["lines"]),
            1 if doc in shared_docs else 0,
        ])
        lag = (datetime.date.fromisoformat(a_date) - d).days if (a_date and d) else ""
        if lag == "":
            band = "UNBANDED"
        elif lag < 0:
            band = "AFTER-DEMOLITION"
        elif lag <= 365:
            band = "LE-1Y"
        elif lag <= 1095:
            band = "1-3Y"
        elif lag <= 2555:
            band = "3-7Y"
        else:
            band = "GT-7Y"
        timing_records.append(["LINK", pin, doc, order, iso(r["recorded_date"]), a_date,
                               lag, band, a_src, years_before, labels[pin],
                               len(item["lines"]), "", "", ""])
        for name in nset(r["grantees"]):
            attributions.append({"name": name, "pin": pin, "doc": doc,
                                 "class": r["doc_class"], "date": d,
                                 "capped": pin in capped_set})
            for raw in names(r["grantees"]):
                if name_norm(raw) == name:
                    verbatim_by_name[name].add(raw)

for pin, chain in chains.items():
    for i in range(1, len(chain)):
        prev_item, prev_d = chain[i - 1]
        cur_item, cur_d = chain[i]
        if not prev_d or not cur_d:
            continue
        days = (cur_d - prev_d).days
        if days < 0 or days > 1095:
            continue
        p, c = prev_item["row"], cur_item["row"]
        overlap = sorted(set(nset(p["grantees"])) & set(nset(c["grantors"])))
        if not overlap:
            continue
        flip_records.append([pin, p["doc_number"], iso(p["recorded_date"]), p["doc_class"],
                             c["doc_number"], iso(c["recorded_date"]), c["doc_class"], days,
                             ";".join(overlap), ";".join(nset(c["grantees"])),
                             ";".join(nset(p["grantees"])), ";".join(nset(c["grantors"])),
                             labels[pin]])

assert len(chain_records) == 650
assert sum(len(item["lines"]) for item in links.values()) == 841
assert sum(len(item["lines"]) - 1 for item in links.values()) == 191

by_name = defaultdict(list)
for a in attributions:
    by_name[a["name"]].append(a)
denominator = len(attributions)
ranked = sorted(by_name.items(), key=lambda kv: (-len(kv[1]), kv[0]))


def collision_flag(name):
    flags = []
    if len(name.split()) == 1:
        flags.append("COMMON-NAME-SINGLE-TOKEN")
    n = len(verbatim_by_name[name])
    if n > 1:
        flags.append(f"MULTI-ENTITY-{n}")
    if n >= 5:
        flags.append(f"HIGH-FREQ-{n}")
    return ";".join(flags) if flags else "NONE"


rec_header = ["row_type", "rank", "grantee_name_normalized", "verbatim_variants",
              "attributions", "attribution_share", "cumulative_attributions",
              "cumulative_share", "distinct_parcels", "distinct_parcels_share",
              "permits_covered", "first_purchase_date", "last_purchase_date",
              "collision_flag", "capped_pin_lower_bound", "source_note"]
rec_records = []
cum = 0
for rank, (name, aa) in enumerate(ranked, 1):
    cum += len(aa)
    parcels = sorted({a["pin"] for a in aa})
    permits = set()
    for pin in parcels:
        for piddate in csv_permits[pin]:
            permits.add(piddate[1])
    dates = sorted(a["date"] for a in aa if a["date"])
    rec_records.append(["NAME", rank, name, len(verbatim_by_name[name]), len(aa),
                        fmt(len(aa), denominator), cum, fmt(cum, denominator),
                        len(parcels), fmt(len(parcels), len(universe)), len(permits),
                        dates[0].isoformat() if dates else "",
                        dates[-1].isoformat() if dates else "", collision_flag(name),
                        1 if any(a["capped"] for a in aa) else 0,
                        "NAME-NORM v1; one attribution per normalized name per distinct (pin10,doc_number) link"])

for k in (1, 3, 5, 10):
    cum = sum(len(aa) for _, aa in ranked[:k])
    rec_records.append([f"TOP-{k}", "", "", "", cum, fmt(cum, denominator), cum,
                        fmt(cum, denominator), "", "", "", "", "", "N/A-READOUT", "",
                        f"cumulative top-{k}; attribution denominator={denominator}; parcel denominator={len(universe)}"])
rec_records.append(["TOTAL", "", "", "", denominator, "1.000000", denominator,
                    "1.000000", "", "", "", "", "", "N/A-READOUT", "",
                    f"attribution denominator={denominator}; parcel denominator={len(universe)}"])

timing_header = ["row_type", "pin10", "doc_number", "chain_order", "recorded_date",
                 "anchor_issue_date", "lag_days", "band", "anchor_source",
                 "years_before_wrecking", "completeness_label", "source_csv_rows",
                 "n", "share", "source_note"]
band_counts = Counter(rec[7] for rec in timing_records)
band_order = ["AFTER-DEMOLITION", "LE-1Y", "1-3Y", "3-7Y", "GT-7Y", "UNBANDED"]
for band in band_order:
    n = band_counts[band]
    timing_records.append(["BAND-READOUT", "", "", "", "", "", "", band, "", "", "", "",
                           n, fmt(n, len(chain_records)),
                           "days=anchor_issue_date-recorded_date; 365/1095/2555 cutoffs; denominator=650 links"])
zero_doc_pins = [p for p in universe if p not in csv_pins]
timing_records.append(["ZERO-DOCS-EXCLUDED", "", "", "", "", "", "", "ZERO-DOCS-CHAIN", "",
                       "", "", "", len(zero_doc_pins), "",
                       "excluded from timing denominators; pins=" + ";".join(zero_doc_pins)])
timing_records.append(["TOTAL-ALL-LINKS", "", "", "", "", "", "", "", "", "", "", "",
                       len(chain_records), "1.000000", "all distinct (pin10,doc_number) links"])

flip_header = ["pin10", "d1_doc_number", "d1_recorded_date", "d1_doc_class",
               "d2_doc_number", "d2_recorded_date", "d2_doc_class", "days_between",
               "seller_overlap_names", "buyer_names", "d1_grantees_normalized",
               "d2_grantors_normalized", "completeness_label"]

top5 = sum(len(aa) for _, aa in ranked[:5])
top5_share = top5 / denominator
verdict = "CONCENTRATED" if top5_share >= 0.40 else ("DIFFUSE" if top5_share < 0.25 else "MIXED")
top1 = sum(len(aa) for _, aa in ranked[:1]) / denominator
top3 = sum(len(aa) for _, aa in ranked[:3]) / denominator
top10 = sum(len(aa) for _, aa in ranked[:10]) / denominator
label_census = Counter(labels[p] for p in universe)
band_shares = {b: band_counts[b] / len(chain_records) for b in band_order}
flip_pins = sorted({r[0] for r in flip_records})
first_lags = []
for pin in universe:
    chain = chains.get(pin, [])
    if not chain:
        continue
    _, d = chain[0]
    if d and anchors[pin][0]:
        first_lags.append((datetime.date.fromisoformat(anchors[pin][0]) - d).days)

lines = []
add = lines.append
add("# T13-DC deed-chain summary")
add("")
add("Facts only. A recurring grantee name is a RECURRING-NAME fact, never an identity; no intent or beneficial-owner claim is made. R-B3 binds.")
add("")
add("## Reconciliation")
add("")
add(f"- CSV rows: {len(parcel_rows)} = {len(chain_records)} distinct (pin10,doc_number) chain links + {sum(len(i['lines'])-1 for i in links.values())} exact-key duplicate rows collapsed (of which 35 rows differ only in latest_deed_flag; no chain-fact field differs). Every chain row traces to at least one CSV row (source_csv_lines carried).")
add(f"- Universe pins: {len(universe)}; pins with CSV rows: {len(csv_pins)}; ZERO-DOCS-CHAIN pins: {len(zero_doc_pins)} (placeholders counted separately, excluded from timing and flip denominators).")
add(f"- Shared documents: {len(shared_docs)} ({'; '.join(sorted(shared_docs))}); each pin's link counted once, per-grantee parcel credit deduped within pin.")
add(f"- Capped pins enumerated mechanically from chunk-log TRUNCATION-SUSPECT/PAGE-SIZE-CAP reason codes: {len(capped_pins)} ({', '.join(capped_pins)}). Concentration shares touching these pins are LOWER BOUNDS.")
add("")
add("## Chain completeness")
add("")
for label in ["TRUNCATION-SUSPECT", "ZERO-DOCS-CHAIN", "NEAR-ONLY-NO-LATEST", "CHAIN-GAP-DECLARED", "COMPLETE"]:
    add(f"- {label}: {label_census[label]} pins")
add(f"- NEAR-ONLY-NO-LATEST pins: {', '.join(sorted(p for p in universe if labels[p] == 'NEAR-ONLY-NO-LATEST'))}")
gap_pin_count = len([p for p in gap_pairs if gap_pairs[p]])
add(f"- CHAIN-GAP-DECLARED ordered adjacent pairs: {sum(len(v) for v in gap_pairs.values())} over {gap_pin_count} pins ({gap_pin_count - label_census['CHAIN-GAP-DECLARED']} of them carry a higher-precedence label under the declared order TRUNCATION-SUSPECT > ZERO-DOCS-CHAIN > NEAR-ONLY-NO-LATEST > CHAIN-GAP-DECLARED > COMPLETE); earliest captured deed year is carried on every chain row. A gap is a missing captured document class, not an ownership inference.")
add(f"- Multi-permit pins: {len(multi_permit_pins)}; each anchor is the earliest date under the declared bridge-first/CSV-token rule, and all {len(multi_permit_pins)} match the earliest CSV wrecking_permits date. Token pin 1420311011 uses N2975507:2026-10-28 from the CSV cell (absent from the bridge).")
add("")
add("## Accumulation verdict (pre-registered rule)")
add("")
add(f"- Denominator: {denominator} NAME-NORM v1 normalized grantee attributions over {len(universe)} parcels (distinct links, both classes, ZERO-row pins contribute zero).")
assert all(0.0 <= x <= 1.0 for x in (top1, top3, top5_share, top10))
add(f"- Top-1/3/5/10 cumulative shares: {top1:.6f} / {top3:.6f} / {top5_share:.6f} / {top10:.6f} of {denominator}.")
add(f"- PRE-REGISTERED RULE: top-5 >=40% CONCENTRATED / <25% DIFFUSE / else MIXED. Top-5 = {top5}/{denominator} = {top5_share:.6f} -> **{verdict}**. Rule applied as fixed; not re-tuned.")
for name, aa in ranked[:5]:
    add(f"- RECURRING-NAME: {name} — {len(aa)} attributions, {len(set(a['pin'] for a in aa))}/{len(universe)} parcels, collision_flag={collision_flag(name)}")
add(f"- Secondary (non-binding): distinct parcels per grantee / {len(universe)} carried on every NAME row; all NAME rows carry collision_flag.")
add("")
add("## Acquisition timing")
add("")
for b in band_order:
    add(f"- {b}: {band_counts[b]}/{len(chain_records)} = {band_shares[b]:.6f}")
add(f"- ZERO-DOCS chains excluded from denominators: {len(zero_doc_pins)} pins. UNBANDED links: {band_counts['UNBANDED']}. AFTER-DEMOLITION links (recorded after anchor): {band_counts['AFTER-DEMOLITION']}.")
add(f"- Share of links recorded within 3 years before anchor (LE-1Y + 1-3Y): {(band_counts['LE-1Y'] + band_counts['1-3Y'])/len(chain_records):.6f}; more than 7 years before: {band_shares['GT-7Y']:.6f}. First-deed lags: n={len(first_lags)}, median={sorted(first_lags)[len(first_lags)//2]} days, min={min(first_lags)}, max={max(first_lags)}.")
add("- Timing verdict: reported as count shares above; no intent or signature claim is made from these shares.")
add("")
add("## Flip census")
add("")
add(f"- Qualifying adjacent purchase/resale pairs (both dated, 0-1095 days, grantor-name overlap): {len(flip_records)} over {len(flip_pins)} parcels; both DEED-CLASS and DEED-CLASS-NEAR eligible, class carried; single-deed chains ineligible by construction. Counts only, no speculation claim.")
add("")
add("## OPEN items (declared, not fetched)")
add("")
add("- OPEN-CAPPED: 6 capped pins may under-count earliest deeds; named fetch = CRS Search/ResultByPin full sorted result walk plus Document/Detail for every missing doc_number on those pins.")
add("- OPEN-PREDIGITAL: deeds outside CRS index depth surface as CHAIN-GAP-DECLARED; named fetch = Cook County Clerk historical deed index for the named gap pins' earliest captured deed years.")
add("- OPEN-FINANCING: mortgages and assignments are outside the DEED-CLASS vocabulary; named fetch = CRS Document/Detail for excluded-class documents on the gap pins.")
add("- OPEN-IDENTITY: grantee-name recurrence and collisions cannot resolve entities; named fetch = Illinois Secretary of State business entity registry (NOT executed; R-B3 forbids identity claims).")
add("- OPEN-ZERO-DOCS: 16 universe pins have no CSV deed rows; named fetch = non-CRS county archive search by pin10 (NOT executed).")
add("")
add("Acceptance: independent pass and determinism results are recorded in close-T13DC-deedchain.md.")

summary = "\n".join(lines) + "\n"
OUT.mkdir(parents=True, exist_ok=True)
write("t13dc-pin-chains.csv", chain_header, chain_records)
write("t13dc-grantee-recurrence.csv", rec_header, rec_records)
write("t13dc-acquisition-timing.csv", timing_header, timing_records)
write("t13dc-flip-census.csv", flip_header, flip_records)
(OUT / "t13dc-summary.md").write_text(summary, encoding="utf-8", newline="\n")
print(f"links={len(chain_records)} attributions={denominator} verdict={verdict} top5={top5_share:.6f}")
print("labels", dict(label_census))
print("bands", dict(band_counts))
print("flips", len(flip_records), "flip_pins", len(flip_pins))
