import csv, hashlib, os, collections, json

BASE = "/home/greenknight/ward44-model/dossier-2e/dossier-work/h-histval"
UNIV = set(r["pin10"] for r in csv.DictReader(open(os.path.join(BASE, "universe_pin10.csv"))))

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def census(path, label, year_lo, year_hi):
    rows = list(csv.DictReader(open(path)))
    per_year = collections.Counter()
    pins_per_year = collections.defaultdict(set)
    dup = collections.Counter()
    outside = 0
    for r in rows:
        p = r["pin10"]; y = int(r["year"])
        if p not in UNIV:
            outside += 1
        per_year[y] += 1
        pins_per_year[y].add(p)
        dup[(p, y)] += 1
    n_dup = sum(1 for v in dup.values() if v > 1)
    return {
        "label": label, "file": os.path.basename(path), "sha": sha(path),
        "rows": len(rows), "years": dict(sorted(per_year.items())),
        "pins": {y: len(s) for y, s in sorted(pins_per_year.items())},
        "distinct_pin10": len(set(r["pin10"] for r in rows)),
        "outside": outside, "dupkeys": n_dup,
        "dup_examples": [k for k, v in dup.items() if v > 1][:10],
        "year_lo": year_lo, "year_hi": year_hi,
    }

uz = census(os.path.join(BASE, "histval-uzyt-m557.csv"), "uzyt-m557", 1999, 2021)
tn = census(os.path.join(BASE, "histval-tnes-dgyi.csv"), "tnes-dgyi", 2010, 2020)
json.dump({"uzyt": uz, "tnes": tn}, open(os.path.join(BASE, "census_data.json"), "w"), indent=1)

for c in (uz, tn):
    print("==", c["label"], c["file"], "sha", c["sha"][:16], "rows", c["rows"])
    print("   distinct pin10", c["distinct_pin10"], "outside", c["outside"], "dupkeys", c["dupkeys"])
    for y in sorted(c["years"]):
        print(f"   {y} rows={c['years'][y]} pins={c['pins'][y]}")
