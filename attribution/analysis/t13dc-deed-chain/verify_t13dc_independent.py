import csv
import datetime
import io
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/home/greenknight/ward44-model")
CAP = ROOT / "attribution/captures/crs-deeds-wrecking-v1"
ANA = ROOT / "attribution/analysis"
OUT = ANA / "t13dc-deed-chain"
BRIDGE = ANA / "t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv"


def table(path):
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.reader(fh))


def dump(header, records):
    buf = io.StringIO(newline="")
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(records)
    return buf.getvalue().splitlines()


def normalize(raw):
    upper = raw.upper()
    replaced = re.sub(r"[.,#&'\(\)\-/_]", " ", upper)
    toks = re.split(r"\s+", replaced.strip())
    toks = [t for t in toks if t]
    units = {"#", "APT", "APARTMENT", "UNIT", "STE", "SUITE", "FL", "FLOOR"}
    for j, tok in enumerate(toks):
        if j < len(toks) - 1 and tok in units and toks[j + 1].isdecimal():
            toks = toks[:j]
            break
    return " ".join(toks)


def split(raw):
    return [x.strip() for x in raw.split(";") if x.strip()]


def nameset(cell):
    return sorted({normalize(x) for x in split(cell)} - {""})


def iso(raw):
    if not raw:
        return ""
    mm, dd, yyyy = raw.split("/")
    return "%04d-%02d-%02d" % (int(yyyy), int(mm), int(dd))


def day(raw):
    return datetime.datetime.strptime(raw, "%m/%d/%Y").date() if raw else None


def share(n, d):
    return "%.6f" % (n / d) if d else "0.000000"


parcel = table(CAP / "deeds-parcels-wave1.csv")
pcol = {name: i for i, name in enumerate(parcel[0])}
universe = sorted(set(r[0] for r in table(CAP / "wave1-universe.csv")[1:]))
pr = [(i, r) for i, r in enumerate(parcel[1:], 2)]

pairs = defaultdict(list)
for lineno, r in pr:
    pairs[(r[pcol["pin10"]], r[pcol["doc_number"]])].append((lineno, r))

bridge = defaultdict(list)
br = table(BRIDGE)
bcol = {name: i for i, name in enumerate(br[0])}
for r in br[1:]:
    bridge[r[bcol["pin10"]]].append((r[bcol["issue_date"]][:10],
                                     int(r[bcol["issue_year"]]), r[bcol["permit_id"]]))

cell_permits = defaultdict(set)
for _, r in pr:
    for cell in r[pcol["wrecking_permits"]].split(";"):
        if cell:
            pid, dt = cell.split(":")
            cell_permits[r[pcol["pin10"]]].add((pid, dt))

anchors = {}
for pin in universe:
    if bridge[pin]:
        dt, yr, pid = min(bridge[pin], key=lambda x: (x[0], x[2]))
        anchors[pin] = (dt, yr, pid, "BRIDGE")
    elif cell_permits[pin]:
        pid, dt = min(cell_permits[pin], key=lambda x: (x[1], x[0]))
        anchors[pin] = (dt, int(dt[:4]), pid, "CSV-TOKEN")
    else:
        anchors[pin] = ("", "", "", "NO-ANCHOR")

chunk = table(CAP / "chunk-log.csv")
ccol = {name: i for i, name in enumerate(chunk[0])}
capped = {r[ccol["pin10"]] for r in chunk[1:]
          if r[ccol["reason_code"]] in ("TRUNCATION-SUSPECT", "PAGE-SIZE-CAP")}

doc_to_pins = defaultdict(set)
for pin, doc in pairs:
    doc_to_pins[doc].add(pin)
shared = {doc for doc, ps in doc_to_pins.items() if len(ps) > 1}

token_docs = sorted(d for d in doc_to_pins if not d.isdecimal())
token_rank = {d: 10**18 + i for i, d in enumerate(token_docs)}

def group_first(group):
    return group[0][1]


chains = defaultdict(list)
for (pin, doc), group in pairs.items():
    r = group[0][1]
    chains[pin].append((doc, day(r[pcol["recorded_date"]]), group))
for pin in chains:
    chains[pin].sort(key=lambda t: (t[1] is None,
                                    t[1].isoformat() if t[1] else "9999-99-99",
                                    int(t[0]) if t[0].isdecimal() else token_rank[t[0]],
                                    0 if group_first(t[2])[pcol["doc_class"]] == "DEED-CLASS" else 1,
                                    t[0]))


gaps = {}
for pin, chain in chains.items():
    found = []
    for (d1, t1, g1), (d2, t2, g2) in zip(chain, chain[1:]):
        if t1 and t2 and not (set(nameset(group_first(g1)[pcol["grantees"]])) &
                              set(nameset(group_first(g2)[pcol["grantors"]]))):
            found.append((d1, d2))
    gaps[pin] = found

csv_pins = {r[pcol["pin10"]] for _, r in pr}
labels = {}
for pin in universe:
    if pin in capped:
        labels[pin] = "TRUNCATION-SUSPECT"
    elif pin not in csv_pins:
        labels[pin] = "ZERO-DOCS-CHAIN"
    elif not any("LATEST-DEED" in r[pcol["latest_deed_flag"]] for _, r in
                 [g[0] for g in pairs.values() if g[0][1][pcol["pin10"]] == pin]):
        labels[pin] = "NEAR-ONLY-NO-LATEST"
    elif gaps[pin]:
        labels[pin] = "CHAIN-GAP-DECLARED"
    else:
        labels[pin] = "COMPLETE"

chain_header = table(OUT / "t13dc-pin-chains.csv")[0]
chain_expected = []
attrib = []
variants = defaultdict(set)
timing_header = table(OUT / "t13dc-acquisition-timing.csv")[0]
timing_expected = []
flip_header = table(OUT / "t13dc-flip-census.csv")[0]
flip_expected = []

for pin in universe:
    chain = chains.get(pin, [])
    earliest = min((t[1].year for t in chain if t[1]), default="")
    dt, yr, pid, src = anchors[pin]
    for order, (doc, t, group) in enumerate(chain, 1):
        r = group_first(group)
        r0 = r
        before = (int(dt[:4]) - t.year) if dt and t else ""
        dclass = r[pcol["doc_class"]]
        flag = "LATEST-DEED" if any("LATEST-DEED" in rr[pcol["latest_deed_flag"]] for _, rr in group) else ""
        chain_expected.append([
            pin, str(order), str(len(chain)), doc,
            r[pcol["document_type_detail"]] or r[pcol["doc_type_result"]], dclass,
            iso(r[pcol["recorded_date"]]), str(t.year) if t else "",
            r[pcol["grantors"]], r[pcol["grantees"]],
            ";".join(nameset(r[pcol["grantors"]])), ";".join(nameset(r[pcol["grantees"]])),
            r[pcol["consideration"]], flag, pid, dt, str(yr), src, str(before),
            labels[pin], "1" if gaps[pin] else "0",
            ";".join("%s>%s" % g for g in gaps[pin]), str(earliest), str(len(group)),
            ";".join(str(ln) for ln, _ in group), "1" if doc in shared else "0",
        ])
        lag = (datetime.date.fromisoformat(dt) - t).days if dt and t else ""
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
        timing_expected.append(["LINK", pin, doc, str(order), iso(r[pcol["recorded_date"]]),
                                dt, str(lag), band, src, str(before), labels[pin],
                                str(len(group)), "", "", ""])
        for nm in nameset(r[pcol["grantees"]]):
            attrib.append((nm, pin))
            for raw in split(r[pcol["grantees"]]):
                if normalize(raw) == nm:
                    variants[nm].add(raw)

    for (d1, t1, g1), (d2, t2, g2) in zip(chain, chain[1:]):
        if not t1 or not t2:
            continue
        days = (t2 - t1).days
        if days < 0 or days > 1095:
            continue
        p, c = group_first(g1), group_first(g2)
        overlap = sorted(set(nameset(p[pcol["grantees"]])) & set(nameset(c[pcol["grantors"]])))
        if overlap:
            flip_expected.append([pin, d1, iso(p[pcol["recorded_date"]]), p[pcol["doc_class"]],
                                  d2, iso(c[pcol["recorded_date"]]), c[pcol["doc_class"]],
                                  str(days), ";".join(overlap), ";".join(nameset(c[pcol["grantees"]])),
                                  ";".join(nameset(p[pcol["grantees"]])),
                                  ";".join(nameset(c[pcol["grantors"]])), labels[pin]])

counts = Counter(n for n, _ in attrib)
denom = len(attrib)
ranked = sorted(counts, key=lambda n: (-counts[n], n))
cumulative = 0
rec_header = table(OUT / "t13dc-grantee-recurrence.csv")[0]
rec_expected = []
for rank, nm in enumerate(ranked, 1):
    cumulative += counts[nm]
    pins = sorted({p for n, p in attrib if n == nm})
    permits = set()
    for p in pins:
        for pid, _ in cell_permits[p]:
            permits.add(pid)
    rec_expected.append(["NAME", str(rank), nm, str(len(variants[nm])), str(counts[nm]),
                         share(counts[nm], denom), str(cumulative), share(cumulative, denom),
                         str(len(pins)), share(len(pins), len(universe)), str(len(permits)), "", "",
                         ";".join(f for f in (["COMMON-NAME-SINGLE-TOKEN"] if len(nm.split()) == 1 else []) +
                                  ([f"MULTI-ENTITY-{len(variants[nm])}"] if len(variants[nm]) > 1 else []) +
                                  ([f"HIGH-FREQ-{len(variants[nm])}"] if len(variants[nm]) >= 5 else [])) or "NONE",
                         "1" if any(p in capped for p in pins) else "0",
                         "NAME-NORM v1; one attribution per normalized name per distinct (pin10,doc_number) link"])
for i in range(len(rec_expected)):
    nm = rec_expected[i][2]
    ds = sorted(iso(r[pcol["recorded_date"]]) for _, r in pr
                if nm in nameset(r[pcol["grantees"]]))
    rec_expected[i][11] = ds[0] if ds else ""
    rec_expected[i][12] = ds[-1] if ds else ""

for k in (1, 3, 5, 10):
    n = sum(counts[nm] for nm in ranked[:k])
    rec_expected.append(["TOP-%d" % k, "", "", "", str(n), share(n, denom), str(n),
                         share(n, denom), "", "", "", "", "", "N/A-READOUT", "",
                         "cumulative top-%d; attribution denominator=%d; parcel denominator=%d" %
                         (k, denom, len(universe))])
rec_expected.append(["TOTAL", "", "", "", str(denom), "1.000000", str(denom), "1.000000",
                     "", "", "", "", "", "N/A-READOUT", "",
                     "attribution denominator=%d; parcel denominator=%d" % (denom, len(universe))])

band_counts = Counter(r[7] for r in timing_expected)
for band in ["AFTER-DEMOLITION", "LE-1Y", "1-3Y", "3-7Y", "GT-7Y", "UNBANDED"]:
    n = band_counts[band]
    timing_expected.append(["BAND-READOUT", "", "", "", "", "", "", band, "", "", "", "",
                            str(n), share(n, 650),
                            "days=anchor_issue_date-recorded_date; 365/1095/2555 cutoffs; denominator=650 links"])
zero = [p for p in universe if p not in csv_pins]
timing_expected.append(["ZERO-DOCS-EXCLUDED", "", "", "", "", "", "", "ZERO-DOCS-CHAIN",
                        "", "", "", "", str(len(zero)), "",
                        "excluded from timing denominators; pins=" + ";".join(zero)])
timing_expected.append(["TOTAL-ALL-LINKS", "", "", "", "", "", "", "", "", "", "", "",
                        "650", "1.000000", "all distinct (pin10,doc_number) links"])

problems = []


def compare(label, path, header, expected):
    actual = table(path)
    mismatches = sum(1 for a, e in zip(actual[1:], expected) if a != e)
    if actual[0] != header or len(actual) - 1 != len(expected) or mismatches:
        problems.append("%s rows_actual=%d rows_expected=%d cell_mismatches=%d header_match=%s" %
                        (label, len(actual) - 1, len(expected), mismatches, actual[0] == header))
        for i, (a, e) in enumerate(zip(actual[1:], expected)):
            if a != e:
                problems.append("  %s first mismatch row %d: %s != %s" % (label, i + 2, a, e))
                break


compare("pin-chains", OUT / "t13dc-pin-chains.csv", chain_header, chain_expected)
compare("grantee-recurrence", OUT / "t13dc-grantee-recurrence.csv", rec_header, rec_expected)
compare("acquisition-timing", OUT / "t13dc-acquisition-timing.csv", timing_header, timing_expected)
compare("flip-census", OUT / "t13dc-flip-census.csv", flip_header, flip_expected)

summary = (OUT / "t13dc-summary.md").read_text(encoding="utf-8")
top5 = sum(counts[nm] for nm in ranked[:5])
verdict = "CONCENTRATED" if top5 / denom >= 0.40 else ("DIFFUSE" if top5 / denom < 0.25 else "MIXED")
for needle in ["841 = 650", "191 exact-key duplicate", "ZERO-DOCS-CHAIN pins: 16",
               "Denominator: %d" % denom, "-> **%s**" % verdict,
               "Qualifying adjacent purchase/resale pairs (both dated, 0-1095 days, grantor-name overlap): %d" % len(flip_expected),
               "OPEN-CAPPED", "OPEN-PREDIGITAL", "OPEN-FINANCING", "OPEN-IDENTITY", "OPEN-ZERO-DOCS"]:
    if needle not in summary:
        problems.append("summary missing %r" % needle)

dup_fields = Counter()
for _, group in pairs.items():
    base = group[0][1]
    for _, r in group[1:]:
        for col in parcel[0]:
            if r[pcol[col]] != base[pcol[col]]:
                dup_fields[col] += 1
if set(dup_fields) != {"latest_deed_flag"}:
    problems.append("duplicate-field differences beyond latest_deed_flag: %s" % dict(dup_fields))

actual_shared_pins = defaultdict(set)
for r in chain_expected:
    actual_shared_pins[r[3]].add(r[0])
if {d for d, ps in actual_shared_pins.items() if len(ps) > 1} != shared:
    problems.append("shared-document set mismatch")

print("attributions=%d verdict=%s top5=%s flips=%d links=%d duplicate_extra=%d capped=%d" %
      (denom, verdict, share(top5, denom), len(flip_expected), len(chain_expected),
       len(pr) - len(pairs), len(capped)))
if problems:
    print("VERDICT FAIL (%d problems)" % len(problems))
    for p in problems[:20]:
        print(p)
    sys.exit(1)
print("VERDICT PASS — independent pass 0 mismatches across 4 tables; summary readouts verified")
