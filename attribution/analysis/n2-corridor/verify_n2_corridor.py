import csv
import datetime
from collections import Counter

BASE = "/home/greenknight/ward44-model/"
OUT = BASE + "attribution/analysis/n2-corridor/"
SUFFIXES = frozenset(("AVE", "ST", "PL", "DR", "PKY", "BLVD", "RD", "CT", "WAY", "TER", "LN", "CIR"))
COMMERCIAL = ["BELMONT AVE", "HALSTED ST", "CLARK ST", "SOUTHPORT AVE"]
RESIDENTIAL = [
    "SHEFFIELD AVE", "MELROSE ST", "ROSCOE ST", "WELLINGTON AVE", "ALDINE AVE",
    "OAKDALE AVE", "CORNELIA AVE", "HAWTHORNE PL", "CLIFTON AVE", "NEWPORT AVE",
    "LAKEWOOD AVE", "BUCKINGHAM PL", "KENMORE AVE", "ORCHARD ST", "BRIAR PL", "SURF ST",
]
CLASSES = {"CORRIDOR-COMMERCIAL", "RESIDENTIAL-STREET", "OTHER", "UNCLASSIFIABLE-ADDRESS"}
fails = []


def check(label, cond):
    if not cond:
        fails.append(label)


def load(path):
    with open(path, newline="") as f:
        rows = [r for r in csv.reader(f) if r and not r[0].startswith("#")]
    return rows[0], rows[1:]


def load_dict(path):
    with open(path, newline="") as f:
        lines = [l for l in f if not l.startswith("#")]
    return list(csv.DictReader(lines))


def seg_independent(address):
    tokens = address.upper().split()
    for i in range(len(tokens) - 1, -1, -1):
        if tokens[i] in SUFFIXES:
            if i == 0:
                return None
            return tokens[i - 1] + " " + tokens[i]
    return None


def main():
    _, axis = load(OUT + "n2-corridor-axis.csv")
    check("axis rows 5133", len(axis) == 5133)
    check("axis columns 4", all(len(r) == 4 for r in axis))
    pins = [r[0] for r in axis]
    check("axis unique pins", len(set(pins)) == 5133)
    check("axis classes valid", all(r[1] in CLASSES for r in axis))

    addresses = load_dict(BASE + "attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv")
    check("address rows 18187", len(addresses) == 18187)
    grouped = {}
    for r in addresses:
        grouped.setdefault(r["pin10"], []).append(r["property_address"])
    check("address pin set equals axis", set(grouped) == set(pins))

    rebuilt = {}
    for pin, addrs in grouped.items():
        segs = [seg_independent(a) for a in addrs]
        if any(s in COMMERCIAL for s in segs):
            cls = "CORRIDOR-COMMERCIAL"
            street = next(s for s in COMMERCIAL if s in segs)
        elif any(s in RESIDENTIAL for s in segs):
            cls = "RESIDENTIAL-STREET"
            street = next(s for s in RESIDENTIAL if s in segs)
        elif all(s is None for s in segs):
            cls, street = "UNCLASSIFIABLE-ADDRESS", "UNKNOWN"
        else:
            cls, street = "OTHER", sorted(s for s in segs if s is not None)[0]
        rebuilt[pin] = (cls, street)
    mismatches = [(r[0], r[1], r[2], rebuilt.get(r[0])) for r in axis if rebuilt.get(r[0]) != (r[1], r[2])]
    check(f"axis cell-by-cell independent rebuild ({len(mismatches)} mismatches)", not mismatches)
    if mismatches:
        print("AXIS MISMATCH SAMPLE", mismatches[:5])

    amap = {r[0]: r[1] for r in axis}

    # deeds
    hdr, dout = load(OUT + "n2-deeds-by-corridor.csv")
    src = load_dict(BASE + "attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv")
    check("deeds 841 rows", len(dout) == 841)
    check("deed key multiset", Counter((r[1], r[2]) for r in dout) == Counter((r["pin10"], r["doc_number"]) for r in src))
    check("deed corridor join", all(r[8] == amap[r[1]] for r in dout))
    check("deed key ordinal unique", len(set((r[1], r[2], r[3]) for r in dout)) == 841)
    for r in dout:
        y = datetime.datetime.strptime(r[4], "%m/%d/%Y").year
        check("deed year", int(r[5]) == y)
        check("deed decade bucket", r[6] == ("1985-1989" if y <= 1989 else "1990-1999" if y <= 1999 else
                                            "2000-2009" if y <= 2009 else "2010-2019" if y <= 2019 else "2020-2026"))
    smap = {(r["pin10"], r["doc_number"]): r["consideration"].strip() for r in src}
    seen = Counter()
    for r in dout:
        k = (r[1], r[2])
        seen[k] += 1
        check("deed consideration presence", r[7] == ("YES" if smap[k] else "NO"))

    # wrecking
    _, wout = load(OUT + "n2-wrecking-by-corridor.csv")
    wsrc = load_dict(BASE + "attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv")
    check("wrecking 509 rows", len(wout) == 509)
    check("wrecking permit set", set(r[1] for r in wout) == set(r["permit_id"] for r in wsrc))
    check("wrecking corridor join", all(r[7] == amap[r[6]] for r in wout))
    check("wrecking basis label", all(r[9] == "509-BRIDGE-BASIS" for r in wout))
    check("wrecking T13M bands", all(r[8] == ("2006-2008" if 2006 <= int(r[3]) <= 2008 else
                                              "2012-2015" if 2012 <= int(r[3]) <= 2015 else "OUTSIDE-T13M-BANDS")
                                     for r in wout))
    check("wrecking 2006-2008 = 130", sum(1 for r in wout if r[8] == "2006-2008") == 130)
    check("wrecking 2012-2015 = 148", sum(1 for r in wout if r[8] == "2012-2015") == 148)

    # ons
    _, oout = load(OUT + "n2-onsets-by-corridor.csv")
    osrc = [r for r in load_dict(BASE + "attribution/analysis/condition-transitions/e19-renovation-onsets.csv")
            if r["record_type"] == "FIRST-YES-PIN"]
    check("onsets 600 rows", len(oout) == 600)
    check("onset key multiset", Counter((r[1], r[2], r[3]) for r in oout) == Counter((r["pin10"], r["year"], r["n"]) for r in osrc))
    check("onset corridor join", all(r[5] == amap[r[1]] for r in oout))
    check("onset 1999 band = 403", sum(1 for r in oout if int(r[2]) == 1999) == 403)
    check("onset band labels", all(r[4] == ("FIRST-SNAPSHOT-ARTIFACT" if int(r[2]) == 1999 else "OBSERVED-2000-2026") for r in oout))

    # lag
    _, lout = load(OUT + "n2-lag-by-corridor.csv")
    lsrc = load_dict(BASE + "attribution/analysis/t13l-lag/t13l-pin-join.csv")
    check("lag 97 rows", len(lout) == 97)
    check("lag pin set", set(r[1] for r in lout) == set(r["pin10"] for r in lsrc))
    check("lag corridor join", all(r[2] == amap[r[1]] for r in lout))
    check("lag primary carried", all(r[7] == next(x["lag_first_yes"] for x in lsrc if x["pin10"] == r[1]) for r in lout))
    check("lag sensitivity carried", all(r[9] == next(x["lag_first_yes_latest_wrecking"] for x in lsrc if x["pin10"] == r[1]) for r in lout))
    def b(v):
        if v == "": return "NO-INTERSECTION"
        n = int(v)
        return "LE0" if n <= 0 else "1-3" if n <= 3 else "4-7" if n <= 7 else "GT7"
    check("lag primary buckets", all(r[8] == b(r[7]) for r in lout))
    check("lag sensitivity buckets", all(r[10] == b(r[9]) for r in lout))
    check("lag bucket census", Counter(r[8] for r in lout) == Counter({"LE0": 51, "GT7": 3, "NO-INTERSECTION": 43}))

    # flips
    _, fout = load(OUT + "n2-flips-by-corridor.csv")
    fsrc = load_dict(BASE + "attribution/analysis/t13f2-flippers/t13f2-flip-pairs.csv")
    dcsrc = load_dict(BASE + "attribution/analysis/t13dc-deed-chain/t13dc-flip-census.csv")
    k = lambda a: (a["pin10"], a["d1_doc_number"], a["d2_doc_number"])
    check("flips 192 rows", len(fout) == 192)
    check("flip key set vs F2", set((r[1], r[2], r[3]) for r in fout) == set(map(k, fsrc)))
    check("flip key set vs DC", set((r[1], r[2], r[3]) for r in fout) == set(map(k, dcsrc)))
    check("flip corridor join", all(r[9] == amap[r[1]] for r in fout))

    # summary EMPTY declaration
    with open(OUT + "n2-summary.md") as f:
        summary = f.read()
    check("summary declares EMPTY", "0 (EMPTY)" in summary and "EMPTY declarations" in summary)
    check("summary cites checksum rollups", "30 ONSET-YEAR" in summary)
    check("summary minutes 3-token delta", "512-vs-509 delta" in summary)

    if fails:
        print(f"INDEPENDENT-FAIL — {len(fails)} failures")
        for x in fails:
            print("  FAIL", x)
        raise SystemExit(1)
    print("INDEPENDENT-PASS CLEAN — 0 mismatches (axis cell-by-cell + 5 re-cuts bidirectional)")


if __name__ == "__main__":
    main()
