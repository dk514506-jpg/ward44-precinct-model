import json, csv, urllib.request, time, os

BASE = "/home/greenknight/ward44-model/raw"
geoids = [r["GEOID"] for r in csv.DictReader(open(f"{BASE}/geography/bg_ward44_crosswalk.csv"))]

TABLES = [
    "B01003",  # total population
    "B01001",  # sex by age (detailed)
    "B25003",  # tenure
    "B19013",  # median household income
    "B19001",  # household income distribution
    "B15003",  # educational attainment 25+
    "B25044",  # vehicles available by tenure
    "B25024",  # units in structure
    "B11001",  # household type (households count)
    "B25002",  # occupancy status
]

def fetch(chunk, tables):
    geo_ids = ",".join(f"15000US{g}" for g in chunk)
    url = ("https://api.censusreporter.org/1.0/data/show/latest?table_ids="
           + ",".join(tables) + "&geo_ids=" + geo_ids)
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ward44-research/1.0"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read().decode())
        except Exception as e:
            print("  retry", attempt, type(e).__name__, e)
            time.sleep(5 * (attempt + 1))
    raise RuntimeError("fetch failed")

os.makedirs(f"{BASE}/acs/raw_responses", exist_ok=True)
all_data = {}
geography = {}
tables_meta = {}
release = None

CHUNK = 15
for i in range(0, len(geoids), CHUNK):
    chunk = geoids[i:i + CHUNK]
    print(f"chunk {i//CHUNK + 1}: {len(chunk)} geoids")
    d = fetch(chunk, TABLES)
    with open(f"{BASE}/acs/raw_responses/chunk_{i//CHUNK:02d}.json", "w") as fh:
        json.dump(d, fh)
    all_data.update(d["data"])
    geography.update(d["geography"])
    tables_meta = d["tables"]
    release = d["release"]
    time.sleep(1)

print("release:", release)
print("geographies returned:", len(all_data))

with open(f"{BASE}/acs/acs_bg_raw.json", "w") as fh:
    json.dump({"release": release, "data": all_data,
               "geography": geography, "tables": tables_meta}, fh, indent=1)
print("wrote acs_bg_raw.json")
print("missing from response:", sorted(set(geoids) - set(all_data)))
