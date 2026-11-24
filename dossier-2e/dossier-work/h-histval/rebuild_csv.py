import csv, json, os, glob

BASE = "/home/greenknight/ward44-model/dossier-2e/dossier-work/h-histval"
RAW = os.path.join(BASE, "raw-chunks")
UNIV = set(r["pin10"] for r in csv.DictReader(open(os.path.join(BASE, "universe_pin10.csv"))))

UZYT_FIELDS = ["pin","year","class","township_code","township_name","nbhd",
    "mailed_bldg","mailed_land","mailed_tot","mailed_hie",
    "certified_bldg","certified_land","certified_tot","certified_hie",
    "board_bldg","board_land","board_tot","board_hie","row_id"]
TNES_FIELDS = ["pin","year","class","town","town_name","nbhd","tax_code",
    "first_pass","ccao_certified","bor_result",
    "ccao_appealed","ccao_num_reviewed","ccao_changed","bor_appealed","bor_changed"]

def rebuild(name, fields, out):
    rows = []
    for f in sorted(glob.glob(os.path.join(RAW, f"{name}-*.json"))):
        for r in json.load(open(f)):
            p10 = r["pin"].replace("-", "")[:10]
            if p10 in UNIV:
                r["pin10"] = p10
                rows.append(r)
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["pin10"] + fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(name, "rebuilt", len(rows), "->", out)

rebuild("uzyt", UZYT_FIELDS, os.path.join(BASE, "histval-uzyt-m557.csv"))
rebuild("tnes", TNES_FIELDS, os.path.join(BASE, "histval-tnes-dgyi.csv"))
